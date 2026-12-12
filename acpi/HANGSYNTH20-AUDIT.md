# HANGSYNTH20-AUDIT — hang ruled-out registry v20 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth20/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth20-*.log`.
Base: `acpi/HANGSYNTH19-AUDIT.md` PRESENT (42870 B): `READINESS-CHAIN: PASS-L5`,
WEBPIT2 `FACTOR-CONFLICT` both factors size-GO (512 B → 8388608 B,
4096 B → 67108864 B vs every threshold incl. 1564672), STOP pending
device dump `F`, 29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
DEVICE-GATE blockers PIT dump + photo, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group.
This file is a delta vs v19, not a full registry reprint: no v19/v18
verdict flips on boot-cause; counts carried unchanged.
v20 delta facts: GUIDE39 landed in `TEST-GUIDE.md:527-530` (WEBPIT2
factor-conflict arithmetic folded into the living guide, gate STOP
unchanged), WEBPIT3 landed at recheck (`APPLICABLE-4096` verdict quoted,
gate STOP regardless), RELEASE18 landed at recheck2 (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`); boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V20: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:04:09+0200 this lane
(`logs/phase-hangsynth20-snapshot.log`), recheck 2026-12-12T02:04:55+0200
(`logs/phase-hangsynth20-recheck.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH19 itself. At the 02:04:09 snapshot
`WEBPIT3-AUDIT.md` and `RELEASE18-AUDIT.md` were ABSENT (both scratch
dirs PRESENT = in-flight); by the 02:04:55 recheck WEBPIT3 had LANDED
(12531 B) and RELEASE18 was still ABSENT; by recheck2 02:05:58
RELEASE18 had LANDED (26890 B, scratch ABSENT). Landed-at-recheck
audits below are folded and quoted verbatim; a sibling landing after
02:05:58 is a successor-lane recheck, not folded here. Live checks bounded forms
only: `lexists`/names + named stat sizes + `statvfs` DF, no img
hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH19-AUDIT.md` | PRESENT (42870 B) at snapshot: `READINESS-CHAIN: PASS-L5`, D19-01 WEBPIT2 `FACTOR-CONFLICT` both size-GO (8388608 / 67108864, token `16384` blocks), gate STOP pending same-session device print-pit with stated `F` (web ≠ on-device dump), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; blockers PIT dump absent + photo absent |
| `GUIDE39-AUDIT.md` (sibling, root) | PRESENT (3703 B) at snapshot (`tmp/phase-guide39` ABSENT = lane cleaned): LANDED, folded §1 D20-01 — `TEST-GUIDE.md:527-530` 4-line WEBPIT1/WEBPIT2 insert verified live this lane (§1, §3) |
| `WEBPIT3-AUDIT.md` (sibling, root) | ABSENT at 02:04:09 snapshot (`tmp/phase-webpit3` PRESENT = in-flight), PRESENT at 02:04:55 recheck (12531 B): LANDED, folded §1 D20-02 — verdict `APPLICABLE-4096` quoted §3; BOOT = `16384 * 4096` = `67108864` B (512 B candidate rejected, 8388608 B), thresholds GO under both regardless, flash gate still STOP pending on-device dump |
| `RELEASE18-AUDIT.md` (sibling, root) | ABSENT at 02:04:09 snapshot and 02:04:55 recheck (`tmp/phase-release18` PRESENT = in-flight), PRESENT at 02:05:58 recheck2 (26890 B, `tmp/phase-release18` ABSENT = lane cleaned): LANDED, folded §1 D20-03 — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`; its snapshot-era WEBPIT3/GUIDE39 tokens predate WEBPIT3 landing and do not supersede D20-01/D20-02 |

## 1. Delta table vs v19

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v19; v20 delta rows are sibling-landed/absent rows
and add no v19 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
GUIDE39 effect is a living-guide fold of the already-folded WEBPIT2
arithmetic with the DEVICE-GATE rule unchanged (D20-01); WEBPIT3 effect
is an applicability verdict on web evidence only with gate STOP
regardless (D20-02); RELEASE18 effect is gate-state only (D20-03);
residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D20-01 | GUIDE39 landed (WEBPIT2 arithmetic in TEST-GUIDE) | — (no GUIDE39 fold in v19; WEBPIT2 FACTOR-CONFLICT folded at v19 D19-01, TEST-GUIDE gate lines pre-fold) | GUIDE39-LANDED-TESTGUIDE527-530-GATE-STOP-UNCHANGED | `GUIDE39-AUDIT.md` PRESENT (3703 B), `tmp/phase-guide39` ABSENT: inserted 4 lines at `TEST-GUIDE.md:527-530` verified live this lane — `:527` "Web PIT (WEBPIT1/WEBPIT2): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).", `:528` "`FACTOR-CONFLICT` (no pick): 16384×512=8388608 B vs 16384×4096=67108864 B — 512 B Samsung S-LK pit_format.h vs 4096 B DeviceType8 samloader-rs; heimdall/samsung docs state no factor.", `:529` "All listed thresholds (1488896/1517568/1533952/1542144/1564672) size-GO under BOTH factors — size-GO only, not flash-GO.", `:530` "Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump."; arithmetic 16384×512=8388608 and 16384×4096=67108864, both size-GO at every threshold, no pick, no new thresholds (already-listed values restated only, GUIDE39-AUDIT §Anchor); boot-cause NONE; harness effect: GUIDE39 tokens asserted live here (`8388608` token, `PASS-L5` token in header), no GUIDE39 harness edited by this row; device-gate effect: none on gate rule — guide now carries the STOP words, gate still STOP pending same-session print-pit + pit-parse rc0 + stated `F`, web ≠ on-device dump; device effect: none |
| D20-02 | WEBPIT3 landed at recheck (DEVICE-GATE oversize applicability) | WEBPIT2-LANDED-FACTOR-CONFLICT-GATE-UNCHANGED (v19 D19-01) | WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS | `WEBPIT3-AUDIT.md` PRESENT at 02:04:55 recheck (12531 B; ABSENT at 02:04:09 snapshot): verdict quoted verbatim — "`APPLICABLE-4096`: the 4096B rule's stated condition (PIT Device Type `8`) is met by this exact BOOT entry and by the SM-A715F's sourced UFS storage, while the 512B Samsung header's condition for SM7150 is nowhere established (Exynos-derived tree, see §2). BOOT = `16384 * 4096` = `67108864` B. Thresholds are GO under both candidates regardless (min candidate 8388608 > 1564672); the flash gate still stays STOP pending an on-device dump (§5)." Basis: samloader-rs `8 => Self::UFS` / `DeviceType::UFS => 4096`, SM-A715F `UFS 2.1`, S1 BOOT entry `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)` Device Type `8` (every one of 74 entries type `8`); 512 B lk3rd header is Exynos-derived, condition for SM7150 nowhere established, rejected candidate 8388608 B; margins vs 1564672: 6823936 (512 B) / 65544192 (4096 B), thresholds GO under both regardless. Gate rule unchanged: web ≠ on-device dump — even resolved factor on a web PIT (firmware meta, no Samsung provenance hash) is not flash-GO; DEVICE-GATE stays STOP pending same-session print-pit rc0 + pit-parse rc0 + stated `F` regardless (§3, `TEST-GUIDE.md:530`); if any raw field differs from web S1 entry the §5 arithmetic is void; boot-cause NONE; harness effect: landed verdict/arithmetic tokens asserted live, no WEBPIT3 harness folded by this row; device-gate effect: none on gate rule — oversize FACTOR-CONFLICT refines to applicable-4096 on web evidence only, §3 thresholds/blockers unchanged; device effect: none |
| D20-03 | RELEASE18 landed at recheck2 (release-gate state) | — (no RELEASE18 in v19; RELEASE16 `PASS: 0 BLOCKED: 7` carried at v19 D19-02) | RELEASE18-LANDED-PASS0-BLOCKED7-CHANGED0 | `RELEASE18-AUDIT.md` PRESENT at 02:05:58 recheck2 (26890 B, `tmp/phase-release18` ABSENT; ABSENT at 02:04:09 snapshot and 02:04:55 recheck): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`; its 02:03:31 snapshot had WEBPIT3 ABSENT — snapshot-or-absent there, superseded here by recheck WEBPIT3 landing D20-02, and its GUIDE39 fold is wording only, not re-counted; G3 still blocked pending landed device PIT dump (spec/web ≠ dump, live dump 389 B junk / 0 BOOT / pit-parse rc2 there); boot-cause NONE; harness effect: gate-count tokens asserted live, no RELEASE18 harness folded by this row; device-gate effect: none — G3 still blocked pending device PIT dump evidence, §3 blockers unchanged; device effect: none |

Notes: v19 folded WEBPIT2 at recheck (`FACTOR-CONFLICT`, both factors
size-GO, gate STOP); v20 folds GUIDE39, which puts that same arithmetic
into the living `TEST-GUIDE.md:527-530` with the STOP sentence verbatim.
That fold moves no threshold and unlocks no flash: size-GO only, not
flash-GO, web PIT is not a device dump. WEBPIT3 landed at recheck and
resolves the web factor applicability (`APPLICABLE-4096`, Device Type
`8` met twice over) — that refines the web arithmetic only and moves
no gate: STOP pending same-session print-pit regardless. RELEASE18
landed at recheck2 as a state row only: `PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, chain in release form `PRESENT-L1-L5` — no gate flips.
A landing after 02:05:58 is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4) — health sweeps must expect FAIL-by-design for
these 4 (OBSOLETE-BY-DESIGN, FAIL-by-design, no edit, rc1 by design):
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

