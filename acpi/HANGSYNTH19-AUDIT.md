# HANGSYNTH19-AUDIT — hang ruled-out registry v19 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth19/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth19-*.log`.
Base: `acpi/HANGSYNTH18-AUDIT.md` PRESENT (41525 B): `READINESS-CHAIN: PASS-L5`,
D18-02 WEBPIT1-LANDED-NO-EVIDENCE-OVERSIZE-UNKNOWN-OPEN (exact-device
`SM-A715F` BOOT `16384` blocks, `F` unstated), 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, DEVICE-GATE blockers PIT dump + photo,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group.
This file is a delta vs v18, not a full registry reprint: no v18/v17
verdict flips on boot-cause; counts carried unchanged.
v19 delta facts: WEBPIT2 landed (verdict `FACTOR-CONFLICT` quoted;
both candidate factors 512/4096 clear every threshold on size only,
gate still PIT-dump device evidence — web ≠ on-device dump),
RELEASE16 landed (`PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1`),
TMPRECLAIM1 landed (reclaim HOLD now, guard spec after 24h crossings
2026-12-12 evening; words only, no deletion), STATUS20 landed
(claims 13, changed 2) stated per row; boot-cause effect NONE on
every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V19: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:00:01+0200 this lane
(`logs/phase-hangsynth19-snapshot.log`), recheck 2026-12-12T02:01:44+0200
(`logs/phase-hangsynth19-recheck.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH18 itself. At the 02:00:01 snapshot
`WEBPIT2-AUDIT.md` was ABSENT (`tmp/phase-webpit2` PRESENT = in-flight,
`SM-A715F_PIT.zip` 2317 B in scratch); by the 02:01:44 recheck it had
LANDED (11771 B, scratch ABSENT). Landed-at-recheck audit below is
folded and quoted verbatim; a sibling landing after 02:01:44 is a
successor-lane recheck, not folded here. Live checks bounded forms
only: `lexists`/names + named stat sizes + `statvfs` DF, no img
hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH18-AUDIT.md` | PRESENT (41525 B) at snapshot and recheck: `READINESS-CHAIN: PASS-L5`, D18-02 `WEBPIT1-LANDED-NO-EVIDENCE-OVERSIZE-UNKNOWN-OPEN` (BOOT token `16384` blocks, `F` unstated — token `16384` carried here), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE §3b thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; blockers PIT dump absent + photo absent (§3 there) |
| `WEBPIT2-AUDIT.md` (sibling, root) | ABSENT at 02:00:01 snapshot (`tmp/phase-webpit2` PRESENT = in-flight), PRESENT at 02:01:44 recheck (11771 B, `tmp/phase-webpit2` ABSENT = lane cleaned): LANDED, folded §1 D19-01 — verdict `FACTOR-CONFLICT` quoted §3c; `16384` blocks × 512 = 8388608 B and × 4096 = 67108864 B, both size-GO vs every threshold incl. 1564672; gate unchanged (web ≠ on-device dump) |
| `RELEASE16-AUDIT.md` (sibling, root) | PRESENT (25316 B) at snapshot and recheck (`tmp/phase-release16` ABSENT): LANDED, folded §1 D19-02 — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G3 WEBPIT1 wording only), `READINESS-CHAIN: PRESENT-L1-L5` release form; its snapshot-era WEBPIT2 tokens predate WEBPIT2 landing and do not supersede it |
| `TMPRECLAIM1-AUDIT.md` (sibling, root) | PRESENT (8311 B) at snapshot and recheck (`tmp/phase-tmpreclaim1` ABSENT): LANDED, folded §1 D19-03 + §3e one-line token — reclaim HOLD now (all <24h ACTIVE-UNKNOWN at its probe), guard spec G1-G6 after crossings 2026-12-12 evening, reclaimable now 0 B |
| `STATUS20-AUDIT.md` (sibling, root) | PRESENT (27916 B) at recheck (ABSENT at 02:00:01 snapshot read; STATUS19 27337 B PRESENT both): `CLAIMS: 13`, `CHANGED: 2` (C1 HEAD `c674b55` + C7 disk only), `UNCHANGED: 11`; its 01:59:12 snapshot had WEBPIT2 ABSENT — snapshot-or-absent there, superseded here by recheck WEBPIT2 landing D19-01 — folded §1 D19-04 |
| `out/Mu-a71-boot-pristine.img`, `out/Mu-a71-boot-bisect.img`, `out/Mu-a71-boot-seclog.img`, `out/Mu-a71-boot10.img`, `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot12-fd12.img` | PRESENT by name + stat size this lane (names/sizes only, no own hash): pristine 1488896 B, bisect 1517568 B, boot10 1533952 B, seclog 1542144 B, r08rev/r11rev/r09rev/boot12-fd12 1564672 B each; identities per quoted audits (v18 §0), not re-hashed here |

