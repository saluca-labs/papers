# Synced Credentials and the Silent Counter

**WebAuthn shipped an anti-cloning primitive. Synchronisation turns it off. What is left to detect, and what is not.**

*Saluca Labs threat research. Drafted 2026-08-04. Defensive use only.*

> **Scope and provenance.** The attack research described here is **Unit 42's**, published 3 August
> 2026 by Arie Olshtein, and every attack detail in this paper traces to that publication. **We did
> not run the attacks. We did not reproduce them. We had no access to Unit 42's environment, to
> Google, to any relying party named, or to any telemetry.** We did not test any detection proposed
> in section 4 against a live corpus; they are engineering designs derived from the described
> behaviour, not measured controls, and each is marked with what we expect it to cost. The
> specification quotations in section 3 were taken from the W3C Web Authentication editor's draft
> source (`w3c/webauthn`, `index.bs`, `main` branch, retrieved 2026-08-04) rather than from a rendered
> page, and Bikeshed cross-reference markup has been expanded to plain prose. **Nothing in this paper
> should be read as a claim that passkeys are insecure.** That reading is addressed directly in
> sections 1 and 7.

---

## 1. The precondition, first

Every attack discussed in this paper requires malware already running on the victim's Windows
endpoint. Unit 42 state this without qualification:

> "All presented attacks rely on malware already existing on the victim's device during the initial
> stage."

Unprivileged code execution in the user's own context. No elevation, no device unlock, no user
interaction, no physical access. This is a **post-compromise** problem, and any defender reading it
as a reason to reconsider passkey deployment has inverted the finding. Unit 42 are equally direct
about what they did and did not break:

> "The attacks presented in this research do not break the underlying cryptography. Instead, they
> exploit gaps between design assumptions and real-world implementations."

The scope is narrow and should be kept narrow. Unit 42 studied **Google Password Manager in Chrome
on Windows, on devices with a TPM**. Not "passkeys". Not "Google" as a whole. Not iOS, not Android,
not macOS, not any other credential provider, though Unit 42 note that the cloud authenticator model
"is used by various passkey providers across multiple browsers and platforms".

Three attacks are described. **Pass-ta-key** extracts the device identity key as a TPM-wrapped blob
and replays it through Windows CNG to make the cloud authenticator mint assertions. **Silver
Pass-ta-key** forces a re-onboarding, then registers an attacker-controlled user verification key
during a pending window in which attestation is not validated, which sets the UV bit and grants
reusable access from the attacker's own environment. **Golden Pass-ta-key** recovers the 32-byte
security domain secret from Chrome process memory during re-onboarding and decrypts every synced
passkey on the account, current and future.

Our contribution is not the research. It is what the research implies for anyone who has to detect
this, and one consequence Unit 42 raise against their own interest and then leave in a paragraph.

**Limits of this section.** We are describing Unit 42's results, not confirming them. We have no
independent evidence that the attacks work as described, and we did not attempt to obtain any.

---

## 2. Why this is the same shape as an argument we have already made

*Detection Without Indicators: Agent-Originated Intrusion* (10.5281/zenodo.21770781) argued that a
class of intrusion exists in which the attacker uses a legitimate capability through its designed
interface, produces nothing malformed, escalates nothing, and therefore emits none of the artefacts
that indicator-based detection consumes. That paper's case was an AI agent doing exactly what it was
asked.

The credential case has the same structure, and it was documented by a third party with no stake in
the argument:

- the assertion is produced by a **legitimate credential**, using the real private key or the real
  cloud authenticator;
- through the **designed mechanism**, behaving as specified;
- with **no privilege escalation**, and nothing malformed on the wire, since a valid assertion is a
  valid assertion;
- and the one protocol field designed to reveal exactly this situation has been **neutralised by the
  architecture**, not by the attacker.

That last clause is the subject of the next section, and it is the part of this that has not been
written down anywhere else.

---

## 3. The signature counter, and what synchronisation does to it

### 3.1 What signCount is for

WebAuthn's authenticator data carries a four-byte field, `signCount`, described in the specification
as "Signature counter, 32-bit unsigned big-endian integer." Its purpose is stated in section 6.1.1,
Signature Counter Considerations:

