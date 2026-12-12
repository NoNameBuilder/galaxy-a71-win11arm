# HANGSYNTH14-AUDIT — hang ruled-out registry v14 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth14/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth14-*.log`.
Base: `acpi/HANGSYNTH13-AUDIT.md` PRESENT (chain PASS-L5, D13-01..D13-03,
29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
FD12BUILD PASS closed L5, GUIDE36 r09rev fold-in applied,
FD12 present wording not yet in living docs at its snapshot).
This file is a delta vs v13, not a full registry reprint: no v13/v12/v11
verdict flips on boot-cause; counts carried unchanged.
v14 delta facts are sibling snapshot-or-absent facts (GUIDE37, RELEASE12):
boot-cause effect NONE on every row; device effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V14: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T01:43:13+02:00 this lane
(`logs/phase-hangsynth14-snapshot.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH13 itself. A file ABSENT at snapshot
is state-only below: no verdict from that lane is folded unless the audit
landed and is quoted. A sibling landing after this snapshot timestamp is
a successor-lane recheck, not folded here. Live checks bounded forms
only: `lexists`/names + named stat sizes + `statvfs` DF, no img
hash/content read, no scan >10 MB this lane.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH13-AUDIT.md` | PRESENT — `READINESS-CHAIN: PASS-L5`, D13-01 FD12BUILD-PASS-L5-CLOSED, D13-02 GUIDE36-FOLDIN-APPLIED, D13-03 DISK-GATE-PASS-SOURCED; boot-cause NONE on every D13 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; FD12 present wording not yet in living docs at its snapshot (v13 §5) |
| `GUIDE37-AUDIT.md` (sibling, root) | ABSENT at 01:43:13 snapshot (`tmp/phase-guide37` PRESENT IN-FLIGHT, BISECT 37274 B vs 36856 B precheck token), PRESENT at 01:44:57 recheck (7026 B, mtime 01:44:07, tmp absent — lane finished; snapshot log recheck appended): FD12BUILD PASS tokens folded into living docs, rows T (TEST-GUIDE:645) / B (BISECT:26 `3-FD12`) / O (OUTCOME:107 R27, `DECISION-ROWS: 27`) APPLIED, DRIFT-SKIP: none — folded here on the landed audit's quoted tokens (D14-01) |
| `RELEASE12-AUDIT.md` (sibling, root) | ABSENT at 01:43:13 snapshot (no audit/tmp/logs), PRESENT at 01:44:57 recheck (22431 B — lane finished): `PASS: 0 BLOCKED: 7`, `CHANGED: 0` `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`, G3 still blocked — remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (D14-02) |
| `FD12BUILD-AUDIT.md` (sibling, root) | PRESENT — BUILD PASS rc0 MODE-A full canonical stack: FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods (desc 89), Heap parsed exact-name 1 / raw 2 / Upper 0, WLAN 1, 207 memmap-fwregions APPLY applied (R09-applied), packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, STOP-v2 scan S1/S2/S3 all absent; oversize +30720 B vs 1533952; not flash evidence, no device evidence |
| `RELEASE11-AUDIT.md` (sibling, root) | PRESENT — chain `READINESS-CHAIN: BLOCKED-L5` at its 2026-12-12T01:39:59+02:00 inventory, `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE10, G3 verdict `EVIDENCE-FORM-UNPRODUCIBLE-HERE` with blocker refined to `CHAIN-L5-FD12=PRESENT-UNVERIFIED` (img PRESENT stat 1564672 B, `FD12BUILD-AUDIT.md` ABSENT at its inventory/end — img-alone ≠ PASS there, correctly); FD12BUILD landed mid-lane after its inventory, its PASS tokens quoted at v13, its own L5 token unchanged there |
| `PIT-AUDIT.md` (sibling, root) | PRESENT — BOOT capacity NEGATIVE-absent (no PIT dump on host): boot9/boot10 token 1533952 B / 2996 blocks, requirement BOOT blocks ×512 ≥ 1533952, margin formula `margin = BOOT_bytes − 1533952`, BOOT block count UNKNOWN (§5 PIT gate) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot12-fd12.img`, `out/Mu-a71-boot10.img` | PRESENT by name + stat size this lane (names/sizes only, no own hash): r08rev/r11rev/r09rev/boot12-fd12 1564672 B each, boot10 1533952 B; identities per quoted audits (`FD12BUILD-AUDIT.md`, `R09FD4-AUDIT.md` via v13 §0/§2), not re-hashed here |
| `BISECT-PROTOCOL.md`, `PHOTO-INTAKE.md` (sibling, root) | PRESENT — living docs read this lane (§3/§6 quotes sourced to them directly): BISECT Artifacts rows 2-B1a r08rev / 2-B1b r11rev / 2-B1c r09rev + 3-FD12 candidate row present at snapshot; PHOTO-INTAKE §§1–5 form fields present (48 lines) |

## 1. Delta table vs v13

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v13; v14 delta rows are status rows and add no
v13 registry row, so carried counts above do not change. Every row
states boot-cause effect explicitly: NONE on every row (snapshot/doc/
release-state facts, not hang-cause evidence); residuals/tree
NO-CHANGE on every row; device effect per row below (§3, §6).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D14-01 | GUIDE37 FD12 doc fold-in | GUIDE37-AUDIT.md ABSENT at v13 snapshot (FD12 present wording not yet in living docs, v13 §5) | GUIDE37-FOLDIN-APPLIED | `GUIDE37-AUDIT.md` ABSENT at 2026-12-12T01:43:13+02:00 snapshot (IN-FLIGHT, `tmp/phase-guide37` present, BISECT 37274 B vs 36856 B precheck token), PRESENT at 01:44:57 recheck (7026 B, tmp absent): rows T/B/O APPLIED — TEST-GUIDE:645 fd12 row (1564672 B oversize, `853c87ce…` embedded only, 89 desc, pit-parse gate note), BISECT:26 `3-FD12` row (§3b quote), OUTCOME:107 R27 + `DECISION-ROWS: 27` (26→27 numbering maintenance only), DRIFT-SKIP: none, postcheck rc0; boot-cause NONE; device effect: none (doc layer only, no flash/photo/device evidence) — FD12 wording now executed in living docs, no hang-cause claim |
| D14-02 | RELEASE12 G3 verdict | RELEASE12-AUDIT.md ABSENT at v13 snapshot; carried G3 EVIDENCE-FORM-UNPRODUCIBLE-HERE / L5 PRESENT-UNVERIFIED from RELEASE11 (v13 §0) | RELEASE12-G3-STILL-BLOCKED-REFINED | `RELEASE12-AUDIT.md` ABSENT at 01:43:13 snapshot, PRESENT at 01:44:57 recheck (22431 B): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-STATE-CHANGED: 1` (`CHAIN-L5=PASS-BUILD` on FD12BUILD tokens FD `853c87ce…bb9dd7` desc 89); G3 verdict UNCHANGED blocked (`EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` count carried) with remaining exact tokens `G2-NOT-LANDED` (RELEASE3 `with G2 landed` clause unmet, FD embedded-only) + `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952) — FD12BUILD PASS satisfies the L5 build-evidence link only, not G3 PASS; boot-cause NONE; device effect: none (report only, no flash/photo/device evidence) |

