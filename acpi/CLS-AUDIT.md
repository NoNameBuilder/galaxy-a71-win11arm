# GPU0 `_CLS` len-4 audit + proposed patch — Galaxy A71

Lane AF. Host-only. `acpi/a71-perfect.dsl` **not edited** (line 714 still
len-4 after this lane); proposed patch only, merge/FD agents apply.
Harness: `scripts/test-cls-fix.py` (stdlib, `patch`+`iasl` subprocess),
32/32 PASS, exit 0. Log: `logs/phase-cls-test.log`. Scratch
`tmp/phase-cls/` removed by harness; nothing left there.

## 1. `_CLS` inventory (all occurrences, three files)

Definition = `Name (_CLS, ...)` outside comments. Raw token count includes
comment mentions. Enclosure proven by brace-span containment in harness
(`inv-*-inside-*` checks, comment-blanked text).

| File | Line | Device / scope | Form | Raw `_CLS` tokens |
|---|---|---|---|---|
| `acpi/a71-perfect.dsl` | 714 | `\_SB.GPU0` (`Device (GPU0)` :709–720) | `Package (0x04) { 0x01, 0x03, 0x00, 0x00 }` — 4 ints | 1 |
| `acpi/a71.dsl` | 410 | `\_SB.GPU0` (`Device (GPU0)` :405–416) | `Package (0x04) { 0x01, 0x03, 0x00, 0x00 }` — 4 ints | 1 |
| `acpi/merged/a71-merged.dsl` | 1738 | `Scope (\_SB.GPU0)` :1736–1739 | `Package (0x03) { 0x01, 0x03, 0x00 }` — 3 ints | 4 (def :1738 + comments :5, :727, :1733) |

Merged candidate context: len-4 line removed inside `Device (GPU0)`
(comment :727–729), len-3 supplied by the trailing `Scope` block (:1736).
Same end value, different placement.

Related fragment (read-only, not in the three-file inventory):
`acpi/extra-gpu.dsl:23`, inside `Scope (\_SB.GPU0)` :21–24 —
`Package (0x03) { 0x01, 0x03, 0x00 }`, byte-identical value to the patch's
replacement line (harness `inv-extra-gpu-identical-len3-scope`).

**Only GPU0:** exactly one definition per file, each inside GPU0's
`Device`/`Scope` span. No other device defines `_CLS` in any of the three.

## 2. Evidence recap (measured-correct form)

- `acpi/GPU-AUDIT.md:23` — a71 `Package(0x04){1,3,0,0}` → iasl Remark 2106
  "length is 4, only 3 required" (measured, `logs/phase-gpu-baseline-iasl.log`).
- `acpi/GPU-AUDIT.md:42–56` — `Package(0x03){0x01,0x03,0x00}` in temp copy:
  2106 gone, remarks 19→18 on `a71.dsl`. Sister integer form
  `0x0003000000000000` → iasl **Error 6105** "Package required" (decompiler
  rendering, not ASL; not copied). `Scope`-append over existing len-4 →
  iasl **Error 6074** "Name already exists" (hence apply-by-replacement).
  Values = first three elements of len-4 form; only trailing `0x00` dropped.
- `acpi/extra-gpu.dsl:6–13,21–24` — same replacement form + same measurement.
- `ACPI-CHECK.md` v3 (§5d, :254–260 method; :268–273 verdicts; :281–284
  delta) — validator PASSes only `Package` of exactly 3 ints (declared len
  3 or implicit); integer form FAILs. Both DSLs FAIL on len-4
  (`a71.dsl:410`, `a71-perfect.dsl:714`); on perfect this sole FAIL flips
  v3 exit 0→1. `logs/phase-check3-post-perfect.log:49`:
  `FAIL cls-format _SB.GPU0 line714 ... declared=0x04 elements=4`.

Patch values use the GPU-AUDIT measured form exactly:
`Package (0x03) { 0x01, 0x03, 0x00 }`. No value discrepancy between audit
and patch.

## 3. Proposed patch

`patches/a71-dsl-cls-fix.patch` — one hunk, one line, nothing else:

```diff
--- a/acpi/a71-perfect.dsl
+++ b/acpi/a71-perfect.dsl
@@ -711,7 +711,7 @@
             Name (_HID, "QCOM143A")
             Alias (\_SB.PSUB, _SUB)
             Name (_UID, Zero)
-            Name (_CLS, Package (0x04) { 0x01, 0x03, 0x00, 0x00 })
+            Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })
             Name (_HRV, 0x7C)
             Device (MON0)
             {
```

