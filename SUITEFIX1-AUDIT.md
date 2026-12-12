# SUITEFIX1-AUDIT — 5 STILL-FAIL real-candidate harnesses + guide12 + guide sweep

Caps honored: LIGHT only, no QEMU/emulation, no EDK2 builds, Python stdlib
only, `nice -n 10`, ≤60s/harness (guide12 ≤120s once per run). Scratch only
`tmp/phase-suitefix1/` (seed copy, self-cleaned; verified absent at end).
`tmp/phase-runner1/` untouched (read-only report).
Logs: `logs/phase-suitefix1-{repro1,uke-repro,guide12-run1,checker-live,harness,seed}.log`.

Provenance (stated plainly): at lane start the working tree already carried
uncommitted fixes to the six harnesses (mtimes 15:53, after SUITETRIAGE1
15:46; `git diff` quoted per case below). This lane reproduced every case
against the triage spotcheck log, discriminated harness-stale vs product-bug
with live evidence, verified each fix live rc0, and made no product-script
edits and no TEST-GUIDE.md edits (sweep found no stale token — table §7).

## Per-case repro → root cause → fix → rc0 proof

Original repro head-lines are from `logs/phase-suitetriage1-spotcheck.log`
(all rc=1 there) and RUNNER1-AUDIT.md; live re-runs this lane quoted in
`logs/phase-suitefix1-repro1.log` unless noted.

### 1. test-muperfect.py — missing fd-build-windows8.sh

- Repro (triage): `FileNotFoundError: [Errno 2] No such file or directory:
  'scripts/fd-build-windows8.sh'` at harness L478; run-set head
  `Traceback (most recent call last):` rc=1.
- Current truth: only `fd-build-windows9/10/11.sh` exist.
  `scripts/fd-build-windows11.sh` sha256
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
  (= f047066b… canonical per FD11BUILD2) and carries the asserted geometry
  (L293/L305: `FD_BASE=0x9FC00000 FD_SIZE=0x300000`, `-D FD_BLOCKS=768`).
- Fix (in tree, `git diff`): L479-481 read `fd-build-windows11.sh` instead of
  `fd-build-windows8.sh`; docstring L146-148 names windows11 canonical.
  Assertions unchanged in strength (same FD geometry tokens vs toml).
- Proof: live rc0, 55 checks, `BOOTSHIM_MISMATCHES=0`, `RESULT PASS`
  (repro1.log; `PASS fd-build-windows11 hardcoded FD geometry == toml`).

### 2. test-chksum2.py — stale windows11 FD sha pin

- Repro (triage): `FAIL windows11 sha256 pinned b6444567515dec19...`
  (detail prints actual[:16]; pinned value at HEAD was
  `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1`).
- Current truth: harness tracks `out/SILICIUM_UEFI-windows11.fd` (FD11
  canonical repack, TEST-GUIDE L635 pins the same sha). Live sha256sum:
  `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`.
  FD12 `853c87ce…` / FD15 `9d5cf2e4…` / FD16 `1b12a6d2…` are different
  artifacts this harness does not read — pinning those here would be wrong.
- Fix (in tree): FDS windows11 pin `5989059b…` → `b6444567…` (one line).
  Inner-length/FFS expectations untouched (0x8CE000 / 97, still live-true).
- Proof: live rc0 (`PASS windows11 sha256 pinned b6444567515dec19...`,
  `RESULT: PASS`, repro1.log).

### 3. test-dwc3-hunt.py — patch drift (xhci-input)

- Repro (triage): `FAIL a71pkg-xhci-input.patch applies rc0` (exit=1);
  preceding `a71pkg-fv-trim.patch` applied rc0.
- Current truth: `scripts/fd-build-windows11.sh` L21-22 — "`a71pkg-fv-trim.patch`
  EXCLUDED (that patch file is NOT applied here);
  `patches/a71pkg-fv-trim-fix.patch` applied instead"; L69-71 stack order
  fv-trim-fix → xhci-input → dwc3-host LAST. Drift direction: harness stale,
  live FD11 canonical stack correct-by-FD11BUILD.
