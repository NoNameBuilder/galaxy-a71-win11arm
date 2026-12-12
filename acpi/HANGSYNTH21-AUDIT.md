# HANGSYNTH21-AUDIT — hang ruled-out registry v21 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth21/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth21-*.log`.
Base: `acpi/HANGSYNTH20-AUDIT.md` PRESENT (27786 B): `READINESS-CHAIN: PASS-L5`,
WEBPIT3 `APPLICABLE-4096` landed at recheck (BOOT `16384 * 4096` = `67108864` B,
512 B candidate `8388608` B rejected, thresholds GO under both, flash STOP
pending same-session device print-pit, web ≠ dump), GUIDE39 fold at
`TEST-GUIDE.md:527-530` (`FACTOR-CONFLICT` no-pick wording), RELEASE18
`PASS: 0 BLOCKED: 7` / `CHANGED: 0`, 29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
DEVICE-GATE blockers PIT dump + photo, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group.
This file is a delta vs v20, not a full registry reprint: no v20/v19
verdict flips on boot-cause; counts carried unchanged.
v21 delta facts: GUIDE40 state (`GUIDE40-AUDIT.md` ABSENT at 02:08:20
snapshot, LANDED at recheck 02:09:57 (3864 B); living
`TEST-GUIDE.md:527-530` carries the WEBPIT3 fold verified live this lane,
gate STOP unchanged), WEBPIT3 `APPLICABLE-4096` now sourced in DEVICE-GATE as BOOT
size `67108864` B (`16384×4096`, type8 UFS) — thresholds all size-GO,
flash STOP pending same-session device print-pit regardless (web ≠ dump),
RELEASE19 landed (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`); boot-cause effect
NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V21: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:08:20+02:00 this lane
(`logs/phase-hangsynth21-snapshot.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH20 itself. At the 02:08:20 snapshot
`GUIDE40-AUDIT.md` was ABSENT (`tmp/phase-guide40` ABSENT = lane cleaned),
while the living guide fold it produces was already live in
`TEST-GUIDE.md:527-530` (verified live this lane, §1, §3); by recheck
02:09:57 GUIDE40 had LANDED (3864 B) and is folded §1 D21-01 as
snapshot-or-absent (absent at snapshot, landed at recheck). A sibling
landing after 02:09:57 is a successor-lane recheck, not folded here.
`RELEASE19-AUDIT.md` was PRESENT (31576 B, `tmp/phase-release19`
ABSENT = lane cleaned). Live checks bounded forms only: `lexists`/names
+ named stat sizes + `statvfs` DF, no img hash/content read, no scan
>10 MB. Snapshot DF_FREE_BYTES 8895045632 (this lane), still above gate
7441920000; carried reclaim token above is the v20 sourced line.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH20-AUDIT.md` | PRESENT (27786 B) at snapshot: `READINESS-CHAIN: PASS-L5`, D20-02 WEBPIT3 `APPLICABLE-4096` landed at recheck (BOOT `16384 * 4096` = `67108864` B, 512 B candidate `8388608` B, thresholds GO under both, gate STOP pending same-session print-pit, web ≠ dump), D20-01 GUIDE39 `FACTOR-CONFLICT` fold at `TEST-GUIDE.md:527-530` (no-pick wording), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; blockers PIT dump absent + photo absent |
| `GUIDE40-AUDIT.md` (sibling, root) | ABSENT at 02:08:20 snapshot (`tmp/phase-guide40` ABSENT = lane cleaned), PRESENT at 02:09:57 recheck (3864 B): LANDED, folded §1 D21-01 — `TEST-GUIDE.md:527-530` WEBPIT3 applicable-4096 insert verified live this lane (§1, §3) |
| `WEBPIT3-AUDIT.md` (sibling, root) | PRESENT (12531 B) at snapshot: verdict `APPLICABLE-4096` quoted §3; BOOT = `16384 * 4096` = `67108864` B (type8 UFS: S1 BOOT DeviceType `8`, SM-A715F `UFS 2.1`; 512 B lk3rd Exynos candidate rejected, 8388608 B), thresholds GO under both regardless, flash gate still STOP pending on-device dump |
| `RELEASE19-AUDIT.md` (sibling, root) | PRESENT (31576 B) at snapshot (`tmp/phase-release19` ABSENT = lane cleaned): LANDED, folded §1 D21-03 — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`; its snapshot-era `TEST-GUIDE.md:528` no-pick `FACTOR-CONFLICT` wording predates the GUIDE40 fold and does not supersede D21-01 |

## 1. Delta table vs v20

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v20; v21 delta rows are sibling-landed/absent rows
and add no v20 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
GUIDE40 effect is a living-guide fold of the already-folded WEBPIT3
applicability with the DEVICE-GATE rule unchanged (D21-01); WEBPIT3
DEVICE-GATE effect sources BOOT size `67108864` B on web evidence only
with gate STOP regardless (D21-02); RELEASE19 effect is gate-state only
(D21-03); residuals/tree NO-CHANGE on every row; harness/device effect
per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D21-01 | GUIDE40 state (WEBPIT3 applicable-4096 in TEST-GUIDE) | GUIDE39-LANDED-TESTGUIDE527-530-GATE-STOP-UNCHANGED (v20 D20-01; `FACTOR-CONFLICT` no-pick wording at `TEST-GUIDE.md:527-530`) | GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED | `GUIDE40-AUDIT.md` ABSENT at 02:08:20 snapshot, PRESENT at 02:09:57 recheck (3864 B, `tmp/phase-guide40` ABSENT = lane cleaned, snapshot-or-absent): living-guide fold verified live this lane — `TEST-GUIDE.md:527` "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).", `:528` "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.", `:529` "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.", `:530` "Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump."; arithmetic 16384×4096=67108864 B sourced (type8 UFS), rejected 8388608 B noted, thresholds all size-GO (1488896/1517568/1533952/1542144/1564672 already-listed values, no new thresholds); boot-cause NONE; harness effect: GUIDE40-state tokens asserted live here (`67108864` token, `APPLICABLE-4096` token, TEST-GUIDE :527-530 exact lines), no GUIDE40 harness edited by this row; device-gate effect: none on gate rule — guide now carries the sourced BOOT size + STOP words, gate still STOP pending same-session print-pit + pit-parse rc0 + stated `F`, web ≠ on-device dump; device effect: none |
| D21-02 | WEBPIT3 applicable-4096 sourced in DEVICE-GATE (BOOT size) | WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS (v20 D20-02; verdict folded, both candidates carried in §3) | WEBPIT3-DEVICE-GATE-BOOT-67108864-SOURCED-SIZEGO-STOP-PENDING-DUMP | `WEBPIT3-AUDIT.md` PRESENT (12531 B): verdict quoted verbatim — "`APPLICABLE-4096`: the 4096B rule's stated condition (PIT Device Type `8`) is met by this exact BOOT entry and by the SM-A715F's sourced UFS storage, while the 512B Samsung header's condition for SM7150 is nowhere established (Exynos-derived tree, see §2). BOOT = `16384 * 4096` = `67108864` B. Thresholds are GO under both candidates regardless (min candidate 8388608 > 1564672); the flash gate still stays STOP pending an on-device dump (§5)." Basis: samloader-rs `8 => Self::UFS` / `DeviceType::UFS => 4096`, SM-A715F `UFS 2.1`, S1 BOOT entry `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)` Device Type `8` (every one of 74 entries type `8`); 512 B lk3rd header is Exynos-derived, condition for SM7150 nowhere established, rejected candidate 8388608 B; margins vs 1564672: 6823936 (512 B) / 65544192 (4096 B), thresholds all size-GO (sourced 67108864 B and rejected 8388608 B both clear every threshold). Gate rule unchanged: web ≠ on-device dump — even sourced size on a web PIT (firmware meta, no Samsung provenance hash) is not flash-GO; DEVICE-GATE stays STOP pending same-session device print-pit rc0 + pit-parse rc0 + stated `F` regardless (§3, `TEST-GUIDE.md:530`); if any raw field differs from web S1 entry the §5 arithmetic is void; boot-cause NONE; harness effect: landed verdict/arithmetic tokens + TEST-GUIDE :529 sourced-size line asserted live, no WEBPIT3 harness folded by this row; device-gate effect: none on gate rule — BOOT size now sourced `67108864` B (16384×4096) in §3, thresholds all size-GO, flash STOP pending same-session device print-pit unchanged; device effect: none |
| D21-03 | RELEASE19 landed (release-gate state) | — (no RELEASE19 in v20; RELEASE18 `PASS: 0 BLOCKED: 7` carried at v20 D20-03) | RELEASE19-LANDED-PASS0-BLOCKED7-CHANGED0 | `RELEASE19-AUDIT.md` PRESENT (31576 B, `tmp/phase-release19` ABSENT = lane cleaned): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`; its 02:06:43 snapshot had `TEST-GUIDE.md:528` still no-pick `FACTOR-CONFLICT` (WEBPIT3 not folded into guide then) — snapshot-or-absent there, superseded here by live GUIDE40 fold D21-01, and its WEBPIT3 fold is wording only, not re-counted; G3 still blocked pending landed device PIT dump (spec/web ≠ dump, live dump 389 B junk / 0 BOOT / pit-parse rc2 there); boot-cause NONE; harness effect: gate-count tokens asserted live, no RELEASE19 harness folded by this row; device-gate effect: none — G3 still blocked pending device PIT dump evidence, §3 blockers unchanged; device effect: none |

Notes: v20 folded WEBPIT3 at recheck (`APPLICABLE-4096`, both candidates
size-GO, gate STOP) and GUIDE39 put the `FACTOR-CONFLICT` no-pick
arithmetic into the living guide. v21 folds the GUIDE40 state: the
living `TEST-GUIDE.md:527-530` now carries the sourced BOOT size
`67108864` B (`16384×4096`, type8 UFS) with the 512 B candidate noted
rejected — thresholds all size-GO under the sourced size, and still
size-GO under the rejected candidate. That fold moves no threshold and
unlocks no flash: STOP pending same-session device print-pit unchanged,
web ≠ on-device dump. WEBPIT3 in DEVICE-GATE sources the BOOT size on
web evidence only (Device Type `8` met twice over: S1 entry + SM-A715F
UFS storage); S-LK 512B Exynos context nowhere established for SM7150.
RELEASE19 landed as a state row only: `PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, chain in release form `PRESENT-L1-L5` — no gate flips.
A GUIDE40 audit landing after 02:09:57 is a successor-lane recheck.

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

Notes: Obsolete-4 set restated verbatim for v21 health sweeps (carried
from v20 §1a, no change): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` — expect FAIL-by-design (rc1 by design, no
edit), `OBSOLETE-BY-DESIGN`. GUIDE40/WEBPIT3/RELEASE19
rows (D21-01..D21-03) are §3 gate/guide facts only: §3 blockers unchanged.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v20 (`READINESS-CHAIN: PASS-L5`, v20 §2) and remains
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

Chain state: was `READINESS-CHAIN: PASS-L5` (v20), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D21 rows are guide/absent facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v20 + landed GUIDE40 fold
(D21-01); this lane flashes nothing. PASS-L5 (§2) is build readiness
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

GUIDE40 effect on this gate (D21-01): `TEST-GUIDE.md:527-530` now states
verbatim — "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT
`16384` blocks (wrong-device SM-A716 excluded)." / "`APPLICABLE-4096`
(type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1
BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864 (16384×4096=67108864
B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not
applicable." / "Flash gate STOP pending same-session device print-pit:
`heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated
F; web PIT is not a device dump." No new thresholds; gate rule unchanged.
Boot-cause NONE; thresholds all size-GO.

WEBPIT3 effect on this gate (D21-02): applicability verdict quoted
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
rejected candidate; margins vs 1564672 are 6823936 / 65544192. DEVICE-GATE
BOOT size now sourced: `67108864` B = `16384×4096` (type8 UFS sourced;
`BOOT_bytes=67108864`), thresholds all size-GO.
Gate STOP pending same-session print-pit regardless — even a sourced
factor applied to a web PIT (firmware meta, no Samsung provenance hash)
is not a device dump, size-GO only, not flash-GO, web ≠ on-device dump;
GO needs fresh same-session `heimdall print-pit > tmp/phase-flash-pit.txt`
rc0 + pit-parse rc0 + stated `F`, and if any raw field differs from the
web S1 entry the arithmetic is void.
Flash STOP pending same-session device print-pit unchanged.
§3 thresholds and blockers unchanged.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D21-01..D21-03.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v21 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V21: 4 — order CONFIRMED same as v20 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v21
delta rows are guide/absent facts with boot-cause NONE and device
effect none; none supplies device/photo evidence, so no residual
promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v21 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v21 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: guide/absent facts (D21-01..D21-03) prove gate/doc facts only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v21 row adds margin evidence, no rank change without photo.

## 5. Decision tree v21 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v20 §5 / v19 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH20-AUDIT.md` §5:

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
14 leaves unchanged). D21 rows stock no new asset and reword no leaf;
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
   GUIDE40/WEBPIT3 sourced web arithmetic only: BOOT `67108864` B
   (`16384×4096`, `APPLICABLE-4096`, type8 UFS sourced) — thresholds all
   size-GO; rejected 512 B candidate 8388608 B also size-GO, noted
   rejected. Closes nothing for flash: gate still STOP pending
   same-session device print-pit regardless, web ≠ on-device dump.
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

