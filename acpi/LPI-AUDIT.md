# LPI-AUDIT — PEP0 CPU `_LPI` FFixedHW correctness (lane BI)

Deliverable: `patches/pep0-lpi-fix.patch` — **NEGATIVE (comment-only)**.
No A71 Address/Register deviation from sister encoding exists to fix:
all 24 entries in `acpi/extra-pep0.dsl` (and identically in
`acpi/merged2/a71-merged2.dsl`) match the sister C1/C3/C4 template
exactly; the only deviations are DT-traced C1 latencies and header
Count 3-vs-4 (sister C2 dropped, no DT level). Patch adds a 16-line
NEGATIVE comment to the `_LPI` section; code tokens provably unchanged.
No `extra-pep0.dsl` edit made by this lane (patch applied to temp
copy only). Proof: `scripts/test-lpi-acpi.py` →
`logs/phase-lpi-harness.log` **PASS 30/30, iasl 0 errors**; seed
`logs/phase-lpi-seed.log` **FAIL 25/30, exit 1**; post-cleanup rerun
`logs/phase-lpi-harness-postcleanup.log` (embedded constants).

## Sources (exact)

| Source | Use |
|---|---|
| Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d, cloned to `tmp/phase-lpi/Silicium-ACPI` (removed after lane): `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125), `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (SM7125) | Sister `_LPI`: surya SYSM L39391, CLUS L39430, CPU0 L39504…CPU7 L40708; a52q SYSM L50425, CLUS L50464, CPU0 L50538…CPU7 L51742 (harness-parsed line list) |
| `acpi/extra-pep0.dsl` L284-467, `acpi/merged2/a71-merged2.dsl` L1701-1876 (read-only) | A71: 8× `Scope(\_SB.CPUi)` packages, 24 states |
| `acpi/PEP0-AUDIT.md` §CPU `_LPI` (24 DT-traced states) | Prior DT mapping, re-verified here |
| `acpi/ABD-AUDIT.md` §2 (cluster NEGATIVE) | SYSM/CLUS container verdict, PSCI domain-ID absence |
| `MERGE2-REPORT.md:145-146` residual 5 | "CPU `_LPI` FFixedHW sister-pattern risk" — scoped in §5 below |
| `/home/signalss/a71-mainline/linux-android/…/sdmmagpie-pm.dtsi` (172 lines) | A71 DT idle source: cluster L19-70, cpu@0 L84-113, cpu@1 L127-156 |
| `…/linux-mainline/…/sm7150.dtsi` psci L237-244; stock `…/sdmmagpie.dtsi` psci L456-460 | Mainline/stock NEGATIVE: harness token counts 0 for `idle-states`/`domain-id`/`psci-cpu-mode`/`qcom,psci-mode` in both files |
| ARM Functional Fixed Hardware Spec, DEN0048B (2020), §3.1.1 + Appx A (PDF fetched to scratch, `pdftotext`) | FFixedHW `_LPI` entry encoding (quoted §2) |
| ACPI 6.5 §8.4.3 `_LPI` (uefi.org spec, Table 8.11/8.12); field labels corroborated by RISC-V FFH v1.0.1 Appx A example and Linux `include/acpi/processor.h` `struct acpi_lpi_state` | Package layout (§2) |

## 1. Entry tables — A71 vs sister vs DT

Per-CPU template (identical on CPU0-7 in both sisters; A71 matches
C1/C3/C4 rows). Subpackage = `[0]MinResidency [1]WakeLatency
[2]Flags [3]ArchCtxLost [4]ResCntFreq [5]EnParentState
[6]EntryMethod [7]ResCntReg [8]UsageCntReg [9]Name`; outer header =
`[Revision=0, LevelID, Count]`.

| Suffix | DT label (mode) | Entry Register (sister = A71) | Flags/Arch/ResFreq/EnParent `[2:6]` | Sister lat. Silver/Gold | A71 Silver (CPU0-5) | A71 Gold (CPU6-7) | DT min/exit/entry Silver · Gold |
|---|---|---|---|---|---|---|---|
| C1 | `wfi` (1) | `FFixedHW,0x20,0x00,0x00000000FFFFFFFF,0x03` | 1/0/0/0 | 0/0 · 0/0 | **121/60** | **121/66** | 121/60/61 · 121/66/55 |
| C2 | — (sister mode 2) | `FFixedHW,0x20,0x00,0x0000000000000002,0x03` | **0**/0/0/1 | 400/100 · 400/100 | absent | absent | no DT level |
| C3 | `pc` (3) | `FFixedHW,0x20,0x00,0x0000000040000003,0x03` | 1/1/0/1 | 1774/901 · 2207/1244 | 1774/901 | 2207/1244 | 1774/901/549 · 2207/1244/523 |
| C4 | `rail-pc` (4) | `FFixedHW,0x20,0x00,0x0000000040000004,0x03` | 1/1/0/2 | 4001/915 · 5555/1854 | 4001/915 | 5555/1854 | 4001/915/702 · 5555/1854/526 |

