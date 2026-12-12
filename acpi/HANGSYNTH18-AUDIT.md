# HANGSYNTH18-AUDIT — hang ruled-out registry v18 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth18/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth18-*.log`.
Base: `acpi/HANGSYNTH17-AUDIT.md` PRESENT (34153 B): `READINESS-CHAIN: PASS-L5`,
D17-01 DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY, D17-02
WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, DEVICE-GATE blockers PIT dump + photo,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group.
This file is a delta vs v17, not a full registry reprint: no v17/v16
verdict flips on boot-cause; counts carried unchanged.
v18 delta facts: DISKGROWTH1 landed (disk source/rate: transient,
build capacity only; reclaim spec words only, coordinator-approved,
no deletion), WEBPIT1 landed (verdict `NO-EVIDENCE` quoted; gate still
PIT-dump device evidence), RELEASE15 landed (`PASS: 0 BLOCKED: 7`
unchanged), STATUS18 landed (claims 13, changed 2) stated per row;
boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V18: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T01:56:04+02:00 this lane
(`logs/phase-hangsynth18-snapshot.log`), recheck 2026-12-12T01:57:13+02:00
(`logs/phase-hangsynth18-recheck.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH17 itself. At the 01:56:04 snapshot
`DISKGROWTH1-AUDIT.md`, `WEBPIT1-AUDIT.md`, `RELEASE15-AUDIT.md` were all
ABSENT (`tmp/phase-diskgrowth1`, `tmp/phase-webpit1`, `tmp/phase-release15`
PRESENT = in-flight); by the 01:57:13 recheck all three had LANDED and
their scratch dirs were gone (`DISKGROWTH1-AUDIT.md` 13400 B,
`WEBPIT1-AUDIT.md` 9888 B, `RELEASE15-AUDIT.md` 23039 B). Landed-at-recheck
audits below are folded and quoted verbatim; a sibling landing after
01:57:13 is a successor-lane recheck, not folded here. Live checks bounded
forms only: `lexists`/names + named stat sizes + `statvfs` DF, no img
hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH17-AUDIT.md` | PRESENT (34153 B) at snapshot and recheck: `READINESS-CHAIN: PASS-L5`, D17-01 `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY`, D17-02 `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`; boot-cause NONE on every D17 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE §3b thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; blockers PIT dump absent + photo absent (§3 there) |
| `DISKGROWTH1-AUDIT.md` (sibling, root) | ABSENT at 01:56:04 snapshot (`tmp/phase-diskgrowth1` PRESENT = in-flight), PRESENT at 01:57:13 recheck (13400 B, `tmp/phase-diskgrowth1` ABSENT = lane cleaned): LANDED, folded §1 D18-01 — transient source, rebound token `DF_FREE_NOW 8914292736`, rate <5MB/step steady, reclaim candidates exact paths+sizes words only (§3e) |
| `WEBPIT1-AUDIT.md` (sibling, root) | ABSENT at 01:56:04 snapshot (`tmp/phase-webpit1` PRESENT = in-flight), PRESENT at 01:57:13 recheck (9888 B, `tmp/phase-webpit1` ABSENT): LANDED, folded §1 D18-02 — verdict `NO-EVIDENCE` quoted §3c; exact-device S1 token `16384` blocks, `F` unstated, oversize UNKNOWN stays open; gate still PIT-dump device evidence |
| `RELEASE15-AUDIT.md` (sibling, root) | ABSENT at 01:56:04 snapshot (`tmp/phase-release15` PRESENT = in-flight; its own 01:55:53 inventory is snapshot-or-absent there), PRESENT at 01:57:13 recheck (23039 B, `tmp/phase-release15` ABSENT): LANDED, folded §1 D18-03 — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` release form; its snapshot-era ABSENT tokens for DISKGROWTH1/WEBPIT1 do not supersede their recheck landings folded here |
| `STATUS18-AUDIT.md` (sibling, root) | PRESENT (25870 B) at snapshot and recheck: `CLAIMS: 13`, `CHANGED: 2` (C1 HEAD `05e684c` + C7 disk only), `UNCHANGED: 11`; C8 flash gate still GATED spec≠dump; C11 `PASS: 0 BLOCKED: 7` unchanged; C13 chain `READINESS-CHAIN: PASS-L5` unchanged — folded §1 D18-04 |
| `ASSETS10-AUDIT.md` (sibling, root) | PRESENT (8059 B): `DF_FREE 8556138496` start snapshot, build gate 7441920000 PASS margin +1114218496 (`8556138496-7441920000=1114218496`), vs ASSETS9 8933163008 delta -377024512, vs STATUS15 8928215040 delta -372076544 (volatile band, no per-lane attribution in v17); DISKGROWTH1 now attributes that drop transient (§1 D18-01, §3e) |
| `out/Mu-a71-boot-pristine.img`, `out/Mu-a71-boot-bisect.img`, `out/Mu-a71-boot-seclog.img`, `out/Mu-a71-boot10.img`, `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot12-fd12.img` | PRESENT by name + stat size this lane (names/sizes only, no own hash): pristine 1488896 B, bisect 1517568 B, boot10 1533952 B, seclog 1542144 B, r08rev/r11rev/r09rev/boot12-fd12 1564672 B each; identities per quoted audits (v17 §0), not re-hashed here |

## 1. Delta table vs v17

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v17; v18 delta rows are sibling-landed rows and
add no v17 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
DISKGROWTH1 effect is build capacity only (D18-01, gate margin tokens,
reclaim spec words only if coordinator-approved, no deletion, no
PIT-device-gate effect) and WEBPIT1 effect is NO-EVIDENCE with oversize
UNKNOWN still open (D18-02, gate still PIT-dump device evidence);
RELEASE15/STATUS18 effects are gate-state facts only (D18-03/D18-04);
residuals/tree NO-CHANGE on every row; harness/device effect per row
below (§3, §6).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D18-01 | DISKGROWTH1 landed (disk source/rate/reclaim) | DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY (v17 D17-01) | DISKGROWTH1-LANDED-TRANSIENT-REBOUNDED-BUILD-CAPACITY-ONLY | `DISKGROWTH1-AUDIT.md` PRESENT at 01:57:13 recheck (13400 B, scratch ABSENT): source = TRANSIENT allocation ASSETS9→10 window — drop `8933163008-8556138496=377024512`, rebound `8914292736-8556138496=358154240` at probe1 (`DF_FREE_NOW 8914292736`, 01:53:59), residual only `377024512-358154240=18870272`, identity ABSENT freed before probe (fd12build-scratch 934130335 B precedent); rate: steady <5MB/step (logs window 334856 B, tmp net +4520693 B, logs total 34384318 B cannot explain drop), one-off repeat from probe1 margin +1472372736 (`8914292736-7441920000=1472372736`) breaches at 4th repeat (7406194688, short 35725312); build capacity only — PASS vs gate 7441920000, no `BOOT_bytes ≥` threshold moves; reclaim spec words only, coordinator-approved, NO deletion by any lane here: candidates exact `tmp/phase-fd10` 929689528 B, `tmp/phase-drivers2` 430722241 B, `tmp/phase-pack10` 6232587 B, `tmp/phase-muperfect` 322831 B, `tmp/phase-ipa` 117808 B (24h crossings 2026-12-12 evening), stockxbl keeper excluded NEVER a candidate, out assets winpe 1677721600 B / esp-rehearsal 805340672 B presumed keepers not scratch; boot-cause NONE; harness effect: gate-margin + reclaim-candidate tokens asserted, no DISKGROWTH1 harness edited by this row; device-gate effect: none on PIT thresholds — build capacity only, does not change any `BOOT_bytes ≥` threshold (§3b) or flash gate; device effect: none |
| D18-02 | WEBPIT1 landed (web PIT evidence, DEVICE-GATE oversize) | WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN (v17 D17-02) | WEBPIT1-LANDED-NO-EVIDENCE-OVERSIZE-UNKNOWN-OPEN | `WEBPIT1-AUDIT.md` PRESENT at 01:57:13 recheck (9888 B, scratch ABSENT): verdict quoted verbatim — "`NO-EVIDENCE` vs the `1564672` B threshold: one exact-device (`SM-A715F`) published PIT file gives a BOOT block-count token (`16384` blocks), but no fetched page states a blocks→bytes factor for this PIT version, so no byte comparison against `1564672` is provable without invented arithmetic." Exact-device source S1 `SM-A715F_PIT.zip` member `A71_EUR_OPEN.pit` entry idx 20 BOOT/`boot.img` Block Count `16384`, Start Block `103435` (DTBO 100875+2560=103435, 103435+16384=RECOVERY 119819); `F` unknown (entry states Start Block offset, no byte unit/block size; assumed 512/4096 barred); S2 (`Partition Block Count: 10240`, SM-A716S) and S3 (SM-A716B) MISMATCH excluded, never count; oversize UNKNOWN stays open (`PIT-BOOT-OVERSIZE`, 1564672 > 1533952, fit UNKNOWN, `G2-NOT-LANDED` open); gate still PIT-dump device evidence — same-session print-pit rc0 + pit-parse rc0 + stated `F` required (§3 blockers unchanged); boot-cause NONE; harness effect: state + verdict tokens asserted, no WEBPIT1 harness/source folded by this row; device-gate effect: none — `16384` blocks with unstated `F` closes nothing, §3b table unchanged; device effect: none |
| D18-03 | RELEASE15 landed (release-gate state) | — (no RELEASE15 in v17; RELEASE14 PASS: 0 BLOCKED: 7 carried) | RELEASE15-LANDED-PASS0-BLOCKED7-UNCHANGED7 | `RELEASE15-AUDIT.md` PRESENT at 01:57:13 recheck (23039 B, scratch ABSENT): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live dump 389 B junk, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`), chain release form `READINESS-CHAIN: PRESENT-L1-L5` (`CHAIN-STATE-CHANGED: 0`); its 01:55:53 snapshot had WEBPIT1/DISKGROWTH1 ABSENT — snapshot-or-absent there, superseded here by recheck landings D18-01/D18-02, no gate verdict flips either way; boot-cause NONE; harness effect: gate-count tokens asserted, no RELEASE15 harness edited by this row; device-gate effect: none — G3 still blocked pending landed device PIT dump evidence (spec ≠ dump); device effect: none |
| D18-04 | STATUS18 landed (status-claims state) | — (no STATUS18 in v17) | STATUS18-LANDED-CLAIMS13-CHANGED2-UNCHANGED11 | `STATUS18-AUDIT.md` PRESENT (25870 B) at snapshot and recheck: `CLAIMS: 13`, `CHANGED: 2` (C1 HEAD `05e684c` full `05e684c9c88101872cb9221e7a3dfe5c769779d7` + C7 disk `8911831040` margin `+1469911040`), `UNCHANGED: 11`; C8 flash gate still GATED spec≠dump (`tmp/phase-flash-pit.txt` 389 B, 0 `Entry #` blocks), C11 `PASS: 0 BLOCKED: 7` unchanged, C13 chain `READINESS-CHAIN: PASS-L5` unchanged; DISKGROWTH1/WEBPIT1 ABSENT at its 01:54:56 freeze — snapshot-or-absent there, recheck landings folded here D18-01/D18-02; boot-cause NONE; harness effect: claim-count tokens asserted, no STATUS18 harness edited by this row; device-gate effect: none — §3 blockers unchanged; device effect: none |

