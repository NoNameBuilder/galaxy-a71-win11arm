# GUIDE46-AUDIT — OUTCOME2 narrow stale fixes folded into OUTCOME-AUDIT.md in-place

Lane GUIDE46. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops. Python harness only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-guide46/` (seed copy, self-cleaned, verified absent at end).
Git read-only. ONLY edited source: `OUTCOME-AUDIT.md` (in-place, no
decision-row changes, gates preserved). Logs `logs/phase-guide46-*.log`.

Sources read live: `OUTCOME2-AUDIT.md` (OUTCOME-STALE narrow: §0
`PHOTO-INTAKE.md … 37 lines` vs live 48; §2 missing
`out/Mu-a71-boot12-fd12.img` row; `67108864` absent noted web-only),
`OUTCOME-AUDIT.md` live (188 lines pre-edit; `DECISION-ROWS: 27`),
`PHOTO-INTAKE.md` live measured 48 lines (`logs/phase-guide46-live.log`),
`FD12BUILD-AUDIT.md` boot12-fd12 tokens: packed
`out/Mu-a71-boot12-fd12.img` sha256
`5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
1564672 B (FD12BUILD lines 18-20, pack table line 200).

## Fix 1 — §0 PHOTO line-count token 37 → 48 (measured live)

Before (`OUTCOME-AUDIT.md:52` pre-edit, quoted in OUTCOME2-AUDIT STALE 1):
"`PHOTO-INTAKE.md` | PRESENT (landed, 37 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source"

After (live, `logs/phase-guide46-live.log` line 52):
"| `PHOTO-INTAKE.md` | PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source |"

Only the count token changed; §1–§4 field description untouched.
Live `PHOTO-INTAKE.md` = 48 lines measured this lane.

## Fix 2 — §2 add boot12-fd12 img row (existing row form, FD12BUILD token)

Before: §2 gate table (`OUTCOME-AUDIT.md:131-141` pre-edit) listed 9 imgs
ending with the r09rev row verbatim:
"| `out/Mu-a71-boot-r09rev.img` | 1564672 | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |"
No `out/Mu-a71-boot12-fd12.img` §2 row (OUTCOME2-AUDIT STALE 2).

After (new live line 142, same row form, FD12BUILD sha/size + R27 gate):
"| `out/Mu-a71-boot12-fd12.img` | 1564672 | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); Stage 3 late flash candidate, device-gated; pit gate still required |"

## Preserved / not changed

- NO decision-row R01–R27 changes: `git diff -- OUTCOME-AUDIT.md` =
  1 line modified (§0) + 1 line added (§2 row) only
  (`logs/phase-guide46-live.log`); `DECISION-ROWS: 27` == R-row count 27.
- Gates preserved: §2 gate rule, oversize-flag wording, pit-parse
  `img size must be ≤ BOOT size else STOP` untouched.
- `67108864` NOT added to OUTCOME-AUDIT: remains absent live
  (web-only candidate per OUTCOME2 row 8 / DEVSESS4 / BISECT3; no dump
  claim invented, no web size used as GO).

## Old harnesses (not edited)

- `scripts/test-outcome2.py`: pre-edit rc0
  (`logs/phase-guide46-old-outcome2-pre.log`), post-edit rc0
  (`logs/phase-guide46-old-outcome2-post.log`).
- `scripts/test-outcome.py` (exists): pre-edit rc0
  (`logs/phase-guide46-old-outcome-pre.log`), post-edit rc0
  (`logs/phase-guide46-old-outcome-post.log`).
- Safety-adjacent quick runs are the two above (token-relevant:
  DECISION-ROWS/R27/`67108864`-absent/oversize tokens); no other
  safety harness needed for these two token fixes.

## New harness / seed / cleanup

- `scripts/test-guide46.py` (stdlib only, `nice -n 10` ≤60s): tokens
  48-line PHOTO token `PRESENT (landed, 48 lines)`, boot12-fd12 §2 row
  token (1564672 + full FD12BUILD sha + gate wording),
  `DECISION-ROWS: 27` token == R rows 27, `67108864` absent in OUTCOME,
  live PHOTO == 48 lines, live FD12BUILD sha+1564672 present.
  PASS rc0 (`logs/phase-guide46-harness.log`).
- Seed `--seed`: copies OUTCOME-AUDIT.md into `tmp/phase-guide46/`,
  flips `48 lines` → `49 lines` in the copy, validates copy → FAIL
  rc1 expected (`logs/phase-guide46-seed.log`); production untouched.
- Post-cleanup PASS rc0 (`logs/phase-guide46-pass-postclean.log`);
  `tmp/phase-guide46` verified absent
  (`logs/phase-guide46-cleanup.log`).

Deliverables only: edited `OUTCOME-AUDIT.md`, this audit
(`GUIDE46-AUDIT.md`), `scripts/test-guide46.py`,
`logs/phase-guide46-*.log`.
