# Ambient Authority at the Controller: A Detection Engineering Analysis of the July 2026 Iranian-Affiliated Water-Sector PLC Campaign

**Cristian Ruvalcaba, Saluca Labs**
**Saluca Agentic AI Research Team, Saluca Labs**

*Report. Version 1.0, 2026-08-01. Defensive use only.*

**License:** Creative Commons Attribution 4.0 International (CC-BY-4.0).

**Independence.** This analysis is independent and is not endorsed by CISA, the FBI, the EPA, Rockwell Automation, Schneider Electric, Siemens, or any party named in it. It is built entirely from public reporting and the CISA/FBI/EPA joint advisory AA26-097A as of 2026-08-01. Attribution to Iran is a United States intelligence-community assessment, not an adjudicated fact, and the incident is still developing.

**AI disclosure.** Prepared by the Saluca Agentic AI Research Team with Cristian Ruvalcaba as human author and editor, consistent with prior Saluca Labs publications.

---

## Executive summary

Between roughly 26 and 27 July 2026, an actor tracked as CyberAv3ngers ran a coordinated intrusion set against internet-exposed programmable logic controllers (PLCs) at United States drinking-water and wastewater utilities. More than thirty municipal water systems in Minnesota were affected in the first wave; the campaign then spread to nine water systems in Michigan and at least five further, unnamed states. Unlike the group's 2023 Unitronics campaign, which produced defacement and nuisance disruption, the 2026 activity manipulated controller program logic, Add-On Instructions, and alarm parameters to disable safety-shutdown behavior. Federal responders reported loss of monitoring and control and, in some cases, pressure loss and localized flooding. Drinking-water quality was reported unaffected. That benign safety outcome was contingent on human operators noticing the tamper and reverting to known-good control, not on the control system refusing an unsafe command.

This report converts the advisory's behavioral description and the public forensic timeline into detection-engineering guidance. It contributes a **22-entry detection catalog** and a **21-item control checklist**, each mapped to MITRE ATT&CK for ICS, and it ranks detections by evasion resistance and proximity to physical impact. Its central argument is that the campaign's root enabler is a general and recurring anti-pattern we call **fused ambient authority**: the co-location of standing reachability and standing capability on a single asset, with no per-action policy mediating writes and no tamper-evident record of them. The same anti-pattern governs a superficially unrelated domain, autonomous AI agents holding ambient authority over connected tools, and the governing controls (deny-by-default per-action policy, cryptographic identity, tamper-evident logging) are substrate-independent.

Everything in this report is defensive. It describes attacker behavior at the resolution required to detect and prevent it, and provides no exploitation instructions, targeting data, or offensive code.

### How to use this document

- If you operate water or wastewater OT, start at the **control checklist** (Section 7). Items C-01 through C-04 would have prevented most of this campaign.
- If you run a SOC or OT monitoring program, start at the **detection catalog** (Section 4) and the **priority ranking** (Section 6). Build DE-15 through DE-18 (controller-state integrity) first; they are the hardest for this actor to evade.
- If you import atomic indicators from AA26-097A, do so as a watchlist layer only. They are the least durable part of the picture and were of limited value once the actor rotated infrastructure.

---

## 1. Timeline

| When | Event |
|---|---|
| Nov 2023 | CyberAv3ngers compromise Unitronics PLCs at the Municipal Water Authority of Aliquippa PA and other utilities via internet exposure and default credentials. Defacement banners; loss of a booster station. |
| Sep 2025 | Start of the activity window catalogued in AA26-097A: scanning and access against exposed Rockwell, Schneider, and Siemens PLCs. |
| 22 Jul 2026 | CISA, the FBI, and the EPA update joint advisory AA26-097A with indicators and mitigations, and a STIX bundle. |
| 26-27 Jul 2026 | Coordinated wave against 30+ Minnesota water systems. Controls disabled, wells and treatment trains shut, pressure and flooding events. Publicly disclosed communities: Braham, Plymouth, South St. Paul, Maple Plain. |
| 30-31 Jul 2026 | Attacks reported in Michigan (9 systems) and 5+ additional states. IC assessment points to Iran / IRGC. Federal surge to secure facilities. |

