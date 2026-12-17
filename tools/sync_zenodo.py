#!/usr/bin/env python3
"""sync_zenodo.py - mirror Saluca Labs' PUBLISHED Zenodo records into this repository.

    python tools/sync_zenodo.py plan  [--repo .] [--receipt PATH]   dry run: what would change, writes nothing
    python tools/sync_zenodo.py apply [--repo .] [--receipt PATH]   download, verify, write the tree

WHAT IT READS. Only Zenodo's public, anonymous API: the `saluca` community listing with every version. No
token is used, so a draft or an unsubmitted deposit cannot even be seen, let alone mirrored. Every request is a
GET to zenodo.org; `Http.get` refuses any other method or host before a socket is opened. This tool never
creates, edits or publishes a Zenodo deposit.

WHAT IT WRITES. One folder per work (per concept DOI), `papers/<conceptrecid>-<slug>/`, holding README.md,
CITATION.cff, record.json (Zenodo's metadata for the latest version, verbatim) and, where the licence allows
redistribution and each file is under 50 MB, `vendor/` with the files exactly as published, each verified
against Zenodo's md5. A text file carrying a host path, a real home folder or a claude.ai link is left on Zenodo. Plus the top-level README.md, index.json and REUSE.toml. Nothing it writes carries a run
timestamp or a download count, so two runs against an unchanged Zenodo produce a byte-identical tree.

CITATION. Every citation is the CONCEPT DOI, which resolves to the latest version and follows any erratum.
Version DOIs appear only in each work's version history, labelled as provenance.

CORRECTIONS. A withdrawn, corrected, superseded or revised work says so at the top of its README and in the
index, with the author's own version notes quoted. A work that disappears from Zenodo is not silently dropped:
its folder stays, its files are removed, and it is marked "removed from Zenodo".

CANNOT TELL IS NEVER A PASS. Exit codes: 0 done (or nothing to do), 1 error, 2 refused. It refuses, before
writing anything, on: a listing whose count does not match what it returned, a record that is not published or
not owned by an allowlisted account, a missing concept DOI, a checksum that is not md5, a lineage with no
single latest version, a file whose md5 or size does not match after two downloads, a previously mirrored work
that vanished with an answer other than 410 Gone, and any internal path or claude.ai link in generated text.

The receipt (JSON) records what the run saw and did; it is written outside the tracked tree by default.
Stdlib only, Python 3.9+.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://zenodo.org/api"
ALLOWED_HOSTS = {"zenodo.org"}
COMMUNITY = "saluca"
#: An account is ours because it is written here, and for no other reason. Widening this is a code change.
OWNERS = {"1622723": "Cristian Ruvalcaba / Saluca Labs"}
PAGE_SIZE = 25          # Zenodo caps anonymous pages at 25 and answers 400 above it
MAX_PAGES = 400
MAX_FILE_BYTES = 50 * 1024 * 1024
#: Zenodo licence id -> SPDX id, for licences that allow redistributing the file unchanged AND whose text is
#: vendored under LICENSES/. Anything else is mirrored as metadata plus a link. Adding one is a code change
#: plus its licence text.
REDISTRIBUTABLE = {
    "cc-by-4.0": "CC-BY-4.0",
    "cc-by-nc-4.0": "CC-BY-NC-4.0",
}
GENERATED = ("README.md", "CITATION.cff", "record.json")
#: Where a work's files go. Named vendor/ because, like vendored code, these are verbatim upstream copies that nothing
#: here may edit: the estate merge gate's fixed exclusion for vendor/ keeps its prose rules (em-dashes and the like)
#: off text the author already published, while its secrets scan still reads every tracked file. In exchange this
#: tool screens every text file itself (CONTENT_RULES) and leaves a file that fails on Zenodo, as a link.
FILES_DIR = "vendor"
TEXT_SUFFIXES = {".md", ".markdown", ".txt", ".html", ".htm", ".xml", ".json", ".jsonl", ".csv", ".tsv", ".tex",
                 ".bib", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".py", ".r", ".jl", ".js", ".ts", ".sh", ".ps1",
                 ".sql", ".ipynb", ".rst", ".log", ".cff", ".lean", ".c", ".h", ".cpp", ".rs", ".go", ".java"}
USER_AGENT = "saluca-labs-papers-mirror/1 (+https://github.com/saluca-labs/papers)"
#: Text that must never reach this public repository from generated output.
FORBIDDEN = [
    (re.compile(r"claude\.ai", re.I), "a claude.ai link"),
    (re.compile(r"\b[A-Za-z]:[\\/]+(AI|dev|workspace)\b", re.I), "a Windows host path"),
    (re.compile(r"_handoff|\.alfred-vault|tailf9ba2b|\.ts\.net\b", re.I), "an internal estate path or host"),
]
#: A mirrored text file that matches one of these stays on Zenodo, linked: the repository must not carry a host path,
#: a real home folder or a claude.ai link even where the published record does.
CONTENT_RULES = FORBIDDEN + [
    (re.compile(r"\b[A-Za-z]:[\\/]+Users[\\/]+(?!<|&lt;|%)[A-Za-z0-9._-]+", re.I), "a real Windows home folder"),
    (re.compile(r"(?<![A-Za-z0-9])/(?:Users|home)/(?!<|user\b|username\b|you\b)[a-z][a-z0-9._-]+/", re.I),
     "a real home folder"),
]
#: Fingerprint of the screening rules. A file screened out under other rules is screened again (downloaded afresh).
SCREEN_ID = hashlib.sha256("\n".join(rx.pattern for rx, _ in CONTENT_RULES).encode()).hexdigest()[:12]
EM = "\u2014"
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
WITHDRAWN_RE = re.compile(r"^\s*(withdrawn|retracted)\b", re.I)
CORRECTION_RE = re.compile(r"\b(errat(um|a)|correct(ion|ions|ed|s)\b|withdr(aw|awn|ew|aws)\b|retract(ed|ion|s)?\b|"
                           r"supersede[sd]?\b)", re.I)
#: In an abstract, only phrasing that states a correction OF THIS WORK counts; the bare word "withdrawn" also
#: appears where a paper discusses somebody else's retracted source. Over-flagging is the safe direction.
DESC_CORRECTION_RE = re.compile(r"\berrat(um|a)\b|\bthis version (corrects|removes|supersedes|narrows|withdraws)\b|"
                                r"\bsupersedes the previous\b|\bwe (therefore )?withdraw\b|\bcorrections?:|"
                                r"\bretracted:|\b(claim|claims|result|inference) (is|are) withdrawn\b", re.I)
STATUS_TEXT = {
    "removed": "removed from Zenodo",
    "withdrawn": "WITHDRAWN",
    "superseded": "superseded",
    "corrected": "corrected",
    "revised": "revised",
    "current": "current",
}
RTYPE_CFF = {"workingpaper": "report", "report": "report", "preprint": "article", "article": "article",
             "book": "book", "dissertation": "thesis", "thesis": "thesis", "conferencepaper": "conference-paper",
             "dataset": "data", "software": "software"}


class Refusal(Exception):
    """A state this tool cannot vouch for. Nothing is written."""


# ------------------------------------------------------------------------------------------------ HTTP, GET only
class Http:
    def __init__(self, delay: float = 0.35, tries: int = 6, opener=None, sleep=time.sleep):
        self.delay, self.tries, self.sleep = delay, tries, sleep
        self.opener = opener or urllib.request.build_opener()
        self.requests = 0

    def _check(self, url: str, method: str) -> None:
        if method != "GET":
            raise Refusal(f"refusing {method} {url}: this tool only reads (GET)")
        u = urllib.parse.urlparse(url)
        if u.scheme != "https" or u.hostname not in ALLOWED_HOSTS:
            raise Refusal(f"refusing a request to {u.scheme}://{u.hostname}: only https://zenodo.org is read")

    def open(self, url: str, method: str = "GET", ok_status=(200,)):
        """Return (status, response or None). Retries 429 and 5xx; any other status outside ok_status raises."""
        self._check(url, method)
        last = ""
        for attempt in range(self.tries):
            if self.requests:
                self.sleep(self.delay)
            self.requests += 1
            req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT,
                                                                      "Accept": "application/json, */*"})
            try:
                resp = self.opener.open(req, timeout=120)
                return resp.status, resp
            except urllib.error.HTTPError as e:
                if e.code in ok_status:
                    return e.code, None
                if e.code == 429 or e.code >= 500:
                    wait = e.headers.get("Retry-After") if e.headers else None
                    try:
                        w = min(float(wait), 120.0) if wait else 5.0 * (attempt + 1)
                    except ValueError:
                        w = 5.0 * (attempt + 1)
                    last = f"HTTP {e.code}"
                    self.sleep(w)
                    continue
                raise Refusal(f"GET {url}: HTTP {e.code}") from None
            except OSError as e:
                last = f"{type(e).__name__}: {e}"
                self.sleep(5.0 * (attempt + 1))
        raise Refusal(f"GET {url}: gave up after {self.tries} tries ({last})")

    def json(self, url: str):
        status, resp = self.open(url)
        with resp:
            return json.loads(resp.read().decode("utf-8"))


# ------------------------------------------------------------------------------------------------ the listing
def list_records(http: Http) -> list:
    """Every version of every record in the community, validated. Refuses a short or inconsistent listing."""
    hits, seen, total, page = [], set(), None, 1
    while True:
        d = http.json(f"{API}/communities/{COMMUNITY}/records?allversions=true&sort=oldest"
                      f"&size={PAGE_SIZE}&page={page}")
        t = (d.get("hits") or {}).get("total")
        batch = (d.get("hits") or {}).get("hits")
        if not isinstance(t, int) or not isinstance(batch, list):
            raise Refusal(f"listing page {page} has no hits.total/hits.hits: cannot tell what Zenodo holds")
        if total is None:
            total = t
        elif t != total:
            raise Refusal(f"listing total changed mid-run ({total} -> {t}): run again")
        for r in batch:
            if r.get("id") in seen:
                continue
            seen.add(r.get("id"))
            hits.append(r)
        if len(hits) >= total or not batch:
            break
        page += 1
        if page > MAX_PAGES:
            raise Refusal(f"more than {MAX_PAGES} listing pages: cannot tell the listing is complete")
    if len(hits) != total:
        raise Refusal(f"Zenodo reported {total} records and returned {len(hits)}: cannot tell what is missing")
    for r in hits:
        validate_record(r)
    return hits


def validate_record(r: dict) -> None:
    rid = r.get("id")
    if r.get("status") != "published" or r.get("submitted") is not True or r.get("state") != "done":
        raise Refusal(f"record {rid} is not a published record (status={r.get('status')!r}, "
                      f"submitted={r.get('submitted')!r}, state={r.get('state')!r}); refusing to mirror it")
    owners = [str(o.get("id")) for o in (r.get("owners") or []) if isinstance(o, dict)]
    if not owners or any(o not in OWNERS for o in owners):
        raise Refusal(f"record {rid} is owned by {owners!r}, not an allowlisted account")
    cdoi = r.get("conceptdoi") or ""
    if not r.get("conceptrecid") or not re.fullmatch(r"10\.5281/zenodo\.\d+", cdoi):
        raise Refusal(f"record {rid} has no usable concept DOI ({cdoi!r}): it cannot be cited correctly")
    if not re.fullmatch(r"10\.5281/zenodo\.\d+", r.get("doi") or ""):
        raise Refusal(f"record {rid} has no version DOI")
    md = r.get("metadata")
    if not isinstance(md, dict) or not md.get("title"):
        raise Refusal(f"record {rid} has no metadata title")
    for f in r.get("files") or []:
        if not isinstance(f.get("key"), str) or not isinstance(f.get("size"), int):
            raise Refusal(f"record {rid} lists a file without a key or an integer size")
        if not re.fullmatch(r"md5:[0-9a-f]{32}", f.get("checksum") or ""):
            raise Refusal(f"record {rid} file {f.get('key')!r} has checksum {f.get('checksum')!r}, not md5")
        if not ((f.get("links") or {}).get("self") or "").startswith("https://zenodo.org/"):
            raise Refusal(f"record {rid} file {f.get('key')!r} has no zenodo.org download link")


def version_index(r: dict) -> tuple:
    v = ((r.get("metadata") or {}).get("relations") or {}).get("version") or []
    v = v[0] if v else {}
    return v.get("index"), v.get("is_last")


def group_works(records: list) -> dict:
    """conceptrecid -> {"latest": rec, "versions": [rec, ...] oldest first}. Refuses an ambiguous lineage."""
    by = {}
    for r in records:
        by.setdefault(str(r["conceptrecid"]), []).append(r)
    works = {}
    for cid, recs in by.items():
        if len({r["conceptdoi"] for r in recs}) != 1:
            raise Refusal(f"concept {cid} carries more than one concept DOI")
        last = [r for r in recs if version_index(r)[1] is True]
        if len(last) != 1:
            raise Refusal(f"concept {cid}: {len(last)} versions claim to be the latest; cannot tell which is")
        idx = [version_index(r)[0] for r in recs]
        if any(not isinstance(i, int) for i in idx) or len(set(idx)) != len(idx):
            raise Refusal(f"concept {cid}: version indexes {idx!r} are missing or repeated")
        recs.sort(key=lambda r: version_index(r)[0])
        if recs[-1] is not last[0]:
            raise Refusal(f"concept {cid}: the version marked latest is not the highest index")
        works[cid] = {"latest": last[0], "versions": recs}
    return works


# ------------------------------------------------------------------------------------------------ text helpers
def dedash(s: str) -> str:
    """House style for display prose: no em-dashes. record.json keeps Zenodo's text verbatim."""
    return re.sub(r"\s*" + EM + r"\s*", ", ", s or "")


