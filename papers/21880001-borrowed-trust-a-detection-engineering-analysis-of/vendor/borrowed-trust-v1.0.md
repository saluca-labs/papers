# Borrowed Trust: A Detection Engineering Analysis of Three Concurrent Signed-Binary Sideload Campaigns, August 2026

**Cristian Ruvalcaba and the Saluca Agentic AI Research Team**
Saluca Labs

**Version 1.0 · Current to 2026-08-10**
Companion detection package: https://github.com/saluca-labs/borrowed-trust-detections

---

## Scope and provenance

This paper is built entirely from three published vendor research writeups. We had no victim
forensic artifacts, no samples in hand, and we detonated nothing. Every technical claim below
traces to one of:

- **Arctic Wolf** (July 2026), on the BoryptGrab-lineage infostealer distributed through
  approximately 292 brand-impersonation GitHub repositories.
- **Fortinet FortiGuard Labs** (2026-08-05), on the QuickFox VPN supply chain compromise
  delivering the FDMTP implant.
- **CYFIRMA** (approximately October 2025), on the "Free VPN for PC" GitHub repository delivering
  Lumma Stealer.

Where we state a fact the primary source does not carry, we say so at the point of use. Where we
draw a conclusion the researchers did not draw, we mark it as ours.

**This is defensive material.** It contains no exploitation guidance, no offensive code, no
targeting data, and no reproduction of any payload. The indicator set exists so defenders can
search their own telemetry.

**Attribution throughout is repeated assessment, not adjudicated fact.** FDMTP has been
associated with Mustang Panda in prior reporting. Campaign A's operator is assessed as
Russian-speaking and financially motivated on the basis of code comments, commit metadata, and
infrastructure. These are other researchers' conclusions and we repeat rather than confirm them.

---

## 1. The defender question nobody was answering

In the first ten days of August 2026, three separate stories about malicious VPN software were
circulating simultaneously. Each was competently reported by a different vendor about a different
investigation. Each was treated in isolation, correctly, because that is what each investigation
covered.

A defender reading all three has a question none of them answers: **is this three problems or
one?** The operational cost of getting that wrong runs in both directions. Treat one problem as
three and you write and tune three rule sets where one would do. Treat three problems as one and
you leave two of them uncovered.

The answer, which this paper argues, is that two of the three are the same detection problem and
the third is a partial case. That claim is about the shape of the defensive work, not about the
attackers, who are near-certainly unrelated.

## 2. The three campaigns

### 2.1 Campaign A: BoryptGrab via brand-impersonation repositories

Beginning 2026-06-26, an operator published at least 292 GitHub repositories and organisation
pages impersonating legitimate software vendors, spanning security tooling, cryptocurrency and
fintech, developer utilities, secure email providers, macOS utilities, and gaming software. Each
carried a README reproducing the impersonated vendor's real marketing copy with a concealed
download link.

The chain runs: repository README, to one of roughly 78 active `*.github.io` redirector accounts,
to an actor-controlled distribution domain, to a templated fake "secure download" page, to a
large ZIP archive.

The archive contains a legitimate signed copy of the WinGUP updater (`gup.exe`, the generic
update component used by Notepad++), renamed to match the impersonated product, alongside a
trojanized `libcurl.dll`. Arctic Wolf:

> "When the user runs the executable, gup.exe side-loads libcurl.dll, which decodes and
> reflectively executes an embedded infostealer entirely in memory."

The report describes the updater as legitimate and signed but **does not name the signer**. We
therefore do not either. This matters more than it looks: an early draft of our own companion
package asserted the signature belonged to the Notepad++ project. That was an inference presented
as a fact, and correcting it is the kind of drift this series exists to resist.

Two further properties, both stated by the researchers, carry most of the detection consequences
in section 5:

> "The page serves a large ZIP archive that regenerates its filename and payload roughly every
> 60 seconds."

> "Static analysis finds no Run key or scheduled-task registration, no Windows Defender exclusion
> writes, no virtual-machine (VM) or debugger detection routines, and no process name
> blocklisting."

The in-memory stealer runs eleven sequential theft modules covering system fingerprinting,
installed-application inventory, browser credentials across 19-plus browsers including a Chrome
App-Bound Encryption bypass by remote-thread injection, Telegram session directories, Discord
tokens, Steam session tokens scraped from process memory, cryptocurrency wallets across
approximately 32 brands, a keyword-driven file grabber, a screenshot, and a Windows Credential
Manager dump. Collected data is zipped and pushed to a hardcoded address over plaintext HTTP.

### 2.2 Campaign B: QuickFox VPN supply chain, delivering FDMTP

