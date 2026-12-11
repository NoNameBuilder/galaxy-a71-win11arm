# HANGSYNTH16-AUDIT — hang ruled-out registry v16 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth16/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth16-*.log`.
Base: `acpi/HANGSYNTH15-AUDIT.md` PRESENT (chain PASS-L5, D15-03
PITGATE1-SPEC-LANDED-BLOCKER-OPEN landed-at-recheck, TRIAGE2 fixed-3 /
obsolete-4, SHAFIX42 outcome3 fixed, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, DEVICE-GATE PIT-dump + photo blockers).
This file is a delta vs v15, not a full registry reprint: no v15/v14/v13
verdict flips on boot-cause; counts carried unchanged.
v16 delta fact: PITGATE1 pre-flash spec (landed at v15 recheck, D15-03)
full decision table + BOOT-size arithmetic now folded into DEVICE-GATE
(§3); boot-cause effect NONE despite device-gate effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V16: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T01:49:00+02:00 this lane
(`logs/phase-hangsynth16-snapshot.log`), recheck before final logs.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH15
itself. A file ABSENT at snapshot is state-only below: no verdict from
that lane is folded unless the audit landed and is quoted. A sibling
landing after this snapshot timestamp is a successor-lane recheck, not
folded here. Live checks bounded forms only: `lexists`/names + named
stat sizes + `statvfs` DF, no img hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH15-AUDIT.md` | PRESENT — `READINESS-CHAIN: PASS-L5`, D15-01 TRIAGE2-FIXED-3-OBSOLETE-4, D15-02 SHAFIX42-OUTCOME3-FIXED-27, D15-03 PITGATE1-SPEC-LANDED-BLOCKER-OPEN (PITGATE1 ABSENT at v15 snapshot, PRESENT at v15 recheck); boot-cause NONE on every D15 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE blockers PIT dump + photo (§3 there) |
| `PITGATE1-AUDIT.md` (sibling, root) | PRESENT at snapshot (14267 B, mtime 2026-12-12T01:47:50+02:00, `tmp/phase-pitgate1` absent): pre-flash PIT-size gate SPEC — `BOOT_bytes = parsed_int × F`, GO iff `BOOT_bytes ≥ img_size`, §2 decision table per candidate (thresholds §3b here), §3 failure branches all STOP, closing size gate does NOT close `G2-NOT-LANDED`; spec only, flashes nothing — folded here on the landed audit's quoted tokens (D16-01) |
| `STATUS14-AUDIT.md` (sibling, root) | ABSENT at 01:49:00 snapshot (no audit file by name; latest then `STATUS13-AUDIT.md` PRESENT 20375 B, PIT token live: `PIT-BOOT-OVERSIZE`, `G2-NOT-LANDED`), PRESENT at recheck (22824 B, mtime 01:49:44, `tmp/phase-status14` absent — lane finished; snapshot log recheck appended): `CLAIMS: 13` `CHANGED: 2` `UNCHANGED: 11`, C8 PITGATE1 PRESENT spec-only/`PIT-BOOT-OVERSIZE`/BOOT UNKNOWN, C13 chain UNCHANGED `READINESS-CHAIN: PASS-L5`, C4 photo outstanding — folded here on the landed audit's quoted tokens (D16-02) |
| `FD12BUILD-AUDIT.md` (sibling, root) | PRESENT — BUILD PASS rc0 MODE-A full canonical stack: FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods (desc 89), Heap parsed exact-name 1 / raw 2 / Upper 0, WLAN 1, 207 memmap-fwregions APPLY applied (R09-applied), packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, STOP-v2 scan S1/S2/S3 all absent; oversize +30720 B vs 1533952; not flash evidence, no device evidence |
| `PIT-AUDIT.md` (sibling, root) | PRESENT — BOOT capacity NEGATIVE-absent (no PIT dump on host): boot9/boot10 token 1533952 B / 2996 blocks, requirement BOOT blocks ×512 ≥ 1533952, margin formula `margin = BOOT_bytes − 1533952`, BOOT block count UNKNOWN (§5 PIT gate) |
| `out/Mu-a71-boot-pristine.img`, `out/Mu-a71-boot-bisect.img`, `out/Mu-a71-boot-seclog.img`, `out/Mu-a71-boot10.img`, `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot12-fd12.img` | PRESENT by name + stat size this lane (names/sizes only, no own hash): pristine 1488896 B, bisect 1517568 B, boot10 1533952 B, seclog 1542144 B, r08rev/r11rev/r09rev/boot12-fd12 1564672 B each; identities per quoted audits (`FD12BUILD-AUDIT.md`, `R09FD4-AUDIT.md` via v15 §0/§2; PITGATE1 §1.2 step 8 sizes verbatim from `TEST-GUIDE.md` / `BISECT-PROTOCOL.md`), not re-hashed here |
| `BISECT-PROTOCOL.md`, `PHOTO-INTAKE.md` (sibling, root) | PRESENT — living docs read via v15 quotes this lane (§3/§6 quotes carried, PITGATE1 §1–§3 quotes landed): BISECT Artifacts rows 2-B1a r08rev / 2-B1b r11rev / 2-B1c r09rev + 3-FD12 candidate row present at v15 snapshot; PHOTO-INTAKE §§1–5 form fields present |

## 1. Delta table vs v15

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v15; v16 delta rows are spec-fold-in / sibling-state
rows and add no v15 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row despite
device-gate effect on D16-01 (gate arithmetic defines GO/STOP per
candidate — not hang-cause evidence, no flash/photo/device evidence);
residuals/tree NO-CHANGE on every row; harness/device effect per row
below (§3, §6).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D16-01 | PITGATE1 decision table folded into DEVICE-GATE | PITGATE1-SPEC-LANDED-BLOCKER-OPEN (v15 D15-03: spec arithmetic quoted in v15 §3a only, no per-candidate thresholds/order in DEVICE-GATE; PITGATE1 ABSENT at v15 snapshot, PRESENT at v15 recheck) | PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE | `PITGATE1-AUDIT.md` PRESENT at 01:49:00 snapshot (14267 B, `tmp/phase-pitgate1` absent): §1.1 arithmetic `BOOT_bytes = parsed_int × F` (F=1 bytes unit only; F=raw block size only if raw entry states blocks+block size, ×512 never assumed; unit unstated → F unknown → STOP), GO iff `BOOT_bytes ≥ img_size`; §2 decision table folded verbatim into §3b here — exact candidate order + thresholds: pristine 1488896 B `BOOT_bytes ≥ 1488896`, bisect 1517568 B (Stage 1 first flash, smallest first-flash candidate) `BOOT_bytes ≥ 1517568`, boot10 1533952 B (proven-fit class, context) `BOOT_bytes ≥ 1533952`, seclog 1542144 B `BOOT_bytes ≥ 1542144`, boot12-fd12/r09rev/r08rev/r11rev 1564672 B `BOOT_bytes ≥ 1564672` else STOP (`PIT-BOOT-OVERSIZE`, unknown/boot<1564672 both STOP); order is protocol order not pure size (bisect first always; pristine smaller but FD2-A only; within <1564672 band smallest size-GO+branch-GO first, one flash per session-stop); `GO*` = size-GO only, branch/photo gate + steps 4–7 must also pass; closing size gate does NOT close `G2-NOT-LANDED`; boot-cause NONE; harness effect: gate spec tokens only (`scripts/test-pitgate1.py` owns its tokens, PITGATE1 §4); device-gate effect: GO/STOP arithmetic per candidate defined for the next same-session flash decision; device effect: none (spec only, flashes nothing, PIT dump still absent on host: `BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, photo-gated) |
| D16-02 | STATUS14 sibling landed-at-recheck | — (no STATUS14 in v15 snapshot inventory; STATUS13 latest STATUS sibling at v15) | STATUS14-LANDED-AT-RECHECK-CHAIN-UNCHANGED | `STATUS14-AUDIT.md` ABSENT at 01:49:00 snapshot, PRESENT at recheck (22824 B, mtime 01:49:44, tmp absent): `CLAIMS: 13` `CHANGED: 2` `UNCHANGED: 11`; C8 gate still GATED (PITGATE1 PRESENT spec only, `BOOT_bytes = parsed_int × F`, no PIT dump landed, `tmp/phase-flash-pit.txt` 389 B failed log 0 `Entry #`, BOOT UNKNOWN, `PIT-BOOT-OVERSIZE` 1564672 > 1533952); C13 chain UNCHANGED (`CHAIN-L5=PASS-BUILD`, `READINESS-CHAIN: PASS-L5` in HANGSYNTH15, no link verdict flipped); C4/`no photo received/transcribed` photo outstanding; PIT token live via STATUS14 + PITGATE1 + STATUS13 quoted here; boot-cause NONE; harness effect: none (sibling audit folded, no harness edited by this row); device effect: none (no flash/photo/device evidence, §3 blockers unchanged) |

