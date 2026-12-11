# SHAFIX21 audit — test-push51.py stale-token fix (host-only, 1 pick, pool exhausted)

Lane SHAFIX21 (light). Host-only harness edits, ONLY the 1 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix21/`, deleted at end, verified absent
(`logs/phase-shafix21-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX19
(`test-push46.py`/`test-push47.py`) and SHAFIX20 sibling snapshot
(`test-push48.py`/`test-push49.py` reserved/done — excluded regardless).
Fixed set through push49 untouched. Candidates checked: 4, window
exhausted before max-8 (`test-push50.py`…`test-push53.py` — only those
numbered harnesses exist, no `test-push54.py`; 50 PASS rc0 now,
51 stale FAIL rc1, 52 PASS rc0, 53 PASS rc0; no env/fixture skips;
`logs/phase-shafix21-candidates.log`). Re-confirms SHAFIX18 snapshot
(push50 PASS-now) — push51 was PASS-now at the SHAFIX18 snapshot but
stale by SHAFIX19/20 and still stale here.
Only 1 stale FAIL in window (<2 requested): fixed that 1, no second pick.
Pool-written estimate (honest): numbered push-series from push50 onward
is exhausted at HEAD below — remaining stale pool in that series = 0
(3 PASS-now, 1 fixed); non-push HARNSWEEP stale pool not re-checked in
this lane, no estimate claimed for it.
HEAD start=`99327f32d3b22ee8fb933e1d7406d0814140bbd0` (PUSH53
`99327f32…`-era already landed at start), end=`3efd81bdaa6a535caa9ba4949799ca22d7145b7e`
(sibling landed after post-cleanup; post-move runs PASS, see below)
(`logs/phase-shafix21-head-{start,end}.log`).
Ground truth (HEAD blob `7b45ef9c…`, same SHAFIX10 pattern): worktree +
`git show HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blob (push51 `132016bf…`) stage-drivers `7b45ef9c…db39` (= HEAD,
PASS pre-fix HEAD+COMMIT — no HEAD/COMMIT split needed), check-acpi
`1a70f677…7ad48`, fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix);
`PHONE-READY.md` in HEAD tree=True, in COMMIT tree=False
(`logs/phase-shafix21-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1, 1 fail)

`logs/phase-shafix21-repro-test-push51.log`:
```
FAIL excluded-absent-tree bad=['PHONE-READY.md']
OVERALL FAIL (1 fail)
```

## Fix (minimal, SHAFIX10 pattern)

`excluded-absent-tree`: `tree = head_tree` → `tree = commit_tree`
(+2-line comment): exclusions held at push time; HEAD tree
legitimately carries later-pushed lane files (PHONE-READY.md landed
after push51). Seed still injects into checked tree. Stage
`STAGE_DRIVERS_SHA` (`7b45ef9c…`) already correct for both HEAD and
COMMIT blobs (see Ground truth), so no HEAD-blob pin split needed.

Untouched: COMMIT/PARENT, stage/check-acpi/fd11 HEAD+COMMIT sha checks,
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120s)

| Run | push51 | Logs |
|---|---|---|
| default post-fix | PASS rc0 | `logs/phase-shafix21-harness-push51.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | `logs/phase-shafix21-seed-push51.log` |
| default post-cleanup | PASS rc0 | `…-harness-push51-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | `…-seed-push51-postclean.log` |
| default post-move (HEAD `3efd81bd…`) | PASS rc0 | `…-harness-push51-postmove.log` |
| seed post-move | FAIL rc1 expected | `…-seed-push51-postmove.log` |

Seed detail all runs: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix21/` deleted, verified absent; no
  `tmp/phase-push51/` created (`logs/phase-shafix21-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push51.py` (only pick; no second
  stale in exhausted window), this audit, `logs/phase-shafix21-*.log`
  (head-start/end, groundtruth, candidates, repro ×4 candidates 50–53,
  harness ×1, seed ×1, postclean harness/seed ×2, postmove harness/seed ×2,
  cleanup).
