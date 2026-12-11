# VENDORPOP audit — `vendor/drivers` populated via stage-drivers (host-only)

Lane VENDORPOP. Host-only staging, no device ops, no image build, no
git ops (read-only `git check-ignore` / `git -C … rev-parse` only).
Scratch only `tmp/phase-vendorpop/`, deleted at lane end (verified
below). Deliverables: `vendor/drivers/` tree (gitignored staging,
kept), this file, `scripts/test-vendorpop.py`,
`logs/phase-vendorpop-*.log`.

Verdict: **`vendor/drivers` POPULATED** — 109 INFs, 10 patched,
17 `&SUBSYS_SEC07150` lines, `pil_ext_patch: APPLIED`, matching the
PILEXTRECOVER dry-run exactly. `validate.py`: `drivers-present`
PASS, `iso-present` FAIL only (rc 1, `WIN11ARM_ISO` unset). No
other FAILs.

## 1. Prechecks (STOP conditions — all clear, no STOP)

| # | Check | Result (log) |
|---|---|---|
| 1 | `git check-ignore -v vendor/drivers` | `.gitignore:23:vendor/*	vendor/drivers`, rc 0 — gitignored, repo not polluted (`logs/phase-vendorpop-prechecks.log`) |
| 2 | BSP source `tmp/phase-drivers2/moorea-pristine` @`3a2f39b` | present, `.git/HEAD` + `rev-parse HEAD` = `3a2f39bc612f648c1e12c6dfa38821229b0e95c7`, INF count 109 (case-insens. and lowercase). No re-clone needed |
| 3 | `vendor/drivers` currently absent/empty | absent on disk (`vendor/` held only `dwc3-host`); no unexpected content |

Also present at precheck: `--dsdt acpi/merged8/a71-merged8.dsl`
(161,791 B); all 4 patches (a71 `e7e196cb…`, amss `9ad0c807…`,
pil-pgm `d476fad2…`, pil-ext `6db013cd…` — last two sha256 match
PILPGMRECOVER / PILEXTRECOVER recovered blobs).

## 2. Invocation (exact)

Per `scripts/stage-drivers.py` (CLI-only source/dest/manifest,
`--dsdt` override; `fresh_tree` refuses an existing out outside
`tmp/`, so direct staging into the absent `vendor/drivers` is the
permitted path) and the PILEXTRECOVER dry-run form, with dest
moved to the deliverable:

```
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out vendor/drivers \
  --manifest tmp/phase-vendorpop/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
```

rc=0 (`logs/phase-vendorpop-stage.log`):

```
applied patches/moorea-a71-subsys.patch: 4 INF(s) [git apply --whitespace=nowarn on decoded temp copy]
applied patches/moorea-amss-subsys.patch: 1 INF(s) [git apply …]
applied patches/moorea-pil-pgm.patch: 2 INF(s) [git apply …]
applied patches/moorea-pil-ext-subsys.patch: 3 INF(s) [git apply …]
staged 109 INFs (10 patched) -> …/vendor/drivers (pil_ext_patch: APPLIED)
checklist: 59 HIDs ready=55 gap=1 no-inf=3
```

The manifest went to own scratch (deleted with it at cleanup); the
delivered `vendor/drivers/` tree carries no manifest inside it.

## 3. Dest verification (counts)

Decoded-INF census of `vendor/drivers` (`logs/phase-vendorpop-verify.log`,
`…-counts.log`); manifest summary agrees on every field:

| Measure | Value | Expected (PILEXT dry-run) |
|---|---|---|
| INF files (`*.inf` lowercase glob = case-insens.) | **109** | 109 |
| Patched INFs (manifest `patched=true`) | **10** | 10 |
| `&SUBSYS_SEC07150` lines (decoded) | **17** (occurrences also 17) | 17 |
| Total files | 766 (83 `.sys`) | 766 |
| Size | 308,655,074 B = **294.36 MiB** (308.66 MB) | — |
| `pil_ext_patch` | `APPLIED` | APPLIED |
| Checklist | 59 HIDs, ready=55 gap=1 no-inf=3 | 59 (55/1/3) |

