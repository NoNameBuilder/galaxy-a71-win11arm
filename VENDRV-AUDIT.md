# VENDRV audit — `vendor/drivers` staging manifest for production image (host-only)

Lane VENDRV. No device ops, no image build, no downloads, no git ops.
Scratch only `tmp/phase-vendrv/`, removed at lane end (harness recreates
`tmp/phase-vendrv/test-vendrv/` on demand). Project `vendor/` never
written by this lane; `vendor/dwc3-host` aggregate sha256 unchanged
before/after dry-runs (`394272fe…f7f`, `logs/phase-vendrv-vendor-after.log`),
`vendor/drivers` still absent at lane end (honest).

Verdict: BSP **found locally at lane start** (no clone, no sibling-tmp
reliance). Canonical stage→`vendor/drivers` population is currently
**blocked by 3 missing patch files + 2 missing default DSDT candidates**
(not by the BSP): a dry-run into own scratch copies 766 files / 109 INFs,
applies patch 1 (4 INFs, 5 `SEC07150` lines), then dies rc 1 on missing
`patches/moorea-amss-subsys.patch`. No manifest emitted by that run.
Full-success counts (all patches present) are the historical
`out/driver-manifest.json` + DRIVERS-AUDIT values: 109 INFs, 10 patched
INFs, 17 `SUBSYS_SEC07150` lines. `validate.py` exact blocking token:
`FAIL  drivers-present  …/vendor/drivers missing` (rc 1, alongside
`iso-present  WIN11ARM_ISO unset …`).

## 1. `stage-drivers.py` logic trace