Notes: v15 folded PITGATE1 only as landed-at-recheck spec state (D15-03):
`BOOT_bytes = parsed_int × F` GO/STOP arithmetic quoted, 1564672 B row
`PIT-BOOT-OVERSIZE` noted. v16 folds the full PITGATE1 §1.1 arithmetic +
§2 decision table (exact candidate order + every threshold) + §3 failure
branches into DEVICE-GATE (§3a–§3c here). Gate form still distinct from
gate evidence: the folded table defines when a same-session capture may
flash, it supplies no PIT dump and no photo, so §3 blockers (PIT dump
absent, photo absent) stay open. STATUS14 landed mid-lane 44 s after
the 01:49:00 snapshot and was folded only at recheck on its landed
audit's quoted tokens (snapshot-or-absent doctrine, v15 PITGATE1
precedent: the 01:49:00 ABSENT state is recorded §0/D16-02, the landed
audit is the recheck state; STATUS14 C13 confirms chain PASS-L5
unchanged, C8 confirms PIT gate unchanged).

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4) — health sweeps must expect FAIL-by-design for
these 4 (OBSOLETE-BY-DESIGN, FAIL-STATE-by-design, no edit, rc1 by design):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py`.

| harness | disposition |
|---|---|
| `scripts/test-guide36.py` | FIXED — `outcome-o1-decision26` → `outcome-o1-decision27` (`DECISION-ROWS: 27`, GUIDE37 landed R27, SHAFIX41 §3 spec met), PASS rc0 |
| `scripts/test-guide34.py` | FIXED — `bisect-present-preserved` + `outcome-r26-present-preserved` (BISECT:25 / OUTCOME:106 present tokens, no `pending-build`), PASS rc0 |
| `scripts/test-photoform4.py` | FIXED — TOKENS → `present 1564672 B sha256 \`10cd638f…99dd0d\`` + `(87 desc, Heap 2/1, WLAN present)` (PHOTO:48), PASS rc0 |
| `scripts/test-guide35.py` | OBSOLETE-BY-DESIGN — SNAPSHOT pre-fold-in spec (`live docs still pending-build`), superseded by `test-guide36.py`, no edit, FAIL rc1 by design |
| `scripts/test-outcome4.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS EDIT pending-build (R09FD3 STOP NEGATIVE snapshot), no edit, FAIL rc1 by design |
| `scripts/test-specx2.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS vs ASSETS3 live catalog (r09rev/boot12-fd12 ABSENT then), no edit, FAIL rc1 by design |
| `scripts/test-guide33.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS (`TOTAL-OCC: 50 / TOTAL-LINES: 43` census pin, live 53/45), no edit, FAIL rc1 by design |

Notes: SHAFIX40 §5 grouped all six flips as `historical-census harness
flips`; TRIAGE2 re-triaged per docstring/purpose — guide34/photoform4 are
LIVE-GUARD (fixed above), the other four carry explicit pre-fold-in/spec,
EDIT-pending, ASSETS3-catalog, or TOTAL-census pins and stay
SNAPSHOT-CENSUS / OBSOLETE-BY-DESIGN. Obsolete-4 set restated verbatim
for v16 health sweeps (D15-01 carried, no change): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`, `scripts/test-guide33.py`
— expect FAIL-by-design (rc1 by design, no edit). Carried v15 provenance
(D15-01/D15-02, unchanged): `TRIAGE2-AUDIT.md` + `SHAFIX42-AUDIT.md`
(`RESULT passes=28 fails=0`, `RESULT passes=21 fails=0`, `cacbb7ad`),
v14 base tokens `GUIDE37-FOLDIN-APPLIED` / `RELEASE12-G3-STILL-BLOCKED-REFINED`.
PITGATE1 decision table
folded at D16-01 is §3b gate arithmetic/order only: §3 blockers unchanged.