Targets `a71-perfect.dsl` only (per brief). `a71.dsl:410` keeps len-4;
validator on `a71.dsl` still FAILs `cls-format` (and exits 1 on iasl 3141
anyway) — out of scope here.

## 4. Verification (`scripts/test-cls-fix.py`, 32/32 PASS)

Temp copies only, under `tmp/phase-cls/harness/` (removed on exit):

| Check | Base (unpatched perfect) | Patched |
|---|---|---|
| iasl | 0 errors, 0 warnings, 57 remarks, 2106 present | 0 errors, 0 warnings, **56 remarks, 2106 gone** |
| `check-acpi.py` v3 | exit 1, `SUMMARY pass=28 fail=1 warn=14`, `FAIL cls-format ... elements=4` | **exit 0**, `SUMMARY pass=29 fail=0 warn=14`, `PASS cls-format ... declared=0x03 elements=3 ints=True {0x01, 0x03, 0x00}` |

- No v3 regressions: (status,check) verdict-counter diff vs unpatched run
  is exactly `{+PASS cls-format, −FAIL cls-format}`; warn count unchanged
  (iasl WARN line text drops 57→56 remarks, status/check unchanged).
- `_CLS` count unchanged: 1 definition before and after.
- Seed control: len reverted to 4 in temp copy → `FAIL cls-format`
  (elements=4), checker exit 1, summary 28/1/14. Harness fails loudly if
  the len-3 assertion ever stops being load-bearing.

## 5. Merge order vs AC GPU0-CRS patch

AC patch **present at lane start**: `patches/a71-dsl-gpu0-crs.patch`
(`@@ -717,6 +717,31 @@`, inserts GPU0 `_CRS`/`_DOD` after the `MON0` close).

- Hunks: CLS `@@ -711,7 +711,7 @@` changes line 714 only; AC inserts new
  lines after old line ~720. Changed lines disjoint; they share only
  context line 717 (`{` of `MON0`) — no changed-line overlap, no conflict.
- **Recommended order: CLS first, then GPU0-CRS** (tested exactly so):
  both `patch -p1` rc=0, no `.rej`/`.orig`; combined iasl 0 errors /
  0 warnings / 58 remarks; checker exit 0, `SUMMARY pass=31 fail=0 warn=14`,
  `PASS cls-format` retained (AC adds its own +2 PASS: `addr-dts` MON0
  `0x0AE00000`, `irq-trigger _SB.GPU0` 1/1).
- Stale-checker note for merge agent: `scripts/test-gpu0-crs.py:429–430`
  asserts its AC-patched copy "leaves `_CLS` Package(0x04)" (extra-gpu owned
  it then). After CLS patch that assertion is superseded by design —
  expect it to FAIL on a combined tree; update or ignore it, do not revert
  the CLS fix to satisfy it.

## 6. extra-gpu dedupe instruction (for merge agent)

After `a71-dsl-cls-fix.patch` is applied to perfect, GPU0 `_CLS` is
already len-3 inline at `a71-perfect.dsl:714`. The fragment's Scope block
is then redundant — **drop exactly `acpi/extra-gpu.dsl` lines 21–24**:

```
// DROP (lines 21-24):
Scope (\_SB.GPU0)
{
    Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })
}
```

Keeping/appending it redefines `\_SB.GPU0._CLS` with the identical value →
iasl **Error 6074** (measured append-alone, GPU-AUDIT.md:50–53). Dropping
loses nothing (same bytes). Also drop or rewrite the now-stale explanatory
comment at `extra-gpu.dsl:6–13` (comment-only, no compile effect; it
describes replacement of the old len-4 line, which the patch now owns).

Separate, pre-existing: the `MMU1` Scope at `extra-gpu.dsl:34–61` is
already in perfect (merged candidate dropped it for the same duplicate
reason, `a71-merged.dsl:1733–1734`); a perfect-based merge must not
re-append it either. That dedupe is not this lane's change.

Alternative accepted end state (already in merged candidate): len-4
removed + trailing `Scope (\_SB.GPU0)` len-3 (`a71-merged.dsl:727–729,1736–1739`).
Pick **one** path — perfect+CLS-patch (inline len-3, drop extra-gpu Scope)
or existing merged — never both (CLS patch will not apply to merged:
no len-4 line remains there).

## Files

- `patches/a71-dsl-cls-fix.patch` (new, proposed)
- `scripts/test-cls-fix.py` (new harness, 32/32 PASS)
- `acpi/CLS-AUDIT.md` (this file)
- `logs/phase-cls-test.log` (harness run)
- Edited by this lane: **none** of `a71-perfect.dsl`, `a71.dsl`,
  `merged/a71-merged.dsl`, `extra-gpu.dsl`.
