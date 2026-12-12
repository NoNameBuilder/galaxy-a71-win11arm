# HANGSYNTH25-AUDIT — hang ruled-out registry v25 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits. Git read-only `rev-parse`/`show`/`log` only.
Python harness only (`nice -n 10`, ≤60 s). Scratch only
`tmp/phase-hangsynth25/` (deleted at end, verified absent). Logs
`logs/phase-hangsynth25-*.log`.
Base: `acpi/HANGSYNTH24-AUDIT.md` PRESENT (34020 B at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 4 (D24-01 WEBSTOCK1
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` / `WEBSTOCK1-SLOT-ORDER-PROVEN-STOCK-RESTORE-ONLY` stock-restore Odin slot assignment
map only, CP/CSC files not verified on disk in docs read, D24-02 RELEASE21
`PASS: 0 BLOCKED: 7` / `CHANGED: 0` / `UNCHANGED: 7` / `BLOCKER-REFINED: 1`,
D24-03 RELEASE22 same counts landed at recheck with WEBSTOCK1 G7 slot-order
refinement, D24-04 STATUS27 `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`),
29 rows DEAD 27 LIVE 2, DEVICE-GATE BOOT `67108864` B sourced size-GO
thresholds all size-GO flash STOP pending same-session device
print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption > joint
memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 / bisect
1517568 / boot10 1533952 / seclog 1542144 / 1564672-group, obsolete set
exact4 unchanged by WEBSTOCK1/RELEASE21/RELEASE22/STATUS27.
This file is a delta vs v24, not a full registry reprint: no v24 verdict
flips on boot-cause; counts carried unchanged.
v25 delta facts: GUIDE41 landed — WEBSTOCK1 slot-order map folded in place
into `STOCK-READY.md` L40 (`STOCK-READY` STOCK-READY, 42 lines, cap 42/42);
STOCKZIP1 ABSENT at snapshot (no audit, no script, tmp in-flight, probe
logs only) — no CP/CSC member verdict landed to fold, so rollback
readability is unchanged from v24: CP/CSC slots are map-ready per
WEBSTOCK1 but their exact-package files remain unverified on disk;
boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V25: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:25:05+02:00 this lane
(`logs/phase-hangsynth25-snapshot.log`), rechecked before final write
(`logs/phase-hangsynth25-recheck.log`). `STOCKZIP1-AUDIT.md` ABSENT at
snapshot; a sibling landing at recheck is folded as landed there,
otherwise ABSENT/in-flight is the folded state below. A sibling landing
after the recheck is a successor-lane recheck, not folded here. Sibling
audits live at project root (not `acpi/`), except HANGSYNTH24 itself. Live
checks bounded forms only: `lexists`/names + named stat sizes +
`git rev-parse`/`git show` tokens, no img hash/content read, no scan
>10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH24-AUDIT.md` | PRESENT (34020 B) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 4, D24-01 WEBSTOCK1 `SLOT-ORDER-PROVEN` stock-restore-only (CP/CSC not verified on disk), D24-02 RELEASE21 PASS0 BLOCKED7, D24-03 RELEASE22 PASS0 BLOCKED7 landed at recheck, D24-04 STATUS27 CLAIMS13, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `GUIDE41-AUDIT.md` (sibling, root) | PRESENT (3525 B) at snapshot (`scripts/test-guide41.py` PRESENT 4761 B, `logs/phase-guide41-*` count 11, `tmp/phase-guide41` ABSENT = lane cleaned): LANDED, folded §1 D25-01 — `STOCK-READY.md` L40 replaced in place 1 line → 1 line, 42 lines post-edit, cap `<=42` OK (42/42), GUIDE31 ≤BOOT gates preserved verbatim L10/L37 (flash L11/L38), WEBSTOCK1 `SLOT-ORDER-PROVEN` map + `CSC erases the phone, HOME_CSC keeps your data` at L40 |
| `STOCKZIP1-AUDIT.md` (sibling, root) | ABSENT at 02:25:05 snapshot (audit ABSENT, `scripts/test-stockzip1.py` ABSENT, `logs/phase-stockzip1-*` count 2, `tmp/phase-stockzip1` PRESENT in-flight with probe entry only, snapshot-or-absent): NO CP/CSC member verdict landed to fold, folded §1 D25-02 as ABSENT/in-flight — CP/CSC/HOME_CSC exact-build packages still unverified on disk per WEBSTOCK1 §4 / RELEASE22 G7 tokens quoted there; recheck state per recheck log |
| `RELEASE22-AUDIT.md` (sibling, root) | PRESENT (30882 B) at snapshot (`scripts/test-release22.py` PRESENT, `logs/phase-release22-*` count 6, `tmp/phase-release22` ABSENT = lane cleaned): LANDED at v24 recheck, carried here for G7 token — `GATE-CRITERIA: 7`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (WEBSTOCK1 `SLOT-ORDER-PROVEN` G7 sub-evidence, no verdict flip), G7 token `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` |
| `WEBSTOCK1-AUDIT.md` (sibling, root) | PRESENT (10786 B) at snapshot (`scripts/test-webstock1.py` PRESENT, `tmp/phase-webstock1` ABSENT = lane cleaned): carried map — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, BL→BL; AP→AP; CP→CP; CSC or HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data, S1 strong-exact-secondary, `boot.img.lz4` in AP tar; §4 gap `CP and CSC/HOME_CSC packages matching the exact build/region are not verified on disk in the docs read` |
| `STOCK-READY.md` (root) | PRESENT (4171 B, 42 lines) at snapshot: L40 verbatim at snapshot `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. No temporal slot order asserted.`; ≤BOOT gates L10/L37 verbatim, flash lines L11/L38 |

## 1. Delta table vs v24

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v24; v25 delta rows are sibling-landed/absent rows
and add no v24 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
GUIDE41 effect is STOCK-READY L40 stock-restore words only (D25-01);
STOCKZIP1 effect is census-state / rollback-readability words only
(D25-02); residuals/tree NO-CHANGE on every row; harness/device effect
per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D25-01 | GUIDE41 landed (WEBSTOCK1 map in STOCK-READY, L40 in-place) | — (no GUIDE41 in v24; WEBSTOCK1 SLOT-ORDER-PROVEN words only at v24 D24-01, STOCK-READY L40 pre-GUIDE41 generic slot-prefix line) | GUIDE41-STOCKREADY-L40-SLOTORDERPROVEN-42LINES | `GUIDE41-AUDIT.md` PRESENT (3525 B, `scripts/test-guide41.py` PRESENT 4761 B, `logs/phase-guide41-*` count 11, `tmp/phase-guide41` ABSENT = lane cleaned, snapshot-or-absent): L40 replaced in place 1 line → 1 line (`git diff --stat`: 1 insertion / 1 deletion), 42 lines post-edit, cap `<=42` OK 42/42, no pure addition at 42-line pre-edit; after-text quoted live at `STOCK-READY.md:40` — `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. No temporal slot order asserted.`; source `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` map BL→BL; AP→AP; CP→CP; CSC or HOME_CSC→CSC slot (S1 Samfrew exact `SM-A715F` + exact build `A715FXXSBDXB1`, S2/S3 corroborate); Heimdall `.lz4` token preserved L38 verbatim (`You can't send the compressed file to the device`); GUIDE31 ≤BOOT gates preserved verbatim L10 `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` (flash L11) + L37 `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` (flash L38), no gate loosening; GUIDE41 harness results quoted there: `test-stockready.py` rc0 42 lines ≤42, `test-safety1.py` rc0, `test-webstock1.py` rc0, `test-guide41.py` rc0 19 checks, `--seed` rc1 expected; boot-cause NONE; harness effect: GUIDE41/STOCK-READY tokens asserted live here (`SLOT-ORDER-PROVEN`, `HOME_CSC`, `CSC erases the phone, HOME_CSC keeps your data`, 42 lines, L40 verbatim), no GUIDE41 harness edited by this row; device-gate effect: none — STOCK-READY words only, ≤BOOT gates preserved, §3 flash STOP unchanged, assignment map ≠ device dump ≠ flash GO; device effect: none |
| D25-02 | STOCKZIP1 census state (snapshot-or-absent, CP/CSC member verdict) | — (no STOCKZIP1 in v24; CP/CSC/HOME_CSC exact-build packages not verified on disk per WEBSTOCK1 §4 / RELEASE22 G7) | STOCKZIP1-ABSENT-INFLIGHT-CP-CSC-UNVERIFIED | `STOCKZIP1-AUDIT.md` ABSENT at 2026-12-12T02:25:05 snapshot (audit ABSENT, `scripts/test-stockzip1.py` ABSENT, `logs/phase-stockzip1-*` count 2, `tmp/phase-stockzip1` PRESENT in-flight, snapshot-or-absent; recheck state per recheck log): no CP/CSC member verdict landed to fold — tokens quoted carried: RELEASE22 G7 `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` and `CP/CSC/HOME_CSC exact-build packages not verified on disk`, WEBSTOCK1 §4 `CP and CSC/HOME_CSC packages matching the exact build/region are not verified on disk in the docs read`; rollback readability / slot readiness per WEBSTOCK1 map (`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, BL→BL; AP→AP; CP→CP; CSC or HOME_CSC→CSC slot, `Load each file into its slot`, `SM-A715F` / `A715FXXSBDXB1`, `boot.img.lz4`): BL/AP slots are file-present words (BL+AP zips verified on disk in docs read), CP/CSC-or-HOME_CSC slots are map-ready only — a 4-slot load still needs CP and CSC/HOME_CSC files from the same exact package, so rollback readability improves no further than v24 D24-01 on this row; boot-cause NONE; harness effect: STOCKZIP1 snapshot-or-absent printed live here + CP/CSC-unverified tokens asserted, no STOCKZIP1 harness edited by this row; device-gate effect: none — census-state words only, §3 blockers/thresholds unchanged, flash still STOP; device effect: none |

Notes: v24 folded WEBSTOCK1 as a landed stock-restore assignment-map
verdict (D24-01) with the file-inventory gap stated there (only BL and AP
zips verified on disk; CP/CSC not verified). v25 folds GUIDE41 as the next
step on that same path: the proven map is now written into the living
`STOCK-READY.md` at L40 in place (42/42 cap kept, ≤BOOT gates L10/L37
preserved verbatim, HOME_CSC keeps-data token now in STOCK-READY words) —
rollback readability improves as words in STOCK-READY, but no CP/CSC file
becomes verified by that fold and no device gate moves. STOCKZIP1 was the
census lane that could have changed the CP/CSC file token; at snapshot it
is ABSENT/in-flight (audit/script absent, tmp probe present, probe logs
count 2 only), so its effect on rollback readability is NONE beyond
v24: CP→CP and CSC/HOME_CSC→CSC slots remain map-ready/file-unverified,
BL/AP remain the only doc-verified zips, and a 4-slot Odin load still
needs CP/CSC files from the same exact `A715FXXSBDXB1` package. RELEASE22
G7 carries the same unverified token under an unchanged `STILL-BLOCKED`
verdict (`SLOT-ORDER-PROVEN` refined the slot-order subform only).

A sibling landing after the recheck is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by GUIDE41 /
STOCKZIP1, none adds or removes an obsolete harness) — health sweeps must
expect FAIL-by-design for these 4 (OBSOLETE-BY-DESIGN, FAIL-by-design, no
edit, rc1 by design):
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

Notes: Obsolete-4 set restated verbatim for v25 health sweeps (carried
from v24 §1a, no change — GUIDE41/STOCKZIP1 add no obsolete and remove
none):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX48 dispositions (v23 D23-01/D23-02) remain FIXED evidence, not
additions: `scripts/test-status22.py` FIXED live-guard +
`scripts/test-hangsynth20.py` FIXED live-guard — neither file is in the
obsolete-4 set, and neither is added to the TRIAGE2 fixed-3 set above;
likewise SHAFIX47 fixes (v22 D22-03) remain separate delta facts.
GUIDE41/STOCKZIP1 rows (D25-01..D25-02) are §3 gate/guide/harness/
stock-restore-path facts only: §3 blockers unchanged.

Obsolete set updated exact list (v25): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no GUIDE41/STOCKZIP1 file in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v24 (`READINESS-CHAIN: PASS-L5`, v24 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. RELEASE22
wording `READINESS-CHAIN: PRESENT-L1-L5` / `CHAIN-STATE-CHANGED: 0` is
the release-gate chain token, not a PASS-L5 flip (§0); GUIDE41 (D25-01)
and STOCKZIP1-absent (D25-02) fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v24), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D25 rows are STOCK-READY-words /
census-absent-snapshot facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v24 + committed GUIDE40 fold
at HEAD; this lane flashes nothing. PASS-L5 (§2) is build readiness
only, asset only, not a fix, no device evidence. Device-gate blockers
(both open, tokens): PIT dump absent on host (`no PIT dump on host`,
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

GUIDE40@HEAD effect on this gate (carried from v24 §3):
`git show HEAD:TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS
sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864
(16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512)
noted as rejected, not applicable." / "Flash gate STOP pending
same-session device print-pit: `heimdall print-pit >
tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump." No new thresholds; gate rule unchanged. RELEASE22 G3 carries the same `67108864` sourced size-GO STOP pending dump verdict. Boot-cause NONE; thresholds all size-GO. Flash
STOP pending same-session device print-pit+photo regardless — even a
sourced factor applied to a web PIT (firmware meta, no Samsung
provenance hash) is not a device dump, size-GO only, not flash-GO,
web ≠ on-device dump; GO needs fresh same-session
`heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + pit-parse rc0 +
stated `F`, and if any raw field differs from the web S1 entry the
arithmetic is void. §3 thresholds and blockers unchanged.

GUIDE41 / STOCKZIP1 effect on this gate (D25-01/D25-02, stock-restore
path words only): GUIDE41 writes the proven Odin assignment map into
`STOCK-READY.md:40` in place (42/42, `SLOT-ORDER-PROVEN`, HOME_CSC
keeps your data) with ≤BOOT gates at L10/L37 preserved verbatim — a
future stock-restore load is readable as words in STOCK-READY, with
CSC erases vs HOME_CSC keeps-data stated. It does not unlock this gate:
Heimdall has no AP slot and no evidenced direct `.lz4` AP route
(`You can't send the compressed file to the device`), CP/CSC files for
the exact package are still not verified on disk (STOCKZIP1 ABSENT at
snapshot, RELEASE22 G7 / WEBSTOCK1 §4 tokens §1 D25-02), slot readiness
is BL/AP file-present + CP/CSC map-ready-only, assignment is not
temporal order, strong-exact-secondary is not Samsung primary, and
web/STOCK-READY words ≠ on-device dump. Flash STOP pending same-session
device print-pit+photo is unchanged by D25-01/D25-02; no restore/flash
step is instructed here.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D25-01..D25-02.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v25 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V25: 4 — order CONFIRMED same as v24 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v25
delta rows are STOCK-READY-words / census-absent-snapshot facts with
boot-cause NONE and device effect none; none supplies device/photo
evidence, so no residual promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v25 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v25 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: STOCK-READY/census facts (D25-01..D25-02) prove words/snapshot facts only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v25 row adds margin evidence, no rank change without photo.

## 5. Decision tree v25 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v24 §5 / v23 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH24-AUDIT.md` §5:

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
14 leaves unchanged). D25 rows stock no new asset and reword no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Sequence for the main agent / user, per
`BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md`:

1. **Download mode.** Phone off → recovery → `adb reboot download`
   or buttons fallback onto the blue SM-A715F Download screen;
   `heimdall detect` positive only — stop if no device.
2. **print-pit (same session, before any flash).**
   `heimdall print-pit > tmp/phase-flash-pit.txt` (`TEST-GUIDE.md:530`);
   require rc 0, non-empty file with `--- Entry #` lines — else stop,
   report exact output, do not flash.
3. **pit-parse gate.** `python3 scripts/pit-parse.py
   tmp/phase-flash-pit.txt`; state `F` + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, compare per §3 threshold
   (`≥ 1488896` pristine / `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` 1564672-group) else STOP.
   GUIDE40@HEAD sourced web arithmetic only: BOOT `67108864` B
   (`16384×4096`, `APPLICABLE-4096`, type8 UFS sourced) — thresholds all
   size-GO; rejected 512 B candidate 8388608 B also size-GO, noted
   rejected. Closes nothing for flash: gate still STOP pending
   same-session device print-pit+photo regardless, web ≠ on-device dump.
4. **Flash candidate order (one flash at a time, stop + report between
   stages; protocol order, not pure size — §3).** Stage 1 bisect first
   → outcome A: pristine, then seclog; outcome B: boot11 → memmaprev →
   B1 sequence `R08→R11→R09`; FD12 canonical is a separate Stage-3 late
   candidate, not immediate next flash. Each flash: sha/size verify,
   battery ≥50%, rc 0 required, no blind retry. Next candidate = fresh
   session. Disk reclaim (§3 token) is coordinator-approved words only.
   Stock-restore/rollback words only (D25-01/D25-02): Odin slot assignment
   BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC is proven as a map and now
   written at `STOCK-READY.md:40` (GUIDE41), not a flash instruction in
   this sequence; Heimdall `.lz4` AP direct send unsupported, CP/CSC
   exact-package files still not verified on disk (STOCKZIP1 ABSENT at
   snapshot) — 4-slot load still needs those files.
5. **Photo intake.** Whole screen top-to-bottom as soon as it freezes,
   transcribe hex-verbatim last-first, one `PHOTO-INTAKE.md` form per
   flash+boot: §1 record, §2 transcription (`MemoryBaseAddress=` yes/no,
   `Exception at` 1-line SEC era vs ~47-line DXE era), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth25.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D25 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (GUIDE41-STOCKREADY-L40-SLOTORDERPROVEN-42LINES +
  `SLOT-ORDER-PROVEN` + `HOME_CSC` + `CSC erases the phone, HOME_CSC keeps your data` +
  `STOCK-READY.md:40` + 42/42 tokens; STOCKZIP1-ABSENT-INFLIGHT-CP-CSC-UNVERIFIED +
  `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` +
  `not verified on disk` + `HOME_CSC` slot-readiness tokens, snapshot-or-absent),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with
  L1..L5 links and the rule PASS-only-with-FD12BUILD-sha+desc enforced
  in code (img-alone ≠ PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12
  FD sha `853c87ce…` full + desc 89, DEVICE-GATE quotes (pit-parse
  `BOOT-SIZE-NOT-FOUND`, exit 2, `BOOT_bytes = parsed_int × F`,
  oversize 1564672 / +30720 / fit UNKNOWN, `no PIT dump on host`,
  `no device photo evidence`, `MemoryBaseAddress=`), thresholds
  `≥ 1488896` / `≥ 1517568` / `≥ 1533952` / `≥ 1542144` / `≥ 1564672`
  in §3, BOOT `67108864` size-GO all + flash STOP pending device
  print-pit+photo tokens, obsolete-4 harness set restated
  (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact
  fixed 3 `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`),
  residual count + rank order (confirm/no-reorder vs v24), tree-leaf
  count statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines
  verbatim vs `acpi/HANGSYNTH24-AUDIT.md` §5), §6 sequence tokens
  (Download mode, print-pit, pit-parse, flash order, photo intake),
  reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks
  (TEST-GUIDE :527-530 exact lines working + `git show HEAD:`,
  GUIDE41/STOCK-READY L40 + 42-line cap, WEBSTOCK1/RELEASE22/FD12BUILD
  key tokens, STOCKZIP1 snapshot-or-absent print). No builds, no img
  hashing, no scans >10 MB.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth25/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth25/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth25-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth25.py`,
`logs/phase-hangsynth25-*.log`. No git ops beyond read-only show, no
builds, no QEMU.
