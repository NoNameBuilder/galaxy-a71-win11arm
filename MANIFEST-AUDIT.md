# MANIFEST audit — stale `out/` drivers manifest traced + refreshed via stage-drivers (host-only)

Lane MANIFEST. Host-only reads + manifest regen via `stage-drivers.py`
own staging mode only (scratch staging target, vendor untouched), no
device ops, no git ops. Scratch only `tmp/phase-manifest/`, deleted at
lane end. Sources: `VERIFY3-AUDIT.md` (§2b/2c), `AUDINT-AUDIT.md` (§4),
`MCFGINT-AUDIT.md` (§4), `scripts/stage-drivers.py` (live sha
`db6c118e…`).
Deliverables: `out/driver-manifest.json` (refreshed), this file,
`scripts/test-manifest.py`, `logs/phase-manifest-*.log`.

**Verdict: PASS — stale manifest located at `out/driver-manifest.json`;
exactly 3 delta entries differ (audio ×2 + mcfg ×1, +3 SEC, patched
10→13); refreshed via script's own staging mode (rc0), `--verify` vs
`vendor/drivers` rc0 PASS 109; production fallback path was affected
(stale manifest shipped verbatim, live driver payload unaffected),
default production path and `wim-stage.py` unaffected; harness PASS
post-cleanup, seed FAIL as expected.**

Logs: `logs/phase-manifest-{baseline,verify-pre,refresh,verify,delta,
consumers,harness,seed,harness-postcleanup,seed-postcleanup,
cleanup,final-check}.log`.

## 1. Stale manifest location (pre-refresh)

| Field | Value |
|---|---|
| Path | `/home/signalss/galaxy-a71-win11arm/out/driver-manifest.json` |
| mtime | `2026-12-11T19:02:02+02:00` |
| Size | 92898 B |
| sha256 | `53552d87570d2022a5ba8dc332344cf33d37bf7b1f63c930958854be15d61177` |
| Entries / summary | 109 INFs; patched 10, SEC 17, checklist 18 (ready 15 / gap 1 / no-inf 2), `pil_ext_patch: APPLIED` |
| Patches recorded | 4 files only (a71 4, amss 1, pil-pgm 2, pil-ext 3); no `aud_patch`/`mcfg_patch` keys at all |
| DSDT recorded | `acpi/perfect2/a71-perfect2.dsl` sha `92d797f3…` (file now absent) |
| Staging recorded | `tmp/phase-drivers2/staging`, src `tmp/phase-drivers2/moorea-pristine` @ `3a2f39bc…` |

Pre-refresh verify (`logs/phase-manifest-verify-pre.log`) rc1, exactly
the VERIFY3 §2b result: `EXTRA-IGNORED fingertips556a/FingerTipS556A.inf`
+ 3 `HASH-MISMATCH` lines (§2). Vendor live counters (independent
decode, baseline log): 110 INFs on disk, 20 `&SUBSYS_SEC07150` lines.

## 2. Diff stale → refreshed (exactly 3 delta entries)

Entry path sets equal (109 = 109); the other 106 entries are identical
in every field; `hid_codes` unchanged on all 3 deltas
(`logs/phase-manifest-delta.log`). Summary SEC 17→**20** (+2 audio,
+1 mcfg), patched 10→**13**, patches 4→6 (audio 2 targets, mcfg 1;
top-level `aud_patch`/`mcfg_patch: APPLIED`), checklist 18→59 is
DSDT-derived only (perfect2 → merged8, §3), not entries.

| Delta INF | Stale: size / sha256_after / patched | Refreshed: size / sha256_after / patched_by | New SEC line (verbatim, sole SEC on refreshed entry) |
|---|---|---|---|
| `Extensions/Audio/ACDB/qcacsp7150.inf` | 10350 / `48a6ced3…` / False, `[]` (SUBSYS CLS07150+QSIP7150, 0 SEC) | 10216 / `2d11074a…` / True, `[patches/audio-subsys-fix.patch]` | `%ACSP.DeviceDesc% = Extension_Device_CLS, ADSP\VEN_QCOM&DEV_1424&SUBSYS_SEC07150` |
| `Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf` | 481858 / `2f863c26…` / False, `[]` (CLS07150+CLSA7150+QSIP7150, 0 SEC) | 478906 / `e545d3bc…` / True, `[patches/audio-subsys-fix.patch]` | `%DeviceDesc% = Extension_Device_CLS_Inst, AUDD\VEN_QCOM&DEV_142C&SUBSYS_SEC07150` |
| `Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf` | 282432 / `dc1e8db0…` / False, `[]` (IDP07150+QRD07150, 0 SEC) | 279540 / `48d237df…` / True, `[patches/mcfg-subsys-fix.patch]` | `%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` |

Full hashes/sizes verbatim in `logs/phase-manifest-delta.log`.

## 3. Script modes — where the manifest is written