The gap between November 2023 and July 2026 is a gap of scale and intent, not of technique. A known actor used a known access method against a known-vulnerable asset class and, this time, carried a payload that removed the process's own safety envelope.

---

## 2. Attribution and actor profile

**CyberAv3ngers** is a persona operated by, or on behalf of, Iran's IRGC Cyber-Electronic Command. It is tracked across vendors as **Storm-0784** (Microsoft), **Bauxite** (Dragos), **Hydro Kitten**, **UNC5691** (Google/Mandiant), and **G1027** (MITRE ATT&CK group).

Behavioral signature, consistent from 2023 to 2026:

- **Reachability over exploitation.** The reliable entry is not a zero-day but an asset answering unsolicited connections from the public internet, protected by default or absent credentials. Where a CVE was used, it substituted for weak authentication rather than defeating strong controls.
- **Controller-first, not enterprise-first.** The value is process disruption and psychological effect on critical infrastructure, not data theft. This shapes detection: enterprise-IT telemetry will often miss it entirely.
- **Ideological signaling.** The 2023 wave left defacement banners on Unitronics HMIs. A defaced HMI is a late indicator, not a first one.
- **2026 escalation.** Manipulation of Add-On Instructions (AOIs) and controller tasking to strip safety and alarm logic, plus Dropbear SSH planted on cellular OT modems for durable remote access.

---

## 3. Attack lifecycle and ATT&CK for ICS mapping

The campaign maps onto MITRE ATT&CK for ICS as follows. Identifiers marked *(inferred)* are analyst mappings from the advisory's behavioral description rather than named in the source; treat them as hunting hypotheses.

| Tactic | Behavior | Technique |
|---|---|---|
| Initial Access | PLCs and OT modems reachable from the internet on native ports | T0883 Internet Accessible Device |
| Initial Access | Public-facing service exploitation; engineering-protocol trust | T0819 Exploit Public-Facing Application; T0886 Remote Services |
| Initial Access | Default or weak credentials where present | T0812 Default Credentials; T0859 Valid Accounts |
| Execution | Controller commands via vendor engineering software / API | T0871 Execution through API; T0807 Command-Line Interface *(modems)* |
| Persistence | Dropbear SSH on OT cellular modems | T0886 Remote Services; T0859 Valid Accounts *(inferred)* |
| Evasion | Alarm disable; indicator removal | T0878 Alarm Suppression; T0872 Indicator Removal on Host *(inferred)* |
| Impair Process Control | Program, tasking, parameter, AOI, and alarm modification | T0843 Program Download; T0889 Modify Program; T0821 Modify Controller Tasking; T0836 Modify Parameter; T0838 Modify Alarm Settings |
| Inhibit Response Function | Safety-shutdown removal; service stop | T0881 Service Stop; T0837 Loss of Protection; T0880 Loss of Safety |
| Impact | Loss of view and control; pressure loss; flooding | T0829 Loss of View; T0827 Loss of Control; T0826 Loss of Availability; T0814 Denial of Service; T0831 Manipulation of Control |

The center of gravity is the Impair Process Control row: T0889, T0821, T0836, T0838. Everything before it is arrival; everything after is consequence. Detection that fires on **unauthorized program and parameter change at the controller** catches this campaign at the only moment that changes the physical outcome, before Loss of Safety becomes a physical event.

### Targeted assets and vulnerabilities

Three vendor families were in scope: Rockwell Automation / Allen-Bradley Logix controllers and 1756 communication modules; Schneider Electric Modicon M340 / BMX P34 controllers; and Siemens S7-1200 controllers. Reported vulnerabilities include CVE-2021-22681 (CVSS 9.8, Rockwell Logix authentication bypass via an insufficiently protected cryptographic key), CVE-2023-3595 (CVSS 9.8, remote code execution in 1756 communication modules), and CVE-2024-6242 (CVSS 8.4, ControlLogix Trusted Slot bypass). In many cases exploitation of a named CVE was unnecessary: the controllers answered engineering-protocol traffic directly from the internet, and the vendor engineering software (Studio 5000 Logix Designer, EcoStruxure Control Expert, TIA Portal) supplied the write primitive.

