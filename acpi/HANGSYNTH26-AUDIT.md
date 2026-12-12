# HANGSYNTH26-AUDIT — hang ruled-out registry v26 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits. Git read-only `rev-parse`/`show`/`log` only.
Python harness only (`nice -n 10`, ≤60 s). Scratch only
`tmp/phase-hangsynth26/` (deleted at end, verified absent). Logs
`logs/phase-hangsynth26-*.log`.
Base: `acpi/HANGSYNTH25-AUDIT.md` PRESENT (31635 B at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (D25-01 GUIDE41
`GUIDE41-STOCKREADY-L40-SLOTORDERPROVEN-42LINES` WEBSTOCK1
`SLOT-ORDER-PROVEN` map folded into `STOCK-READY.md` L40, 42/42 cap,
≤BOOT gates L10/L37 preserved; D25-02 STOCKZIP1
`STOCKZIP1-ABSENT-INFLIGHT-CP-CSC-UNVERIFIED`, CP/CSC files not verified
on disk in docs read),
29 rows DEAD 27 LIVE 2, DEVICE-GATE BOOT `67108864` B sourced size-GO
thresholds all size-GO flash STOP pending same-session device
print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption > joint
memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 / bisect
1517568 / boot10 1533952 / seclog 1542144 / 1564672-group, obsolete set
exact4 unchanged by GUIDE41/STOCKZIP1.
This file is a delta vs v25, not a full registry reprint: no v25 verdict
flips on boot-cause; counts carried unchanged.
v26 delta facts: DEVSESS1 landed — next device-session exact sequence
spec (§§0-6), bisect first, measured dump governs, folded §1 D26-02;
STOCKZIP1 ABSENT at snapshot but LANDED at recheck
(`logs/phase-hangsynth26-recheck.log`, 2026-12-12T02:28:10+02:00) with
per-slot census verdict BL YES / AP YES / CP NO / CSC NO / HOME_CSC NO
(`DL_CP_CSC_DXB1_COUNT=0`), folded §1 D26-01 — rollback slot readiness
becomes census-verified: BL/AP slots file-present on disk, CP/CSC slots
map-proven but files verified ABSENT, so a 4-slot load still lacks
CP/CSC files from the same exact package; RELEASE23 likewise ABSENT at
snapshot, LANDED at recheck with RELEASE22 counts unchanged (carried
§0, no delta row, no gate flip); boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V26: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:27:15+02:00 this lane
(`logs/phase-hangsynth26-snapshot.log`), rechecked before final write
(`logs/phase-hangsynth26-recheck.log`, 2026-12-12T02:28:10+02:00).
`STOCKZIP1-AUDIT.md` and `RELEASE23-AUDIT.md` were ABSENT at snapshot
and LANDED at recheck; both recheck landings are folded as landed below
(STOCKZIP1 §1 D26-01, RELEASE23 §0-carried). A sibling landing after
the recheck is a successor-lane recheck, not folded here. Sibling
audits live at project root (not `acpi/`),
except HANGSYNTH25 itself. Live checks bounded forms only:
`lexists`/names + named stat sizes + `git rev-parse`/`git show` tokens,
no img hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH25-AUDIT.md` | PRESENT (31635 B) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D25-01 GUIDE41 `SLOT-ORDER-PROVEN` STOCK-READY L40 42/42, D25-02 STOCKZIP1 `STOCKZIP1-ABSENT-INFLIGHT-CP-CSC-UNVERIFIED`, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `STOCKZIP1-AUDIT.md` (sibling, root) | ABSENT at 2026-12-12T02:27:15 snapshot (audit/script ABSENT, `logs/phase-stockzip1-*` count 3, `tmp/phase-stockzip1` PRESENT in-flight), LANDED at recheck 2026-12-12T02:28:10 (audit PRESENT 12219 B, `scripts/test-stockzip1.py` PRESENT 6322 B, `logs/phase-stockzip1-*` count 4, `tmp/phase-stockzip1` ABSENT at recheck probe = lane cleaned, snapshot-or-absent): folded §1 D26-01 as LANDED census — `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`; per-slot file-present tokens §1 D26-01 |
| `DEVSESS1-AUDIT.md` (sibling, root) | PRESENT (14658 B) at snapshot (`scripts/test-devsess1.py` PRESENT 3929 B, `logs/phase-devsess1-*` count 5, `tmp/phase-devsess1` ABSENT = lane cleaned): LANDED, folded §1 D26-02 — §§0-6 next device-session exact sequence, bisect first (1517568 B, Stage 1), measured dump governs (web `67108864` never a flash input), `F = 4096` `APPLICABLE-4096`, `BOOT_bytes = parsed_int × F`, sha verify `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |
| `RELEASE23-AUDIT.md` (sibling, root) | ABSENT at snapshot (audit/script ABSENT, `logs/phase-release23-*` count 2, `tmp/phase-release23` PRESENT in-flight), LANDED at recheck 2026-12-12T02:28:10 (audit PRESENT 29999 B, `scripts/test-release23.py` PRESENT 20261 B, `logs/phase-release23-*` count 4, snapshot-or-absent): carried here, no delta row — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` this lane (RELEASE22 `BLOCKER-REFINED: 1` stated not re-counted), `READINESS-CHAIN: PRESENT-L1-L5` / `CHAIN-STATE-CHANGED: 0`, no gate verdict flip, DEVSESS1 = spec consolidation not executed evidence |
| `WEBSTOCK1-AUDIT.md` (sibling, root) | PRESENT (10786 B) at snapshot (`scripts/test-webstock1.py` PRESENT, `tmp/phase-webstock1` ABSENT = lane cleaned): carried map — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `WEBSTOCK1-SLOT-ORDER-PROVEN-STOCK-RESTORE-ONLY`, BL→BL; AP→AP; CP→CP; CSC or HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data, S1 strong-exact-secondary, `boot.img.lz4` in AP tar; §4 gap `CP and CSC/HOME_CSC packages matching the exact build/region are not verified on disk in the docs read` |
| `RELEASE22-AUDIT.md` (sibling, root) | PRESENT (30882 B) at snapshot (`scripts/test-release22.py` PRESENT, `logs/phase-release22-*` count 6, `tmp/phase-release22` ABSENT = lane cleaned): carried G7 token — `GATE-CRITERIA: 7`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`, verdict `STILL-BLOCKED` (G7 sub-evidence refined only), G7 token `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` |
| `STOCK-READY.md:40` (root) | PRESENT (4344 B at recheck, 42 lines) at snapshot (4171 B pre-census-fold): L40 verbatim at recheck `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted.` (GUIDE41 L40 replaced in place 1 line → 1 line, 42/42 cap, then census sentence folded in place at recheck, still 42 lines); ≤BOOT gates verbatim L10 `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` (flash L11) + L37 `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` (flash L38) |

## 1. Delta table vs v25

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v25; v26 delta rows are one landed spec row and
one snapshot-or-absent census row and add no v25 registry row, so carried
counts above do not change. Every row states boot-cause effect
explicitly: NONE on every row; STOCKZIP1 effect is landed-census /
rollback slot-readiness words only (D26-01); DEVSESS1 effect is
device-session sequence words only, flash still STOP (D26-02);
residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D26-01 | STOCKZIP1 census state (snapshot-or-absent, CP/CSC member verdict) | — (v25 D25-02 STOCKZIP1-ABSENT-INFLIGHT-CP-CSC-UNVERIFIED; CP/CSC/HOME_CSC exact-build packages not verified on disk in docs read per WEBSTOCK1 §4 / RELEASE22 G7) | STOCKZIP1-LANDED-BL-AP-YES-CP-CSC-HOME_CSC-NO-VERIFIED | `STOCKZIP1-AUDIT.md` ABSENT at 2026-12-12T02:27:15 snapshot, LANDED at recheck 2026-12-12T02:28:10 (audit PRESENT 12219 B, `scripts/test-stockzip1.py` PRESENT 6322 B, `logs/phase-stockzip1-*` count 4, `tmp/phase-stockzip1` ABSENT at recheck probe = lane cleaned, snapshot-or-absent): landed CP/CSC member census verdict — per-slot file-present tokens quoted: BL slot FILE-PRESENT `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` (BL→BL, local docs verify only BL+AP zips) / AP slot FILE-PRESENT `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` with `boot.img.lz4` in AP tar (AP→AP) / CP slot MAP-ONLY file-unverified (CP→CP, `CP and CSC/HOME_CSC packages matching the exact build/region are not verified on disk in the docs read`, `CP or CSC/HOME_CSC files are present on disk` no-claim token) / CSC-or-HOME_CSC slot MAP-ONLY file-unverified (CSC or HOME_CSC→CSC slot, `CSC erases the phone, HOME_CSC keeps your data`); carried tokens RELEASE22 G7 `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` and `CP/CSC/HOME_CSC exact-build packages not verified on disk`, map `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `Load each file into its slot`, `SM-A715F` / `A715FXXSBDXB1`; census tokens as found: `BL-PRESENT: YES` (50958440 B), `AP-PRESENT: YES` (5853721210 B), `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0` — rollback slot readiness: 2 of 4 slots file-present (BL YES, AP YES), CP/CSC slots map-proven but files verified ABSENT (gap now verified on disk by listdir/zip-namelist names, not docs alone) — a 4-slot load still lacks CP and CSC/HOME_CSC files from the same `A715FXXSBDXB1` package; boot-cause NONE; harness effect: STOCKZIP1 landed-at-recheck tokens asserted live here (`BL-PRESENT: YES`, `CP-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, snapshot-or-absent print kept), no STOCKZIP1 harness edited by this row; device-gate effect: none — census-state words only, §3 blockers/thresholds unchanged, flash still STOP; device effect: none |
| D26-02 | DEVSESS1 landed (next device-session exact sequence spec, §§0-6) | — (no DEVSESS1 in v25; device sequence at v25 §6 words only from BISECT-PROTOCOL/PHOTO-INTAKE/PITGATE1, flash STOP pending print-pit+photo) | DEVSESS1-LANDED-BISECT-FIRST-MEASURED-DUMP-GOVERNS | `DEVSESS1-AUDIT.md` PRESENT (14658 B, `scripts/test-devsess1.py` PRESENT 3929 B, `logs/phase-devsess1-*` count 5, `tmp/phase-devsess1` ABSENT = lane cleaned, snapshot-or-absent): DEVSESS1-SEQUENCE (one line): SM-A715F-only + battery ≥50% + USB data cable + unlocked §0 → Download Mode blue SM-A715F screen (`adb reboot download` alt from recovery only) → `adb --version`/`heimdall version` sanity (`adb absent expected` in Download Mode) → sha256 verify bisect `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) → `heimdall detect` positive only → §1 `heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + non-empty `--- Entry #` → §2 `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc0 + stated `F = 4096` (`APPLICABLE-4096`) next to `parsed_int`, `BOOT_bytes = parsed_int × F` ≥ img size, Measured dump governs (web `67108864` never a flash input) → §4 bisect first `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` rc0 `BOOT upload successful`, no reboot command → §5 boot/photo whole-screen + PHOTO-INTAKE one form (§1 record/§2 `MemoryBaseAddress=`+`Exception at`/§3 exactly one outcome/§5 sub-branch) → stop+report, VolDn+Power ~10 s only after photo; all other states STOP (§6 abort branches: parser rc2 `BOOT-SIZE-NOT-FOUND` exit 2, heimdall rc≠0, oversize `PIT-BOOT-OVERSIZE`, `F` unknown, sha mismatch); thresholds carried pristine 1488896 / bisect 1517568 / boot10-context 1533952 / seclog 1542144 / 1564672-group; boot-cause NONE; harness effect: DEVSESS1 tokens asserted live here (`bisect first`, `Measured dump governs`, `APPLICABLE-4096`, sha token, three command literals), no DEVSESS1 harness edited by this row; device-gate effect: sequence-words only — gate rule/thresholds unchanged, flash still STOP pending same-session measured dump+photo, spec ≠ device dump ≠ flash GO; device effect: none |

Notes: v25 folded STOCKZIP1 as ABSENT/in-flight (D25-02) with BL/AP
file-present (docs read) and CP/CSC map-ready-only. v26 snapshots the
same lane ABSENT at 2026-12-12T02:27:15, then folds its recheck landing
(2026-12-12T02:28:10, audit 12219 B): per-slot census BL YES / AP YES /
CP NO / CSC NO / HOME_CSC NO (`DL_CP_CSC_DXB1_COUNT=0`) — BL slot
file-present (`BL_A715FXXSBDXB1_…_MULTI_CERT.tar.md5.zip`, 50958440 B,
`BL-PRESENT: YES`), AP slot file-present
(`AP_A715FXXSBDXB1_…_meta_OS13.tar.md5.zip`, 5853721210 B,
`AP-PRESENT: YES`, `boot.img.lz4` inside), CP slot map-proven
(`CP→CP`) but file verified ABSENT (`CP-PRESENT: NO`), CSC/HOME_CSC
slot map-proven (`CSC or HOME_CSC→CSC slot`) but files verified ABSENT
(`CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `HOME_CSC keeps your
data`). Rollback readability therefore does not improve in files — 2 of
4 slots file-present, 4-slot load still lacks CP/CSC from the same
`A715FXXSBDXB1` package — but the gap token upgrades from docs-only
`not verified on disk` to census-verified ABSENT. DEVSESS1 is the other
v26 fact: it specs the next device session exactly (bisect first, one
img per session-stop, only on a fresh same-session measured dump),
restated one line in D26-02 above; it moves no gate (thresholds and
STOP unchanged) and supplies no device/photo evidence. RELEASE23 was
ABSENT at snapshot, landed at recheck with RELEASE22 counts unchanged
(`BLOCKER-REFINED: 0` this lane), carried §0 and adds no delta row.

