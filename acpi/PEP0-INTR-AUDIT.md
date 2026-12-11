# PEP0-INTR-AUDIT — PEP0.INTR method + Notify graph (Galaxy A71 SM7150)

Deliverables: `patches/pep0-intr-complete.patch` (**NEGATIVE**,
proposed vs `acpi/extra-pep0.dsl`, not applied there),
`scripts/test-pep0-intr.py` (stdlib) →
`logs/phase-intr-harness.log` (**PASS 29/29**, iasl 0 errors) and
`logs/phase-intr-seed.log` (**FAIL exit 1**: seeded
`Notify (\_SB.NOSUCH, 0x80)` in temp copy). No DSL/fragment edited.
Sister clone: Silicium-ACPI
`d95abf48088db3ee186d9c218d924fdfecd0673d` in `tmp/phase-intr/`
during this lane, removed at end (harness falls back to traced
constants; `logs/phase-intr-harness-fallback.log`).

## Verdict first

**Patch is NEGATIVE: keep `INTR { Return (Zero) }`.** The sister
body is fully traced (below) and references zero ACPI names, so the
name-existence gate passes vacuously — but its constants are the
SM7125 peripheral map: against SM7150 DT the SMEM base is wrong
(sister `0x80900000` vs SM7150 `smem@0x86000000`) and two records
are absent, and the field layout is qcpep-driver-private (0 ASL
callers in both sisters). Copying would point qcpep at wrong
memory; adapting the traced records would invent the layout. Both
are fabrication. The patch therefore only replaces the TODO
comment with the traced NEGATIVE evidence; the code body is
byte-identical to the pristine stub.

**Notify targets missing in merged candidate: 0** (1 site:
`Notify (\_SB.AGR0, 0x80)`, AGR0 is `Device` merged:1004).
**INTR stub does not kill button input** (GPIO-driver path, no
`_Lxx` anywhere on sister BTNS either) **and is not in the thermal
`Notify(0x81)` chain at all** (only `PEP0.THTZ` sends `0x81`;
INTR sends nothing and references no TZ). Whether `Zero` degrades
qcpep's PEP-episode wake monitoring is unproven — consumer is
external-driver-private; a wrong-address copy is strictly worse.

## Dedupe state (perfect vs extra-pep0 vs merged)

| File | PEP0 shape | INTR |
|---|---|---|
| `acpi/a71-perfect.dsl:23` | `Device(PEP0)`: `_HID/_CID/_SUB/_CRS`(8 IRQs)`/GEPT/ROST` only | **none** (comment mention :20 only) |
| `acpi/perfect2/a71-perfect2.dsl:23` | same perfect device (+AGR0 :1014, no NPUR) | **none** |
| `acpi/extra-pep0.dsl:22,65` | `Scope(\_SB.PEP0)` completion over `a71.dsl` stub | stub `Return(Zero)` :65 |
| `acpi/merged/a71-merged.dsl:30,1429` | perfect `Device(PEP0)` **kept** + trimmed extra-pep0 `Scope(\_SB.PEP0)` (duplicates `_SUB/_CRS/GEPT/ROST` dropped at merge) | exactly **one** stub, merged:1429, inside the trimmed fragment (:1419-1544 incl. NPUR :1422, THTZ stub :1544) |

So merged reality today: one INTR definition, the extra-pep0 stub.
Round-2 recipe at end.

## Sister INTR full body (exact quote, surya :1634-1664)

a52q `:1901-1931` is identical (same 24 ints, same order; harness
asserts equality against the traced list for both sisters).

```asl
            Method (INTR, 0, NotSerialized)
            {
                Name (RBUF, Package (0x18)
                {
                    0x02,
                    One,
                    0x03,
                    One,
                    0x06,
                    0x17911008,
                    One,
                    Zero,
                    0x80900000,
                    0x00200000,
                    Zero,
                    Zero,
                    0x0C300000,
                    0x0400,
                    Zero,
                    Zero,
                    0x01FD4000,
                    0x08,
                    Zero,
                    Zero,
                    0x17C0000C,
                    Zero,
                    Zero,
                    Zero
                })
                Return (RBUF) /* \_SB_.PEP0.INTR.RBUF */
            }
```

Traced properties (harness-verified on the clone):

- **0 ACPI name references** in the body: only local `RBUF` +
  integer constants. No `\_SB.*`, no PM01/GIO0/BTNS/TZ mention.
