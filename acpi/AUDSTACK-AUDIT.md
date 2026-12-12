# AUDSTACK audit — audio-subsys patch integrated as stage-drivers step 5 (host-only)

Lane AUDSTACK. Host-only tmp patch + dry-run, no device ops, no git ops,
no live `vendor/` or `scripts/` edits. Scratch only
`tmp/phase-audstack/`, deleted at lane end (verified empty/absent).
Sources: `acpi/AUDWIN-AUDIT.md` (patch `patches/audio-subsys-fix.patch`,
2 SEC lines, BSP paths `qcacsp7150`/`qcaudminiport_Extension7150`,
stack #5 after pil-ext), `VENDORPOP-AUDIT.md` +
`PILEXTRECOVER-AUDIT.md` (stage-drivers invocation + 4-patch mechanism),
live `scripts/stage-drivers.py` sha256
`070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d`.
Deliverables: `patches/stage-drivers-audstack.patch`, this file,
`scripts/test-audstack.py`, `logs/phase-audstack-*.log`.

**Verdict: step-5 audio integration dry-run PASS — patch applies rc0 to a
tmp copy of the live script (py_compile ok), dry-run stages 109 INFs,
12 patched, 19 `&SUBSYS_SEC07150` lines (17 + 2 audio), checklist
unchanged. Live script and `vendor/drivers` untouched.**

## 1. Mechanism trace — how stage-drivers applies moorea patches

All hardcoded in `scripts/stage-drivers.py` (no env/config lookup):

| Stage | Definition | Application |
|---|---|---|
| 1–3 mandatory | `PATCHES = [patches/moorea-a71-subsys.patch, patches/moorea-amss-subsys.patch, patches/moorea-pil-pgm.patch]` :50-54 | `for rel in PATCHES: record(apply_patch(out, ROOT / rel))` :477-478 |
| 4 pil-ext slot | `PIL_EXT_PATCH = "patches/moorea-pil-ext-subsys.patch"` :57 | `extra_candidates = extra_patches if given else [PIL_EXT_PATCH]`; loop :482-490. `--extra-patch PATH` (repeatable) **replaces** the default path(s) :33-36,624-627 |
| 5 audio (this patch) | `AUD_PATCH = "patches/audio-subsys-fix.patch"` (new) | new block after the pil-ext loop; always the default `ROOT / AUD_PATCH` path (not affected by `--extra-patch`) |

`apply_patch()` :158-199 (all steps): parse ordered unique `+++ b/<rel>`
targets (`patch_targets` :147-155); decode each target INF (UTF-16+BOM)
to a UTF-8 temp copy under `staging.parent/.decoded-<stem>`; run
`git apply --whitespace=nowarn <patch>` there (:176-179), fallback
`patch -p1` (:181-184); re-encode patched INFs into the staging tree;
record `{file, sha256, targets, method}`. `record()` :469-475 prints
`applied <file>: N INF(s) [method]` and feeds manifest
`patches[]`/`patched_by`.

Failure behavior:

| Case | Behavior |
|---|---|
| Mandatory patch (steps 1–3) missing | `patch_targets` → `read_text` raises uncaught `FileNotFoundError`, rc 1 (hard fail) |
| Patch has no `+++ b/` targets | `SystemExit FAIL: no targets parsed`, rc 1 :161-162 |
| Target INF missing in staging | `SystemExit FAIL: patch target missing in staging`, rc 1 :169-170 |
| `git apply` and `patch -p1` both fail | `SystemExit FAIL: patch … exit=N (work kept at …)`, rc 1 :185-188 |
| Pil-ext slot file missing | `WARNING: extra patch missing, skipping (pil_ext_patch: PENDING)`, **continues, rc 0** :486-490; manifest/summary `pil_ext_patch: PENDING` |
| Audio step-5 file missing (new) | same style: `WARNING: audio patch missing, skipping (aud_patch: PENDING)`, continues rc 0; just adds no SEC lines |

Invocation shape (VENDORPOP §2 / PILEXTRECOVER §4): `--src` pristine BSP,
`--out` dest, `--manifest`, `--dsdt acpi/merged8/a71-merged8.dsl`.
`--verify` (:577-614) re-hashes staged INFs vs manifest; allowlist :597
exact-those-paths `tas256X_win/tas256X_win.inf`,
`fingertips556a/FingerTipS556A.inf`, `uke_ufs/uke_ufs.inf` print
`EXTRA-IGNORED` instead of failing (see §4).

## 2. Patch — `patches/stage-drivers-audstack.patch`

vs live `scripts/stage-drivers.py` (`070ccd46…`), 18 added / 1 removed
lines, 5 hunks, sha256
`c1a8b7d17104ee737655791463a34f4f08a22d04929c254f6ff58a42f2e105e3`
(`logs/phase-audstack-applytest.log`):

1. Docstring: step-5 audio slot + `aud_patch: PENDING` semantics.
2. `AUD_PATCH = "patches/audio-subsys-fix.patch"` constant after
   `PIL_EXT_PATCH`, same-style comment (graceful PENDING skip).
3. Step-5 block in `cmd_stage` after the pil-ext loop:
   `aud_path = ROOT / AUD_PATCH`; missing → WARNING + `aud_patch =
   "PENDING"`; present → `record(apply_patch(out, aud_path))` +
   `aud_patch = "APPLIED"`.
4. `"aud_patch": aud_patch` in summary dict.
5. `"aud_patch": aud_patch` in manifest dict.

Apply-test on a fresh tmp copy of the live script
(`logs/phase-audstack-applytest.log`): `git apply --whitespace=nowarn`
rc0, `py_compile` rc0, result byte-identical to the edited tmp copy,
sha256 `269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a`.
Live script sha unchanged (`070ccd46…`, re-verified after all runs).

## 3. Dry-run (patched tmp copy, own tmp dest)

BSP source `tmp/phase-drivers2/moorea-pristine` present at lane start —
snapshot count **109 INFs** before the run, no clone needed
(`logs/phase-audstack-snapshot.log`). Patched script run from a mirrored
tmp root (`tmp/phase-audstack/root/` with copies of the 5 patches +
merged8 DSL, so its `ROOT`-relative patch paths resolve) with absolute
`--src`/`--dsdt` paths; dest = own `tmp/phase-audstack/staging`:

```
python3 tmp/phase-audstack/root/scripts/stage-drivers.py \
  --src …/tmp/phase-drivers2/moorea-pristine \
  --out …/tmp/phase-audstack/staging \
  --manifest …/tmp/phase-audstack/driver-manifest.json \
  --dsdt …/acpi/merged8/a71-merged8.dsl
```

rc0 (`logs/phase-audstack-dryrun.log`):

```
applied patches/moorea-a71-subsys.patch: 4 INF(s) [...]
applied patches/moorea-amss-subsys.patch: 1 INF(s) [...]
applied patches/moorea-pil-pgm.patch: 2 INF(s) [...]
applied patches/moorea-pil-ext-subsys.patch: 3 INF(s) [...]
applied patches/audio-subsys-fix.patch: 2 INF(s) [...]
staged 109 INFs (12 patched) -> …/tmp/phase-audstack/staging (pil_ext_patch: APPLIED)
checklist: 59 HIDs ready=55 gap=1 no-inf=3
manifest: … aud_patch: APPLIED …
```

Counts verified independently from the manifest + decoded staging tree
(`logs/phase-audstack-verify.log`):

| Measure | PILEXT/VENDORPOP (4-patch) | This lane (5-patch) | Delta |
|---|---|---|---|
| INFs staged | 109 | **109** | 0 |
| Patched INFs | 10 | **12** | **+2** |
| `&SUBSYS_SEC07150` lines | 17 | **19** | **+2** (expected 17+2 ✓) |
| `pil_ext_patch` / `aud_patch` | APPLIED / — | APPLIED / **APPLIED** | step 5 closed |
| Checklist | 59 (55/1/3) | 59 (55/1/3) | 0 |

Patched-INF list delta vs PILEXT 10-INF list = exactly
`Extensions/Audio/ACDB/qcacsp7150.inf` (+1 SEC line:
`ADSP\VEN_QCOM&DEV_1424&SUBSYS_SEC07150`) and
`Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf` (+1:
`AUDD\VEN_QCOM&DEV_142C&SUBSYS_SEC07150`); stack SEC adds a71 5 +
amss 2 + pil-pgm 3 + pil-ext 7 + audio 2 = 19. Pristine BSP untouched
(count still 109).

## 4. Preservation spec — live restage must not lose stacked extras

Dest behavior in code — `fresh_tree()` :438-447: dest **inside**
`ROOT/tmp/` → `shutil.rmtree` wipe + recreate; dest **outside** `tmp/`
that already exists → `SystemExit FAIL: out … exists outside tmp/ …
remove it manually, then re-run` (refuses, does **not** wipe). Staging
contents come only from `copytree(src → out)` :464-465 — the pristine
BSP tree has no `fingertips556a/` or `uke_ufs/`, so a fresh
`vendor/drivers` lacks both until restored.

Risk: `vendor/drivers` exists (110 INFs = 109 BSP +
`fingertips556a/FingerTipS556A.inf`), so a live restage currently
refuses and its error text invites manual removal. A blind
`rm -rf vendor/drivers` would destroy the fingertips trio
(`FingerTipS556A.inf` `9a13578d…`, `FingerTipS556A.sys` `6cabb780…`,
`fingertips556a.cat` `2ac2e523…`) and the `uke_ufs/` placeholder
(currently `README-STAGING.txt` `d045a3a2…` only, no `.inf` yet —
whole dir must still be preserved). Spec only — **not executed in this
lane** (run by the integrating operator, project root):

```sh
# 1. Back up stacked extras + record hashes BEFORE touching vendor/
mkdir -p tmp/phase-audstack-preserve
cp -a vendor/drivers/fingertips556a tmp/phase-audstack-preserve/
cp -a vendor/drivers/uke_ufs tmp/phase-audstack-preserve/
sha256sum tmp/phase-audstack-preserve/fingertips556a/* \
          tmp/phase-audstack-preserve/uke_ufs/* \
  > tmp/phase-audstack-preserve/SHA256SUMS.txt
sha256sum -c tmp/phase-audstack-preserve/SHA256SUMS.txt   # must pass

# 2. Move (never rm) the old tree aside so fresh_tree sees an absent dest
mv vendor/drivers tmp/phase-audstack-preserve/drivers-prev

# 3. Integrate (review first): git apply patches/stage-drivers-audstack.patch
#    live scripts/stage-drivers.py sha256 after: 269a2ea5… (see section 2)

# 4. Live restage (expect 5 applied lines incl. audio 2 INF(s);
#    staged 109 INFs (12 patched); pil_ext_patch + aud_patch APPLIED)
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
  --out vendor/drivers \
  --manifest tmp/phase-audstack-preserve/driver-manifest.json \
  --dsdt acpi/merged8/a71-merged8.dsl

# 5. Restore stacked extras into the fresh tree
cp -a tmp/phase-audstack-preserve/fingertips556a vendor/drivers/
cp -a tmp/phase-audstack-preserve/uke_ufs vendor/drivers/

# 6. Verify: restored hashes must equal step-1 records exactly
sha256sum vendor/drivers/fingertips556a/* vendor/drivers/uke_ufs/*
python3 scripts/stage-drivers.py --verify --out vendor/drivers \
  --manifest tmp/phase-audstack-preserve/driver-manifest.json
#    expect: VERIFY PASS 109 INFs + EXTRA-IGNORED fingertips556a/FingerTipS556A.inf
#    (+ uke_ufs/uke_ufs.inf once staged; allowlist :597). Total INFs = 110.

# 7. Only after step 6 PASS: delete tmp/phase-audstack-preserve/drivers-prev
```

## 5. Harness

`python3 scripts/test-audstack.py` (stdlib; fast — tmp `git apply` +
`py_compile` + token counts on patch files; full dry-run **not** rerun,
embedded counts 109/12/19/59 checked against the lane manifest when
present, SKIPped post-cleanup with the skip stated in output): audstack
patch single-target + step-5 token/order asserts, tmp apply rc0 with
result sha `269a2ea5…`, per-patch +SEC adds 5/2/3/7/2=19, audio BSP
targets, vendor baseline 110 INF / 17 SEC + fingertips trio sha +
`uke_ufs/` dir present. PASS rc0 (`logs/phase-audstack-harness.log`).
`--seed`: flips step-5 name `audio-subsys-fix.patch` →
`audio-subsys-fixX.patch` in a tmp patched copy → step-5 check FAILs,
exit 1 (`logs/phase-audstack-seed.log`, expected). Post-cleanup reruns
in `logs/phase-audstack-harness-postcleanup.log`,
`…-seed-postcleanup.log`, `…-final-check.log`.

Logs: `logs/phase-audstack-snapshot.log`, `…-patchgen.log`,
`…-applytest.log`, `…-dryrun.log`, `…-verify.log`, `…-harness.log`,
`…-seed.log`, `…-harness-postcleanup.log`, `…-seed-postcleanup.log`,
`…-final-check.log`.