`scripts/stage-drivers.py` usage (lines 31–37): staging mode
`stage-drivers.py [OUT] [--out DIR] [--src DIR] [--manifest PATH]
[--dsdt PATH] …` vs read-only `--verify` mode. `DEFAULT_MANIFEST =
"out/driver-manifest.json"` (line 92). The **only** manifest writer is
`cmd_stage` (lines 591–592: `manifest_path.parent.mkdir…;
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")`),
reached only when `--verify` is absent (`main()` lines 668–672);
`cmd_verify` (lines 610–647) only reads `infs[].path/sha256_after/size`
and never writes. There is no manifest-only / regen-from-existing-tree
mode: any write requires a full staging run (pristine copy → patch →
scan → write).

AUDINT/MCFGINT (§4 both) staged into `vendor/drivers` (mv-aside +
trio/uke restore) with `--manifest tmp/phase-<lane>/driver-manifest.json`
— lane scratch, deleted at their cleanup (§5). The persistent
`out/driver-manifest.json` was last written by the pre-AUDINT staging
pattern documented in `DRIVERS-AUDIT.md` / `VENDRV-AUDIT.md` (stage to
a tmp `--out`, `--manifest out/driver-manifest.json`).

### Refresh invocation used (script's own mode, vendor untouched)

```sh
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out tmp/phase-manifest/staging \
  --manifest out/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl
python3 scripts/stage-drivers.py --verify --out vendor/drivers \
  --manifest out/driver-manifest.json
```

`--dsdt acpi/merged8/a71-merged8.dsl` is required: both default
candidates (`acpi/perfect2/…`, `acpi/merged/…`) are absent now
(baseline log), and merged8 is the AUDINT/MCFGINT restage DSDT.
Staging target is lane scratch, so no vendor mv-aside / trio restore
was needed (trio INF still `EXTRA-IGNORED` on vendor verify).
Caveat (precedent-consistent): refreshed `staging.out` records
`tmp/phase-manifest/staging` (since deleted); `cmd_verify` ignores
the `staging` field entirely, and the stale manifest likewise
recorded a tmp staging dir. A provenance-pure alternative is the
AUDINT-form vendor restage with `--manifest out/driver-manifest.json`
(mv-aside vendor, restore trio/uke) — not run, vendor was not to be
restaged in this lane.

## 4. Refresh result

Refresh rc0 (`logs/phase-manifest-refresh.log`): 6 applied lines
(a71 4, amss 1, pil-pgm 2, pil-ext 3, **audio 2, mcfg 1**),
`staged 109 INFs (13 patched)`, checklist 59 (55/1/3).
Verify rc0 (`logs/phase-manifest-verify.log`): on vendor
`EXTRA-IGNORED fingertips556a/FingerTipS556A.inf`,
`VERIFY PASS: 109 INFs match …/out/driver-manifest.json hashes`;
on the scratch staging tree likewise rc0 PASS 109.

Refreshed `out/driver-manifest.json`: size 122097 B, sha256
`6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2`,
mtime `2026-12-11T22:30:02+02:00`; summary inf_total 109, patched 13,
SEC 20, checklist 59 (55/1/3), `pil_ext_patch`/`aud_patch`/
`mcfg_patch` all `APPLIED`; DSDT `acpi/merged8/a71-merged8.dsl` sha
`4109e684…`.

## 5. Consumers — every reader of that manifest (grep trace)

Evidence: `logs/phase-manifest-consumers.log`. Production image path
affected? **Fallback path YES (manifest fidelity only); default
path NO; driver payload NO** (live-scanned in all paths).

