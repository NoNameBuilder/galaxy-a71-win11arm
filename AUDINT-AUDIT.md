# AUDINT audit — stage-drivers-audstack.patch applied live + vendor/drivers restaged (host-only)

Lane AUDINT. Host-only script+vendor restage, no device ops, no git ops.
Scratch only `tmp/phase-audint/` (plus `test-wim-stage.py` internal
`tmp/phase-wimstage/` + its regression `tmp/phase-prodimg/`), all deleted
at lane end (`logs/phase-audint-cleanup.log`). Sources: `acpi/AUDSTACK-AUDIT.md`
(§4 preservation spec), `patches/stage-drivers-audstack.patch`,
`VENDORPOP-AUDIT.md` (original invocation), `TOUCHVENDOR-AUDIT.md` (trio shas).
Deliverables: `scripts/stage-drivers.py` (patched live),
`vendor/drivers/` (restaged), this file, `scripts/test-audint.py`,
`logs/phase-audint-*.log`.

**Verdict: PASS — patch applied rc0 (live sha `070ccd46…` →
`269a2ea5…`, matches AUDSTACK), restage rc0 staged 109 INFs / 12 patched /
19 `&SUBSYS_SEC07150`, trio+`uke_ufs/` restored hash-identical to baseline,
`--verify` PASS (trio EXTRA-IGNORED), validate `drivers-present` PASS,
`test-wim-stage.py` rc0 ALL PASS, harness PASS post-cleanup.**

## 1. Pre / post script sha

| | sha256 | evidence |
|---|---|---|
| Live pre-patch | `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (exact AUDSTACK baseline, no STOP) | `logs/phase-audint-baseline.log` |
| Patch file | `c1a8b7d17104ee737655791463a34f4f08a22d04929c254f6ff58a42f2e105e3` | baseline log |
| Live post-patch | `269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a` (= AUDSTACK tmp result) | `logs/phase-audint-patch.log` |

`git apply --whitespace=nowarn patches/stage-drivers-audstack.patch` rc0,
`python3 -m py_compile scripts/stage-drivers.py` rc0.

## 2. Baseline → post counts

| Measure | Baseline live | Post-restage | Delta |
|---|---|---|---|
| Staged INFs (manifest) | 109 | **109** | 0 |
| INFs on disk (lowercase glob) | 110 (109 + trio) | **110** (109 + trio) | 0 |
| Patched INFs | 10 | **12** | +2 audio |
| `&SUBSYS_SEC07150` lines | 17 | **19** | +2 audio |
| `pil_ext_patch` / `aud_patch` | APPLIED / — | APPLIED / **APPLIED** | step 5 closed |
| Checklist | 59 (55/1/3) | 59 (55/1/3) | 0 |

Delta INFs carry the new SEC lines (grep proof,
`logs/phase-audint-verify.log`):

```
Extensions/Audio/ACDB/qcacsp7150.inf: ADSP\VEN_QCOM&DEV_1424&SUBSYS_SEC07150
Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf: AUDD\VEN_QCOM&DEV_142C&SUBSYS_SEC07150
```

## 3. Preservation — trio + placeholder verbatim

Backup (`cp -a` → `tmp/phase-audint/preserve/`, hash-verified == live,
`logs/phase-audint-preserve.log`), restage per AUDSTACK §4 (mv-aside,
restore, hash-verify == baseline, `logs/phase-audint-restage.log`),
backups deleted with scratch at cleanup (no leftovers in `vendor/`,
`logs/phase-audint-cleanup.log`):

| File | sha256 (baseline = backup = restored) |
|---|---|
| `fingertips556a/FingerTipS556A.inf` | `9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9` |
| `fingertips556a/FingerTipS556A.sys` | `6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7` |
| `fingertips556a/fingertips556a.cat` | `2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052` |
| `uke_ufs/README-STAGING.txt` (only file) | `d045a3a25389eeddb06225e52251a7a51b1fe2badb45dd89f77d89aab24420d8` |

## 4. Restage invocation (exact, AUDSTACK §4 / VENDORPOP form)

```sh
mkdir -p tmp/phase-audint/preserve
cp -a vendor/drivers/fingertips556a tmp/phase-audint/preserve/
cp -a vendor/drivers/uke_ufs tmp/phase-audint/preserve/
sha256sum tmp/phase-audint/preserve/fingertips556a/* tmp/phase-audint/preserve/uke_ufs/*
# dest refusal (fresh_tree :438-447): move old tree aside, never rm blind
mv vendor/drivers tmp/phase-audint/preserve/drivers-prev
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out vendor/drivers \
  --manifest tmp/phase-audint/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
cp -a tmp/phase-audint/preserve/fingertips556a vendor/drivers/
cp -a tmp/phase-audint/preserve/uke_ufs vendor/drivers/
python3 scripts/stage-drivers.py --verify --out vendor/drivers \
  --manifest tmp/phase-audint/driver-manifest.json
```

Stage output rc0 (`logs/phase-audint-restage.log`): 5 applied lines
(a71 4, amss 1, pil-pgm 2, pil-ext 3, **audio 2**), `staged 109 INFs
(12 patched)`, checklist 59 (55/1/3).

Verify rc0 (`logs/phase-audint-verify.log`):
`EXTRA-IGNORED fingertips556a/FingerTipS556A.inf`, `VERIFY PASS: 109 INFs`.
`validate.py`: `PASS drivers-present …: 110 INFs` (110 = 109 staged + trio
INF on disk; sole FAIL `iso-present`, `WIN11ARM_ISO` unset, rc1 expected).

## 5. Harness + regression

- `python3 scripts/test-audint.py` (stdlib, post-cleanup safe — no
  manifest/scratch needed): patched script sha, staged 109 (=110 on disk
  −1 trio), SEC 19, delta-INF tokens, trio+uke shas → PASS rc0
  (`logs/phase-audint-harness.log`, `…-harness-postcleanup.log`).
  `--seed`: flips `SEC07150→SEC07151` in a tmp copy of `qcacsp7150.inf`
  → count 0≠1 FAIL rc1 expected (`logs/phase-audint-seed.log`,
  `…-seed-postcleanup.log`).
- `python3 scripts/test-wim-stage.py` rc0 ALL PASS
  (`logs/phase-audint-wimstage.log`); its internal wimstage/prodimg
  scratch removed in cleanup.
- Note: `scripts/test-audstack.py` still asserts the pre-integration
  vendor baseline (110 INF / 17 SEC); superseded for the live tree by
  `test-audint.py` — not edited in this lane (edited-files scope).

Logs: `logs/phase-audint-baseline.log`, `…-preserve.log`, `…-patch.log`,
`…-restage.log`, `…-verify.log`, `…-harness.log`, `…-seed.log`,
`…-wimstage.log`, `…-cleanup.log`, `…-harness-postcleanup.log`,
`…-seed-postcleanup.log`, `…-final-check.log`.