- Fix (in tree): stack candidate `a71pkg-fv-trim.patch` →
  `a71pkg-fv-trim-fix.patch`; copy the xhci-input second target into the
  patch-test work tree (new `DSC_INC_REL =
  Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc` in the copied rels —
  patch headers confirm xhci-input touches DXE.inc + SiliciumPkg.dsc.inc;
  the missing copy was the apply failure, not patch content drift).
- Proof: live rc0 — `PATCH-STEP a71pkg-fv-trim-fix.patch exit=0`,
  `a71pkg-xhci-input.patch exit=0`, `a71pkg-dwc3-host.patch exit=0`,
  `FINAL DXE.inc INF count=78`, order + consumers PASS (repro1.log).

### 4. test-hostguide.py — 1 stale pin (failures: 1)

- Repro (triage): all guide-token PASS lines, then `failures: 1` rc=1.
- Discrimination: the WINDOWS-HOST-GUIDE tokens (L153-160) all PASS live
  today, before and after; the single stale pin was `STAGE_SHA` at HEAD
  `7b45ef9cee6b…` vs live `scripts/stage-drivers.py` sha256
  `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
  (sha256sum verified this lane; same live value as SUITETRIAGE1
  SNAPSHOT-SHA cluster). Not a product bug — stage-drivers moved, pin stale.
- Fix (in tree): `STAGE_SHA` → `9d873d38…` (one line).
- Proof: live rc0 (`PASS stage-drivers sha256=9d873d38…`, `failures: 0`,
  repro1.log).

### 5. test-uke-port2.py — `port1 defines None` ×6

- Repro (triage): `FAIL port1-defines mismatches=['UFS_QCOM_REG_UFS_CFG1=None!=0xdc',
  'UFS_QCOM_REG_UFS_CFG0=None!=0xd8', 'UFS_QCOM_REG_HW_VERSION=None!=0xe4',
  'UFS_SM7150_CORE_CLK_MAX_MHZ=None!=0xc8', 'UFS_SM7150_UNIPRO_CLK_MAX_MHZ=None!=0x96',
  'UFS_PA_PWRMODEUSERDATA5_PREV4=None!=0x7fff']` plus port1-code and
  inf-cosmetic FAILs (19 pass / 4 fail / 1 warn).
- Discrimination — HARNESS stale, not product: this harness clones
  MuxYang/uke-woa-repository itself and applies port1+port2; `stage-drivers.py`
  is not involved. Root cause in harness clone logic: depth-1 clone holds only
  the branch tip, `git checkout <pinned 7051f4a6…>` failed silently
  ("reference not found"), HEAD stayed at tip → clone-pin counted FAIL →
  `live=False` → FIXTURE-FALLBACK against port2 patch text only, which by
  construction lacks the port1 defines (they live upstream / in port1).
- Fix (in tree): fetch the pinned commit then checkout FETCH_HEAD:
  `git fetch --depth 1 origin 7051f4a6…` + `git checkout -q FETCH_HEAD`
  (uke-port2.py L287-290).
- Proof: live rc0 in LIVE-tree mode (`PASS clone-pin
  HEAD=7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`, `apply-port1 rc=0/0`,
  `apply-port2-stacked rc=0/0`, `PASS port1-defines mismatches=[]`,
  `PASS port1-code missing=[]`, 25/25 pass, uke-repro.log wall 3.41s).
  No `scripts/stage-drivers.py` edit made or needed; no FUZZFIX3 stage
  baseline rerun required (stage script untouched — sha still 9d873d38…).

### 6. test-guide12.py TIMEOUT — verdict

GUIDE12_VERDICT=FAST-PASS (live): rc0, wall 2.0s, 90/90 checks
(`logs/phase-suitefix1-guide12-run1.log`), rerun inside test-suitefix1.py
same verdict. Not a hang, not legit-slow: the harness hashes a fixed row set
(~1×1.6GB winpe + 18×1.5MB boot imgs) with no subprocess/network; no loop
found (code read end-to-end). Suite-time kill at 30s with zero captured
lines is consistent with transient load during the 24-min concurrent-lane
full run plus stdout buffering on a captured pipe (nothing flushes before
kill). Runner guidance: guide12 needs ≥60s `--timeout` (the runner default)
under suite load; a 30s cap is too tight for it in a loaded full run.
No harness edit by this lane (candidate-row parsing for boot13-16 already
in tree; live PASS includes those rows).

## 7. GUIDE STALE-PIN SWEEP (TEST-GUIDE.md, single-writer this lane)

Greps run: `74/0/47`, `84da7462`, `b66dba1d`, `edd8c0ea`, `5770ae88`,
`da27d318`, `24ef4fed`, `52a994d9`, `32f918be`, `88/0/39`, moorea-parsed
phrases, plus full 64-hex pin inventory (34 unique) cross-checked live.

| Token / pin | Live truth (this lane) | In guide? | Action |
|---|---|---|---|
| checker counts `74/0/47` | default merged8 run live: `SUMMARY pass=74 fail=0 warn=45` rc0 (`logs/phase-suitefix1-checker-live.log`) | guide L639 says `74 pass / 0 fail / 45 warn` for exactly that command — matches live | none (correct) |
| Moorea explicit `88/0/39 parsed=7` | CHECKMOOREA1 mode `--moorea` explicit (different command) | not stated in guide (only Moorea mention L328, UFS BSP) | none — no stale token to update |
| checker sha `24ef4fed…` (`scripts/check-acpi.py`) | sha256sum = `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` | not pinned in guide | none |
| old checker/stage shas `84da7462`, `b66dba1d` | — | absent (grep rc=1) | none |
| prodimg sha `da27d318…` (`scripts/make-production-image.py`) | sha256sum = `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (actual lineage; no 5770ae88) | not pinned (named only L317/389/581/789); no `edd8c0ea` | none |
| rehearse-flash `52a994d9…` / rehearse-winpe-deploy `32f918be…` | sha256sum match prompt truths exactly | not pinned (named only) | none |
| FD12 embedded `853c87ce…` | FD12BUILD-AUDIT + guide L663 agree | present, correct | none |
| FD11 prior sha `5989059b…` (guide L634) | correctly dated historical ("prior FD sha256 … is **not** the live FD") | present as history | none (leave) |