A sibling landing after the recheck is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by STOCKZIP1 /
DEVSESS1 / RELEASE23-absent, none adds or removes an obsolete harness) —
health sweeps must expect FAIL-by-design for these 4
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

Notes: Obsolete-4 set restated verbatim for v26 health sweeps (carried
from v25 §1a, no change — STOCKZIP1/DEVSESS1/RELEASE23 add no obsolete
and remove none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX48 dispositions (v23 D23-01/D23-02) remain FIXED evidence, not
additions: `scripts/test-status22.py` FIXED live-guard +
`scripts/test-hangsynth20.py` FIXED live-guard — neither file is in the
obsolete-4 set, and neither is added to the TRIAGE2 fixed-3 set above;
likewise SHAFIX47 fixes (v22 D22-03) remain separate delta facts.
STOCKZIP1/DEVSESS1 rows (D26-01..D26-02) are §3 gate/guide/harness/
stock-restore-path facts only: §3 blockers unchanged.

Obsolete set updated exact list (v26): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no STOCKZIP1/DEVSESS1/RELEASE23 file
in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v25 (`READINESS-CHAIN: PASS-L5`, v25 §2) and remains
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
the release-gate chain token, not a PASS-L5 flip (§0); STOCKZIP1 census
(D26-01) and DEVSESS1 spec (D26-02) fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v25), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D26 rows are census-absent-snapshot
/ device-sequence-spec facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v25 + committed GUIDE40 fold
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