Notes: both siblings landed mid-lane after the 01:43:13 snapshot and were
folded only at the 01:44:57 recheck on their landed audits' quoted
tokens (snapshot-or-absent doctrine, RELEASE11/GUIDE36 precedent: the
01:43:13 ABSENT state is recorded §0/D14 rows, the landed verdicts are
the recheck state). D14-02 keeps the two chains distinct: RELEASE12's
`READINESS-CHAIN: PRESENT-L1-L5` is its release-form token, this
registry's carried token remains `READINESS-CHAIN: PASS-L5` (v13 §2) —
same L5 build-evidence fact (FD12BUILD PASS, desc 89), different gate
forms, and RELEASE12 explicitly does NOT promote that to G3 PASS.

## 2. Readiness chain L1..L5 (all-present)

Link-by-link PRESENT/PASS tokens, sourced. Chain was PASS-L5 at v13
(`READINESS-CHAIN: PASS-L5`, D13-01) and remains PASS-L5 as found this
lane: L1 name closed by symlink (v10 D10-01), L2 binary produced
(v10 D10-04, 335784), L3 content reachable at the expected path through
that symlink, L4 PASS/CLOSED on R09FD4 tokens (v12 D12-01), L5 PASS/CLOSED
on FD12BUILD tokens (v13 D13-01). PASS rule for L5 (binding, unchanged):
L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc tokens quoted
from a landed audit (FD sha256 + descriptor count, FD12SPEC4 B7 form
3145728 B / desc 89) — those tokens are quoted in §0/D14-02, so PASS is
claimed on them only; the fd12 img name/stat alone (RELEASE11
PRESENT-UNVERIFIED state) never suffices. PASS-L5 here is the
build-readiness chain only: flash remains PIT-gated + photo-gated (§3),
no device evidence. Live checks bounded forms only (names/stat sizes).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); v13/RELEASE11 L1 tokens agree (PRESENT-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path; producing the binary clears only the script gate / bare-name lookup, not by itself the SCMDIAG class-(a) GenFds-python failure |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134), presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log + R09FD4 MODE-A build log supply actual-build closure for their variants |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc87 tokens |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS; next step is §3 device flash gate words, not a build link |

