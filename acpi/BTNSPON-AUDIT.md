# BTNSPON audit — PON-Win BTNS fragment integrated into perfect3 (PROPOSED patch, not applied)

Patch: `patches/btns-pon-complete.patch` vs `acpi/perfect3/a71-perfect3.dsl`
(BTNS only; perfect3/merged3 untouched, merged3 read-only snapshot).
Supersedes `patches/a71-dsl-btns-complete.patch` for BTNS: merged4 applies
BP INSTEAD of the btns patch, never both (patch header + §4 order verdict).
Proof: `scripts/test-btnspon.py` → `logs/phase-btnspon-harness.log`
(**PASS**, iasl patched 0 errors) and `logs/phase-btnspon-seed.log`
(**FAIL** exit 1: pins 0/1 swapped in temp patched copy).

## 1. Fragment extraction (`acpi/extra-pon-win.dsl`, parsed live by harness)

`Scope (\_SB.BTNS)` replacement `_CRS` + `_DSD`, no new Device/`_HID`:

| _CRS index | Key | Pin list | Trigger | Polarity | Sharing | Bias | Controller |
|---|---|---|---|---|---|---|---|
| 0 | Power (emulated PON KPDPWR) | `0x0000` | Edge | ActiveBoth | ExclusiveAndWake | PullDown | `\_SB.PM01` |
| 1 | Vol+ (PM6150L GPIO2) | `0x0002` | Edge | ActiveLow | ExclusiveAndWake | **PullDown** | `\_SB.PM01` |
| 2 | Vol− (emulated PON RESIN) | `0x0001` | Edge | ActiveBoth | Exclusive | PullDown | `\_SB.PM01` |

All three: `0x0000` io-sharing arg, `ResourceConsumer`, empty
producer/consumer flags. Sister-verbatim for pins 0/1 (surya `_CRS[0]/[2]`
PM01 ExclusiveAndWake/Exclusive PullDown; PON-WIN-AUDIT §2, 15/15 corpus
PM01 `_DSM1={power,vol−}`, {0,1} on the 7150 class). Pin order [0,2,1],
interrupts [0,1,2].

`_DSD` (buttons UUID `fa6bd625-9ce8-470d-a2c7-b3ca36c4282e`, Package 0x02 →
Package 0x04, four `Package(0x05)` entries):

| Entry | Package | Meaning |
|---|---|---|
| Collection | `{Zero, One, Zero, One, 0x0D}` | Generic Desktop/Portable collection |
| Control int 0 | `{One, Zero, One, One, 0x81}` | Power (System Power Down) |
| Control int 1 | `{One, One, One, 0x0C, 0xE9}` | Vol+ (Consumer Volume Increment) |
| Control int 2 | `{One, 0x02, One, 0x0C, 0xEA}` | Vol− (Consumer Volume Decrement) |

perfect3 baseline being replaced: single GpioInt
`(Edge, ActiveLow, ExclusiveAndWake, PullDown, \_SB.PM01){2}`, `_DSD`
Package 0x01 with one `{Zero, Zero, One, 0x0C, 0xE9}` entry, under the old
"volume-down is PON resin: omitted" comment.

## 2. Pin2 cross-check vs DT truth (BTNS-AUDIT)

DT truth: PM6150L GPIO2, `GPIO_ACTIVE_LOW`, wakeup-source, pinctrl
`vol_up_n` pins=gpio2 **bias-pull-up** (mainline `sm7150-samsung-a71.dts`
gpio-keys vol-up + `vol_up_n` state; r07 `key_vol_up_default` likewise) —
harness re-parses both live (`dt-pin2` PASS).

| Pin2 field | Fragment | DT truth | Verdict |
|---|---|---|---|
| Pin/controller | PM01 pin `0x0002` | PM6150L GPIO2 | agree |
| Trigger | Edge | (gpio-keys; existing perfect3 Edge kept) | agree (retained) |
| Polarity | ActiveLow | `GPIO_ACTIVE_LOW` | agree |
| Sharing | ExclusiveAndWake | `wakeup-source` | agree |
| Bias | **PullDown** | **bias-pull-up** | **DEVIATION** |

