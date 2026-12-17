"""Offline tests for tools/sync_zenodo.py. A fake Zenodo serves fixtures; no network is used.

Each refusal test asserts the run exits 2 AND that nothing was written, because a refusal that still wrote
half a tree would pass a status check while breaking the mirror.
"""
from __future__ import annotations

import hashlib
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sync_zenodo as z  # noqa: E402

API = "https://zenodo.org/api"
PDF = b"%PDF-1.4 fixture body\n"
PDF2 = b"%PDF-1.4 second version body\n"


def md5(b: bytes) -> str:
    return hashlib.md5(b, usedforsecurity=False).hexdigest()  # fixture checksum, as Zenodo publishes


def rec(rid, cid, idx, last, title="A Paper", version="v1", body=PDF, licence="cc-by-4.0", notes="",
        description="<p>An abstract.</p>", owner="1622723", status="published", key="paper.pdf", size=None,
        checksum=None, related=None):
    return {
        "id": rid, "recid": str(rid), "conceptrecid": str(cid), "doi": f"10.5281/zenodo.{rid}",
        "conceptdoi": f"10.5281/zenodo.{cid}", "created": "2026-09-01T00:00:00+00:00",
        "status": status, "state": "done", "submitted": True, "owners": [{"id": owner}],
        "metadata": {
            "title": title, "publication_date": f"2026-09-{10 + idx:02d}", "description": description,
            "access_right": "open", "creators": [{"name": "Ruvalcaba, Cristian", "affiliation": "Saluca Labs"}],
            "version": version, "resource_type": {"type": "publication", "subtype": "workingpaper"},
            "license": {"id": licence} if licence else None, "notes": notes,
            "related_identifiers": related or [],
            "relations": {"version": [{"index": idx, "is_last": last}]},
        },
        "files": [{"key": key, "size": len(body) if size is None else size,
                   "checksum": checksum or f"md5:{md5(body)}",
                   "links": {"self": f"{API}/records/{rid}/files/{key}/content"}}],
    }


class Resp(io.BytesIO):
    def __init__(self, data: bytes, status=200):
        super().__init__(data)
        self.status = status


class FakeZenodo:
    """Serves the listing, record lookups and file bodies. Records every request."""

    def __init__(self, records, bodies=None, total=None, record_status=None):
        self.records, self.bodies = records, bodies or {}
        self.total = len(records) if total is None else total
        self.record_status = record_status or {}
        self.calls = []

    def open(self, req, timeout=None):
        url, method = req.full_url, req.get_method()
        self.calls.append((method, url))
        if "/communities/saluca/records" in url:
            page = int(url.rsplit("page=", 1)[1])
            chunk = self.records[(page - 1) * z.PAGE_SIZE: page * z.PAGE_SIZE]
            return Resp(json.dumps({"hits": {"total": self.total, "hits": chunk}}).encode())
        if url.endswith("/content"):
            return Resp(self.bodies.get(url, PDF))
        if "/records/" in url:
            code = self.record_status.get(url.rsplit("/", 1)[1], 404)
            raise urllib.error.HTTPError(url, code, "x", {}, None)
        raise AssertionError(f"unexpected request {url}")


def run(repo: Path, fake: FakeZenodo, cmd="apply"):
    http = z.Http(delay=0, opener=fake, sleep=lambda s: None)
    receipt = repo.parent / "receipt.json"
    rc = z.main([cmd, "--repo", str(repo), "--receipt", str(receipt)], http=http)
    return rc, json.loads(receipt.read_text(encoding="utf-8"))


def tree(repo: Path) -> dict:
    return {str(p.relative_to(repo)).replace("\\", "/"): p.read_bytes()
            for p in sorted(repo.rglob("*")) if p.is_file()}


