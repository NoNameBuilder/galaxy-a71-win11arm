# AMSSRECOVER audit — `patches/moorea-amss-subsys.patch` (host-only)

Lane AMSSRECOVER. No device ops, no git commit/push (`git log/show`/
`cat-file` read-only only). Scratch only `tmp/phase-amssrecover/`,
deleted at lane end (verified empty). Deliverables: this file,
`patches/moorea-amss-subsys.patch`, `scripts/test-amssrecover.py`,
`logs/phase-amssrecover-*.log`.

Verdict: **RECOVERED, not recreated.** The patch blob exists in every
commit; the working-tree file was sparse-skipped (`S`), which is why
`stage-drivers.py --dsdt acpi/merged8/a71-merged8.dsl` died with
`FileNotFoundError` in VENDRV. Restored byte-identical from git blob
`e18d7355c46c8ab6ad9c712eae53e5105f9a4e39` (all 12 commits, single
distinct blob, first seen `483dc51`). File sha256
`9ad0c807dec1729056964aceafbeca6dad0383cc282697f58598a948ed0b6203` —
exactly the historical `out/driver-manifest.json` `patches[]` sha256
for this file. `git status` clean for the path after restore; no
commit made (blob already HEAD).

## 1. Provenance

| Evidence | Result (log) |
|---|---|
| `git log --all -- patches/moorea-amss-subsys.patch` | `483dc51` only (`logs/phase-amssrecover-provenance-git.log`) |
| `git rev-list --all --objects \| grep amss` | blob `e18d7355…` named `patches/moorea-amss-subsys.patch`; 1 distinct blob across all commits |
| `git ls-files -v` | `S patches/moorea-amss-subsys.patch` (sparse skip-worktree) alongside `moorea-pil-pgm.patch` / `moorea-pil-ext-subsys.patch`; `moorea-a71-subsys.patch` = `H` |
| Bounded FS find `/home/signalss -maxdepth 6` (pre-restore) | no working-tree copy outside git objects (`logs/phase-amssrecover-provenance-fs.log`) |
| `grep` scripts | `scripts/stage-drivers.py:52` (PATCHES[1]), `scripts/test-vendrv.py:83,96` |
| Manifest cross-check | `out/driver-manifest.json` amss entry sha256 `9ad0c807…`, targets `[qcsubsys7150.inf]`, `git apply … decoded temp copy` (`logs/phase-amssrecover-manifest.log`) |

`stage-drivers.py` expectation (read whole): `PATCHES = [moorea-a71-
subsys.patch, moorea-amss-subsys.patch, moorea-pil-pgm.patch]`
(lines 50-54), then PIL-ext slot. Method: parse `+++ b/<rel>`
targets, decode UTF-16LE+BOM INFs to UTF-8 temp copies,
`git apply --whitespace=nowarn` (fallback `patch -p1`), re-encode.
Missing mandatory patch file → uncaught `FileNotFoundError` rc 1.

## 2. Scope (recovered patch, 1 INF / 2 lines)

Target INF `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`
exists in pristine BSP `tmp/phase-drivers2/moorea-pristine`
@`3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (109 INFs, 0 pristine
`SEC07150`). Snapshot-copied into own scratch before testing
(target INF sha256 `623597a1…178` both copies; INF list 109 lines).

| INF | DEV (merged8 `_HID`) | Added line(s) |
|---|---|---|
| `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | `DEV_141E` — `Device (AMSS) { Name (_HID, "QCOM141E"); Alias (\_SB.PSUB, _SUB) }`, PSUB `SEC07150` (`a71-merged8.dsl:35,1466-1469`) | `%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` |
| same | same | `%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` |

