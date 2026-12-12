# PILPGMRECOVER audit — `patches/moorea-pil-pgm.patch` (host-only)

Lane PILPGMRECOVER. No device ops, no git commit/push (`git log/show/
cat-file/ls-tree` read-only only). Scratch only
`tmp/phase-pilpgmrecover/`, deleted at lane end (verified empty).
Deliverables: this file, `patches/moorea-pil-pgm.patch`,
`scripts/test-pilpgmrecover.py`, `logs/phase-pilpgmrecover-*.log`.

Verdict: **RECOVERED, not recreated.** Blob
`e21d12ff17a9e3c9807829b1731578a950f7f80d` in commit `483dc51` only
(single distinct blob all commits), restored byte-identical via
`git show > file` (no sparse-config command run). File sha256
`d476fad2ac1673e0976357e9602ab94e0aa9a501ba8bc4c4113359b445595bf5`
(1905 B) — exactly the historical `out/driver-manifest.json`
`patches[]` sha256 for this file. `git status` clean for the path.

## 1. Provenance

| Evidence | Result (log) |
|---|---|
| `git log --all -- patches/moorea-pil-pgm.patch` | `483dc51` only (`logs/phase-pilpgmrecover-provenance-git.log`) |
| `git ls-tree <commit>` + `cat-file -p` per commit | blob `e21d12ff…`, sha256 `d476fad2…`, len 1905 (`…-provenance-blobs.log`) |
| `git rev-list --all --objects \| grep pil-pgm` | `e21d12ff… patches/moorea-pil-pgm.patch`, 1 distinct blob (`…-provenance-objects.log`) |
| `git ls-files -v patches/` (pre-restore) | `S patches/moorea-pil-pgm.patch` + `S …moorea-pil-ext-subsys.patch`; a71/amss = `H` (`…-lsfiles.log`) |
| Bounded FS find `/home/signalss -maxdepth 6` (pre-restore) | no working-tree copy outside git objects (`…-provenance-fs.log`) |
| Manifest cross-check | `out/driver-manifest.json` pil-pgm entry sha256 `d476fad2…`, targets `[qcpil7150.inf, qcsubsys_ext_mpss7150.inf]` (`…-dryrun-manifest.log` post-dry-run entry identical) |

`stage-drivers.py` expectation (read whole): `PATCHES = [moorea-a71-
subsys.patch, moorea-amss-subsys.patch, moorea-pil-pgm.patch]`
(lines 50-54), then `PIL_EXT_PATCH = patches/moorea-pil-ext-subsys.
patch` (line 57, graceful PENDING skip). Method: parse `+++ b/<rel>`
targets, decode UTF-16LE+BOM INFs to UTF-8 temp copies,
`git apply --whitespace=nowarn` (fallback `patch -p1`), re-encode.
Missing mandatory patch → uncaught `FileNotFoundError` rc 1 (the
AMSSRECOVER blocker this lane removes).

## 2. Scope (recovered patch, 2 INFs / 3 SEC lines / 4 changed values)

| INF | Change |
|---|---|
| `Drivers/SOC/HexagonLoader/qcpil7150.inf` | PGCM-only, **0 SEC lines**: `BaseAddress 0x8B000000→0x8D000000`, `Size 0xCF00000→0x8C00000` |
| `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` | +3 SEC lines: `DEV_141E` AMSS-Ext, `DEV_14DF` PIL-Ext, `DEV_14DC` PDSR-Ext (`ACPI\VEN_QCOM&DEV_xxxx&SUBSYS_SEC07150`); MODEM `MemoryAddress 0x8B000000→0x8D000000`, `MemoryReservation 0x8400000→0x8C00000` |

Evidence per hunk (no invented values — pristine BSP @`3a2f39b`
`tmp/phase-drivers2/moorea-pristine`, 0 pristine `SEC07150` on all 7
stack targets; target INF sha256 pristine==snapshot in
`…-target-inf.log`): PGCM pristine `0x8B000000/0xCF00000` =
`acpi/PILFW-AUDIT.md` PGCM section (qcpil7150.inf:107-108, only PGCM
occurrence); modem winner `0x8D000000+0x8C00000` = PILFW/PIL-AUDIT
traced ext_mpss `SubsystemLoad\MODEM` values. **Conflict preserved:**
PILFW verdict keeps pristine PGCM until allocation proven UNKNOWN —
this patch (historical, recovered as-is) resizes PGCM to the modem
winner; recovery does not endorse that half. SEC devices match
merged8: PILC `QCOM14DF` + `Alias (\_SB.PSUB, _SUB)` (:1617-1622),
PDSR `QCOM14DC` (:1625-1630), AMSS `QCOM141E` (:1468), PSUB
`SEC07150` (:35) (`…-merged8.log`).

## 3. Apply test (stacked per stage-drivers order)

Snapshot-copied all 7 stack-target INFs from pristine BSP into own
scratch, decoded to UTF-8 copies, `git apply --whitespace=nowarn`
in PATCHES order (targets disjoint):

- `moorea-a71-subsys.patch` rc=0; `moorea-amss-subsys.patch` rc=0;
  `moorea-pil-pgm.patch` rc=0. (`logs/phase-pilpgmrecover-apply.log`)