Source: `scripts/stage-drivers.py` (631 lines, read whole). No env vars
are read by the stager at all — source/dest/manifest are CLI-only, with
relative paths resolved against ROOT (script's parent-parent).

| Knob | Default / form | Meaning |
|---|---|---|
| OUT positional or `--out DIR` | `tmp/phase-drivers2/staging` (`DEFAULT_OUT`); giving both is an argparse error | staging dest; `fresh_tree()` may delete+recreate it **only** if resolved under `ROOT/tmp/`; an existing out outside `tmp/` → `FAIL: out … exists outside tmp/ … remove it manually` (so re-staging directly into an existing `vendor/drivers` fails by design — stage in `tmp/`, then `cp -a`) |
| `--src` / `--source DIR` | `tmp/phase-drivers2/moorea-pristine` (`DEFAULT_SRC`) | pristine BSP tree |
| `--manifest PATH` | `out/driver-manifest.json` (`DEFAULT_MANIFEST`) | JSON manifest written **outside** the staged tree by default |
| `--dsdt PATH` | first existing of `acpi/perfect2/a71-perfect2.dsl`, else `acpi/merged/a71-merged.dsl` (`DSDT_CANDIDATES`); neither → `FAIL: no DSDT at […] (or --dsdt)` rc 1 **before** any copy | DSDT parsed for `_HID`/`_SUB`/`_HRV`/`_CID` checklist (never hand-listed) |
| `--extra-patch PATH` (repeatable) | replaces default PIL-ext path `patches/moorea-pil-ext-subsys.patch` | applied after patch 3; missing file → warning + `pil_ext_patch: PENDING`, **not** fatal |
| `--verify` | with OUT + `--manifest` | re-hash staged INFs vs manifest `sha256_after`/`size`; exit 1 naming `MISSING`/`EXTRA`/`HASH-MISMATCH <rel>` |

Source acquisition (`ensure_pristine`): if `--src` holds ≥1 `.inf` and
has `.git`, HEAD must equal pinned
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (`EXPECTED_COMMIT`, MOOREA
`Project-Aloha/windows_silicon_qcom_moorea`) or FAIL; plain tree without
`.git` is accepted unverified; existing dir with no INFs → FAIL; absent
→ shallow clone at that commit (network — **not** done in this lane; BSP
was already present). File selection: **no filtering at all during
copy** — `shutil.copytree(src, out, ignore=".git")` copies the entire
pristine tree verbatim. `.inf` scan (`scan_infs`, for manifest/verify)
is `rglob` with `suffix.lower() == ".inf"`, sorted by relative POSIX
path. All other files (`.sys`, `.cat`?, docs, DLLs…) ride along.

### SEC07150 mechanism (not a file filter)

`SEC07150` never selects/drops files. `PSUB="SEC07150"` is the A71 DSDT
subsystem value; the three mandatory patches **add**
`&SUBSYS_SEC07150` Model lines to specific INFs so exact-match binds:

1. `patches/moorea-a71-subsys.patch` — **present** canonical. 4 INF
   targets / 5 added lines: `Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf`
   (DEV_1471), `Extensions/Bluetooth/qcbtfmuart_ext7150.inf` (DEV_1471),
   `Drivers/WLAN/qcwlan7150.inf` (DEV_142B ×2 install sections),
   `Drivers/Graphics/DXKM/qcdx7150.inf` (DEV_143A GPU).
2. `patches/moorea-amss-subsys.patch` — **absent** canonical (sparse-
   skipped; DRIVERS-AUDIT: `qcsubsys7150.inf` DEV_141E ×2 lines).
3. `patches/moorea-pil-pgm.patch` — **absent** canonical (DRIVERS-AUDIT:
   `qcpil7150.inf` PGCM values only + `qcsubsys_ext_mpss7150.inf`).
4. `patches/moorea-pil-ext-subsys.patch` (PIL-ext slot) — **absent**
   canonical; would be PENDING-skipped, but never reached (patch 2 dies).

Patch method (`apply_patch`): parse `+++ b/<rel>` targets; decode only
those INF(s) UTF-16LE+BOM → temp UTF-8 copy beside staging
(`.decoded-<stem>`, deleted after); `git apply --whitespace=nowarn`
(fallback `patch -p1`); re-encode to original encoding preserving CRLF;
rename back. Each target must change bytes or FAIL. A **missing patch
file is uncaught**: `patch_targets()` `read_text` raises
`FileNotFoundError` → traceback rc 1 (observed §3). After patching, the
stager records per-INF `hid_models`/`hid_codes`/`subsys_lines`
(lines containing `&SUBSYS_`), counts summary
`sec07150_subsys_lines`, and assigns checklist verdicts
`READY-SEC07150-PATCHED` (INF has `&SUBSYS_SEC07150` + DSDT `_SUB`
resolves `SEC07150`) / `READY-PLAIN-HID` / `GAP-*` / `NO-INF-*`.
Full-set historical totals (DRIVERS-AUDIT lane AR +
`out/driver-manifest.json` summary, all 4 patches): **10 patched INFs,
17 `SUBSYS_SEC07150` lines, checklist 18 (ready 15 / gap 1 / no-INF 2),
`pil_ext_patch: APPLIED`**. Manifest `patches[]` target counts 4+1+2+3.

### Dest layout vs consumers (cross-checked)

| Consumer | Expectation (exact) |
|---|---|
| Stager output | BSP layout verbatim under OUT: `Drivers/…`, `Extensions/…`, `Libraries/…`, `Services/…`, `ProvisioningPkgs/…`, `Settings/…`, `docs/…` + root files (766 files total excl. `.git`). No `vendor/drivers` prefix, no per-device subdir invention. |
| `scripts/validate.py:53-57` | `DRIVERS_DIR` from `config/a71.env`, default literal `vendor/drivers` (ROOT-relative; absolute allowed). Pass iff dir exists **and** `len(list(dp.rglob("*.inf"))) > 0`. Case-sensitive `*.inf` glob — Moorea INFs are 109/109 lowercase `.inf`, so the full tree passes. **No exact subpaths, no SEC07150, no manifest requirement.** Missing-dir detail: `{abs path} missing`; check name `drivers-present`. |
| `scripts/test-production-image.py` fixture | fake tree `tmp/phase-prodimg/test/fake-drivers/FakeDev/fakedev.{inf,sys}` + `fake-drivers/driver-manifest.json` (root of drivers dir), passed via builder `--drivers-dir`. Asserts ESP `/A71DRV/driver-manifest.json` hash == fixture manifest. |
| `scripts/make-production-image.py:350-394` (builder contract) | `--drivers-dir`/`DRIVERS_DIR` used as-is: dir must exist, manifest resolved `--manifest` > `<drivers-dir>/driver-manifest.json` > `out/driver-manifest.json` (else FAIL). Tree copied to ESP `::/A71DRV/` skipping root `driver-manifest.json`/`README.txt`. Without `--drivers-dir`/env it runs `stage-drivers.py` itself into `<work>/drivers-staging` (then `vendor/drivers` is only needed for `validate.py`, not the builder). |

## 2. Local BSP inventory (snapshot at lane start)

Bounded search (no downloads): `tmp/phase-drivers2/moorea-pristine`
**exists** (`.git/HEAD` = pinned `3a2f39bc…`, read directly, no git op);
`/home/signalss/a71/tmp`, `…/tmp/reference`, `Downloads` checked — no
other Moorea copy needed/found used. Sibling `tmp/phase-ufswin/` exists
but was **not** used (per lane rule). Counts
(`logs/phase-vendrv-bsp-inventory.log`, `logs/phase-vendrv-groups.log`):

| Measure | Value |
|---|---|
| INF files (`*.inf`, case-insens.) | **109** |
| `.sys` files | **83**; INFs with ≥1 `.sys` sibling in same dir: **74** (35 INF dirs are extension/settings/software INFs with no local `.sys`) |
| All files excl. `.git` | **766** |
| Total size | **294.36 MiB** |
| `SEC07150` in pristine INFs | **0 INFs / 0 occurrences** — expected; patches add the lines (§1). IDP/QRD variants are what pristine carries. |
| INFs with zero QCOM HWID codes | 8 (software/settings: ListenSoundModel sw, BT AddVSC, ufnserialcomposite, EMB ext, qcWMRil lib, FMRadio miniport, qcppmsettings, USBFn defaults) |

Top groups by tree area (109 INFs; themes overlap):

| Tree area / theme | INFs | Notes (representative paths / codes) |
|---|---|---|
| `Drivers/` (top) | 85 | Extensions 15, Libraries 4, Services 3, ProvisioningPkgs 1, Settings 1 |
| `Drivers/SOC` (chipset, QCOM14xx) | 28 | ACPI qcabd (1427), GLINK (148D), GPIO (140D), I2C (1411), PIL/qcpil (14DF), IOMMU (149B), PMIC core/apps/gpio/ext (142E/142F/1430/14E5), SPI, UART (1418), PowerManagement qcpep.wd/wp (1419 + 144x range)… 123 distinct `14xx` codes BSP-wide; **no `41xx` codes** (task's "41xx" = the `14xx` family as stored) |
| Cellular/Modem | 29 theme (Drivers/Cellular 20 + Ext/Lib/Services) | CCID, Diag*, GSI, IPA (1470), IPCRouter (140E), MBB (14B3 ×7 INFs), RemoteFS (1417) |
| Audio | 13 theme (Drivers/Audio 9 + Extensions/Audio 3 + subsys ext) | qcauddev (1425/1437), AudMiniport (142C), ADCM/ACDB (1424), slimbus (1410), ADSPRPC; INVENTORY: IDP-only bind evidence |
| Subsystems / PIL (`qc*`) | 9 theme | `qcsubsys7150` (141D/141E/1420/1422/1423/1499/14AF), `qcpdsr` (14DC), `qcpil7150`+`qcpilEXT7150` (14DF), ADSP/CDSP/MPSS ext INFs |
| GPU/Graphics | 1 | `Drivers/Graphics/DXKM/qcdx7150.inf` (143A) — the one SEC-patched INF that binds a perfect2 device (GPU0) |
| USB | 7 theme (Drivers/USB 3 + USBFn 2 + USBHost 1 + Ext/USB 1) | UCSI (14A9), TypeC PM (147D), USBAudio (1490), XhciFilter (1426/1497), DualRole ext (FFE1 CID) |
| Camera / Sensors / GPS / SAR | 5 / 1 / 1 / 1 | cam ISP/JPEG×2/MIPICSI/Platform (1428/1436/14A4/1435); `qcSensors7150` SSC (146C) only sensor INF |
| WLAN / Bluetooth | 1 / 3 theme (2 coded) | `qcwlan7150` (142B), BT UART+ext (1471) — both SEC-patched by patch 1 |
| Battery/PMIC/Power | 13 theme | battmgr/miniclass/BCL (1431/142D/147F) + PMIC set above |
| **Storage / UFS (uke-adjacent)** | **0** | No Moorea UFS/SD INF: path+text search for `ufs`/`24A5`/`2466` = 0 INFs. `QCOM24A5` (UFS0) + `QCOM2466` (SDC2) are `NO-INF-INBOX-STORAGE` in the checklist; the uke UFS INF lives in the sibling UFSWIN lane (`patches/uke-*`, `patches/ufs-inf-fix.patch`: `ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150`), **not** staged by `stage-drivers.py`. A Moorea-only `vendor/drivers` therefore contains no UFS INF — do not claim otherwise. |
| HALs / FMRadio / Shutdown / RCS | 2 / 3 / 1 / 1 | Timer, WatchDog, FM transport (146F), qcshutdownsvc, RCS service |

INVENTORY.md driver rows agree: WLAN 142B / BT 1471 / GPS `QCOM1472` /
Audio 1425+1437 / GPU 143A are "driver-bound (QRD/IDP), A71 SUBSYS not
present — INF edit needed" ⇒ exactly patch 1's scope for WLAN/BT/GPU.

## 3. Dry-runs (own scratch dest only; `vendor/` untouched)

All runs: `--src tmp/phase-drivers2/moorea-pristine`,
`--manifest tmp/phase-vendrv/driver-manifest.json`,
`--out tmp/phase-vendrv/staging` — never project `vendor/`, never the
default `tmp/phase-drivers2/staging`, never default manifest path.

| Run | rc | Result (log) |
|---|---|---|
| `stage-drivers.py …` (no `--dsdt`, canonical defaults) | 1 | `FAIL: no DSDT at ['acpi/perfect2/a71-perfect2.dsl', 'acpi/merged/a71-merged.dsl'] (or --dsdt)` before any copy (`logs/phase-vendrv-dryrun-nodsdt.log`) — same honest token PRODIMG2 recorded |
| `stage-drivers.py … --dsdt acpi/merged8/a71-merged8.dsl` (local override, exists 161,791 B) | 1 | copytree 766 files → `applied patches/moorea-a71-subsys.patch: 4 INF(s) [git apply …]` → traceback `FileNotFoundError: …/patches/moorea-amss-subsys.patch` in `patch_targets` (`logs/phase-vendrv-dryrun.log`). Staging tree left in scratch: **109 INF / 83 SYS / 766 files / 294.36 MiB**, **no manifest written**. Partial SEC state verifiable in tree: 4 INFs / 5 `SEC07150` occurrences (BT UART ×1, BT ext ×1, WLAN ×2, DXKM ×1) |
| `validate.py` canonical (read-only) | 1 | 5 PASS + `FAIL iso-present WIN11ARM_ISO unset …` + `FAIL drivers-present …/vendor/drivers missing`; `FAILURES: iso-present, drivers-present` (`logs/phase-vendrv-validate.log`) |

Historical full-success reference (not reproduced this lane — would
require the 3 absent patch files + a default DSDT, both outside
deliver scope / no-git-ops rule): PRODIMG2 fixture (HEAD-blob patch +
DSDT copies in fixture scratch) staged **109 INFs / 766 files** rc 0;
DRIVERS-AUDIT lane AR final: **10 patched INFs, 17 SEC lines,
`pil_ext_patch: APPLIED`**, `--verify` PASS. `out/driver-manifest.json`
on disk still carries exactly that summary (not rewritten this lane).

## 4. Populate command spec (single command path, after blockers restored)

Prerequisites (today missing, outside this lane): restore
`patches/moorea-amss-subsys.patch`, `patches/moorea-pil-pgm.patch`,
`patches/moorea-pil-ext-subsys.patch` (last may stay absent → PENDING)
and a default DSDT (`acpi/perfect2/a71-perfect2.dsl` preferred, else
`acpi/merged/a71-merged.dsl`), or pass `--dsdt` explicitly. BSP clone
is only needed if `tmp/phase-drivers2/moorea-pristine` is gone — the
stager then clones it itself at the pinned commit (network, user lane):

```sh
# 1. stage (defaults are exactly these paths; spelled out for the record)
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
    --out tmp/phase-drivers2/staging --manifest out/driver-manifest.json
#    (--dsdt acpi/perfect2/a71-perfect2.dsl   # add only if defaults absent)
python3 scripts/stage-drivers.py --verify --out tmp/phase-drivers2/staging \
    --manifest out/driver-manifest.json        # must print VERIFY PASS

# 2. THE single populate command for validate.py's drivers-present check:
mkdir -p vendor/drivers && cp -a tmp/phase-drivers2/staging/. vendor/drivers/

# 3. optional (builder manifest priority <drivers-dir>/driver-manifest.json):
cp out/driver-manifest.json vendor/drivers/driver-manifest.json

# 4. validate (drivers-present PASSes; set WIN11ARM_ISO in config/a71.env
#    for iso-present — a user-supplied ISO, out of scope here)
python3 scripts/validate.py
```

Resulting `vendor/drivers/` = BSP layout verbatim (`Drivers/…` etc.,
109 `*.inf`) + optional root `driver-manifest.json`; `vendor/dwc3-host`
is a sibling dir and is not touched by `cp -a …/staging/.`. Alternative
without copying: set `DRIVERS_DIR=<abs staging path>` in
`config/a71.env` — `validate.py` accepts it, but the production-image
spec/default is `vendor/drivers`, so the `cp -a` above is the spec.
Equivalent one-liner the builder itself uses when no drivers env is set
is internal (`make-production-image.py` stages into its work dir) —
that path never populates `vendor/drivers`, so `validate.py` would
still FAIL `drivers-present` until step 2 runs.

## 5. Harness

`scripts/test-vendrv.py` (stdlib only): asserts stage/validate/production-
fixture dest tokens in source (`vendor/drivers`, `drivers-present`,
`*.inf` glob, `DEFAULT_SRC/OUT/MANIFEST`, pinned commit, patch list,
DSDT candidates, `&SUBSYS_SEC07150` checklist token, `FakeDev`/fakedev
fixture), live BSP counts when the pristine tree is present (109 INF /
83 SYS / 766 files / 0 pristine SEC07150 / 74 sys-sibling INFs) else the
embedded fallback constants above, a tmp fixture drivers tree satisfying
the `drivers-present` predicate, and audit-file tokens. Seed segment:
flips the dest token `vendor/drivers → vendor/driverz` in a **tmp copy**
of `validate.py`; PASS requires the flipped copy to FAIL the token check
while the canonical file still passes. `--seed-only` runs just that.
Verified post-cleanup: full rc 0 + `--seed-only` rc 0
(`logs/phase-vendrv-harness.log`, `logs/phase-vendrv-seed.log`); scratch
`tmp/phase-vendrv/` removed at lane end and recreated by the harness on
demand. (Recreation leaves an empty `tmp/phase-vendrv/test-vendrv/` —
consistent with sibling lanes' scratch convention.)

Logs: `logs/phase-vendrv-bsp-inventory.log`, `…-groups.log`,
`…-probe.log`, `…-validate.log`, `…-stage-help.log`,
`…-dryrun-nodsdt.log`, `…-dryrun.log`, `…-vendor-snapshot.log`,
`…-vendor-after.log`, `…-harness.log`, `…-seed.log`,
`…-harness-postcleanup.log`, `…-seed-postcleanup.log`,
`…-final-check.log`.