All other elements identical: counters `[7]=[8]=Register
(SystemMemory,0,0,0,)` (null) in A71 and sisters; header LevelID 0;
names `KryoSilver{i}.C{1,3,4}` / `KryoGold{0,1}.C{1,3,4}` match sister
names exactly. Width set over all 24+64 sister CPU entries =
`{(FFixedHW,0x20,0x00,…,0x03)}` only.

Sister containers (not shipped in A71; entry method is an **integer**
`[6]`, header LevelID `0x01000000`):

| Parent | Name | `[0:6]` ints | Int entry `[6]` | DT level? |
|---|---|---|---|---|
| SYSM | `platform.DRIPS` | 9826/6562, flags1, arch 0x20, 0, enparent0 | `0xB300` | latencies = `llcc-off` (9826/6562); int matches neither shifted mode (`0xC240`) |
| CLUS | `L3Cluster.D2` | 5900/3000, flags**0**, 0,0,0 | `0x20` | **none** — no DT level has (5900,3000) |
| CLUS | `L3Cluster.D4` | 6118/3048, flags1, 0,0,enparent1 | `0x40` | latencies = `l3-pc`; `0x40` = DT shifted mode (4<<4), single coincidence (ABD-AUDIT) |

Counts: sisters 10 packages / 35 states each (1+2+8×4), tuple-identical
surya == a52q (harness-proven). A71: 8 packages / 24 states.
**Entries compared: 24 A71 × 2 sisters = 48 suffix-matched pairs**
(+8 sister-only C2 per sister noted, +3 container entries).

## 2. Encoding decode (spec, not guesswork)

ACPI 6.5 §8.4.3 `_LPI`: outer package `{Revision, LevelID, Count,
LPI…LPI[N]}`; each subpackage `{MinResidency, WorstCaseWakeupLatency,
Flags, ArchContextLostFlags, ResidencyCounterFrequency,
EnabledParentState, EntryMethod, ResidencyCounterRegister,
UsageCounterRegister, StateName}` (10 elements, `Package(0x0A)` here).

ARM FFH DEN0048B §3.1.1: for `_LPI` entry methods, AddressSpace =
`0x7f` (FFixedHW), RegisterBitWidth = 32, RegisterBitOffset = 0,
AccessSize = 3 (Dword); WFI states use Bits[63:32]=0,
Bits[31:0]=`0xFFFFFFFF`; otherwise Bits[31:0] = the PSCI
`power_state` parameter for `CPU_SUSPEND`. All A71/sister CPU entries
satisfy this shape verbatim (width `0x20`, offset 0, access `0x03`,
high dword 0). Appendix A.2 (extended StateID): bit 30 = StateType
(set when the local core state is power-down); StateID bits[1:0] =
core local state, [5:4] cluster, [9:8] system in the FFH *example*
system; composition (Appx A): processor entry = base `power_state`,
container integer entries are added, OS-initiated mode adds LevelID.

Decoded A71/sister addresses under that lens:

| Address | Decode |
|---|---|
| `0xFFFFFFFF` (C1) | WFI sentinel — entered by `WFI`, never `CPU_SUSPEND` (FFH Table 7 LPI1) |
| `0x00000002` (sister C2 only, Flags=0 disabled) | Bits[1:0]=2, bit30=0. Inconsistent with the FFH example (power-down there is `0x40000002`) — reads as a Qualcomm firmware enum, and is disabled anyway |
| `0x40000003` (C3 `pc`) | Bit30=1 (power-down StateType, FFH-consistent); low word `3` = DT `qcom,psci-cpu-mode=3`, **not** an FFH-example StateID subfield value (example core states are 0/1/2 at bits[1:0]) |
| `0x40000004` (C4 `rail-pc`) | Bit30=1; low word `4` = DT mode 4 (bit2 set, bits[1:0]=0) |