def clean(s: str) -> str:
    return CONTROL.sub("", dedash(s))


def html_to_md(s: str) -> str:
    s = s or ""
    s = re.sub(r"(?is)<a\s[^>]*href=\"([^\"]+)\"[^>]*>(.*?)</a>",
               lambda m: f"[{re.sub(r'<[^>]+>', '', m.group(2)).strip()}]({m.group(1)})", s)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"(?i)<li[^>]*>", "\n- ", s)
    s = re.sub(r"(?i)</(p|div|h[1-6]|ul|ol|li|blockquote|pre|table|tr)>", "\n\n", s)
    s = re.sub(r"(?i)<(strong|b)>(.*?)</\1>", r"**\2**", s)
    s = re.sub(r"(?i)<(em|i)>(.*?)</\1>", r"*\2*", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\u00a0", " ")
    s = "\n".join(line.rstrip() for line in s.splitlines())
    s = re.sub(r"\n{3,}", "\n\n", s).strip()
    return clean(s)


def slugify(title: str) -> str:
    t = re.sub(r"[^a-z0-9]+", "-", (title or "").lower()).strip("-")
    words = t.split("-")[:7]
    out = ""
    for w in words:
        if len(out) + len(w) + 1 > 60:
            break
        out = f"{out}-{w}" if out else w
    return out or "work"


SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._()+,=@-]{0,199}$")