- Post-stack SEC counts: BT 1+1, WLAN 2, DXKM 1, qcsubsys 2,
  qcpil **0** (PGCM winner values present), mpss-ext **3**
  (141E/14DF/14DC) + MODEM winner values.

Historical claim: pil-pgm alone = 2 INFs / 3 SEC lines. Combined
4-patch manifest total 17 SEC lines / 10 patched INFs (a71 5/4 +
amss 2/1 + pil-pgm 3/2 + pil-ext 7/3); harness asserts the
manifest entry + summary when present.

## 4. stage-drivers dry-run (own tmp dest)

```
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out tmp/phase-pilpgmrecover/staging \
  --manifest tmp/phase-pilpgmrecover/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
```

rc=0 — advanced past AMSSRECOVER's blocker exactly:
`applied …moorea-a71-subsys.patch: 4 INF(s)` →
`applied …moorea-amss-subsys.patch: 1 INF(s)` →
`applied …moorea-pil-pgm.patch: 2 INF(s)` →
`WARNING: extra patch missing, skipping (pil_ext_patch: PENDING):
patches/moorea-pil-ext-subsys.patch` →
`staged 109 INFs (7 patched) … (pil_ext_patch: PENDING)`,
checklist 59 HIDs ready=55 gap=1 no-inf=3, SEC lines=10
(5+2+0+3). (`logs/phase-pilpgmrecover-dryrun.log`,
`…-dryrun-manifest.log`) **Next blocker, exactly:
`patches/moorea-pil-ext-subsys.patch` missing → token
`pil_ext_patch: PENDING` (non-fatal warning; rc stays 0).** No
other missing patch/file/token blocks the merged8 dry-run.

## 5. Gap table — all `patches/moorea-*.patch` referenced by `stage-drivers.py`

Source grep (`…-stage-refs.log`): lines 51-53 (`PATCHES`), 57
(`PIL_EXT_PATCH`); docstring mentions lines 9-10/34-35 same files.

| # | Referenced patch (in order) | Slot | Present after lane? | Blob (HEAD, read-only) |
|---|---|---|---|---|
| 1 | `patches/moorea-a71-subsys.patch` | PATCHES[0] mandatory | yes (`H`) | `5e641ece…` |
| 2 | `patches/moorea-amss-subsys.patch` | PATCHES[1] mandatory (AMSSRECOVER) | yes (`H`) | `e18d7355…` sha256 `9ad0c807…6203` |
| 3 | `patches/moorea-pil-pgm.patch` | PATCHES[2] mandatory (**this lane**) | **yes — restored** | `e21d12ff…` sha256 `d476fad2…595bf5` |
| 4 | `patches/moorea-pil-ext-subsys.patch` | PIL-ext extra slot (PENDING-skip) | **no (`S`, file absent)** | `6eb702b0…` sha256 `6db013cd…7422` (3692 B, `…-pilext-blob.log`, NOT materialized) |

**Remaining gaps: 1** (`moorea-pil-ext-subsys.patch`, follow-up lane
same sparse-recovery class). Non-referenced sparse files
`moorea-common-acpi.patch` / `moorea-iort-ufs-sdc.patch` are also
absent (`S`) but are **not** referenced by `stage-drivers.py` —
excluded from the gap count (`…-gap-presence.log`).

## 6. Harness

`scripts/test-pilpgmrecover.py` (stdlib only, own scratch removed
on exit): patch exists + sha256 == recovered blob, 2 targets /
3 SEC lines (141E/14DC/14DF shapes) / PGCM+MODEM winner tokens /
7 added + 4 removed asserts, a71 4-INF/5-line + amss 1-INF/2-line
asserts, historical-manifest pil-pgm entry + 10/17 summary (if
present), stage-drivers stack-order + PIL-ext slot asserts,
dry-run blocker tokens embedded (`patches/moorea-pil-ext-subsys.
patch`, `pil_ext_patch: PENDING`, warning token — in source, this
audit, and the harness constants), merged8 PILC/PDSR/AMSS tokens;
seed segment flips target INF token `qcpil7150.inf→qcpil9999.inf`
in a tmp copy → token check must FAIL (`--seed-only` exits 1 with
`SEED-ONLY RESULT: FAIL (expected…)`); live mode (auto-detected
pristine BSP or `--bsp DIR`): pristine 0 SEC07150 on all 7
targets, stacked a71→amss→pil-pgm `git apply` rc0, mpss-ext = 3
SEC lines + MODEM winner, qcpil = 0 SEC + PGCM winner, 109-INF
census print. Static mode stands alone post-cleanup.
Logs: `logs/phase-pilpgmrecover-harness.log` (PASS rc0),
`logs/phase-pilpgmrecover-seed.log` (seed FAIL rc1, expected).

Logs: `phase-pilpgmrecover-lsfiles.log`, `…-provenance-git.log`,
`…-provenance-blobs.log`, `…-provenance-objects.log`, `…-fs.log`,
`…-materialize.log`, `…-stage-refs.log`, `…-target-inf.log`,
`…-apply.log`, `…-merged8.log`, `…-dryrun.log`,
`…-dryrun-manifest.log`, `…-gap-presence.log`, `…-pilext-blob.log`,
`…-harness.log`, `…-seed.log`, `…-harness-postcleanup.log`,
`…-seed-postcleanup.log`, `…-final-check.log`.
