# SHAFIX71-AUDIT — scripts/test-status110.py HEALTH138 FAIL-STATE already resolved, no edit

Lane SHAFIX71. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU ever, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix71/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-status110.py`,
`STATUS110-AUDIT.md` untouched — STOP-as-fix, race proven below).
Logs: `logs/phase-shafix71-*.log`.
Deliverables: `SHAFIX71-AUDIT.md`, `scripts/test-shafix71.py`,
`logs/phase-shafix71-*.log`.

HEAD: HEALTH138 HEAD `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` stable
throughout that lane; HEAD current this lane likewise
`5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` prerun→runs→poll (no move).
STATUS110 snapshot HEAD was `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`,
parent `7239865004e928306c729bdf495ce47e1eb37e12`; HEAD since moved to
`5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` by PUSH202-class landing
before HEALTH138 start (HEALTH138-AUDIT.md HEAD section). Subject
harness asserts audit tokens only at its check (`scripts/test-status110.py:59-60`),
no live HEAD assert.

## Verdict

`scripts/test-status110.py`: TRANSIENT-RACE / HEAD-move, no edit (SHAFIX53-70 pattern).
HEALTH138 ran against a pre-final STATUS110 audit tail; final audit
landed ~1.2 s after the HEALTH138 test log (mtime_ns below) and the
STATUS110 lane post-cleanup PASS rc0 followed. Reruns rc0 twice now on
settled files at current HEAD. Bug NOT proven, no edit. Settled audits
never edited.

## HEALTH138 claim (verbatim)

`scripts/test-status110.py` rc1 (`logs/phase-health138-test-status110.log`):

`FAIL audit token missing: '329b31ec'`
`FAIL audit token missing: '329b31e'`
`FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'`
`RESULT FAIL (3 fails)`

Traceback count 0 there. HEALTH138 classification verbatim:
`FAIL-STATE: 1 — scripts/test-status110.py rc1, 3 fails verbatim`.

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-status110.py` | 1 | 0 | `logs/phase-shafix71-status110-run1.log` | `RESULT PASS` |
| `scripts/test-status110.py` | 2 | 0 | `logs/phase-shafix71-status110-run2.log` | `RESULT PASS` |

HEALTH138 verbatim fails do not reproduce: all three tokens present in
final audit now. Disk context in STATUS110 frozen snapshot unchanged:
start `8043339776`, end `8010776576` (margin tokens `601419776` /
`568856576`, within-lane `-32563200`).

## Diagnosis: pre-final audit tail (diag log)

Stable settled files (`logs/phase-shafix71-prerun.log`,
`logs/phase-shafix71-poll.log`, `logs/phase-shafix71-diag.log`;
sha/size/mtime identical prerun→poll→postrun, HEAD identical):

- `STATUS110-AUDIT.md` sha256
  `89046a11ab873c31014bb8c15f8d80d959d927994782cec2e2acf24c0bdc4b54`,
  size `45658 B`, mtime_ns `1797049318268323658`.
- `scripts/test-status110.py` sha256
  `0018e9bb5dd88723ceba61927c12ccc092cb485b14752a361e29bbdb192aaaef`,
  size `16430 B`, mtime_ns `1797049310028240786`.
- `logs/phase-health138-test-status110.log` sha256
  `e38be7d3e4309fc477899a48957830aa734726299f94213cf7d5b3ea18c85830`,
  size `1134 B`, mtime_ns `1797049317071311620`.

Timeline (mtime_ns `logs/phase-shafix71-diag.log`): script
`1797049310028240786`; HEALTH138 status110 log `1797049317071311620`;
final STATUS110 audit `1797049318268323658` (~1.2 s after HEALTH138
log); STATUS110 harness log `1797049320989351021`, seed log
`1797049321072351856`, post-cleanup PASS log `1797049324302384336`
(all after final audit). HEALTH138 itself recorded the in-flight edit:
`STATUS110-AUDIT.md` PRESENT 45563 B at prerun → PRESENT 45658 B at
end probe (HEALTH138-AUDIT.md:74-75,135). Current size `45658 B`
equals final.

Token logic quoted (`scripts/test-status110.py:38` expects
`"329b31ec","329b31e","329b31ec857478b29510eb0e336f76d547dc5f0b"`;
`scripts/test-status110.py:59-60`:
`for tok in AUDIT_TOKENS:` /
`if tok not in text: fails.append(f"audit token missing: {tok!r}")`).
Final audit contains them (`STATUS110-AUDIT.md:81` ancestor token
`329b31ec857478b29510eb0e336f76d547dc5f0b` (token `329b31ec`, short
token `329b31e`); diag counts: `329b31ec` 2, full SHA 1). No logic
fault: harness correctly reported tokens absent from the pre-final
tail it was run against. Removing/weakening tokens would falsely PASS
a stale snapshot claim; bug NOT proven, no edit.

## Seed + post-cleanup

- Seed: tmp copy in `tmp/phase-shafix71/seed-audit.md` with token
  `329b31ec` flipped to `329b31XX` (all occurrences) validated FAIL rc1
  (`logs/phase-shafix71-seed.log`); production audit untouched.
- Post-cleanup: scratch removed first, then
  `scripts/test-shafix71.py` PASS rc0 and `scripts/test-status110.py`
  PASS rc0 (`logs/phase-shafix71-postcleanup.log`, contains
  `SCRATCH_ABSENT_OK`).

Scratch `tmp/phase-shafix71/` removed and verified absent.