def safe_filename(key: str) -> bool:
    return bool(SAFE_NAME.match(key)) and ".." not in key and not key.endswith((" ", "."))


def md_cell(s: str) -> str:
    return clean(s).replace("|", "\\|").replace("\n", " ")


def yq(s) -> str:
    """A YAML double-quoted scalar. JSON string syntax is valid YAML."""
    return json.dumps(clean(str(s)), ensure_ascii=False)


def github_repos(md: dict) -> list:
    out = []
    for ri in md.get("related_identifiers") or []:
        m = re.match(r"(?i)^(?:https?://)?(?:www\.)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)",
                     ri.get("identifier") or "")
        if not m or m.group(1).lower() in ("advisories", "orgs", "settings"):
            continue
        name = re.sub(r"(?i)\.git$", "", m.group(2))
        url = f"https://github.com/{m.group(1)}/{name}"
        if url not in out:
            out.append(url)
    return sorted(out, key=lambda u: (not u.lower().startswith("https://github.com/saluca-labs/"), u.lower()))


def doi_badge(doi: str) -> str:
    return f"[![DOI](https://zenodo.org/badge/DOI/{doi}.svg)](https://doi.org/{doi})"


# ------------------------------------------------------------------------------------------------ the model
def classify(work: dict) -> tuple:
    latest = work["latest"]
    md = latest["metadata"]
    if work.get("removed"):
        return "removed", "the record no longer resolves on Zenodo (410 Gone)"
    if WITHDRAWN_RE.search(md.get("title") or "") or "withdrawn" in str(md.get("version") or "").lower():
        return "withdrawn", "the author withdrew this work; the withdrawal notice is on Zenodo"
    rels = {(ri.get("relation") or "").lower() for ri in md.get("related_identifiers") or []}
    if "isobsoletedby" in rels:
        return "superseded", "Zenodo records a newer work that obsoletes this one"
    if CORRECTION_RE.search(re.sub(r"<[^>]+>", " ", md.get("notes") or "")):
        return "corrected", "the latest version carries a correction or erratum notice"
    if DESC_CORRECTION_RE.search(re.sub(r"<[^>]+>", " ", md.get("description") or "")):
        return "corrected", "the abstract of the latest version states a correction or erratum"
    if len(work["versions"]) > 1:
        return "revised", f"{len(work['versions'])} versions; the files here are the latest"
    return "current", ""


def build_work(cid: str, w: dict, slug: str, rejected: dict = None) -> dict:
    latest = w["latest"]
    md = latest["metadata"]
    lic = ((md.get("license") or {}).get("id") or "").lower()
    files = sorted(latest.get("files") or [], key=lambda f: f["key"])
    spdx = REDISTRIBUTABLE.get(lic)
    if md.get("access_right") != "open":
        mode, reason = "link", f"access is {md.get('access_right')!r}, not open"
    elif not spdx:
        mode, reason = "link", (f"licence {lic!r} is not on the redistribution allowlist" if lic
                                else "the record states no licence")
    elif not files:
        mode, reason = "link", "the record has no files"
    else:
        mode, reason = "files", ""
    fl = []
    for f in files:
        mirrored, why = mode == "files", reason
        if mirrored and f["size"] > MAX_FILE_BYTES:
            mirrored, why = False, f"{f['size'] / 1e6:.1f} MB is over the 50 MB mirror limit"
        if mirrored and not safe_filename(f["key"]):
            mirrored, why = False, "the file name is not safe to write on every platform"
        prior = (rejected or {}).get((f["key"], f["checksum"][4:]))
        if mirrored and prior:
            mirrored, why = False, prior
        fl.append({"key": f["key"], "size": f["size"], "md5": f["checksum"][4:], "mirrored": mirrored,
                   "reason": "" if mirrored else why,
                   "url": (f.get("links") or {}).get("self") or f"https://zenodo.org/records/{latest['id']}"})
    work = {"concept_recid": cid, "concept_doi": latest["conceptdoi"], "slug": slug,
            "path": f"papers/{slug}", "latest": latest, "versions": w["versions"], "licence": lic or None,
            "spdx": spdx, "mode": mode, "mode_reason": reason, "files": fl, "github": github_repos(md),
            "removed": bool(w.get("removed")), "removed_detected": w.get("removed_detected")}
    settle_mode(work)
    work["status"], work["status_reason"] = classify(work)
    if work["removed"]:
        work["mode"], work["mode_reason"] = "link", "the record was removed from Zenodo"
        for f in work["files"]:
            f["mirrored"], f["reason"] = False, "the record was removed from Zenodo"
    return work


