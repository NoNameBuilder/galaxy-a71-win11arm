# Pre-injected WIM (updated-WIM media route) audit — Galaxy A71 (host-only, NOT flashed)

Lane CL. `scripts/test-preinjected-wim.py` proves route (b) from
IMAGE-E2E-AUDIT.md / WIM-STAGE-AUDIT.md end to end on fixtures: drivers are
injected into an `install.wim` **before** the builder runs
(`wim-stage.py update`), the updated WIM is shipped as the fake ISO's
`sources/install.wim`, and `scripts/make-production-image.py --wim-stage-dir`
re-applies it and re-injects. Result: PASS, exit 0
(`logs/phase-preinj-harness.log`, 107 top-level PASS / 0 FAIL; seed-only run
in `logs/phase-preinj-seed.log`, 47 PASS / 0 FAIL, both ALL PASS). No device
touched; no real ISO exists on this host. All scratch lived under
`tmp/phase-preinj/` (plus the CE regression harness's own
`tmp/phase-prodimg2/`) and was removed at lane end.
`make-production-image.py`, `wim-stage.py`, `stage-drivers.py`,
`test-production-e2e.py` were executed read-only via subprocess/CLI, not
edited (hashes below, unchanged start→end).

## Route-(b) proof table (full run)

| Leg | Result |
|---|---|
| Fixture tree → `wimlib-imagex capture` → `base.wim` (7,766 B) | PASS |
| `wim-stage.py apply base.wim` + `inject` (2 fixture pkgs, 7 files) | PASS — `INJECTED packages=2 files=7` |
| `wim-stage.py update --out-wim injected.wim` (7,766 → 13,782 B, +6,016 B) | PASS — drivers now inside the WIM |
| Fresh apply of `injected.wim` round-trip | PASS — all 7 pkg files hash-equal to fixture, base `kernel32.dll` intact |
| Fake ISO (`sources/install.wim` = injected.wim) → builder `--wim-stage-dir --wim-index 1` | PASS exit 0, `WIM-STATUS STAGED-DIR`, `WIM-EXTRACTED` sha == injected.wim sha |
| Builder ESP (GPT parse PASS, NTFS bytes present) | PASS — `bootmgfw.efi` / `BCD` / FD / manifest / driver spot hashes equal |
| Builder staged tree packages hash-equal to fixture (all 7 files) | PASS |
| Edition index: 2-image WIM (`export` append), builder `--wim-index 2` | PASS — image2 marker present, image1 marker absent, image2 `kernel32.dll` hash (see verdict below) |
| Regression `scripts/test-production-e2e.py` (subprocess, plain env) | PASS — exit 0, `ALL PASS` (serial; rebuilds its own fixtures in `tmp/phase-prodimg2/`) |
| Seed (corrupt DriverStore file in injected-WIM tree copy) | PASS (detected) — see Seed |

## Idempotency evidence

`wim-stage.py inject` replaces an existing `FileRepository/<pkg>` dir
(`REPLACE … (re-inject)`, rmtree + copytree), so applying a pre-injected WIM
and re-injecting the same staged drivers must not duplicate. Counts
(files, not bytes):

| Tree | Total files | Repo files | Repo pkgs |
|---|---|---|---|
| Single-inject baseline (`base.wim` apply + inject once) | 12 | 7 | `PkgA`, `PkgB` |
| Fresh apply of `injected.wim` (round-trip) | 12 | 7 | `PkgA`, `PkgB` |
| Round-trip tree + inject again (standalone wim-stage) | 12 | 7 | `PkgA`, `PkgB` |
| **Builder staged tree** (apply injected.wim + builder re-inject) | **12** | **7** | **`PkgA`, `PkgB`** |

Builder final count == single-inject count, no `__2` duplicate dirs, all 7
files hash-equal. The same tree also proves the overwrite semantics from the
other side (seed repair leg below): a corrupted package inside the WIM is
**replaced** by the builder's re-inject when the inject source is clean.

