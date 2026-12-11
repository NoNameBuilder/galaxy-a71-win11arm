# UKESTAGE audit — uke_ufs package staging subdir in vendor/drivers

Lane UKESTAGE. Host-only static + staging-dir creation, no device ops,
no driver build, no git ops. Scratch only `tmp/phase-ukestage/`,
deleted at lane end (post-cleanup harness static mode covers reruns).
Deliverables: `vendor/drivers/uke_ufs/README-STAGING.txt` (gitignored
staging placeholder, like tas256X_win spec in TASSTAGE-AUDIT),
`patches/stage-drivers-ukefix.patch` (EXTRA proven, below),
`scripts/test-ukestage.py`, `logs/phase-ukestage-*.log`.

Verdicts:

- **Subdir: `vendor/drivers/uke_ufs/`** — INF basename dir, following
  the `vendor/drivers/tas256X_win/` precedent (TASSTAGE §3a: dir name
  = INF stem, case verbatim). uke INF is `uke_ufs.inf`
  (`CatalogFile = uke_ufs.cat`, UKEWINBUILD-AUDIT §2/§4), so the
  staging dir is `uke_ufs/`. This supersedes the UKEWINBUILD §4
  *proposed* `Storage/UKEUFS/` path, which WINDOWS-HOST-GUIDE §4 marks
  UNKNOWN ("no in-tree code defines it; exact subdir is UNKNOWN until
  an integrator defines it"). This lane defines it: `uke_ufs/`.
  No collision: no `uke_ufs` dir and no `Storage/` dir existed in the
  Moorea BSP tree (census below); the only `uke_ufs` dir after this
  lane is the new top-level placeholder.
- **stage-drivers `--verify`: EXTRA proven, YES.** Live
  `cmd_verify` allowlists only `tas256X_win/tas256X_win.inf`
  (plus a concurrent lane's fingertips path, see note below); a
  `uke_ufs/uke_ufs.inf` stub against a Moorea-only manifest FAILs
  `EXTRA uke_ufs/uke_ufs.inf` rc=1. Fix delivered as
  `patches/stage-drivers-ukefix.patch` (exact-path allowlist addition,
  apply-test rc=0 in tmp, patched verify PASS, unknown EXTRA still
  FAILs). Patch is **not** applied to the live script.
- **wim-stage inject: finds the subdir, YES.** Package = any dir
  directly containing an `.inf`; `uke_ufs/uke_ufs.inf` fixture →
  `INJECT pkg=uke_ufs`, copied whole to
  `FileRepository/uke_ufs/`. No code change needed there.

Live-sha note (discrepancy stated, not papered over): at lane start
`scripts/stage-drivers.py` sha256 was
`01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3`
(tas allowlist only, as assigned). Mid-lane a concurrent lane
(touchstage/fingertips) edited the live file in place, adding
`fingertips556a/FingerTipS556A.inf` to the same allowlist tuple;
sha became `5471eb7cf50a22e2b7602ff591884784ae68deaa72bdb9d2c642f2285250e796`.
The uke EXTRA repro was re-run against the new live sha (still rc=1,
`EXTRA uke_ufs/uke_ufs.inf`), and `stage-drivers-ukefix.patch` is
based on that current live file (adds `uke_ufs/uke_ufs.inf` to the
existing tuple; preserves both prior entries). `logs/phase-ukestage-{verify-live,verify-live2,patch-verify}.log`.

## 1. vendor/drivers layout census

Top-level entries of the populated Moorea tree (109 INFs, 766 files
before this lane; `logs/phase-ukestage-census.log`):

| Top-level | Recursive INFs | Direct INFs | Total files |
|---|---|---|---|
| `Drivers/` | 85 | 0 | 333 |
| `Extensions/` | 15 | 0 | 370 |
| `Libraries/` | 4 | 0 | 12 |
| `ProvisioningPkgs/` | 1 | 1 (`qcppmsettings7150.inf`) | 3 |
| `Services/` | 3 | 0 | 14 |
| `Settings/` | 1 | 0 | 2 |
| `docs/` | 0 | 0 | 27 |
| files: `.gitattributes`, `.gitignore`, `CODE_OF_CONDUCT.md`, `LICENSE.md`, `README.md` | — | — | — |

Sample INFs: `Drivers/Audio/ADCM/qcadcm7150.inf`,
`Extensions/Audio/ACDB/qcacsp7150.inf`,
`Libraries/Cellular/RadioInterfaceLayer/qcWMRil7150.inf`,
`ProvisioningPkgs/qcppmsettings7150.inf`,
`Services/Cellular/IMSData/QcIMSDataDaemon_mbb_ext7150.inf`,
`Settings/USBFn/Interfaces/qcusbfndefaults7150.inf`.

After this lane: `uke_ufs/` added (1 file, the README placeholder,
0 INFs yet — trio lands only after a Windows build), total INFs
still 109, total files 767. `tas256X_win/` does not yet exist on
disk (its spec is the precedent, TASSTAGE §3a); `Storage/` absent.

## 2. Discovery patterns (exact quotes)

`scripts/stage-drivers.py` — recursive scan, case-insensitive suffix
(`scan_infs`, :125-128):

```python
def scan_infs(tree):
    return sorted((p for p in tree.rglob("*")
                   if p.is_file() and p.suffix.lower() == ".inf"),
                  key=lambda p: p.relative_to(tree).as_posix())
```

So `stage-drivers` *stage* would see any depth; `--verify` compares
that recursive scan against the manifest paths (`cmd_verify`
:583-598): scanned-but-unlisted → `EXTRA <rel>` unless the exact
allowlist path (§4). HWID parsing is separate: `HWID_RE` (:87-89)
requires `QCOM`+4hex or `VEN_QCOM&DEV_…`, so `ACPI\QCOM24A5`
(uke) **parses** (`['ACPI\\QCOM24A5']` in fixture) while
`ACPI\TAS256X` (tas) parses to `[]` — but `--verify` EXTRA is
manifest-vs-scan only, HWID-independent, so uke EXTRA-fails exactly
like tas did before its allowlist entry.

`scripts/wim-stage.py` — `inject` package detection (:108-121):

```python
    # Package dir = any dir under --drivers directly containing >=1 .inf
    candidates = [drivers] + sorted(p for p in drivers.rglob("*") if p.is_dir())
        if any(p.is_file() and p.suffix.lower() == ".inf" for p in d.iterdir()):
            packages.append(d)
```

Any subdir (any depth, via `rglob`) **directly** containing an
`.inf` is a package; the whole dir is `copytree`d to
`FileRepository/<pkg-dir-name>/` (:126-143). No HWID/SUBSYS parsing
(0 hits). Consequence both audits note: the trio must sit in its own
subdir, never at the `vendor/drivers/` root (root has no direct INF
today, so it is `SKIP reason=no-inf-direct`; a root-level uke INF
would make the whole Moorea tree one package).

## 3. Subdir verdict: `vendor/drivers/uke_ufs/`

- Precedent: `tas256X_win` = INF stem dir (TASSTAGE §3a "Dir name =
  INF stem, case verbatim: `tas256X_win`"). uke INF stem is
  `uke_ufs` → `vendor/drivers/uke_ufs/`.
- Corrects WINDOWS-HOST-GUIDE §4 / UKEWINBUILD §4 `Storage/UKEUFS/`
  *proposed* path: that name is defined by no in-tree code and
  marked UNKNOWN there; the tas precedent (landed staging spec) is
  the integrator definition this lane follows. TASSTAGE §3a itself
  notes it "simplified [the UKE precedent `Storage/UKEUFS/`] to the
  package-stem dir" for tas — same simplification applied here.
- Collision check: 0 dirs named `uke_ufs` in the BSP tree before
  creation; no `Storage/` tree; `uke_ufs` does not clash with BSP
  names (`Drivers/`, `Extensions/`, …). Case verbatim lowercase
  matches the INF/file stems (`uke_ufs.inf/.sys/.cat`).
- Created: `vendor/drivers/uke_ufs/README-STAGING.txt` stating the
  built trio `uke_ufs.{sys,inf,cat}` lands there after the Windows
  build and other vendor content must not be edited. Placeholder
  only — no `.inf/.sys/.cat` staged (no Windows build on this host).

## 4. --verify fixture + patch (EXTRA proven)

Fixture (tmp only, `logs/phase-ukestage-verify-live.log`): tree with
a manifest-listed `QcomPkg/qcomtest.inf` (`ACPI\QCOM00AB`), a tas
stub, and a minimal uke stub INF patterned on the UKEWINBUILD quotes
(`CatalogFile = uke_ufs.cat`, `PnpLockdown = 1`, Class `SCSIAdapter`,
`ACPI\QCOM24A5`). Moorea-only manifest lists only the QCOM fixture.

- LIVE (sha `01e368c6…` at lane start, re-proven at `5471eb7c…`):
  rc=1, `EXTRA-IGNORED tas256X_win/tas256X_win.inf`, then
  `VERIFY FAIL: 1 mismatch(es)` / `EXTRA uke_ufs/uke_ufs.inf`.
- Patch `patches/stage-drivers-ukefix.patch` vs live
  `stage-drivers.py`: adds the exact path `"uke_ufs/uke_ufs.inf"`
  to the existing allowlist tuple (tas + fingertips entries
  preserved), a two-line UKESTAGE comment, and widens the
  EXTRA-IGNORED print suffix. No generalization (unknown paths
  still FAIL), QCOM parser untouched.
- Apply-test (tmp copyroot, `logs/phase-ukestage-patch-verify.log`):
  `patch -p1` rc=0, patched file compiles, patched `--verify` on
  the same fixture rc=0 (`EXTRA-IGNORED uke_ufs/uke_ufs.inf`,
  `VERIFY PASS`), and with an added `UnknownPkg/unknown.inf` the
  patched verify still rc=1 `EXTRA UnknownPkg/unknown.inf`.
  Live script left untouched by this lane.

## 5. wim-stage fixture

Fixture (`logs/phase-ukestage-wimstage.log`, TASWIMFIX/TASSTAGE
pattern): fake applied tree (`Windows/System32/`) + drivers dir
holding only `uke_ufs/{uke_ufs.inf,uke_ufs.sys,uke_ufs.cat}` stubs.
`wim-stage.py inject` rc=0: root `SKIP reason=no-inf-direct`,
`INJECT pkg=uke_ufs file=uke_ufs.{cat,inf,sys}`,
`INJECTED packages=1 files=3`; `FileRepository/uke_ufs/` holds
exactly the trio. **wim-stage finds INF in the subdir: yes, no
patch needed.** (Never place the trio at the drivers root — §2.)

## 6. Harness

`python3 scripts/test-ukestage.py` (stdlib only):

- Normal mode: staging-txt tokens (`vendor/drivers/uke_ufs/`,
  `uke_ufs.sys`, `uke_ufs.inf`, `uke_ufs.cat`,
  "land here after Windows build", "Do not edit other vendor
  content"); vendor layout asserts (BSP top dirs present, `uke_ufs/`
  sole uke dir, no `Storage/`, placeholder holds only the README,
  recursive INF total ≥109); discovery quotes in both scripts;
  patch tokens (uke exact path + tas path retained + EXTRA);
  audit tokens. MUST PASS post-cleanup (scratch deleted).
- Seed (`--seed`): copies the staging txt to
  `tmp/phase-ukestage/seed-README-STAGING.txt`, renames the subdir
  token `uke_ufs`→`uke_wrong`, re-runs the token check on the copy
  → must FAIL (exit 1); seed copy removed by the harness.
  `logs/phase-ukestage-{harness,seed,harness-postcleanup,seed-postcleanup,cleanup}.log`.

Recreate scratch (deleted at lane end):
```sh
mkdir -p tmp/phase-ukestage
python3 scripts/test-ukestage.py          # PASS (static, delivered files)
python3 scripts/test-ukestage.py --seed   # FAIL rc1 expected
```
