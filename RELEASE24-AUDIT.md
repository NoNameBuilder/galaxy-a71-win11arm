# RELEASE24-AUDIT — v0.2.0-alpha gate-state delta since RELEASE23 (report only)

Lane RELEASE24. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s each);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release24/` (deleted at end, verified absent). Logs
`logs/phase-release24-*.log`. Harness `scripts/test-release24.py`.
Sources read: `RELEASE23-AUDIT.md` PRESENT (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G7 STOCKZIP1
CP/CSC file-presence census), chain `READINESS-CHAIN: PRESENT-L1-L5`,
G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` refined applicable-4096
carried, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND`, DEVSESS1 spec≠evidence
carried), `GUIDE42-AUDIT.md` PRESENT at snapshot (STOCK-READY L40 replaced
in place, 42 lines preserved, STOCKZIP1 CP/CSC absence + slot readiness
`2/4` folded into `STOCK-READY.md` only), sibling `HEALTH45-AUDIT.md`
snapshot-or-absent (PRESENT at snapshot — `scripts/test-hangsynth25.py`
FAIL-STATE rc1, see §0/§1 G5), sibling `STATUS31-AUDIT.md`
snapshot-or-absent (PRESENT at inventory snapshot, script ABSENT at
snapshot mid-landing — `CLAIMS: 13`, status `CHANGED: 2` C1 HEAD + C7
disk only, `UNCHANGED: 11`; C11 `PASS: 0 BLOCKED: 7` carried, see §0),
sibling `SHAFIX49-AUDIT.md` snapshot-or-absent (ABSENT at inventory
snapshot — audit ABSENT, script ABSENT, tmp in-flight, see §0).

Gate delta rule this lane: RELEASE23 verdict quoted per gate, then
current evidence checked in the same evidence form as `RELEASE23-AUDIT.md`
§1, then CHANGED/UNCHANGED on the verdict. A refined blocker under an
unchanged verdict is recorded in its own token column and counted
separately, not as a verdict change. This lane's one new refinement is
the HEALTH45 hangsynth25 FAIL-STATE under G5 (§1 G5, §3): GUIDE42's
in-place L40 edit superseded the GUIDE41 L40 verbatim that
`test-hangsynth25.py` asserts live, so that harness-pass subform of the
G5 evidence form changed (PASS→FAIL-STATE rc1, 1 check) under an
unchanged G5 verdict (both guides still unedited for this form). The
GUIDE42 fold itself — STOCKZIP1 `CP-PRESENT: NO` / `CSC-PRESENT: NO`
tokens + `slot readiness 2/4` now in `STOCK-READY.md` L40 in place — is
a restatement in the third doc only of the CP/CSC file-presence census
already counted in RELEASE23 under G7, so it is not re-counted as a new
G7 refinement; both-guides counts for those tokens are still 0. DEVSESS1
spec≠evidence is carried from RELEASE23 (spec ≠ evidence, spec ≠ dump):
no executed same-session PIT dump and no photo landed since RELEASE23
(live dump still 389 B junk, 0 BOOT entries, pit-parse rc2
`BOOT-SIZE-NOT-FOUND`). STATUS31 folds HEAD/disk status claims only, no
gate verdict. SHAFIX49 ABSENT at snapshot folds nothing. Hence no gate
flips; one blocker newly refined here (G5 hangsynth25 harness-pass
subform via GUIDE42/HEALTH45); RELEASE23 form `BLOCKER-REFINED: 1`
(G7 STOCKZIP1 CP/CSC census) and the G3 applicable-4096 refinement
carried are stated, not re-counted.

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 1
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (GUIDE42/HEALTH45/STATUS31 are sibling lanes'
landed work observed read-only here by stat/token counts only, SHAFIX49
ABSENT at snapshot; `pit-parse` run read-only on the existing junk
dump, rc2, `logs/phase-release24-pitparse.log`).

## GUIDE42 / HEALTH45 effect (STOCK-READY in-place readiness, hangsynth25 fail)

GUIDE42: `STOCK-READY.md` L40 replaced in place (1 line → 1 line,
42 lines post-edit, cap `<=42` kept; GUIDE31 ≤BOOT gates at L10/L37
preserved verbatim). Retained verbatim: `SLOT-ORDER-PROVEN` assignment
map, `CSC erases the phone, HOME_CSC keeps your data`,
`No temporal slot order asserted`. Added on L40: `BL-PRESENT: YES`,
`AP-PRESENT: YES`, `CP-PRESENT: NO`, `CSC-PRESENT: NO`,
`HOME_CSC-PRESENT: NO`, `slot readiness 2/4`,
`need same-package CP+CSC files for 4-slot load`. GUIDE42 harnesses
pass (guide42/stockready/safety1/stockzip1/guide41 rc0 per its audit).
Effect: STOCK-READY (third doc only) now carries the CP/CSC absence
tokens in the same form RELEASE23 counted from STOCKZIP1; both living
guides still count 0 for every such token (§1 G5/G7). The same L40 edit
superseded GUIDE41 L40 verbatim.

HEALTH45 (sibling snapshot): 12 listed harnesses + 1 substitute run,
`PASS: 11` executed / `FAIL-STATE: 1` / `ABSENT: 1`, TOTAL 13 rows.
The one FAIL-STATE is `scripts/test-hangsynth25.py` rc1:
`FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`
(`RESULT FAIL: 1 checks failed`), deterministic at captured state
(STOCK-READY unchanged during the sweep, 4344 B), not a race and not
the full gate-time harnsweep form. Effect: the downstream
STOCK-READY-verbatim harness-pass subform changed since RELEASE23 —
counted once here as the new G5 refinement (§3), not re-counted under
G6 (HEALTH45 is a 12-harness health snapshot, not the G6 gate-time
sweep form; baseline rc log carried, not re-run, 803.2s vs ≤60s cap).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release24-inventory.log`, checked
2026-12-12T02:33:04+02:00 this lane. Values are that snapshot, not a
live claim after it; HEAD and sibling state may move again (a landing
after the snapshot is a successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `d70cea05a5043b663fe39578218da6fc434b43ac` (`git rev-parse HEAD`, inventory log; RELEASE23 snapshot HEAD `049529e9523938a8b7847abbaa2f2c5e4d8ab500` carried); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE23-AUDIT.md` | PRESENT 31093 B 320 lines — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G7 STOCKZIP1 CP/CSC file-presence census), chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` refined applicable-4096 (`BOOT-SIZE-NOT-FOUND`, dump 389 B junk rc2, 0 BOOT entries), DEVSESS1 spec≠evidence carried |
| `GUIDE42-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 4313 B 82 lines, `scripts/test-guide42.py` PRESENT 4946 B, `logs/phase-guide42-*` count 9, `tmp/phase-guide42` absent) — STOCK-READY L40 replaced in place (42 lines preserved), added `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`, `slot readiness 2/4`, `need same-package CP+CSC files for 4-slot load`; L10/L37 ≤BOOT gates preserved; third doc only (STOCK-READY.md), not both guides |
| `HEALTH45-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 14231 B 244 lines, `scripts/test-health45.py` PRESENT 2848 B, `logs/phase-health45-*` count 18, `tmp/phase-health45` absent) — executed `PASS: 11`, `FAIL-STATE: 1`, `ABSENT: 1`, TOTAL 13; fail harness `scripts/test-hangsynth25.py` rc1 `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` (GUIDE42 L40 superseded GUIDE41 verbatim); substitute guide42 PASS; 12-harness health snapshot, not the G6 full gate-time sweep form |
| `STATUS31-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 35410 B 456 lines, `scripts/test-status31.py` ABSENT at snapshot mid-landing, `logs/phase-status31-*` count 1, `tmp/phase-status31` absent) — `CLAIMS: 13`, status `CHANGED: 2` (C1 HEAD + C7 disk), `UNCHANGED: 11`; C4 photo outstanding, C11 `PASS: 0 BLOCKED: 7` carried, C13 chain carried. Status claims, not release gates — folds no gate verdict change |
| `SHAFIX49-AUDIT.md` sibling | ABSENT at inventory snapshot (audit ABSENT, `scripts/test-shafix49.py` ABSENT, `logs/phase-shafix49-*` count 2, `tmp/phase-shafix49` exists in-flight at snapshot) — snapshot-or-absent stated; folds nothing this lane (successor recheck if it lands after the snapshot) |
| `STOCKZIP1-AUDIT.md` carried | PRESENT 12219 B 254 lines — verdict `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present (BL, AP); counted once in RELEASE23 under G7 (not re-counted here) |
| `DEVSESS1-AUDIT.md` carried | PRESENT 14658 B 293 lines — §§0-6 sequence spec only, parser `parsed_int` only (no multiplication, operator computes `BOOT_bytes = parsed_int × F`), `F = 4096`, `APPLICABLE-4096`, bisect first `1517568` B; spec ≠ evidence, no dump/photo executed (RELEASE23-carried); DEVSESS1 count 0 in both guides |
| `WEBSTOCK1-AUDIT.md` carried | PRESENT 10786 B 212 lines — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` counted once in RELEASE22, not re-counted in RELEASE23 or here; map BL→BL AP→AP CP→CP CSC/HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data; §3 Heimdall direct .lz4 `NO-EVIDENCE`, §4 CP/CSC not verified on disk (subform since refined by STOCKZIP1 in RELEASE23) |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only, 0 `Entry #` blocks); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (live re-run this lane, `logs/phase-release24-pitparse.log`) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (RELEASE23-carried positions, fd12 count 0 live this lane); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE23 snapshot 661 / 543); both: `stock AP is absent` count 1, `STOCKAP-AUDIT.md` count 0, `5853721210` count 0, `e965bdc6` count 0, `_meta_OS13` count 0, `WEBSTOCK1` count 0, `SLOT-ORDER-PROVEN` count 0, `DEVSESS1` count 0, `STOCKZIP1` count 0, `CP-PRESENT: NO` count 0, `slot readiness 2/4` count 0; Odin count TEST-GUIDE 1 / BISECT-PROTOCOL 0. `STOCK-READY.md` 42 lines: `SLOT-ORDER-PROVEN` count 1, `WEBSTOCK1` count 1, `CP-PRESENT: NO` count 1, `CSC-PRESENT: NO` count 2, `HOME_CSC-PRESENT: NO` count 1, `slot readiness 2/4` count 1, size/sha/`_meta_OS13` present there — third doc only, not both guides |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (carried from RELEASE23, not re-run; 803.2s vs ≤60s cap) |

