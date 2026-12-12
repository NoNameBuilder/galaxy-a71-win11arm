# HANGSYNTH30-AUDIT — hang ruled-out registry v30 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth30/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth30-*.log`.
Base: `acpi/HANGSYNTH29-AUDIT.md` PRESENT (32785 B at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D29-01 DEVSESS2 `SPEC-CURRENT` —
0 stale DEVSESS1 core tokens at HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a`, parent
`d70cea05a5043b663fe39578218da6fc434b43ac`, post-cleanup PASS rc0),
29 rows DEAD 27 LIVE 2, DEVICE-GATE BOOT `67108864` B sourced size-GO
thresholds all size-GO flash STOP pending same-session device
print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged by DEVSESS2/RELEASE25/STATUS33 then.
This file is a delta vs v29, not a full registry reprint: no v29 verdict
flips on boot-cause; counts carried unchanged.
v30 delta facts: STOCKSESS1 LANDED — `STOCKSESS1-AUDIT.md` §§0-5
numbered stock-restore (rollback) sequence spec for a later USER+MAIN
session: readiness 2/4 (BL/AP file-present, CP/CSC file-ABSENT,
`CP/CSC user-supply-needed`, STOP-until-CP/CSC-supplied), Odin-on-Windows-
only route with heimdall #502 `.lz4` NO-EVIDENCE; rollback-sequence words
only, Windows-boot DEVICE-GATE unchanged flash STOP; RELEASE26 ABSENT at
snapshot (carried §0, no delta row, no gate flip); STATUS33 now PRESENT
at snapshot (carried §0, no delta row); GUIDE42 L40 census carried
unchanged (BL/AP file-present, CP/CSC file-ABSENT, `CP/CSC
user-supply-needed`, 2/4 slots); boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V30: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:38:53+02:00 this lane (probe log §7,
`logs/phase-hangsynth30-probe.log`). `STOCKSESS1-AUDIT.md` is PRESENT at
snapshot with its tmp scratch ABSENT = lane cleaned at freeze (landed,
folded §1 D30-01); `RELEASE26-AUDIT.md` is ABSENT at snapshot (audit
ABSENT, `scripts/test-release26.py` ABSENT, `logs/phase-release26-*`
count 2, `tmp/phase-release26` PRESENT in-flight at probe,
snapshot-or-absent): carried §0, no delta row, folds nothing;
`STATUS33-AUDIT.md` is PRESENT at snapshot (35978 B, was ABSENT at v29
snapshot — successor landing after v29, carried §0, no delta row, flips
no gate); `RELEASE25-AUDIT.md` PRESENT (32907 B) carried unchanged from
v29 §0. All are carried §0 except STOCKSESS1 folded as delta row
D30-01. A sibling landing/cleanup/edit after the snapshot is a
successor-lane recheck, not folded here. Sibling audits live at project
root (not `acpi/`), except HANGSYNTH29 itself. Live checks bounded forms
only: `lexists`/names + named stat sizes + named-token reads, no img
hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH29-AUDIT.md` | PRESENT (32785 B) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D29-01 DEVSESS2-SPEC-CURRENT-NO-STALE-TOKENS (`SPEC-CURRENT`, 0 stale DEVSESS1 core tokens, HEAD `b6042383062a6455b8b85cbc05b0f2b918824f1a`, `adb absent expected` / `F = 4096` glosses not drift), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `STOCKSESS1-AUDIT.md` (sibling, root) | PRESENT (7226 B) at snapshot (`scripts/test-stocksess1.py` PRESENT 5253 B, `logs/phase-stocksess1-*` count 3, `tmp/phase-stocksess1` ABSENT = lane cleaned, snapshot-or-absent): LANDED, folded §1 D30-01 — §§0-5 numbered stock-restore sequence spec for later USER+MAIN (static only, executes nothing): §0 exact identity `A715FXXSBDXB1 / A715FXXSBDXB1`, BL 50958440 B YES + AP 5853721210 B YES in `~/Downloads/`, CP/CSC NO (`DL_CP_CSC_DXB1_COUNT=0`), `slot readiness 2/4`, `CP/CSC user-supply-needed`, STOP until supplied; §1 `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` assignment map (`No temporal slot order asserted.`, `CSC erases the phone, HOME_CSC keeps your data`); §3 Odin on Windows only route, heimdall `.lz4` unsupported issue #502 (`You can't send the compressed file to the device`, `NO-EVIDENCE`, no heimdall AP step); §5 `no Windows boot attempt in this stock session`; GUIDE42 L40 / STOCK-READY 42-line census unchanged |
| `DEVSESS2-AUDIT.md` (sibling, root) | PRESENT (14871 B) at snapshot (`scripts/test-devsess2.py` PRESENT, `tmp/phase-devsess2` ABSENT = lane cleaned, snapshot-or-absent): carried from v29 D29-01 unchanged — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at HEAD `b6042383062a6455b8b85cbc05b0f2b918824f1a`; spec-currency words only, flash STOP unchanged; no new DEVSESS2 row this lane |
| `RELEASE26-AUDIT.md` (sibling, root) | ABSENT at snapshot (audit ABSENT, `scripts/test-release26.py` ABSENT, `logs/phase-release26-*` count 2, `tmp/phase-release26` PRESENT in-flight at probe, snapshot-or-absent): carried here, no delta row — folds nothing this lane (no RELEASE26 claims landed to restate; successor recheck if it lands after the snapshot); RELEASE25 gate counts carried unchanged from v29 §0 (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`) |
| `STATUS33-AUDIT.md` (sibling, root) | PRESENT (35978 B) at snapshot (`scripts/test-status33.py` in-flight successor of the v29 ABSENT snapshot, snapshot-or-absent): carried here, no delta row — status-delta report only, flips no gate here; successor landing after the v29 snapshot, recheck belongs to successor lanes |
| `GUIDE42-AUDIT.md` (sibling, root) + `STOCK-READY.md:40` (root) | PRESENT (4313 B; `STOCK-READY.md` 42 lines) at snapshot (`scripts/test-guide42.py` PRESENT, `tmp/phase-guide42` ABSENT = lane cleaned): carried census/guide unchanged from v29 — L40 verbatim `On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load.` inside the GUIDE42 L40 sentence (`SLOT-ORDER-PROVEN` map, `HOME_CSC`, `CSC erases the phone, HOME_CSC keeps your data`, `No temporal slot order asserted.`, 42/42 cap); ≤BOOT gates verbatim L10 `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` (flash L11) + L37 `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` (flash L38); rollback readiness restated carried: BL/AP slots file-present, CP/CSC slots file-ABSENT and user-supply-needed (`CP/CSC user-supply-needed`) — a 4-slot load still needs same-package CP+CSC files; STOCKSESS1 §§0-2 restates this census with BL/AP sizes 50958440/5853721210 |

## 1. Delta table vs v29

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v29; the v30 delta row adds no v29 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; STOCKSESS1 effect is a
rollback-sequence spec only (D30-01); residuals/tree NO-CHANGE on
every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D30-01 | STOCKSESS1 landed (STOCKSESS1 §§0-5 stock-restore/rollback sequence spec, words only — readiness 2/4, STOP-until-CP/CSC-supplied, Odin-only route) | — (v29 snapshot: STOCKSESS1-AUDIT.md not yet landed, GUIDE42 L40 census carried as rollback words only, no numbered §§0-5 rollback sequence spec, no STOP-until-CP/CSC-supplied token) | STOCKSESS1-ROLLBACK-SEQUENCE-LANDED-2OF4-STOP | `STOCKSESS1-AUDIT.md` PRESENT (7226 B at snapshot, `scripts/test-stocksess1.py` PRESENT 5253 B, `logs/phase-stocksess1-*` count 3, `tmp/phase-stocksess1` ABSENT = lane cleaned, snapshot-or-absent): §§0-5 numbered user+main-later sequence, executes nothing; §0 exact identity `A715FXXSBDXB1 / A715FXXSBDXB1` (SM-A715F only), `BL-PRESENT: YES` 50958440 B + `AP-PRESENT: YES` 5853721210 B, `CP-PRESENT: NO` + `CSC-PRESENT: NO` + `HOME_CSC-PRESENT: NO` (`DL_CP_CSC_DXB1_COUNT=0`), `slot readiness 2/4`, `CP/CSC user-supply-needed`, `need same-package CP+CSC files for 4-slot load`, STOP-until-CP/CSC-supplied token (`STOP until supplied`); §1 `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` assignment map BL→BL/AP→AP/CP→CP/CSC-or-HOME_CSC→CSC, `No temporal slot order asserted.`, `CSC erases the phone, HOME_CSC keeps your data`; §2 readiness table + `SUPER-PRESENT: YES` / `VBMETA-PRESENT: YES` inner-entry notes; §3 route token Odin on Windows only (`Odin fact (Windows only` L40), heimdall `.lz4` unsupported https://github.com/Benjamin-Dobell/Heimdall/issues/502 (#502) `You can't send the compressed file to the device`, `NO-EVIDENCE` heimdall AP route, no heimdall AP flash step; §4 abort branches (CP/CSC absent → STOP no partial flash, version mismatch → STOP, CSC-vs-HOME_CSC undecided → STOP); §5 `no Windows boot attempt in this stock session`; rollback-sequence words only — boot-cause NONE; harness effect: STOCKSESS1 harness PASS tokens carried (its §6 seed flip `CP-PRESENT: NO`→`CP-PRESENT: YES` FAIL rc1 expected), no v30 harness edited by this row; device-gate effect: none — Windows-boot DEVICE-GATE unchanged flash STOP (§3 blockers/thresholds unchanged, BOOT `67108864` size-GO only); device effect: none |

Notes: v29 carried GUIDE42 L40 / STOCKZIP1 census rollback words
(file-present BL/AP, file-ABSENT CP/CSC, `CP/CSC user-supply-needed`)
with no numbered rollback sequence. v30 folds the STOCKSESS1 landing
that numbers that sequence §§0-5 (preconditions → slot map → readiness
→ Odin-on-Windows route → abort branches → post-restore words) and
pins the readiness STOP: 2/4 until same-package CP+CSC files are
supplied. Sequence-spec words only — no Odin/heimdall execution, no
gate movement.
RELEASE26 is ABSENT at snapshot, carried §0 and adds no delta row;
STATUS33 is now PRESENT at snapshot (successor landing after the v29
ABSENT snapshot), carried §0 and adds no delta row. Either landing
after the snapshot is a successor-lane recheck.

A sibling landing after the snapshot is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by STOCKSESS1 /
RELEASE26(ABSENT) — DEVSESS2/RELEASE25/STATUS33 likewise add none, none adds or removes an obsolete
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

Notes: Obsolete-4 set restated verbatim for v30 health sweeps (carried
from v29/v28 §1a, no change — STOCKSESS1/RELEASE26(ABSENT) add no obsolete
and remove none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX49 disposition (v28 D28-01) remains FIXED evidence, not an
addition: `scripts/test-hangsynth25.py` FIXED live-guard (GUIDE41 L40
pin → GUIDE42 L40 pin, PASS rc0 in HEALTH46) — that file is not in the
obsolete-4 set, and is not added to the TRIAGE2 fixed-3 set above.
STOCKSESS1 row (D30-01) is a §3 rollback-sequence fact only: §3 blockers
unchanged (Windows-boot DEVICE-GATE unchanged flash STOP).

Obsolete set updated exact list (v30): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no STOCKSESS1/RELEASE26 file
in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v29 (`READINESS-CHAIN: PASS-L5`, v29 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. RELEASE25
wording `READINESS-CHAIN: PRESENT-L1-L5` / `CHAIN-STATE-CHANGED: 0` is
the release-gate chain token, not a PASS-L5 flip (§0); DEVSESS2
`SPEC-CURRENT` fix (D29-01, carried) and STOCKSESS1 (D30-01) fold no
chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v29), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D30 row is a rollback-sequence fact).

## 3. DEVICE-GATE (sourced quotes only)


Flash gate words from living docs read via v28 + committed GUIDE40 fold;
this lane flashes nothing. PASS-L5 (§2) is build readiness only, asset
only, not a fix, no device evidence. Device-gate blockers (both open,
tokens): PIT dump absent on host (`no PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion, `PITGATE1-AUDIT.md` §1.1); GO iff
`BOOT_bytes ≥ img_size`; `F` unstated/unclear → STOP — do not flash on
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

GUIDE40@HEAD effect on this gate (carried from v28 §3):
`TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864
(16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512)
noted as rejected, not applicable." / "Flash gate STOP pending
same-session device print-pit: `heimdall print-pit >
tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump." No new thresholds; gate rule unchanged. RELEASE25 carries the same `67108864` sourced size-GO STOP pending dump verdict (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`). Boot-cause NONE; thresholds all size-GO. Flash
STOP pending same-session device print-pit+photo regardless — even a
sourced factor applied to a web PIT (firmware meta, no Samsung
provenance hash) is not a device dump, size-GO only, not flash-GO,
web ≠ on-device dump; GO needs fresh same-session
`heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + pit-parse rc0 +
stated `F`, and if any raw field differs from the web S1 entry the
arithmetic is void. §3 thresholds and blockers unchanged.

GUIDE42 / STOCKZIP1 / DEVSESS1 / DEVSESS2 / STOCKSESS1 effect on this
gate (carried D27-01 + D26-02 + D29-01 + D30-01, stock-restore path +
sequence-spec words only): GUIDE42 LANDED folding the STOCKZIP1 census
into `STOCK-READY.md` L40 (`SLOT-ORDER-PROVEN` map, slot readiness 2/4),
so rollback slot readiness is BL/AP file-present +
CP/CSC-or-HOME_CSC map-proven-but-files-ABSENT — `CP/CSC user-supply-needed`:
a 4-slot load still lacks CP/CSC files for the exact
`A715FXXSBDXB1` package; carried docs token `CP/CSC exact-build packages
are still not verified on disk per WEBSTOCK1 §4` stands. Heimdall has no
AP slot and no evidenced direct `.lz4` AP route ("You can't send the
compressed file to the device" single-line maintainer quote, issue #502),
assignment is not temporal order, strong-exact-secondary is not Samsung
primary.
STOCKSESS1 (D30-01) numbers the rollback sequence §§0-5 that could
restore stock: §0 readiness 2/4 STOP-until-CP/CSC-supplied (`STOP until
supplied`, `DL_CP_CSC_DXB1_COUNT=0`); §1 `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`
assignment map (`No temporal slot order asserted.`);
§3 route token Odin on Windows only — heimdall `.lz4` `NO-EVIDENCE`, no
heimdall AP flash step; §5 `no Windows boot attempt in this stock
session`. Rollback-sequence words only: it supplies no dump/photo
evidence and runs nothing. DEVSESS1 specs the session that could close
the gate (carried D26-02 one-line sequence: bisect first, Measured dump
governs, `F = 4096` `APPLICABLE-4096` next to `parsed_int`) but runs
nothing: Measured dump governs — spec ≠ measured dump ≠ flash GO,
web `67108864` is never a
flash input. DEVSESS2 (D29-01, carried) re-validates DEVSESS1 at HEAD:
verdict `SPEC-CURRENT`, 0 stale tokens (not `SPEC-STALE`). Windows-boot DEVICE-GATE
unchanged: BOOT `67108864` size-GO thresholds all size-GO, flash STOP
pending same-session device print-pit+photo is unchanged by D30-01; no
restore/flash step is instructed here.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D29-01.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v30 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V30: 4 — order CONFIRMED same as v29 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v30
delta row is a rollback-sequence fact with boot-cause NONE and device
effect none; it supplies no device/photo evidence, so no residual
promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v30 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v30 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: rollback-sequence spec (D30-01) proves spec/census agreement only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v30 row adds margin evidence, no rank change without photo.

## 5. Decision tree v30 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v29 §5 / v28 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH29-AUDIT.md` §5 (= v28 §5):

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
14 leaves unchanged). D30 row stocks no new asset and rewords no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2-revalidated, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing Windows-boot spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02, carried), re-validated `SPEC-CURRENT` by DEVSESS2 at HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (D29-01, carried); rollback
spec is `STOCKSESS1-AUDIT.md` §§0-5 (D30-01, words only), per
`BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md`:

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
3. **pit-parse gate (§2).** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`; parser rc0 prints `parsed_int` (rc2 =
   `BOOT-SIZE-NOT-FOUND` exit 2 → STOP, §6). State `F = 4096`
   (`APPLICABLE-4096`, Device Type 8 UFS) + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, compare per §3 threshold
   (`≥ 1488896` pristine / `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` 1564672-group) else STOP.
   Measured dump governs: web BOOT `67108864` B (`16384×4096`) is
   expected arithmetic only, never a flash input; rejected 512 B
   candidate 8388608 B also size-GO, noted rejected. Gate still STOP
   pending same-session device print-pit+photo, web ≠ on-device dump.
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
carried GUIDE42 census): `slot readiness 2/4` — BL/AP file-present
(`BL-PRESENT: YES` 50958440 B, `AP-PRESENT: YES` 5853721210 B, exact
`A715FXXSBDXB1 / A715FXXSBDXB1`), CP/CSC exact-package files verified
ABSENT (`CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
`DL_CP_CSC_DXB1_COUNT=0`) — `CP/CSC user-supply-needed`,
STOP-until-CP/CSC-supplied (`STOP until supplied`): 4-slot load still
needs those files, no partial flash. Odin slot assignment
BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC is the
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` map (`No temporal slot order
asserted.`, `CSC erases the phone, HOME_CSC keeps your data`), not a
flash instruction in this sequence. Route: Odin on Windows only;
heimdall `.lz4` unsupported (issue #502, `NO-EVIDENCE` heimdall AP
route, no heimdall AP step). Stock session boots no Windows image
(`no Windows boot attempt in this stock session`) — Windows-boot
DEVICE-GATE unchanged flash STOP.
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
   unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth30.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D30 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (STOCKSESS1-ROLLBACK-SEQUENCE-LANDED-2OF4-STOP +
  readiness 2/4 + `CP/CSC user-supply-needed` + STOP-until-CP/CSC-supplied
  / `STOP until supplied` + `DL_CP_CSC_DXB1_COUNT=0` + Odin-on-Windows-only
  + heimdall #502 `NO-EVIDENCE` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` +
  BL/AP sizes 50958440/5853721210 + `A715FXXSBDXB1 / A715FXXSBDXB1` +
  `no Windows boot attempt in this stock session` + Windows-boot
  DEVICE-GATE unchanged flash STOP, GUIDE42 L40 CP/CSC absent 2/4 carried,
  snapshot-or-absent),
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
  vs v29), tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  == 14, DT lines verbatim vs `acpi/HANGSYNTH29-AUDIT.md` §5), §6
  DEVSESS1/DEVSESS2 sequence tokens (Download mode, detect, print-pit,
  pit-parse, bisect-first flash, photo intake, `SPEC-CURRENT`) +
  STOCKSESS1 rollback tokens (2/4, STOP-until-CP/CSC-supplied, Odin on
  Windows only, #502), reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3),
  live bounded checks (TEST-GUIDE :527-530 exact lines working file only,
  no git ops, GUIDE42 + STOCK-READY L40 + 42-line cap, FD12BUILD key
  tokens if checked, DEVSESS1 tokens, DEVSESS2 `SPEC-CURRENT` tokens,
  STOCKSESS1 tokens, RELEASE26 + STATUS33 snapshot-or-absent prints).
  No builds, no img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth30/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth30/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth30-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth30.py`,
`logs/phase-hangsynth30-*.log`. No git ops, no builds, no QEMU.