Notes: v17 folded only ASSETS10 DF/gate margin for disk (D17-01 absent)
and left oversize UNKNOWN open for WEBPIT1 (D17-02 in-flight); v18 folds
both landed audits at recheck. DISKGROWTH1 landed attributes the
377024512 B drop transient (freed before probe, rebound token above):
build capacity only, reclaim is a coordinator-approved words-only spec
here — no lane deletes anything on the strength of this registry row.
WEBPIT1 landed supplies an exact-device (`SM-A715F`) block-count token
but no stated factor: `NO-EVIDENCE` vs 1564672, so §3b thresholds and
§3 PIT-dump/photo blockers stay exactly open; the gate still needs
same-session device PIT-dump evidence. RELEASE15/STATUS18 landings are
state rows: release gates `PASS: 0 BLOCKED: 7` and chain PASS-L5 both
unchanged as found.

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

Notes: Obsolete-4 set restated verbatim for v18 health sweeps (D15-01/D16/D17
carried, no change): `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`. Carried
provenance (unchanged): `TRIAGE2-AUDIT.md` + `SHAFIX42-AUDIT.md`
(`RESULT passes=28 fails=0`, `RESULT passes=21 fails=0`, `cacbb7ad`),
v14 base tokens `GUIDE37-FOLDIN-APPLIED` / `RELEASE12-G3-STILL-BLOCKED-REFINED`.
DISKGROWTH1/WEBPIT1/RELEASE15/STATUS18 landed rows (D18-01..D18-04) are
§3 gate/capacity facts only: §3 blockers unchanged.

