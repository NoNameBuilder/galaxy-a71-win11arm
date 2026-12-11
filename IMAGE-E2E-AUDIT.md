# Production image end-to-end rehearsal v2 audit — Galaxy A71 (host-only, NOT flashed)

Lane CE. `scripts/test-production-e2e.py` runs the full chain no prior lane
ran together: fake ISO carrying a **real** tiny WIM + latest FD
(`SILICIUM_UEFI-windows6.fd`, explicit `--fd`) + real staged Moorea drivers
through `scripts/make-production-image.py --wim-stage-dir`. Result: PASS,
exit 0 (`logs/phase-prodimg2-harness.log`, 61 top-level PASS / 0 FAIL;
seed-only run in `logs/phase-prodimg2-seed.log`, also ALL PASS). No device
touched; no real ISO exists on this host, so boot remains unproven. All
scratch lived under `tmp/phase-prodimg2/` (plus the two regression harnesses'
own scratch) and was removed at lane end; no large images kept.

Deliverables: `scripts/test-production-e2e.py`, this audit, logs
`logs/phase-prodimg2-*.log`. `make-production-image.py`,
`test-production-image.py`, `wim-stage.py`, `test-wim-stage.py`,
`stage-drivers.py` were not edited (hashes below; `out/` untouched).

## Chain

```
scripts/stage-drivers.py --manifest tmp/.../driver-manifest.json
  pristine Moorea @3a2f39b -> tmp staging (109 INFs, 10 patched, 766 files)
        |
fixture Windows tree --wimlib-imagex capture --compress=none--> fixture.wim (REAL, 7986 B)
        |                                                        |
        +--> fake ISO (xorriso): EFI/Microsoft/Boot/{bootmgfw.efi,BCD,memtest.efi}
        |                      sources/install.wim = fixture.wim
        v
scripts/make-production-image.py --iso <fake> --fd out/SILICIUM_UEFI-windows6.fd
  --drivers-dir <staging> --manifest <tmp manifest> --wim-stage-dir
  IMAGE_SIZE_MIB=768 ESP_SIZE_MIB=512
        |
        +--> ESP (512 MiB FAT32): ISO EFI/Microsoft verbatim + FD + /A71DRV drivers+manifest+README
        +--> wim-stage.py apply (plain dir, no NTFS mount) + inject -> wim-stage-tree
        |      Windows/System32/DriverStore/FileRepository/<pkg>/  (never written to NTFS)
        +--> GPT image: ESP LBA 34..1048609, empty NTFS Windows LBA 1048610..1572829
        v
harness asserts: GPT CRCs, ESP hashes (bootmgfw/BCD/FD/manifest/4 driver spots),
                 wim-stage spot hashes, log WIM-STATUS STAGED-DIR
```

## Snapshots (start of full run; FD + stage script re-checked unchanged at end)

