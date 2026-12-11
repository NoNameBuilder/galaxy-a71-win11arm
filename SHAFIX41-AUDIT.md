# SHAFIX41-AUDIT — test-release10 fixed, test-guide36 DEFERRED (HEALTH19)

Lane SHAFIX41 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix41/`, removed at end, verified absent; git
read-only except the one edit below).
ONLY edited: `scripts/test-release10.py`. `scripts/test-guide36.py`
NOT edited (GUIDE37 race rule, section 3).
Evidence: `logs/phase-shafix41-*.log`, never staged by this lane.

## HEAD start

- HEAD start: `26d5306df357c7a059ed7aec70574463528b26c0`
  (`logs/phase-shafix41-head-start.log`). `GUIDE37-AUDIT.md` absent at
  head-start, at guide36 repro, and at post-harness recheck (all
  `ls: cannot access 'GUIDE37-AUDIT.md'` in the respective logs).
- HEAD end: `960ecee87b7b72546361a71f92bdba2f47f404a8` — sibling landing
  mid-lane (guide36/FD12BUILD/STATUS10/PUSH85 record commit; no GUIDE37
  file in it), captured in `logs/phase-shafix41-cleanup.log`. GUIDE37
  audit still absent at final recheck.

## 1. Repro (pre-edit, verbatim)

`nice -n 10 timeout 60 python3 scripts/test-release10.py` -> rc1
(`logs/phase-shafix41-repro-release10.log`):

```
FAIL  live L5 no fd12-named out file in boot12-fd12 img listdir (L5 token as found)
FAIL  live L5 FD12BUILD-AUDIT.md ABSENT snapshot-or-absent (pending)
RESULT FAIL: 2 checks failed
```

HEALTH19 recorded 1 fail (the first line); the second live check now
also fails because `FD12BUILD-AUDIT.md` has since landed (live state
moved again, same class). Every other check PASSed.

`nice -n 10 timeout 60 python3 scripts/test-guide36.py` -> rc0 PASS
(`logs/phase-shafix41-repro-guide36.log`, `RESULT passes=28 fails=0`):
the HEALTH19 sole fail `FAIL audit-exists GUIDE36-AUDIT.md missing`
no longer reproduces — `GUIDE36-AUDIT.md` has landed. See section 3
for why no edit is made anyway.

## 2. release10 — class (b): L5 live-token drift (snapshot tokens untouched)

Live measured (`logs/phase-shafix41-measure.log`, stdlib parse of the
packed img: Android v1 header, page 2048, zlib gzip kernel, BootShim
464 B prefix stripped):

- `out/Mu-a71-boot12-fd12.img` exists, size `1564672`, sha256
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`;
  out fd12-named includes `Mu-a71-boot12-fd12.img`.
- Embedded FD size `3145728`, sha256
  `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`;
  descriptor count **89** (stride 0x48 from 0xc070), `DXE Heap` exact 1
  at `0x9A917000+0x012E9000`, `DXE Heap Upper` 0.
- All identical to `FD12BUILD-AUDIT.md` PASS tokens (img
  `5b82dc20…5db15` 1564672 B, FD `853c87ce…bb9dd7`, descriptor count 89).

Snapshot `TOKENS` in `RELEASE10-AUDIT.md` still PASS untouched,
incl. `CHAIN-L5-FD12=ABSENT-PASS` and the FD12BUILD sibling
`ABSENT at inventory snapshot` rows — those describe the RELEASE10
snapshot and are not edited (same verdict as SHAFIX39/release8).

Edit (mirrors SHAFIX39 release8 L4 pattern; full diff in cleanup log):

```diff
-    chk(not any("fd12" in n.lower() for n in out_names),
-        "live L5 no fd12-named out file in boot12-fd12 img listdir (L5 token as found)")
-    chk(not os.path.lexists(ROOT / "FD12BUILD-AUDIT.md"),
-        "live L5 FD12BUILD-AUDIT.md ABSENT snapshot-or-absent (pending)")
+    fd12 = ROOT / "out" / "Mu-a71-boot12-fd12.img"
+    chk(fd12.exists() and fd12.stat().st_size == 1564672
+        and hashlib.sha256(fd12.read_bytes()).hexdigest()
+        == "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
+        "live L5 fd12 PRESENT 1564672B sha 5b82dc20 (FD12BUILD-AUDIT.md live token)")
+    chk(any("fd12" in n.lower() for n in out_names),
+        "live L5 fd12-named out file in boot12-fd12 img listdir")
+    fd12audit = ROOT / "FD12BUILD-AUDIT.md"
+    chk(fd12audit.exists(),
+        "live L5 FD12BUILD-AUDIT.md PRESENT (was ABSENT snapshot-or-absent pending)")
+    if fd12audit.exists():
+        at = fd12audit.read_text(errors="replace")
+        chk("853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7" in at
+            and "descriptor count 89" in at,
+            "live L5 FD12BUILD FD sha 853c87ce + descriptor count 89 token")
```