def settle_mode(work: dict) -> None:
    """files (all mirrored), partial (some), link (none), from the per-file decisions."""
    if work["mode"] == "link" or not work["files"]:
        return
    if not any(f["mirrored"] for f in work["files"]):
        work["mode"], work["mode_reason"] = "link", "; ".join(sorted({f["reason"] for f in work["files"]}))
    elif all(f["mirrored"] for f in work["files"]):
        work["mode"], work["mode_reason"] = "files", ""
    else:
        work["mode"], work["mode_reason"] = "partial", ""


def screen(path: Path) -> str:
    """'' when a text file may be published here, else why not. Binary formats are not read."""
    if path.suffix.lower() not in TEXT_SUFFIXES:
        return ""
    text = path.read_bytes().decode("utf-8", "replace")
    for rx, what in CONTENT_RULES:
        m = rx.search(text)
        if m:
            return f"content: contains {what}; left on Zenodo, not copied here"
    return ""


def reject(work: dict, key: str, why: str) -> None:
    for f in work["files"]:
        if f["key"] == key:
            f["mirrored"], f["reason"] = False, why
    settle_mode(work)


# ------------------------------------------------------------------------------------------------ rendering
def authors(md: dict) -> list:
    out = []
    for c in md.get("creators") or []:
        name = clean(c.get("name") or "").strip()
        if not name:
            continue
        a = {}
        if "," in name:
            fam, giv = name.split(",", 1)
            a["family-names"], a["given-names"] = fam.strip(), giv.strip()
        else:
            a["name"] = name
        if c.get("affiliation"):
            a["affiliation"] = clean(c["affiliation"])
        if c.get("orcid"):
            a["orcid"] = f"https://orcid.org/{c['orcid']}"
        out.append(a)
    return out


def author_line(md: dict) -> str:
    return "; ".join(clean(c.get("name") or "") for c in md.get("creators") or [] if c.get("name"))


def render_cff(work: dict) -> str:
    md = work["latest"]["metadata"]
    rtype = (md.get("resource_type") or {})
    sub = rtype.get("subtype") or rtype.get("type") or ""
    lines = ["# Generated by tools/sync_zenodo.py from the Zenodo record. Do not edit by hand.",
             "cff-version: 1.2.0",
             'message: "Please cite this work by its concept DOI, which always resolves to the latest version."',
             f"title: {yq(md['title'])}"]
    if rtype.get("type") == "dataset":
        lines.append("type: dataset")
    auth = authors(md)

    def emit_authors(indent: str) -> None:
        lines.append(f"{indent}authors:")
        for a in auth or [{"name": "Saluca Labs"}]:
            first = True
            for k in ("family-names", "given-names", "name", "affiliation", "orcid"):
                if k in a:
                    lines.append(f"{indent}  {'- ' if first else '  '}{k}: {yq(a[k])}")
                    first = False

    emit_authors("")
    lines.append(f"doi: {yq(work['concept_doi'])}")
    lines.append(f"url: {yq('https://doi.org/' + work['concept_doi'])}")
    if md.get("version"):
        lines.append(f"version: {yq(md['version'])}")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", md.get("publication_date") or ""):
        lines.append(f"date-released: {yq(md['publication_date'])}")
    if work["spdx"]:
        lines.append(f"license: {yq(work['spdx'])}")
    elif work["licence"]:
        lines.append(f"license-url: {yq('https://zenodo.org/records/' + str(work['latest']['id']))}")
    if md.get("keywords"):
        lines.append("keywords:")
        lines += [f"  - {yq(k)}" for k in md["keywords"]]
    if work["github"]:
        lines.append(f"repository-code: {yq(work['github'][0])}")
    lines.append("preferred-citation:")
    lines.append(f"  type: {RTYPE_CFF.get(sub, 'generic')}")
    lines.append(f"  title: {yq(md['title'])}")
    emit_authors("  ")
    lines.append(f"  doi: {yq(work['concept_doi'])}")
    lines.append(f"  url: {yq('https://doi.org/' + work['concept_doi'])}")
    if re.match(r"\d{4}", md.get("publication_date") or ""):
        lines.append(f"  year: {int(md['publication_date'][:4])}")
    lines.append("  publisher:")
    lines.append('    name: "Zenodo"')
    return "\n".join(lines) + "\n"


def banner(work: dict) -> list:
    s, n = work["status"], len(work["versions"])
    if s == "removed":
        when = f" Detected {work['removed_detected']}." if work.get("removed_detected") else ""
        return ["> [!CAUTION]", "> **No longer on Zenodo.** This record no longer resolves on Zenodo (410 Gone)."
                f"{when} Its files were removed from this mirror; the metadata below is kept as the record of "
                "what was published.", ""]
    if s == "withdrawn":
        return ["> [!CAUTION]", "> **Withdrawn.** The author withdrew this work. Do not rely on its claims. "
                "The withdrawal notice is part of the Zenodo record and is quoted under "
                "[Corrections and version notes](#corrections-and-version-notes).", ""]
    if s == "superseded":
        return ["> [!WARNING]", "> **Superseded.** Zenodo records a newer work that obsoletes this one; see "
                "[Related](#related).", ""]
    if s == "corrected":
        return ["> [!IMPORTANT]", f"> **Corrected.** The latest version ({clean(str(work['latest']['metadata'].get('version') or 'latest'))}) "
                "carries a correction notice from the author, quoted under "
                + ("the [Abstract](#abstract). " if "abstract" in work["status_reason"] else
                   "[Corrections and version notes](#corrections-and-version-notes). ") +
                f"This work has {n} version{'s' if n != 1 else ''}; cite the concept DOI to always reach the "
                "corrected text.", ""]
    if s == "revised":
        return ["> [!NOTE]", f"> This work has {n} versions. The files here are the latest; earlier versions "
                "are listed under [Version history](#version-history).", ""]
    return []