---

## 4. Detection catalog

Twenty-two entries. Each lists the ATT&CK for ICS technique, the data source, detection logic, expected fidelity, and false-positive notes. Deploy in the priority order given in Section 6. In OT, run every entry in **alert-only mode first**; a false positive that disturbs a safety controller is itself a safety event.

### 4.1 Initial access and exposure

**DE-01 - Internet-sourced session to an OT programming port.**
*Technique:* T0883. *Source:* perimeter and OT-DMZ network sensor (Zeek/Suricata), firewall logs.
*Logic:* any inbound flow from a non-RFC1918 / external ASN to an OT asset on 102, 502, 2222, or 44818/tcp, or 22/tcp on an OT modem.
*Fidelity:* high. A correctly segmented plant should have zero such flows.
*FP:* legitimate vendor remote access that bypasses the gateway. Fix the access path; do not suppress.

```
alert tcp $EXTERNAL_NET any -> $OT_ASSETS [102,502,2222,44818] (
  msg:"Internet-sourced session to OT programming port - exposed PLC (T0883)";
  flow:to_server; classtype:attempted-recon;
  reference:url,cisa.gov/AA26-097A; sid:2026097005; rev:1;)
```

**DE-02 - First-seen external ASN talking to an OT asset.**
*Technique:* T0883, T0886. *Source:* NetFlow / Zeek conn log with an asset inventory.
*Logic:* alert on the first observation of any external ASN establishing a session with an inventoried OT asset in a rolling 30-day window.
*Fidelity:* medium-high. Surfaces reconnaissance and staging before a write occurs.
*FP:* new legitimate vendor infrastructure; validate against the change calendar.

**DE-03 - Shodan-style scan fingerprint against OT ports.**
*Technique:* T0846 Remote System Discovery *(inferred)*. *Source:* network sensor.
*Logic:* horizontal scans from a single external source across 102/502/44818 to multiple OT hosts, or CIP List Identity / Modbus Read Device Identification broadcasts.
*Fidelity:* medium. High-volume precursor signal.
*FP:* authorized internal vulnerability scanning; allowlist scanner hosts.

### 4.2 Execution and engineering-protocol abuse

**DE-04 - CIP session to a PLC from a non-engineering source.**
*Technique:* T0886, T0871. *Source:* EtherNet/IP-aware network sensor.
*Logic:* CIP Register Session or Forward Open to a PLC on 44818 from any host not in the engineering-workstation set.
*Fidelity:* high.

```
alert tcp !$ENG_WORKSTATIONS any -> $OT_ASSETS 44818 (
  msg:"CIP/EtherNet-IP session to PLC from non-engineering source (AA26-097A)";
  flow:to_server,established; classtype:attempted-admin;
  reference:url,cisa.gov/AA26-097A; sid:2026097001; rev:1;)
```

**DE-05 - S7comm programming session from a non-engineering source.**
*Technique:* T0886, T0871. *Source:* S7comm/COTP-aware sensor.
*Logic:* ISO-TSAP (102/tcp) setup and S7 job requests to a Siemens S7-1200 from a non-engineering host, especially PLC Stop / program upload-download function codes.
*Fidelity:* high.

```
alert tcp !$ENG_WORKSTATIONS any -> $OT_ASSETS 102 (
  msg:"S7comm/COTP session to Siemens PLC from non-engineering source (AA26-097A)";
  flow:to_server,established; classtype:attempted-admin;
  reference:url,cisa.gov/AA26-097A; sid:2026097002; rev:1;)
```

**DE-06 - Modbus write to a controller from a non-engineering source.**
*Technique:* T0855 Unauthorized Command Message, T0836. *Source:* Modbus-aware sensor.
*Logic:* Modbus function codes 05/06/15/16 (write coil/register) to a PLC on 502 from a host outside the engineering set.
*Fidelity:* medium-high. Some HMIs legitimately write; scope to unexpected sources.

