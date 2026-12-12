# HANGSYNTH33-AUDIT — hang ruled-out registry v33 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth33/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth33-*.log`.
Base: `acpi/HANGSYNTH32-AUDIT.md` PRESENT (42548 B, 494 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D32-01 WEBSTOCK2 `SUPPLY-SOURCE-FOUND`
+ GUIDE43 L40 fold, still 2/4, rollback STOP unchanged in substance),
29 rows DEAD 27 LIVE 2 (registry carried v29/v30/v31/v32), DEVICE-GATE BOOT
`67108864` B sourced size-GO thresholds all size-GO flash STOP pending
same-session device print-pit+photo, 4 residuals ranked unmodelled > EL3 >
corruption > joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine
1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged by WEBSTOCK2/GUIDE43/RELEASE28 then.
This file is a delta vs v32, not a full registry reprint: no v32 verdict
flips on boot-cause; counts carried unchanged.
v33 delta facts: SHAFIX50 LANDED — `SHAFIX50-AUDIT.md` fixes
`scripts/test-hangsynth30.py` stale GUIDE42-L40 live-guard token post
GUIDE43 (`LIVE-GUARD` → `FIXED`, GUIDE43 L40 pin, harness-words only);
PITGATE2 LANDED — `PITGATE2-AUDIT.md` refreshes PIT dump gate words:
live dump still 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no
`parsed_int`, `BOOT_bytes` unknown, flash STOP unchanged (dump/parser/gate
words only, web BOOT `67108864` size-GO arithmetically but measured-dump
governs); RELEASE29 ABSENT at snapshot (carried §0, no delta row, no gate
flip); WEBSTOCK2/GUIDE43 D32-01 facts carried unchanged (§0); boot-cause
effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V33: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:48:59+02:00 this lane (probe log,
`logs/phase-hangsynth33-probe.log`). `SHAFIX50-AUDIT.md` is PRESENT at
snapshot with its tmp scratch ABSENT = lane cleaned at freeze (landed,
folded §1 D33-01); `PITGATE2-AUDIT.md` is PRESENT at snapshot with its
tmp scratch ABSENT = lane cleaned at freeze (landed, folded §1 D33-02);
`RELEASE29-AUDIT.md` is ABSENT at snapshot (`scripts/test-release29.py`
ABSENT, `logs/phase-release29-*` count 0, `tmp/phase-release29` ABSENT,
snapshot-or-absent): carried §0, no delta row, folds nothing, flips no
gate. All are carried §0 except SHAFIX50+PITGATE2 folded as delta rows
D33-01/D33-02. A sibling landing/cleanup/edit after the snapshot is a
successor-lane recheck, not folded here. Sibling audits live at project
root (not `acpi/`), except HANGSYNTH32 itself. Live checks bounded forms
only: `lexists`/names + named stat sizes + named-token reads, no img
hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH32-AUDIT.md` | PRESENT (42548 B, 494 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D32-01 WEBSTOCK2-SUPPLY-SOURCE-FOUND-GUIDE43-L40-FOLD-STILL-2OF4-STOP (`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, GUIDE43 L40 in-place fold 42 lines, files still absent 2/4, `CP-PRESENT: NO` retained, rollback STOP unchanged in substance, Windows-boot DEVICE-GATE flash STOP unchanged), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `SHAFIX50-AUDIT.md` (sibling, root) | PRESENT (5938 B, 99 lines) at snapshot (`scripts/test-hangsynth30.py` PRESENT 21402 B edited, `logs/phase-shafix50-*` count 6, `tmp/phase-shafix50` ABSENT = lane cleaned, snapshot-or-absent): LANDED, folded §1 D33-01 — fixes `scripts/test-hangsynth30.py` stale GUIDE42-L40 token post GUIDE43, classification `LIVE-GUARD` → `FIXED`, 3 lines changed (`L40` constant → GUIDE43 verbatim, docstring `GUIDE42/STOCK-READY` → `GUIDE43/STOCK-READY`, FAIL message `STOCK-READY.md:40 GUIDE42 L40 verbatim live` → `STOCK-READY.md:40 GUIDE43 L40 verbatim live`); preserved `EXPECTED`/`TOKENS`/`GATE_TOKENS`/`check()` vs `acpi/HANGSYNTH30-AUDIT.md` incl. `need same-package CP+CSC files for 4-slot load`; verification post-fix `RESULT PASS` rc0, seed FAIL rc1 expected, post-cleanup PASS rc0 |
| `PITGATE2-AUDIT.md` (sibling, root) | PRESENT (7765 B) at snapshot (`scripts/test-pitgate2.py` PRESENT 7456 B, `logs/phase-pitgate2-*` count 6, `tmp/phase-pitgate2` ABSENT = lane cleaned, snapshot-or-absent): LANDED, folded §1 D33-02 — report only, no device ops: live dump `tmp/phase-flash-pit.txt` `size=389` (389 B junk, Heimdall v2.2.2 `ERROR: Protocol initialisation failed!`, `Entry #` blocks 0), parser rc2 `BOOT-SIZE-NOT-FOUND` no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates; parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) MATCH vs PITPARSE5, not quoted in PITGATE1; web BOOT `16384 × 4096 = 67108864` B clears every candidate arithmetically, measured-dump-governs rule unchanged, flash STOP unchanged if junk dump — dump is junk |
| `RELEASE29-AUDIT.md` (sibling, root) | ABSENT at snapshot (`scripts/test-release29.py` ABSENT, `logs/phase-release29-*` count 0, `tmp/phase-release29` ABSENT, snapshot-or-absent): carried here, no delta row — folds nothing, flips no gate; PRESENT (33944 B) at harness time = successor landing after snapshot, successor-lane recheck, not folded here |
| `WEBSTOCK2-AUDIT.md` (sibling, root) | PRESENT at snapshot per v32 §0 snapshot (11914 B at v32 snapshot, carried): carried from v32 D32-01 unchanged — `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, S1+S2 Samfrew fetched + S3 Samfw corroborates, exact CP/CSC_OXM/HOME_CSC_OXM names, no file downloaded, files still absent 2/4; no new WEBSTOCK2 row this lane |
| `GUIDE43-AUDIT.md` (sibling, root) + `STOCK-READY.md:40` (root) | PRESENT per v32 §0 snapshot + SHAFIX50 live GUIDE43 L40 measurement (carried): carried from v32 D32-01 unchanged — L40 in-place fold (1→1, 42 lines), `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`, `user download same-package needed`, `CP-PRESENT: NO` retained, `slot readiness 2/4`, ≤BOOT gates preserved; no new GUIDE43 row this lane (SHAFIX50 D33-01 is harness live-guard fix only, no doc edit) |

## 1. Delta table vs v32

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v32; the v33 delta rows add no v32 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; SHAFIX50 effect is a harness
live-guard fix only (D33-01); PITGATE2 effect is dump/parser/gate words
only with flash STOP unchanged if junk dump (D33-02, dump is junk);
residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D33-01 | SHAFIX50 hangsynth30 fix (GUIDE43 L40 live-guard retoken, harness words only) | test-hangsynth30.py LIVE-GUARD stale GUIDE42 L40 pin FAIL rc1 (GUIDE43 fold superseded exact-line pin) | SHAFIX50-HANGSYNTH30-FIXED-GUIDE43-L40-LIVE-GUARD | `SHAFIX50-AUDIT.md` PRESENT (5938 B at snapshot, `scripts/test-hangsynth30.py` PRESENT 21402 B edited, `logs/phase-shafix50-*` count 6, `tmp/phase-shafix50` ABSENT = lane cleaned, snapshot-or-absent): disposition quoted — decision rule (TRIAGE2 via SHAFIX49): "LIVE-GUARD (asserts current living-doc state, no census-date/catalog/TOTAL pin): fix stale tokens minimal to measured live values → FIXED. SNAPSHOT-CENSUS: NO edit → OBSOLETE-BY-DESIGN"; `scripts/test-hangsynth30.py` classified LIVE-GUARD for STOCK-READY L40 (explicit live section, no census-date/catalog/TOTAL/pending-build pin for L40, audit-token asserts vs `acpi/HANGSYNTH30-AUDIT.md` all PASS preserved); fix 3 lines: `L40` constant → GUIDE43 line verbatim (GUIDE42 prefix retained, `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` clause inserted before `No temporal slot order asserted.`, `need same-package CP+CSC files for 4-slot load` retained), docstring `GUIDE42/STOCK-READY` → `GUIDE43/STOCK-READY`, FAIL message `STOCK-READY.md:40 GUIDE42 L40 verbatim live` → `STOCK-READY.md:40 GUIDE43 L40 verbatim live`; repro pre-fix `FAIL live: STOCK-READY.md:40 GUIDE42 L40 verbatim live` rc1 / post-fix `RESULT PASS` rc0 / seed `FAIL live: STOCK-READY.md:40 GUIDE43 L40 verbatim live` rc1 expected / post-cleanup PASS rc0; preserved `EXPECTED`/`TOKENS`/`GATE_TOKENS`/`check()`, slots `slot readiness 2/4`, `CP-PRESENT: NO`, `SLOT-ORDER-PROVEN`; harness-words only — boot-cause NONE; harness effect: `test-hangsynth30.py` FIXED live (GUIDE43 L40 pin, PASS rc0 in SHAFIX50 postfix + post-cleanup), GUIDE42-AUDIT.md landed-token check preserved, no v33 harness edited by this row beyond §7; device-gate effect: none — Windows-boot DEVICE-GATE unchanged flash STOP (`67108864` size-GO only), rollback STOP unchanged in substance (files still absent 2/4, `STOP-until-CP/CSC-supplied` / `STOP until supplied`); device effect: none |
| D33-02 | PITGATE2 PIT dump gate refresh (dump/parser/gate words, junk dump, flash STOP unchanged) | v32 gate words generic PIT dump absent, BOOT 67108864 size-GO, flash STOP pending same-session print-pit+photo | PITGATE2-JUNK-DUMP389-PARSER-RC2-FLASH-STOP-UNCHANGED | `PITGATE2-AUDIT.md` PRESENT (7765 B at snapshot, `scripts/test-pitgate2.py` PRESENT 7456 B, `logs/phase-pitgate2-*` count 6, `tmp/phase-pitgate2` ABSENT = lane cleaned, snapshot-or-absent): report only, no device ops / no heimdall execution / no flash; live dump `tmp/phase-flash-pit.txt` `size=389` mtime 2026-12-11T20:10:06, content Heimdall v2.2.2 / `ERROR: Protocol initialisation failed!`, `Entry #` blocks 0 — 389 B junk, failed Heimdall log, no usable PIT dump on host (re-stat 389 B this lane); parser `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc=2 stdout/stderr `BOOT-SIZE-NOT-FOUND`, exit 2 contract, no `parsed_int`, parser performs no multiplication/conversion, `F` unknown, `BOOT_bytes` unknown → STOP all candidates; parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` 6666 B MATCH vs PITPARSE5, `d3ed18c8` count 0 in PITGATE1 (not quoted there, not a mismatch); web BOOT `16384 × 4096 = 67108864` B (`APPLICABLE-4096`) clears every candidate size-only (`67108864 ≥ 1564672 ≥ 1542144 ≥ 1533952 ≥ 1517568 ≥ 1488896`) but measured-dump-governs: web PIT is not a device dump, web size-GO ≠ flash GO; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.`, all candidates STOP in live unknown column (`PIT-BOOT-OVERSIZE` 1564672-group); PITGATE2 effect dump/parser/gate words only — boot-cause NONE; harness effect: PITGATE2 harness PASS tokens carried (`BOOT-SIZE-NOT-FOUND`, `67108864`, `parsed_int`, `BOOT_bytes = parsed_int × F`, parser sha, `size=389`, `measured-dump-governs`, exit 2), no v33 harness edited by this row beyond §7; device-gate effect: none in substance — DEVICE-GATE BOOT `67108864` size-GO thresholds all size-GO, flash STOP unchanged if junk dump (dump is junk, `BOOT_bytes` unknown STOP all, pending fresh same-session print-pit rc0 + pit-parse rc0 + stated `F` + photo); device effect: none |