## 2. Readiness chain L1..L5 (all-present)

Link-by-link PRESENT/PASS tokens, sourced. Chain was PASS-L5 at v17
(`READINESS-CHAIN: PASS-L5`, v17 §2) and remains PASS-L5 unchanged as
found this lane: L1 name closed by symlink (v10 D10-01), L2 binary produced
(335784), L3 content reachable at the expected path through
that symlink, L4 PASS/CLOSED on R09FD4 tokens (v12 D12-01), L5 PASS/CLOSED
on FD12BUILD tokens (v13 D13-01). PASS rule for L5 (binding, unchanged):
L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc tokens quoted
from a landed audit (FD sha256 + descriptor count, FD12SPEC4 B7 form
3145728 B / desc 89) — those tokens are quoted in §0/§2, so PASS is
claimed on them only; the fd12 img name/stat alone (RELEASE11
PRESENT-UNVERIFIED state) never suffices. PASS-L5 here is the
build-readiness chain only: flash remains PIT-gated + photo-gated (§3),
no device evidence. RELEASE15 carries the same fact in release form
`READINESS-CHAIN: PRESENT-L1-L5` (D18-03), STATUS18 carries
`READINESS-CHAIN: PASS-L5` unchanged (D18-04). Live checks bounded
forms only (names/stat sizes).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); v17 L1 tokens agree (PRESENT-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path; producing the binary clears only the script gate / bare-name lookup, not by itself the SCMDIAG class-(a) GenFds-python failure |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134), presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log + R09FD4 MODE-A build log supply actual-build closure for their variants |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc87 tokens |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS; next step is §3 device flash gate words, not a build link |