## 2. Readiness chain L1..L5 (all-present)

Link-by-link PRESENT/PASS tokens, sourced. Chain was PASS-L5 at v15
(`READINESS-CHAIN: PASS-L5`, v15 §2) and remains PASS-L5 unchanged as
found this lane: L1 name closed by symlink (v10 D10-01), L2 binary produced
(v10 D10-04, 335784), L3 content reachable at the expected path through
that symlink, L4 PASS/CLOSED on R09FD4 tokens (v12 D12-01), L5 PASS/CLOSED
on FD12BUILD tokens (v13 D13-01). PASS rule for L5 (binding, unchanged):
L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc tokens quoted
from a landed audit (FD sha256 + descriptor count, FD12SPEC4 B7 form
3145728 B / desc 89) — those tokens are quoted in §0/§2, so PASS is
claimed on them only; the fd12 img name/stat alone (RELEASE11
PRESENT-UNVERIFIED state) never suffices. PASS-L5 here is the
build-readiness chain only: flash remains PIT-gated + photo-gated (§3),
no device evidence. Live checks bounded forms only (names/stat sizes).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); v15/RELEASE11 L1 tokens agree (PRESENT-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path; producing the binary clears only the script gate / bare-name lookup, not by itself the SCMDIAG class-(a) GenFds-python failure |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134), presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log + R09FD4 MODE-A build log supply actual-build closure for their variants |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc87 tokens |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS; next step is §3 device flash gate words, not a build link |