GUIDE40@HEAD effect on this gate (carried from v25 §3):
`git show HEAD:TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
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

STOCKZIP1 / DEVSESS1 effect on this gate (D26-01/D26-02, stock-restore
path + sequence-spec words only): STOCKZIP1 LANDED at recheck with
census verdict BL YES / AP YES / CP NO / CSC NO / HOME_CSC NO under the
`SLOT-ORDER-PROVEN` map (D26-01 per-slot tokens), so slot readiness is
BL/AP file-present + CP/CSC-or-HOME_CSC map-proven-but-files-ABSENT —
carried docs token `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` (RELEASE22 G7 / WEBSTOCK1 §4) is now upgraded to
census-verified ABSENT, and a 4-slot load still lacks CP/CSC files for
the exact package. Heimdall has no AP slot and no evidenced direct
`.lz4` AP route ("You can't send the compressed file to the device" single-line maintainer quote), assignment is not temporal order,
strong-exact-secondary is not Samsung primary. DEVSESS1 specs the session that could close the
gate (D26-02 one-line sequence: bisect first, Measured dump governs,
`F = 4096` `APPLICABLE-4096` next to `parsed_int`) but runs nothing:
spec ≠ measured dump ≠ flash GO, web `67108864` is never a flash input.
Flash STOP pending same-session device print-pit+photo is unchanged by
D26-01/D26-02; no restore/flash step is instructed here.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D26-01..D26-02.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v26 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V26: 4 — order CONFIRMED same as v25 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v26
delta rows are census-absent-snapshot / sequence-spec facts with
boot-cause NONE and device effect none; none supplies device/photo
evidence, so no residual promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v26 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v26 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: census/sequence-spec facts (D26-01..D26-02) prove words/snapshot facts only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v26 row adds margin evidence, no rank change without photo.

## 5. Decision tree v26 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v25 §5 / v24 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH25-AUDIT.md` §5:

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
14 leaves unchanged). D26 rows stock no new asset and reword no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02), per `BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md`:

1. **Preconditions + Download mode (§0).** SM-A715F only, battery ≥50%,
   USB data cable (not charge-only), bootloader already unlocked; if old
   FD10 assert screen still shows, Stage 0 photo first, no power-cycle.
   Phone off → hold Volume Down + Power → blue SM-A715F Download Mode
   screen (alt from recovery only: `adb reboot download`); any other
   screen → STOP. User plugs USB, tells agent "ready". Tool sanity:
   `adb --version` + `heimdall version` must answer (`adb absent expected`: absent adb listing in Download Mode is neither GO nor STOP).
   Sha verify: `sha256sum out/Mu-a71-boot-bisect.img` =
   `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
   (1517568 B) else STOP.
2. **detect + print-pit (same session, before any flash).**
   `heimdall detect` positive only, else STOP; then fresh
   `heimdall print-pit > tmp/phase-flash-pit.txt` (§1, `TEST-GUIDE.md:530`);
   require rc 0, non-empty file with `--- Entry #` lines — else stop,
   report exact output, do not flash, never reuse an old pit file.
3. **pit-parse gate (§2).** `python3 scripts/pit-parse.py
   tmp/phase-flash-pit.txt`; parser rc0 prints `parsed_int` (rc2 =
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
   require rc 0 / `BOOT upload successful`, no blind retry, no reboot
   command (phone reboots itself). Outcome A → pristine, then seclog
   (A1 only); outcome B → boot11 → memmaprev → B1 sequence
   `R08→R11→R09`; FD12 canonical is a separate Stage-3 late candidate,
   not immediate next flash. Each downstream step = fresh session
   §§0-3. Disk reclaim (§3 token) is coordinator-approved words only.
   Stock-restore/rollback words only (D26-01): Odin slot assignment
   BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC is proven as a map, not a
   flash instruction in this sequence; BL/AP file-present (STOCKZIP1
   census: `BL-PRESENT: YES`, `AP-PRESENT: YES`), CP/CSC exact-package
   files verified ABSENT (`CP-PRESENT: NO`, `HOME_CSC-PRESENT: NO`) —
   4-slot load still needs those files; Heimdall `.lz4` AP direct send
   unsupported.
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
   are all STOP — do not flash.

## 7. Harness / seed / logs

- `scripts/test-hangsynth26.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D26 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (STOCKZIP1-LANDED-BL-AP-YES-CP-CSC-HOME_CSC-NO-VERIFIED +
  per-slot BL/AP file-present filenames + `BL-PRESENT: YES` /
  `CP-PRESENT: NO` / `HOME_CSC-PRESENT: NO` census tokens +
  `HOME_CSC`/`CP→CP` slot-readiness tokens, snapshot-or-absent with
  landed-at-recheck fold; DEVSESS1-LANDED-BISECT-FIRST-MEASURED-DUMP-GOVERNS +
  `bisect first` + `Measured dump governs` + `APPLICABLE-4096` + bisect
  sha literal + three command literals), chain token
  `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5 links and the
  rule PASS-only-with-FD12BUILD-sha+desc enforced in code (img-alone ≠
  PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12 FD sha `853c87ce…`
  full + desc 89, DEVICE-GATE quotes (pit-parse `BOOT-SIZE-NOT-FOUND`,
  exit 2, `BOOT_bytes = parsed_int × F`, oversize 1564672 / +30720 /
  fit UNKNOWN, `no PIT dump on host`, `no device photo evidence`,
  `MemoryBaseAddress=`), thresholds `≥ 1488896` / `≥ 1517568` /
  `≥ 1533952` / `≥ 1542144` / `≥ 1564672` in §3, BOOT `67108864`
  size-GO all + flash STOP pending device print-pit+photo tokens,
  obsolete-4 harness set restated (`OBSOLETE-BY-DESIGN`, exact obsolete
  4 `test-guide35.py` / `test-outcome4.py` / `test-specx2.py` /
  `test-guide33.py`, exact fixed 3 `test-guide36.py` /
  `test-guide34.py` / `test-photoform4.py`), residual count + rank
  order (confirm/no-reorder vs v25), tree-leaf count statement
  (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH25-AUDIT.md` §5), §6 DEVSESS1 sequence tokens
  (Download mode, detect, print-pit, pit-parse, bisect-first flash,
  photo intake), reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live
  bounded checks (TEST-GUIDE :527-530 exact lines working + `git show
  HEAD:`, GUIDE41/STOCK-READY L40 + 42-line cap, WEBSTOCK1/RELEASE22/
  FD12BUILD key tokens, DEVSESS1 tokens, STOCKZIP1 + RELEASE23
  snapshot-or-absent prints with HOME_CSC-or-CP token as found). No
  builds, no img hashing, no scans >10 MB.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth26/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth26/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth26-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth26.py`,
`logs/phase-hangsynth26-*.log`. No git ops beyond read-only show, no
builds, no QEMU.