Chain state: was `READINESS-CHAIN: PASS-L5` (v17), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D18 rows are capacity/state facts).
This lane ran no build and no make; R09FD4 and FD12BUILD builds are
sibling lanes, quoted/observed state-only here.

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v17 + landed
`PITGATE1-AUDIT.md` §§1–3 folded at v16 (D16-01); this lane flashes
nothing. PASS-L5 (§2) is build readiness only, **asset only, not a
fix**, no device evidence. Device-gate blockers (both open, tokens):
PIT dump absent on host (`no PIT dump on host`, `no usable PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`, photo-gated — no
flash+boot photo form on host). PITGATE1 spec LANDED (full decision
table folded v16 D16-01) defines
`BOOT_bytes = parsed_int × F` GO/STOP arithmetic per candidate but
does not clear either blocker. WEBPIT1 landed (D18-02) with verdict
`NO-EVIDENCE`: an exact-device (`SM-A715F`) published PIT gives BOOT
Block Count `16384` but no stated blocks→bytes factor, so `F` stays
unknown and it clears neither blocker — gate still PIT-dump device
evidence (same-session print-pit/pit-parse on the exact device).
DISK build capacity (D18-01, §3e) is a separate build gate, not a
PIT/device gate.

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
state is STOP — do not flash." Thresholds restated one line each
(v17 §3b carried unchanged):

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
WEBPIT1 effect on this table: none (D18-02) — landed `NO-EVIDENCE`
(`16384` blocks, `F` unstated) quotes no BOOT byte size; the table
changes only on a same-session device print-pit/pit-parse with stated
`F`; no threshold above moves on a web/secondary source.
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
  WEBPIT1-LANDED (D18-02) leaves this UNKNOWN exactly as open: its
  verdict is "`NO-EVIDENCE` vs the `1564672` B threshold" — one
  exact-device (`SM-A715F`) published PIT (S1 `SM-A715F_PIT.zip`,
  member `A71_EUR_OPEN.pit`, BOOT entry Block Count `16384`, Start
  Block `103435`) with no stated blocks→bytes factor; converting
  `16384` by an assumed 512/4096 would be invented arithmetic. S2
  (`Partition Block Size/Offset: 14336`, `Partition Block Count: 10240`)
  is SM-A716S MISMATCH and S3 is SM-A716B MISMATCH — wrong-device
  print-pit pastes never count toward the verdict. Only fresh
  same-session device evidence (print-pit rc 0 + pit-parse rc 0 +
  stated `F` next to `parsed_int`) may close it; gate still PIT-dump
  device evidence.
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
  photo, photo-gated, none supplied by D18-01..D18-04 landed rows.