Notes: SHAFIX50 disposition quoted in D33-01 (§1): `scripts/test-hangsynth30.py`
was LIVE-GUARD (living `STOCK-READY.md` L40 assert, no census pin), so the
minimal retoken to the measured GUIDE43 L40 makes it FIXED — snapshot-census
harnesses in §1a stay OBSOLETE-BY-DESIGN, untouched. PITGATE2 (D33-02) names
the live dump state behind the v32 generic `no PIT dump on host` words:
389 B junk, 0 `Entry #`, parser rc2 — gate arithmetic and thresholds
unchanged, flash STOP unchanged if junk dump (it is junk); web `67108864`
remains size-GO only, never a flash input (Measured dump governs).
RELEASE29 is ABSENT at snapshot, carried §0 and adds no delta row.
Either landing/cleanup after the snapshot is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by SHAFIX50 /
PITGATE2 / RELEASE29(ABSENT-carried) — STOCKSESS2/DEVSESS2/RELEASE25-AUDIT.md/RELEASE26-AUDIT.md/RELEASE27-AUDIT.md/STATUS35 likewise add none, none adds or removes an obsolete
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

Notes: Obsolete-4 set restated verbatim for v33 health sweeps (carried
from v32/v31/v30 §1a, no change — SHAFIX50/PITGATE2/RELEASE29-ABSENT add
no obsolete and remove none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX49 disposition (v28 D28-01) remains FIXED evidence, not an
addition: `scripts/test-hangsynth25.py` FIXED live-guard (GUIDE41 L40
pin → GUIDE42 L40 pin, PASS rc0 in HEALTH46) — that file is not in the
obsolete-4 set, and is not added to the TRIAGE2 fixed-3 set above.
SHAFIX50 disposition (D33-01) likewise FIXED evidence, not an addition:
`scripts/test-hangsynth30.py` FIXED live-guard (GUIDE42 L40 pin →
GUIDE43 L40 pin, PASS rc0 postfix/post-cleanup) — not in the obsolete-4
set, not added to the TRIAGE2 fixed-3 set above.
PITGATE2 row (D33-02) is a §1 dump/parser/gate-words fact only (§3
blockers/thresholds unchanged in substance, flash STOP unchanged).

Obsolete set updated exact list (v33): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no SHAFIX50 file
in set, no PITGATE2 file in set, no RELEASE29 file in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v32 (`READINESS-CHAIN: PASS-L5`, v32 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. SHAFIX50
(D33-01) and PITGATE2 (D33-02) fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v32), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D33 rows are harness-fix and
dump/parser/gate-words facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v28 + committed GUIDE40 fold;
this lane flashes nothing. PASS-L5 (§2) is build readiness only, asset
only, not a fix, no device evidence. Device-gate blockers (both open,
tokens): PIT dump absent on host as usable dump — live file is junk
(D33-02: `size=389`, 389 B junk, 0 `Entry #`, `no PIT dump on host` usable,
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

PITGATE2 effect on this gate (D33-02): live dump words now sourced —
`tmp/phase-flash-pit.txt` `size=389`, Heimdall v2.2.2
`ERROR: Protocol initialisation failed!`, `Entry #` blocks 0, parser
rc2 `BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim, no `parsed_int`,
parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B, MATCH vs PITPARSE5, not quoted in PITGATE1 count 0); web
`16384 × 4096 = 67108864` arithmetically clears all candidates, but
measured-dump-governs — web PIT is not a device dump, `BOOT_bytes`
unknown → STOP all candidates now; gate line verbatim
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`
Flash STOP unchanged if junk dump — dump is junk. Next GO requires
fresh same-session `heimdall detect` positive, `heimdall print-pit >
tmp/phase-flash-pit.txt` rc0, pit-parse rc0, stated `F` next to
`parsed_int`, photo. SHAFIX50 effect on this gate (D33-01): none —
harness live-guard words only (`STOCK-READY.md:40 GUIDE43 L40 verbatim
live` in `test-hangsynth30.py`), gate tokens/thresholds unchanged.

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
(PITGATE2 refreshes dump/parser words only, D33-02).

DEVSESS1 specs the session that could close the gate (carried D26-02
one-line sequence: bisect first, Measured dump governs, `F = 4096`
`APPLICABLE-4096` next to `parsed_int`) but runs nothing: Measured dump
governs — spec ≠ measured dump ≠ flash GO, web `67108864` is never a
flash input. WEBSTOCK2/GUIDE43 (D32-01, carried) rollback supply words
only, rollback STOP unchanged in substance, Windows-boot DEVICE-GATE
unchanged: BOOT `67108864` size-GO thresholds all size-GO, flash STOP
pending same-session device print-pit+photo is unchanged by D33-01
and D33-02 (and D32-01); no restore/flash step is instructed here.
Carried D32-01 gate words unchanged in substance here: `PITGATE2-AUDIT.md`
D33-02 — flash STOP unchanged if junk dump; `SUPPLY-SOURCE-FOUND`,
`CP-PRESENT: NO`, `slot readiness 2/4`, `STOP-until-CP/CSC-supplied`,
Odin on Windows only, heimdall #502 `NO-EVIDENCE`,
`STOCK-READY.md:40 GUIDE43 L40 verbatim live`.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D33-01/D33-02.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v33 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V33: 4 — order CONFIRMED same as v32 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v33
delta rows are a harness-fix fact and a dump/parser/gate-words fact
with boot-cause NONE and device effect none; neither supplies
device/photo evidence, so no residual promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v33 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v33 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE2 junk-dump naming (D33-02) proves dump words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v33 row adds margin evidence, no rank change without photo.

## 5. Decision tree v33 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v32 §5 / v31 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH32-AUDIT.md` §5:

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
14 leaves unchanged). D33 rows stock no new asset and reword no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2-revalidated + STOCKSESS1/STOCKSESS2-revalidated + WEBSTOCK2/GUIDE43-supply-words + SHAFIX50/PITGATE2-words, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing Windows-boot spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02, carried), re-validated `SPEC-CURRENT` by DEVSESS2 at HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (D29-01, carried); rollback
spec is `STOCKSESS1-AUDIT.md` §§0-5 (D30-01, carried), re-validated
`SPEC-CURRENT` `STALE: 0` by `STOCKSESS2-AUDIT.md` (D31-01, carried),
with supply-source words from `WEBSTOCK2-AUDIT.md` /
`GUIDE43-AUDIT.md` (D32-01, words only, rollback STOP unchanged in
substance), `SHAFIX50-AUDIT.md` harness-fix words (D33-01, `test-hangsynth30.py`
GUIDE43 L40 live-guard FIXED) and PITGATE2 dump/parser/gate words
(D33-02, live dump 389 B junk, parser rc2, flash STOP unchanged),
per `BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md` /
`PITGATE2-AUDIT.md`:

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
   (`BL-PRESENT: YES` 50958440 B, `AP-PRESENT: YES` 5853721210 B, exact
   `A715FXXSBDXB1 / A715FXXSBDXB1`), CP/CSC exact-package files verified
   ABSENT on disk (`CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0`, live Downloads CP/CSC DXB1 count 0) —
   `CP/CSC user-supply-needed` in substance, now source-named:
   `SUPPLY-SOURCE-FOUND` (`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, Samfrew fetched + Samfw corroborates),
   exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `user download same-package needed`,
   STOP-until-CP/CSC-supplied (`STOP until supplied`): 4-slot load still
   needs those files on disk, no partial flash, then STOP until a
   re-census confirms `CP-PRESENT: YES` / `CSC-PRESENT: YES`, and the
   CSC-vs-HOME_CSC choice remains the user's. Odin slot assignment
   BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC is the
   `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` map (`No temporal slot order
   asserted.`, `CSC erases the phone, HOME_CSC keeps your data`), not a
   flash instruction in this sequence. Route: Odin on Windows only;
   heimdall `.lz4` unsupported (issue #502, `NO-EVIDENCE` heimdall AP
   route, no heimdall AP step). Stock session boots no Windows image
   (`no Windows boot attempt in this stock session`) — Windows-boot
   DEVICE-GATE unchanged flash STOP. STOCKSESS2 re-validation (D31-01),
   WEBSTOCK2+GUIDE43 supply words (D32-01), SHAFIX50 harness fix
   (D33-01) and PITGATE2 gate words (D33-02) leave this unchanged:
   `SPEC-CURRENT`, `STALE: 0`, `SUPPLY-SOURCE-FOUND` words only,
   rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied
   still holds until the files are on disk); flash STOP unchanged
   (live dump junk 389 B, parser rc2).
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
   spec-currency words only (`SPEC-CURRENT`, 0 stale); flash STOP
   unchanged. STOCKSESS2 effect on the rollback words in this
   sequence: spec-currency words only (`SPEC-CURRENT`, `STALE: 0`);
   rollback STOP unchanged. WEBSTOCK2+GUIDE43 effect: supply-source
   words only (`SUPPLY-SOURCE-FOUND`); rollback STOP unchanged in
   substance (files still absent 2/4); Windows-boot flash STOP
   unchanged. SHAFIX50 effect on this sequence: harness-words only
   (`GUIDE43 L40 verbatim live`); flash STOP unchanged. PITGATE2
   effect on this sequence: dump/parser/gate words only (389 B junk,
   parser rc2 `BOOT-SIZE-NOT-FOUND`); flash STOP unchanged if junk dump
   (dump is junk).

## 7. Harness / seed / logs

- `scripts/test-hangsynth33.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D33 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (D33-01 SHAFIX50-HANGSYNTH30-FIXED-GUIDE43-L40-LIVE-GUARD +
  disposition quoted (`LIVE-GUARD` → `FIXED`, decision rule, `STOCK-READY.md:40 GUIDE42 L40 verbatim live` →
  `STOCK-READY.md:40 GUIDE43 L40 verbatim live`, 3 lines, `need same-package CP+CSC files for 4-slot load` retained) +
  D33-02 PITGATE2-JUNK-DUMP389-PARSER-RC2-FLASH-STOP-UNCHANGED +
  `size=389` + 389 B junk + 0 `Entry #` + parser rc2 `BOOT-SIZE-NOT-FOUND` +
  no `parsed_int` + parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  `67108864` + `APPLICABLE-4096` + `PIT-BOOT-OVERSIZE` + measured-dump-governs +
  flash STOP unchanged if junk dump + gate line verbatim, RELEASE29
  snapshot-or-absent ABSENT),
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
  vs v32), tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  == 14, DT lines verbatim vs `acpi/HANGSYNTH32-AUDIT.md` §5), §6
  DEVSESS1/DEVSESS2 sequence tokens (Download mode, detect, print-pit,
  pit-parse, bisect-first flash, photo intake, `SPEC-CURRENT`) +
  STOCKSESS1 rollback tokens (2/4, STOP-until-CP/CSC-supplied, Odin on
  Windows only, #502) + STOCKSESS2 tokens (`SPEC-CURRENT`, `STALE: 0`,
  rollback STOP unchanged) + WEBSTOCK2/GUIDE43 tokens
  (`SUPPLY-SOURCE-FOUND`, exact CP token, rollback STOP unchanged in
  substance) + SHAFIX50 tokens (`GUIDE43 L40 verbatim live`) +
  PITGATE2 tokens (`size=389`, `BOOT-SIZE-NOT-FOUND`, parser sha,
  flash STOP unchanged if junk dump), reclaim HOLD one-line
  `DISK-RECLAIM-TOKEN` (§3), live bounded checks (TEST-GUIDE :527-530
  exact lines working file only, no git ops, GUIDE43 + STOCK-READY L40
  fold + 42-line cap, FD12BUILD key tokens if checked, DEVSESS1 tokens,
  DEVSESS2 `SPEC-CURRENT` tokens, STOCKSESS1 tokens, STOCKSESS2 tokens,
  WEBSTOCK2 tokens, GUIDE43 tokens, SHAFIX50 + `test-hangsynth30.py`
  GUIDE43-L40 tokens live, PITGATE2 tokens + live dump stat 389 B /
  0 `Entry #` + parser sha256 match, RELEASE29 snapshot-or-absent
  print, Downloads CP/CSC DXB1 count 0 live).
  No builds, no img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth33/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth33/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth33-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth33.py`,
`logs/phase-hangsynth33-*.log`. No git ops, no builds, no QEMU.