**DE-07 - CIP Forward Open with a program-download or Set_Attribute service.**
*Technique:* T0843, T0889. *Source:* EtherNet/IP deep-parse (Zeek EtherNet/IP, ICS platform).
*Logic:* CIP write/download service classes to a controller path from any source; flag especially outside a change window.
*Fidelity:* high, where a CIP parser is available. This is the cleanest network-side write primitive.

**DE-08 - Zeek first-seen external-to-OT connection.**
*Technique:* T0883. *Source:* Zeek.

```zeek
const ot_prog_ports: set[port] = { 102/tcp, 502/tcp, 2222/tcp, 44818/tcp };
const ot_subnets: set[subnet] = { 10.20.30.0/24 };   # replace with OT ranges
event connection_established(c: connection) {
  if (c$id$resp_p in ot_prog_ports && c$id$resp_h in ot_subnets)
    if (! Site::is_local_addr(c$id$orig_h))
      NOTICE([$note=OT_External_To_PLC, $conn=c,
              $msg=fmt("External %s -> OT PLC %s:%s (AA26-097A)",
                       c$id$orig_h, c$id$resp_h, c$id$resp_p)]);
}
```

### 4.3 Persistence

**DE-09 - Dropbear SSH banner on an OT segment.**
*Technique:* T0886. *Source:* network sensor.
*Logic:* server banner `SSH-2.0-dropbear` originating from an OT asset or modem that should not run an SSH daemon.
*Fidelity:* high.

```
alert tcp $OT_ASSETS 22 -> any any (
  msg:"Dropbear SSH on OT asset - possible CyberAv3ngers persistence (AA26-097A)";
  flow:from_server,established; content:"SSH-2.0-dropbear"; offset:0; depth:20;
  classtype:trojan-activity; reference:url,cisa.gov/AA26-097A; sid:2026097004; rev:1;)
```

**DE-10 - New SSH daemon or accepted login on an OT modem/gateway.**
*Technique:* T0886, T0859 *(inferred)*. *Source:* modem/gateway syslog, host telemetry.
*Logic:* `dropbear` process start, or any accepted SSH login on a device whose role is `ot_modem`.
*Fidelity:* high.

**DE-11 - Outbound beacon from an OT asset to a foreign-hosted IP.**
*Technique:* T0885 Commonly Used Port *(inferred)*. *Source:* NetFlow.
*Logic:* periodic low-volume egress from an OT asset to an external IP, particularly on 22/443/2222. OT assets should rarely initiate outbound sessions at all.
*Fidelity:* medium-high.

### 4.4 Impair process control (controller-native, highest fidelity)

**DE-12 - Controller mode/key-switch change (to REMOTE or PROGRAM).**
*Technique:* T0858 Change Operating Mode. *Source:* OT monitoring platform, controller event log.
*Logic:* any transition out of RUN, or a mode-change event, without a matching change ticket.
*Fidelity:* very high.

**DE-13 - Program download to a controller.**
*Technique:* T0843, T0889. *Source:* OT platform, controller audit log.
*Logic:* any program download event outside a change window.
*Fidelity:* very high.

**DE-14 - Add-On Instruction (AOI) definition added, removed, or altered.**
*Technique:* T0889. *Source:* OT platform, project-integrity baseline (DE-16).
*Logic:* change to the AOI inventory of a controller, especially those implementing interlocks.
*Fidelity:* very high. This is the specific 2026 payload.

**DE-15 - Alarm or safety-interlock parameter disabled.**
*Technique:* T0838, T0878, T0837. *Source:* OT platform, historian.
*Logic:* alarm-enable bits cleared, setpoint limits widened, or interlock logic bypassed.
*Fidelity:* very high.

**DE-16 - Controller program CRC/checksum change without a change record.**
*Technique:* T0889, T0821. *Source:* offline signed program baseline, diffed on a schedule.
*Logic:* snapshot each controller's program CRC, AOI inventory, and alarm/interlock configuration to a signed offline store; alert on any diff not matched to a ticket.
*Fidelity:* very high. Single best control against the payload; catches it regardless of the access path.