### 3e. Disk build capacity (build gate only, not PIT/device gate)

- Landed sources (`ASSETS10-AUDIT.md` §1 + `DISKGROWTH1-AUDIT.md` §1/§6):
  `DF_FREE 8556138496` ≥ build gate 7441920000 — PASS, margin +1114218496
  (`8556138496-7441920000=1114218496`); DISKGROWTH1 probe1
  `DF_FREE_NOW 8914292736` margin +1472372736
  (`8914292736-7441920000=1472372736`) after rebound +358154240;
  DF volatile (±~30MB band), re-measure live before any build.
- DISKGROWTH1 landed effect on this gate: build capacity only (D18-01).
  Source verdict: the ASSETS9→10 fall `8933163008-8556138496=377024512`
  was TRANSIENT, freed before probe (identity absent, fd12build-scratch
  934130335 B precedent); steady rate <5MB/step (logs window 334856 B,
  tmp net +4520693 B); one-off rate repeated from probe1 breaches at
  the 4th repeat (7406194688 < 7441920000 by 35725312), from ASSETS10
  margin at the 3rd (7425064960, short 16855040). Reclaim spec (words
  only, coordinator-approved, nothing deleted by this lane): exact
  candidates `tmp/phase-fd10` 929689528 B, `tmp/phase-drivers2`
  430722241 B, `tmp/phase-pack10` 6232587 B, `tmp/phase-muperfect`
  322831 B, `tmp/phase-ipa` 117808 B — re-census age before any
  deletion; `tmp/stockxbl/xbl.elf` keeper excluded NEVER a candidate;
  `out/a71-winpe.img` 1677721600 B and `out/a71-esp-rehearsal.img`
  805340672 B are assets, NOT scratch (presumed keepers). No §3b
  `BOOT_bytes ≥` threshold, PIT blocker, or photo blocker is affected
  by disk free.

## 4. Live residuals v18 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V18: 4 — order CONFIRMED same as v17 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v18
delta rows are sibling-landed facts with boot-cause NONE
and device effect none; none supplies device/photo evidence, so no
residual promotes or demotes. DISKGROWTH1 build-capacity/transient state
(D18-01) and WEBPIT1 `NO-EVIDENCE` state (D18-02) are not live
discriminators; RELEASE15/STATUS18 gate-state rows (D18-03/D18-04)
likewise move no rank.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v18 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v18 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: state facts (D18-01..D18-04) prove gate/doc facts only; flashed-vs-packed device readback remains unproven, and a landed FD12BUILD BUILD PASS is a build-asset fact, NOT a boot-cause / corruption promotion.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v18 row adds margin evidence; FD12 PASS (§2) stocks the canonical asset (207 APPLY, desc 89) but adds no photo/margin discriminator, no rank change without photo.

