# HANGSYNTH37-AUDIT — hang ruled-out registry v37 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth37/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth37-*.log`.
Base: `acpi/HANGSYNTH36-AUDIT.md` PRESENT (50734 B, 571 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (D36-01 DEVSESS3
`SPEC-CURRENT` at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44`, D36-02
PHONEREADY3 `RUNBOOK-CURRENT`), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged by
DEVSESS3/PHONEREADY3/RELEASE31 at v36; BISECT Safety `present locally yet`
context stale quoted at D36-01 (successor doc lane owns, no verdict flip).
This file is a delta vs v36, not a full registry reprint: no v36 verdict
flips on boot-cause; counts carried unchanged.
v37 delta facts: GUIDE45 LANDED — BISECT Safety AP-absent wording fixed
in place (`BISECT-PROTOCOL.md:62,67-69,74-75` only, 6 lines changed,
543 lines kept, BOOT gate/flash words untouched, no gate loosening);
the DEVSESS3-flagged BISECT context stale is therefore CLOSED in
BISECT-PROTOCOL (live stale tokens count 0, AP-present meta form live);
the TEST-GUIDE non-meta AP context item from DEVSESS3 is carried
(GUIDE45 edited BISECT only, successor doc lane owns); RELEASE32 PRESENT
at snapshot (carried §0, `BLOCKER-REFINED: 0`, `CHANGED: 0`, no delta
row, no gate flip); STATUS41 PRESENT at snapshot (carried §0, folds no
gate flip, no delta row); boot-cause effect NONE on every row; flash
STOP unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V37: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T03:01:00+02:00 this lane (probe log,
`logs/phase-hangsynth37-probe.log`). `GUIDE45-AUDIT.md` is PRESENT at
snapshot with its tmp scratch ABSENT = lane cleaned at freeze (landed,
folded §1 D37-01); `RELEASE32-AUDIT.md` is PRESENT at snapshot with its
tmp scratch ABSENT = lane cleaned at freeze (carried here §0, no delta
row — its verdicts unchanged, `BLOCKER-REFINED: 0`, see table);
`STATUS41-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (carried here §0, no delta row — folds no hang
gate flip, see table). `BISECT-PROTOCOL.md` at snapshot is the GUIDE45
post-fix form (37320 B, 543 lines): `stock AP present (`AP-PRESENT: YES`)`
count 1, meta AP name count 1, `locally now (5853721210 B)` count 1,
`stock AP is absent` count 0, `present locally yet` count 0,
`Until it arrives` count 0, non-meta AP name count 0. `TEST-GUIDE.md`
at snapshot still carries the non-meta AP name count 1, `_meta_OS13`
count 0 (carried context, GUIDE45 did not edit TEST-GUIDE). All §0
siblings except GUIDE45 (folded §1) are carried §0. A sibling
landing/cleanup/edit after the snapshot is a successor-lane recheck,
not folded here. Sibling audits live at project root (not `acpi/`),
except HANGSYNTH36 itself. Live checks bounded forms only:
`lexists`/names + named stat sizes + named-token reads, no img
hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH36-AUDIT.md` | PRESENT (50734 B, 571 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D36-01 DEVSESS3-SPEC-CURRENT-HEAD-D588535-FLASH-STOP-UNCHANGED (0 stale DEVSESS1 core tokens; BISECT Safety `present locally yet` split STILL LIVE context stale quoted, successor doc lane owns, does not flip `SPEC-CURRENT`; TEST-GUIDE non-meta AP context same class), D36-02 PHONEREADY3-RUNBOOK-CURRENT-52L-FLASH-STOP-UNCHANGED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; RELEASE31 PRESENT-carried §0 there (now RELEASE32 PRESENT-carried here) |
| `GUIDE45-AUDIT.md` (sibling, root) | PRESENT (8622 B, 159 lines) at snapshot (`scripts/test-guide45.py` PRESENT 4180 B, `logs/phase-guide45-*` count 12, `tmp/phase-guide45` ABSENT = lane cleaned, snapshot-or-absent): LANDED as a FIX (not no-edit), folded §1 D37-01 — verdict quoted §1: "Stale proven: BISECT Safety AP-absent wording (`:62`, `:67-69`, `:74-75`) contradicted on-disk AP present (meta name, 5853721210 B). Minimal in-place replacement of ONLY that wording (6 lines changed, 543 lines kept, BOOT gate/flash words untouched). No gate loosening."; ONLY edited doc `BISECT-PROTOCOL.md` (6 insertions / 6 deletions, lines `:62`, `:67`, `:68`, `:69`, `:74`, `:75` only); post-fix `test-bisectproto.py` rc1 on exactly its 2 stale asserts, harness not edited by GUIDE45 (§1) |
| `RELEASE32-AUDIT.md` (sibling, root) | PRESENT (32162 B, 314 lines) at snapshot (`scripts/test-release32.py` PRESENT 22309 B, `logs/phase-release32-*` count 2, `tmp/phase-release32` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` (release form, same FD12BUILD PASS fact), `CHAIN-STATE-CHANGED: 0`; DEVSESS3/PHONEREADY3 restate carried forms there, STATUS41 was ABSENT at the RELEASE32 inventory snapshot and folds nothing there; folds no hang-registry gate flip, boot-cause NONE |
| `STATUS41-AUDIT.md` (sibling, root) | PRESENT (52561 B, 692 lines) at snapshot (`scripts/test-status41.py` PRESENT 18573 B, `logs/phase-status41-*` count 5, `tmp/phase-status41` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11` (HEAD + disk tokens only), `READINESS-CHAIN: PASS-L5` carried fact, `PASS: 0 BLOCKED: 7` release gates carried via RELEASE31 there; folds no hang-registry gate flip, boot-cause NONE |
| `DEVSESS3-AUDIT.md` + `PHONEREADY3-AUDIT.md` + `RELEASE31-AUDIT.md` (siblings, root) | PRESENT per v36 §0 snapshot (carried): DEVSESS3 `SPEC-CURRENT` at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44` (D36-01; its BISECT Safety context flag is the item GUIDE45 fixed, D37-01 — context note closed in BISECT, TEST-GUIDE context carried); PHONEREADY3 `RUNBOOK-CURRENT` (D36-02 carried); RELEASE31 `PASS: 0 BLOCKED: 7` / `CHANGED: 0` / `BLOCKER-REFINED: 1` G5-only (RELEASE32 now carries same gate counts `BLOCKER-REFINED: 0` §0); no new DEVSESS3/PHONEREADY3/RELEASE31 row this lane beyond the D37 fold above |

## 1. Delta table vs v36

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v36; the v37 delta row adds no v36 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; GUIDE45 effect is AP-present-form
words only in BISECT Safety (D37-01, BISECT context stale closed, flash
STOP unchanged, TEST-GUIDE context carried); residuals/tree NO-CHANGE
on every row; harness/device effect per row. RELEASE32 (PRESENT §0) and
STATUS41 (PRESENT §0) add no delta row: RELEASE32 gate verdicts are
unchanged (`CHANGED: 0`, `BLOCKER-REFINED: 0`) and STATUS41 folds no
gate verdict (`CHANGED: 2` is HEAD+disk tokens only).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D37-01 | GUIDE45 BISECT Safety AP-absent wording fixed in place (AP-present-form words only, flash STOP unchanged) | BISECT Safety present-locally-yet context stale STILL LIVE (DEVSESS3 D36-01, successor doc lane owns) | GUIDE45-BISECT-AP-PRESENT-FIXED-INPLACE-543L-FLASH-STOP-UNCHANGED | `GUIDE45-AUDIT.md` PRESENT (8622 B at snapshot, `scripts/test-guide45.py` PRESENT 4180 B, `logs/phase-guide45-*` count 12, `tmp/phase-guide45` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — "Stale proven: BISECT Safety AP-absent wording (`:62`, `:67-69`, `:74-75`) contradicted on-disk AP present (meta name, 5853721210 B). Minimal in-place replacement of ONLY that wording (6 lines changed, 543 lines kept, BOOT gate/flash words untouched). No gate loosening."; flag source `DEVSESS3-AUDIT.md:91` STALE-search row (`is **not` + `present locally yet**`, `BISECT-PROTOCOL.md:68-69` split, contradicts `PHONE-READY.md:48-50` `AP-PRESENT: YES`, context only in DEVSESS3, no DEVSESS1 token flipped there); live pre-edit BISECT tokens there: `:62` stock AP is absent, `:67` non-meta AP name, `:69` present locally yet / Until it arrives, `:74-75` until the AP file is downloaded; on-disk AP `AP-PRESENT: YES` meta name 5853721210 B; fix after form live this lane (`BISECT-PROTOCOL.md:62` verbatim `stock AP present (`AP-PRESENT: YES`)` — AP-PRESENT-form token as quoted from GUIDE45, `:67` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` count 1, `:68-69` present locally now (5853721210 B) count 1, stale tokens `stock AP is absent` / non-meta `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` / `present locally yet` / `Until it arrives` count 0 each, gate line `:63` Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash. byte-identical, may-not-boot / recovery-reachable warnings kept keyed to restoring from on-disk AP); diff `git diff --numstat` 6 insertions / 6 deletions, changed lines `:62`, `:67`, `:68`, `:69`, `:74`, `:75` only, 543 lines kept; BISECT context stale CLOSED by this fix (carried item from D36-01), TEST-GUIDE non-meta AP context CARRIED (count 1 live, `_meta_OS13` count 0, GUIDE45 edited BISECT only, successor doc lane owns, no verdict flip); GUIDE45 effect AP-present-form words only, boot-cause NONE; harness effect: GUIDE45 harness asserts post-edit BISECT tokens (`AP-PRESENT: YES` as written, meta name, `5853721210`, present locally now, preserved gate token, stale tokens absent, line count 543), related family pre 29x rc0 + 1x rc1 (`test-pit.py` pre-existing) → post 28x rc0 + 2x rc1, post-edit `test-bisectproto.py` rc1 is exactly its 2 stale asserts (`FAIL doc token: stock AP filename`, `FAIL doc token: stock AP absent warning`), harness not edited by GUIDE45 and not added to obsolete-4 (§1a), `test-safety1.py` rc0 post corroboration, no v37 harness edited by this row beyond §7; device-gate effect: none in substance — DEVICE-GATE BOOT `67108864` size-GO thresholds all size-GO, flash STOP unchanged (live dump `size=389` 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND` exit 2, no `parsed_int`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, `BOOT_bytes` unknown → STOP all candidates, pending fresh same-session print-pit rc0 + pit-parse rc0 + stated `F` + photo; GUIDE45 fix loosens no gate, gate/flash words untouched); device effect: none |

Notes: GUIDE45 (D37-01) is a doc-words fact about the one stale copy
the DEVSESS3 context note flagged in BISECT Safety: the AP-absent
wording (`:62`, `:67-69`, `:74-75`) contradicted the on-disk AP present
(meta name, 5853721210 B), and GUIDE45 folded the identical GUIDE44
class fix in place (6 lines, 543 kept, gate words byte-identical). The
BISECT context stale quoted in v36 D36-01 is therefore closed; the
second DEVSESS3 context item (TEST-GUIDE non-meta AP name) is carried
unchanged because GUIDE45's only edited doc was `BISECT-PROTOCOL.md`.
Neither copy is a DEVSESS1 token and neither flips `SPEC-CURRENT`.
Flash STOP unchanged on the row (junk dump governs, not BISECT wording)
and rollback STOP unchanged in substance (CP/CSC files still absent
2/4). RELEASE32 PRESENT (§0) adds no delta row: `CHANGED: 0` with
`BLOCKER-REFINED: 0` (evidence-form words only, gates unchanged).
STATUS41 PRESENT (§0) adds no delta row: `CHANGED: 2` HEAD+disk only,
release/chain facts carried unchanged. Either landing/cleanup after
the snapshot is a successor-lane recheck.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by GUIDE45 /
RELEASE32(PRESENT-carried) / STATUS41(PRESENT-carried) — DEVSESS3 /
PHONEREADY3 / RELEASE31 likewise add none, none adds or removes an obsolete
harness) — health sweeps must expect FAIL-by-design for these 4
(OBSOLETE-BY-DESIGN, FAIL-by-design, no edit, rc1 by design):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py`.

| harness | disposition |
|---|---|
| `scripts/test-guide36.py` | FIXED — `outcome-o1-decision26` → `outcome-o1-decision27` (`DECISION-ROWS: 27`, GUIDE37 landed R27), PASS rc0 |
| `scripts/test-guide34.py` | FIXED — `bisect-present-preserved` + `outcome-r26-present-preserved`, PASS rc0 |
| `scripts/test-photoform4.py` | FIXED — TOKENS → `present 1564672 B sha256 \`10cd638f…99dd0d\`` + `(87 desc, Heap 2/1, WLAN present)`, PASS rc0 |
| `scripts/test-guide35.py` | OBSOLETE-BY-DESIGN — SNAPSHOT pre-fold-in spec (`live docs still pending-build`), superseded by `test-guide36.py`, no edit, FAIL rc1 by design |
| `scripts/test-outcome4.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS EDIT pending-build (R09FD3 STOP NEGATIVE snapshot), no edit, FAIL rc1 by design |
| `scripts/test-specx2.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS vs ASSETS3 live catalog (r09rev/boot12-fd12 ABSENT then), no edit, FAIL rc1 by design |
| `scripts/test-guide33.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS (`TOTAL-OCC: 50 / TOTAL-LINES: 43` census pin, live 53/45), no edit, FAIL rc1 by design |

Notes: Obsolete-4 set restated verbatim for v37 health sweeps (carried
from v36/v35/v34/v33/v32/v31/v30 §1a, no change — GUIDE45/RELEASE32-PRESENT/
STATUS41-PRESENT
add no obsolete and remove none, exact
set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
GUIDE45's post-fix `test-bisectproto.py` rc1 (exactly its 2 stale
AP-absent wording asserts, harness not edited) is GUIDE44-pattern
doc-fix fallout dispositioned in D37-01, not an addition: that file
is not in the obsolete-4 set, and is not added to the TRIAGE2 fixed-3
set above. SHAFIX51 disposition (D35-02, carried) likewise FIXED
evidence, not an addition: `scripts/test-phoneready2.py` FIXED
live-guard (`passes=100` rc0) — not in the obsolete-4 set, not added
to the TRIAGE2 fixed-3 set above.
GUIDE45 row (D37-01) is a §1 doc-words fact only (§3
blockers/thresholds unchanged in substance, flash STOP unchanged).

Obsolete set updated exact list (v37): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no GUIDE45 file
in set, no RELEASE32 file in set, no STATUS41 file in set, no DEVSESS3 file
in set, no PHONEREADY3 file in set, no RELEASE31 file in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v36 (`READINESS-CHAIN: PASS-L5`, v36 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. GUIDE45 (D37-01)
folds no chain link; DEVSESS3 (D36-01, carried) and PHONEREADY3 (D36-02,
carried) likewise; RELEASE32 release form `READINESS-CHAIN: PRESENT-L1-L5`
(`CHAIN-STATE-CHANGED: 0`) is the same FD12BUILD PASS fact in release
form; STATUS41 carries the same `READINESS-CHAIN: PASS-L5` fact.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v36), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D37 row is a BISECT doc-words
fact; RELEASE32/STATUS41 §0 carry the same chain fact unchanged).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v28 + committed GUIDE40 fold;
this lane flashes nothing. PASS-L5 (§2) is build readiness only, asset
only, not a fix, no device evidence. Device-gate blockers (both open,
tokens): PIT dump absent on host as usable dump — live file is junk
(D33-02 carried: `size=389`, 389 B junk, 0 `Entry #`, `no PIT dump on host` usable,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion, `PITGATE1-AUDIT.md` §1.1, PITGATE2 §1);
GO iff `BOOT_bytes ≥ img_size`; `F` unstated/unclear → STOP — do not flash on
an unstated conversion. Exit-2 fallback: `BOOT-SIZE-NOT-FOUND` exit 2,
`Exit: 0 found, 2 not found`; eyeball alone does not unlock a flash —
GO needs fresh same-session capture, print-pit rc 0, pit-parse rc 0,
stated `F` next to `parsed_int`.

DEVICE-GATE restated: BOOT `67108864` size-GO all, flash STOP pending
device dump+photo (same-session device print-pit+photo). Thresholds
carried unchanged (one line each):
pristine `BOOT_bytes ≥ 1488896`; bisect `BOOT_bytes ≥ 1517568`
(smallest first-flash candidate, Stage 1); boot10-context
`BOOT_bytes ≥ 1533952`; seclog `BOOT_bytes ≥ 1542144`; 1564672-group
(boot12-fd12/r08rev/r11rev/r09rev) `BOOT_bytes ≥ 1564672` else STOP
(`PIT-BOOT-OVERSIZE`). Order is protocol order, not pure size order.
1564672 B candidates are oversize vs the 1533952 boot10 token by
+30720 B, fit UNKNOWN until same-session pit-parse. Sourced BOOT size
`67108864` B clears every threshold (also rejected 512 B candidate
`8388608` B would clear, noted rejected not applicable) — thresholds
all size-GO, size-GO only, not flash-GO.

PITGATE2 effect on this gate (D33-02, carried): live dump words sourced —
`tmp/phase-flash-pit.txt` `size=389`, Heimdall v2.2.2
`ERROR: Protocol initialisation failed!`, `Entry #` blocks 0, parser
rc2 `BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim, no `parsed_int`,
parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B, MATCH vs PITPARSE5); web
`16384 × 4096 = 67108864` arithmetically clears all candidates, but
measured-dump-governs — web PIT is not a device dump, `BOOT_bytes`
unknown → STOP all candidates now; gate line verbatim
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`
Flash STOP unchanged if junk dump — dump is junk (flash STOP unchanged if junk dump). Next GO requires
fresh same-session `heimdall detect` positive, `heimdall print-pit >
tmp/phase-flash-pit.txt` rc0, pit-parse rc0, stated `F` next to
`parsed_int`, photo.

GUIDE45 effect on this gate (D37-01): AP-present-form words only —
BISECT Safety `:62,67-69,74-75` folded in place (543 lines kept,
`stock AP present (`AP-PRESENT: YES`)` meta form
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
with `5853721210` on disk, stale absent-wording removed, BISECT context stale closed,
TEST-GUIDE context carried); gate line `:63` Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash. byte-identical; BOOT gate /
flash words untouched. No gate loosening; the protocol working as
written is the gate blocking: live dump still 389 B junk, parser rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all
candidates, `67108864` arithmetic clears all, measured-dump-governs.
Flash STOP unchanged; rollback STOP unchanged in substance (CP/CSC
files still absent 2/4).
DEVSESS3 effect on this gate (D36-01, carried): spec-currency words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44` (0 stale core tokens;
BISECT Safety context stale was quoted there and is now closed by
GUIDE45 D37-01, TEST-GUIDE context still carried, no flip); flash STOP
unchanged. PHONEREADY3 effect on this gate (D36-02, carried):
runbook-currency words only — `PHONE-READY.md` `RUNBOOK-CURRENT`
(STALE list: empty, `:1-47` CURRENT, `:48-52` S1/S2 CURRENT,
`lines <=52 (got 52)`); flash STOP unchanged.
RELEASE32 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 0`, G3 PIT words carried unchanged, live dump 389 B
junk rc2 restated). STATUS41 §0 effect on this gate: none in substance
(`CHANGED: 2` HEAD+disk tokens only there, gate verdict GATED/STOP
carried, PIT token 389 B junk restated there).

GUIDE40@HEAD effect on this gate (carried from v28 §3):
`TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864
(16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512)
noted as rejected, not applicable." / "Flash gate STOP pending
same-session device print-pit: `heimdall print-pit >
tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump." No new thresholds; gate rule unchanged. Boot-cause NONE; thresholds all size-GO. Flash
STOP pending same-session device print-pit+photo regardless — even a
sourced factor applied to a web PIT (firmware meta, no Samsung
provenance hash) is not a device dump, size-GO only, not flash-GO,
web ≠ on-device dump; GO needs fresh same-session
`heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + pit-parse rc0 +
stated `F`, and if any raw field differs from the web S1 entry the
arithmetic is void. §3 thresholds and blockers unchanged in substance
(PITGATE2 refreshes dump/parser words only, D33-02 carried;
GUIDE45 AP-present-form words only, D37-01).

DEVSESS1 specs the session that could close the gate (carried D26-02
one-line sequence: bisect first, Measured dump governs, `F = 4096`
`APPLICABLE-4096` next to `parsed_int`) but runs nothing: Measured dump
governs — spec ≠ measured dump ≠ flash GO, web `67108864` is never a
flash input. Carried gate words unchanged in substance here: GUIDE45
D37-01 — `BISECT-PROTOCOL.md:62-75` AP-present form, flash STOP
unchanged, TEST-GUIDE context carried; DEVSESS3 D36-01 — DEVSESS1
`SPEC-CURRENT` at HEAD `d588535` words only, flash STOP unchanged;
PHONEREADY3 D36-02 — PHONE `RUNBOOK-CURRENT` words only, flash STOP
unchanged (STALE list empty).
Carried rollback gate words unchanged in substance:
`STOP-until-CP/CSC-supplied`, `Odin on Windows only`, heimdall `.lz4`
issue `#502` `NO-EVIDENCE`, `CP-PRESENT: NO`, `slot readiness 2/4`.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D37-01 (GUIDE45 photo fields untouched is spec wording only).

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v36 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V37: 4 — order CONFIRMED same as v36 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v37
delta row is a doc-words fact with boot-cause NONE and device effect
none; it supplies no device/photo evidence, so no residual promotes or
demotes. RELEASE32/STATUS41 §0 carry no device evidence either.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v37 row supplies photo text; GUIDE45 BISECT form fields are spec wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v37 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE2 junk-dump naming (D33-02 carried) proves dump words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v37 row adds margin evidence, no rank change without photo.

## 5. Decision tree v37 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v36 §5 / v35 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH36-AUDIT.md` §5:

| Leaf | Path / last-line | Next action (leaf) |
|---|---|---|
| DT-01 | FD2=C frozen predecessor: `CoreInitializeMemoryServices:` only / partial glyph, no ASSERT | `FD2S-SECL` spec: seclog restore + sec_log readout bypasses FB writer; proceeds past GCD lines ⇒ §2(ii) confirmed, still frozen ⇒ not R01-internal |
| DT-02 | FD2=C exact Appendix-A ASSERT line (any DEAD-registry text verbatim) | `READBACK-SPEC` only; file line verbatim, no patch spec until readback/live discriminator resolves §2(i)/(iii) |
| DT-03 | FD2=C `Loading driver <GUID>` / `…at … <name>.efi` last | Named-driver lane spec (GUID→driver first); `FD12-NODWC3` only if last line names Xhci GUIDs |
| DT-04 | FD2=C SEC text: `Failed to Locate "DXE Heap"…` / `Failed to Configure MMU!` / `Failed to Decompress FV!` / `Failed to Load DXE Core!` / `[Sec] Hob.c` / `[Sec] MemoryInitPei.c(50)` / `[Sec] FwVol.c` | SEC-lane spec per exact text (lookup/MMU/FV/HOB-cap branches); no DxeCore or memmap patch justified |
| DT-05 | FD2=C `[EnvDxe]` text (Appendix F) | EnvDxe-lane spec owns; no memmap patch (RO2-21) |
| DT-06 | FD2=C exception dump (Appendix G) or no text after SEC banner | Exception lane: transcribe PC/ESR/FAR verbatim, no Length patch; no-text subcase ⇒ silent-window lane, `FD2S-SECL` only with sec_log plan attached |
| DT-07 | FD2=A → pristine A1 (passes, MemoryBaseAddress present) | `FD2S-SECL` spec first (R01/seclog-drop discriminator, ROWSTRIAGE outcome-A order); pristine base/build exonerated |
| DT-08 | FD2=A → pristine A2 (same hang text verbatim) | Outside-stack lane: pristine-base/build spec + `READBACK-SPEC`; photo text is prime evidence; no FD2/memmap/seclog patch justified |
| DT-09 | FD2=A → pristine different text | Appendix-A map: route to DT-01..DT-06 leaf by exact last line; do not force into A1/A2 |
| DT-10 | FD2=B → boot11 D (same Length text, same location as FD10) | Memmap-revert variant sequence (specs): `FD12-MM-R09R18` → `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18` → `FD12-MM-FULLREV`; backups `FD12-MM-R12OFF`, `FD12-MM-R14OFF`; `FD12-MP-FLOOR` only if last line is verbatim `:529` |
| DT-11 | FD2=B → boot11 D-later, last line names XhciDxe/XhciPciEmulation dispatch | `FD12-NODWC3` revert spec (drop Xhci pair from DXE.inc/APRIORI.inc); merged8 ACPI still later, not suspect here |
| DT-12 | FD2=B → boot11 D-later, other `Loading driver` last | Named-driver lane spec for that driver; no memmap/DWC3 patch without the name |
| DT-13 | FD2=B → boot11 D-different (different pre-DxeCore text/no text) | Appendix-A map: treat as C, route to DT-01..DT-06 by exact last line; do not call it D |
| DT-14 | FD2=B → boot11 passes DxeCore and DWC3 dispatch (no D hang) | boot12 = FD11-stack pack spec as-is (no FD12 patch); next-stage photo protocol, post-DxeCore/merged8 lane owns any later hang |

Tree-leaf count statement: TREE-LEAVES: 14 (DT-01..DT-14 above, count 14,
14 leaves unchanged). D37 row stocks no new asset and rewords no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2+DEVSESS3-revalidated + STOCKSESS1/STOCKSESS2-revalidated + WEBSTOCK2/GUIDE43-supply-words + SHAFIX50/PITGATE2-words + PHONEREADY2/GUIDE44/PHONEREADY3-runbook-words + SHAFIX51-harness-words + GUIDE45-BISECT-AP-words, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing Windows-boot spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02, carried), re-validated `SPEC-CURRENT` by DEVSESS2 and
re-validated `SPEC-CURRENT` (0 stale core tokens) by `DEVSESS3-AUDIT.md`
at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44` (D36-01, carried);
rollback spec is `STOCKSESS1-AUDIT.md` §§0-5 (D30-01, carried),
re-validated `SPEC-CURRENT` `STALE: 0` by `STOCKSESS2-AUDIT.md` (D31-01,
carried), with supply-source words from `WEBSTOCK2-AUDIT.md` /
`GUIDE43-AUDIT.md` (D32-01, words only, rollback STOP unchanged in
substance), `SHAFIX50-AUDIT.md` harness-fix words (D33-01, carried),
PITGATE2 dump/parser/gate words (D33-02, carried, live dump 389 B junk,
parser rc2, flash STOP unchanged), `PHONEREADY2-AUDIT.md`
runbook-currency words (D34-01, carried), `GUIDE44-AUDIT.md` in-place
fold words (D35-01, carried), `SHAFIX51-AUDIT.md` harness-fix words
(D35-02, carried), `DEVSESS3-AUDIT.md` spec revalidation words (D36-01,
carried), `PHONEREADY3-AUDIT.md` runbook revalidation words (D36-02,
carried), and `GUIDE45-AUDIT.md` BISECT AP-present fold words (D37-01,
`BISECT-PROTOCOL.md:62-75` AP-present form, 543 lines kept, flash STOP
unchanged, TEST-GUIDE context carried), per `BISECT-PROTOCOL.md` +
`PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md` / `PITGATE2-AUDIT.md` /
`PHONE-READY.md` (GUIDE44 post-fold form):

1. **Preconditions + Download mode (§0).** SM-A715F only, battery ≥50%,
   USB data cable (not charge-only), bootloader already unlocked; if old
   FD10 assert screen still shows, Stage 0 photo first, no power-cycle.
   Phone off → hold Volume Down + Power → blue SM-A715F Download Mode
   screen (alt from recovery only: `adb reboot download`); any other
   screen → STOP. User plugs USB, tells agent "ready". Tool sanity:
   `adb --version` + `heimdall version` must answer (`adb absent expected` gloss, DEVSESS2 row 6 MATCH gloss: absent adb listing in Download Mode is neither GO nor STOP).
   Sha verify: `sha256sum out/Mu-a71-boot-bisect.img` =
   `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
   (1517568 B) else STOP.
2. **detect + print-pit (same session, before any flash).**
   `heimdall detect` positive only, else STOP; then fresh
   `heimdall print-pit > tmp/phase-flash-pit.txt` (§1, `TEST-GUIDE.md:530`);
   require rc 0, non-empty file with `--- Entry #` lines — else stop,
   report exact output, do not flash, never reuse an old pit file.
   (Live file now is PITGATE2 `size=389` 389 B junk dump, 0 `Entry #` — never reuse.)
3. **pit-parse gate (§2).** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`; parser rc0 prints `parsed_int` (rc2 =
   `BOOT-SIZE-NOT-FOUND` exit 2 → STOP, §6). State `F = 4096`
   (`APPLICABLE-4096`, Device Type 8 UFS) + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, compare per §3 threshold
   (`≥ 1488896` pristine / `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` 1564672-group) else STOP.
   Measured dump governs: web BOOT `67108864` B (`16384×4096`) is
   expected arithmetic only, never a flash input; rejected 512 B
   candidate 8388608 B also size-GO, noted rejected. Gate still STOP
   pending same-session device print-pit+photo, web ≠ on-device dump
   (PITGATE2 live parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`).
