# GUIDE25-AUDIT — BISECT-PROTOCOL Stage 1 local-binary PIT confirmation

## Verdict: added (census: absent), all harnesses PASS (seed FAIL expected)

## Census — GUIDE18 note before edit (exact lines 200-201)

```
   Upstream shape (`PITWEB-AUDIT.md`): multi-entry print-pit, each entry starts `--- Entry #N ---` boundary, `Partition Block Count:` before `Partition Name:`; BOOT one entry among many.
   Parser now entry-aware (fixed per PITWEB). Example only — PITWEB synthetic, not device value: `BOOT raw_token=32768 parsed_int=32768`.
```

No `HEIMBIN`, `/usr/bin/heimdall`, or binary-confirmation wording present
(grep: no matches) — edit made, not skipped.

## Source (`HEIMBIN-AUDIT.md`, `PITWEB-AUDIT.md`)

- Local `/usr/bin/heimdall` v2.2.2: 108736 B, sha256 prefix
  `f343252891dd`, verdict `MATCHES-MASTER` (per-entry templates).
- Literals: `--- Entry #%d ---` @0x14626, `Partition Block Count: %d`
  @0x146f2 before `Partition Name: %s` @0x14743 (contiguous cluster;
  HEIMBIN §3 `.rodata` file-offset-order caveat applies).
- Master (`PITWEB-AUDIT.md`): `Interface::PrintPit` prints
  `Partition Block Count:` before `Partition Name:` per entry.

## Edit — `BISECT-PROTOCOL.md` Stage 1 only (1 line appended, line 202)

```
   Local binary confirmed (`HEIMBIN-AUDIT.md`): `/usr/bin/heimdall` v2.2.2 contains `--- Entry #%d ---`, `Partition Block Count: %d` before `Partition Name: %s` (MATCHES-MASTER).
```

Appended to GUIDE18 note (lines 200-201 unchanged). No other sections.

## Harnesses (post-edit, `nice -n 10`, ≤60s each)

- `scripts/test-bisectproto.py` rc0 PASS (`logs/phase-guide25-test-bisectproto.log`)
- `scripts/test-guide9.py` rc0 PASS (`logs/phase-guide25-test-guide9.log`)
- `scripts/test-guide10.py` rc0 PASS (`logs/phase-guide25-test-guide10.log`)
- `scripts/test-guide17.py` rc0 PASS (`logs/phase-guide25-test-guide17.log`)
- `scripts/test-guide18.py` rc0 PASS (`logs/phase-guide25-test-guide18.log`)
- `scripts/test-guide22.py` rc0 PASS (`logs/phase-guide25-test-guide22.log`)
- `scripts/test-guide25.py` rc0 PASS (`logs/phase-guide25-test-guide25.log`)
- `scripts/test-guide25.py --seed` rc1 expected FAIL (`logs/phase-guide25-test-guide25-seed.log`)

## New harness (`scripts/test-guide25.py`, stdlib only)

Asserts doc tokens `HEIMBIN-AUDIT.md` (HEIMBIN), `--- Entry #%d ---`
(Entry #%d / Entry-boundary wording), `/usr/bin/heimdall` v2.2.2,
`Partition Block Count: %d` before `Partition Name: %s` on the HEIMBIN
line, against `HEIMBIN-AUDIT.md` (`f343252891dd`, 108736,
`MATCHES-MASTER`, 0x146f2/0x14743). Default PASS rc0 (15 passes).
Seed strips `HEIMBIN-AUDIT.md` in a `tmp/phase-guide25/` copy → FAIL
rc1 expected (2 fails), production doc untouched, copy removed.

## Cleanup

Scratch `tmp/phase-guide25/` absent, verified in
`logs/phase-guide25-cleanup.log`. Deliverables only:
`BISECT-PROTOCOL.md` (edited), `GUIDE25-AUDIT.md`,
`scripts/test-guide25.py`, `logs/phase-guide25-*.log`.
No emulation/QEMU, no builds, no heimdall execution, no git ops.