Chain state: was `READINESS-CHAIN: PASS-L5` (v13), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D14 rows are snapshot facts).
This lane ran no build and no make; R09FD4 and FD12BUILD builds are
sibling lanes, quoted/observed state-only here.

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read this lane; this lane flashes
nothing. PASS-L5 (§2) is build readiness only, **asset only, not a
fix**, no device evidence.

### 3a. PIT BOOT-size gate — pit-parse exit-2 contract

- Gate form (`BISECT-PROTOCOL.md` Safety): "Gate for any `--BOOT`
  flash: image size must be ≤ BOOT size else STOP — do not flash".
- pit-parse contract (`scripts/pit-parse.py` docstring): "Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2." and "Exit: 0 found, 2 not found."
- Exit-2 fallback (`BISECT-PROTOCOL.md` Stage 1 step 4): "If it prints
  `BOOT-SIZE-NOT-FOUND` (exit 2): fallback — record the raw
  `tmp/phase-flash-pit.txt` file and eyeball the BOOT size line from
  it for the report (parser is format-tolerant, real print-pit format
  UNKNOWN — no abort)." Same-session preconditions there: "Require
  print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing
  `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop,
  report exact heimdall output, do not flash."
- Compare rule (same step): "img size must be ≤ BOOT size else STOP —
  do not flash", with the conversion stated next to `parsed_int`
  before the ≤ compare ("do not flash on an unstated conversion").
- Intake field (`PHOTO-INTAKE.md` §1): "BOOT size from pit-parse:
  ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)" and "img size ≤ BOOT
  size checked: yes/no/not-checked — if no, STOP, do not flash".

### 3b. Oversize imgs (1564672 > boot10 1533952, fit UNKNOWN)

- `FD12BUILD-AUDIT.md` §Pack: "img 1564672 B > 1533952 B boot10 size
  token → OVERSIZE FLAG (`oversize_flag=True`) — flash requires
  pit-parse BOOT size ≥ img."
- `PIT-AUDIT.md` BOOT-fit section: "Requirement: BOOT bytes ≥ 1533952,
  i.e. BOOT blocks × 512 ≥ 1533952, i.e. BOOT block count ≥ 2996
  blocks" and "Margin formula for the next dump:
  `margin = BOOT_bytes − 1533952`"; BOOT block count itself UNKNOWN
  (no PIT dump on host, NEGATIVE-absent) — boot9/boot10 flash success
  is device-proven history, "not PIT-proven", and no margin is
  invented there. Fit for every 1564672 B candidate (boot11,
  memmaprev, r08rev, r11rev, r09rev, boot12-fd12) is therefore
  UNKNOWN until a same-session pit-parse — oversize vs the 1533952 B
  boot10 token by +30720 B, NOT claimed fit, NOT claimed unfit.
- FD12 candidate wording (`BISECT-PROTOCOL.md` Artifacts, 3-FD12 row at :26, folded by `GUIDE37-AUDIT.md` row B APPLIED per D14-01): "boot12-fd12 canonical FD12 (Stage 3 late flash candidate; asset only, not a fix; FD12BUILD PASS — present, 89 desc, DXE Heap 0x9A917000+0x012E9000, embedded byte-equal; flash gated separately — explicit go-ahead + pit-parse BOOT size ≥ img size required, not immediate next flash)". B1-split rows alongside it
  (2-B1a/2-B1b/2-B1c): r08rev/r11rev/r09rev 1564672 B each,
  flash-gated-on-B1-photo / flash-gated-on-B1-photo-sequence only,
  sequence `R08→R11→R09`, none immediate next flash.

### 3c. Photo discriminators (form fields, verbatim)

- `PHOTO-INTAKE.md` §2 field: "`MemoryBaseAddress=` line: no / yes
  verbatim: ____"; meaning (`BISECT-PROTOCOL.md` Photo rule):
  "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒
  both GCD stages passed (full GCD passed). This is the
  MemoryBaseAddress line; it is the earliest full-pass proof."
- `PHOTO-INTAKE.md` §2 era discriminator: "1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era." (SEC 1-line vs DXE 47-line), keyed off the adjacent fields "`Exception at` line: no / yes verbatim" and "Screen blank or frozen".
- Intake rule (`PHOTO-INTAKE.md` header + §3–§5): one form per flash +
  boot, whole screen top-to-bottom no crop, hex verbatim, tick exactly
  one outcome class (A/B/C, D Stage-2-only), then Stage-3 sub-branch
  fields (B1/B2, R08/R11/R09 next-step records) verbatim — never
  forced into A–D.

## 4. Live residuals v14 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V14: 4 — order CONFIRMED same as v13 §3:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v14
delta rows are snapshot/doc/release facts with boot-cause NONE and
device effect none; none supplies device/photo evidence, so no residual
promotes or demotes. GUIDE37-applied doc wording (D14-01) and RELEASE12
G3-still-blocked state (D14-02) are not live discriminators.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v14 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v14 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: snapshot/doc/release facts (D14-01..D14-02) prove doc/identity facts only; flashed-vs-packed device readback remains unproven, and a landed FD12BUILD BUILD PASS is a build-asset fact, NOT a boot-cause / corruption promotion.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v14 row adds margin evidence; FD12 PASS (§2) stocks the canonical asset (207 APPLY, desc 89) but adds no photo/margin discriminator, no rank change without photo.

## 5. Decision tree v14 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v13 §5 / HANGSYNTH12 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH13-AUDIT.md` §5:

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
14 leaves unchanged). D14 snapshot rows stock no new asset and reword no
leaf; the 3-FD12 candidate row (§3b) is a living-doc flash-gate row, not
a DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (words only — main-agent/user only)