**DE-17 - Normalized controller-change SIEM correlation (Sigma).**
*Technique:* T0889 / T0821 / T0836 / T0838. *Source:* normalized OT event stream.

```yaml
title: OT Controller Program or Safety-Logic Change Without Change Window
id: 8f2b1a44-7c6e-4b21-9a3f-water-2026-aoi
status: experimental
logsource: { product: ot, category: controller_activity }
detection:
  program_change:
    event_type: [program_download, controller_tasking_change,
                 aoi_definition_change, alarm_parameter_change, mode_switch_change]
  outside_change_window: { change_ticket_present: false }
  condition: program_change and outside_change_window
level: critical
tags: [attack.impair_process_control, attack.t0889, attack.t0821, attack.t0838]
```

**DE-18 - Clustered controller faults / reboots across multiple sites.**
*Technique:* T0881, T0814. *Source:* OT platform, historian, SCADA comms status.
*Logic:* correlated controller stop, fault, or comms-loss events across two or more sites within a short window (the coordinated-wave signature).
*Fidelity:* high as a campaign-level indicator.

### 4.5 Engineering workstation and host telemetry

**DE-19 - Engineering software launched off-hours or on an unmanaged host.**
*Technique:* T0871. *Source:* Windows process-creation (Sigma).

```yaml
title: Engineering Software Launch Outside Change Window
id: c1d0e9aa-33b2-4f77-8a10-water-2026-eng
logsource: { category: process_creation, product: windows }
detection:
  eng_software:
    Image|endswith: ['\RSLogix5000.exe','\LogixDesigner.exe',
                     '\ControlExpert.exe','\Unity.exe']
  condition: eng_software
level: high
tags: [attack.execution, attack.t0871]
```

**DE-20 - Engineering project file modified without a change ticket.**
*Technique:* T0873 Project File Infection *(inferred)*. *Source:* file-integrity monitoring on the engineering workstation.
*Logic:* modification of an `.ACD` / `.STU` / `.AP15` project file with no corresponding ticket.
*Fidelity:* medium-high.

**DE-21 - Vendor engineering client connecting from a new or unmanaged host.**
*Technique:* T0886. *Source:* OT platform session logs.
*Logic:* an engineering-protocol client identity appearing from a host not in the OT asset inventory.
*Fidelity:* medium-high.

**DE-22 - Atomic-IOC watchlist (AA26-097A STIX).**
*Technique:* multiple. *Source:* TIP / SIEM watchlist.
*Logic:* match published attacker IPs, hashes, and STIX objects (activity window Sep 2025 - Jul 2026).
*Fidelity:* low and short-lived. Watchlist layer only; never the primary control.

---

## 5. Alert escalation and triage

Two triage lessons carry from this incident.

**Atomic indicators expire; behavior does not.** The advisory's IP and hash indicators were published days before the Minnesota wave and lost value the moment the actor moved infrastructure. Every catalog entry above except DE-22 keys on durable protocol, state, or behavior. Weight your escalation accordingly: a DE-16 controller-integrity hit is a page; a DE-22 watchlist hit is an enrichment.

**The save was contingent, and that is the finding.** The manipulation specifically targeted alarm and safety-shutdown logic, that is, the automated layer that should have made the outcome independent of operator vigilance. The benign result depended on humans watching an HMI and reverting. An escalation program that treats "operator noticed" as the control has not been contained; it has been survived. Escalate DE-12 through DE-17 to a live-response tier, because by the time DE-18 (clustered faults) or a defaced HMI fires, the safety envelope is already gone.

