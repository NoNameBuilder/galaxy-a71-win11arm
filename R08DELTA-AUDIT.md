# R08DELTA audit — stale R08 rows in OUTCOME-AUDIT.md fixed (light)

Lane R08DELTA. Host-only docs fix. CAPS honored: NO EMULATION/QEMU, NO
builds/compiles, Python stdlib harness only (`nice -n 10`, ≤60s runs; one
`nice sha256sum` of r08rev img). Scratch only `tmp/phase-r08delta/`
(deleted at end, verified absent). No git ops.
Only edited file: `OUTCOME-AUDIT.md`.
Logs: `logs/phase-r08delta-*.log`.

## Live verify — PASS, matches R08FD2 record (`logs/phase-r08delta-live.log`)

One `nice -n 10 sha256sum out/Mu-a71-boot-r08rev.img` (rc0):

| Item | R08FD2 record | Live this lane | Verdict |
|---|---|---|---|
| img sha256 | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | match |
| img size | 1564672 B | 1564672 B (`stat`) | match |

Carried from `R08FD2-AUDIT.md` record (not re-derived this lane): FD sha
`676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3`,
counts 88/88, WLAN 0 Heap 2/0. No mismatch → edits proceeded (no STOP).

Read-only context: `ASSETS-AUDIT.md` oversize wording (§3/§4: > boot10
1533952 B, fit NOT claimed) used as the verbatim style for the new gate
text; `GUIDE12-AUDIT.md` recorded r08rev ABSENT then with no row added
(lines 39–45) — neither file edited.

## Edit mapping — `OUTCOME-AUDIT.md` ONLY

| Location | Was | Now |
|---|---|---|
| Dated delta note (new, top, after Scope) | — | **Delta 2026-12-12 (R08DELTA):** §0 snapshot predates R08FD2 landing, superseded for r08rev; img PRESENT 1564672 B sha `7518706f…1868bb`, live re-verified; legacy `test-outcome.py` ABSENT tokens fail, harness not edited |
| §0 snapshot row `R08FD2-AUDIT.md` (sibling) | `**ABSENT**`, img ABSENT, no sha/size | PRESENT (2026-12-12 delta) — img 1564672 B sha `7518706f…1868bb`, FD `676167cc…a1a3` / 3145728 B, counts 88/88, WLAN 0 Heap 2/0 |
| R22 next-asset column | `**ABSENT at snapshot, NO-FLASH until present + live sha/size verified**` | present, 1564672 B, sha256 `7518706f…1868bb`; **flash-gated-on-B1-photo** only (SPLITSPEC first revert: R08, V-R08only) |
| R22 gate column | `gate FAIL this snapshot: no ASSETS size/sha for ABSENT img; when present: …` | ⚠ oversize-flag `out/Mu-a71-boot-r08rev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) |
| R22 next-photo column | "only after that img exists and is flashed" | "only after that img is flashed on B1" |
| §2 asset-gate row `out/Mu-a71-boot-r08rev.img` | `ABSENT \| ABSENT … \| gate FAIL — NO-FLASH until img present + sha/size verified` | 1564672 \| `7518706f…1868bb` \| ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo; pit gate still required |
| NF4 condition | `(R22: …r08rev.img ABSENT snapshot; …)` | any img whose live sha/size ≠ ASSETS/protocol/R08FD2 table; r08rev present per §2 but still B1-photo + pit gated (action column unchanged) |
| §5 harness bullet | `R08-first + r08rev ABSENT` | `R08-first + r08rev present 7518706f… (2026-12-12 delta; legacy ABSENT tokens superseded)` |

Other rows untouched: R01–R21, R23, R24, AM1–AM8 (inspected; no r08rev
ABSENT claim — AM1's B1 mention is generic), NF1–NF3, NF5, NF6, §2
oversize paragraph (verbatim ASSETS list; r08rev not in ASSETS).
Decision/ambiguity/NO-FLASH row counts unchanged (24/8/6).

## Harness / seed / logs

- `scripts/test-outcome.py` — run unchanged, **rc1 FAIL as expected on
  edited tokens** (`logs/phase-r08delta-test-outcome.log`): exactly 2
  fails, both legacy ABSENT tokens —
  `r08rev.img\` — **ABSENT` and
  `R08FD2-AUDIT.md\` (sibling) | **ABSENT**`. All other checks pass
  (counts 24/8/6 intact). Harness NOT edited per lane caps; its ABSENT
  pins are superseded by the delta above.
- `scripts/test-r08delta.py` (new, stdlib only): live img sha256+size
  asserts vs R08FD2 record; OUTCOME token asserts (`7518706f` prefix,
  R22 `flash-gated-on-B1-photo` wording, R22 oversize-flag style
  `1564672 B (>1533952 B, fit NOT claimed)`, dated delta note present,
  stale ABSENT claims absent, R22 row single + no ABSENT/NO-FLASH-until).
  - Normal: PASS rc0 (`logs/phase-r08delta-harness.log`).
  - Seed `--seed`: flips sha prefix `7518706f→0518706f` in tmp audit
    copy `tmp/phase-r08delta/seed-OUTCOME-AUDIT.md` → FAIL rc1 as
    required, 2 checks failed (`logs/phase-r08delta-seed.log`);
    production audit untouched.
  - Post-cleanup rerun: PASS rc0 (`logs/phase-r08delta-harness-postclean.log`).

## Cleanup

Scratch `tmp/phase-r08delta/` removed, verified absent
(`logs/phase-r08delta-cleanup.log`: `SCRATCH_ABSENT_OK`), still absent
after post-cleanup harness rerun. No other paths written besides
`OUTCOME-AUDIT.md` (edited), this audit, `scripts/test-r08delta.py`,
and `logs/phase-r08delta-*.log`.

Deliverables only: `OUTCOME-AUDIT.md`, `R08DELTA-AUDIT.md`,
`scripts/test-r08delta.py`, `logs/phase-r08delta-*.log`.