## 1. Delta table vs v18

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v18; v19 delta rows are sibling-landed rows and
add no v18 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
WEBPIT2 effect is a factor-conflict size-only arithmetic with the
DEVICE-GATE rule unchanged (D19-01, web ≠ on-device dump);
RELEASE16/STATUS20 effects are gate-state facts only (D19-02/D19-04);
TMPRECLAIM1 effect is disk/reclaim HOLD guard words only (D19-03,
§3e); residuals/tree NO-CHANGE on every row; harness/device effect
per row below (§3, §6).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D19-01 | WEBPIT2 landed (web PIT factor verdict, DEVICE-GATE oversize) | WEBPIT1-LANDED-NO-EVIDENCE-OVERSIZE-UNKNOWN-OPEN (v18 D18-02) | WEBPIT2-LANDED-FACTOR-CONFLICT-GATE-UNCHANGED | `WEBPIT2-AUDIT.md` PRESENT at 02:01:44 recheck (11771 B, scratch ABSENT): verdict quoted verbatim — "`FACTOR-CONFLICT`: primary sources disagree on the bytes-per-block unit of the printed `Partition Block Count` field (512 B vs 4096 B); both candidates are presented below with no pick, and — size only — both clear every listed threshold; the flash gate itself stays STOP until a same-session on-device print-pit (§3)." Arithmetic vs thresholds: `16384 * 512 = 8388608` B (2^23, 8 MiB) and `16384 * 4096 = 67108864` B (2^26, 64 MiB); size-GO under both factors at every threshold — 1488896 (margins 6899712 / 65619968), 1517568 (6871040 / 65591296), 1533952 (6854656 / 65574912), 1542144 (6846464 / 65566720), 1564672 (6823936 / 65544192). Factor sources: §1.3 samloader-rs states 4096 B for Device Type `8` (UFS), §1.4 lk3rd/Samsung header states PIT unit 512 B (`PIT assumes that a unit size of block is 512 bytes`, ÷8 translation on UFS), §1.1 Heimdall and §1.2 Samsung Docs state no factor; no pick made. Consistency tension recorded, not used to pick: at F=512 BOOT 8388608 B < stock `boot.img.lz4` 17972985 B. Gate rule unchanged: web ≠ on-device dump — size-GO here is not flash-GO; §3b table unchanged, `PIT-BOOT-OVERSIZE` still STOP until same-session device print-pit rc0 + pit-parse rc0 + stated `F` (§3, §3c); wrong-device SM-A716S/SM-A716B tokens stay excluded. Boot-cause NONE; harness effect: state + verdict + arithmetic tokens asserted, no WEBPIT2 harness/source folded by this row; device-gate effect: none on gate rule — oversize UNKNOWN refines to size-only-GO-under-both-factors on web evidence only, §3b thresholds unchanged; device effect: none |
| D19-02 | RELEASE16 landed (release-gate state) | — (no RELEASE16 in v18; RELEASE15 PASS: 0 BLOCKED: 7 carried) | RELEASE16-LANDED-PASS0-BLOCKED7-BLOCKER-REFINED1 | `RELEASE16-AUDIT.md` PRESENT (25316 B): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G3-only: WEBPIT1 landed wording refinement, spec/web ≠ landed dump), `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`; its snapshot predates WEBPIT2 landing — WEBPIT2 verdict folded here D19-01 does not flip any RELEASE16 gate verdict (release form still needs landed device PIT dump + photo gates G1/G4); boot-cause NONE; harness effect: gate-count tokens asserted, no RELEASE16 harness edited by this row; device-gate effect: none — G3 still blocked pending landed device PIT dump evidence (spec ≠ dump); device effect: none |
| D19-03 | TMPRECLAIM1 landed (disk reclaim guard) | — (no TMPRECLAIM1 in v18; DISKGROWTH1 reclaim candidates words-only carried) | TMPRECLAIM1-LANDED-RECLAIM-HOLD-GUARDSPEC | `TMPRECLAIM1-AUDIT.md` PRESENT (8311 B): `DF_FREE_NOW 8911900672` margin `8911900672-7441920000=1469980672` vs gate 7441920000; candidates all HOLD now (<24h ACTIVE-UNKNOWN at probe): `tmp/phase-fd10` 929689528 B age 5.517 crossing 2026-12-12T20:26:37+02:00, `tmp/phase-drivers2` 430722241 B age 4.013 crossing 2026-12-12T21:56:52+02:00, `tmp/phase-pack10` 6232587 B age 5.513 crossing 2026-12-12T20:26:51+02:00; reclaimable now 0 B; conditional arithmetic `929689528+430722241=1360411769`, `1360411769+6232587=1366644356` total 1366644356 B after guards G1-G6 (du==token, ≥24h+mtime unchanged, no active-lane match, stockxbl keeper `tmp/stockxbl/xbl.elf` 4194304 untouched, coordinator approval, drivers2 vendor-copy check); `rm -rf` spec words only, NOT executed by any lane here; boot-cause NONE; harness effect: HOLD/guard/crossing tokens asserted, no TMPRECLAIM1 harness edited by this row; device-gate effect: none — build capacity only, no `BOOT_bytes ≥` threshold moves (§3e one-line token); device effect: none |
| D19-04 | STATUS20 landed (status-claims state) | — (no STATUS20 in v18; STATUS19 CLAIMS: 13 CHANGED: 1 carried) | STATUS20-LANDED-CLAIMS13-CHANGED2-UNCHANGED11 | `STATUS20-AUDIT.md` PRESENT at recheck (27916 B): `CLAIMS: 13`, `CHANGED: 2` (C1 HEAD `c674b55` full `c674b55fb20da3011b0b362d5526584d2ff22cdb` + C7 disk `DF_FREE 8908914688` margin `+1466994688`), `UNCHANGED: 11`; C8 flash gate still GATED spec≠dump, C11 `PASS: 0 BLOCKED: 7` unchanged, C13 chain `READINESS-CHAIN: PASS-L5` unchanged; WEBPIT2 ABSENT at its 01:59:12 freeze — snapshot-or-absent there, recheck landing folded here D19-01; boot-cause NONE; harness effect: claim-count tokens asserted, no STATUS20 harness edited by this row; device-gate effect: none — §3 blockers unchanged; device effect: none |