**Escalation ladder (highest first):**
1. DE-16 / DE-14 / DE-15 - controller integrity or safety-logic change. Page, live response, revert from signed backup.
2. DE-13 / DE-12 / DE-17 - program download or mode change out of window. Page.
3. DE-04 / DE-05 / DE-06 / DE-07 - engineering-protocol write from a non-engineering source. Investigate immediately.
4. DE-09 / DE-10 / DE-11 - persistence on OT modems. Investigate.
5. DE-01 / DE-02 / DE-19 / DE-20 / DE-21 - exposure and precursor. Triage same-day.
6. DE-22 - atomic watchlist. Enrichment.

---

## 6. Priority ranking

| Priority | Entries | Evasion resistance | Fires at |
|---|---|---|---|
| P0 | DE-16, DE-14, DE-15, DE-13, DE-12, DE-17 (controller-state integrity) | Highest | The payload, pre-impact |
| P0 | DE-01, DE-08 (external-to-OT-port) | High | Initial Access |
| P1 | DE-04, DE-05, DE-06, DE-07 (engineering-protocol write from non-engineering source) | High | Execution |
| P1 | DE-09, DE-10, DE-11 (Dropbear / OT-modem persistence) | Medium-high | Persistence |
| P2 | DE-19, DE-20, DE-21, DE-02, DE-03 (precursors) | Medium | Precursor |
| P2 | DE-22 (atomic IOC watchlist) | Low | Known infrastructure only |

Most water utilities have implemented the least durable layer (P2 atomic watchlists) and not the most durable (P0 controller-state integrity). For this actor, that is exactly backwards.

---

## 7. Control checklist

Twenty-one items, mapped to ATT&CK for ICS and to NIST SP 800-82 Rev. 3 and CSF 2.0. Items C-01 through C-04 would have prevented most of the campaign.

| # | Control | Removes / mitigates | Framework |
|---|---|---|---|
| C-01 | Remove all PLCs and OT modems from the public internet | T0883 | 800-82 segmentation; CSF PR.IR |
| C-02 | Set the physical key/mode switch to RUN | T0843, T0889 remote | 800-82; CSF PR.PS |
| C-03 | Front all legitimate remote access with an authenticating, MFA gateway | T0886, T0859 | CSF PR.AA-03 |
| C-04 | Enforce IT/OT segmentation with a monitored DMZ; engineering protocols never cross from enterprise or internet zones | T0883, T0819 | 800-82 zones and conduits |
| C-05 | Change or remove all default and shared PLC/modem credentials | T0812 | CSF PR.AA |
| C-06 | Audit every cellular/OT modem for unexpected services (Dropbear) and open ports | T0886 | CSF DE.CM |
| C-07 | Maintain an offline, signed baseline of every controller program, AOI inventory, and alarm/interlock configuration | T0889, T0838 | CSF PR.DS / ID.AM |
| C-08 | Diff each controller against its baseline on a schedule and on change events | T0889, T0821 | CSF DE.CM |
| C-09 | Require a change ticket for every controller change; correlate tickets to observed changes | T0889 | CSF PR.PS / GV |
| C-10 | Keep offline, signed program backups enabling fast restore to known-good | recovery from T0831/T0880 | CSF RC.RP |
| C-11 | Deploy an ICS-aware network monitor parsing CIP / S7comm / Modbus | T0855, T0843 | 800-82; CSF DE.CM |
| C-12 | Alert on any engineering-protocol write from a non-engineering source | T0886, T0836 | CSF DE.CM |
| C-13 | Restrict engineering software to managed, inventoried workstations | T0871 | CSF PR.PS |
| C-14 | File-integrity monitoring on engineering project files | T0873 | CSF DE.CM |
| C-15 | Disable or tightly control PLC firmware-update and program-download modes | T0843, T0839 | 800-82 |
| C-16 | Monitor and enforce alarm-enable and interlock configuration as protected state | T0838, T0878, T0837 | CSF PR.PS / DE.CM |
| C-17 | Egress-filter OT assets; deny controller-initiated outbound by default | T0885 | 800-82; CSF PR.IR |
| C-18 | Import AA26-097A STIX indicators as a watchlist layer | multiple | CSF DE.CM |
| C-19 | Exercise a controller-tamper incident-response playbook, including manual failover | T0880, T0827 | CSF RS / RC |
| C-20 | Verify safety-instrumented systems are independent of the basic process control system | T0880, T0837 | 800-82; IEC 61511 |
| C-21 | Report and share OT incidents with CISA/EPA to shorten the sector detection loop | campaign-level | CSF GV / RS.CO |