Per-INF SEC07150 lines: qcbtfmuart7150 1, qcdx7150 1, qcsubsys7150 2,
qcwlan7150 2, qcbtfmuart_ext7150 1, qcpilEXT7150 1,
qcsubsys_ext_adsp7150 3, qcsubsys_ext_cdsp7150 3,
qcsubsys_ext_mpss7150 3 (=17); qcpil7150 0 (PGCM-only patch,
winner `0x8D000000`/`0x8C00000` verified present by harness).

Patched INF list == PILEXT dry-run list (manifest `patches[]` targets
union == `patched=true` paths == the 4 patch files' `+++ b/` targets,
10/10, `sorted_equal=True`):

```
Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf        (a71)
Drivers/Graphics/DXKM/qcdx7150.inf                   (a71)
Drivers/SOC/HexagonLoader/qcpil7150.inf              (pil-pgm)
Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf (amss)
Drivers/WLAN/qcwlan7150.inf                          (a71)
Extensions/Bluetooth/qcbtfmuart_ext7150.inf          (a71)
Extensions/HexagonLoader/qcpilEXT7150.inf            (pil-ext)
Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf (pil-ext)
Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf (pil-ext)
Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf (pil-pgm)
```

## 4. validate.py verdicts

`python3 scripts/validate.py` → rc 1 (`logs/phase-vendorpop-validate.log`,
full output):

```
PASS  config-exists  …/config/a71.env
PASS  partition-sizes  ESP=512 MiB IMAGE=32768 MiB
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
PASS  drivers-present  …/vendor/drivers: 109 INFs
INFO  image absent (…/out/a71-win11arm.img); run `make image` with ISO+drivers
PASS  doc-README.md  13300 bytes
PASS  doc-INVENTORY.md  6486 bytes
PASS  doc-RESEARCH.md  20708 bytes

FAILURES: iso-present
```

`drivers-present` PASS (exact criterion, validate.py:53-57: dir
exists + `rglob("*.inf")` > 0). Sole FAIL is `iso-present`
(`WIN11ARM_ISO` unset) — not fixable by drivers, left as-is. No
other FAILs.

## 5. Harness

`scripts/test-vendorpop.py` (stdlib only, own scratch removed on
exit): asserts `vendor/drivers` exists, INF count 109 (case-insens.
and the validate lowercase glob), total `&SUBSYS_SEC07150` == 17
with per-INF shape for the 9 SEC INFs, all 10 expected patched INF
paths present, qcpil7150 PGCM winner tokens + 0 SEC lines, no
`SEC07151` tokens; runs `validate.py` via subprocess and asserts
the `PASS  drivers-present` + `109 INFs` token lines and no
`FAIL  drivers-present` (rc asserted only to be 0, or 1 with
`FAILURES: iso-present` solely — token-based, since the ISO FAIL
makes rc 1). Seed: tmp copy of `qcbtfmuart_ext7150.inf` flipped
`SEC07150→SEC07151`; normal mode asserts the flipped copy drops to
0 SEC lines (sub-check, overall PASS); `--seed-only` asserts the
flipped count still equals the original 1 and FAILs by design
(rc 1, `SEED-ONLY RESULT: FAIL (expected: …)`), proving the count
assert fires. Logs: `logs/phase-vendorpop-harness.log` (PASS rc0),
`…-seed.log` (seed FAIL rc1, expected), `…-harness-postcleanup.log`,
`…-seed-postcleanup.log`, `…-final-check.log` (post-cleanup reruns).

Logs: `logs/phase-vendorpop-prechecks.log`, `…-stage.log`,
`…-verify.log`, `…-counts.log`, `…-validate.log`, `…-harness.log`,
`…-seed.log`, `…-harness-postcleanup.log`, `…-seed-postcleanup.log`,
`…-final-check.log`.