Notes: Obsolete-4 set restated verbatim for v20 health sweeps (carried
from v19 §1a, no change): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` — expect FAIL-by-design (rc1 by design, no
edit), `OBSOLETE-BY-DESIGN`. GUIDE39/WEBPIT3/RELEASE18
rows (D20-01..D20-03) are §3 gate/guide facts only: §3 blockers unchanged.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v19 (`READINESS-CHAIN: PASS-L5`, v19 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v19), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D20 rows are guide/absent facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v19 + landed GUIDE39 fold
(D20-01); this lane flashes nothing. PASS-L5 (§2) is build readiness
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

Thresholds carried unchanged (one line each): pristine
`BOOT_bytes ≥ 1488896`; bisect `BOOT_bytes ≥ 1517568` (smallest first-flash candidate, Stage 1); boot10-context `BOOT_bytes ≥ 1533952`;
seclog `BOOT_bytes ≥ 1542144`; 1564672-group (boot12-fd12/r08rev/r11rev/
r09rev) `BOOT_bytes ≥ 1564672` else STOP (`PIT-BOOT-OVERSIZE`). Order is
protocol order, not pure size order. 1564672 B candidates are oversize
vs the 1533952 boot10 token by +30720 B, fit UNKNOWN until same-session
pit-parse.

GUIDE39 effect on this gate (D20-01): `TEST-GUIDE.md:527-530` now states
verbatim — "Web PIT (WEBPIT1/WEBPIT2): exact-device SM-A715F BOOT
`16384` blocks (wrong-device SM-A716 excluded)." / "`FACTOR-CONFLICT`
(no pick): 16384×512=8388608 B vs 16384×4096=67108864 B — 512 B Samsung
S-LK pit_format.h vs 4096 B DeviceType8 samloader-rs; heimdall/samsung
docs state no factor." / "All listed thresholds
(1488896/1517568/1533952/1542144/1564672) size-GO under BOTH factors —
size-GO only, not flash-GO." / "Flash gate STOP pending same-session
device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` +
pit-parse rc0 + stated F; web PIT is not a device dump." No new
thresholds; gate rule unchanged.