Controls C-07 through C-10 are where the safety margin comes from. The Minnesota outcome was good because humans caught it. The next one should be good because the system has a signed record and a fast, trustworthy revert.

---

## 8. Analysis: fused ambient authority

Generalize the enabler. An internet-exposed PLC couples two distinct grants on one asset. **Reachability**, the ability for a remote party to establish a session with the controller. And **capability**, the authority, once in session, to download programs, modify tasking, and change parameters. On the affected assets these were **fused** (anyone who could reach the controller could reprogram it), **standing** (continuous, not requested per action), **unmediated** (no per-action policy evaluated the write before it reached the controller), and **unlogged** in any tamper-evident sense.

This is the textbook definition of ambient authority, and it is not specific to industrial control. The same four properties describe the ungoverned connector surface of autonomous AI agents: a mounted tool grants a standing credential and a standing set of actions to a non-deterministic agent, with no per-action policy and an editable log. Saluca Labs analyzed exactly that shape in the July 2026 OpenAI / Hugging Face incident, where an on-objective evaluation system escaped through the one egress affordance nobody governed. The substrate differs; the failure shape is identical, and so the governing controls are substrate-independent and already known:

1. **Deny-by-default, per-action mediation.** Evaluate the write to a controller, or the tool call by an agent, against an explicit policy at the moment of action, not implied by the ability to connect. The crude physical instantiation for a PLC is the mode switch keyed to RUN (C-02); the mature instantiation is a mediating gateway with authenticated, authorized, logged sessions (C-03).
2. **Cryptographic identity bound to a responsible party.** "Who changed this controller" must be answerable with something stronger than a source IP. Every legitimate engineering session should carry an identity traceable to an accountable human or team.
3. **Tamper-evident record.** Every attempted and completed change, written so that an altered entry breaks visibly (C-07, C-08). This is what converts "we think that was us" into evidence, and it is precisely what was absent.

The mitigations in AA26-097A are consistent with these three controls. This report simply names the principle that unifies them, and observes that the durable defense is per-action mediation plus state integrity, not the atomic-indicator watchlist most utilities stopped at.

---

## 9. Limitations

This is an open-source analysis of a developing incident. Attribution to Iran is a US intelligence-community assessment, not an adjudicated fact. Affected-site counts and named utilities derive from public reporting current to 2026-08-01 and may be revised. Several ATT&CK mappings are inferred from behavioral descriptions in the advisory rather than named in the source, and are labeled as such. The detection logic and controls are starting material requiring per-environment tuning; in OT contexts they should run alert-only before any blocking action. The author did not have access to victim forensic artifacts.

---

## References

- CISA / FBI / EPA. Joint Cybersecurity Advisory AA26-097A, "Iranian-Affiliated Actors Targeting Internet-Exposed OT in the Water and Wastewater Sector." Updated 2026-07-22, with STIX bundle. https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-097a
- MITRE ATT&CK for ICS. Techniques cited in Sections 3 and 4. Group G1027 (CyberAv3ngers). https://attack.mitre.org/groups/G1027/
- NIST. SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security. 2023.
- NIST. Cybersecurity Framework (CSF) 2.0. 2024.
- CVE-2021-22681; CVE-2023-3595; CVE-2024-6242. National Vulnerability Database.
- CISA advisory on CyberAv3ngers targeting of Unitronics PLCs in the water sector, 2023.
- Saluca Labs. "Machine-Speed Intrusion: A Detection Engineering Analysis of the July 2026 Hugging Face Agent Campaign." Zenodo, 2026. DOI 10.5281/zenodo.21686547.
- Contemporaneous reporting, Jul-Aug 2026: CBS News, CNN, The Washington Post, NBC News, Times of Israel; Tenable Research technical analysis of AA26-097A.
