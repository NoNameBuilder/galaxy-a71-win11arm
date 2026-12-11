# GUIDE20-AUDIT — exact pit-parse command lines added to TEST-GUIDE pit step

## Verdict: 3 lines added to `TEST-GUIDE.md` pit step, all harnesses PASS (seed FAIL expected)

Caps honoured: no emulation/QEMU, no builds, no heimdall device
commands, no git ops. Scratch only `tmp/phase-guide20/` (seed copy,
self-cleaned, verified absent — `logs/phase-guide20-cleanup.log`).
Only edited file: `TEST-GUIDE.md`.

## Sources (verbatim)

`BISECT-PROTOCOL.md` Stage 1 parser command (L196):

```
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

`BISECT-PROTOCOL.md` Stage 1 GUIDE18 entry-aware note (L199-200):

> Upstream shape (`PITWEB-AUDIT.md`): multi-entry print-pit, each entry starts `--- Entry #N ---` boundary, `Partition Block Count:` before `Partition Name:`; BOOT one entry among many.
> Parser now entry-aware (fixed per PITWEB). Example only — PITWEB synthetic, not device value: `BOOT raw_token=32768 parsed_int=32768`.

`scripts/pit-parse.py` argv form (L153-155): `main(argv)` requires
`len(argv) == 2`, usage `usage: pit-parse.py <print-pit.txt>` — one
file argument, matching the protocol command above.

TEST-GUIDE pit step pre-edit anchors (§2 PIT capture, L502-507):

```bash
heimdall detect
heimdall print-pit > tmp/phase-flash-pit.txt
```

followed by "Send that file back. It is read-only: it changes nothing
on the phone." — no parser command, no entry-aware line, and no
≤BOOT STOP gate adjacent in the pit step (the gate existed only
distant at pre-edit L634, assets footnote: "Gate: image size must be
≤ BOOT size else STOP — do not flash (`BISECT-PROTOCOL.md` Stage 1
pit-parse compare).", unchanged by this edit).

## Edit — 3 lines at pit step, after print-pit command (post-edit L505, L508-509)

```bash
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

Parser is entry-aware: multi-entry output, BOOT one entry among many.
Gate: image size must be ≤ BOOT size else STOP — do not flash.

- Line 1: exact parser command verbatim from protocol Stage 1,
  inserted inside the existing bash block after `print-pit`.
- Line 2: entry-aware short form from GUIDE18 wording ("Parser now
  entry-aware" + "BOOT one entry among many", `BISECT-PROTOCOL.md`
  L199-200 / `GUIDE18-AUDIT.md`).
- Line 3: ≤BOOT STOP gate — absent adjacent pre-edit (see anchors
  above), so added once adjacent; distant L634 footnote gate
  pre-existing and unchanged, not duplicated adjacent to itself.

No other edits to `TEST-GUIDE.md`.

## Harnesses (`nice -n 10`, timeout 60, post-edit)

| Run | Result | Log |
|---|---|---|
| `scripts/test-guide12.py` | PASS rc0, 64/64 | `logs/phase-guide20-test-guide12.log` |
| `scripts/test-guide13.py` | PASS rc0, 15/15 | `logs/phase-guide20-test-guide13.log` |
| `scripts/test-guide14.py` | PASS rc0, 15/15 | `logs/phase-guide20-test-guide14.log` |
| `scripts/test-guide16.py` | PASS rc0, 5/5 | `logs/phase-guide20-test-guide16.log` |
| `scripts/test-guide19.py` | PASS rc0, 14/14 | `logs/phase-guide20-test-guide19.log` |
| `scripts/test-pitparse.py` | PASS rc0, 37 checks, 0 failures | `logs/phase-guide20-test-pitparse.log` |
| `scripts/test-guide20.py` (new) | PASS rc0, 10/10 — exact parser cmd, `pit-parse.py` + arg substrings, entry-aware, gate token in TEST-GUIDE; protocol cmd/entry-aware + pit-parse.py usage form in sources | `logs/phase-guide20-test-guide20.log` |
| `scripts/test-guide20.py --seed` | FAIL rc1 expected, 8/10 — parser-command token stripped to `STRIPPED` in `tmp/phase-guide20/` copy only, production TEST-GUIDE untouched, copy self-removed | `logs/phase-guide20-seed.log` |

No truthful token clash in old harnesses: all pass unmodified
post-edit (test-guide19 asserts presence tokens only, never absence
of the parser command).

## Deliverables / cleanup

- Deliverables only: `TEST-GUIDE.md` (edited), `GUIDE20-AUDIT.md`
  (this), `scripts/test-guide20.py`, `logs/phase-guide20-*.log`.
- Scratch `tmp/phase-guide20/` absent after seed run and at end
  (`logs/phase-guide20-cleanup.log`: `SCRATCH_ABSENT_OK`).