Notes: v18 folded WEBPIT1 `NO-EVIDENCE` (`16384` blocks, `F` unstated)
and left oversize UNKNOWN open (D18-02); v19 folds WEBPIT2 at recheck:
primary sources conflict 512 vs 4096, no pick, but size-only both
clear 1564672 (8388608 / 67108864). That arithmetic does not move
the DEVICE-GATE: the gate still needs same-session on-device
print-pit/pit-parse with stated `F`, because web ≠ on-device dump
and a conflicting factor cannot be stated `F` from the raw entry.
RELEASE16/STATUS20 landings are state rows: release gates
`PASS: 0 BLOCKED: 7` and chain PASS-L5 both unchanged as found.
TMPRECLAIM1 keeps reclaim at HOLD: words only, coordinator-approved
guards after the 2026-12-12 evening crossings — no lane deletes
anything on the strength of this registry row.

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

Notes: Obsolete-4 set restated verbatim for v19 health sweeps (D15-01/D16/D17/D18
carried, no change): `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`. Carried
provenance (unchanged): `TRIAGE2-AUDIT.md` + `SHAFIX42-AUDIT.md`
(`RESULT passes=28 fails=0`, `RESULT passes=21 fails=0`, `cacbb7ad`),
v14 base tokens `GUIDE37-FOLDIN-APPLIED` / `RELEASE12-G3-STILL-BLOCKED-REFINED`.
WEBPIT2/RELEASE16/TMPRECLAIM1/STATUS20 landed rows (D19-01..D19-04) are
§3 gate/capacity facts only: §3 blockers unchanged.

