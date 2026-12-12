# FUZZFIX30-AUDIT — minimal fixes for FUZZ30 violations in scripts/deploy-winpe-pe.py

Caps: PYTHON-ONLY stdlib, `nice -n 10`, per-case 2 s, fuzz wall
15.5 s post-fix (≤45 s), no emulation/QEMU, no builds. Scratch only
`tmp/phase-fuzzfix30/`, removed and verified absent at end. Real
`out/a71-winpe.img` never passed to deploy; read-only hash spot
unchanged `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`.
Findings detail: FUZZ30-AUDIT.md. Pre-fix: 188 cases, 32 violations
(5 roots). Post-fix rerun below: cases=188 violations=0.

## Shas

- Start deploy: `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`
- End deploy: `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b`
- make-gpt unchanged: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`

## Fixes (final line ranges, scripts/deploy-winpe-pe.py)

1. Entry-size floor 128 B (root 4; was `ent_size < ENT_PREFIX + 2`
   at old line 72). Lines 66–67 unpack rev/guid (were discarded);
   lines 72–74: `ent_size < ENT_PREFIX + 72` (56 B prefix + 72 B
   name = 128) refuses bad entry geometry rc1 before any read.
   Writer outputs are 128 B; es 256/512 still accept.
2. Usable ranges + entry ranges + overlaps (roots 2–3).
   `parse_entries` signature line 84 gains `first_usable`;
   lines 101–103 refuse `first < first_usable` (inverted and
   `last > last_usable` already refused); lines 106–110 refuse
   any overlapping non-empty entry pair (sorted ranges).
3. Header/usable/entry-area coherence in `load_gpt` (root 2).
   Lines 126–127: replace old `!= total-34 and > total-34` with
   `last_usable != total - 34` refuse; lines 128–129 refuse
   `first_usable > last_usable`; lines 134–137 refuse primary
   entry area with `ent_lba < 2` or ending after `first_usable`
   (covers ent_lba in usable/backup areas and num=129 overflow);
   lines 141–142 pass `first_usable` to `parse_entries`.
4. Backup mirror + area placement (root 1). Lines 149–154: backup
   must match primary in num/entry-size/entries-CRC (already) plus
   hsize, revision, disk GUID, first_usable and last_usable;
   lines 158–161 refuse backup entry area at/below `last_usable`
   or extending into the backup header sector (`total-1`).
5. Header-size-preserving execute (root 5). `parse_header` lines
   78–81 returns `rev`, `guid`, `raw_hdr` = first `hsize` bytes
   (was `raw92` truncated to 92 B); `build_header` lines 171–177
   recomputes CRC over the full preserved header; execute write
   line 313 uses `hdr["raw_hdr"]`. hsize 128/512 now execute rc0
   and reparse CRC-valid; hsize≤91 / >512 still refuse.

No other behavior changed: CRC validation, shrink boundary
(`need = 1638332 + 2048`), pe guard, dry-run default, `--execute`
bak-gpt gate, `--whole` refusal, and CLI rc contract untouched.

## Rerun (seed 20261242, same generator/oracle)

`logs/phase-fuzzfix30-run-post.log`:
`SUMMARY cases=188 violations=0 design_warns=0 wall=15.5s`,
`VERDICT NONE-FOUND`, rc0. Pre-fix log
`logs/phase-fuzzfix30-run-pre.log`: 188 cases / 32 violations /
17.0 s. Execute-accept spots reparse pe exact (seam:
pe=[1060898,2699229] 1638332 sectors, userdata shrunk to
[1058850,1060897]); execute-refuse spots rc1 with fingerprint
unchanged and no new .bak-gpt (including the former
prim-ent_lba=2699231 timeout path, now refused at parse).

## Baselines (verbatim, post-fix)

| Check | Result |
|---|---|
| `scripts/test-prod-rehearse2.py` | rc0, `VERDICT mode=PASS`, `CHECKS 38 FAILURES 0`, `REHEARSAL-PASS steps=6` (twice), `logs/phase-fuzzfix30-baseline-rehearse2.log` |
| `scripts/test-winpedeploy1.py` (WINPEDEPLOY1 a–e + extra) | rc0 `RESULT PASS: 0 failure(s), 37 checks`, `logs/phase-fuzzfix30-baseline-winpedeploy1.log` |
| real image hash spot | `out/a71-winpe.img` sha256 `b4147c3c…99e7` identical start/end (read-only) |

## Harness

`scripts/test-fuzzfix30.py`: corrupt-header-CRC `--execute` rc1 +
full sparse-aware logical sha unchanged + no .bak-gpt; valid seam
scratch `--execute` rc0 + independent reparse pe=[1060898,2699229]
1638332 sectors, userdata exact shrink, others/sentinels unchanged;
audit tokens live deploy sha / cases=188 / violations=0.
`--seed` flips the deploy-sha token in a scratch audit copy →
OVERALL FAIL rc1. Logs `logs/phase-fuzzfix30-harness.log`,
`logs/phase-fuzzfix30-seed.log`,
`logs/phase-fuzzfix30-harness-postclean.log`.
Scratch `tmp/phase-fuzzfix30/` removed by harness; verified absent.

Deliverables: FUZZ30-AUDIT.md, FUZZFIX30-AUDIT.md (this file),
scripts/test-fuzzfix30.py, logs/phase-fuzzfix30-*.log, fixed
scripts/deploy-winpe-pe.py (end sha above).