- `scripts/test-hangsynth21.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (3) + sequential D21 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED
  + `TEST-GUIDE.md:527-530` lines asserted live + `67108864` token +
  `APPLICABLE-4096` token + `16384` + rejected `8388608` + flash-STOP
  print-pit token; WEBPIT3-DEVICE-GATE-BOOT-67108864-SOURCED-SIZEGO-STOP-PENDING-DUMP
  + verbatim `APPLICABLE-4096` verdict quote + Device Type `8` / `UFS 2.1`
  / 103435 entry tokens + BOOT size sourced `67108864` B (`16384×4096`)
  + thresholds all size-GO + flash STOP pending same-session device
  print-pit unchanged tokens; RELEASE19-LANDED-PASS0-BLOCKED7-CHANGED0
  + `PASS: 0 BLOCKED: 7` / `BLOCKER-REFINED: 2` tokens), chain token
  `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5 links and the
  rule PASS-only-with-FD12BUILD-sha+desc enforced in code (img-alone ≠
  PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12 FD sha `853c87ce…`
  full + desc 89, DEVICE-GATE quotes (pit-parse `BOOT-SIZE-NOT-FOUND`,
  exit 2, `BOOT_bytes = parsed_int × F`, oversize 1564672 / +30720 /
  fit UNKNOWN, `no PIT dump on host`, `no device photo evidence`,
  `MemoryBaseAddress=`), thresholds `≥ 1488896` / `≥ 1517568` /
  `≥ 1533952` / `≥ 1542144` / `≥ 1564672` in §3, obsolete-4 harness set
  restated (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact fixed
  3 `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`),
  residual count + rank order (confirm/no-reorder vs v20), tree-leaf
  count statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines
  verbatim vs `acpi/HANGSYNTH20-AUDIT.md` §5), §6 sequence tokens
  (Download mode, print-pit, pit-parse, flash order, photo intake),
  reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks
  (TEST-GUIDE :527-530 exact lines, GUIDE40 snapshot-or-absent state,
  WEBPIT3/RELEASE19/FD12BUILD key tokens). No builds, no img hashing,
  no scans >10 MB.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth21/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth21/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth21-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth21.py`,
`logs/phase-hangsynth21-*.log`. No git ops, no builds, no QEMU.