- **0 ASL call sites** for `INTR(` in either sister (same for
  `THTZ(`/`NPUR(`): consumer is the external qcpep driver
  evaluating namespace methods, semantics driver-private.
- Sits directly after `NPUR` (surya :1628-1632, the
  `Notify(\_SB.AGR0,0x80)` sender) inside `Device(PEP0)` (surya
  :559); a52q PEP0 :826, NPUR :1895, INTR :1901.

### Per-element verdict vs SM7150 DT

DT sources: mainline `sm7150.dtsi` / `sm7150-samsung-a71.dts` /
`pm6150.dtsi` / `pm6150l.dtsi` + `stock-a71.dts` (local
`a71-mainline` checkout; harness re-checks the first three rows).

| Sister value (package idx) | SM7150 trace | Verdict |
|---|---|---|
| leading small ints `2,1,3,1,6` (idx 0-4) + per-record flags `1/0` | no semantics traced anywhere (no qcpep source in lane) | **untraced** — layout cannot be adapted safely |
| `0x17911008` (idx 5) | **absent** from `sm7150.dtsi` + stock-a71.dts (SM7150 smp2p is smem-item based; `tcsr_mutex` is `hwlock@0x01f40000`, dtsi:850-853) | NEGATIVE |
| `0x80900000` len `0x00200000` (idx 8-9) | SM7150 SMEM is `smem@0x86000000` len `0x200000` (`sm7150.dtsi:274-277`; stock `smem@86000000` :17755). Sister base `0x80900000` absent from both | **wrong base — copying misdirects qcpep** |
| `0x0C300000` len `0x0400` (idx 12-13) | exact: `aoss_qmp power-management@c300000 reg <0 0x0c300000 0 0x400>` (`sm7150.dtsi:2334-2336`); stock `qmp_aop@c300000` len `0x1000` differs | partial trace only |
| `0x01FD4000` len `0x08` (idx 16-17) | **absent** from `sm7150.dtsi` + stock-a71.dts | NEGATIVE |
| `0x17C0000C` (idx 20) | inside `apss_shared mailbox@17c00000` reg `0x17c00000/0x1000` (`sm7150.dtsi:2327-2330`); stock `syscon@17c0000c reg <0x17c0000c 0x04>` (:3079-3081) | partial trace only |
| local `RBUF` | defined in body | exists trivially (name gate vacuous) |

2 partial traces, 2 absent, 1 wrong-base, header/flag semantics
unknown. PEP0-AUDIT's original "SM7125 map not traced → not copied
(FABRICATED-RISK)" verdict stands, now with the concrete SMEM-base
mismatch as the load-bearing reason.

## Notify graphs: sister vs A71 merged

Parser counts on comment-stripped ASL (harness). Enclosing method
= nearest preceding `Method(`.

| Target | Code | surya (78 total) | a52q (80 total) | A71 merged (1 total) |
|---|---|---|---|---|
| `\_SB.AGR0` | `0x80` | 1 — `PEP0.NPUR` :1631 | 1 — NPUR :1898 | **1 — NPUR merged:1425** |
| `\_SB.GPU0` | `0x50` | 1 — `MON0.FEEN` :38322 | 1 — FEEN :49361 | 0 |
| `\_SB.GPU0` | `0x51` | 1 — `MON0.FEDS` :38340 | 1 — FEDS :49379 | 0 |
| `\_SB.GPU0` | `0xC1` | 1 — `GIO0._E75` :39154 | 1 — _E75 :50188 | 0 (no `_AEI` in merged GIO0) |
| `\_SB.GPU0` | `\_SB.DPPN` | 1 — `UCS0.HPDF` :42718 | 1 — HPDF :53638 | 0 |
| `\_SB.UCS0` | `0xA0` | 1 — HPDF :42719 | 1 — HPDF :53639 | 0 (UCS0 device exists, no HPDF) |
| `\_SB.UCSI` | `Arg0` / `Zero` | — | 1+1 — `PMGK.USBN` :678, `PMGK.LKST` :809 | 0 (target is `External` in a52q :107, defined in another table) |
| `\_SB.TZ{1,3,5,7,9,15,16,17,18,19,20,21,22,38,40,41,99}` | `0x81` | **72 — all inside `PEP0.THTZ`** | **72 — all inside THTZ** | **0** (THTZ stub merged:1544, no TZ devices) |