> "Authenticators SHOULD implement a signature counter feature. These counters are conceptually
> stored for each credential by the authenticator, or globally for the authenticator as a whole. [...]
> The signature counter is incremented for each successful `authenticatorGetAssertion` operation by
> some positive value, and subsequent values are returned to the WebAuthn Relying Party within the
> authenticator data again. The signature counter's purpose is to aid Relying Parties in detecting
> cloned authenticators. Clone detection is more important for authenticators with limited protection
> measures."

And the detection rule the relying party is meant to run:

> "A Relying Party stores the signature counter of the most recent `authenticatorGetAssertion`
> operation. [...] In subsequent `authenticatorGetAssertion` operations, the Relying Party compares
> the stored signature counter value with the new `signCount` value returned in the assertion's
> authenticator data. If either is non-zero, and the new `signCount` value is less than or equal to
> the stored value, a cloned authenticator may exist, or the authenticator may be malfunctioning [...]"

This is one of very few places in WebAuthn where detection of a **valid-but-stolen** credential was
designed in from the beginning. It is not an integrity check. It is a telemetry channel, signed,
carried inside the assertion, and readable by the party that bears the loss.

### 3.2 What synchronisation does to it

Unit 42's observation, offered as a limitation of their own attack's detectability:

> "In synchronized passkey systems, authentication assertions commonly contain a constant `signCount`
> value. As a result, relying parties and credential providers have limited visibility into
> unauthorized use of synced credentials, including scenarios where passkeys are extracted or reused
> from unexpected environments."

And Google's position, as Unit 42 report it:

> "Google noted that globally consistent signature counters are difficult to implement in
> synchronized passkey systems that operate across multiple devices and platforms, particularly when
> assertions originate from independent clients."

Google are right about the engineering. A monotonic counter is a property of a single stateful
device. Once the credential legitimately exists on a phone, a laptop, and a tablet, each capable of
producing assertions independently and possibly offline, a per-authenticator counter has no coherent
value to hold. The specification anticipated the degenerate case and permitted it: "Authenticators
that do not implement a signature counter leave the `signCount` in the authenticator data constant at
zero."

### 3.3 The part that matters, which is that both constants fail

There are only two ways to be constant, and the specification's own verification algorithm makes both
of them useless. The relevant step in section 7.2 opens with a guard:

> "If `authData.signCount` is nonzero or `credentialRecord.signCount` is nonzero, then run the
> following sub-step [...]"

**A constant of zero means the check never executes.** The guard is not satisfied, the comparison is
skipped, and a fully conformant relying party performs no clone detection at all. It does not warn.
It does not degrade. It simply never runs, and the implementer has no reason to notice, because the
code is correct.

**A constant other than zero means the check fires on every single assertion.** Each new value is
equal to the stored value, so every legitimate login lands in the branch the specification describes
as "a signal, but not proof, that the authenticator may be cloned". A relying party that acted on it
would lock out its entire synced-passkey population on their second login. The only survivable
response is to suppress the rule, which is the same outcome by a different route.

So the anti-cloning primitive is not weakened for synced credentials. It is **absent**, in both
directions, and absent in a way that produces no error, no warning, and no log line. The relying
party that implemented the specification exactly as written ends up with a clone-detection control
that is silently inert for what is now the majority of its credential population.

**One precision, which cuts against our own argument and is better stated by us than by a reviewer.**
Of the three attacks, only Golden clones a credential in the sense `signCount` was written for: it
recovers private keys and signs elsewhere. Pass-ta-key and Silver never copy a private key at all;
they induce the genuine cloud authenticator to produce genuine assertions. A working relying-party
counter would therefore have been positioned to catch one of the three attacks rather than all three.
That narrows the practical loss without changing its character, and it sharpens the point in section
4.6: a coordinated, provider-side counter would have visibility into all three, precisely because the
provider mints all three.

### 3.4 What follows for a relying party

Three things follow, and they are actionable today.

**First, the specification already tells you which credentials are affected, at registration time.**
Bit 3 of the authenticator data flags is Backup Eligibility (BE), and it is stable: "The value of the
BE flag is set during `authenticatorMakeCredential` operation and MUST NOT change," where "A backup
eligible public key credential source is referred to as a multi-device credential." **BE=1 is a
machine-readable notice, delivered once, that counter-based clone detection will never work for this
credential.** Storing it is free, and the specification already asks you to: "It is RECOMMENDED that
Relying Parties store the most recent value of these flags with the user account for future
evaluation."

