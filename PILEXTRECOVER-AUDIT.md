# PILEXTRECOVER audit — `patches/moorea-pil-ext-subsys.patch` (host-only)

Lane PILEXTRECOVER. No device ops, no git commit/push (`git log/show/
cat-file/ls-tree/rev-list` read-only only). Scratch only
`tmp/phase-pilextrecover/`, deleted at lane end (verified empty/absent).
Deliverables: this file, `patches/moorea-pil-ext-subsys.patch`,
`scripts/test-pilextrecover.py`, `logs/phase-pilextrecover-*.log`.

Verdict: **RECOVERED, not recreated.** Blob
`6eb702b0e69cc96a2eea57c8e8687b083445d94c` in commit `483dc51` only
(single distinct blob), restored byte-identical via
`git show > file` (no sparse-config command run). File sha256
`6db013cdf3b07a8302692523c9b4abd8ca68954b91877ec97ec6867a65287422`
(3692 B) — exactly the historical and fresh dry-run
`driver-manifest.json` `patches[]` sha256 for this file. `git status`
clean for the path. This closes the last referenced-patch gap from
PILPGMRECOVER (was 1 of 4 absent).

## 1. Provenance

| Evidence | Result (log) |
|---|---|
| `git log --all -- patches/moorea-pil-ext-subsys.patch` | `483dc51` only (`logs/phase-pilextrecover-provenance-git.log`) |
| `git ls-tree <commit>` + `cat-file -p` per commit | blob `6eb702b0…`, sha256 `6db013cd…7422`, len 3692 (`…-provenance-blobs.log`) |
| `git rev-list --all --objects \| grep pil-ext` | `6eb702b0… patches/moorea-pil-ext-subsys.patch`, 1 distinct blob (`…-provenance-objects.log`) |
| `git ls-files -v patches/` (pre-restore) | `S patches/moorea-pil-ext-subsys.patch`; a71/amss/pil-pgm = `H` (`…-lsfiles.log`) |
| Bounded FS find `find /home/signalss -maxdepth 6 -name moorea-pil-ext-subsys.patch` (pre-restore) | no working-tree copy outside git objects (`…-provenance-fs.log`) |
| Manifest cross-check | `out/driver-manifest.json` pil-ext entry sha256 `6db013cd…`, targets `[qcpilEXT7150.inf, qcsubsys_ext_adsp7150.inf, qcsubsys_ext_cdsp7150.inf]`, `pil_ext_patch: APPLIED` (`…-merged8.log`, `…-dryrun-manifest.log`) |

`stage-drivers.py` expectation (read whole): `PATCHES = [a71, amss,
pil-pgm]` mandatory (lines 50-54), then `PIL_EXT_PATCH =
patches/moorea-pil-ext-subsys.patch` (line 57). Semantics (lines
479-491): extra slot applied after PATCHES[2]; **absent → warning +
`pil_ext_patch: PENDING`, script continues, rc stays 0** (PILPGM
dry-run); **present → `record(apply_patch(...))` +
`pil_ext_patch: APPLIED`** (lines 489-490), summary/manifest carry
the token (525, 546, 561). Missing mandatory patch → uncaught
`FileNotFoundError` rc 1 (contrast). Method unchanged: parse
`+++ b/<rel>`, decode UTF-16LE+BOM INFs to UTF-8 temp copies,
`git apply --whitespace=nowarn` (fallback `patch -p1`), re-encode.

## 2. Scope (recovered patch, 3 INFs / 7 SEC lines / 8 added, 1 removed)