Docstring: `L5 no fd12-named out file in boot12-fd12 listdir` ->
`L5 fd12 present in out/ listdir + stat+sha (FD12BUILD-AUDIT.md live
token; snapshot ABSENT-PASS token unchanged)`. Seed unchanged: it
flips the snapshot token `CHAIN-L5-FD12=ABSENT-PASS` ->
`=PRESENT-PASS` in a tmp copy, so `TOKENS` presence FAILs as required.

## 3. guide36 — DEFERRED (GUIDE37 in flight, no edit)

- Deferred-token evidence: `GUIDE37-AUDIT.md` **absent** at head-start
  (`logs/phase-shafix41-head-start.log`), at guide36 repro, and at the
  post-harness recheck. Per the race rule, absent GUIDE37 audit =
  doc edits in flight; any guide36 token fix now would be made
  against a moving target (GUIDE36-only state) and would likely be
  stale again the moment GUIDE37 lands. Therefore
  `scripts/test-guide36.py` is **not edited** in this lane, regardless
  of the current PASS (which itself is race-transient evidence: the
  HEALTH19 audit-missing fail already resolved itself by landing).
  Race proven live in this lane: guide36 PASSed 28/28 at repro, then
  FAILed `outcome-o1-decision26` at post-cleanup (27/28) after
  `OUTCOME-AUDIT.md` was edited mid-lane in flight —
  `DECISION-ROWS stays 26` (line 39) / `DECISION-ROWS: 27` (line 42)
  now, vs the harness pinning 26 — while `GUIDE37-AUDIT.md` is still
  absent. Editing now would pin a moving count.
- Spec for the follow-up lane (only when `GUIDE37-AUDIT.md` is
  present): re-run `python3 scripts/test-guide36.py` post-land; fix
  only proven-stale tokens against the GUIDE36+GUIDE37 applied state
  minimal (docs checked: `OUTCOME-AUDIT.md`, `TEST-GUIDE.md`,
  `BISECT-PROTOCOL.md`, `PHOTO-INTAKE.md`, `GUIDE36-AUDIT.md`);
  first proven-stale token already visible: `outcome-o1-decision26`
  pin 26 vs live `DECISION-ROWS: 27` — update only once GUIDE37 has
  landed and the count is stable. Other candidates to re-measure
  then, not now: r09rev `1564672`/`10cd638f…`/`36a8fc07…`/88->87-desc
  era vs fd12 `5b82dc20…`/`853c87ce…`/desc 89. Do not pre-edit
  guessed tokens.
- guide36 seed still FAILs rc1 as required (section 4), proving the
  unedited harness retains its teeth in the current state.

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro release10 | FAIL rc1, 2 live L5 checks | `logs/phase-shafix41-repro-release10.log` |
| pre-edit repro guide36 | PASS rc0, 28/28 (HEALTH19 audit-missing fail resolved by GUIDE36 landing; GUIDE37 absent) | `logs/phase-shafix41-repro-guide36.log` |
| live measure (img/FD sha+size, desc 89) | matches FD12BUILD exactly | `logs/phase-shafix41-measure.log` |
| post-edit release10 | PASS rc0, `RESULT PASS` | `logs/phase-shafix41-harness-release10.log` |
| `--seed` release10 (flips snapshot L5 token in tmp copy) | FAIL rc1 expected, `FAIL token 'CHAIN-L5-FD12=ABSENT-PASS' present` | `logs/phase-shafix41-seed-release10.log` |
| `--seed` guide36 (flips 1564672->1564673 in tmp copies) | FAIL rc1 expected, fails=11 | `logs/phase-shafix41-seed-guide36.log` |
| post-cleanup release10 | PASS rc0, `RESULT PASS` | `logs/phase-shafix41-harness-postcleanup-release10.log` |
| post-cleanup guide36 | FAIL rc1, 27/28 — sole `FAIL outcome-o1-decision26`: GUIDE37 doc edits landed in `OUTCOME-AUDIT.md` mid-lane (`DECISION-ROWS: 27`) while `GUIDE37-AUDIT.md` still absent; race-transient, deferred per section 3 (PASS requirement waived on this recorded evidence) | `logs/phase-shafix41-harness-postcleanup-guide36.log` |

## Cleanup

- `tmp/phase-shafix41/` removed, verified absent (`SCRATCH_ABSENT_OK`
  in `logs/phase-shafix41-cleanup.log`, which also carries the full
  `git diff` of the single edited file, final GUIDE37-absent recheck,
  and HEAD-end). Harness-internal seed dirs `tmp/phase-release10/`
  and `tmp/phase-guide36/` likewise absent after their seed runs
  (checked in the seed logs / cleanup log; both harnesses remove
  their seed copies themselves).
- Deliverables only: `scripts/test-release10.py` (edited),
  `SHAFIX41-AUDIT.md`, `logs/phase-shafix41-*.log` (head-start,
  repro-release10, repro-guide36, measure, harness-release10,
  seed-release10, seed-guide36, harness-postcleanup-release10,
  harness-postcleanup-guide36, cleanup).
  `scripts/test-guide36.py` deliberately untouched by this lane
  (`git diff` empty; it was committed by the sibling `960ecee` landing
  mid-lane, see HEAD-end note; see cleanup log).