QuickFox is a Windows VPN client. Its own installer was trojanized: two lines of JavaScript were
injected into the Electron renderer at `resources/app.asar/candy/core/service/index.html`, which
fetched and executed a loader from a host typosquatting the vendor's real domain by swapping the
TLD.

Affected installer versions run from **v3.0.51.0 through v3.59.5**, with the malicious code
introduced between 2025-07-25 and 2025-08-13. It was fixed in **v3.59.6** following disclosure.
The compromise therefore persisted for roughly a year.

**The scope qualifier that retelling drops.** The loader does not implant every host it lands on.
It proceeds only when at least one of 26 named applications is running, and aborts outright if
`steam.exe` is present. The list is the clearest available statement of intent: SSH and terminal
clients, database tools, IDEs and editors, cryptocurrency wallets, and Chinese-market translation
software. Any summary asserting that QuickFox users were backdoored, without this qualifier,
overstates the primary source. **Presence of the trojanized installer is not evidence the implant
ran.**

A second generation, live since May 2026, sideloads through `csmonitor.exe`, a legitimate
Microsoft Azure Compute and Storage Emulator binary, which loads a malicious
`Microsoft.ServiceHosting.Tools.dll`. That loader decrypts an `update.bin` container with a
hardcoded AES-128-ECB key to produce the FDMTP implant.

FDMTP persists configuration under `HKCU\SOFTWARE\Microsoft\IME\{HWID}`, hiding among input
method editor keys, and guards against re-infection with a one-byte file at
`%TEMP%\quickfox\data.dat`. It registers with staging domains to obtain a live node list before
connecting.

### 2.3 Campaign C: "Free VPN for PC", delivering Lumma

**This campaign is approximately ten months old**, reported by CYFIRMA around October 2025. It is
included because it completes the pattern, not because it is news. It is also, in our assessment,
the most likely of the three to have been what circulated in early August 2026, because
aggregator coverage recirculates it periodically without dating it clearly.

A GitHub account published repositories offering "Free VPN for PC" and a Minecraft skin changer.
The dropper `Launch.exe` writes its payload to `%APPDATA%` as `msvcp110.dqq`, renames it to
`msvcp110.dll` to masquerade as the Visual C++ runtime, loads it, and calls its `GetGameData`
export. Execution then moves into `MSBuild.exe` and `aspnet_regiis.exe` by injection, and the
final payload is Lumma Stealer.

## 3. Borrowed trust

Across A and B, the process that executes is legitimate, correctly signed, and behaving exactly
as designed. The malicious code is not the program. It is something the program resolves at
runtime.

- In A, Windows' DLL search order resolves `libcurl.dll` from the directory the victim extracted
  the archive into. The signature on the executable remains valid throughout execution, because
  nothing about the executable was modified.
- In B, the trusted thing is first the vendor's own signed installer, and later a signed
  Microsoft binary resolving a DLL from a temp directory.

The same inversion appears on the delivery side. A `*.github.io` redirect means GitHub served a
redirect. It does not mean GitHub inspected, hosted, or vouched for the destination. A README
reproducing a vendor's marketing copy is a statement about copy-paste, not provenance. In both
cases a reputational signal that is genuine at its source is consumed as though it certified
something further down the chain.

We call this **borrowed trust**: the malicious component never carries trust of its own, and
never needs to, because it executes inside or is fetched through something that does.

The property that makes it durable is that none of the trusted parties did anything wrong. WinGUP
resolving a DLL from its working directory is correct behaviour for a Windows program. A signed
installer is signed by whoever built it, which is exactly what signing asserts. GitHub serving
a static page from a user account is the product working. **There is no defect to patch**, which
is why this pattern will outlive all three of these campaigns.

### 3.1 Where the synthesis is weaker

Campaign C is a partial case and we state that rather than smoothing it over.

Its first stage, `Launch.exe`, is attacker-authored and borrows nothing. The pattern appears only
at the second stage, where the payload adopts a Visual C++ runtime filename and then executes
inside two signed Microsoft utilities. So C joins the family by its later behaviour, not by its
delivery.

Anyone applying this framing should apply it to A and B first. Presenting C as a clean third
instance would make the argument tidier and less true.

## 4. Detection, ranked

The ranking axis is **survival under infrastructure rotation**, because that is the axis on which
campaign A is explicitly designed to defeat conventional indicator sharing.

### Tier 1: survives rotation entirely

1. **A DLL named `libcurl.dll` loading from a user-writable path.** Legitimate software ships it
   inside its own installation directory. Loading from Downloads, Desktop, or a temp extraction
   directory is the campaign's core execution primitive and cannot be moved without abandoning
   the delivery model.
