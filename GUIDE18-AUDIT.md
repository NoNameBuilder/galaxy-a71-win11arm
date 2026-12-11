# GUIDE18-AUDIT — BISECT-PROTOCOL Stage 1 PIT format note

## Verdict: note added, all harnesses PASS (seed FAIL expected)

## Source (`PITWEB-AUDIT.md`)

Upstream `Interface::PrintPit` (Benjamin-Dobell/Heimdall master; v2.2.2 tag
404 in that repo) prints per entry a `--- Entry #N ---` boundary, with
`Partition Block Count:` **before** `Partition Name:`. Output is
multi-entry; BOOT is one entry among many. Pre-fix parser returned the
next entry's count (RECOVERY 65536 synthetic) instead of BOOT 32768; fixed
parser is entry-aware (`ENTRY_RE` + obsolete-field guard), post-fix BOOT
32768, test-pitparse 37/37.

## Edit — `BISECT-PROTOCOL.md` Stage 1 only (2 content lines)

In Stage 1 step 4, after the `pit-parse.py` code block, before the
"Record its output line" sentence:

- Real print-pit shape: multi-entry, `--- Entry #N ---` boundary per
  entry, `Partition Block Count:` before `Partition Name:`, BOOT one
  entry among many.
- Parser now entry-aware (fixed per PITWEB).
- Example output token labelled example only: `BOOT raw_token=32768
  parsed_int=32768` is the PITWEB synthetic value, not a device value.

Fallback (`BOOT-SIZE-NOT-FOUND`, eyeball, no abort) and size gate
(img size ≤ BOOT size else STOP) lines unchanged. No other sections.

## Harnesses (post-edit, `nice -n 10`, ≤60s each)

- `scripts/test-bisectproto.py` rc0 PASS (`logs/phase-guide18-test-bisectproto.log`)
- `scripts/test-guide9.py` rc0 PASS (`logs/phase-guide18-test-guide9.log`)
- `scripts/test-guide10.py` rc0 PASS (`logs/phase-guide18-test-guide10.log`)
- `scripts/test-guide17.py` rc0 PASS (`logs/phase-guide18-test-guide17.log`)
- `scripts/test-guide18.py` rc0 PASS (`logs/phase-guide18-test-guide18.log`)
- `scripts/test-guide18.py --seed` rc1 expected FAIL
  (`logs/phase-guide18-test-guide18-seed.log`)

## New harness (`scripts/test-guide18.py`, stdlib only)

Asserts doc tokens `--- Entry #`, `Partition Block Count:`,
`Partition Name:` (Block Count before Name), multi-entry / BOOT one
entry among many, entry-aware wording, example `BOOT raw_token=32768
parsed_int=32768` + "PITWEB synthetic, not device value" label, against
`PITWEB-AUDIT.md` (`Interface::PrintPit`, `--- Entry #%d ---`,
32768) and `scripts/pit-parse.py` `ENTRY_RE`. Default PASS rc0.
Seed strips `Partition Block Count:` in a `tmp/phase-guide18/` copy →
FAIL rc1 expected, production doc untouched, copy removed.

## Cleanup

Scratch `tmp/phase-guide18/` absent after seed run, verified in
`logs/phase-guide18-cleanup.log`. Deliverables only:
`BISECT-PROTOCOL.md` (edited), `GUIDE18-AUDIT.md`,
`scripts/test-guide18.py`, `logs/phase-guide18-*.log`.
No emulation/QEMU, no builds, no heimdall device commands, no git ops.
