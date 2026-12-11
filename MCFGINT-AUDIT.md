# MCFGINT audit — stage-drivers-mcfgstack.patch applied live + vendor/drivers restaged (host-only)

Lane MCFGINT. Host-only script+vendor restage, no device ops, no git ops.
Scratch only `tmp/phase-mcfgint/` (plus `test-wim-stage.py` internal
`tmp/phase-wimstage/` + its regression `tmp/phase-prodimg/`), all deleted
at lane end (`logs/phase-mcfgint-cleanup.log`). Sources:
`acpi/MCFGSTACK-AUDIT.md` (§4 live-integration spec),
`patches/stage-drivers-mcfgstack.patch`, `AUDINT-AUDIT.md` (§spec exact
invocation/preservation), `TOUCHVENDOR-AUDIT.md` (trio shas).
Deliverables: `scripts/stage-drivers.py` (patched live),
`vendor/drivers/` (restaged SEC 20 + preserved), this file,
`scripts/test-mcfgint.py`, `logs/phase-mcfgint-*.log`.

**Verdict: PASS — patch applied rc0 (live sha `269a2ea5…` →
`db6c118e…`, matches MCFGSTACK), restage rc0 staged 109 INFs / 13 patched /
20 `&SUBSYS_SEC07150`, trio+`uke_ufs/` restored hash-identical to baseline,
`--verify` PASS (trio EXTRA-IGNORED), validate `drivers-present` PASS,
`test-wim-stage.py` rc0 ALL PASS, harness PASS post-cleanup.**

## 1. Pre / post script sha

| | sha256 | evidence |
|---|---|---|
| Live pre-patch | `269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a` (exact AUDINT post state, no STOP) | `logs/phase-mcfgint-baseline.log` |
| Patch file | `2349a268c8a4d96a68d108439cdcea27c13aaba9352e77d8fb47f7169c69476c` | baseline log |
| Live post-patch | `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831` (= MCFGSTACK tmp result) | `logs/phase-mcfgint-patch.log` |

`git apply --whitespace=nowarn patches/stage-drivers-mcfgstack.patch` rc0,
`python3 -m py_compile scripts/stage-drivers.py` rc0.

## 2. Baseline → post counts

| Measure | Baseline live | Post-restage | Delta |
|---|---|---|---|
| Staged INFs (manifest) | 109 | **109** | 0 |
| INFs on disk (lowercase glob) | 110 (109 + trio) | **110** (109 + trio) | 0 |
| Patched INFs | 12 | **13** | +1 mcfg |
| `&SUBSYS_SEC07150` lines | 19 | **20** | +1 mcfg |
| `pil_ext_patch` / `aud_patch` / `mcfg_patch` | APPLIED / APPLIED / — | APPLIED / APPLIED / **APPLIED** | step 6 closed |
| Checklist | 59 (55/1/3) | 59 (55/1/3) | 0 |

Delta INF carries the new SEC line (decoded grep proof,
`logs/phase-mcfgint-verify.log`):

```
Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf: %AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150
```

## 3. Preservation — trio + placeholder verbatim

Backup (`cp -a` → `tmp/phase-mcfgint/preserve/`, hash-verified == live,
`logs/phase-mcfgint-preserve.log`), restage per AUDINT §spec (mv-aside,
restore, hash-verify == baseline, `logs/phase-mcfgint-restore.log`),
backups deleted with scratch at cleanup (no leftovers in `vendor/`,
`logs/phase-mcfgint-cleanup.log`):

| File | sha256 (baseline = backup = restored) |
|---|---|
| `fingertips556a/FingerTipS556A.inf` | `9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9` |
| `fingertips556a/FingerTipS556A.sys` | `6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7` |
| `fingertips556a/fingertips556a.cat` | `2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052` |
| `uke_ufs/README-STAGING.txt` (only file) | `d045a3a25389eeddb06225e52251a7a51b1fe2badb45dd89f77d89aab24420d8` |

## 4. Restage invocation (exact, AUDINT §spec form)

```sh
mkdir -p tmp/phase-mcfgint/preserve
cp -a vendor/drivers/fingertips556a tmp/phase-mcfgint/preserve/
cp -a vendor/drivers/uke_ufs tmp/phase-mcfgint/preserve/
sha256sum tmp/phase-mcfgint/preserve/fingertips556a/* tmp/phase-mcfgint/preserve/uke_ufs/*
# dest refusal (fresh_tree): move old tree aside, never rm blind
mv vendor/drivers tmp/phase-mcfgint/preserve/drivers-prev
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out vendor/drivers \
  --manifest tmp/phase-mcfgint/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
cp -a tmp/phase-mcfgint/preserve/fingertips556a vendor/drivers/
cp -a tmp/phase-mcfgint/preserve/uke_ufs vendor/drivers/
python3 scripts/stage-drivers.py --verify --out vendor/drivers \
  --manifest tmp/phase-mcfgint/driver-manifest.json
```

Stage output rc0 (`logs/phase-mcfgint-restage.log`): 6 applied lines
(a71 4, amss 1, pil-pgm 2, pil-ext 3, audio 2, **mcfg 1**),
`staged 109 INFs (13 patched)`, checklist 59 (55/1/3).

Verify rc0 (`logs/phase-mcfgint-verify.log`):
`EXTRA-IGNORED fingertips556a/FingerTipS556A.inf`, `VERIFY PASS: 109 INFs`.
`validate.py`: `PASS drivers-present …: 110 INFs` (110 = 109 staged + trio
INF on disk; sole FAIL `iso-present`, `WIN11ARM_ISO` unset, rc1 expected).

## 5. Harness + regression

- `python3 scripts/test-mcfgint.py` (stdlib, post-cleanup safe — no
  manifest/scratch needed): patched script sha, staged 109 (=110 on disk
  −1 trio), SEC 20, mcfg+audio delta-INF tokens, trio+uke shas → PASS rc0
  (`logs/phase-mcfgint-harness.log`, `…-harness-postcleanup.log`).
  `--seed`: flips `SEC07150→SEC07151` in a tmp copy of
  `mcfg_subsys_ext7150.inf` → count 0≠1 FAIL rc1 expected
  (`logs/phase-mcfgint-seed.log`, `…-seed-postcleanup.log`).
- `python3 scripts/test-wim-stage.py` rc0 ALL PASS
  (`logs/phase-mcfgint-wimstage.log`); its internal wimstage/prodimg
  scratch removed in cleanup.
- Note: `scripts/test-mcfgstack.py` / `scripts/test-audint.py` still assert
  their pre-integration vendor baselines (AUDSTACK dry / SEC 19); superseded
  for the live tree by `test-mcfgint.py` — not edited in this lane
  (edited-files scope).

Logs: `logs/phase-mcfgint-baseline.log`, `…-preserve.log`, `…-patch.log`,
`…-restage.log`, `…-restore.log`, `…-verify.log`, `…-harness.log`,
`…-seed.log`, `…-wimstage.log`, `…-cleanup.log`,
`…-harness-postcleanup.log`, `…-seed-postcleanup.log`, `…-final-check.log`.