2. **Any process whose version-resource `OriginalFileName` is `gup.exe` running under a different
   image name.** The rename is required by the lure; the version resource survives it. We are not
   aware of a legitimate deployment that renames this updater.
3. **The literal string `protocol=DotNet-TcpFDMTP` in any URI.** The registration endpoint name
   rotates across at least seven variants and the staging domains rotate faster, but the protocol
   identifier is structural to the implant's own registration logic.
4. **An archive fetched with a `.github.io` referrer from a host that is not GitHub.** This is the
   lure's shape rather than its address, and it holds across all 292 repositories and every
   redirector account.

### Tier 2: durable but needs tuning

5. Remote-thread injection into a browser process from a non-browser parent (the App-Bound
   Encryption bypass). Endpoint DLP, browser-isolation, and password-manager agents do this
   legitimately, so this requires an allowlist before it is an alert.
6. `ReadProcessMemory` against `steamwebhelper.exe` or `steamservice.exe` from an unsigned caller.
7. Writes under `HKCU\SOFTWARE\Microsoft\IME\` to a subkey that is not one of the known
   short vendor names. Needs a gold-image baseline first, because third-party input method
   editors write here.
8. `csmonitor.exe` executing from any user-writable path.

### Tier 3: useful, decays fast

9. The published domain and IP sets, with one qualification worth acting on: block
   `193.143.1.0/24` as a netblock rather than the single current C2, because the same range held
   an earlier C2 in this lineage.
10. The published file hashes. See section 5 for why these are close to worthless for campaign A
    specifically.

The companion package implements all of the above as 22 Sigma rules, 12 YARA rules, 15 Defender
XDR / Sentinel KQL queries, 16 Splunk SPL searches, 24 Suricata rules, and two read-only
PowerShell hunt scripts.

**Validation status is published with the content**, because a rule that has never been parsed is
not a rule. The YARA pack compiles under yara-python 4.5.4 and returns zero false positives
against a benign system-binary set that deliberately includes `curl.exe`. The Sigma pack parses
with all required keys, 22 unique identifiers, and no condition referencing an undefined
selection. Both PowerShell scripts execute end to end. The KQL, SPL, and Suricata content is
authored against published schemas but **was not executed**, because no tenant, indexer, or
sensor was available. Reproduction scripts for the two validated formats ship in the repository.

## 5. What this class makes undetectable

This is the section a summary of the three source reports could not contain, and it is short
because the honest version is short.

**Hash-based coverage is close to meaningless for campaign A.** The delivery page regenerates its
archive roughly every sixty seconds. Every hash published about this campaign, including in our
own indicator set, records one file that existed for approximately one minute. Publishing them is
honest bookkeeping. Treating them as a control is not.

**Signature-based allowlisting fails by construction, in both directions.** In campaign A the
executable is legitimately signed. In campaign B it is signed by the software vendor whose
product the user intentionally installed. An allowlist keyed on valid signatures admits both. No
tuning fixes this, because the signature is not lying.

**A clean sweep is weak evidence for campaign A because nothing persists.** The stealer installs
no Run key, no scheduled task, and no service. It executes once, collects, exfiltrates, and
exits. An endpoint that ran it in July and has since been reimaged or merely cleaned is
indistinguishable from one that never encountered it. The single saving grace is that the
operator neglects to remove the staging directory, so the artifacts survive until something else
clears the temp tree, which is a matter of luck rather than design.

**A clean sweep is weak evidence for campaign B for the opposite reason.** The loader only
proceeds against hosts running one of 26 named applications. A host carrying the trojanized
installer that never met the criteria has no artifacts and never had the implant, while remaining
fully exposed to the next generation of the same loader. The correct control here is a **software
inventory check against the affected version range**, not a hunt for implant artifacts. Inferring
safety from a quiet host inverts the logic.

**In-memory execution defeats file-based scanning for both A and B.** The final stealer in A is
never written to disk. Memory scanning or an EDR with memory inspection is the only file-oriented
control with a chance, and our own YARA rule for that payload is explicitly marked as
process-memory-only for this reason.

## 6. What actually found these

None of the three was surfaced by a victim's own detection stack.

Campaign B ran for approximately a year inside a signed vendor installer before a vendor research
team identified it. Campaign A was analysed and published because it impersonated a security
vendor who then looked at what was wearing their name. Campaign C surfaced through a research
writeup.

In all three the discovery path ran through somebody doing threat research, and in none of them
through a defender's own alerting. This observation recurs across every paper in this series and
it has not yet failed to hold. It is unflattering to the discipline and it is the most important
sentence in this document.

## 7. Credit

This paper is derived work and the research is not ours. Arctic Wolf, Fortinet FortiGuard Labs,
and CYFIRMA did the reverse engineering, mapped the infrastructure, and published indicator sets
and, in Arctic Wolf's case, their own YARA rules in a public repository. Defenders should run
those alongside ours; we wrote ours independently against the published behaviour specifically so
that a revision on either side cannot silently remove coverage, which is an argument for running
both rather than for preferring either.

Arctic Wolf deserves a specific note. The campaign impersonated them, among 291 other brands, and
they published the full analysis anyway, including the detail that the fake organisation was
convincing enough to merit the writeup. Publishing an unflattering account of an attack that used
your own name is precisely what makes downstream work like this possible, and it is rarer than it
should be.

## 8. Limitations

- No victim forensic artifacts, no independent verification, no samples analysed by us. This is
  synthesis and detection engineering built on other people's primary research.
- The host sweep in the companion package was executed against a clean machine. It is therefore
  demonstrated to complete and report correctly. It is **not** demonstrated to catch a live
  infection.
- KQL, SPL, and Suricata content was not executed. See section 4.
- **All MITRE ATT&CK technique mappings in the companion rules are inferred.** None of the three
  primary sources supplied a mapping. They are labelled as inferred in the rule tags and are
  labelled again here.
- Campaign C is approximately ten months old and its infrastructure is likely long dead. It is
  included for the pattern, not for its indicators.
- We did not verify current patch state at the time of reading beyond what the sources reported.
  Campaign B is the freshest and most likely to have moved.
- The 292-repository figure, the 78-redirector figure, and the 26-application list are all
  reported by the respective vendors and were not independently enumerated by us.

## 9. What would falsify this

If the next comparable campaign delivers through a primitive that involves no trusted host
process at all, for instance a fully attacker-controlled binary signed with a purchased
certificate, or a script-only chain with no PE loading, then "borrowed trust" describes a moment
rather than a class. The four tier-one detections would degrade into three campaign-specific
ones, and the synthesis in section 3 would not deserve to be carried forward.

We commit to revisiting this after the next major sideload disclosure.

## 10. What we are not claiming

**Not that these campaigns share an operator.** They near-certainly do not. The attribution
assessments point in different directions and the tradecraft quality differs sharply, with
campaign A showing notably poor operational hygiene, including an unremoved staging directory, a
misspelled internal path, and commit metadata left in place. The claim is about the shape of the
defensive problem, which is a claim about defenders.

**Not that code signing is broken.** It does exactly what it says. The failure is in reading a
valid signature on a process as a statement about that process's runtime behaviour, which it has
never been and was never designed to be.

**Not that any named vendor behaved badly.** QuickFox shipped a compromised installer and
remediated it after disclosure, which is the correct response. The WinGUP updater's behaviour is
correct behaviour for a Windows program and its maintainers did nothing wrong at any point.
GitHub serving user pages is the product functioning as designed. Naming a culprit here would be
both inaccurate and a category error: the abused primitives are features, not defects.

## 11. AI disclosure

This work was produced with agentic AI assistance under human direction. The human researcher
originated the analysis, made every go/no-go decision, and is solely accountable for the
contents. AI assistance was used for source review, rule drafting, validation tooling, and
drafting. Every technical claim traces to one of the three primary sources named in the scope
block. The verbatim quotations in section 2.1 were re-read against the primary source on
2026-08-10 before publication, and that check is what caught and corrected the signer overreach
described there.

---

## References

1. Arctic Wolf. *Malicious GitHub Campaign: Fake "Arctic Wolf" and 290+ Brand-Impersonation
   Repositories Deliver BoryptGrab-Lineage Infostealer.* 2026.
   https://arcticwolf.com/resources/blog/fake-github-repositories-deliver-boryptgrab-lineage-infostealer/
2. Arctic Wolf. *Threat intelligence indicators and YARA rules.*
   https://github.com/rtkwlf/wolf-tools/tree/main/threat-intelligence/fake-github-repositories-deliver-boryptgrab-lineage-infostealer/
3. Fortinet FortiGuard Labs. *QuickFox Supply Chain Attack Used to Deploy FDMTP Implant.* 2026.
   https://www.fortinet.com/blog/threat-research/quickfox-supply-chain-attack-used-to-deploy-fdmtp-implant
4. CYFIRMA. *GitHub Abused to Spread Malware Disguised as Free VPN.* 2025.
   https://www.cyfirma.com/research/github-abused-to-spread-malware-disguised-as-free-vpn/
5. Saluca Labs. *borrowed-trust-detections* (companion detection package).
   https://github.com/saluca-labs/borrowed-trust-detections