| Consumer | Code | Affected by stale? |
|---|---|---|
| `scripts/make-production-image.py` `--drivers-dir`/`DRIVERS_DIR` path | Resolution `:356–365`: `--manifest` > `<drivers-dir>/driver-manifest.json` (absent in `vendor/drivers`) > `out/driver-manifest.json` (`:360–361`), else FAIL no image. Copied verbatim to ESP `::/A71DRV/driver-manifest.json` (`:388 mcopy`), sha SNAP-logged (`:376–378`, report `:489`). No parse/hash-check of contents. Driver payload is live-scanned: `mcopy_tree(drivers_dir)` rglob copy (`:393–394`, skipping root `driver-manifest.json`/`README.txt`). | **YES, manifest only:** ESP shipped current drivers beside the stale manifest (3 wrong hashes, SEC 17 vs 20, patched 10 vs 13) and SNAP sha recorded the stale file. Build itself succeeded. Fixed by refresh. |
| `scripts/make-production-image.py` default path | No `--drivers-dir`: self-runs `stage-drivers.py` into `<work>/drivers-staging` with `<work>/driver-manifest.json` (`:366–372`). `out/` manifest never read. | NO — fresh manifest always; `out/` staleness irrelevant. |
| `scripts/make-image-rehearsal.py` | `--manifest` default `out/driver-manifest.json` (`:148`); existence gate (`:168–171`), start snapshot sha+copy to scratch (`:173–183`), `mcopy ::/A71DRV/driver-manifest.json` (`:234`), end recheck (`:255–258`). No parse. | YES, manifest-only payload: rehearsal ESP carried the stale manifest verbatim (its snapshot sha faithfully recorded the stale file). No driver content involved. Fixed by refresh. |
| `scripts/wim-stage.py` | Zero `manifest` tokens (grep count 0). `inject` live-scans dirs directly containing `.inf` under `--drivers` and copytrees whole package dirs (`:108–144`). | NO — unaffected, live scan. |
| `scripts/validate.py`, `build.sh`, `Makefile` | Zero `manifest` tokens; validate counts vendor INFs on disk (110). | NO. |
| `scripts/stage-drivers.py --verify` | Reads `infs[].path/sha256_after/size` only (`:610–638`). | YES: rc1 pre-refresh (exactly §2), rc0 post-refresh. Summary/checklist/DSDT fields ignored here. |
| Tests reading `out/driver-manifest.json` `hid_codes` only (`test-sensors-acpi.py`, `test-audio-acpi.py`, `test-rtcflash.py`) | Source-2 HID codes from `infs[].hid_codes`. Delta `hid_codes` unchanged (1424/142C/141E before and after, §2). | NO — same code sets. |
| `scripts/test-verify2.py:172` | Expects `--verify vendor vs out manifest` rc0 PASS 109. | Was FAILING on stale; refresh restores it. |
| `scripts/test-verify3.py:255–261` | Expects rc1 exactly-3-delta vs `out/` manifest (documents the stale state). | Superseded by refresh: its stale-premise checks now fail by design; coordinator follow-up if that harness must stay green (not edited here — lane deliverables only). |
| Historical recover tests (`test-amssrecover.py`, `test-pilpgmrecover.py`, `test-pilextrecover.py`) | If `out/` manifest present, assert historical summary 10 patched / 17 SEC (+ that patch's `patches[]` sha/targets, retained in refreshed manifest). | Refresh makes the historical-summary check fail (13/20) — expected supersession, same pattern AUDINT/MCFGINT noted for pre-integration harnesses; SKIP-if-absent branch unaffected. Not edited here. |
| Token/fixture tests (`test-vendrv.py:81` DEFAULT_MANIFEST string; `test-production-image.py`, `test-production-e2e.py`, `test-preinjected-wim.py`, `test-image-rehearsal.py` fixture/tmp manifests passed explicitly; `test-push29.py` path-exclusion list) | No dependence on live `out/` contents. | NO. |

## 6. MCFGINT tmp-manifest-missing note

MCFGINT §4 wrote its manifest to lane scratch
`--manifest tmp/phase-mcfgint/driver-manifest.json`, deleted with
`tmp/phase-mcfgint/` at that lane's cleanup — so the VERIFY3 §2a
literal CLI (`--verify … --manifest tmp/phase-mcfgint/…`) correctly
returns rc1 `FAIL: manifest missing`; the persistent expectation is
`out/driver-manifest.json`, now refreshed (§4).

## 7. Harness + seed

`scripts/test-manifest.py` (stdlib only, scratch
`tmp/phase-manifest/test` recreated per run, removed on exit):
live script sha `db6c118e…`; vendor on-disk 110 / live SEC 20 /
trio present; primary assert — manifest SEC count from
`infs[].subsys_lines` == summary SEC == vendor live SEC == **20**,
entries 109, patched 13, each of the 3 delta entries patched with
exactly 1 SEC line and `sha256_after`/`size` == live vendor file;
stage `--verify` vendor vs `out/` rc0 PASS 109; out manifest
untouched by harness.

| Check | Result | Log |
|---|---|---|
| `scripts/test-manifest.py` | ALL PASS rc=0 | `phase-manifest-harness.log` |
| Seed sub-check: tmp copy, one `SEC07150→SEC07151` flip (count 20→19) | primary assert FAIL on copy (harness PASS) | `phase-manifest-harness.log` |
| `--seed-only` (primary assert vs seeded copy) | rc=1 `FAIL (expected: flipped SEC count 19 != live 20)` | `phase-manifest-seed.log` |
| Post-cleanup rerun | ALL PASS rc=0 | `phase-manifest-harness-postcleanup.log` |
| Post-cleanup `--seed-only` | rc=1 expected FAIL | `phase-manifest-seed-postcleanup.log` |

## Cleanup

`tmp/phase-manifest/` (scratch staging tree, stale-manifest backup,
harness test dir) deleted; post-cleanup harness/seed reruns recreate
then remove their own scratch. Proof:
`logs/phase-manifest-cleanup.log` (scratch absent, refreshed manifest
sha/size intact, vendor verify still rc0, trio hashes intact) and
`logs/phase-manifest-final-check.log`.
