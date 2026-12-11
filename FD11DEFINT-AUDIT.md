# FD11DEFINT audit — fd11-defaults.patch applied to live windows11 script

Lane FD11DEFINT. Host-only `bash -n` + gate simulation, NO FD build,
NO git ops. Only project script edited: `scripts/fd-build-windows11.sh`.
Scratch only `tmp/phase-fd11defint/` (deleted at end).
Sources: `SCRIPTDIFF-AUDIT.md`, `patches/fd11-defaults.patch`,
`HEAP2INT-AUDIT.md`.

## 1. Apply

| Item | Value |
|---|---|
| Pre-check live sha256 | `d983760fdbe5ea17378032274ae801338f85d8946ddd2670602aef9d89525629` == SCRIPTDIFF audit `d983760f…25629` (proceed) |
| Backup | `tmp/phase-fd11defint/fd-build-windows11.sh.bak` (scratch, deleted at cleanup) |
| `patch --batch -p1 -i patches/fd11-defaults.patch` | **rc0**, `logs/phase-fd11defint-verify.log`, no `.orig`/`.rej` |
| Post sha256 | `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` |
| Lines | 308 → 314 (+6 net) |
| `bash -n scripts/fd-build-windows11.sh` | **rc0** |

## 2. Token diff vs backup (defaults/doc only)

103-line unified diff (`logs/phase-fd11defint-verify.log`).
Non-comment changed lines: exactly 4 removed / 4 added —

1. `MERGED6_DSL=` default `acpi/merged6/a71-merged6.dsl` →
   `acpi/merged8/a71-merged8.dsl` (L99 patched; only functional default change)
2. heap2-gate `fail` message wording (L110)
3. DSDT existence `fail` message: lists `default acpi/merged8/a71-merged8.dsl
   (set MERGED6_DSDT=… to force merged6)` (L126)
4. slot WARN wording (L231)

All other +/- lines are `#` comments: header delta (L12), DSDT-source +
heap2 header (L28–36 area), resolution comment (L93–98 area), gate comment
(L105–108), slot 9c comment (L223–227), iasl comment (L259–260 area).
Gate `if` line (L109), slot apply (L229), stack order, vendor cp,
`iasl -vw 6035` (L263), output `windows11.fd` untouched (context only).

## 3. Gate simulation (verbatim-extracted, host-only)

Method (HEAP2INT/SCRIPTDIFF precedent): `fail()` def, `MERGED6_DSL=` line,
3-line heap2 gate block, `[ -f "$MERGED6_DSL" ]` existence line extracted
verbatim from patched live script into tmp mini-scripts
(`ROOT`/`PATCH_HEAP2` pointed at real tree); no live/full script run,
no FD build. Results (`logs/phase-fd11defint-gatesim.log`,
`logs/phase-fd11defint-harness.log`):

| Case | Setup | Result |
|---|---|---|
| (a) no `MERGED8_DSDT` env (also no MERGED7/6) | default resolution + existence check | **rc0** `GATE-PASSED MERGED6_DSL=…/acpi/merged8/a71-merged8.dsl` (file exists, sha `4109e684…`) |
| (b) `MERGED8_DSDT=/nonexistent` | same mini-script | **rc1** `BLOCKED: MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT missing: /nonexistent (… default acpi/merged8/a71-merged8.dsl …)` fail-clean listing path |
| (c) heap2 present (`patches/memmap-heap2-fix.patch`, sha `490c5228…`), no `FD11_ALLOW_NO_HEAP2` | gate block | **rc0** gate passes, no override needed |

Extras in harness sim: absent heap2/no override rc1 BLOCKED;
absent heap2 `FD11_ALLOW_NO_HEAP2=1` rc0 (backward-compat retained);
`MERGED6_DSDT=…/merged6` force rc0 merged6.

Canonical future invocation now needs no manual vars for these two:
`bash scripts/fd-build-windows11.sh` (config-sourced vars only).

## 4. Harness

`scripts/test-fd11defint.py` (stdlib): live token checks, patch-file
non-comment-removal guard (==4, gate/slot lines not removed),
`bash -n`, gate sims (a)/(b)/(c)+extras above.

| Run | Result |
|---|---|
| harness | **PASS rc0** (`logs/phase-fd11defint-harness.log`) |
| `--seed` (merged8 default line removed from tmp copy) | **FAIL rc1**, exactly 1 assert (`logs/phase-fd11defint-seed.log`) |
| post-cleanup harness | **PASS rc0** (`logs/phase-fd11defint-harness-postclean.log`) |
| post-cleanup seed | **FAIL rc1** same 1 assert (`logs/phase-fd11defint-seed-postclean.log`) |

## Deliverables / cleanup

- `scripts/fd-build-windows11.sh` (patched live, sha §1) — only script edited
- `FD11DEFINT-AUDIT.md` (this file), `scripts/test-fd11defint.py`
- `logs/phase-fd11defint-*.log` (verify, gatesim, harness, seed,
  harness-postclean, seed-postclean, cleanup)
- Scratch `tmp/phase-fd11defint/` deleted at lane end (verified in cleanup
  log); harness post-cleanup re-runs recreate only their own workdir
  transiently and remove it.
