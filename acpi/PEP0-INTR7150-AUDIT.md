# PEP0-INTR7150-AUDIT — SM7150 PEP0.INTR package derivation (Galaxy A71)

Deliverables: `patches/pep0-intr-sm7150.patch` (**NEGATIVE**,
proposed vs `acpi/extra-pep0.dsl`, not applied there),
`scripts/test-pep0-intr7150.py` (stdlib) →
`logs/phase-intr7150-harness.log` (**PASS 19/19**, iasl 0 errors,
AML 5098 B) and `logs/phase-intr7150-seed.log` (**FAIL exit 1**:
seeded INTR int `0xDEADBEEF` in temp copy, DT-membership assert
fails). Sister clone: Silicium-ACPI
`d95abf48088db3ee186d9c218d924fdfecd0673d` in
`tmp/phase-intr7150/` during this lane, removed at end; harness
falls back to traced constants afterwards
(`logs/phase-intr7150-harness-fallback.log`). No DSL edited;
`check-acpi.py` untouched.

## Verdict first

**Patch is NEGATIVE: keep `INTR { Return (Zero) }`.** Only
**5/24 fields** have any SM7150 trace (idx8, 9, 12 exact/adapted;
idx13, 20 partial), and the package layout is unknown: header/
flag fields (idx0–4, 6) and two records (idx5, idx16–17) have no
semantics in SM7125 DT and no SM7150 equivalent. 5/24 is below
the 12/24 (half) threshold for a real patch, and “semantics
unknown” independently forces NEGATIVE. Substituting the SMEM
base alone would invent the remaining layout. The patch
therefore only replaces the TODO comment with this evidence;
the code body is byte-identical to the pristine stub. It
supersedes the specifics of `patches/pep0-intr-complete.patch`
(same NEGATIVE verdict, same TODO region — apply at most one).

**Semantics class: mixed, driver-private overall.** idx8–9,
12–13, 20 look like HW address/size pairs (exact DT `reg`
matches). The other 9 nonzero fields (idx0–6, 16–17) look like
driver template values — small counts/types/flags plus two
addresses absent from *both* SoCs’ DT — not HW resources.
No INTR value equals any PEP0 `_CRS` IRQ (538, 540, 539, 541,
37, 421, 64, 65, 613): IRQs already live in `_CRS`; INTR is not
an IRQ list.

## Sister INTR (full quote) + surrounding PEP0

surya `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125):
`Device(PEP0)` :559, `_HID "QCOM1419"` :561, `_CID "PNP0D80"`
:562, `THTZ` :563, `_CRS` :1563–1604 (IRQs `0x21A,0x21C,0x21B,
0x21D,0x25,0x1A5,0x40,0x41,0x265` = 538,540,539,541,37,421,64,
65,613 — IRQs only, no MMIO), `Field(\_SB.ABD.ROP1)` :1606,
`GEPT` :1618, `ROST` :1627, `NPUR` :1628–1632, `INTR`
:1634–1664, `STND` :1666. a52q: PEP0 :826 (`QCOM0819` :828),
`_CRS` :1830–1871 (identical IRQs), `NPUR` :1895, `INTR`
:1901–1931 — body byte-identical to surya (harness-verified).

```asl
            Method (INTR, 0, NotSerialized)
            {
                Name (RBUF, Package (0x18)
                {
                    0x02, One, 0x03, One, 0x06, 0x17911008,
                    One, Zero, 0x80900000, 0x00200000,
                    Zero, Zero, 0x0C300000, 0x0400,
                    Zero, Zero, 0x01FD4000, 0x08,
                    Zero, Zero, 0x17C0000C, Zero, Zero, Zero
                })
                Return (RBUF)
            }