## 2. Readiness chain L1..L5 (all-present)

Link-by-link PRESENT/PASS tokens, sourced. Chain was PASS-L5 at v18
(`READINESS-CHAIN: PASS-L5`, v18 §2) and remains PASS-L5 unchanged as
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
no device evidence. RELEASE16 carries the same fact in release form
`READINESS-CHAIN: PRESENT-L1-L5` (D19-02), STATUS20 carries
`READINESS-CHAIN: PASS-L5` unchanged (D19-04). Live checks bounded
forms only (names/stat sizes).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); v18 L1 tokens agree (PRESENT-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path; producing the binary clears only the script gate / bare-name lookup, not by itself the SCMDIAG class-(a) GenFds-python failure |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134), presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log + R09FD4 MODE-A build log supply actual-build closure for their variants |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc87 tokens |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS; next step is §3 device flash gate words, not a build link |

Chain state: was `READINESS-CHAIN: PASS-L5` (v18), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D19 rows are capacity/state/factor facts).
This lane ran no build and no make; R09FD4 and FD12BUILD builds are
sibling lanes, quoted/observed state-only here.

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v18 + landed
`PITGATE1-AUDIT.md` §§1–3 folded at v16 (D16-01); this lane flashes
nothing. PASS-L5 (§2) is build readiness only, **asset only, not a
fix**, no device evidence. Device-gate blockers (both open, tokens):
PIT dump absent on host (`no PIT dump on host`, `no usable PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`, photo-gated — no
flash+boot photo form on host). PITGATE1 spec LANDED (full decision
table folded v16 D16-01) defines
`BOOT_bytes = parsed_int × F` GO/STOP arithmetic per candidate but
does not clear either blocker. WEBPIT2 landed (D19-01) with verdict
`FACTOR-CONFLICT`: the printed Block Count unit sources disagree
512 B vs 4096 B, both clear every threshold on size only, no pick
made, and web ≠ on-device dump — so `F` stays unstateable from the
raw entry for gate purposes and it clears neither blocker; gate
still PIT-dump device evidence (same-session print-pit/pit-parse on
the exact device). Gate rule unchanged (web ≠ on-device dump).
DISK build capacity (D19-03, §3e) is a separate build gate, not a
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
(v18 §3b carried unchanged):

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
WEBPIT2 effect on this table: none on the gate (D19-01) — landed
`FACTOR-CONFLICT` (`16384` blocks; 512 B → 8388608 B and 4096 B →
67108864 B, both size-GO incl. `BOOT_bytes ≥ 1564672`) quotes web
BOOT byte sizes under two conflicting factors with no pick; the
table changes only on a same-session device print-pit/pit-parse
with stated `F`; no threshold above moves on a web/secondary source.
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
  WEBPIT1-LANDED (D18-02, carried) left this UNKNOWN open: verdict
  "`NO-EVIDENCE` vs the `1564672` B threshold" — one exact-device
  (`SM-A715F`) published PIT (S1 `SM-A715F_PIT.zip`, member
  `A71_EUR_OPEN.pit`, BOOT entry Block Count `16384`, Start
  Block `103435`) with no stated blocks→bytes factor. WEBPIT2-LANDED
  (D19-01) refines the web arithmetic only: verdict
  "`FACTOR-CONFLICT`: primary sources disagree on the
  bytes-per-block unit of the printed `Partition Block Count`
  field (512 B vs 4096 B)" — samloader-rs (§1.3, Device Type `8`
  UFS → 4096 B) vs lk3rd/Samsung header (§1.4, PIT unit 512 B,
  `PIT assumes that a unit size of block is 512 bytes`); Heimdall
  (§1.1) and Samsung Docs (§1.2) state no factor, no pick made.
  Arithmetic (both candidates, size only): `16384*512 = 8388608`
  and `16384*4096 = 67108864`; vs 1564672 both GO (margins
  6823936 / 65544192), and both GO at 1488896 / 1517568 / 1533952 /
  1542144 thresholds too. Consistency tension recorded, not a pick:
  at F=512, BOOT 8388608 B < stock `boot.img.lz4` 17972985 B.
  S2 (`Partition Block Size/Offset: 14336`, `Partition Block Count: 10240`)
  is SM-A716S MISMATCH and S3 is SM-A716B MISMATCH — wrong-device
  print-pit pastes never count toward the verdict. Gate rule
  unchanged (web ≠ on-device dump): even both-factors-GO web
  arithmetic is not flash-GO; only fresh same-session device
  evidence (print-pit rc 0 + pit-parse rc 0 + stated `F` next to
  `parsed_int`, factor conflict resolved by the raw entry itself)
  may close it; gate still PIT-dump device evidence.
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
  photo, photo-gated, none supplied by D19-01..D19-04 landed rows.