No lane execution: this lane enters no Download mode, runs no
print-pit/pit-parse/flash, takes no photo. Sequence for the
main agent / user, per `BISECT-PROTOCOL.md` stages + `PHOTO-INTAKE.md`:

1. **Download mode.** Phone off → recovery → `adb reboot download`
   (proven path) or buttons fallback onto the blue SM-A715F Download
   screen; `heimdall detect` positive only — stop if no device.
2. **print-pit (same session, before any flash).**
   `heimdall print-pit > tmp/phase-flash-pit.txt`; require rc 0,
   non-empty file with `--- Entry #` lines — else stop, report exact
   output, do not flash.
3. **pit-parse gate.** `python3 scripts/pit-parse.py
   tmp/phase-flash-pit.txt`; record the `BOOT raw_token=...
   parsed_int=...` line (exit 0) — or on `BOOT-SIZE-NOT-FOUND`
   (exit 2) eyeball the raw BOOT size line, record raw token +
   conversion to bytes; compare chosen img size ≤ BOOT size else
   STOP — do not flash (§3a–§3b; every 1564672 B candidate is
   oversize vs the 1533952 boot10 token, fit UNKNOWN until this gate).
4. **Flash candidate order (one flash at a time, stop + report
   between stages).** Stage 1 FD2 bisect first → outcome A: Stage 1.5
   pristine, then A1-only seclog; outcome B: Stage 2 boot11 → Stage 3
   memmaprev (outcome-B photo gate) → B1: r08rev → r11rev → r09rev
   (sequence `R08→R11→R09`, each gated on the prior B1-sequence photo
   only, not immediate next flash); FD12 canonical (3-FD12) is a
   separate Stage-3 late candidate — explicit go-ahead + pit-parse
   BOOT ≥ img required, not immediate next flash (§3b). Each flash:
   verify sha/size vs the Artifacts table, battery ≥50%, rc 0 /
   `BOOT upload successful` required, no blind retry, no reboot
   command after upload.