**Second, the specification does not tell you what to do about that.** Its own list of "how Relying
Parties might use these flags" contains three worked examples: requiring additional authenticators
when BE=0, because a single-device credential is not resilient to device loss; prompting a user to
remove their password when BS changes from 0 to 1; and guiding the user to add a factor when BS
changes from 1 to 0. Every one is an **availability** consideration. The flag that tells a relying
party its clone detection is disabled is documented purely as a signal about the user's risk of
losing access to their own account.

**Third, the primitive is not dead everywhere.** For BE=0 credentials, typically discrete security
keys and non-syncing platform authenticators, the counter works exactly as designed. The correct
response is not to delete the check but to **branch on BE**, and to be explicit that one branch
contains no clone detection.

```
# Relying-party assertion verification, sketch
if credential.backup_eligible:            # BE=1, recorded at registration
    clone_detection = UNAVAILABLE          # signCount carries no information
    require(compensating_controls)         # see §4.5, §5
else:
    if authData.signCount <= credential.stored_signCount and \
       (authData.signCount != 0 or credential.stored_signCount != 0):
        raise PossibleClone
```

**Limits of this section.** We did not survey relying-party implementations, so we cannot say what
proportion branch on BE today, nor what proportion still run a counter check that never fires. We
have not measured what constant Google Password Manager actually emits; Unit 42 say "constant" and we
have not independently confirmed whether that constant is zero. The argument above holds either way,
which is the point, but the specific value would be worth measuring and we did not measure it. We
also note that Unit 42 and Google both treat a **coordinated, provider-side** counter as difficult
rather than impossible, so "cannot be fixed" would be too strong. What is accurate is narrower: **it
cannot be fixed by the relying party, it has not been fixed by the provider, and the provider has
said publicly that doing so is hard.**

---

## 4. The detection surface, developed

Unit 42 gesture at three defensive directions: restricting re-triggering of onboarding and recovery
flows "especially after deletion or modification of local passkey state files", restricting access to
local passkey storage, and improving detection of abnormal usage. This section turns each into
something with a telemetry source, an expected false-positive load and a cost, and says where an idea
does not survive contact with practice.

### 4.1 Passkey state file deletion and recreation (implementable, worthwhile)

Both the Silver and Golden attacks begin by forcing a re-onboarding, and Unit 42 name the simplest
method: "A simpler option is to directly delete the victim's `passkey_enclave_state` file, as there
are no built-in protections that prevent its removal." The Golden attack then depends on the file
coming back: the attacker "monitors the system for the recreation or modification of the
`passkey_enclave_state`" in order to know when to dump memory.

That symmetry is the finding. **The attacker needs a file-system event, and the defender can watch
for it with the same primitive.**

- **Telemetry:** Sysmon Event ID 23 or 26 (FileDelete / FileDeleteDetected) and Event ID 11
  (FileCreate) scoped to the Chrome profile directory, or equivalent EDR file events.
- **Signal:** deletion of `passkey_enclave_state`, and in particular deletion followed by recreation.
  Deletion by a process that is not `chrome.exe` is close to a standalone incident.
- **False-positive load:** low but non-zero. Profile resets, Chrome reinstallation and repair,
  roaming-profile and VDI provisioning, sync account changes and management tooling that cleans
  browser state all produce deletions. In a managed fleet these are enumerable.
- **Cost:** low, once you have the profile path. Unit 42 name the file but not its full path; they
  give the sync database as `%LocalAppData%\Google\Chrome\User Data\<Profile>\Sync Data\LevelDB`, and
  the state file sits in the profile tree. Confirm it in your own estate, since we did not.

```
# Sysmon, sketch
EventID IN (11,23,26)
  AND TargetFilename LIKE "%\User Data\%passkey_enclave_state%"
  AND Image != "*\chrome.exe"
```

### 4.2 Chrome process memory reads (the strongest control here, and not a passkey control)

The Golden attack's decisive step is a memory dump: the attacker "dumps Chrome's process memory and
extracts the SDS, which is temporarily present in plaintext". This is the same detection problem as
credential theft from LSASS, pointed at a different process.

- **Telemetry:** Sysmon Event ID 10 (ProcessAccess), or EDR handle-access telemetry.
- **Signal:** a handle to `chrome.exe` opened with `PROCESS_VM_READ` by a process that is not
  `chrome.exe` and not an allowlisted security agent.