### 3e. Disk build capacity (build gate only, not PIT/device gate)

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

- Landed sources (`ASSETS10-AUDIT.md` §1 + `DISKGROWTH1-AUDIT.md` §1/§6 +
  `TMPRECLAIM1-AUDIT.md` §§Live/Verdicts): `DF_FREE 8556138496` ≥ build
  gate 7441920000 — PASS, margin +1114218496
  (`8556138496-7441920000=1114218496`); DISKGROWTH1 probe1
  `DF_FREE_NOW 8914292736` margin +1472372736
  (`8914292736-7441920000=1472372736`) after rebound +358154240;
  TMPRECLAIM1 probe `DF_FREE_NOW 8911900672` margin +1469980672
  (`8911900672-7441920000=1469980672`); DF volatile (±~30MB band),
  re-measure live before any build.
- TMPRECLAIM1 landed effect on this gate: build capacity only (D19-03).
  Reclaim candidates HOLD now — all <24h ACTIVE-UNKNOWN at its probe
  (fd10 age 5.517 h, drivers2 4.013 h, pack10 5.513 h), sizes unchanged
  since DISKGROWTH1/TMPIMAGE6/7 (`tmp/phase-fd10` 929689528 B,
  `tmp/phase-drivers2` 430722241 B, `tmp/phase-pack10` 6232587 B).
  Guard spec (words only, coordinator-approved, nothing deleted by
  this lane): G1 re-run `du -sb` == token; G2 now ≥ 24h crossing AND
  newest mtime unchanged; G3 audits/logs <1h no active-lane match;
  G4 path ≠ `tmp/stockxbl` (`tmp/stockxbl/xbl.elf` 4194304 B keeper
  untouched, NEVER a candidate); G5 coordinator approval; G6 (drivers2
  only) confirm vendor/drivers pristine copy suffices else HOLD.
  Conditional total after guards: `929689528+430722241=1360411769`,
  `1360411769+6232587=1366644356` B. Crossing times (newest+24h):
  fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00,
  pack10 2026-12-12T20:26:51+02:00. Re-census age before any deletion;
  `out/a71-winpe.img` 1677721600 B and `out/a71-esp-rehearsal.img`
  805340672 B are assets, NOT scratch (presumed keepers). No §3b
  `BOOT_bytes ≥` threshold, PIT blocker, or photo blocker is affected
  by disk free.

## 4. Live residuals v19 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V19: 4 — order CONFIRMED same as v18 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v19
delta rows are sibling-landed facts with boot-cause NONE
and device effect none; none supplies device/photo evidence, so no
residual promotes or demotes. WEBPIT2 `FACTOR-CONFLICT` size-only
state (D19-01), TMPRECLAIM1 HOLD state (D19-03) and RELEASE16/STATUS20
gate-state rows (D19-02/D19-04) are not live discriminators and move
no rank.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v19 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v19 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: state/factor facts (D19-01..D19-04) prove gate/doc facts only; flashed-vs-packed device readback remains unproven, and a landed FD12BUILD BUILD PASS is a build-asset fact, NOT a boot-cause / corruption promotion.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v19 row adds margin evidence; FD12 PASS (§2) stocks the canonical asset (207 APPLY, desc 89) but adds no photo/margin discriminator, no rank change without photo.