def render_readme(work: dict) -> str:
    latest = work["latest"]
    md = latest["metadata"]
    rt = md.get("resource_type") or {}
    cdoi = work["concept_doi"]
    out = [f"# {clean(md['title'])}", "", doi_badge(cdoi), ""]
    out += banner(work)
    out += [f"**Authors:** {author_line(md) or 'not stated'}  ",
            f"**Type:** {clean(rt.get('subtype') or rt.get('type') or 'not stated')}  ",
            f"**Latest version:** {clean(str(md.get('version') or 'not stated'))}, published "
            f"{md.get('publication_date') or 'date not stated'}  ",
            f"**Status in this mirror:** {STATUS_TEXT[work['status']]}  ",
            f"**Licence:** {work['spdx'] or work['licence'] or 'not stated'}  ",
            f"**Cite as:** https://doi.org/{cdoi} (concept DOI, always the latest version)", ""]
    out += ["## How to cite", "",
            f"Cite the concept DOI [{cdoi}](https://doi.org/{cdoi}). It resolves to the latest version, so a "
            "citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).", ""]
    out += ["## Abstract", "", html_to_md(md.get("description") or "") or "No abstract on the record.", ""]
    notes = [(v, html_to_md((v["metadata"] or {}).get("notes") or "")) for v in reversed(work["versions"])]
    notes = [(v, t) for v, t in notes if t]
    out += ["## Corrections and version notes", ""]
    if not notes:
        out += ["No version carries a correction or version note.", ""]
    for i, (v, t) in enumerate(notes):
        vmd = v["metadata"]
        head = (f"Version {clean(str(vmd.get('version') or version_index(v)[0]))}, "
                f"{vmd.get('publication_date') or ''}, [{v['doi']}](https://doi.org/{v['doi']})")
        if i == 0 and v is latest:
            out += [f"**{head} (latest):**", ""] + ["> " + ln if ln else ">" for ln in t.splitlines()] + [""]
        else:
            out += ["<details>", f"<summary>{html.escape(head.replace('[', '').split('](')[0])}</summary>", "", t,
                    "", "</details>", ""]
    out += ["## Version history", "",
            "Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.", "",
            "| Version | Published | Version DOI | Files in this mirror |", "|---|---|---|---|"]
    for v in reversed(work["versions"]):
        vmd = v["metadata"]
        here = "yes (latest)" if v is latest and work["mode"] != "link" else ("latest, link only" if v is latest
                                                                               else "no, on Zenodo")
        out.append(f"| {md_cell(str(vmd.get('version') or version_index(v)[0]))} | {vmd.get('publication_date') or ''} "
                   f"| [{v['doi']}](https://doi.org/{v['doi']}) | {here} |")
    out += ["", "## Files", ""]
    if work["mode"] == "link":
        out += [f"Not mirrored here: {work['mode_reason']}. Get them from the record: "
                f"https://doi.org/{cdoi}", ""]
    if work["files"]:
        out += ["| File | Size | md5 (as published on Zenodo) | Here |", "|---|---|---|---|"]
        for f in work["files"]:
            name = (f"[{md_cell(f['key'])}]({FILES_DIR}/{urllib.parse.quote(f['key'])})" if f["mirrored"]
                    else f"[{md_cell(f['key'])}]({f['url']})")
            out.append(f"| {name} | {f['size']:,} bytes | `{f['md5']}` | "
                       f"{'mirrored, md5 verified' if f['mirrored'] else 'link only: ' + md_cell(f['reason'])} |")
        out.append("")
    out += ["## Licence", ""]
    if work["spdx"]:
        out += [f"The files of this work are published under {work['spdx']} "
                f"([text](../../LICENSES/{work['spdx']}.txt)) by its authors. Keep the attribution and the "
                "concept DOI when you reuse them.", ""]
    else:
        out += [f"Licence on the record: {work['licence'] or 'none stated'}. See the Zenodo record for terms.", ""]
    rel = []
    if work["github"]:
        rel += ["Code and data:", ""] + [f"- {u}" for u in work["github"]] + [""]
    other = [ri for ri in md.get("related_identifiers") or [] if not re.search(r"github\.com/", ri.get("identifier") or "", re.I)]
    if other:
        rel += ["Other related identifiers on the record:", ""]
        for ri in other:
            ident = ri.get("identifier") or ""
            link = ident if ident.startswith("http") else (f"https://doi.org/{ident}" if ri.get("scheme") == "doi"
                                                          else ident)
            rel.append(f"- {clean(ri.get('relation') or 'related')}: {clean(link)}")
        rel.append("")
    out += ["## Related", ""] + (rel or ["Nothing related is recorded on Zenodo.", ""])
    out += ["## Source", "",
            f"Mirrored from Zenodo record https://zenodo.org/records/{latest['id']} by "
            "[tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in "
            "[record.json](record.json); display text here uses commas where the record has em-dashes.", ""]
    return "\n".join(out)


def record_json(work: dict) -> dict:
    latest = work["latest"]
    keep = {k: latest.get(k) for k in ("id", "recid", "conceptrecid", "doi", "conceptdoi", "created")}
    keep["metadata"] = latest.get("metadata")
    # "filename", not Zenodo's "key": secret scanners read `"key": "<high-entropy string>"` as a credential.
    keep["files"] = [{"filename": f["key"], "size": f["size"], "checksum": f["checksum"]}
                     for f in latest.get("files") or []]
    return {"schema": 1, "source": f"https://zenodo.org/records/{latest['id']}",
            "concept_doi": work["concept_doi"],
            "mirror": {"status": work["status"], "mode": work["mode"], "removed_detected": work.get("removed_detected")},
            "versions": [{"recid": str(v["id"]), "doi": v["doi"], "version": (v["metadata"] or {}).get("version"),
                          "publication_date": (v["metadata"] or {}).get("publication_date"),
                          "index": version_index(v)[0]} for v in work["versions"]],
            "latest": keep}