Chain state: was `READINESS-CHAIN: PASS-L5` (v15), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D16 rows are spec/state facts).
This lane ran no build and no make; R09FD4 and FD12BUILD builds are
sibling lanes, quoted/observed state-only here.

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v15 + landed
`PITGATE1-AUDIT.md` §§1–3 folded this lane (D16-01); this lane flashes
nothing. PASS-L5 (§2) is build readiness only, **asset only, not a
fix**, no device evidence. Device-gate blockers (both open, tokens):
PIT dump absent on host (`no PIT dump on host`, `no usable PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`, photo-gated — no
flash+boot photo form on host). PITGATE1 spec LANDED (v15 recheck
D15-03; full decision table folded here D16-01) defines
`BOOT_bytes = parsed_int × F` GO/STOP arithmetic per candidate but
does not clear either blocker.

### 3a. PIT BOOT-size arithmetic — PITGATE1 §1.1 (parser defines no conversion)

- Parser performs no multiplication and no unit conversion
  (`PITGATE1-AUDIT.md` §1.1, `scripts/pit-parse.py` quoted there):
  `labelled_int` returns the first integer token after the colon
  verbatim for `Partition Block Count:` (2nd int for
  `Partition Block Size/Count: <bs> / <bc>`); a `block size` line
  alone returns `None`; success output `BOOT raw_token={raw_tok}
  parsed_int={value}` — "no parser-defined `×512`".