Per-TZ `0x81` counts (both sisters): 4 each, except TZ16/TZ19/
TZ21/TZ99 = 5 (extra Arg3=1 `_CRT/TCRT` branch). TZ20/TZ21/TZ38
are `External` refs in both sisters (surya :29-65) — zones defined
in other tables; the other 14 are `ThermalZone(...)` in-DSDT
(surya :42758+). Sister-only targets are therefore **not** asserted
by the harness; only the merged candidate is (spec): **0 missing**.

## `_AEI` / GpioInt wake devices

- Sisters: exactly one `_AEI` each — `Name(_AEI)` inside
  `Device(GIO0)` (surya :39143-39151, a52q :50177-50185): TLMM
  GpioInt pin `0x75` (117), `_E75` → `Notify(\_SB.GPU0,0xC1)`.
  GPU wake pin, not buttons. **No BTNS `_AEI`, `_Lxx`, or `_Exx`**
  in either sister (BTNS wake = first GpioInt
  `ExclusiveAndWake`, surya :43594 / a52q :54489); no BTNS `_DSM`.
- A71 merged: **no `_AEI` Name anywhere** (comments excluded);
  `Device(GIO0)` merged:263 has `_CRS` + `OFNI` only (sister
  pin117 routing omitted at perfect lane, merged:258-262);
  `Device(BTNS)` merged:1015 vol-up = PM01 GpioInt pin 2
  `ExclusiveAndWake` :1024. 7 GpioInts total in merged, none with
  an `_AEI`/`_Lxx` handler — same delivery shape as sister BTNS
  (OS GPIO/buttons driver consumes the resource; no ASL wake
  handler needed).

## DT PMIC GPIO wake sources (A71)