class Base(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.repo = Path(self.td.name) / "repo"
        (self.repo / "LICENSES").mkdir(parents=True)
        for spdx in z.REDISTRIBUTABLE.values():
            (self.repo / "LICENSES" / f"{spdx}.txt").write_text("licence text\n", encoding="utf-8")

    def tearDown(self):
        self.td.cleanup()

    def assertRefusedClean(self, fake, fragment):
        before = tree(self.repo)
        rc, receipt = run(self.repo, fake)
        self.assertEqual(rc, 2, receipt)
        self.assertEqual(receipt["result"], "refused")
        self.assertIn(fragment, receipt["refusal"])
        self.assertEqual(tree(self.repo), before, "a refused run must write nothing")


class TestMirror(Base):
    def two_versions(self, **kw):
        return [rec(101, 100, 1, False, version="v1", body=PDF, **kw),
                rec(102, 100, 2, True, version="v2", body=PDF2, **kw)]

    def fake(self, records, **kw):
        bodies = {f["links"]["self"]: (PDF2 if r["id"] == 102 else PDF) for r in records for f in r["files"]}
        return FakeZenodo(records, bodies=bodies, **kw)

    def test_mirrors_latest_files_verified_and_cites_concept_doi(self):
        rc, receipt = run(self.repo, self.fake(self.two_versions()))
        self.assertEqual(rc, 0, receipt)
        folder = self.repo / "papers" / "100-a-paper"
        self.assertEqual((folder / "vendor" / "paper.pdf").read_bytes(), PDF2)
        cff = (folder / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn('doi: "10.5281/zenodo.100"', cff)
        self.assertNotIn("10.5281/zenodo.102", cff, "CITATION.cff must not cite a version DOI")
        readme = (folder / "README.md").read_text(encoding="utf-8")
        self.assertIn("https://doi.org/10.5281/zenodo.100", readme)
        self.assertIn("| v1 |", readme)
        self.assertIn("revised", readme)
        idx = json.loads((self.repo / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(idx["works"][0]["cite"], "https://doi.org/10.5281/zenodo.100")
        self.assertEqual(idx["works"][0]["version_count"], 2)

    def test_second_run_is_byte_identical_and_fetches_nothing(self):
        fake = self.fake(self.two_versions())
        self.assertEqual(run(self.repo, fake)[0], 0)
        first = tree(self.repo)
        fake.calls.clear()
        rc, receipt = run(self.repo, fake)
        self.assertEqual(rc, 0)
        self.assertEqual(receipt["result"], "no_change")
        self.assertEqual(tree(self.repo), first)
        self.assertFalse([u for _, u in fake.calls if u.endswith("/content")], "nothing should be downloaded")

    def test_plan_writes_nothing(self):
        rc, receipt = run(self.repo, self.fake(self.two_versions()), cmd="plan")
        self.assertEqual(rc, 0)
        self.assertEqual(receipt["result"], "planned")
        self.assertEqual(sorted(tree(self.repo)), ["LICENSES/CC-BY-4.0.txt", "LICENSES/CC-BY-NC-4.0.txt"])
        self.assertEqual(len(receipt["downloads"]), 1)

    def test_only_get_requests_to_zenodo(self):
        fake = self.fake(self.two_versions())
        run(self.repo, fake)
        self.assertTrue(fake.calls)
        self.assertTrue(all(m == "GET" and u.startswith("https://zenodo.org/") for m, u in fake.calls))
        http = z.Http(delay=0, opener=fake, sleep=lambda s: None)
        with self.assertRaises(z.Refusal):
            http.open(f"{API}/deposit/depositions", method="POST")
        with self.assertRaises(z.Refusal):
            http.open("https://example.com/x")

    def test_md5_mismatch_refuses_and_writes_nothing(self):
        r = rec(201, 200, 1, True)
        fake = FakeZenodo([r], bodies={r["files"][0]["links"]["self"]: b"tampered"})
        self.assertRefusedClean(fake, "downloaded")

    def test_unpublished_record_refuses(self):
        self.assertRefusedClean(FakeZenodo([rec(301, 300, 1, True, status="draft")]), "not a published record")

    def test_unknown_owner_refuses(self):
        self.assertRefusedClean(FakeZenodo([rec(401, 400, 1, True, owner="999")]), "not an allowlisted account")

    def test_short_listing_refuses(self):
        self.assertRefusedClean(FakeZenodo([rec(501, 500, 1, True)], total=2), "returned 1")

    def test_ambiguous_latest_refuses(self):
        recs = [rec(601, 600, 1, True), rec(602, 600, 2, True)]
        self.assertRefusedClean(FakeZenodo(recs), "claim to be the latest")

    def test_non_md5_checksum_refuses(self):
        self.assertRefusedClean(FakeZenodo([rec(701, 700, 1, True, checksum="sha256:" + "0" * 64)]), "not md5")

    def test_internal_path_in_abstract_refuses(self):
        r = rec(801, 800, 1, True, description="<p>See C:/AI/_handoff/notes.md</p>")
        self.assertRefusedClean(FakeZenodo([r]), "refusing to publish it")
        r2 = rec(811, 810, 1, True, description='<p><a href="https://claude.ai/chat/x">here</a></p>')
        self.assertRefusedClean(FakeZenodo([r2]), "claude.ai")

    def test_unknown_licence_is_link_only(self):
        rc, receipt = run(self.repo, FakeZenodo([rec(901, 900, 1, True, licence="other-closed")]))
        self.assertEqual(rc, 0, receipt)
        folder = self.repo / "papers" / "900-a-paper"
        self.assertFalse((folder / "vendor").exists())
        self.assertEqual(receipt["link_only"][0]["path"], "papers/900-a-paper")
        self.assertIn("not on the redistribution allowlist", (folder / "README.md").read_text(encoding="utf-8"))

    def test_missing_licence_is_link_only(self):
        rc, receipt = run(self.repo, FakeZenodo([rec(911, 910, 1, True, licence=None)]))
        self.assertEqual(rc, 0, receipt)
        self.assertIn("states no licence", receipt["link_only"][0]["reason"])

    def test_large_file_is_link_only(self):
        r = rec(1001, 1000, 1, True, size=z.MAX_FILE_BYTES + 1)
        rc, receipt = run(self.repo, FakeZenodo([r]))
        self.assertEqual(rc, 0, receipt)
        self.assertFalse((self.repo / "papers" / "1000-a-paper" / "vendor").exists())
        self.assertIn("50 MB", receipt["link_only"][0]["reason"] + json.dumps(receipt))

    def test_withdrawn_is_prominent(self):
        r = rec(1101, 1100, 1, True, title="WITHDRAWN: A Bad Idea", notes="<p>Withdrawn after audit.</p>")
        self.assertEqual(run(self.repo, FakeZenodo([r]))[0], 0)
        readme = (self.repo / "papers" / "1100-withdrawn-a-bad-idea" / "README.md").read_text(encoding="utf-8")
        head = readme.split("## How to cite")[0]
        self.assertIn("[!CAUTION]", head)
        self.assertIn("**Withdrawn.**", head)
        self.assertIn("Withdrawn after audit.", readme)
        self.assertIn("**WITHDRAWN**", (self.repo / "README.md").read_text(encoding="utf-8"))

    def test_erratum_in_notes_is_prominent(self):
        recs = [rec(1201, 1200, 1, False, version="1.0"),
                rec(1202, 1200, 2, True, version="1.1", notes="<p>Version 1.1 is an erratum: fixes section 3.</p>")]
        self.assertEqual(run(self.repo, self.fake(recs))[0], 0)
        readme = (self.repo / "papers" / "1200-a-paper" / "README.md").read_text(encoding="utf-8")
        self.assertIn("[!IMPORTANT]", readme.split("## How to cite")[0])
        self.assertIn("> Version 1.1 is an erratum", readme)

    def test_no_em_dash_in_generated_prose(self):
        r = rec(1301, 1300, 1, True, title="Alpha \u2014 Beta", description="<p>One \u2014 two.</p>")
        self.assertEqual(run(self.repo, FakeZenodo([r]))[0], 0)
        for p in self.repo.rglob("*"):
            if p.suffix in (".md", ".cff"):
                self.assertNotIn("\u2014", p.read_text(encoding="utf-8"), p)
        saved = json.loads((self.repo / "papers" / "1300-alpha-beta" / "record.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["latest"]["metadata"]["title"], "Alpha \u2014 Beta", "record.json stays verbatim")

    def test_removed_record_is_kept_and_marked(self):
        r = rec(1401, 1400, 1, True)
        self.assertEqual(run(self.repo, FakeZenodo([r]))[0], 0)
        rc, receipt = run(self.repo, FakeZenodo([], record_status={"1400": 410}))
        self.assertEqual(rc, 0, receipt)
        folder = self.repo / "papers" / "1400-a-paper"
        self.assertFalse((folder / "vendor").exists())
        self.assertIn("No longer on Zenodo", (folder / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(json.loads((self.repo / "index.json").read_text(encoding="utf-8"))["works"][0]["status"],
                         "removed")
        snap = tree(self.repo)
        self.assertEqual(run(self.repo, FakeZenodo([]))[0], 0)
        self.assertEqual(tree(self.repo), snap, "a removed work stays stable on later runs")

    def test_vanished_record_without_410_refuses(self):
        self.assertEqual(run(self.repo, FakeZenodo([rec(1501, 1500, 1, True)]))[0], 0)
        self.assertRefusedClean(FakeZenodo([], record_status={"1500": 404}), "not 410 Gone")

    def test_stale_file_from_older_version_is_removed(self):
        self.assertEqual(run(self.repo, FakeZenodo([rec(1601, 1600, 1, True, key="old.pdf")]))[0], 0)
        newer = [rec(1601, 1600, 1, False, key="old.pdf"), rec(1602, 1600, 2, True, key="new.pdf", body=PDF)]
        self.assertEqual(run(self.repo, FakeZenodo(newer))[0], 0)
        files = sorted(p.name for p in (self.repo / "papers" / "1600-a-paper" / "vendor").iterdir())
        self.assertEqual(files, ["new.pdf"])

    def test_text_file_with_internal_path_stays_on_zenodo(self):
        body = b"# notes\nrun from C:\\Users\\jdoe\\work\n"
        clean_pdf = rec(1801, 1800, 1, True)
        clean_pdf["files"].append({"key": "notes.md", "size": len(body), "checksum": f"md5:{md5(body)}",
                                   "links": {"self": f"{API}/records/1801/files/notes.md/content"}})
        fake = FakeZenodo([clean_pdf], bodies={f"{API}/records/1801/files/notes.md/content": body})
        rc, receipt = run(self.repo, fake)
        self.assertEqual(rc, 0, receipt)
        folder = self.repo / "papers" / "1800-a-paper"
        self.assertEqual(sorted(p.name for p in (folder / "vendor").iterdir()), ["paper.pdf"])
        readme = (folder / "README.md").read_text(encoding="utf-8")
        self.assertIn("link only: content: contains a real Windows home folder; left on Zenodo", readme)
        self.assertNotIn("jdoe", "".join(t.decode("utf-8", "replace") for t in tree(self.repo).values()))
        fake.calls.clear()
        snap = tree(self.repo)
        rc, receipt = run(self.repo, fake)
        self.assertEqual((rc, receipt["result"]), (0, "no_change"))
        self.assertEqual(tree(self.repo), snap)
        self.assertFalse([u for _, u in fake.calls if u.endswith("/content")], "a screened file is not re-fetched")

    def test_changed_screening_rules_rescreen(self):
        body = b"see C:/Users/jdoe/x\n"
        r = rec(1831, 1830, 1, True, key="n.md", body=body)
        fake = FakeZenodo([r], bodies={r["files"][0]["links"]["self"]: body})
        self.assertEqual(run(self.repo, fake)[0], 0)
        idx = json.loads((self.repo / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(idx["works"][0]["files"][0]["screen"], z.SCREEN_ID)
        old, z.SCREEN_ID = z.SCREEN_ID, "different"
        try:
            fake.calls.clear()
            run(self.repo, fake)
            self.assertTrue([u for _, u in fake.calls if u.endswith("/content")], "new rules must re-screen")
        finally:
            z.SCREEN_ID = old

    def test_placeholder_home_folder_is_not_screened_out(self):
        r = rec(1821, 1820, 1, True, description="<p>Payload lands in C:\\Users\\&lt;user&gt;\\AppData.</p>")
        rc, receipt = run(self.repo, FakeZenodo([r]))
        self.assertEqual(rc, 0, receipt)

    def test_refusal_mid_download_leaves_tree_untouched(self):
        good = rec(1901, 1900, 1, True)
        bad = rec(1911, 1910, 1, True)
        fake = FakeZenodo([good, bad], bodies={bad["files"][0]["links"]["self"]: b"tampered"})
        self.assertRefusedClean(fake, "downloaded")

    def test_github_repos_listed(self):
        rel = [{"identifier": "https://github.com/saluca-labs/cct/tree/main", "relation": "isSupplementedBy",
                "scheme": "url"}, {"identifier": "https://github.com/advisories/GHSA-x", "relation": "references",
                                   "scheme": "url"}]
        self.assertEqual(run(self.repo, FakeZenodo([rec(1701, 1700, 1, True, related=rel)]))[0], 0)
        readme = (self.repo / "papers" / "1700-a-paper" / "README.md").read_text(encoding="utf-8")
        self.assertIn("- https://github.com/saluca-labs/cct", readme)
        self.assertNotIn("github.com/advisories/GHSA-x\n- ", readme)


if __name__ == "__main__":
    unittest.main()