## Edition-index verdict

**`--wim-index` exists in the builder** (`--wim-index WIM_INDEX`, default 1;
forwarded to `wim-stage.py apply --index` in `--wim-stage-dir` mode and to
`wimlib-imagex apply` in `--apply-wim` mode). No missing-flag failure.

Fixture proof: `img2.wim` captured from a second tree (image2 marker +
different `kernel32.dll`, no image1 marker), then
`wimlib-imagex export img2.wim all multi.wim` where `multi.wim` is a copy of
`injected.wim` → appended as image 2 (`Image Count: 2`, names img1/img2,
19,594 B). Direct applies confirm order (idx1: marker1 only, pkgs inside;
idx2: marker2 only). Builder run on an ISO carrying `multi.wim` with
`--wim-index 2`: exit 0, log `WIM-STATUS STAGED-DIR … index=2`,
`WIM-EXTRACTED` sha == multi.wim sha, staged tree has `image2-marker.txt`,
no `image1-marker.txt`, image2 `kernel32.dll` hash, and the 2 packages
hash-equal (builder-injected). The wrong-edition tree is not staged.

## Seed

Corrupt one byte (`bad[20] ^= 0xFF`) of `PkgA/fakedev.sys` inside a tree
copy applied from `injected.wim`, then `wim-stage.py update` that tree into
`seed-injected.wim`. Fresh apply of the seed WIM alone already carries the
corruption (orig `19874fd4…` ≠ corrupted `dc70036e…`). The same corrupted
bytes are also carried in the builder's inject source copy, and the builder
runs on an ISO whose `install.wim` is the seed WIM: staged-tree
`PkgA/fakedev.sys` hash assert **FAILed vs the original fixture hash exactly
as required** (`SEED-DETECTED`, staged == corrupted `dc70036e…`).

Honest nuance, proven by the repair leg: builder `--wim-stage-dir` always
re-injects `--drivers-dir`, and inject REPLACE overwrites packages already
inside the WIM. So a WIM-only corruption does **not** survive the builder
when the inject source is clean (seed WIM + clean drivers → staged hash ==
orig `19874fd4…`, PASS). The seed therefore corrupts both layers; in
production the inject source is the staged driver tree, which is the layer
that must be hash-checked (the ESP/global manifest hashes guard it).

## Snapshots (full run; all scripts unchanged at end)

| Input | sha256 | Size |
|---|---|---|
| FD chosen `out/SILICIUM_UEFI-windows7.fd` (present at start, CJ FD7 lane; priority 7>6>5>4>3, passed via `--fd`) | `9080675802a59a5fd880a5a6f95fc2fa71bdf5273235e788bf84e494221b1d54` | 3,145,728 B |
| `scripts/make-production-image.py` (unedited) | `22b41a0346fd47803ea448abf603d056521c3a2f1f62ed867a1c78ac426ca5ab` | 29,210 B |
| `scripts/wim-stage.py` (unedited) | `1d4825c7c6347450959b9ccfbbcdfcd20c23efb70012b1b7aa51d2bd23a83042` | 8,267 B |
| `scripts/stage-drivers.py` (unedited) | `5eddbd192f2779af28d8a199ac0136557c2dc3c82079bc687fd57b6438c26568` | 26,719 B |
| `base.wim` (capture, `--compress=none`) | `bc56bdde8a046afa0aa87a88ce4add44984fa909c27dc64ef401996495cb4760` | 7,766 B |
| `injected.wim` (wim-stage update, index 1) | `1a4622f27a640ec84c01b341ffafce601c402cd6accb73bac57c752609045529` | 13,782 B |
| `multi.wim` (injected + exported img2, 2 images) | `3463adf9e18fbadd17f26082b176147a970e5dbf65cb86466d9d2633de6b12d8` | 19,594 B |