| INF | DEV(s) — merged8 `_HID` + `Alias (\_SB.PSUB, _SUB)` | Added `&SUBSYS_SEC07150` line(s) |
|---|---|---|
| `Extensions/HexagonLoader/qcpilEXT7150.inf` | `DEV_14DF` PIL — PILC `QCOM14DF` (:1619) | `%PIL.DeviceDesc% = PIL_Device_Ext, ACPI\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150` (1) |
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf` | `DEV_141D` ADSP `QCOM141D` (:2579), `DEV_14DF` PIL, `DEV_14DC` PDSR `QCOM14DC` (:1627) | ADSP `DEV_141D`, PIL `DEV_14DF`, PDSR `DEV_14DC` (3) + `-HKR SubsystemLoad\ADSP MemoryReservation 0x1E00000 → +0x2800000` |
| `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf` | `DEV_1423` CDSP `QCOM1423` (:2599), `DEV_14DF` PIL, `DEV_14DC` PDSR | CDSP `DEV_1423`, PIL `DEV_14DF`, PDSR `DEV_14DC` (3) |

DEV multiset: 141D×1, 1423×1, 14DC×2, 14DF×3 = 7 SEC lines. Sister
pattern (`moorea-pil-pgm.patch`): same DEVICE_DESC prefixes, same
`ACPI\VEN_QCOM&DEV_xxxx&SUBSYS_SEC07150` shape inserted between
`&SUBSYS_IDP07150` and `&SUBSYS_QRD07150` neighbours, same
`HKR, SubsystemLoad\<X>` winner-value half (ADSP here ↔ MODEM in
pil-pgm). No invented DEV. PSUB `SEC07150` at merged8 :35
(`…-merged8.log`). Pristine BSP @`3a2f39b`
(`tmp/phase-drivers2/moorea-pristine`, 109 INFs) carries 0
`SEC07150` on all 10 stack targets (`…-apply.log`).

## 3. Stack apply test (pristine → a71 → amss → pil-pgm → pil-ext)

Snapshot-copied all 10 unique stack-target INFs from pristine BSP
into own scratch (`tmp/phase-pilextrecover/bsp-snapshot-targets`),
decoded to UTF-8 copies into `…/stack`, `git apply
--whitespace=nowarn` in stage order (targets disjoint):

- `moorea-a71-subsys.patch` rc=0; `moorea-amss-subsys.patch` rc=0;
  `moorea-pil-pgm.patch` rc=0; `moorea-pil-ext-subsys.patch` rc=0.
  `STACK_RC=0` (`logs/phase-pilextrecover-apply.log`)
- Post-stack SEC counts: BT 1+1, WLAN 2, DXKM 1, qcsubsys 2,
  qcpil **0** (PGCM winner), mpss-ext 3, qcpilEXT **1** (14DF),
  adsp-ext **3** (141D/14DF/14DC) + ADSP `0x2800000`, cdsp-ext
  **3** (1423/14DF/14DC). Total 17.

## 4. stage-drivers dry-run (own tmp dest) + delta vs PILPGM

```
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out tmp/phase-pilextrecover/staging \
  --manifest tmp/phase-pilextrecover/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
