# STOCKREADY3-AUDIT — APENTRIES census applied to STOCK-READY.md (lane STOCKREADY3)

Verdict: `STOCK-READY.md` updated surgically, 40 lines (cap ≤44; held at
≤40 so legacy harness still passes). AP tar notables from
`APENTRIES-AUDIT.md` (12/12 entries) now present; no zip/tar re-reads
this lane (audit tokens only).

## Edit (only `STOCK-READY.md` edited; boot line area)

New line 37, inserted after boot line 36 (blank line after Odin line
removed to hold total at 40):

`AP tar census (12/12) notables: `recovery.img.lz4`, `vbmeta.img.lz4`, `vbmeta_samsung.img.lz4`, `super.img.lz4`. Plain `boot.img`: ABSENT. No `system.img.lz4`-named entry. No `modem`-named entry.`

Source: APENTRIES-AUDIT census table entries 2, 7, 8, 10 present;
absence wording from APENTRIES-AUDIT § exact-name presence /
stock-inventory lines (`Plain `boot.img`: ABSENT`,
`No `system.img.lz4`-named entry`, `No `modem`-named entry` —
names only, no interpretation).

Preserved verbatim on line 36: `Whether heimdall handles `.lz4`
directly: UNKNOWN — not claimed here.` No Odin/heimdall procedure
claimed for `.lz4` entries; no new flash instructions.

## Caps compliance

- No emulation/QEMU, no builds, no git ops.
- No zip/tar reads this lane; audit tokens only.
- Python harness only, `nice -n 10`, `timeout 60`.
- Scratch only `tmp/phase-stockready3/` (seed copy), cleaned at end.

## Harness results

- Old harness `scripts/test-stockready.py`: PASS rc0
  (`logs/phase-stockready3-oldharness.log`) — lines=40.
- Old harness `scripts/test-stockready2.py`: PASS rc0
  (`logs/phase-stockready3-oldharness2.log`) — lines=40.
- New harness `scripts/test-stockready3.py`: PASS rc0
  (`logs/phase-stockready3-harness.log`). Tokens: `recovery.img.lz4`,
  `super.img.lz4`, `vbmeta.img.lz4`, `vbmeta_samsung.img.lz4`,
  `boot.img.lz4`, plain-ABSENT, no-system, no-modem,
  `UNKNOWN — not claimed here`, `12/12`, lines ≤44.
  Internal seed (`super.img.lz4`→`super.img.lz5`) rejected every run.
- Seed (tmp copy): token flipped `super.img.lz4`→`super.img.lz5` in
  `tmp/phase-stockready3/STOCK-READY-seed.md`, run on copy FAIL rc1
  (`logs/phase-stockready3-seed.log`).
- Post-clean: `tmp/phase-stockready3` absent (`exists=False` before
  and after), all three harnesses rc0
  (`logs/phase-stockready3-postclean.log`).

## Deliverables and cleanup

- `STOCK-READY.md` (edited, 40 lines) — only pre-existing file edited.
- `STOCKREADY3-AUDIT.md` — this file.
- `scripts/test-stockready3.py` — new harness.
- `logs/phase-stockready3-oldharness.log`,
  `logs/phase-stockready3-oldharness2.log`,
  `logs/phase-stockready3-harness.log`,
  `logs/phase-stockready3-seed.log`,
  `logs/phase-stockready3-postclean.log`.
- Scratch `tmp/phase-stockready3/` cleaned, verified absent (postclean log).