- **False-positive load:** moderate and characterisable. Endpoint security products, crash and
  telemetry agents, some accessibility and automation tooling, and debuggers all read process memory
  legitimately. The allowlist is short and stable in a managed estate and long and unstable on
  unmanaged devices.
- **Cost:** moderate. ProcessAccess is one of Sysmon's noisiest events and needs careful exclusion
  authoring before it can be left on.

We think this is the highest-value detection available for the attacks Unit 42 describe, and it is
worth being blunt about why: **the best available detection for a passkey attack is a generic
endpoint control that has nothing to do with passkeys.** Nothing about the credential layer produced
it.

### 4.3 Sync database access by non-browser processes (implementable, awkward telemetry)

Stage Zero reads `WebauthnCredentialSpecifics` records from the Chrome sync LevelDB, and Unit 42 note
that "accessing these records does not require elevated privileges".

- **Telemetry:** this is where the idea gets expensive. Sysmon emits no file-read event. The options
  are Windows object-access auditing (Event ID 4663) with a SACL on the profile directory, which is
  noisy and unpopular for good reason, or EDR file-read telemetry where the product provides it.
- **Signal:** any process other than `chrome.exe` opening files under `Sync Data\LevelDB`.
- **False-positive load:** high. Backup agents, DLP, antivirus scanners, indexers and migration
  tooling all touch these paths routinely.
- **Cost:** high relative to yield, given that 4.1 and 4.2 cover the same attack chain more cheaply.

**Where this does not survive contact with practice:** as a fleet-wide always-on rule it is not worth
the volume. Keep it as a hunting query, and as a targeted query for an investigation already started
from 4.1 or 4.2.

### 4.4 CNG and TPM operations from a non-browser process (attractive, not currently practical)

The Pass-ta-key attack is, at its core, a non-Chrome process calling `NCryptOpenStorageProvider`,
`NCryptImportKey` and `NCryptSignHash` against a blob it took from Chrome's state file. Detecting
that directly would be the cleanest possible signal, because it is specific, unambiguous, and sits
exactly on the attacker's required action.

We could not turn it into a control. Windows exposes cryptographic-provider activity through ETW, but
it is in no standard collection profile we are aware of, the volume is substantial, and the TPM's own
event logging does not attribute per-key operations to a calling process. **We record this as a gap
rather than a detection.** If a platform vendor wanted to give defenders one thing here, per-process
attribution of TPM key operations would be it.

**Limits:** we did not test any ETW provider, and we are not asserting that no practical approach
exists. We could not build one from public documentation, and we would treat a vendor claim to do it
as something to validate rather than accept.

### 4.5 Relying-party behavioural signals, since the counter is gone (partial, honest)

The Silver and Golden attacks both produce **reusable access from the attacker's own environment**,
without the victim's device being online. That is the one consequence reaching the relying party in
observable form, and with `signCount` inert it is essentially all the relying party has left.

- **Telemetry:** the relying party's own authentication logs.
- **Signal:** for a BE=1 credential, a successful assertion from an address, ASN, geography, device
  fingerprint or user-agent profile with no history for that account.
- **False-positive load:** high, and this is precisely the signal synced passkeys are meant to make
  noisy. Synchronisation exists so the credential works from a new device. Use from an unfamiliar
  client is the feature.
- **Cost:** low if you already run risk-based authentication. The work is joining passkey assertions
  into it, rather than exempting them because they are "phishing-resistant".

**The uncomfortable observation:** for BE=1 credentials the relying party is back to the same
heuristic session-risk machinery it used for passwords, on a credential type sold partly on removing
the need for it.

Two cheaper companions, worth listing because they cost almost nothing:

- **BE flag mutation.** BE "MUST NOT change" after registration, so a stored BE differing from the
  presented BE is a specification violation and a strong anomaly. Near-zero false positives, and it
  will catch only a careless forger.
- **Implementation-fingerprint drift.** Record the AAGUID, the flag byte pattern and the `signCount`
  behaviour a credential has historically exhibited. An assertion forged from a recovered private key
  (the Golden case) is assembled by the attacker, who must reproduce all of it. Low yield against a
  careful attacker, near-zero cost, degrades gracefully.

### 4.6 Provider-side coordinated counters (not yours to build)

