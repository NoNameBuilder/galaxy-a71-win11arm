# WINPESYNTH audit — bootmgfw.efi synthesis direction fix (host-only)

Lane WINPESYNTH. No device ops, no git ops, live
`scripts/make-winpe-image.py` NOT edited (patch only, tmp copy patched).
Scratch only `tmp/phase-winpesynth/` (removed at lane end; harness
recreates `tmp/phase-winpesynth/test` on demand and self-cleans it).
Sources: `WINPECHK-AUDIT.md` (zip `winpe_desktop_NODRIVERS.zip` sha
`d60f2f01…`, `bootaa64.efi` hash == in-WIM `bootmgfw.efi` `501fbc16…`,
builder rc1 missing bootmgfw only, manual `cp bootaa64→bootmgfw` rc0
1600 MiB), live builder, `scripts/test-winpe-image.py` fixture pattern.
Deliverables: `patches/winpe-bootmgfw-synth.patch` (4449 B, 76 lines,
sha256 `00853462a834eaf0f623d83f073ea6fae88a40180924eb3d18a9992423360ea0`),
`scripts/test-winpesynth.py`, this audit, `logs/phase-winpesynth-*.log`.

## 1. Synthesis / requirement sites (live file, pre-patch)

Live file sha256 `6752a86d57fa9c3855de2478e634b600458e5095bafebf7334158113e24cc2c7`
(290 lines, current worktree — see §4 base note).

| Site | Live `scripts/make-winpe-image.py` | Behavior |
|---|---|---|
| `REQUIRED` tuple | L30: `("EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/BCD", "sources/boot.wim")` | hard-requires all three, case-insensitive via `find_rel` (L107–117) |
| Required check + fail-clean | L186–195: `missing=[…find_rel(pe_dir)…]`, prints `PE-FILE … present/MISSING`, `FAIL missing required PE file: <rel> … no output written`, rc 1 | runs on `pe_dir` BEFORE staging; bootmgfw missing ⇒ fail even if `EFI/BOOT/BOOTAA64.EFI` present |
| Staging | L199–205: `screen=work/pe-tree`, `shutil.copytree(pe_dir, screen)` | verbatim copy; input untouched |
| Forward synth (only synth) | L206–215: `boot_aa64=find_rel(screen,"EFI/BOOT/BOOTAA64.EFI")`, `bootmgfw=find_rel(screen,"EFI/Microsoft/Boot/bootmgfw.efi")`; if `boot_aa64 is None`: `shutil.copy2(bootmgfw, dest=EFI/BOOT/BOOTAA64.EFI)` + `SYNTH EFI/BOOT/BOOTAA64.EFI …` | reverse of Driverless-zip need: synthesizes BOOTAA64 **from** bootmgfw, never bootmgfw from BOOTAA64 |
| WIM validation | none beyond presence in `REQUIRED` (no magic/content check anywhere in builder) | a stub `boot.wim` would pass the builder; fixtures below still use real `wimlib-imagex capture` WIMs per `test-winpe-image.py` L135–146 |

## 2. Fix (patched tmp copy; `patches/winpe-bootmgfw-synth.patch`)

Minimal restructure, staged-tree only, input `pe_dir` never mutated:

- Docstring (L16–20 patched): document reverse synthesis.
- Move staging (`copytree` to `screen`, formerly L199–205) BEFORE the
  required check; `n_pe_files` still counted on `pe_dir` pre-synth.
- New reverse synth (patched L202–210):
  `if bootmgfw is None and boot_aa64 is not None:` → destination dir =
  parent of staged `BCD` when present (preserves on-disk case of
  `…/Microsoft/Boot/`), else `screen/EFI/Microsoft/Boot`; `mkdir -p`;
  `shutil.copy2(boot_aa64, dest_dir/"bootmgfw.efi")`;
  log `SYNTH EFI/Microsoft/Boot/bootmgfw.efi copied from EFI/BOOT/BOOTAA64.EFI sha256=… (Driverless zip …; Mu EDK2 default path)`.
  Mirrors forward-synth target/log style (patched L224–231, unchanged).
- Required check (patched L212–223) now runs on staged `screen`, so a
  synthesized bootmgfw counts present. Fail-clean unchanged: same
  `FAIL missing required PE file: <rel> under --pe-dir … -- no output
  written`, rc 1, before any image write. Improved token when bootmgfw
  still missing (patched L221–222):
  `FAIL no synthesis source for bootmgfw.efi: EFI/BOOT/BOOTAA64.EFI also absent under --pe-dir …`
  (names both files; exact original token preserved on preceding line).