- PITGATE1 arithmetic, stated once (verbatim form):
  `BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor);
  GO iff `BOOT_bytes ≥ img_size` (equivalently `img_size ≤ BOOT_bytes`).
  `F = 1` only if raw unit is bytes; `F = <raw block size in bytes>`
  only if raw unit is blocks AND states its block size (`×512` only
  when the raw entry itself states a 512 B block size, never assumed
  from the parser); raw unit/block size unstated/unclear → `F`
  unknown → STOP ("do not flash on an unstated conversion").
- Gate form (`BISECT-PROTOCOL.md` Safety, PITGATE1 §1.2 step 8):
  "Gate: image size must be ≤ BOOT size else STOP — do not flash."
- pit-parse contract (`scripts/pit-parse.py` docstring): "Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2." and "Exit: 0 found, 2 not found."
- Exit-2 fallback (`BISECT-PROTOCOL.md` Stage 1 step 4): "If it prints
  `BOOT-SIZE-NOT-FOUND` (exit 2): fallback — record the raw
  `tmp/phase-flash-pit.txt` file and eyeball the BOOT size line from
  it for the report (parser is format-tolerant, real print-pit format
  UNKNOWN — no abort)." Same-session preconditions there: "Require
  print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing
  `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop,
  report exact heimdall output, do not flash." PITGATE1 §3 adds:
  eyeball alone does not unlock a PITGATE1 flash; GO needs a fresh
  same-session capture with parser rc 0 + stated `F`.
- Intake field (`PHOTO-INTAKE.md` §1): "BOOT size from pit-parse:
  ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)" and "img size ≤ BOOT
  size checked: yes/no/not-checked — if no, STOP, do not flash".

### 3b. PITGATE1 decision table folded in — exact candidate order + thresholds

`GO*` = size-GO only; the candidate's `BISECT-PROTOCOL.md` branch/photo
gate and PITGATE1 §1.2 steps 4–7 must also pass. STOP = do not flash
that img in this session. Verdict line (PITGATE1 §Verdict): "GO
requires, in one fresh same session: positive `heimdall detect`,
print-pit rc 0, pit-parse rc 0, AND a stated unit→bytes conversion
next to `parsed_int` proving `img size ≤ BOOT bytes`; every other
state is STOP — do not flash."

| Candidate img (size) | BOOT_bytes unknown | BOOT_bytes < 1564672 | BOOT_bytes ≥ 1564672 |
|---|---|---|---|
| `out/Mu-a71-boot-pristine.img` 1488896 B (FD2 class A only) | STOP | GO* iff `BOOT_bytes ≥ 1488896` | GO* |
| `out/Mu-a71-boot-bisect.img` 1517568 B (Stage 1 — first flash, smallest first-flash candidate) | STOP | GO* iff `BOOT_bytes ≥ 1517568` | GO* |
| `out/Mu-a71-boot10.img` 1533952 B (proven-fit class, context) | STOP | GO* iff `BOOT_bytes ≥ 1533952` | GO* |
| `out/Mu-a71-boot-seclog.img` 1542144 B (FD2 class A1 only) | STOP | GO* iff `BOOT_bytes ≥ 1542144` | GO* |
| `out/Mu-a71-boot12-fd12.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` 1564672 B (⚠ oversize class; also boot12/boot11/memmaprev class) | STOP (`PIT-BOOT-OVERSIZE`) | STOP (`PIT-BOOT-OVERSIZE`) | GO* iff `BOOT_bytes ≥ 1564672` |