## 5. Decision tree v19 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v18 §5 / v17 §5 / v16 §5 / v15 §5 / HANGSYNTH13 §5
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH18-AUDIT.md` §5 (itself verbatim vs
`acpi/HANGSYNTH17-AUDIT.md` §5):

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
14 leaves unchanged). D19 landed rows stock no new asset and reword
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
   token, fit UNKNOWN until this gate; WEBPIT2 landed
   `FACTOR-CONFLICT` — `16384` blocks, 512 B → 8388608 B /
   4096 B → 67108864 B both size-GO on web evidence only, no pick,
   D19-01 — closes nothing for flash; gate still same-session
   device PIT-dump evidence, web ≠ on-device dump).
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
   exact candidates, HOLD crossings 2026-12-12 evening) is
   coordinator-approved words only — re-census age, then
   owner/coordinator deletion decision; this registry deletes nothing.
5. **Photo intake.** Whole screen top-to-bottom in focus as soon as
   it freezes, transcribe all visible lines hex-verbatim last-first,
   fill one `PHOTO-INTAKE.md` form per flash+boot: §1 flash record
   (BOOT size / NOT-FOUND, img ≤ BOOT checked), §2 transcription
   (first/last line, ASSERT, `MemoryBaseAddress=` yes/no verbatim,
   `Exception at` 1-line SEC vs ~47-line DXE), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth19.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (4) + sequential D19 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (WEBPIT2-LANDED-FACTOR-CONFLICT-GATE-UNCHANGED
  + verbatim `FACTOR-CONFLICT` verdict quote + arithmetic tokens
  `16384` blocks / `16384*512 = 8388608` / `16384*4096 = 67108864` /
  margins 6823936 + 65544192 vs 1564672 + all-threshold GO margins +
  factor-source tokens (samloader-rs 4096 UFS Device Type `8`,
  lk3rd 512 `PIT assumes that a unit size of block is 512 bytes`) +
  gate-unchanged token web ≠ on-device dump; RELEASE16-LANDED-PASS0-BLOCKED7-BLOCKER-REFINED1
  + `PASS: 0 BLOCKED: 7` / `BLOCKER-REFINED: 1` /
  `READINESS-CHAIN: PRESENT-L1-L5` tokens;
  TMPRECLAIM1-LANDED-RECLAIM-HOLD-GUARDSPEC + `DF_FREE_NOW 8911900672`
  / margin 1469980672 / HOLD crossings / conditional total 1366644356
  arithmetic tokens (build-capacity-only effect, §3e one-line
  `DISK-RECLAIM-TOKEN`); STATUS20-LANDED-CLAIMS13-CHANGED2-UNCHANGED11
  + `CLAIMS: 13` / `8908914688` / `c674b55` tokens;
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
  `1564672` token, `16384` token, smallest-first-flash-candidate token, exact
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
  v18), tree-leaf count statement (`TREE-LEAVES: 14` +
  DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH18-AUDIT.md` §5 and `acpi/HANGSYNTH17-AUDIT.md` §5), live bounded checks (feeds
  symlink lexists/islink/readlink, board sha/size, GenFw stat
  335784 via expected path, GenFds sizes 56034/6664,
  pristine/bisect/seclog/boot10/r08rev/r11rev/r09rev/boot12-fd12
  names+sizes in `out/`; WEBPIT2/RELEASE16/TMPRECLAIM1/STATUS20
  landed-audit key tokens asserted live, ASSETS10-AUDIT DF token
  asserted live, live DF printed snapshot-only, not asserted). No
  builds, no img hashing, no scans >10 MB, no walks beyond named
  paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth19/`,
  flips token `FACTOR-CONFLICT` → `FACTOR-PROVEN` (all occurrences
  in the tmp copy); seeded verify must FAIL rc1; production audit
  untouched (sha256 before/after in harness); seed copy removed by
  the harness.
- Cleanup: `tmp/phase-hangsynth19/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth19-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth19.py`,
`logs/phase-hangsynth19-*.log`. No git ops, no builds, no QEMU.