4. **Flash candidate order (§4, one flash at a time, stop + report
   between stages; protocol order, not pure size — §3).** Stage 1
   bisect first: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
   require rc 0 / `BOOT upload successful`, no blind retry, no reboot command
   (phone reboots itself). Outcome A → pristine, then seclog
   (A1 only); outcome B → boot11 → memmaprev → B1 sequence
   `R08→R11→R09`; FD12 canonical is a separate Stage-3 late candidate,
   not immediate next flash. Each downstream step = fresh session
   §§0-3. Disk reclaim (§3 token) is coordinator-approved words only.
   Stock-restore/rollback words only (D30-01, STOCKSESS1 §§0-5 spec,
   carried GUIDE42 census + D32-01 WEBSTOCK2/GUIDE43 supply words):
   `slot readiness 2/4` — BL/AP file-present
   (`BL-PRESENT: YES` 50958440 B, `AP-PRESENT: YES` 5853721210 B under the
   on-disk `_meta_OS13` name, exact
   `A715FXXSBDXB1 / A715FXXSBDXB1`), CP/CSC exact-package files verified
   ABSENT on disk (`CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0`, live Downloads CP/CSC DXB1 count 0) —
   `CP/CSC user-supply-needed` in substance, now source-named in
   PHONE too (GUIDE44):
   `SUPPLY-SOURCE-FOUND` (`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, Samfrew fetched + Samfw corroborates),
   exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `user download same-package needed`, STOP-until-CP/CSC-supplied
   (`STOP until supplied`): 4-slot load still needs those files on
   disk, no partial flash, then STOP until a re-census confirms
   `CP-PRESENT: YES` / `CSC-PRESENT: YES`, and the CSC-vs-HOME_CSC
   choice remains the user's. Odin slot assignment BL→BL, AP→AP,
   CP→CP, CSC-or-HOME_CSC→CSC is the `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`
   map (`No temporal slot order asserted.`, `CSC erases the phone, HOME_CSC keeps your data`), not a flash instruction in this sequence. Route: Odin on Windows only;
   heimdall `.lz4` unsupported (issue #502, `NO-EVIDENCE` heimdall AP
   route, no heimdall AP step). Stock session boots no Windows image
   (`no Windows boot attempt in this stock session`) — Windows-boot DEVICE-GATE unchanged flash STOP. STOCKSESS2 re-validation (D31-01),
   WEBSTOCK2+GUIDE43 supply words (D32-01), SHAFIX50 harness fix
   (D33-01, carried), PITGATE2 gate words (D33-02, carried),
   PHONEREADY2 runbook words (D34-01), GUIDE44 in-place fold (D35-01)
   SHAFIX51 harness fix (D35-02, carried), DEVSESS3 spec revalidation
   (D36-01) and PHONEREADY3 runbook revalidation (D36-02) and GUIDE45
   BISECT fold (D37-01) leave this unchanged:
   `SPEC-CURRENT`, `STALE: 0`, `SUPPLY-SOURCE-FOUND` words only,
   rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied
   still holds until the files are on disk; GUIDE44 S2 naming now
   matches the on-disk `_meta_OS13` AP, CP/CSC absence governs),
   flash STOP unchanged (live dump junk 389 B, parser rc2).
5. **Photo intake (§5).** Whole screen top-to-bottom as soon as it
   freezes, transcribe hex-verbatim last-first, one `PHOTO-INTAKE.md`
   form per flash+boot: §1 record (img+sha-prefix, BOOT size or
   `BOOT-SIZE-NOT-FOUND`, heimdall rc/`BOOT upload successful`), §2
   transcription (`MemoryBaseAddress=` yes/no, `Exception at` 1-line
   SEC era vs ~47-line DXE era), §3 exactly one outcome class (A)/(B)/
   (C)/(D), §5 Stage-3 sub-branch verbatim; hang recovery only after
   photo: VolDn+Power ~10 s power-off, stop and report before any
   next stage. Abort branches §6 (parser rc2, heimdall rc≠0, oversize
   `PIT-BOOT-OVERSIZE`, `F` unknown, sha mismatch, no Download screen)
   are all STOP — do not flash. DEVSESS2 effect on this whole sequence:
   spec-currency words only (`SPEC-CURRENT`, 0 stale);
   flash STOP unchanged. STOCKSESS2 effect on the rollback words in this
   sequence: spec-currency words only (`SPEC-CURRENT`, `STALE: 0`);
   rollback STOP unchanged. WEBSTOCK2+GUIDE43 effect: supply-source
   words only (`SUPPLY-SOURCE-FOUND`); rollback STOP unchanged in
   substance (files still absent 2/4); Windows-boot flash STOP
   unchanged. SHAFIX50 effect on this sequence: harness-words only
   (`GUIDE43 L40 verbatim live`); flash STOP unchanged. PITGATE2
   effect on this sequence: dump/parser/gate words only (389 B junk,
   parser rc2 `BOOT-SIZE-NOT-FOUND`); flash STOP unchanged if junk dump
   (dump is junk). PHONEREADY2 effect on this sequence: runbook-currency words only (phone steps rows 1-8, 11 CURRENT; stock step 7
   `RUNBOOK-STALE` S1/S2 quoted §1 at its freeze); flash STOP unchanged; rollback
   STOP unchanged in substance. GUIDE44 effect on this sequence: runbook-currency words only (`PHONE-READY.md:48-52` S1/S2 fixed in place, 52 lines kept, `AP-PRESENT: YES` meta form, `SUPPLY-SOURCE-FOUND` present with CP/CSC still absent 2/4); flash STOP unchanged; rollback STOP unchanged in substance. SHAFIX51 effect on this sequence: harness-words only (`test-phoneready2.py` LIVE-GUARD FIXED, `passes=100` rc0); flash STOP unchanged. DEVSESS3 effect on this sequence: spec-currency words only (`SPEC-CURRENT` at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44`, 0 stale DEVSESS1 core tokens; BISECT Safety `present locally yet` context stale now closed by GUIDE45 D37-01, TEST-GUIDE context carried (successor doc lane owns the carried context), does not flip verdict); flash STOP unchanged. PHONEREADY3 effect on this sequence: runbook-currency words only (`RUNBOOK-CURRENT`, STALE list empty, `:1-47` CURRENT, `:48-52` S1/S2 CURRENT, `lines <=52 (got 52)`); flash STOP unchanged. GUIDE45 effect on this sequence: AP-present-form words only (`BISECT-PROTOCOL.md:62-75`, `stock AP present (`AP-PRESENT: YES`)` meta form `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, `5853721210` on disk, stale absent-wording removed, gate `:63` byte-identical, TEST-GUIDE context carried); flash STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth37.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D37 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (D37-01 GUIDE45-BISECT-AP-PRESENT-FIXED-
  INPLACE-543L-FLASH-STOP-UNCHANGED + verdict quoted + DEVSESS3
  context flag `DEVSESS3-AUDIT.md:91` + changed lines
  `:62`, `:67`, `:68`, `:69`, `:74`, `:75` only + `543 lines kept` +
  `6 insertions / 6 deletions` + AP-PRESENT-form token as quoted
  from GUIDE45 `stock AP present (`AP-PRESENT: YES`)` + meta AP name
  + `5853721210` + stale tokens absent (`stock AP is absent`,
  non-meta AP name, `present locally yet`, `Until it arrives`) +
  gate `:63` byte-identical + BISECT context stale CLOSED +
  TEST-GUIDE context CARRIED + `test-bisectproto.py` post-fix rc1
  2 stale asserts + flash STOP unchanged (`size=389` + 389 B junk +
  parser rc2 `BOOT-SIZE-NOT-FOUND` + no `parsed_int` + parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  `APPLICABLE-4096` + `PIT-BOOT-OVERSIZE`)),
  RELEASE32 PRESENT-carried §0 tokens (`PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`),
  STATUS41 PRESENT-carried §0 tokens (`CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `READINESS-CHAIN: PASS-L5`),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and the rule PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12 FD sha
  `853c87ce…` full + desc 89, DEVICE-GATE quotes (pit-parse
  `BOOT-SIZE-NOT-FOUND`, exit 2, `BOOT_bytes = parsed_int × F`, oversize
  1564672 / +30720 / fit UNKNOWN, `no PIT dump on host`,
  `no device photo evidence`, `MemoryBaseAddress=`), thresholds
  `≥ 1488896` / `≥ 1517568` / `≥ 1533952` / `≥ 1542144` / `≥ 1564672`
  in §3, BOOT `67108864` size-GO all + flash STOP pending device
  print-pit+photo tokens, obsolete-4 harness set restated
  (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact
  fixed 3 `test-guide36.py` / `test-guide34.py` /
  `test-photoform4.py`), residual count + rank order (confirm/no-reorder
  vs v36), tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  == 14, DT lines verbatim vs `acpi/HANGSYNTH36-AUDIT.md` §5), §6
  DEVSESS1/DEVSESS2/DEVSESS3 sequence tokens (Download mode, detect,
  print-pit, pit-parse, bisect-first flash, photo intake,
  `SPEC-CURRENT`) + STOCKSESS1 rollback tokens (2/4,
  STOP-until-CP/CSC-supplied, Odin on Windows only, #502) +
  STOCKSESS2 tokens (`SPEC-CURRENT`, `STALE: 0`, rollback STOP
  unchanged) + WEBSTOCK2/GUIDE43 tokens (`SUPPLY-SOURCE-FOUND`, exact CP
  token, rollback STOP unchanged in substance) + SHAFIX50 tokens
  (`GUIDE43 L40 verbatim live`, carried) + PITGATE2 tokens (`size=389`,
  `BOOT-SIZE-NOT-FOUND`, parser sha, flash STOP unchanged if junk dump,
  carried) + PHONEREADY2/GUIDE44 tokens (`RUNBOOK-STALE` pre-fold list
  carried, `PHONE-READY.md:48-52`, `651c755c…`, S1/S2 fixed) +
  SHAFIX51 tokens (`LIVE-GUARD`, `FIXED`, `passes=100`, carried) +
  PHONEREADY3 tokens (`RUNBOOK-CURRENT`, `STALE list: empty`) +
  GUIDE45 tokens (`AP-PRESENT: YES` form, 543 lines, TEST-GUIDE
  context carried), reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3),
  live bounded checks (BISECT post-fix form: 543 lines, AP-present
  form count 1, meta count 1, stale 0 each, gate line present,
  TEST-GUIDE non-meta carried; no git ops,
  FD12BUILD key tokens if checked, DEVSESS3 context-flag tokens live,
  GUIDE45 landed tokens live + `test-guide45.py` present,
  PHONE-READY post-fold live (52 lines, sha, SUPPLY count 1, stale 0),
  RELEASE32 landed tokens live (carried §0), STATUS41 landed tokens
  live (carried §0), PIT dump stat 389 B / 0 `Entry #` + parser
  sha256 match, Downloads CP/CSC DXB1 count 0 live). No builds, no
  img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth37/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth37/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth37-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth37.py`,
`logs/phase-hangsynth37-*.log`. No git ops, no builds, no QEMU.
