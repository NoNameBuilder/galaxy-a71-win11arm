# STOCKREADY4-AUDIT — LZ4WEB verdict applied to STOCK-READY.md (lane STOCKREADY4)

Verdict: `STOCK-READY.md` UNKNOWN heimdall `.lz4` wording replaced with
UNSUPPORTED-direct wording, 40 lines (cap ≤44; held at ≤40 so legacy
harness still passes). Only `STOCK-READY.md` edited; no other changes.

## Sources (audit tokens only, no web re-check, no zip reads)

- `LZ4WEB-AUDIT.md`: verdict UNSUPPORTED for direct `.lz4` flashing by
  heimdall itself. Decisive quote (Henrik Grimler91, Benjamin-Dobell
  issue #502, https://github.com/Benjamin-Dobell/Heimdall/issues/502):
  "You can't send the compressed file to the device, but it could be
  automatically extracted on-the-fly by heimdall" — on-the-fly extraction
  hypothetical, not shipped. Implication (§4-§5): external `lz4`
  decompression before `heimdall flash`; Odin-on-Windows full-package /
  full AP restore remains the route consuming the AP tar as packaged.
- `LZ4-AUDIT.md` local census (superseded UNKNOWN): heimdall help
  appendix lz4 occ 0, FLASHCMD occ 0, binary `/usr/bin/heimdall` lz4
  count 0, top-level `*.md` census 100 occ / 77 lines. Local absence
  alone could not distinguish absent feature from absent docs.
- Prior facts unchanged: `boot.img.lz4` 17972985 bytes present in AP
  tar, plain `boot.img` absent.

## Edit (only `STOCK-READY.md`, line 36 closing sentence)

Old wording verbatim: "Whether heimdall handles `.lz4` directly:
UNKNOWN — not claimed here."

New wording (same line, plain words): Heimdall cannot send `.lz4`
files directly — UNSUPPORTED direct (LZ4WEB-AUDIT.md;
https://github.com/Benjamin-Dobell/Heimdall/issues/502; maintainer:
"You can't send the compressed file to the device"): decompress
`boot.img.lz4` externally first for the boot-only pattern above, or
full stock AP restore via Odin on Windows consuming the AP tar as
packaged (LZ4WEB-AUDIT §4-§5). No Odin steps beyond LZ4WEB-AUDIT text
invented; pre-existing Odin line 38 unchanged.

Truthful token clash: legacy harnesses needle
`UNKNOWN — not claimed here`. Preserved truthfully only for a distinct
subject in the same replaced sentence: Odin's internal `.lz4`
mechanics — LZ4WEB §3-§4 scope limits state no claim about Odin's
internal handling/decompression mechanics. This does not weaken the
heimdall UNSUPPORTED-direct verdict. CSC `UNKNOWN` on line 24 unchanged.

## Caps compliance

- No emulation/QEMU, no builds, no git ops, no zip/tar content reads
  (audit tokens only; legacy test-stockready.py does size stat only).
- Python harness only, `nice -n 10`, `timeout 60`.
- Scratch only `tmp/phase-stockready4/` (seed copy), cleaned at end.

## Harness results (post-edit)

- Old `scripts/test-stockready.py`: PASS rc0
  (`logs/phase-stockready4-oldharness.log`) — lines=40.
- Old `scripts/test-stockready2.py`: PASS rc0
  (`logs/phase-stockready4-oldharness2.log`) — lines=40.
- Old `scripts/test-stockready3.py`: PASS rc0
  (`logs/phase-stockready4-oldharness3.log`) — lines=40.
- New `scripts/test-stockready4.py`: PASS rc0
  (`logs/phase-stockready4-harness.log`). Tokens: `UNSUPPORTED`,
  `https://github.com/Benjamin-Dobell/Heimdall/issues/502` (incl.
  `issues/502`), maintainer quote fragment, `LZ4WEB-AUDIT`,
  `boot.img.lz4`, `17972985`, `Odin on Windows`; old UNKNOWN heimdall
  sentence forbidden; lines ≤44. Internal seed
  (`UNSUPPORTED`→`SUPPORTED`) rejected every run.
- Seed (tmp copy): verdict token flipped `UNSUPPORTED`→`SUPPORTED` in
  `tmp/phase-stockready4/STOCK-READY-seed.md`, run on copy FAIL rc1
  (`logs/phase-stockready4-seed.log`).
- Post-clean: `tmp/phase-stockready4` absent
  (`logs/phase-stockready4-postclean.log`).

## Deliverables and cleanup

- `STOCK-READY.md` (edited, 40 lines) — only pre-existing file edited.
- `STOCKREADY4-AUDIT.md` — this file.
- `scripts/test-stockready4.py` — new harness.
- `logs/phase-stockready4-oldharness.log`,
  `logs/phase-stockready4-oldharness2.log`,
  `logs/phase-stockready4-oldharness3.log`,
  `logs/phase-stockready4-harness.log`,
  `logs/phase-stockready4-seed.log`,
  `logs/phase-stockready4-postclean.log`.
- Scratch `tmp/phase-stockready4/` cleaned, verified absent (postclean log).