| Source | DT evidence | ACPI reachability |
|---|---|---|
| Vol-up | `pm6150l_gpios 2`, `GPIO_ACTIVE_LOW`, `wakeup-source`, debounce 15 (`sm7150-samsung-a71.dts:716-723`); `vol_up_n` bias-pull-up :757-764 | reachable: BTNS GpioInt PM01:2 `ExclusiveAndWake` (merged:1024; bias word still PullDown — BTNS lane's patch, not this one) |
| Vol-down | PON `resin` SPMI irq `<0 0x8 1 EDGE_BOTH>`, no `gpios` (`pm6150.dtsi:57-63`); A71 `wakeup-source` override (`a71.dts:1331-1336`) | **not a GPIO** — no ACPI GpioInt can name it (BTNS-AUDIT) |
| Power | PON `pwrkey` SPMI irq `<0 0x8 0 EDGE_BOTH>`, no `gpios` (`pm6150.dtsi:49-55`) | **not a GPIO** — same |
| PMIC GPIO controller IRQ | PM01 `_CRS` IRQ `0x201` = SPI481+32, SPMI arbiter periph irq (merged:151+, extra-pep0:231-235) | PM01 itself present; delivery via `qcpmicgpio`-class driver (Moorea INF `QCOM1430`, BTNS-AUDIT) |

Controller ranges: PM6150 gpio 0-9 (`pm6150.dtsi:153-161`),
PM6150L gpio 0-11 (`pm6150l.dtsi:95-103`). No other PMIC-GPIO
button/wake use exists in A71 DT (BTNS-AUDIT sweep).

## `Notify(0x81)` thermal trace — INTR role: none

Who sends `0x81`: **only `PEP0.THTZ(Arg0..Arg3)`**, in both
sisters, when `Arg2` (set-flag) is true, after writing
`\_SB.TZ<Arg0>.TPSV/TTSP/TTC1/TTC2` (Arg3=0..4; `TCRT` for
Arg3=1 on TZ16/19/99), then `Notify(\_SB.TZ<Arg0>, 0x81)` and
returning the corresponding `_PSV/_TSP/_TC1/_TC2/_CRT` (THTZ-MAP
quote, surya :563-1534). Harness confirms enclosing-method set ==
`{THTZ}` for all 72+72 sites. `THTZ` has 0 ASL callers — qcpep
calls it externally, same pattern as INTR/NPUR.

INTR's role in that chain: **none traced**. INTR contains no
`Notify`, no TZ reference, no THTZ call; it returns a constants
package. The A71 merged candidate's missing `0x81` traffic is
caused by (a) `THTZ` stub `Return(0xFFFF)` (merged:1544) and
(b) zero TZ devices (neither merged nor perfect2 includes
`extra-thermal.dsl`) — owned by the thtz lane
(`patches/pep0-thtz-table.patch` + `extra-thermal.dsl`,
THTZ-MAP.md), independent of INTR. Fixing INTR neither helps nor
harms thermal Notify.

## Is `INTR=0` harmless? Verdict per element

| Element | Verdict |
|---|---|
| Button input (vol-up) | **harmless, traced**: delivery is PM01 GpioInt → GPIO/buttons drivers; sisters likewise have no BTNS `_Lxx/_AEI` and INTR references no PM01/BTNS. INTR=0 cannot kill a path it is not on. |
| Power / vol-down wake | **unevidenced regardless of INTR**: PON pins have no ACPI representation at all in merged/perfect; INTR=0 changes nothing here. |
| PEP0 `_CRS` wake IRQs (538-541 tsens, 37, 421, 64, 65, 613 in extra) | declared resources exist independent of INTR; arming is OS/qcpep. INTR's traced/relevant records (aoss_qmp, apss_shared) plausibly feed qcpep episode monitoring — effect of `Zero` there is **unproven** (driver-private). Stub is the safe failure mode vs wrong SMEM base. |
| Thermal `Notify(0x81)` | **unaffected by INTR** (trace above); blocked by THTZ stub + absent TZ devices (thtz lane). |
| AGR0 status Notify | unaffected: NPUR→AGR0 `0x80` present in merged; perfect2 has AGR0 device but no NPUR (merge-round-2 note below). |

## Harness + temp-merged method

`python3 scripts/test-pep0-intr.py` (29 checks): sister clone
cross-checks (INTR ints, 0 refs, 0 callers, Notify totals,
`0x81`⊂THTZ, GIO0-only `_AEI`) with hardcoded fallback after clone
cleanup; merged-graph assert (**0 missing**, every target a
`Device`); SM7150 address-trace asserts; patch applies to temp
copy; patched INTR == NEGATIVE stub with all referenced names
existing (vacuous — printed as such).

Temp-merged method (stated): base = **perfect2 snapshot**
(`acpi/perfect2/a71-perfect2.dsl`, exists) — the patched
extra-pep0 INTR section transplanted into its `Device(PEP0)`
(inserted before PEP0's closing brace, since perfect2 has no
INTR); fallback would be merged candidate with stub replaced.
iasl 0 errors, AML 5098 B. Note: perfect2 temp has 0 Notify sites
(no NPUR there), so the non-vacuous Notify assert runs on the
merged candidate itself (plus the seeded temp copy). Seed
(`--seed`, `logs/phase-intr-seed.log`): inserts
`Notify (\_SB.NOSUCH, 0x80)` → target assert FAIL (+ iasl error),
exit 1, as required.

## Integration recipe — merge round 2 (PEP0 dedupe)

1. **Exactly one INTR definition survives: the extra-pep0 lane's**
   (now the NEGATIVE stub), located inside whichever single PEP0
   device the merge keeps. Never both a perfect-lane INTR and an
   extra-pep0 INTR (duplicate `Method(INTR)` in one namespace).
2. **Base = merged candidate**: nothing to do — INTR already
   single (merged:1429); keep it, apply this patch's comment to
   the extra-pep0 source so future rebuilds carry the NEGATIVE
   evidence. Do not let the thtz patch or any fragment re-add INTR.
3. **Base = perfect/perfect2**: drop the extra-pep0
   `Scope(\_SB.PEP0)` wholesale (would duplicate perfect's
   `_SUB/_CRS/GEPT/ROST`), and transplant **only** the patched
   INTR stub (+ NPUR, for AGR0 Notify parity — perfect2's AGR0
   currently has no NPUR) into perfect's `Device(PEP0)`, as the
   harness temp does.
4. **Real INTR body** replaces the stub in that one place only,
   when qcpep7150 INTR semantics or a stock A71 ACPI dump appear.
   The SM7125 package must never ship as-is: `0x80900000` SMEM
   base is wrong for SM7150 (`0x86000000`), and substituting it
   without the field layout is invention.
5. Thermal `0x81` remains the thtz lane's job (THTZ body +
   `extra-thermal.dsl` TZs in the same DSDT); INTR work must not
   be bundled into it.