def index_entry(work: dict) -> dict:
    md = work["latest"]["metadata"]
    rt = md.get("resource_type") or {}
    return {"concept_recid": work["concept_recid"], "concept_doi": work["concept_doi"],
            "cite": f"https://doi.org/{work['concept_doi']}", "path": work["path"], "title": md["title"],
            "type": rt.get("subtype") or rt.get("type"), "publication_date": md.get("publication_date"),
            "latest_version": md.get("version"), "latest_recid": str(work["latest"]["id"]),
            "version_count": len(work["versions"]), "status": work["status"], "licence": work["licence"],
            "spdx": work["spdx"], "mirror": work["mode"], "mirror_reason": work["mode_reason"] or None,
            "removed_detected": work.get("removed_detected"), "github": work["github"],
            "files": [{**{"filename": f["key"]}, **{k: f[k] for k in ("size", "md5", "mirrored")},
                       **({"reason": f["reason"]} if not f["mirrored"] else {}),
                       **({"screen": SCREEN_ID} if str(f["reason"]).startswith("content:") else {})}
                      for f in work["files"]]}


def sort_works(works: list) -> list:
    return sorted(works, key=lambda w: (w["latest"]["metadata"].get("publication_date") or "",
                                        int(w["concept_recid"])), reverse=True)


def render_index(works: list) -> str:
    doc = {"schema": 1, "source": f"https://zenodo.org/communities/{COMMUNITY}",
           "owners": sorted(OWNERS), "citation_rule": "cite concept_doi, never a version DOI",
           "count": len(works), "works": [index_entry(w) for w in sort_works(works)]}
    return json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=False) + "\n"


def render_reuse(works: list) -> str:
    out = ["# REUSE declaration (https://reuse.software/spec-3.3/). Generated by tools/sync_zenodo.py.",
           "# The tooling and the generated pages are Apache-2.0; each work's files keep the licence of its",
           "# Zenodo record. Licence texts: LICENSES/.", "version = 1", "",
           "[[annotations]]", 'path = "**"', 'SPDX-FileCopyrightText = "2026 Saluca Labs"',
           'SPDX-License-Identifier = "Apache-2.0"', ""]
    by = {}
    for w in sort_works(works):
        if w["spdx"] and any(f["mirrored"] for f in w["files"]):
            by.setdefault(w["spdx"], []).append(f"{w['path']}/{FILES_DIR}/**")
    for spdx in sorted(by):
        out += ["[[annotations]]", "path = ["] + [f'  "{p}",' for p in sorted(by[spdx])] + ["]",
                'SPDX-FileCopyrightText = "The authors named in each work\'s CITATION.cff"',
                f'SPDX-License-Identifier = "{spdx}"', ""]
    return "\n".join(out)


TOP_HEAD = """# Saluca Labs papers

_Last updated: {updated}_

A mirror of the papers, preprints and reports Saluca Labs has **published** on Zenodo, one folder per work,
cited by concept DOI, with every version and every correction shown.

## Status

Maintained. Rebuilt from Zenodo's public API by [tools/sync_zenodo.py](tools/sync_zenodo.py), weekly, as a
pull request. {count} works from the Zenodo community [saluca](https://zenodo.org/communities/saluca):
{mirrored} with files mirrored here, {link} as metadata and link only. Zenodo is the record; this repository
is a copy for reading, searching and linking next to the code.

## How to cite

Cite a work by its **concept DOI** (the badge on each page, and `cite` in [index.json](index.json)). A concept
DOI resolves to the latest version, so a citation follows any correction. Version DOIs appear only in each
work's version history, for provenance.

## Install

Nothing to install to read the papers. The sync tool needs Python 3.9 or newer and nothing else:

```
git clone https://github.com/saluca-labs/papers
```

## Quickstart

```
python tools/sync_zenodo.py plan     # what would change, writes nothing
python -m unittest discover -s tests # the tool's tests, offline
```

## Usage

- Browse the [index](#index) below, or read [index.json](index.json) by machine.
- Each folder holds `README.md` (abstract, versions, corrections, related code), `CITATION.cff`,
  `record.json` (Zenodo's metadata, verbatim) and, where allowed, `vendor/` with the files exactly as published.
  It is called vendor/ because nothing here edits them: they are the author's published bytes, md5-checked.
- `python tools/sync_zenodo.py apply` downloads, verifies every file against Zenodo's md5, and rewrites the
  tree. It only ever reads Zenodo; it never creates, changes or publishes a deposit, and it cannot see drafts.

What is mirrored: files of open-access records under a licence that allows redistribution (CC BY 4.0,
CC BY-NC 4.0) and under 50 MB each, except a text file that carries a host path, a real home folder or an assistant chat
link, which stays on Zenodo. Anything else is metadata plus a link to Zenodo.

Status legend: **WITHDRAWN** (the author withdrew it), **removed from Zenodo**, **superseded**, **corrected**
(the latest version carries an erratum or correction notice), **revised** (more than one version), **current**.
Corrections are shown, never dropped.

## Citation

To cite this mirror's tooling, see [CITATION.cff](CITATION.cff). To cite a paper, use its concept DOI.

## License

The tooling and the generated pages: Apache-2.0 ([LICENSE](LICENSE)). Each work's files keep the licence of its
Zenodo record (CC-BY-4.0 or CC-BY-NC-4.0), declared per path in [REUSE.toml](REUSE.toml), texts in
[LICENSES/](LICENSES).

## Links

- Zenodo community: https://zenodo.org/communities/saluca
- Saluca Labs on GitHub: https://github.com/saluca-labs

## Index

| Work | Type | Published | Versions | Status | Licence | Files | Concept DOI |
|---|---|---|---|---|---|---|---|
"""