5. **Photo intake.** Whole screen top-to-bottom in focus as soon as
   it freezes, transcribe all visible lines hex-verbatim last-first,
   fill one `PHOTO-INTAKE.md` form per flash+boot: §1 flash record
   (BOOT size / NOT-FOUND, img ≤ BOOT checked), §2 transcription
   (first/last line, ASSERT, `MemoryBaseAddress=` yes/no verbatim,
   `Exception at` 1-line SEC vs ~47-line DXE), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth14.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token + sequential D14 numbering, old/new verdict
  pairs per row, per-row boot-cause NONE + device effect tokens (FD12 FD
  sha `853c87ce…` full, fd12 img sha `5b82dc20…` full, desc 89, r09rev
  img sha `10cd638f…` full, r09rev FD sha `36a8fc07…` full, desc 87,
  207 APPLY R09-applied, STOP-v2 absent, chain token
  `READINESS-CHAIN: PASS-L5`, L1..L5 link tokens with L5 `L5 FD12 PASS`
  and the rule PASS-only-with-FD12BUILD-sha+desc enforced in code:
  an `L5 FD12 PASS` claim in this audit fails unless a landed
  `FD12BUILD-AUDIT.md` carries a 64-hex sha + descriptor token and the
  FD sha is quoted here; img-alone ≠ PASS checked by the RELEASE11
  PRESENT-UNVERIFIED token; GUIDE37-FOLDIN-APPLIED (R27,
  `DECISION-ROWS: 27`, DRIFT-SKIP: none) + RELEASE12-G3-STILL-BLOCKED-REFINED
  (`G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `BLOCKER-REFINED: 2`,
  `READINESS-CHAIN: PRESENT-L1-L5`) + `EVIDENCE-FORM-UNPRODUCIBLE-HERE`
  tokens, DEVICE-GATE quotes (pit-parse `BOOT-SIZE-NOT-FOUND`, exit 2,
  `Exit: 0 found, 2 not found`, oversize 1564672 / 1533952 / +30720 /
  fit UNKNOWN, `MemoryBaseAddress=` line, SEC 1-line vs DXE ~47-line),
  3-FD12 candidate + `R08→R11→R09` sequence tokens, GENFW 335784,
  board/symlink/HEAD tokens), DEVICE-GATE section presence, §6 sequence
  stage tokens (Download mode, print-pit, pit-parse gate, flash order,
  photo intake), residual count + rank order (confirm/no-reorder vs
  v13), tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  == 14, DT lines verbatim vs `acpi/HANGSYNTH13-AUDIT.md` §5), live
  bounded checks (feeds symlink lexists/islink/readlink, board
  sha/size, GenFw stat 335784 via expected path, GenFds sizes
  56034/6664, r08rev/r11rev/r09rev/boot12-fd12/boot10 names+sizes in
  `out/`; GUIDE37/RELEASE12 presence + live DF printed snapshot-only,
  not asserted — sibling lanes may land mid-lane). No builds, no img
  hashing, no scans >10 MB, no walks beyond named paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth14/`, flips
  token `853c87ce` → `853c87cf` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth14/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-hangsynth14-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth14.py`,
`logs/phase-hangsynth14-*.log`. No git ops, no builds, no QEMU.