- Forward synth BOOTAA64-from-bootmgfw unchanged (fires only when
  bootaa64 absent; unreachable when reverse synth just created bootmgfw
  from an existing bootaa64). README line in image updated accordingly.

Patched builder sha256 `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`.

## 3. Fixture results (tmp only, no 1600 MiB rebuild)

Fixture pattern reused read-only from `test-winpe-image.py`
`build_fixture` (L122–147): tiny files + real `wimlib-imagex capture`
`--compress=none` WIM. No zip extraction needed (builder checks
presence only, §1).

- **`test-winpe-image.py` against PATCHED builder** (copied into tmp
  sandbox mirroring project layout `sandbox/{scripts,out,tmp}`, patched
  builder + copied `make-gpt.py` + FD symlink): **rc 0, 42 PASS / 0 FAIL**
  (`logs/phase-winpesynth-testwinpe-patched.log`). Includes forward
  `SYNTH EFI/BOOT/BOOTAA64.EFI`, GPT parse-back hash asserts both
  partitions, no-FD run, seed missing-`boot.wim` rc1.
- **New harness `scripts/test-winpesynth.py`** (stdlib + tools):
  **rc 0, 20 PASS / 0 FAIL** (`logs/phase-winpesynth-harness.log`):
  - A bootaa64-only (BCD+real WIM, no bootmgfw) → rc 0,
    `SYNTH EFI/Microsoft/Boot/bootmgfw.efi copied from EFI/BOOT/BOOTAA64.EFI`,
    input tree untouched, ESP parse-back `bootmgfw.efi` sha == fixture
    bootaa64 sha (`785ce70a…`).
  - B both absent → rc 1, names `EFI/Microsoft/Boot/bootmgfw.efi` AND
    `EFI/BOOT/BOOTAA64.EFI also absent`, no image.
  - C bootmgfw-only → rc 0, forward `SYNTH EFI/BOOT/BOOTAA64.EFI` (regression).
  - Seed: synth block (patched L202–210) removed from tmp copy → case A
    rc 1 `missing required PE file: EFI/Microsoft/Boot/bootmgfw.efi`,
    no image → `SEED-DETECTED`.
  - Harness rebuilds patched builder from live file read-only + patch
    (`patch -p1 -i`, rc 0 asserted); live builder sha unchanged after run.
- **Patch apply-test**: fresh tmp copy of live file + `patch -p1` →
  rc 0, `cmp` byte-identical to tested patched copy (both
  `594a157e…`); live file `6752a86d…`.
- Post-cleanup harness re-run: rc 0 (see
  `logs/phase-winpesynth-harness-postclean.log`); scratch
  `tmp/phase-winpesynth/` absent at lane end (§5).

## 4. Integration note

- **Base**: patch applies to CURRENT worktree
  `scripts/make-winpe-image.py` sha `6752a86d…` (290 lines). That file
  carries **pre-existing uncommitted modifications** (not made by this
  lane; no git ops run here to inspect them). Push lane: apply
  `patches/winpe-bootmgfw-synth.patch` (`patch -p1` or `git apply`)
  **after** those pre-existing mods are committed or stashed, and only
  if the file still hashes `6752a86d…` (or hunks still apply cleanly);
  if the file moved, rebase the two hunks (docstring + L186–231 region)
  by hand — context is small and stable.
- After applying, `scripts/test-winpechk.py` static assert
  `builder-no-reverse-synth-bootmgfw` (L152–153) will FAIL by design —
  update it to expect the reverse synth (its live-zip verdicts are
  unaffected). `scripts/test-winpe-image.py` needs no change (proven §3).
- Real-tree effect: Driverless zip extracted tree now builds without
  manual `cp` (WINPECHK §3 manual copy becomes optional); synthesized
  bootmgfw is hash-identical to `bootaa64.efi` (`501fbc16…` on the real
  zip). No 1600 MiB rebuild run in this lane (host-only constraint);
  first real run is the user's TEST-GUIDE Step 2 build.

## 5. Cleanup

`tmp/phase-winpesynth/` (231 MiB incl. two 64 MiB sandbox images)
deleted at lane end; harness runs post-cleanup self-clean its
`tmp/phase-winpesynth/test`. No other scratch touched.
Logs: `logs/phase-winpesynth-testwinpe-patched.log`,
`logs/phase-winpesynth-harness.log`,
`logs/phase-winpesynth-harness-postclean.log`,
`logs/phase-winpesynth-cleanup.log`.