Unit 42's own recommendation is that "credential managers that centrally coordinate authentication
operations should consider implementing coordinated signature counter mechanisms that account for
synchronization and multi-device consistency challenges." We agree, and note that in the Pass-ta-key
and Silver cases every assertion is minted by the **same** cloud authenticator, so the provider can
hold a coherent counter even though no individual device can. This is the single change that would
most improve detectability. It is unavailable to defenders and to relying parties, Google have said
it is difficult, and it is not in place.

---

## 5. The control that works today: validate the UV flag

This is the actionable finding, it belongs to the relying party rather than the credential provider,
and it is demonstrably effective. Unit 42:

> "Relying parties should require `userVerification = required` and validate the UV flag in all
> authentication responses. Failure to enforce this check can reduce authentication to a single
> factor."

The evidence that it works is in their results. Against GitHub, "the attacker receives an error
message", because the UV bit is checked. Against eBay it succeeded despite eBay setting
`userVerification` to `required`, because the returned flag was not validated server-side; Unit 42
report that "following our report, eBay addressed this verification gap and now properly validates
the UV flag."

The distinction is the whole thing. `userVerification: "required"` in the request options is a
**request**. The UV bit in the returned authenticator data is the **answer**. Setting the first and
not checking the second is a null control, and the verification algorithm is explicit:

> "If user verification was determined to be required, verify that the UV bit of the flags in
> `authData` is set. Otherwise, ignore the value of the UV flag."

Three implementation notes, because they are where this goes wrong. Verify server-side, in your
assertion verification code, not in the browser. Verify on **every** assertion, not only at
registration. And store `uvInitialized` per credential, since the specification warns that until user
verification is established for a credential "the UV flag MUST NOT be relied upon as an
authentication factor".

**Limits of this section, which are serious.** UV validation defeats the basic Pass-ta-key attack. It
does not defeat Silver, whose entire purpose is to obtain a genuine UV=1 assertion by registering an
attacker-controlled UV key during the `uv_key_pending` window, in which the cloud authenticator "does
not validate the attestation of newly registered UV keys". Nor does it defeat Golden. And the relying
party cannot close that gap itself: the specification's stated method for judging whether a UV flag
is trustworthy is that "the authenticity of the UV flag can in turn be assessed by inspecting the
authenticator's attestation statement," and synced passkeys from consumer providers typically carry
no attestation a relying party can evaluate. UV validation is **necessary, enforceable, free, and
demonstrably effective against one of the three attacks**, while remaining a claim the relying party
must take on trust.

---

## 6. The ledger of what cannot be detected

Kept short, because the honest answer is short.

| Attack step | Detectable by the relying party | Detectable by the endpoint defender |
|---|---|---|
| Reading synced credential records from the sync DB | No | Partially (§4.3, expensive) |
| Extracting and reusing the wrapped identity key via CNG | No | No practical telemetry (§4.4) |
| An assertion minted by the real cloud authenticator with a stolen identity key | Only via UV=0 (§5) | No |
| Registering an attacker-controlled UV key in the pending window | No | Indirectly, via the forced re-onboarding (§4.1) |
| An assertion with UV=1 from a forged UV key | No | No |
| Extracting the security domain secret from process memory | No | Yes (§4.2) |
| Offline decryption and use of all synced passkeys | Only via session context (§4.5) | No, it happens elsewhere |
| A credential in use on more devices than the user owns | **No. This is what signCount was for.** | No |

The last row is the paper. There is no protocol field, no log, and no vendor-supplied signal that
tells a relying party a synced credential is being used from somewhere it should not be. The field
that existed for that purpose reports a constant.

Two further limits, stated rather than padded. **Revocation is worse than detection here.** Unit 42
note that after a Golden compromise, "in Google's current implementation, there is no way to rotate
or revoke the SDS, meaning all current and future synced passkeys remain protected by the same master
key". A defender who detects this correctly still has no clean remediation at the credential layer.
**And every detection in section 4 is an endpoint detection.** If an attacker has code execution on
the endpoint, the endpoint is the control surface, the credential layer is not, and passkeys are not
the largest problem in the room.

---

## 7. What we do not claim

**We do not claim passkeys are broken, or that anyone should return to passwords.** The cryptography
is intact, the researchers say so, and the anti-phishing property that motivates passkeys is
untouched. A synced passkey remains substantially safer than a password for the overwhelming majority
of users and threats. Our narrower claim: **synchronisation changes what post-compromise persistence
looks like, and removes a detection primitive in the process.**