## 1. Gate delta table G1–G7 — RELEASE23 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE23; a refined blocker token under
an unchanged verdict does not count as CHANGED. This lane counts one
new refinement (see §3): HEALTH45 hangsynth25 FAIL-STATE under G5
(GUIDE42 L40 in-place fold superseded GUIDE41 verbatim). The GUIDE42
STOCK-READY fold restates the RELEASE23-counted STOCKZIP1 CP/CSC census
in the third doc only and is not re-counted under G7; DEVSESS1 spec
consolidation and STATUS31 claims restate already-counted subforms and
fold no new refinement; SHAFIX49 ABSENT at snapshot folds nothing.

| Gate | RELEASE23 verdict (quote) | Current evidence check (RELEASE23 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE23 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS31 C4 photo outstanding carried; DEVSESS1 §5 specs the photo step but executes none; GUIDE42/HEALTH45 fold no photo; SHAFIX49 ABSENT at snapshot) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE23 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical script fd12 count 0 live (inventory log); 54 patches, none fd12-named; `apply_patch windows-acpi` … `apply_patch dwc3-host` carried. Carried blocker: No hang-fix patch landed in canonical script. GUIDE42/STATUS31 are doc/status only, HEALTH45 is a health snapshot, SHAFIX49 ABSENT at snapshot — no patch landed (hangsynth25 FAIL is a verbatim harness assert, not a patch) | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE23 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE23 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2). DEVSESS1 §§0-6 consolidation carried (live at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class `PIT-BOOT-OVERSIZE`, `≥ 1564672` → size-GO only GO*; `APPLICABLE-4096` line 528; `BOOT_bytes=67108864` line 529 `16384×4096=67108864` B, rejected 512B candidate 8388608 B rejected not applicable; line 530 flash gate STOP pending same-session device print-pit): DEVSESS1 §2.1 parser emits raw `parsed_int` only (no multiplication and no unit conversion), §2.2 `F = 4096` `APPLICABLE-4096`, §4 bisect first `1517568` B — consolidation of already-counted PITGATE1/WEBPIT3/GUIDE40 form, not new evidence. Gate PASS only on actual PIT dump evidence — spec ≠ dump, spec ≠ evidence: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all. RELEASE23 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump. Verdict PASS still needs executed dump+photo; DEVSESS1 executed neither | UNCHANGED | none new (live dump 389 B junk rc2 0 BOOT entries unchanged; remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, spec ≠ dump); DEVSESS1 consolidation restates already-counted applicable-4096 form, not re-counted) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE23 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS31 C4 carried; DEVSESS1 §5 specs `MemoryBaseAddress=` / `Exception at` SEC era vs DXE era discriminators but executes no session) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE23 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs unchanged since RELEASE23 snapshot: `TEST-GUIDE.md` 661 lines / `BISECT-PROTOCOL.md` 543 lines, gate table `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` STOP-all/oversize/GO* band intact; both-guides counts unchanged (WEBSTOCK1 0, SLOT-ORDER-PROVEN 0, STOCKAP-AUDIT.md 0, size `5853721210` 0, sha `e965bdc6` 0, `_meta_OS13` 0, DEVSESS1 0, STOCKZIP1 0, `CP-PRESENT: NO` 0, `slot readiness 2/4` 0 each guide; stale `stock AP is absent` count 1 each guide). New since RELEASE23: GUIDE42 edited `STOCK-READY.md` L40 in place (third doc only, 42 lines, CP/CSC tokens + `slot readiness 2/4` added) and its own harnesses pass per GUIDE42 audit; HEALTH45 records the downstream consequence — `scripts/test-hangsynth25.py` FAIL-STATE rc1 `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` because GUIDE42 L40 superseded GUIDE41 verbatim. That harness-pass subform changed, under an unchanged verdict. STATUS31 folds HEAD/disk claims only. Form still not fully met: edited-docs-in-both-guides form unmet. STATUS31 C11 carries `PASS: 0 BLOCKED: 7` | UNCHANGED | refined sub-blocker, verdict unchanged (HEALTH45 `scripts/test-hangsynth25.py` FAIL-STATE rc1, 1 check `STOCK-READY.md:40 GUIDE41 L40 verbatim live`, caused by GUIDE42 in-place L40 fold; remaining tokens: guides unchanged 661/543, stale `stock AP is absent` count 1 each guide, GUIDE42/STOCKZIP1/CP tokens 0 in both guides, STOCK-READY third doc only) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE23 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time full sweep rc log and no baseline-vs-new delta note found in sources read (HEALTH45 is a 12-harness health snapshot with its own HEALTH44 delta, not the full harnsweep gate form; STATUS31 is a 13-claim status snapshot — neither is the G6 form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE23 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (`stock AP is absent` count 1 each). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides. RELEASE22 counted WEBSTOCK1 `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` once under G7 and RELEASE23 counted STOCKZIP1 CP/CSC file-presence (`CP-PRESENT: NO` / `CSC-PRESENT: NO` verified on disk, `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present) once under G7 — neither re-counted here. GUIDE42 now folds that same STOCKZIP1 verdict into `STOCK-READY.md` L40 in place (`CP-PRESENT: NO` etc. as written, `slot readiness 2/4`, `need same-package CP+CSC files for 4-slot load`, 42 lines preserved) — third doc only, both-guides counts still 0 (WEBSTOCK1 0, SLOT-ORDER-PROVEN 0, STOCKZIP1 0, `CP-PRESENT: NO` 0, `slot readiness 2/4` 0). Form still not fully met: map not documented in both guides, CP/CSC files absent on disk per STOCKZIP1 verdict (carried), Heimdall `.lz4` direct `NO-EVIDENCE` (WEBSTOCK1 §3 carried, STOCKZIP1 §5 carried) | UNCHANGED | none new (GUIDE42 fold restates RELEASE22/RELEASE23-counted slot-order + STOCKZIP1 census in STOCK-READY only, not re-counted; remaining tokens: both-guides counts WEBSTOCK1 0 / SLOT-ORDER-PROVEN 0 / STOCKAP 0 / size 0 / sha 0 / `_meta_OS13` 0 / DEVSESS1 0 / STOCKZIP1 0 / CP 0, stale `stock AP is absent` count 1 each guide, CP/CSC files absent on disk) | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
audits observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE23 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:33:04+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE23) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; `APPLICABLE-4096` guide wording + DEVSESS1 spec only, spec ≠ dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE23 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE23 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
DEVSESS1 consolidates the form but supplies no dump; GUIDE42 folds
the G7 third-doc form only (§3). Even so gate PASS still needs
landed device PIT dump evidence with a stated `F` plus photo gates
G1/G4 (web/spec ≠ dump, on-device PIT dump required; size-GO ≠
flash-GO; slot-order map ≠ PIT dump ≠ both-guides fold).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38/GUIDE39/GUIDE40
  TEST-GUIDE wording + WEBPIT1/WEBPIT2/WEBPIT3 folds refine the PIT
  form as counted in RELEASE13/17/19; DEVSESS1 §§0-6 restates that
  form in one sequence — parser `parsed_int` only,
  `F = 4096` `APPLICABLE-4096`, bisect-first `1517568` — without
  executing it; RELEASE23 form still not fully met — `with G2 landed`
  unmet, FD embedded-only, PIT gate pending actual dump
  `PIT-BOOT-OVERSIZE` / `BOOT-SIZE-NOT-FOUND`, live dump
  389 B junk rc2 0 BOOT entries; `67108864` B guide arithmetic is
  wording only, web ≠ landed dump, PASS needs on-device PIT dump +
  photo gates G1/G4, verdict PASS still needs executed dump+photo)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- CHANGED count in summary is 0 — no gate verdict changed since RELEASE23
  (STATUS31 status `CHANGED: 2` are its C1 HEAD + C7 disk status claims,
  not release gates; its C11 carries `PASS: 0 BLOCKED: 7` unchanged)
- UNCHANGED count in summary is 7 — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — one blocker newly refined since RELEASE23,
  under an unchanged verdict. G5: refined sub-blocker only (HEALTH45
  PRESENT at snapshot recording `scripts/test-hangsynth25.py`
  FAIL-STATE rc1, 1 check `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`,
  `RESULT FAIL: 1 checks failed` — GUIDE42's in-place L40 fold
  superseded GUIDE41 L40 verbatim, so the downstream verbatim
  harness-pass subform of the G5 edited-docs form changed; GUIDE42's
  own harnesses still pass per GUIDE42 audit, both living guides still
  unchanged with counts 0 for the new tokens, verdict unchanged,
  counted once here by the RELEASE21 harness-subform precedent).
  G7: not newly refined (GUIDE42 fold puts the RELEASE23-counted
  STOCKZIP1 census — `CP-PRESENT: NO` / `CSC-PRESENT: NO` /
  `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, `slot readiness 2/4`
  wording — into `STOCK-READY.md` L40 only, both-guides counts
  WEBSTOCK1 0 / SLOT-ORDER-PROVEN 0 / STOCKZIP1 0 / `CP-PRESENT: NO` 0
  unchanged; a third-doc restatement of an already-counted census, not
  re-counted, cf. RELEASE23 GUIDE41 fold under STATUS28). DEVSESS1: not
  newly refined (consolidation only, spec ≠ evidence, not re-counted).
  G6: not newly refined (HEALTH45 is a 12-harness health snapshot, not
  the gate-time full sweep form; hangsynth25 fail counted once under
  G5, not re-counted under G6). G3: not newly refined (live dump
  389 B junk rc2 0 BOOT entries unchanged). G2: not refined (canonical
  fd12 count 0 live, `G2-NOT-LANDED` unchanged). STATUS31 C1/C7 are
  status claims — neither folds a gate change. SHAFIX49 ABSENT at
  snapshot folds nothing. Verdicts unchanged, hence nothing counted
  under the CHANGED summary.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE23, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (live re-run this lane) — no
  `parsed_int`, no `BOOT_bytes` derivable, no size-GO claim for the
  device this lane. `16384` blocks ×4096 arithmetic (`67108864` B
  verdict factor, 512 rejected `8388608` B) is web-PIT size-only with
  the applicability verdict landed and folded into the guide, not a
  device `BOOT_bytes` derivation. DEVSESS1 §2.1 restates the rule:
  parser emits raw `parsed_int` only, operator computes bytes.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8795136000`, margin `+1353216000` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release24.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, CHANGED/UNCHANGED summary counts,
  `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE23 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `d70cea05a5043b663fe39578218da6fc434b43ac` (RELEASE23 HEAD
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500` carried),
  GUIDE38/GUIDE39/GUIDE40 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `APPLICABLE-4096` line 528 + `BOOT_bytes=67108864` line 529,
  `FACTOR-CONFLICT` count 0 in guide),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump),
  GUIDE42 PRESENT-at-snapshot tokens (`CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4`,
  `need same-package CP+CSC files for 4-slot load`, L40 replaced in
  place, 42 lines preserved, L10/L37 ≤BOOT gates preserved),
  HEALTH45 PRESENT-at-snapshot tokens (hangsynth25 FAIL-STATE rc1,
  `STOCK-READY.md:40 GUIDE41 L40 verbatim live`, logs count 18,
  tmp absent),
  STATUS31 PRESENT-at-snapshot tokens (`CLAIMS: 13`, status
  `CHANGED: 2` C1/C7 claims carried inline, C4/C11/C13 tokens,
  script ABSENT at snapshot),
  SHAFIX49 ABSENT-at-snapshot tokens (audit ABSENT, script ABSENT,
  logs count 2, tmp exists in-flight at snapshot),
  DEVSESS1 carried tokens (§§0-6 sequence, parser `parsed_int` only,
  `F = 4096`, `APPLICABLE-4096`, bisect first `1517568`,
  spec ≠ evidence, verdict PASS still needs executed dump+photo),
  STOCKZIP1 carried tokens (`CP-PRESENT: NO`, `CSC-PRESENT: NO`,
  `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present, counted once
  in RELEASE23, not re-counted),
  WEBSTOCK1 carried tokens (`SLOT-ORDER-PROVEN` counted once in
  RELEASE22, not re-counted; CP/CSC-not-verified token),
  RELEASE23 carried tokens (G7 STOCKZIP1 census counted there,
  G3 applicable-4096 refinement carried, `BLOCKER-REFINED: 1` RELEASE23
  form noted in text, not re-counted),
  G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `BOOT-SIZE-NOT-FOUND`, the CHAIN token as found
  (`READINESS-CHAIN: PRESENT-L1-L5` plus the five L1–L5 tokens in §2,
  L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and
  L5 token as found `CHAIN-L5-FD12=PRESENT-PASS`), `16384` token,
  `67108864` token, FD12BUILD/R09FD4 PASS tokens quoted (not re-hashed
  live), and live rechecks (feeds listdir count 2 + symlink
  `readlink=mu_basecore-89034cbb`, HEAD via expected, GenFw bin PRESENT
  via expected path stat size 335784 + exec, wrapper 43 B stat, GenFds
  PRESENT-VIA-SYMLINK via expected path stat sizes, L4 r09rev PRESENT
  in `out/` listdir + stat size 1564672 only no hash, L5 boot12-fd12
  img stat + size 1564672 asserted, bisect 1517568 + pristine 1488896
  img stat asserted, PIT dump stat 389 asserted, TEST-GUIDE 522
  gate-table token and 528 `APPLICABLE-4096` token + 529
  `BOOT_bytes=67108864` token asserted live, STOCK-READY 42 lines +
  L40 CP/CSC/`slot readiness 2/4` tokens + L10/L37 ≤BOOT gates asserted
  live, both-guides WEBSTOCK1/SLOT/STOCKAP/size/sha/DEVSESS1/STOCKZIP1/
  CP/slot-readiness counts 0 + stale absent-AP count 1 asserted live,
  GUIDE42/HEALTH45/STATUS31/SHAFIX49/WEBSTOCK1/DEVSESS1 presence printed
  only snapshot-or-absent, canonical fd12 count 0 live, tag list
  `v0.1.0-alpha` only asserted live; DF and HEAD printed snapshot-only,
  not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release24/`, flips
  token `CP-PRESENT: NO` → `CP-PRESENT: YES` (all occurrences) in the
  tmp copy; seeded verify must FAIL rc1; production audit untouched
  (bytes before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release24/` removed, verified absent. Logs:
  `logs/phase-release24-*.log`.

Deliverables only: this audit, `scripts/test-release24.py`,
`logs/phase-release24-*.log`. No tag created, nothing pushed.