Order notes (PITGATE1 §2, verbatim substance): "Order is protocol order, not pure size order: bisect 1517568 B flashes first (Stage 1
always first); pristine 1488896 B is smaller in the assets table but
is conditional on FD2 class A only — do not flash it first by size
alone. Within the `< 1564672` band, flash the smallest candidate that
is both size-GO and branch-GO first, one flash per session-stop."
Unknown = parser rc2, print-pit rc≠0, no positive detect, or raw
unit/block-size unstated (`F` unknown) → STOP all (PITGATE1 §3).
Flash literals per candidate (PITGATE1 §1.2 step 9, project root):
bisect `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` first;
pristine `heimdall flash --BOOT out/Mu-a71-boot-pristine.img` only if
FD2 class A; seclog `heimdall flash --BOOT out/Mu-a71-boot-seclog.img`
only if FD2 class A1; then boot12-fd12 / r09rev / r08rev / r11rev
`heimdall flash --BOOT out/Mu-a71-boot12-fd12.img` etc. — each only on
size-GO AND branch/photo gate, one flash then stop and report.
Next candidate = fresh session (PITGATE1 §1.2 step 11): new detect,
new print-pit, new parse, new compare — never reuse a prior pit file.
The 1564672 B row is exactly the `RELEASE12-AUDIT.md` blocker token
`PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952 boot10
token, pit-parse BOOT ≥ img required). Closing this size gate does
**not** close `G2-NOT-LANDED` — candidates remain assets, not fixes.

### 3c. Oversize imgs (1564672 > boot10 1533952, fit UNKNOWN)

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

### 3d. Photo discriminators (form fields, verbatim)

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
- Photo blocker token: no device photo evidence on host at snapshot —
  every discriminator above is a form field awaiting a same-session
  photo, photo-gated, none supplied by D16-01/D16-02 fold-in/state rows.

## 4. Live residuals v16 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V16: 4 — order CONFIRMED same as v15 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v16
delta rows are spec-fold-in / sibling-state facts with boot-cause NONE
and device effect none; none supplies device/photo evidence, so no
residual promotes or demotes. PITGATE1 decision-table fold-in (D16-01,
§3b) and STATUS14-ABSENT state (D16-02) are not live discriminators.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v16 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v16 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: spec/state facts (D16-01..D16-02) prove gate/doc facts only; flashed-vs-packed device readback remains unproven, and a landed FD12BUILD BUILD PASS is a build-asset fact, NOT a boot-cause / corruption promotion.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v16 row adds margin evidence; FD12 PASS (§2) stocks the canonical asset (207 APPLY, desc 89) but adds no photo/margin discriminator, no rank change without photo.

## 5. Decision tree v16 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v15 §5 / v14 §5 / HANGSYNTH13 §5
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH15-AUDIT.md` §5:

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
14 leaves unchanged). D16 spec/state rows stock no new asset and reword
no leaf; the TRIAGE2 obsolete set (§1a) is a health-sweep expectation,
not a DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (words only — main-agent/user only)

No lane execution: this lane enters no Download mode, runs no
print-pit/pit-parse/flash, takes no photo. Sequence for the
main agent / user, per `BISECT-PROTOCOL.md` stages + `PHOTO-INTAKE.md`
+ `PITGATE1-AUDIT.md` §1.2 (folded §3a–§3b here):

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
   conversion to bytes; state `F` + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, then compare per §3b threshold for the
   chosen candidate (`BOOT_bytes ≥ 1488896` pristine /
   `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` boot12-fd12+r08rev+r11rev+r09rev)
   else STOP — do not flash on an unstated conversion (§3a–§3c;
   every 1564672 B candidate is oversize vs the 1533952 boot10
   token, fit UNKNOWN until this gate).
4. **Flash candidate order (one flash at a time, stop + report
   between stages; protocol order, not pure size — §3b).** Stage 1
   FD2 bisect first (bisect 1517568 B, smallest first-flash
   candidate) → outcome A: Stage 1.5 pristine (1488896 B, FD2-A
   only), then A1-only seclog (1542144 B); outcome B: Stage 2
   boot11 → Stage 3 memmaprev (outcome-B photo gate) → B1: r08rev
   → r11rev → r09rev (sequence `R08→R11→R09`, each gated on the
   prior B1-sequence photo only, not immediate next flash); FD12
   canonical (3-FD12) is a separate Stage-3 late candidate —
   explicit go-ahead + pit-parse `BOOT_bytes ≥ 1564672` required,
   not immediate next flash (§3c). Each flash: verify sha/size vs
   the Artifacts table, battery ≥50%, rc 0 /
   `BOOT upload successful` required, no blind retry, no reboot
   command after upload. Next candidate = fresh session (§3b).