Result: zero stale tokens; TEST-GUIDE.md unchanged by this lane.
`scripts/test-guidecur1.py` re-run after sweep: PASS rc0 (44 checks);
its tokens needed no update. `scripts/test-suitetriage1.py` spot re-run:
PASS rc0 (historical counts token untouched, as required).

## 8. rc0 proof table (this lane, live)

| Harness | Repro (triage) | Live now | Evidence |
|---|---|---|---|
| test-muperfect.py | rc1 FileNotFoundError windows8 | rc0 55 checks | repro1.log |
| test-chksum2.py | rc1 sha pin FAIL | rc0 | repro1.log |
| test-dwc3-hunt.py | rc1 xhci-input apply FAIL | rc0, DXE=78 | repro1.log |
| test-hostguide.py | rc1 failures: 1 | rc0 failures: 0 | repro1.log |
| test-uke-port2.py | rc1 port1-defines None ×6 | rc0 25/25 LIVE-tree | uke-repro.log |
| test-guide12.py | TIMEOUT 30s no output | rc0 2.0s 90/90 ×2 | guide12-run1.log + harness.log |
| test-suitefix1.py | new | rc0 default / rc1 seed | harness.log / seed.log |
| test-guidecur1.py | baseline | rc0 | sweep re-run |
| test-suitetriage1.py | baseline | rc0 | sweep re-run |

## 9. Files changed (deliverables)

- `SUITEFIX1-AUDIT.md` (this file) — new.
- `scripts/test-suitefix1.py` — new meta-harness (seed flips b644 pin in
  tmp audit copy → rc1; default reruns 5 fixed + guide12 verdict token → rc0).
- Fixed harnesses (fixes pre-existing in tree at lane start, verified live
  rc0 this lane; `git diff` vs HEAD): `scripts/test-muperfect.py`,
  `scripts/test-chksum2.py`, `scripts/test-dwc3-hunt.py`,
  `scripts/test-hostguide.py`, `scripts/test-uke-port2.py`,
  `scripts/test-guide12.py` (candidate-row parsing).
- `logs/phase-suitefix1-*.log` — repro/runs/seed evidence.
- No product-script edits. No TEST-GUIDE.md edits (sweep §7).
- Scratch `tmp/phase-suitefix1/` cleaned, verified absent.