```

rc=0: `applied …a71…: 4 INF(s)` → `…amss…: 1` → `…pil-pgm…: 2` →
`applied patches/moorea-pil-ext-subsys.patch: 3 INF(s)` →
`staged 109 INFs (10 patched) … (pil_ext_patch: APPLIED)`,
checklist 59 HIDs ready=55 gap=1 no-inf=3
(`logs/phase-pilextrecover-dryrun.log`, `…-dryrun-manifest.log`).

| Count | PILPGM dry-run (pil-ext absent/PENDING) | This lane (pil-ext APPLIED) | Delta |
|---|---|---|---|
| INFs staged | 109 | 109 | 0 |
| `patched_inf_count` | 7 | **10** | **+3** (the 3 pil-ext INFs) |
| `SEC07150` (`&SUBSYS_SEC07150`) lines | 10 | **17** | **+7** (1+3+3) |
| `SEC07050` exact substring lines | 0 | 0 | 0 (asked token ≠ actual `SEC07150`) |
| `pil_ext_patch` | PENDING | **APPLIED** | slot closed |
| checklist | 59 (55/1/3) | 59 (55/1/3) | 0 (PIL/ADSP/CDSP/PDSR already READY-PLAIN) |

Matches historical full-set claim exactly: a71 5/4 + amss 2/1 +
pil-pgm 3/2 + pil-ext 7/3 = **17 SEC lines / 10 patched INFs**.

## 5. `vendor/drivers` population verdict + validate.py blockers

`scripts/validate.py` (read-only, lines 53-57): `DRIVERS_DIR` from
`config/a71.env` else literal `vendor/drivers`; PASS
`drivers-present` iff dir exists and `len(list(dp.rglob("*.inf"))) > 0`.
No exact subpaths, no SEC07150 lines, no manifest required.

- **Dry-run dest is sufficient content-wise**: own staging tree has
  109 `*.inf` (lowercase, matches case-sensitive glob) — copying it
  to `vendor/drivers` (spec command, VENDRV §4:
  `mkdir -p vendor/drivers && cp -a tmp/phase-pilextrecover/staging/. vendor/drivers/`
  adapted to the canonical staging path) satisfies `drivers-present`.
  This lane does **not** populate `vendor/drivers` (deliver scope:
  patch + audit + harness only; `vendor/drivers` still absent on disk).
- Remaining validate blockers (canonical run, `…-validate.log`, rc 1):
  `FAIL drivers-present …/vendor/drivers missing` (remedy: the copy
  above — no patch gap left), and **`FAIL iso-present WIN11ARM_ISO
  unset (expected until user supplies ISO)` — the only blocker that
  a drivers copy cannot fix**. All other checks PASS. After the copy,
  `FAILURES: iso-present` only, until the user supplies the ISO.

Gap table now: all 4 `stage-drivers.py`-referenced patches present
(a71 `H`, amss `H`, pil-pgm `H`, pil-ext restored). Non-referenced
sparse `moorea-common-acpi.patch` / `moorea-iort-ufs-sdc.patch`
remain absent, out of scope as before.

## 6. Harness

`scripts/test-pilextrecover.py` (stdlib only, own scratch removed
on exit): patch exists + sha256 == recovered blob `6eb702b0…`, 3
targets / 7 SEC lines (141D/1423/14DC×2/14DF×3 shape asserts) /
ADSP winner tokens / 8 added + 1 removed asserts, predecessor
a71 4/5 + amss 1/2 + pil-pgm 2/3 asserts, embedded dry-run counts
(109 INF / 10 patched / 17 SEC07150, delta +3/+7 vs pil-pgm 7/10),
historical-manifest entry + summary if present, stage-drivers stack
order + PIL-ext exact path + PENDING/APPLIED semantics tokens,
validate.py `drivers-present`/`*.inf`/`vendor/drivers` +
`WIN11ARM_ISO` tokens, merged8 PILC/PDSR/ADSP/CDSP `_HID`+`Alias
PSUB _SUB` tokens; seed flips DEV token `DEV_141D→DEV_9999` in a tmp
patch copy → token check must FAIL (`--seed-only` exits 1 with
`SEED-ONLY RESULT: FAIL (expected…)`); live mode (auto-detected
pristine BSP or `--bsp DIR`): pristine 0 SEC07150 on all 10 targets,
stacked a71→amss→pil-pgm→pil-ext `git apply` rc0, pil-ext INFs =
1/3/3 SEC lines + ADSP `0x2800000`, 109-INF census. Static mode
stands alone post-cleanup. Logs:
`logs/phase-pilextrecover-harness.log` (PASS rc0),
`logs/phase-pilextrecover-seed.log` (seed FAIL rc1, expected),
`…-harness-postcleanup.log`, `…-seed-postcleanup.log`,
`…-final-check.log`.

Logs: `phase-pilextrecover-provenance-git.log`, `…-provenance-blobs.log`,
`…-provenance-objects.log`, `…-provenance-fs.log`, `…-lsfiles.log`,
`…-status.log`, `…-materialize.log`, `…-merged8.log`, `…-stage-refs.log`,
`…-apply.log`, `…-dryrun.log`, `…-dryrun-manifest.log`,
`…-validate.log`, `…-harness.log`, `…-seed.log`,
`…-harness-postcleanup.log`, `…-seed-postcleanup.log`, `…-final-check.log`.