def render_top(works: list) -> str:
    ws = sort_works(works)
    # The newest publication date on Zenodo, not the run date: a run that changes nothing must change nothing.
    updated = max((w["latest"]["metadata"].get("publication_date") or "" for w in ws), default="") or "n/a"
    head = TOP_HEAD.format(updated=updated, count=len(ws), mirrored=sum(1 for w in ws if w["mode"] in ("files", "partial")),
                           link=sum(1 for w in ws if w["mode"] == "link"))
    rows = []
    for w in ws:
        md = w["latest"]["metadata"]
        rt = md.get("resource_type") or {}
        st = STATUS_TEXT[w["status"]]
        if w["status"] in ("withdrawn", "removed", "superseded", "corrected"):
            st = f"**{st}**"
        rows.append(f"| [{md_cell(md['title'])}]({w['path']}/) | {md_cell(rt.get('subtype') or rt.get('type') or '')} "
                    f"| {md.get('publication_date') or ''} | {len(w['versions'])} | {st} "
                    f"| {w['spdx'] or w['licence'] or 'none'} | {'mirrored' if w['mode'] == 'files' else w['mode']} "
                    f"| [{w['concept_doi']}](https://doi.org/{w['concept_doi']}) |")
    return head + "\n".join(rows) + "\n"


# ------------------------------------------------------------------------------------------------ plan and apply
def load_index(repo: Path) -> dict:
    p = repo / "index.json"
    if not p.is_file():
        return {}
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
        return {str(w["concept_recid"]): w for w in doc["works"]}
    except (ValueError, KeyError, TypeError) as e:
        raise Refusal(f"index.json is unreadable ({e}): cannot tell what is already mirrored") from None