```

Properties (harness-verified): 0 ACPI name refs (local `RBUF`
+ constants only), 0 ASL call sites for `INTR(` in either
sister. Consumer is external (see qcpep note below).

## Semantics source discipline

Silicium-ACPI clone contains **no `.dtsi`/`.dts`** (verified).
Semantics below are inferred **only** from SM7125 DT in the
local linux clones: mainline `sm7125.dtsi:6` = `#include
"sc7180.dtsi"` (SM7125 base) and downstream
`linux-android/.../qcom/atoll.dtsi` (SM7125). Sister PEP0
`_CRS` carries IRQs only, so no INTR address can be inferred
from `_CRS`; a field gets a semantics name only on an exact
SM7125 DT node match. Everything else is `UNKNOWN`.
SM7150 ground truth: mainline `sm7150.dtsi`, cross-checked
against `stock-a71.dts` and android `sdmmagpie.dtsi`.

Relevant SM7125 DT nodes: `smem@80900000 reg <0 0x80900000 0
0x200000>` (atoll:507–510); `qmp_aop@c300000 reg <0xc300000
0x1000>, <0x17c0000C 0x4>`, reg-names `"msgram","irq-reg-base"`,
SPI389 (atoll:2525–2530) vs mainline `aoss_qmp@c300000 reg
<0 0x0c300000 0 0x400>` SPI389 (sc7180:3541–3544); `apcs_glb
mailbox@17C00000 reg <0x17C00000 0x10000>` (atoll:2137–2139;
sc7180 `apss_shared` :3697–3700 same base/size); `apps_rsc
mailbox@18220000` SPI5 (atoll:2668–2672); `tsens@c222000/
c223000` SPI506/508, 507/509 (atoll:2952–2971; sc7180:3513–
3532); `gcc@100000 reg <0x100000 0x1f0000>` (atoll:2013–2015);
`tcsr_mutex_block@01F40000` (atoll:2115–2117). **Absent from
both SM7125 DTs (0 hits): `0x17911008`, `0x01FD4000`.**

SM7150 PEP0 `_CRS` devices (`extra-pep0.dsl:37–45`) traced:
538/540 = SPI506/508 tsens0 (sm7150.dtsi:2252–2253), 539/541 =
SPI507/509 tsens1 (:2263–2264), 37 = SPI5 apps_rsc (:996–998,
third of SPI3/4/5), 421 = SPI389 aoss_qmp (:2362), 64/65 =
SPI32/33 lmh_cluster0/1 (:2316/:2303, reg `0x18358800/400`,
`0x18350800/400`), 613 = SPI581 llcc-bwmon (android
sdmmagpie.dtsi:2853–2857, `reg <0x90b6300 0x300>,…`; mainline
llcc node :2060–2065 has no bwmon IRQ). Other SM7150 nodes:
SMEM `smem@86000000 reg <0 0x86000000 0 0x200000>`
(sm7150.dtsi:274–275; stock:17755–17758), `tcsr_mutex
hwlock@1f40000 <0 0x01f40000 0 0x20000>` (:850–853),
`apps_rsc rsc@18200000` three windows SPI3/4/5 (:989–998),
`gcc clock-controller@100000 <0 0x00100000 0 0x1f0000>`
(:862–864), `apss_shared mailbox@17c00000 <0 0x17c00000 0
0x1000>` (:2352–2355; stock `syscon@17c0000c reg <0x17c0000c
0x04>` stock:3079–3081), `aoss_qmp power-management@c300000
<0 0x0c300000 0 0x400>` SPI389 (:2359–2362; stock `qmp_aop`
size `0x1000` + second reg `0x17c0000c 0x04`,
stock:3439–3444 — size conflict with mainline).

## 24-field table

| idx | sister value | inferred semantics + source, or UNKNOWN | SM7150 DT candidate + file:line | verdict |
|---|---|---|---|---|
| 0 | `0x02` | UNKNOWN (no DT match; small template int) | NONE | UNKNOWN |
| 1 | `One` (1) | UNKNOWN (flag-sized template int) | NONE | UNKNOWN |
| 2 | `0x03` | UNKNOWN | NONE | UNKNOWN |
| 3 | `One` (1) | UNKNOWN | NONE | UNKNOWN |
| 4 | `0x06` | UNKNOWN (record-lead candidate not traced in DT) | NONE | UNKNOWN |
| 5 | `0x17911008` | UNKNOWN — absent from SM7125 atoll.dtsi + sc7180.dtsi (0 hits) | NONE — absent sm7150.dtsi/stock (0 hits) | UNKNOWN-NONE |
| 6 | `One` (1) | UNKNOWN (adjacent to idx5; no semantics traced) | NONE | UNKNOWN |
| 7 | `Zero` | UNKNOWN (reserved/flag/size-0 not traced) | NONE (Zero is not a traced HW value) | ZERO-UNKNOWN |
| 8 | `0x80900000` | SMEM region base — atoll:507–510 `smem@80900000` exact | `0x86000000` sm7150.dtsi:274–275 (adapted; sister base is SM7125-only) | **TRACED (adapt)** |
| 9 | `0x00200000` | SMEM region size — atoll:510 exact pair with idx8 | `0x00200000` sm7150.dtsi:275 (identical) | **TRACED** |
| 10 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 11 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 12 | `0x0C300000` | AOSS/QMP msgram base — sc7180:3541–3543 exact; atoll:2527 base exact | `0x0C300000` sm7150.dtsi:2361 (identical) | **TRACED** |
| 13 | `0x0400` | AOSS/QMP size — sc7180:3543 `0x400` exact, but atoll:2527 downstream size is `0x1000` | `0x0400` sm7150.dtsi:2361; **conflict:** stock:3441 size `0x1000` | PARTIAL |
| 14 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 15 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 16 | `0x01FD4000` | UNKNOWN — absent from SM7125 atoll.dtsi + sc7180.dtsi (0 hits) | NONE — absent sm7150.dtsi/stock (0 hits) | UNKNOWN-NONE |
| 17 | `0x08` | UNKNOWN (size-like neighbour of idx16, but idx16 node untraced — not claimed as size) | NONE | UNKNOWN |
| 18 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 19 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 20 | `0x17C0000C` | QMP irq-reg-base — atoll:2527 second reg `<0x17c0000C 0x4>` + reg-names :2528; inside apcs_glb range atoll:2137–2139 | PARTIAL: inside `apss_shared 0x17c00000/0x1000` sm7150.dtsi:2352–2355 (no exact `…000c` reg in mainline); exact in stock `syscon@17c0000c` stock:3079–3081 + qmp_aop stock:3441 | PARTIAL |
| 21 | `Zero` | UNKNOWN (no size follows idx20 in sister either) | NONE | ZERO-UNKNOWN |
| 22 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |
| 23 | `Zero` | UNKNOWN | NONE | ZERO-UNKNOWN |

**Count: 5/24 traceable** (3 exact/adapted: idx8, 9, 12;
2 partial: idx13, 20). Of 14 nonzero sister fields, 5 trace.
Zero fields are not counted as traced: their semantics are
unknown and `Zero` needs no DT evidence.

**Threshold reasoning:** task threshold is ≥12/24 traced for a
real package. 5 < 12, and package semantics are unknown
(header idx0–4 types/counts, idx5 + idx16–17 records, record
boundaries around idx20). Shipping only the 5 traced fields
in a 24-int package would fabricate header/record layout and
pick idx13 size (mainline `0x400` vs stock `0x1000`) without
driver evidence. Hence comment-only NEGATIVE patch, stub kept.

Corroboration for the class call only (not used to name any
field): the clone holds 18 INTR copies; only idx8 (SMEM base:
`0x80900000` SM7125 vs `0x86000000` elsewhere), idx13 (`0x400`
vs `0x1000`) and idx20 (one `0x1799000C` outlier) vary. The
other 21 values — including DT-absent idx5/16 — are invariant
template constants across SoCs, i.e. qcpep-internal, not
SM7150 HW addresses awaiting substitution.

## qcpep consumption — unknown

Who reads INTR on Windows: the external PEP driver bound to
PEP0 (`_HID QCOM1419`, `_CID PNP0D80`; Moorea INF binding per
PEP0-AUDIT.md:15). Evidence in-lane is negative: 0 ASL
callers and 0 name refs in both sisters, no qcpep source in
the Silicium clone (Moorea dir holds only Decompiled ASL) —
field layout/encoding cannot be decoded here. Fields may be
driver-internal offsets/types/counts rather than HW
addresses; idx5/16 prove at least part of the package is not
a per-SoC HW map. A stock SM7150 ACPI dump or qcpep7150
source is required before any field beyond the 5 above can
be shipped. `INTR=Zero` vs wrong values: stub is the safe
failure mode (prior audit PEP0-INTR-AUDIT:194–202 — INTR is
not on the button or thermal-Notify paths).

## Harness

`scripts/test-pep0-intr7150.py` (stdlib, 19 checks): builds
DT set from sm7150.dtsi + stock-a71.dts + sdmmagpie.dtsi
(`--dt-root`, default `/home/signalss/a71-mainline`): 1201
addr/reg values (`reg` cells, 64-bit pairs, node `@addr`) +
409 IRQ values (SPI raw and SPI+32), 1572 union entries;
asserts traced candidates and PEP0 `_CRS` ACPI IRQs in set,
sister-only addresses absent; sister clone cross-check (or
fallback constants); patch applies to temp copy; extracted
patched INTR ints all-zero and every nonzero int ∈ DT set;
temp-merged compile. Temp method: perfect2 snapshot base,
patched INTR transplanted into `Device(PEP0)` (inserted
before closing brace — perfect2 has no INTR; replaced if
present), per PEP0-INTR-AUDIT dedupe recipe. Seed
(`--seed`): temp INTR int → `0xDEADBEEF` → FAIL exit 1
(`logs/phase-intr7150-seed.log`, 17/19). Integration: apply
this patch *instead of* `pep0-intr-complete.patch` (same
TODO region); in merged candidate keep the single extra-pep0
INTR stub, exactly as PEP0-INTR-AUDIT:226–249 recipe states.