WEBPIT3 effect on this gate (D20-02): applicability verdict quoted
verbatim — "`APPLICABLE-4096`: the 4096B rule's stated condition (PIT
Device Type `8`) is met by this exact BOOT entry and by the SM-A715F's
sourced UFS storage, while the 512B Samsung header's condition for
SM7150 is nowhere established (Exynos-derived tree, see §2). BOOT =
`16384 * 4096` = `67108864` B. Thresholds are GO under both candidates
regardless (min candidate 8388608 > 1564672); the flash gate still
stays STOP pending an on-device dump (§5)." Evidence: samloader-rs
`8 => Self::UFS`, `DeviceType::UFS => 4096`; SM-A715F storage `UFS 2.1`;
S1 BOOT entry `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`; 512 B header
(`PIT assumes that a unit size of block is 512 bytes`) is Exynos
850/990-derived, applicability to SM7150 nowhere established, 8388608 B
rejected candidate; margins vs 1564672 are 6823936 / 65544192. Gate
STOP pending same-session print-pit regardless — even a resolved factor
applied to a web PIT (firmware meta, no Samsung provenance hash) is not
a device dump, size-GO only, not flash-GO, web ≠ on-device dump; GO needs
fresh same-session `heimdall print-pit > tmp/phase-flash-pit.txt` rc0 +
pit-parse rc0 + stated `F`, and if any raw field differs from the web
S1 entry the arithmetic is void. §3 thresholds and blockers unchanged.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D20-01..D20-03.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v20 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V20: 4 — order CONFIRMED same as v19 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v20
delta rows are guide/absent facts with boot-cause NONE and device
effect none; none supplies device/photo evidence, so no residual
promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v20 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v20 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: guide/absent facts (D20-01..D20-03) prove gate/doc facts only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v20 row adds margin evidence, no rank change without photo.

