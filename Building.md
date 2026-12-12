# Building

## UEFI boot image

The firmware tree itself is not in this repo. FD images are built
from a clone of the original Hakios `a71Pkg` tree with the patches
in `patches/` applied in canonical order, using the Project Mu
EDK2 build on Linux x86_64.

- Canonical patch order (18 FD17 steps, then FD18 continuation
  D1–D5 + gpu-v2): executable replay in
  `scripts/test-buglesslane4.py` and `scripts/test-buglesslane5.py`
  (step 9 / step 12 use the `.fuzz0.patch` regenerations in
  `patches/`, which apply with fuzz 0 and produce identical output).
- FD build variants used historically: `scripts/fd-build-windows*.sh`
  and `scripts/fd-build.sh`. Read the script for exact invocation.
- Output images land in `out/` (gitignored), e.g.
  `out/Mu-hakios-fd17.img`, `out/Mu-hakios-fd18.img`.

Apply patches on a copy of the Hakios tree only — never edit an
original reference tree in place:

```
patch -p1 < patches/<step>.patch   # per step, in canonical order
```

## Flashing (boot partition)

Phone in Download mode first. Dry-run prints the exact command and
writes nothing:

```
bash scripts/flash-a71-boot.sh out/Mu-hakios-fd17.img
PITGO=1 bash scripts/flash-a71-boot.sh out/Mu-hakios-fd17.img --execute
```

`--execute` without `PITGO=1` refuses. Requires `heimdall` on the host.

## Windows image

Skeleton assembler (`build.sh`): GPT image from a user-supplied
Windows 11 ARM ISO plus drivers. Never downloads from the network.

```
cp config/a71.env.example config/a71.env   # then set WIN11ARM_ISO, DRIVERS_DIR
./build.sh
```

Host tools required: `python3`, `7z`, `mtools` (`mcopy`, `mmd`),
`mkfs.fat`. `config/a71.env` is gitignored and must never be committed.

## Tests

Host harnesses are Python 3 standard library only:

```
python3 scripts/test-<lane>.py
```

Each harness prints PASS/FAIL and exits non-zero on failure.
Lane scratch files go only under `tmp/phase-<lane>/` and are
deleted when the lane finishes.