So the scheme is: **high word 0, bit30 = power-down flag, low word =
Qualcomm LPM/PSCI firmware state ID (DT `psci-cpu-mode`, cpu shift 0)**.
The bit allocation of the low word (3 vs 4 as firmware enum, not
FFH-example subfields) is platform-private — see §5 R1. A71 ships
LevelID 0 and no containers, so under FFH composition the final
`power_state` is the entry low word verbatim (or WFI); cluster/system
StateID bits are always 0.

## 3. `_CST` vs `_LPI`

Sisters use **`_LPI` only**: `_CST` count = **0** in both sister
`DSDT.dsl` files and in their whole `surya/`/`a52q/` platform dirs;
A71 `extra-pep0.dsl`/`merged2` also 0 (harness clean-text counts).
`_CST` is the x86-style FFH/SystemIO package; ARM Windows platforms
here declare idle solely via `_LPI`+FFixedHW. Adding `_CST` would be
invention. Also checked: `_DSI`/`_DSU` (possible alternate entry
objects) occur **0 times** in sisters and A71 — element `[6]` is the
sole entry method (spec §2). Checked-negative, not an omission.

## 4. DT ↔ 24-entry mapping and mismatch list

DT cpu levels map 1:1 onto the 24 entries **by tuple**
`(min-residency, exit-latency, psci-cpu-mode)`, harness-asserted per
cluster: Silver `{(121,60,1),(1774,901,3),(4001,915,4)}`, Gold
`{(121,66,1),(2207,1244,3),(5555,1854,4)}` == A71 decoded sets.
Name strings never match (DT `wfi/pc/rail-pc` vs ACPI `…​.C1/C3/C4`);
the bridge is mode→suffix {1→C1, 3→C3, 4→C4}.

Mismatch list (complete; M1/M2/M7 benign-by-construction, rest
documented exclusions):

- **M1** DT labels ≠ ACPI state names (map by mode/tuple only) — above.
- **M2** DT `entry-latency-us` (61/549/702 Silver, 55/523/526 Gold) has
  no `_LPI` field; unused in ACPI. Only `min-residency`/`exit-latency`
  are consumed (elements [0]/[1]).
- **M3** DT cluster levels `l3-wfi` (1260/600), `l3-pc` (6118/3048),
  `cx-off` (8467/4562), `llcc-off` (9826/6562) — modes `{1,4,0x224,0xC24}`
  shifted by 4 — have **0 A71 ACPI entries** (no SYSM/CLUS container;
  ABD-AUDIT NEGATIVE: mainline `psci` node has no idle-states/domain
  IDs, harness token counts 0 in `sm7150.dtsi` + stock `sdmmagpie.dtsi`).
- **M4** Sister C2 (400/100, addr `0x2`, Flags=0) has no DT cpu level —
  excluded in A71 (8 sister entries dropped). Adding it = fabricated.
- **M5** Sister C1 latencies 0/0 vs DT wfi 121/60 (Silver) / 121/66
  (Gold): A71 uses DT values. **Only A71-vs-sister value deviation.**
  (C3/C4 sister latencies coincidentally equal A71 DT values.)
- **M6** Sister container D2 (5900/3000) traces to no DT level anywhere;
  D4/DRIPS latency pairs trace but their integer entries (`0x40`/`0xB300`)
  do not derive from DT shifted modes (`0x40` excepted coincidence).
  Not shipped; container restructure owned by perfect lane (ABD-AUDIT).
- **M7** Header Count 3 (A71) vs 4 (sister CPU) — consequence of M4.
  LevelID 0 both. Container LevelID `0x01000000` (sister-only).
- **M8** Mainline/stock DT name sets are **empty** (no `idle-states`);
  android `sdmmagpie-pm.dtsi` is the only DT idle source. Any audit
  citing mainline idle-states for SM7150 is wrong.

Verdicts: **Address deviations: 0. Tuple deviations: 0** (beyond M5
latencies + M7 count). Every deviation above is either DT-traced
(M5), DT-absent-and-correctly-excluded (M4/M3/M6), or structural
pre-existing (M3/M7). Hence NEGATIVE patch; no invented FFixedHW
values anywhere.

## 5. Residual private-semantics risk (MERGE2 residual, scoped)

`MERGE2-REPORT.md:145-146` ("CPU `_LPI` FFixedHW sister-pattern risk")
decomposes into what is spec-proven (§2: shape, WFI sentinel, bit30,
PSCI `power_state` carriage) vs what remains unproven on SM7150:

- **R1 — Low-word StateID allocation is Qualcomm EL3-private.**
  `0x40000003/4` trace to DT `psci-cpu-mode` {3,4} (shift 0) and to
  sister SM7125 stock firmware acceptance, but no SM7150 EL3 state
  table or stock SEC07150 ACPI dump is in evidence. If SM7150 firmware
  expects FFH-example encoding (e.g. `0x40000002`) or cluster bits,
  C3/C4 `CPU_SUSPEND` would be rejected or mis-entered. Sister
  identity is mitigation, not proof — SoCs differ (SM7125 vs SM7150).
- **R2 — Windows PEP consumption of the flat form.** Sisters ship
  SYSM>CLUS>CPU with full PEP0 bodies; A71 ships flat CPU0-7,
  LevelID 0, no containers — deepest composite is core-only, cluster
  states (M3) unreachable via `_LPI`. Whether qcpep7150/Windows PEP
  accepts this (platform-coordinated firmware deciding cluster
  retention per last-core) is unproven host-side; A71 PEP0 bodies
  (`INTR`/`STND`/`DPRF`…) are still stubs, so the consumption path
  cannot be demonstrated in this lane. This structural gap is the
  perfect-lane/ABD decision, **not** an encoding deviation — the
  patch deliberately does not invent a container.
- **R3 — `EnabledParentState` 1/2 and ArchCtxLost semantics** as read
  by Windows PEP: values sister-identical (FFH Table 2 bit0 = core
  context lost matches C3/C4 `pc`/`rail-pc`; EnParent 0/1/2 correlates
  with the FFH "enables parent states" column), but the exact
  guarantee Windows draws from 1 vs 2 is driver-private (no qcpep
  source in lane).
- **R4 — Null residency/usage counters** (`SystemMemory` width 0,
  ResCntFreq 0): sister-identical; idle telemetry via ACPI counters
  is absent by design. Not a correctness-of-entry risk.
- **R5 — No `_DSI`/`_DSU` fallback exists** (§3): element [6] is the
  only entry method. Checked-negative in sisters+A71; if a future
  qcpep build required such objects, no sister precedent exists to
  copy — would need driver evidence, not invention.
- **Direction of remaining risk is safe-side:** worst case is a
  rejected/never-entered C3/C4 (OS falls back to WFI polling idle),
  not a wrong-state entry — C1/WFI encoding is spec-exact, and the
  dubious sister C2 (`0x2`, disabled) is already excluded.

## 6. Harness result

`scripts/test-lpi-acpi.py` (stdlib): parses all `_LPI` packages in
patched temp `extra-pep0`, `merged2`, both sister DSDTs (clone in
`tmp/phase-lpi/`; embedded cited constants in harness for
post-cleanup rerun — verified by the post-cleanup log), DT
`sdmmagpie-pm.dtsi` levels + mainline/stock NEGATIVE token counts.
Asserts: patch applies + comment-only (token-stream equality);
8 pkgs/24 states/header (0,0,3) in extra and merged2, tuple-identical
transplant; every Address ∈ sister set (`DT_ADDR_EXCEPTIONS = ∅`);
every tuple == sister template; width set singleton; names exact;
sisters 10/35, surya==a52q, containers == embedded; DT tables ==
embedded; A71↔DT 1:1 tuple mapping; mismatch sets exact (M3/M4);
temp merged compile (perfect2 snapshot + patched `_LPI` scopes
transplanted at `_SB` level per PEP0-INTR-AUDIT dedupe recipe —
perfect2 CPUs carry no `_LPI`, so no dedupe drop is needed) →
**iasl 0 Errors / 0 Warnings / 58 Remarks (perfect2-inherited), AML
7461 B**. Main: **PASS 30/30**. Seed (`--seed`, first Address
`0xFFFFFFFF→0xFFFFFFFE` in temp copy): **FAIL 25/30, exit 1** — the
Address-in-sister-set, template, merged2-identity, token-equality
and DT-mapping asserts trip as designed.

## 7. Integration

Apply `patches/pep0-lpi-fix.patch` to `acpi/extra-pep0.dsl` at next
merge touch (comment-only; merged2 already carries identical `_LPI`
code, so no AML change). Do **not** "fix" addresses toward the FFH
example (`0x40000002` etc.) — that would invent values against both
sister firmware precedent and DT modes. Container `_LPI` (M3/M6)
stays with the perfect-lane SYSM/CLUS restructure + PSCI domain-ID
evidence (ABD-AUDIT evidence item 4).