Integrated patch uses DT truth for pin2 bias: **PullUp** (the btns patch's
one-word correction, preserved). Harness `fragment-deviation` +
`frag-vs-integrated` assert integrated == fragment on every field except
this single bias word. Sister vol+ encoding `0x0209/0x020F` vs A71 `2`
remains unresolved and is not copied (`0x0002` kept).

Pins 0/1 vs DT: PON `pwrkey`/`resin` SPMI irqs `<0 0x8 0/1 EDGE_BOTH>`
match Edge/ActiveBoth. Their physical PON-pin bias-pull-up property does
not transfer to the emulated PM01 GpioInt bias word: sisters wire both
emulated pins PullDown and PM01 `_DSM` fn1 lists ActiveBoth-high pins
{0,1} (PON-WIN-AUDIT §2). Integrated keeps fragment/sister PullDown for
pins 0/1 — only pin2 is DT-corrected, per task scope.

## 3. Integrated patch (`patches/btns-pon-complete.patch`)

Diff vs `acpi/perfect3/a71-perfect3.dsl`, BTNS comment + `_CRS` + `_DSD`
only (32 changed lines, all BTNS vocabulary; text outside the BTNS
comment+Device byte-identical — harness `non-btns-unchanged`):

- Comment: old NEGATIVE-PON ("omitted") replaced with the integrated
  3-pin description + supersede note + caveat pointer.
- `_CRS`: three GpioInts, pins [0,2,1], specs exactly §1 with pin2
  bias PullUp.
- `_DSD`: Package 0x04 entries exactly §1 (indexes [0,1,2]).
- No other BTNS change: `_HID ACPI0011`, `Alias(_SUB)`, `_UID` unchanged;
  no `_AEI`/`_Lxx` added (§7); PM01/PEP0 untouched (perfect3 PM01
  `_DSM1 {0,1}` already declares pins 0/1).

## 4. Conflict surface vs btns-complete patch + BN merged3

`a71-dsl-btns-complete.patch` (vs old `acpi/a71-perfect.dsl`): hunk 1
replaces the BTNS comment with the NEGATIVE-PON block, hunk 2 flips the
single pin2 `PullDown`→`PullUp`. BP replaces that same comment and that
same GpioInt line (and the whole `_DSD`). The BTNS region is
byte-identical in perfect/perfect2/perfect3, and BN's merged3 lane
applied btns-complete to a perfect3 temp copy via an
`acpi/a71-perfect.dsl` shim (`logs/phase-merge3-patches.log`, offsets
+31) — so both patches target the same logical lines under different
path names. Harness sequential tests use that same shim method on the
same logical content:

| Order | Verdict (harness) |
|---|---|
| btns-complete alone on perfect3 shim | rc=0, 2 hunks succeed (offset +25): single pin2 PullUp, `_DSD=[[0,0,1,0x0C,0xE9]]` — exactly merged3's BTNS |
| bp-then-btns (`BP → btns`) | **rc=1, 2/2 hunks FAILED**, `.rej` saved |
| btns-then-bp (`btns → BP`) | **rc=1, 2/2 hunks FAILED**, `.rej` saved |

Documented order verdict: **both orders fail** — there is no valid
sequential apply; merged4 must apply BP INSTEAD of btns-complete
(applying both, e.g. forced/manual double-apply, would pit the
NEGATIVE-PON comment of btns against BP's POSITIVE comment and leave
`_DSD` single-vs-3-pin state ambiguous). BP already contains btns'
sole functional effect (pin2 PullUp), so dropping btns loses nothing.