## 5. Decision tree v18 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v17 §5 / v16 §5 / v15 §5 / HANGSYNTH13 §5
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH17-AUDIT.md` §5 (itself verbatim vs
`acpi/HANGSYNTH16-AUDIT.md` §5):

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
14 leaves unchanged). D18 landed rows stock no new asset and reword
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
   token, fit UNKNOWN until this gate; WEBPIT1 landed `NO-EVIDENCE`
   — `16384` blocks, `F` unstated — closes nothing, D18-02; gate
   still same-session device PIT-dump evidence).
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
   Disk build capacity (§3e) is checked before any build step only:
   `DF_FREE 8556138496 ≥ 7441920000` margin token, re-measured live,
   never a substitute for the pit-parse gate. Disk reclaim (§3e
   exact candidates) is coordinator-approved words only — re-census
   age, then owner/coordinator deletion decision; this registry
   deletes nothing.
5. **Photo intake.** Whole screen top-to-bottom in focus as soon as
   it freezes, transcribe all visible lines hex-verbatim last-first,
   fill one `PHOTO-INTAKE.md` form per flash+boot: §1 flash record
   (BOOT size / NOT-FOUND, img ≤ BOOT checked), §2 transcription
   (first/last line, ASSERT, `MemoryBaseAddress=` yes/no verbatim,
   `Exception at` 1-line SEC vs ~47-line DXE), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth18.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (4) + sequential D18 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (DISKGROWTH1-LANDED-TRANSIENT-REBOUNDED-BUILD-CAPACITY-ONLY
  + transient/rebound tokens 377024512 / 358154240 / 18870272 /
  `DF_FREE_NOW 8914292736` / margin +1472372736 /
  `8914292736-7441920000=1472372736` / steady <5MB rate tokens /
  ASSETS10 carried margin +1114218496, build-capacity-only effect +
  reclaim words-only tokens (coordinator-approved, no deletion,
  exact candidates `tmp/phase-fd10` 929689528 / `tmp/phase-drivers2`
  430722241 / stockxbl keeper exclusion); WEBPIT1-LANDED-NO-EVIDENCE-OVERSIZE-UNKNOWN-OPEN
  + verbatim `NO-EVIDENCE` verdict quote + exact-device S1 tokens
  (`SM-A715F_PIT.zip`, `A71_EUR_OPEN.pit`, `16384` blocks, Start Block
  `103435`) + `F` unstated/unknown condition + SM-A716S/SM-A716B
  mismatch exclusions + gate-still-PIT-dump-device-evidence token;
  RELEASE15-LANDED-PASS0-BLOCKED7-UNCHANGED7 + `PASS: 0 BLOCKED: 7` /
  `BLOCKER-REFINED: 0` / `READINESS-CHAIN: PRESENT-L1-L5` tokens;
  STATUS18-LANDED-CLAIMS13-CHANGED2-UNCHANGED11 + `CLAIMS: 13` /
  `8911831040` tokens;
  FD12 FD sha `853c87ce…` full, fd12 img sha
  `5b82dc20…` full, desc 89, r09rev img sha `10cd638f…` full, r09rev
  FD sha `36a8fc07…` full, desc 87, 207 APPLY R09-applied, STOP-v2
  absent, chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5`, L1..L5
  link tokens with L5 `L5 FD12 PASS` and the rule PASS-only-with-
  FD12BUILD-sha+desc enforced in code: an `L5 FD12 PASS` claim in
  this audit fails unless a landed `FD12BUILD-AUDIT.md` carries a
  64-hex sha + descriptor token and the FD sha is quoted here;
  img-alone ≠ PASS checked by the RELEASE11 PRESENT-UNVERIFIED
  token; PITGATE1 fold-in tokens carried (`BOOT_bytes = parsed_int × F`,
  `PIT-BOOT-OVERSIZE`, `G2-NOT-LANDED`, `GO* iff` thresholds
  `BOOT_bytes ≥ 1488896` / `≥ 1517568` /
  `≥ 1533952` / `≥ 1542144` / `≥ 1564672`, `1517568` token,
  `1564672` token, smallest-first-flash-candidate token, exact
  candidate order pristine→bisect→boot10→seclog→1564672-group in §3b
  table),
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
  v17), tree-leaf count statement (`TREE-LEAVES: 14` +
  DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH17-AUDIT.md` §5 and `acpi/HANGSYNTH16-AUDIT.md` §5), live bounded checks (feeds
  symlink lexists/islink/readlink, board sha/size, GenFw stat
  335784 via expected path, GenFds sizes 56034/6664,
  pristine/bisect/seclog/boot10/r08rev/r11rev/r09rev/boot12-fd12
  names+sizes in `out/`; DISKGROWTH1/WEBPIT1/RELEASE15/STATUS18
  landed-audit key tokens asserted live, ASSETS10-AUDIT DF token
  asserted live, live DF printed snapshot-only, not asserted). No
  builds, no img hashing, no scans >10 MB, no walks beyond named
  paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth18/`,
  flips token `1517568` → `1517569` (all occurrences in the tmp
  copy); seeded verify must FAIL rc1; production audit untouched
  (sha256 before/after in harness); seed copy removed by the
  harness.
- Cleanup: `tmp/phase-hangsynth18/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth18-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth18.py`,
`logs/phase-hangsynth18-*.log`. No git ops, no builds, no QEMU.