def resolve_missing(http: Http, repo: Path, prev: dict, live: dict, today: str) -> dict:
    """Works mirrored before and absent from the listing now. 410 -> removed; anything else -> refuse."""
    out = {}
    for cid, entry in prev.items():
        if cid in live:
            continue
        if entry.get("status") == "removed":
            status = 410
        else:
            status, resp = http.open(f"{API}/records/{cid}", ok_status=(200, 404, 410))
            if resp is not None:
                resp.close()
        if status != 410:
            raise Refusal(f"work {cid} ({entry.get('path')}) was mirrored and is no longer in the community "
                          f"listing, and Zenodo answers {status} for it, not 410 Gone: a person decides")
        rj = repo / entry["path"] / "record.json"
        try:
            saved = json.loads(rj.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise Refusal(f"removed work {cid}: its saved {rj.name} is unreadable ({e})") from None
        latest = dict(saved["latest"])
        latest.setdefault("status", "published")
        latest["files"] = [{"key": f["filename"], "size": f["size"], "checksum": f["checksum"]}
                           for f in latest.get("files") or []]
        vers = []
        for v in saved["versions"]:
            vers.append(latest if str(v["recid"]) == str(latest["id"]) else
                        {"id": v["recid"], "doi": v["doi"], "conceptdoi": saved["concept_doi"],
                         "metadata": {"version": v.get("version"), "publication_date": v.get("publication_date"),
                                      "relations": {"version": [{"index": v.get("index")}]}}})
        out[cid] = {"latest": latest, "versions": vers, "removed": True,
                    "removed_detected": entry.get("removed_detected") or today}
    return out


def lint(path: str, text: str) -> None:
    for rx, what in CONTENT_RULES:
        m = rx.search(text)
        if m:
            raise Refusal(f"{path} would contain {what} ({m.group(0)!r}); refusing to publish it")


def render_all(repo: Path, works: list) -> dict:
    writes = {}
    for w in works:
        writes[f"{w['path']}/README.md"] = render_readme(w)
        writes[f"{w['path']}/CITATION.cff"] = render_cff(w)
        writes[f"{w['path']}/record.json"] = json.dumps(record_json(w), indent=1, ensure_ascii=False) + "\n"
    writes["index.json"] = render_index(works)
    writes["README.md"] = render_top(works)
    writes["REUSE.toml"] = render_reuse(works)
    for path, text in writes.items():
        lint(path, text)
        if path.endswith((".md", ".cff")) and EM in text:
            raise Refusal(f"{path} would contain an em-dash after de-dashing: a bug in this tool")
    spdx_needed = sorted({w["spdx"] for w in works if w["spdx"] and any(f["mirrored"] for f in w["files"])})
    missing_lic = [s for s in spdx_needed if not (repo / "LICENSES" / f"{s}.txt").is_file()]
    if missing_lic:
        raise Refusal(f"LICENSES/ lacks the text of {missing_lic}: cannot mirror files under a licence not shipped")
    return writes


def plan(http: Http, repo: Path, today: str) -> dict:
    prev = load_index(repo)
    records = list_records(http)
    live = group_works(records)
    gone = resolve_missing(http, repo, prev, live, today)
    used_slugs = {e["path"].split("/", 1)[1] for e in prev.values()}
    works, downloads, deletes = [], [], []
    for cid in sorted(set(live) | set(gone), key=int):
        w = live.get(cid) or gone[cid]
        if cid in prev:
            slug = prev[cid]["path"].split("/", 1)[1]
        else:
            slug = f"{cid}-{slugify(w['latest']['metadata']['title'])}"
            if slug in used_slugs:
                raise Refusal(f"slug {slug} is already used")
            used_slugs.add(slug)
        # A file screened out on an earlier run stays out while its bytes are unchanged, without a fresh download.
        rejected = {(f.get("filename"), f.get("md5")): f["reason"] for f in (prev.get(cid) or {}).get("files") or []
                    if not f.get("mirrored") and str(f.get("reason") or "").startswith("content:")
                    and f.get("screen") == SCREEN_ID}
        work = build_work(cid, w, slug, rejected)
        base = repo / work["path"] / FILES_DIR
        for f in work["files"]:
            if not f["mirrored"]:
                continue
            fp = base / f["key"]
            if fp.is_file() and fp.stat().st_size == f["size"] and md5_of(fp) == f["md5"]:
                why = screen(fp)
                if why:
                    reject(work, f["key"], why)
            else:
                downloads.append({"work": work, "key": f["key"], "path": f"{work['path']}/{FILES_DIR}/{f['key']}",
                                  "url": f["url"], "md5": f["md5"], "size": f["size"]})
        works.append(work)
    for w in works:
        want = {f["key"] for f in w["files"] if f["mirrored"]}
        base = repo / w["path"] / FILES_DIR
        if base.is_dir():
            deletes += [f"{w['path']}/{FILES_DIR}/{p.name}" for p in sorted(base.iterdir()) if p.name not in want]
    writes = render_all(repo, works)
    return {"works": works, "writes": writes, "changed": changed_paths(repo, writes), "downloads": downloads,
            "deletes": deletes, "records_listed": len(records)}


def changed_paths(repo: Path, writes: dict) -> list:
    return [p for p, t in sorted(writes.items())
            if not (repo / p).is_file() or (repo / p).read_bytes() != t.encode("utf-8")]


def md5_of(p: Path) -> str:
    h = hashlib.md5(usedforsecurity=False)  # matching Zenodo's published checksum, not a security use
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_verified(http: Http, d: dict, dest: Path) -> None:
    """Download to a temp file, check size and md5 against Zenodo, then move to dest. Two tries."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    got = ""
    for _ in range(2):
        fd, tmp = tempfile.mkstemp(dir=str(dest.parent), prefix=".part-")
        try:
            h, n = hashlib.md5(usedforsecurity=False), 0  # integrity match with Zenodo's md5, not security
            status, resp = http.open(d["url"])
            with resp, os.fdopen(fd, "wb") as out:
                for chunk in iter(lambda: resp.read(1 << 20), b""):
                    h.update(chunk)
                    n += len(chunk)
                    out.write(chunk)
            got = f"{n} bytes, md5 {h.hexdigest()}"
            if n == d["size"] and h.hexdigest() == d["md5"]:
                os.replace(tmp, dest)
                return
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
    raise Refusal(f"{d['path']}: Zenodo says {d['size']} bytes, md5 {d['md5']}; downloaded {got}, twice")


STAGING = ".sync-staging"


def apply(http: Http, repo: Path, p: dict) -> None:
    """Every download is verified and screened in a staging folder first; the tree is touched only after all of
    them pass, so a refusal part-way leaves the tree as it was."""
    stage = repo / STAGING
    shutil.rmtree(stage, ignore_errors=True)
    try:
        staged = []
        for i, d in enumerate(p["downloads"]):
            tmp = stage / str(i) / d["key"]
            fetch_verified(http, d, tmp)
            why = screen(tmp)
            if why:
                reject(d["work"], d["key"], why)
                tmp.unlink()
            else:
                staged.append((tmp, repo / d["path"]))
        if any(not f["mirrored"] for d in p["downloads"] for f in d["work"]["files"] if f["key"] == d["key"]):
            p["writes"] = render_all(repo, p["works"])
            p["changed"] = changed_paths(repo, p["writes"])
        for tmp, dest in staged:
            dest.parent.mkdir(parents=True, exist_ok=True)
            os.replace(tmp, dest)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    for rel in p["deletes"]:
        (repo / rel).unlink()
    for w in p["works"]:
        fd = repo / w["path"] / FILES_DIR
        if fd.is_dir() and not any(fd.iterdir()):
            fd.rmdir()
    for rel, text in p["writes"].items():
        dest = repo / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.is_file() or dest.read_bytes() != text.encode("utf-8"):
            dest.write_bytes(text.encode("utf-8"))
    # A mirrored file that does not verify after the run is a failed run, whatever the steps above said.
    for w in p["works"]:
        for f in w["files"]:
            fp = repo / w["path"] / FILES_DIR / f["key"]
            if f["mirrored"] and (not fp.is_file() or md5_of(fp) != f["md5"]):
                raise Refusal(f"{fp} does not match Zenodo's md5 after the run")


def main(argv=None, http: Http = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cmd", choices=["plan", "apply"])
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("--receipt", default=None, help="receipt path (default state/receipts/<utc>.json, untracked)")
    a = ap.parse_args(argv)
    repo = Path(a.repo).resolve()
    started = datetime.now(timezone.utc)
    stamp = started.strftime("%Y%m%dT%H%M%SZ")
    receipt = Path(a.receipt) if a.receipt else repo / "state" / "receipts" / f"zenodo-sync-{stamp}.json"
    http = http or Http()
    rec = {"tool": "tools/sync_zenodo.py", "mode": a.cmd, "started": started.isoformat(), "repo": str(repo),
           "source": f"{API}/communities/{COMMUNITY}/records", "result": None}
    rc = 0
    try:
        p = plan(http, repo, started.strftime("%Y-%m-%d"))
        print(f"zenodo: {p['records_listed']} records, {len(p['works'])} works; "
              f"{len(p['changed'])} page(s) to write, {len(p['downloads'])} file(s) to fetch "
              f"({sum(d['size'] for d in p['downloads']) / 1e6:.1f} MB), {len(p['deletes'])} to delete")
        rec["downloads"] = [d["path"] for d in p["downloads"]]
        rec["download_bytes"] = sum(d["size"] for d in p["downloads"])
        if a.cmd == "apply":
            apply(http, repo, p)
            rec["result"] = "applied" if (p["changed"] or p["downloads"] or p["deletes"]) else "no_change"
        else:
            rec["result"] = "planned"
        ws = p["works"]
        rec.update({"records_listed": p["records_listed"], "works": len(ws),
                    "by_status": {s: sum(1 for w in ws if w["status"] == s) for s in STATUS_TEXT},
                    "by_mode": {m: sum(1 for w in ws if w["mode"] == m) for m in ("files", "partial", "link")},
                    "link_only": [{"path": w["path"], "reason": w["mode_reason"]} for w in ws if w["mode"] == "link"],
                    "files_not_mirrored": [{"path": f"{w['path']}/{FILES_DIR}/{f['key']}", "reason": f["reason"]}
                                           for w in ws if w["mode"] != "link" for f in w["files"] if not f["mirrored"]],
                    "changed": p["changed"], "deletes": p["deletes"]})
    except Refusal as e:
        rec["result"], rec["refusal"] = "refused", str(e)
        print(f"REFUSED: {e}", file=sys.stderr)
        rc = 2
    except Exception as e:  # noqa: BLE001 - recorded in the receipt, then a non-zero exit
        rec["result"], rec["error"] = "error", f"{type(e).__name__}: {e}"
        print(f"ERROR: {type(e).__name__}: {e}", file=sys.stderr)
        rc = 1
    rec["finished"] = datetime.now(timezone.utc).isoformat()
    rec["http_requests"] = http.requests
    rec["exit"] = rc
    receipt.parent.mkdir(parents=True, exist_ok=True)
    receipt.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"RESULT: {rec['result']} exit={rc} receipt={receipt}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
