# MCFGSTACK audit — mcfg-subsys patch integrated as stage-drivers step 6 (host-only, tmp)

Lane MCFGSTACK. Host-only tmp patch + dry-run, no device ops, no git ops,
no live `scripts/` or `vendor/` edits (sibling AUDINT lane actively owns those).
Scratch only `tmp/phase-mcfgstack/`, deleted at lane end (verified).
Sources: `acpi/MCFG-AUDIT.md` (`patches/mcfg-subsys-fix.patch`, +1 SEC line,
stack #6 after audio #5, apply rc0), `acpi/AUDSTACK-AUDIT.md` +
`patches/stage-drivers-audstack.patch` (step-5 pattern mirrored here).
Live `scripts/stage-drivers.py` sha256 read-only at lane start:
`269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a`
(`logs/phase-mcfgstack-snapshot.log`) — already post-audstack, i.e. exactly
the AUDSTACK tmp result. Work done from a tmp copy of that base regardless.
Deliverables: `patches/stage-drivers-mcfgstack.patch`, this file,
`scripts/test-mcfgstack.py`, `logs/phase-mcfgstack-*.log`.

**Verdict: step-6 mcfg integration dry-run PASS — patch applies rc0 to a tmp
copy of the post-audstack script (py_compile ok), dry-run stages 109 INFs,
13 patched, 20 `&SUBSYS_SEC07150` lines (19 + 1 mcfg), checklist unchanged.
Live script and `vendor/drivers` untouched by this lane.**

## 1. Mechanism — step 5 mirrored as step 6

Step-5 block in the base script (post-audstack `269a2ea5…`, verbatim;
graceful missing = `PENDING`, continues rc0, unlike mandatory steps 1–3):

```python
    # Step 5: audio SUBSYS patch after pil-ext; graceful PENDING skip
    # like the pil-ext slot above (preceding PATCHES stay mandatory).
    aud_patch = "PENDING"
    aud_path = ROOT / AUD_PATCH
    if not aud_path.is_file():
        print(f"WARNING: audio patch missing, skipping (aud_patch: PENDING): {AUD_PATCH}")
    else:
        record(apply_patch(out, aud_path))
        aud_patch = "APPLIED"
```

after `AUD_PATCH = "patches/audio-subsys-fix.patch"` and the pil-ext loop
(`record(apply_patch(out, cand_path))`), with `"aud_patch": aud_patch` in
both summary and manifest dicts.

Step 6 (this patch) inserts the identical shape immediately after that
block (after pil-ext + audio steps, before `infs = []` scan):

```python
    # Step 6: mcfg SUBSYS patch after audio; graceful PENDING skip
    # like the pil-ext/audio slots above (preceding PATCHES stay mandatory).
    mcfg_patch = "PENDING"
    mcfg_path = ROOT / MCFG_PATCH
    if not mcfg_path.is_file():
        print(f"WARNING: mcfg patch missing, skipping (mcfg_patch: PENDING): {MCFG_PATCH}")
    else:
        record(apply_patch(out, mcfg_path))
        mcfg_patch = "APPLIED"
```

with `MCFG_PATCH = "patches/mcfg-subsys-fix.patch"` after `AUD_PATCH`,
docstring step-6 sentence, and `"mcfg_patch": mcfg_patch` in summary +
manifest. Missing file → WARNING + `mcfg_patch: PENDING`, rc0, no SEC add;
present → `record(apply_patch(...))` + `mcfg_patch: APPLIED`. `--extra-patch`
does not affect step 6 (always default `ROOT / MCFG_PATCH`), same as step 5.

## 2. Patch — `patches/stage-drivers-mcfgstack.patch`

vs post-audstack base `scripts/stage-drivers.py`
(`269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a`), 5 hunks,
sha256 `2349a268c8a4d96a68d108439cdcea27c13aaba9352e77d8fb47f7169c69476c`:

1. Docstring: step-6 mcfg slot + `mcfg_patch: PENDING` semantics.
2. `MCFG_PATCH = "patches/mcfg-subsys-fix.patch"` constant after `AUD_PATCH`.
3. Step-6 block in `cmd_stage` after the step-5 audio block (quoted above).
4. `"mcfg_patch": mcfg_patch` in summary dict.
5. `"mcfg_patch": mcfg_patch` in manifest dict.

Apply-test on a fresh tmp copy of the base script
(`logs/phase-mcfgstack-applytest.log`): `git apply --whitespace=nowarn`
rc0, `py_compile` rc0, result byte-identical to the edited tmp copy,
sha256 `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`.
Live script sha unchanged (`269a2ea5…`, re-verified in applytest log).

## 3. Dry-run (step-6 tmp copy, own tmp dest)

BSP source `tmp/phase-drivers2/moorea-pristine` present — 109 INFs before
and after, no clone needed (`logs/phase-mcfgstack-snapshot.log`,
`…-dryrun.log`). Patched script run from a mirrored tmp root
(`tmp/phase-mcfgstack/root/` with copies of all 6 stack patches, so its
`ROOT`-relative patch paths resolve) with absolute `--src`/`--dsdt` paths;
dest = own `tmp/phase-mcfgstack/staging`:

```
python3 tmp/phase-mcfgstack/root/scripts/stage-drivers.py \
  --src …/tmp/phase-drivers2/moorea-pristine \
  --out …/tmp/phase-mcfgstack/staging \
  --manifest …/tmp/phase-mcfgstack/driver-manifest.json \
  --dsdt …/acpi/merged8/a71-merged8.dsl
```

rc0 (`logs/phase-mcfgstack-dryrun.log`):

```
applied patches/moorea-a71-subsys.patch: 4 INF(s) [...]
applied patches/moorea-amss-subsys.patch: 1 INF(s) [...]
applied patches/moorea-pil-pgm.patch: 2 INF(s) [...]
applied patches/moorea-pil-ext-subsys.patch: 3 INF(s) [...]
applied patches/audio-subsys-fix.patch: 2 INF(s) [...]
applied patches/mcfg-subsys-fix.patch: 1 INF(s) [...]
staged 109 INFs (13 patched) -> …/tmp/phase-mcfgstack/staging (pil_ext_patch: APPLIED)
checklist: 59 HIDs ready=55 gap=1 no-inf=3
manifest: … aud_patch: APPLIED … mcfg_patch: APPLIED …
```

Counts verified independently from manifest + decoded staging tree
(`logs/phase-mcfgstack-verify.log`):

| Measure | AUDSTACK (5-patch) | This lane (6-patch) | Delta |
|---|---|---|---|
| INFs staged | 109 | **109** | 0 |
| Patched INFs | 12 | **13** | **+1** |
| `&SUBSYS_SEC07150` lines | 19 | **20** | **+1** (19+1 ✓) |
| `pil_ext_patch`/`aud_patch`/`mcfg_patch` | APPLIED/APPLIED/— | APPLIED/APPLIED/**APPLIED** | step 6 closed |
| Checklist | 59 (55/1/3) | 59 (55/1/3) | 0 |

Delta vs AUDSTACK exactly one INF / one SEC line:
`Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf` (+1:
`%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150`,
`patched_by: [patches/mcfg-subsys-fix.patch]`); no other patched-INF or
SEC changes; pristine BSP untouched (still 109 INFs).

## 4. Live-integration spec (later lane, after AUDINT finishes)

Per AUDSTACK §4 spec as executed by AUDINT (`logs/phase-audint-*.log`:
preserve trio+`uke_ufs`, move-aside, restage, restore, hash-verify). One
line per step, run by integrating lane only when AUDINT is done:

1. `mkdir -p tmp/phase-mcfgstack-preserve && cp -a vendor/drivers/fingertips556a vendor/drivers/uke_ufs tmp/phase-mcfgstack-preserve/ && sha256sum tmp/phase-mcfgstack-preserve/fingertips556a/* tmp/phase-mcfgstack-preserve/uke_ufs/* > tmp/phase-mcfgstack-preserve/SHA256SUMS.txt && sha256sum -c tmp/phase-mcfgstack-preserve/SHA256SUMS.txt`
2. `mv vendor/drivers tmp/phase-mcfgstack-preserve/drivers-prev`
3. `git apply patches/stage-drivers-mcfgstack.patch` (live pre-check: `sha256sum scripts/stage-drivers.py` must be `269a2ea5…`; after: `db6c118e…`)
4. `python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine --out vendor/drivers --manifest tmp/phase-mcfgstack-preserve/driver-manifest.json --dsdt acpi/merged8/a71-merged8.dsl` (expect 6 applied lines incl. mcfg 1 INF(s); staged 109 INFs (13 patched); all three `*_patch: APPLIED`; SEC=20)
5. `cp -a tmp/phase-mcfgstack-preserve/fingertips556a tmp/phase-mcfgstack-preserve/uke_ufs vendor/drivers/`
6. `sha256sum vendor/drivers/fingertips556a/* vendor/drivers/uke_ufs/* && python3 scripts/stage-drivers.py --verify --out vendor/drivers --manifest tmp/phase-mcfgstack-preserve/driver-manifest.json` (expect VERIFY PASS 109 + EXTRA-IGNORED allowlist trio/`uke_ufs.inf`; total 110 INFs; trio hashes must equal step-1 records)
7. Delete `tmp/phase-mcfgstack-preserve/drivers-prev` only after step 6 PASS.

## 5. Harness

`python3 scripts/test-mcfgstack.py` (stdlib; fast — tmp `git apply` +
`py_compile` + token counts on patch files; full dry-run **not** rerun,
embedded counts 109/13/20/59 checked against the lane manifest when
present, SKIPped post-cleanup with the skip stated in output): mcfgstack
patch single-target + step-6 token/order asserts (pil-ext < audio < mcfg),
tmp apply rc0 with result sha `db6c118e…`, per-patch +SEC adds
5/2/3/7/2/1=20, mcfg BSP target
`Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf`. Vendor counts
printed informationally only (AUDINT-active tree, not asserted).
PASS rc0 (`logs/phase-mcfgstack-harness.log`). `--seed`: flips step-6 name
`patches/mcfg-subsys-fix.patch` → `patches/mcfg-subsys-fixX.patch` in a tmp
patched copy → step-6 check FAILs, exit 1 (`logs/phase-mcfgstack-seed.log`,
expected). Post-cleanup reruns in
`logs/phase-mcfgstack-harness-postcleanup.log`,
`…-seed-postcleanup.log`, `…-final-check.log`.

Logs: `logs/phase-mcfgstack-snapshot.log`, `…-applytest.log`,
`…-dryrun.log`, `…-verify.log`, `…-harness.log`, `…-seed.log`,
`…-harness-postcleanup.log`, `…-seed-postcleanup.log`, `…-final-check.log`.