BN merge3 lane (concurrent; snapshot only, not edited): at read time
`acpi/merged3/a71-merged3.dsl` existed (sha256
`0741819104512e9daf6be7a64b0452376f1c23017869ec2fff5a233b82072be9`,
99533 B) with BTNS = btns-patch form: NEGATIVE comment, single pin2
PullUp `{2}`, single-entry `_DSD`. **merged3 therefore lacks pins 0/1**
(power/vol− still absent) — expected, and superseded by merged4+BP.

## 5. merged4 recipe delta vs merged3

1. Base = `acpi/perfect3` (as merged3), fragments/patches as the merged3
   recipe — except:
2. **Apply `patches/btns-pon-complete.patch`; DROP
   `patches/a71-dsl-btns-complete.patch`** (no btns shim step).
3. **Remove `acpi/extra-pon-win.dsl` from the fragment insertion list** —
   integrated by BP; inserting the Scope fragment verbatim would
   duplicate BTNS `_CRS`/`_DSD`.
4. Everything else unchanged. Full merged4 compile is the merge lane's
   job; this lane proved perfect3+BP alone (iasl 0/0, duplicate-scan
   BTNS once) only.

## 6. Caveat (restated from PON-WIN-AUDIT)

No Qualcomm text names pin0=KPDPWR on 7150 (`qcpmicgpio7150.sys` closed,
no PON strings; INF carries no pin registry). The mapping rests on
(a) surya identical-platform correlation (same PM01 HID `QCOM1430`,
same `_DSM1 {0,1}`, same DT PON wiring, shipped Silicium AML),
(b) the 15/15 corpus `_DSM1` = {power, vol−} pattern, (c) Microsoft
GPIO `_DSM` fn1 semantics, (d) Fold3's explicit KPDPWR/RESIN annotation
for the sibling 8350 family (pins 7/6). If the 7150 stepping's driver
table differed, pins 0/1 would be INERT — a dead entry, no DT-invented
hardware claimed (no PM6150L GPIO0/1 existence asserted). Nearest
hardware test is the final arbiter.

## 7. PEP0 INTR / `_AEI` interaction

No BTNS `_AEI`/`_Exx`/`_Lxx` is added (harness `no-aei`): neither sister
has any on BTNS (their only `_AEI` is GIO0 GPU wake; PEP0-INTR-AUDIT
§_AEI). Wake shape is the GpioInt sharing word: pin0 power and pin2 vol+
are `ExclusiveAndWake`, pin1 vol− `Exclusive` only — same sister shape;
delivery is `HidInterrupt.sys` consuming PM01 GpioInts, not an ASL
handler. PEP0 `INTR` is not on this path (INTR references no PM01/BTNS,
sends no Notify; `INTR=0` cannot kill a path it is not on —
PEP0-INTR-AUDIT verdict table), so BP changes nothing for INTR.
Distinct caveat: system-level wake/resume arming through PEP/LPS0
remains the PEP0 lane's unevidenced area; BP claims button *input*
delivery via emulated pins, not proven sleep-wake.

## 8. Harness

`python3 scripts/test-btnspon.py` (stdlib; scratch
`tmp/phase-btnspon/`, auto-removed): perfect3 baseline + fragment specs
parsed live; DT pin2 parse (WARN-skip if DT tree absent); BP
temp-apply at its proper perfect3 path + iasl (base (0,0,58) →
patched (0,0,58) errors/warnings/remarks); pins [0,2,1] exact specs,
pin2 PullUp present, `_DSD` indexes [0,1,2], duplicate-scan (BTNS once,
`_CRS`/`_DSD`/`_HID` once, GpioInt=3), non-BTNS byte-identical,
patch-scope; btns-alone shim + both sequential orders (§4);
`--seed` swaps pins 0↔1 in the temp copy → `pins`/`integrated-specs`/
`frag-vs-integrated` FAIL, exit 1 (`logs/phase-btnspon-seed.log`).
perfect3/merged3/extras never edited (temp copies only).