Shape matches SUBSYS-AUDIT §1a/§4 sole SUBSYS shape
`<prefix>\VEN_QCOM&DEV_xxxx&SUBSYS_<val>`; siblings in same INF are
`&SUBSYS_IDP07150` / `&SUBSYS_QRD07150` lines (:55,73 pristine), to
which the SEC lines are inserted adjacent. No other DEV, no invented
line. SUBSYS §4 note: base INF already carries plain `ACPI\QCOM141E`
(:59/:77), so lines are ranking/exact-match, consistent with patch-1
DXKM/WLAN treatment.

## 3. Apply test (stacked per stage-drivers order)

Decoded UTF-8 copies of the 5 a71+amss target INFs from pristine BSP
in own scratch, `git apply --whitespace=nowarn` in PATCHES order
(a71 first, amss second; targets disjoint):

- `moorea-a71-subsys.patch` rc=0; `moorea-amss-subsys.patch` rc=0.
- Post-stack `SEC07150` counts: BT base 1, BT ext 1, WLAN 2, DXKM 1,
  qcsubsys **2** (MSM + MSM_MQBI, exact lines in §2).
  (`logs/phase-amssrecover-apply.log`, `…-target-inf.log`)

Historical claim test: this patch alone contributes **2 lines /
1 INF**. Combined-set claim (17 lines / 10 patched INFs) is the
4-patch manifest total, verified against
`out/driver-manifest.json`: a71 5/4 + amss 2/1 + pil-pgm
(2 INFs, 3 SEC lines — `qcpil7150.inf` PGCM-only/0 + mpss ext 3) +
pil-ext (3 INFs, 7 SEC lines) = 17/10, `pil_ext_patch: APPLIED`,
checklist 18 (ready 15 / gap 1 / no-INF 2). Harness asserts the
manifest entry + summary when the manifest is present.

## 4. stage-drivers dry-run (own tmp dest)

```
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out tmp/phase-amssrecover/staging \
  --manifest tmp/phase-amssrecover/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
```

rc=1, but advanced exactly one patch past VENDRV:
`applied …moorea-a71-subsys.patch: 4 INF(s)` →
`applied …moorea-amss-subsys.patch: 1 INF(s)` → traceback
`FileNotFoundError: …/patches/moorea-pil-pgm.patch` in
`patch_targets` (PATCHES[2]). No manifest written. Staged
`qcsubsys7150.inf` in the scratch dest carries both SEC07150 lines
re-encoded UTF-16. **Next blocker, exactly:
`patches/moorea-pil-pgm.patch` missing from working tree**
(same sparse-skip class; out of this lane's deliver scope).
(`logs/phase-amssrecover-dryrun.log`)

## 5. Harness

`scripts/test-amssrecover.py` (stdlib only, own scratch removed on
exit): canonical patch token check + seed segment (tmp copy
`SEC07150→SEC07151` must FAIL token check; `--seed-only` exits 1
with `SEED-ONLY RESULT: FAIL (expected…)`), sha256 == recovered
blob, 1 target INF / 2 added lines / DEV_141E shape asserts, a71
4-INF/5-line assert, historical-manifest 10/17 + amss-entry assert
(if present), PATCHES order in the `PATCHES = […]` block, merged8
AMSS `_HID`/`Alias PSUB _SUB` tokens; live mode (auto-detected
pristine BSP or `--bsp DIR`): pristine 0 SEC07150 on all 5 targets,
stacked a71→amss `git apply` rc0, qcsubsys = 2 SEC lines,
109-INF census print. Static mode stands alone post-cleanup.
Logs: `logs/phase-amssrecover-harness.log` (PASS rc0),
`logs/phase-amssrecover-seed.log` (seed FAIL rc1, expected).

Logs: `phase-amssrecover-provenance-git.log`, `…-git2.log`,
`…-fs.log`, `…-manifest.log`, `…-bsp-baseline.log`,
`…-target-inf.log`, `…-apply.log`, `…-dryrun.log`,
`…-harness.log`, `…-seed.log`, `…-harness-postcleanup.log`,
`…-seed-postcleanup.log`, `…-final-check.log`.