## 5. Decision tree v20 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v19 §5 / v18 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH19-AUDIT.md` §5:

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
14 leaves unchanged). D20 rows stock no new asset and reword no leaf;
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
   GUIDE39 web arithmetic only: 8388608 / 67108864 both size-GO, no pick;
   WEBPIT3 `APPLICABLE-4096` resolves web factor only (67108864 B) —
   closes nothing for flash, gate still STOP pending same-session
   print-pit regardless, web ≠ on-device dump.
4. **Flash candidate order (one flash at a time, stop + report between
   stages; protocol order, not pure size — §3).** Stage 1 bisect first
   → outcome A: pristine, then seclog; outcome B: boot11 → memmaprev →
   B1 sequence `R08→R11→R09`; FD12 canonical is a separate Stage-3 late
   candidate, not immediate next flash. Each flash: sha/size verify,
   battery ≥50%, rc 0 required, no blind retry. Next candidate = fresh
   session. Disk reclaim (§3 token) is coordinator-approved words only.
5. **Photo intake.** Whole screen top-to-bottom as soon as it freezes,
   transcribe hex-verbatim last-first, one `PHOTO-INTAKE.md` form per
   flash+boot: §1 record, §2 transcription (`MemoryBaseAddress=` yes/no,
   `Exception at` 1-line SEC vs ~47-line DXE), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth20.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (3) + sequential D20 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (GUIDE39-LANDED-TESTGUIDE527-530-GATE-STOP-UNCHANGED
  + `TEST-GUIDE.md:527-530` lines asserted live + `8388608` token +
  `67108864` + `16384` + `size-GO under BOTH factors` + flash-STOP
  print-pit token; WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS +
  verbatim `APPLICABLE-4096` verdict quote + Device Type `8` / `UFS 2.1`
  / 103435 entry tokens + gate-STOP-regardless tokens;
  RELEASE18-LANDED-PASS0-BLOCKED7-CHANGED0 + `PASS: 0 BLOCKED: 7` /
  `BLOCKER-REFINED: 0` tokens), chain token `READINESS-CHAIN: PASS-L5`
  + `PASS-L5` token with L1..L5 links and the rule PASS-only-with-
  FD12BUILD-sha+desc enforced in code (img-alone ≠ PASS, RELEASE11
  PRESENT-UNVERIFIED token), FD12 FD sha `853c87ce…` full + desc 89,
  DEVICE-GATE quotes (pit-parse `BOOT-SIZE-NOT-FOUND`, exit 2,
  `BOOT_bytes = parsed_int × F`, oversize 1564672 / +30720 / fit UNKNOWN,
  `no PIT dump on host`, `no device photo evidence`,
  `MemoryBaseAddress=`), thresholds `≥ 1488896` / `≥ 1517568` /
  `≥ 1533952` / `≥ 1542144` / `≥ 1564672` in §3, obsolete-4 harness set
  restated (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact fixed
  3 `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`),
  residual count + rank order (confirm/no-reorder vs v19), tree-leaf
  count statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines
  verbatim vs `acpi/HANGSYNTH19-AUDIT.md` §5), §6 sequence tokens
  (Download mode, print-pit, pit-parse, flash order, photo intake),
  reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks
  (TEST-GUIDE :527-530 exact lines, GUIDE39/WEBPIT2/WEBPIT3/RELEASE18
  key tokens, FD12BUILD sha+desc in landed audit). No builds, no img
  hashing, no scans >10 MB.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth20/`, flips
  token `8388608` → `8388609` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth20/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth20-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth20.py`,
`logs/phase-hangsynth20-*.log`. No git ops, no builds, no QEMU.