5. **Photo intake.** Whole screen top-to-bottom in focus as soon as
   it freezes, transcribe all visible lines hex-verbatim last-first,
   fill one `PHOTO-INTAKE.md` form per flash+boot: §1 flash record
   (BOOT size / NOT-FOUND, img ≤ BOOT checked), §2 transcription
   (first/last line, ASSERT, `MemoryBaseAddress=` yes/no verbatim,
   `Exception at` 1-line SEC vs ~47-line DXE), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth16.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D16 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device
  effect tokens (FD12 FD sha `853c87ce…` full, fd12 img sha
  `5b82dc20…` full, desc 89, r09rev img sha `10cd638f…` full, r09rev
  FD sha `36a8fc07…` full, desc 87, 207 APPLY R09-applied, STOP-v2
  absent, chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5`, L1..L5
  link tokens with L5 `L5 FD12 PASS` and the rule PASS-only-with-
  FD12BUILD-sha+desc enforced in code: an `L5 FD12 PASS` claim in
  this audit fails unless a landed `FD12BUILD-AUDIT.md` carries a
  64-hex sha + descriptor token and the FD sha is quoted here;
  img-alone ≠ PASS checked by the RELEASE11 PRESENT-UNVERIFIED
  token; PITGATE1 fold-in tokens (`PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE`,
  `BOOT_bytes = parsed_int × F`, `PIT-BOOT-OVERSIZE`, `G2-NOT-LANDED`,
  `GO* iff` thresholds `BOOT_bytes ≥ 1488896` / `≥ 1517568` /
  `≥ 1533952` / `≥ 1542144` / `≥ 1564672`, `1564672` token,
  smallest-first-flash-candidate token, exact candidate order
  pristine→bisect→boot10→seclog→1564672-group in §3b table),
  STATUS14 `STATUS14-LANDED-AT-RECHECK-CHAIN-UNCHANGED` token
  (ABSENT at 01:49:00 snapshot, PRESENT at recheck; STATUS13 PRESENT
  + PIT token live also asserted),
  obsolete-4 harness set restated (`OBSOLETE-BY-DESIGN`, exact
  obsolete 4 `test-guide35.py` / `test-outcome4.py` /
  `test-specx2.py` / `test-guide33.py`, exact fixed 3
  `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`,
  FAIL-by-design expectation), DEVICE-GATE quotes (pit-parse
  `BOOT-SIZE-NOT-FOUND`, exit 2, `Exit: 0 found, 2 not found`,
  oversize 1564672 / 1533952 / +30720 / fit UNKNOWN,
  `no PIT dump on host`, `BOOT block count UNKNOWN`,
  `no device photo evidence`, `MemoryBaseAddress=` line, SEC
  1-line vs DXE ~47-line), 3-FD12 candidate + `R08→R11→R09`
  sequence tokens, GENFW 335784, board/symlink/HEAD tokens),
  DEVICE-GATE section presence, §6 sequence stage tokens
  (Download mode, print-pit, pit-parse gate, flash order, photo
  intake), residual count + rank order (confirm/no-reorder vs
  v15), tree-leaf count statement (`TREE-LEAVES: 14` +
  DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH15-AUDIT.md` §5), live bounded checks (feeds
  symlink lexists/islink/readlink, board sha/size, GenFw stat
  335784 via expected path, GenFds sizes 56034/6664,
  pristine/bisect/seclog/boot10/r08rev/r11rev/r09rev/boot12-fd12
  names+sizes in `out/`; PITGATE1-AUDIT + STATUS14-AUDIT presence
  asserted, live DF printed snapshot-only, not asserted). No builds, no img hashing,
  no scans >10 MB, no walks beyond named paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth16/`,
  flips token `1564672` → `1564673` (all occurrences in the tmp
  copy); seeded verify must FAIL rc1; production audit untouched
  (sha256 before/after in harness); seed copy removed by the
  harness.
- Cleanup: `tmp/phase-hangsynth16/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth16-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth16.py`,
`logs/phase-hangsynth16-*.log`. No git ops, no builds, no QEMU.