**We do not claim negligence.** The constant counter is a direct and predictable consequence of a
feature users want, and Google's stated objection to coordinated counters is reasonable on its face.

**We do not claim the vendors responded badly.** They did not. eBay corrected its validation after
disclosure. GitHub was already correct and the attack fails there. Google removed the security domain
secret from Chrome's logging output following the report. Coordinated disclosure worked.

**We do not claim our detections are proven.** None of section 4 was built or measured. Section 4.4
we could not build at all. Section 4.5 we expect to be noisy for the reasons stated there.

**What would falsify the central argument.** If a major synced-passkey provider shipped a coordinated,
centrally maintained signature counter that produced monotonic values across a user's devices, then
clone detection would return for that provider's credentials and section 3 would apply only to the
providers that had not. That is an empirical question with a date on it, and it is worth revisiting.

---

## 8. Patch state as verified on 2026-08-04

Checked directly on the day of writing, one day after publication, because this is moving.

| Item | State | Basis |
|---|---|---|
| eBay UV flag validation | **Fixed** | Unit 42, in the publication |
| GitHub UV flag validation | **Was already correct**; attack fails | Unit 42, in the publication |
| Security domain secret in `chrome://device-log/FIDO` | **Removed** | Unit 42, in the publication |
| Security domain secret in Chrome process memory | **Not fixed.** "The SDS is still sent to the client and remains accessible in Chrome's process memory" | Unit 42, in the publication |
| UV key attestation validation in the cloud authenticator | **Acknowledged, no public fix.** Unit 42 cite issue 464996836 | Unit 42; tracker entry is not publicly readable |
| Coordinated signature counters | **Not implemented**, described by Google as difficult | Unit 42, in the publication |
| SDS rotation or revocation | **Not available** in the current implementation | Unit 42, in the publication |
| CVE identifiers | **None found** | Our search, 2026-08-04 |
| Google public statement on full remediation | **None found.** Contemporaneous reporting of 3 August 2026 records that Google had not responded to a request for comment on whether the attacks are fully addressed | BleepingComputer, 3 August 2026 |
| Chrome Stable desktop | 151.0.7922.75/.76 for Windows and Mac, released 4 August 2026. The release announcement makes no reference to passkeys, WebAuthn, Google Password Manager or credential storage, and lists no related CVE | Chrome Releases blog, retrieved 2026-08-04 |

**Nothing had moved between publication on 3 August and our check on 4 August**, and the two attacks
with the highest impact, Silver and Golden, are both unmitigated at the provider as of that check.
Anyone reading this later should re-verify every row.

---

## 9. References

1. Olshtein, A., *Passwordless Authentication Security Risks* ("Pass-ta-key", "Silver Pass-ta-key",
   "Golden Pass-ta-key"), Unit 42, Palo Alto Networks, 3 August 2026.
   https://unit42.paloaltonetworks.com/passwordless-authentication-security-risks/
2. W3C Web Authentication: An API for accessing Public Key Credentials, Level 3, editor's draft
   source (`w3c/webauthn`, `index.bs`, `main`), retrieved 2026-08-04. Sections 6.1 (Authenticator
   Data), 6.1.1 (Signature Counter Considerations), 6.1.3 (Credential Backup State), 7.2 (Verifying
   an Authentication Assertion). We quote the editor's draft because it is the text we retrieved and
   verified character for character; wording in the published Level 2 Recommendation differs in minor
   respects, though not in any way that changes the argument in section 3.
3. Saluca Labs, *Detection Without Indicators: Agent-Originated Intrusion*, 2026.
   DOI 10.5281/zenodo.21770781.
4. Saluca Labs, *Ambient Authority at the Controller*. DOI 10.5281/zenodo.21752846.
5. Saluca Labs, *Machine-Speed Intrusion*. DOI 10.5281/zenodo.21686547.
6. BleepingComputer, *New Pass-ta-key attacks let malware hijack Google-synced passkeys*,
   3 August 2026.
7. Chrome Releases, *Stable Channel Update for Desktop*, 4 August 2026.

---

*Saluca Labs. Cristian Ruvalcaba and the Saluca Agentic AI Research Team.*