| Input | sha256 | Size |
|---|---|---|
| FD chosen `out/SILICIUM_UEFI-windows6.fd` (present; priority 6>5>4>3, passed via `--fd`) | `a0bf7b35393935fa72a0ef58530bb4764c5359553818dbe1cb2b9c0608e34f96` | 3,145,728 B |
| `scripts/stage-drivers.py` | `5eddbd192f2779af28d8a199ac0136557c2dc3c82079bc687fd57b6438c26568` | 26,719 B |
| `scripts/make-production-image.py` (unedited) | `22b41a0346fd47803ea448abf603d056521c3a2f1f62ed867a1c78ac426ca5ab` | — |
| staging manifest (tmp, from this run's `stage-drivers.py`) | `f20cbb4881f9a0a178bf3790f3cdc747be5b6814a77bc75b253ff2b9ac7ea5a2` | 92,903 B, 109 INFs |
| fixture `bootmgfw.efi` | `ecf840beae697c45adf72de0484502c99cde6964774260c954895302808de1f2` | 4,126 B |
| fixture `BCD` | `8c06e550d475404cc9da7e56a55828c136e20798137f9fde30d3099634a87503` | 533 B |
| fixture `memtest.efi` | `0f49bee1d8dabbb7169dbbb55041590bf5c804195702bd3444a8acce9dd25397` | 269 B |
| fixture WIM (`wimlib-imagex capture`, index 1 "Windows fixture e2e") | `6dd1253939051b78eaa63c8b09e16d0e163a8ddfd5b8a2ae93c4c5833a86e020` | 7,986 B |
| fake ISO (xorriso) | `5fc6d681092af5d6be7759beac47516322a170f6a241fb66b82200e72b8cb52b` | 397,312 B |
| produced image (768 MiB, builder-computed) | `4406afed007a99303b63cd0f8f8aceb07c418dbd3863c7d856f5207be186163a` | 805,306,368 B |

Note: WIM capture timestamps make the fixture WIM/ISO hashes differ between
runs (seed-only log: WIM `fdbca09f…`, ISO `5ea366aa…`, otherwise identical
chain and result); the table is the full-run snapshot. `out/driver-manifest.json`
unchanged: `53552d87570d2022a5ba8dc332344cf33d37bf7b1f63c930958854be15d61177`.

Spot hashes (staged → ESP and staged → DriverStore, all equal):
`Drivers/Audio/ADCM/qcadcm7150.inf` `74a23401…`, `.sys` `44b39056…`,
`.cat` `111bf57a…`, `Drivers/SOC/PMIC/Extension/qcpmicext7150.sys` `6c15ec7b…`
(full hashes in harness log `SPOT` lines).

## Verified (full run)

- Builder exit 0; log has `WIM-STATUS STAGED-DIR` (twice) and never
  `WIM-STATUS APPLIED` / `APPLIED-TO-NTFS`; log `WIM-PRESENCE … size=7986`,
  `WIM-EXTRACTED … sha256=6dd12539…` matches fixture WIM.
- GPT parse PASS: protective MBR, primary+backup header CRCs, entries CRC,
  32×128 shape; ESP type GUID LBA 34–1048609 (512 MiB), Windows type GUID
  1048610–1572829, NTFS signature at Windows slice offset 3.
- ESP via mtools: `bootmgfw.efi`, `BCD`, `SILICIUM_UEFI.fd`,
  `driver-manifest.json`, `README.txt` present; extracted hashes equal
  fixtures / chosen FD / tmp manifest. ESP README contains
  `WIM-STATUS STAGED-DIR` and the FD sha256.
- ESP driver tree: builder `driver files=766` == staging file count
  (766 files, 308,655,074 B); manifest present. ESP total files =
  766 drivers + 3 ISO Microsoft + FD + manifest + README = **772**.
  `mdir` totals: 311,899,229 B used, 221,614,080 B free of 512 MiB.
- wim-stage-tree: base `kernel32.dll` hash intact after apply; injected
  packages = **106** (`INJECTED packages=106 files=734 skipped=37`), repo
  dir count == 106 expected (dirs with a direct `.inf`, harness-mirrored
  count); 4 spot files hash-equal staged → `FileRepository/<pkg>/`.
  10 basename collisions renamed `__2`/`__3` by `wim-stage.py` (logged
  `WARNING package name collision`).

## Seed

`--seed-only` and the seed segment of the full run: one byte flipped in a
tmp staging copy (`PkgA/fakedev.sys`) **before** the builder run, then the
builder ran `--wim-stage-dir` with that copy as `--drivers-dir`. ESP hash
assert FAILed exactly as required and was detected:
orig `e766aef7601f0ae976867a472e0f4f06b1f0e9cf448e78285cd3d62d7885af90` ≠
ESP `2e6cfe723dc6421e96cd9ed197def846817ae4d4c32f83756df68b235c43d5d3`
(= corrupted hash; wim-stage tree likewise carries the corrupted bytes).
Compilation of the detection is the PASS (`SEED-DETECTED` in both logs).

## Regressions (subprocess, plain env with `FD_PATH`/`WIN11ARM_ISO` unset)

| Harness | Result |
|---|---|
| `scripts/test-production-image.py` | exit 0, `ALL PASS` (in harness log) |
| `scripts/test-wim-stage.py` | exit 0, `ALL PASS` (incl. its own internal production regression) |

## What remains for a real ISO

1. **Edition index.** `--wim-index` defaults to 1; a real multi-edition
   `install.wim` needs `wimlib-imagex info install.wim` first and the
   Windows 11 ARM64 edition index passed explicitly. `install.esd`/`.swm`
   layouts still fail clean in the builder (pre-existing blocker).
2. **Final write of the staged tree.** `WIM-STATUS STAGED-DIR` is directory
   staging only: either copy the tree onto the NTFS partition on an
   `ntfs-3g` host (`--apply-wim` path, still gated here — `ntfs-3g` binary
   absent), or recapture via `wim-stage.py update` and ship updated-WIM
   media for setup to apply. Neither finish is proven on a real WIM.
3. **BCD device paths unverified.** The fixture BCD is copied verbatim, as
   a real ISO's would be; whether it points at the install media or the
   Windows partition, and any offline `bcdedit /store` correction, stays
   untestable without a real ISO + device.
4. Real-ISO layout unknowns carry over from IMAGE-PRODUCTION-AUDIT.md:
   actual UDF paths/case, `EFI/BOOT/BOOTAA64.EFI`, and ESP fit — real
   `EFI/Microsoft` plus the 312 MB staged tree must fit the 512 MiB ESP
   (here: 221,614,080 B free, so real Microsoft tree has headroom).
5. DriverStore drop-in ≠ PnP enrollment (see WIM-STAGE-AUDIT.md): no INF
   validation/signature decision, simplified `<pkg>` naming, collisions
   renamed. Bind on A71 hardware remains unproven.

Reproduce: `python3 scripts/test-production-e2e.py` (full, incl. regressions)
and `python3 scripts/test-production-e2e.py --seed-only`. Scratch
`tmp/phase-prodimg2/` removed at lane end; the harness recreates it on demand.
