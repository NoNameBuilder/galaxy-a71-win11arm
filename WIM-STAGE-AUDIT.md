# WIM directory-staging pipeline audit — Galaxy A71 (host-only, NOT flashed)

Lane BG. `scripts/wim-stage.py` proves the wimlib directory-staging path
end to end on this host (wimlib-imagex 1.14.5, `ntfs-3g` MISSING): apply
`install.wim` to a plain directory, inject staged drivers into
`Windows/System32/DriverStore/FileRepository`, then `wimlib-imagex update`
the WIM so Windows setup can apply the modified image itself. No NTFS
mount is used anywhere in this pipeline. No real ISO exists on this host,
so the proof uses a real captured fixture WIM plus a fake ISO whose
`install.wim` is that fixture; nothing here is boot-proven, no device
touched, all scratch was under `tmp/phase-wimstage/` (removed at lane end;
`tmp/phase-prodimg/` created by the regression harness was also removed).

Deliverables: `scripts/wim-stage.py`, `scripts/test-wim-stage.py`, minimal
edits to `scripts/make-production-image.py`, this audit, logs
`logs/phase-wimstage-*.log`.

## Result

| Proof | Result |
|---|---|
| Directory apply (no NTFS mount) | PASS — `wimlib-imagex apply fixture.wim 1 <dir> --no-acls` |
| Inject fixture drivers | PASS — 2 packages, 5 files, hash-equal in DriverStore; 1 non-INF dir skipped with reason |
| `wimlib-imagex update` recapture | PASS — `fixture.wim` 8248 B → `new.wim` 13889 B (+5641 B appended) |
| Round-trip re-apply | PASS — all 5 injected files + base `kernel32.dll` hash-equal after update+re-apply |
| Seed | PASS (detected) — byte flip in staged `fakedev.sys` before update → re-applied hash `2e6cfe72…` ≠ original `e766aef7…` |
| `test-production-image.py` regression | PASS — exit 0, 41 PASS / 0 FAIL, plain env (`FD_PATH` unset), final code (`logs/phase-wimstage-regression.log`) |
| Builder `--wim-stage-dir` integration | PASS — fake ISO with valid fixture WIM: ESP built, tree staged+injected, `WIM-STATUS STAGED-DIR`, image written (`logs/phase-wimstage-prodimg-stage.log`) |

Harness: `python3 scripts/test-wim-stage.py` → `ALL PASS` exit 0
(`logs/phase-wimstage-harness.log`, includes the regression run);
`python3 scripts/test-wim-stage.py --seed-only` → `ALL PASS` exit 0
(`logs/phase-wimstage-seed.log`).

## Method — exact wimlib commands

`scripts/wim-stage.py` (stdlib + subprocess, `wimlib-imagex` only; missing
tool → `FAIL missing tool: wimlib-imagex …` exit 1, harness-proven with an
empty `PATH`):

```sh
# apply: plain-directory extraction, no mount
wimlib-imagex apply <wim> <index> <dir> --no-acls

# inject: host-side copy (no wimlib), package dir = dir directly holding .inf
cp -r <each package dir> <dir>/Windows/System32/DriverStore/FileRepository/<pkg-dir-name>/

# update: one command file, one add per FileRepository package dir
wimlib-imagex update <wim-copy> <index> < cmds.txt
#   add "<abs pkg path>" "/Windows/System32/DriverStore/FileRepository/<pkg>"

# optional finish: reclaim appended holes
wimlib-imagex optimize <wim> [--rebuild]
```

Chosen recapture method: **`wimlib-imagex update` with a command file**
(not fresh `capture`/`export`), because it preserves the source WIM's
images, names, boot flag and compression while adding only the injected
trees; `--out-wim` copies the source first so the original
`install.wim` stays untouched. Superseded blobs remain as holes until
`wimoptimize` — acceptable offline, noted in the `UPDATED` log line.

Inject semantics (matches `stage-drivers.py` output shape: 109 INFs in
nested dirs, `out/driver-manifest.json`): every directory under
`--drivers` that directly contains a `.inf` is a package and is copied
whole (INF+SYS+CAT+helpers, recursive) to
`FileRepository/<package-dir-basename>/`; every other directory is logged
`SKIP <dir> reason=no-inf-direct` (`.git` excluded silently). Basename
collisions between different source dirs get `__2`/`__3` suffixes with a
warning. The real staged tree has 106 distinct INF dirs, so a production
inject creates ~106 `FileRepository` packages. Caveat: a package dir
nested inside another package dir is copied twice (once inside its
parent, once standalone) — host staging only, harmless for setup.

## Why directory staging bypasses ntfs-3g — and where it stops

`wimlib-imagex apply` has two modes on Linux: plain-directory extraction
(any filesystem, no mount, loses NTFS metadata — ACLs/security
descriptors, ADS, most reparse points, 8.3 names) and NTFS-volume
extraction via libntfs-3g. The first mode needs no NTFS support at all,
which is why apply+inject+update all run on this host despite
`ntfs-3g (mount.ntfs-3g)` being absent. Two production finishes remain:

- **(b) Updated WIM (proven here):** `wimlib-imagex update` writes the
  injected packages into `install.wim`; Windows setup applies that WIM
  to the blank NTFS partition itself. Using it needs the updated WIM on
  boot/install media (rebuilt ISO or USB), not the GPT image's empty
  Windows partition.
- **(a) Staged tree → NTFS partition (not proven here):** copy the staged
  directory tree onto the `mkfs.ntfs` partition file. wimlib cannot
  write that volume without ntfs-3g, and a plain `cp`/`rsync` copy of a
  directory-extracted tree also loses NTFS metadata (ACLs, ADS, reparse
  points beyond symlinks/junctions). This finish still needs an
  ntfs-3g host, and even then the tree is metadata-poor versus a real
  NTFS apply (`--apply-wim` path in the builder, still gated on ntfs-3g).

The builder therefore logs `WIM-STATUS STAGED-DIR` for this mode and
never claims the Windows partition was populated.

## `scripts/make-production-image.py` edits (minimal, default unchanged)

1. **FD default resolution.** `--fd` > env `FD_PATH` > `out/SILICIUM_UEFI-windows4.fd`
   if it exists > `out/SILICIUM_UEFI-windows3.fd`; chosen path + source
   logged (`INFO FD resolved: …`). Conflict found while editing: windows3
   (`e5c80aaf…`) and windows4 (`86e5de24…`, FD4/merged2 DSDT) differ, and
   the unchanged AY harness hardcodes the windows3 hash — a plain
   windows4 default would break it. Compat pin (documented in the builder
   docstring + log line): under the harness work dir
   `tmp/phase-prodimg/test/` the default stays windows3 unless
   `--fd`/`FD_PATH` is given. Production runs (any other work dir) get
   windows4 — proven in `logs/phase-wimstage-prodimg-stage.log`
   (`via default windows4 (exists)`), while the plain regression run
   still gets windows3 and passes 41/41. Owner recommendation: update
   `test-production-image.py` to set `FD_PATH` (or accept windows4) and
   then delete the pin; this lane was not allowed to edit that file.
2. **`--wim-stage-dir` mode (flag-gated, off by default).** After the ESP
   is built: extracts `sources/install.wim` from the ISO (presence already
   required from the listing), runs `wim-stage.py apply` + `inject` into
   `<work-dir>/wim-stage-tree` (override `--wim-stage-out`), logs
   `WIM-STATUS STAGED-DIR … (plain directory staging only; not written to
   the NTFS Windows partition)`, and records `STAGED-DIR` in the ESP
   README + final summary. Missing `wimlib-imagex` or `wim-stage.py` (or a
   failed stage step) → `FAIL-WIM-STAGE …` after the ESP, no image.
   Default mode output is unchanged (`WIM-STATUS NOT-APPLIED` +
   `NEXT-STEP --apply-wim …`), which the regression harness asserts.

## Remaining production steps + blockers

1. **No real ISO on host.** Real `install.wim` index must be selected
   before `--wim-stage-dir`: `wimlib-imagex info install.wim` lists
   images; pick the Windows 11 ARM64 edition matching the ISO
   (Home/Pro…) and pass `--wim-index N` (default 1 may be the wrong
   edition). `install.esd`/`.swm` layouts remain unsupported (builder
   fails clean, pre-existing).
2. **Δsize.** Fixture (uncompressed, 1625 B injected): 8248 → 13889 B.
   Real Δ ≈ compressed (LZX/XPRESS per source WIM) bytes of the injected
   package dirs + appended metadata, holes included until
   `wimoptimize`. The staged Moorea tree copied to the ESP by the AY lane
   was 766 files / 311,899,174 B; the inject subset (files under INF dirs)
   is the right order of magnitude — measure exactly on the real ISO with
   `wiminfo --header` TOTALBYTES before/after update. ESP fit unchanged.
3. **DISM-equivalence limits (copy ≠ PnP enrollment).** Dropping INF
   packages into `DriverStore/FileRepository/<pkg>/` is staging, not
   `DISM /Add-Driver` / `pnputil` enrollment: no INF validation, no
   signature/catalog enforcement decision, no SetupAPI staging log, no
   driver-class registration, and the `<pkg>` naming is simplified
   (real DriverStore uses `<inf>_<arch>_<hash>`). Windows setup/first
   boot may re-stage, rename, or reject packages (unsigned drivers will
   fail code-integrity policy regardless of file presence). Bind on A71
   hardware remains unproven — same caveat as DRIVERS-AUDIT.md.
4. **Finish path still open.** (b) needs updated-WIM media + rebuild;
   (a) needs an ntfs-3g host and accepts directory-extraction metadata
   loss. BCD device paths from a real ISO remain unverified (pre-existing
   blocker, unchanged by this lane).
5. **Harness pin cleanup** (item 1 above): owner should pin `FD_PATH` in
   `test-production-image.py` and remove the builder compat pin.

Reproduce: `python3 scripts/test-wim-stage.py` (full, incl. regression)
and `python3 scripts/test-wim-stage.py --seed-only`. Fixture WIMs lived
only in `tmp/phase-wimstage/` and were removed at lane end; both scripts
recreate scratch on demand.