(Full hashes + per-file `SPOT`/hash lines in `logs/phase-preinj-harness.log`.
WIM capture timestamps make fixture WIM/ISO hashes differ between runs;
seed-only log WIMs differ, chain and result identical.)

## Production command with pre-injected media

Route (b) finish: Windows setup applies the updated WIM from the install
media itself. The builder GPT image still carries an **empty** NTFS Windows
partition (directory staging never writes it) — the injected WIM must ship
on the boot/install media (rebuilt ISO or USB), which is the point of this
route vs `ntfs-3g` final write.

```sh
# 0) Real ISO install.esd/.swm? Convert first (builder requires install.wim):
wimlib-imagex export install.esd all install.wim --compress=LZX   # ESD is WIM-format
wimlib-imagex export install.swm all install.wim --ref="install*.swm"  # split: all parts present

# 1) Pick the Windows 11 ARM64 edition index N, stage + inject + update that index:
wimlib-imagex info install.wim                    # list images, choose N
python3 scripts/stage-drivers.py <staging> --manifest <staging>/driver-manifest.json
python3 scripts/wim-stage.py apply   --wim install.wim --index N --out <tree>
python3 scripts/wim-stage.py inject  --tree <tree> --drivers <staging>
python3 scripts/wim-stage.py update  --tree <tree> --wim install.wim --index N --out-wim injected-install.wim
# (repeat apply/inject/update per edition index if several editions must carry drivers;
#  optional: wimlib-imagex optimize injected-install.wim --rebuild to reclaim holes)

# 2) Rebuild install media with sources/install.wim = injected-install.wim
#    (ISO remaster or USB), then build the GPT/ESP image from it:
IMAGE_SIZE_MIB=32768 ESP_SIZE_MIB=512 WIN11ARM_ISO=<rebuilt.iso> \
python3 scripts/make-production-image.py \
  --iso <rebuilt.iso> --fd out/SILICIUM_UEFI-windows7.fd \
  --drivers-dir <staging> --manifest <staging>/driver-manifest.json \
  --wim-stage-dir --wim-index N
```

## Remaining steps

1. **Real ISO `.esd`/`.swm` layouts (not proven here).** Builder ISO listing
   requires `/SOURCES/INSTALL.WIM`; `install.esd` is named in a clean FAIL,
   a `.swm`-only layout gets the generic missing-`install.wim` FAIL (AY audit
   assumed both named; current code names only `.esd`). Conversion via
   `wimlib-imagex export` (above) is the pre-step — it must be proven on a
   real ESD/split WIM (compression, solid/LZMS handling, `install.swm`
   part glob) before production. Fixtures here are plain `.wim` only.
2. **Real multi-edition WIM `update` per index.** Selection (`--wim-index 2`)
   is proven on a fixture 2-image WIM; injecting into a real edition via
   `wim-stage update --index N` (holes, Δsize at real scale — CE measured
   766 staged files; inject subset ≈ that order) is not yet run on a real WIM.
3. **Ship the updated WIM on media.** This lane proves builder staging from
   pre-injected media; rebuilding/provisioning the actual install ISO/USB
   carrying `injected-install.wim`, and setup applying it, remain to do.
   Route (a) `ntfs-3g` final write of the staged tree remains the unproven
   alternative.
4. **Unverified carried over from CE/BG audits:** BCD device paths from a
   real ISO; real ISO UDF paths/case and `EFI/BOOT/BOOTAA64.EFI`; ESP fit
   with the real Microsoft tree + 312 MB staged drivers (CE fixture left
   221,614,080 B free of 512 MiB); DriverStore drop-in ≠ PnP enrollment
   (no INF/signature decision, simplified `<pkg>` naming, collisions
   renamed) — bind on A71 hardware unproven.

Reproduce: `python3 scripts/test-preinjected-wim.py` (full, incl. CE
regression) and `python3 scripts/test-preinjected-wim.py --seed-only`.
Scratch `tmp/phase-preinj/` removed at lane end; the harness recreates it
on demand.
