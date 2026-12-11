# ABD-AUDIT — Phase abd (lane Q): PEP0 ABD/FLD0 episode path + SYSM/CLUS

Deliverable: `acpi/extra-abd.dsl` — **exactly one shipped piece**:
`Field FLD0, 168` inside `Scope(\_SB.PEP0)` over `\_SB.ABD.ROP1`.
Everything else traced this lane is **NEGATIVE** (proof below).
Proof: `scripts/test-abd-acpi.py` → `logs/phase-abd-harness.log`
**PASS (0 failures)**, seed run `logs/phase-abd-seed.log` exit 1.
No edits to `a71-perfect.dsl`, PEP0/power-lane files, or FD files.

## Sources (exact)

| Source | Use |
|---|---|
| Silicium-ACPI `d95abf48088db3ee186d9c218d924fdfecd0673d`, cloned shallow to `tmp/phase-abd/Silicium-ACPI` (removed after lane): `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` 45806 lines (SM7125), `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` 56701 lines (SM7125) | ABD, PEP0.FLD0, `\_SB.ESNL/DBFL`, writer devices, SYSM/CLUS — all line-cited below |
| Same repo, `Silicon/Qualcomm/Moorea/Decompiled/` (APIC, CSRT, DBG2, FACP, FACS, GTDT, IORT, MCFG, PPTT — 9 tables) | No PEP-related SSDT: grep `PEP0\|ABD\|SYSM\|_PS0` over the directory = **0 hits**. PPTT/APIC carry only generic processor hierarchy/APIC ids |
| `acpi/a71-perfect.dsl` (1044 lines, read-only base) | ABD already present L50-68 verbatim-surya; PEP0 stub L23-48 (no FLD0); flat CPU0-7 L1027-1042; `\_SB.PRTC.FLD0` L209-219. No ESNL/DBFL/SYSM/CLUS/NFCD/CAMS/CAMF/TSC1 anywhere |
| `acpi/PERFECT-AUDIT.md:38` | ABD added HID `QCOM1427`; Moorea `Drivers/SOC/ACPI/qcabd.inf` binds `ACPI\QCOM1427` |
| `acpi/PEP0-AUDIT.md:40,120-124`, `acpi/POWER-AUDIT.md:50-53,110-117` | Sister context: FLD0 omitted there (no ABD in `a71.dsl`); power-lane unblock list = ABD+AVBL, PEP0 FLD0, ESNL/DBFL, then per-device PGID/DBUF |
| `linux-mainline/.../qcom/sm7150.dtsi` (2933 lines, cited `dtsi:`), `sm7150-samsung-a71.dts` (cited `a71:`), `linux-android/.../sdmmagpie-pm.dtsi` (172 lines, cited `pm:`) — local `/home/signalss/a71-mainline` checkout | cpu-map L172-202, psci L237-244, GDSC/RPMHPD/nodes, pm-cluster/cpu idle levels |

Classification: **TRANSFERABLE** = sister value + A71 trace ·
**ADAPT** = sister shape, A71-traced value · **NO-TRACE** = excluded.

## 1. ABD/FLD0 trace

### Sister definitions (surya == a52q except HID prefix)

| Element | surya | a52q | A71 verdict |
|---|---|---|---|
| `Device(ABD)` `_DEP{\_SB.PEP0}`, `_UID 0`, `_SUB`=`PSUB` alias, `OperationRegion(ROP1, GenericSerialBus, 0, 0x0100)`, `AVBL`, `_REG(0x09→AVBL)` | L253-271, HID `QCOM1427` | L291-309, HID `QCOM0427` (08xx set, excluded per Moorea bind) | **TRANSFERABLE, already in perfect** L50-68 (surya verbatim incl. `QCOM1427`). Fragment must not redeclare it — harness checks |
| `Name(ESNL,0x14)`, `Name(DBFL,0x17)` at `\_SB` | L273-274 | L311-312 (identical) | **NO-TRACE for A71 as shipped piece**: sister-traced values, but zero A71 consumers (no writer device in perfect). Deferred, see recipe |
| `Field(\_SB.ABD.ROP1,BufferAcc,NoLock,Preserve)` under PEP0: `I2cSerialBusV2(0x0001,ControllerInitiated,0,AddressingMode7Bit,"\\_SB.ABD",0,ResourceConsumer,,Exclusive)`, `AccessAs(BufferAcc,AttribRawBytes(0x15))`, **`FLD0, 168`** | L1606-1616 | L1873-1883 (byte-identical) | **TRANSFERABLE — shipped**. Target region exists in perfect (above); neither sister has sub-bitfields in FLD0 — one 168-bit (21-byte) buffer field |
| `Field` over ROP1 under PRTC: speed `0x0002`, attrib `0x18`, `FLD0,192` | L443-453 | L517-527 | Already in perfect L209-219 as `\_SB.PRTC.FLD0` — different namespace, not this lane |
| `Field` over ROP1 under PMGK (a52q only): speed `0x0003`, attrib `0x30`, `UCSI,384` | — | L813-823 | **NO-TRACE**: PMGK device absent in perfect (only `UCS0` stub L459-465) |
| ABD `_CRS`/`_DSD`/`_STA` | none | none | No `_CRS`/`_DSD` to transfer; `_STA` absent in both sisters and perfect |

### Episode writers (the only `_PS0/_PS3` in either sister)

Identical shape on every writer (grep-verified complete: surya 4 devices, a52q 3):

| Device | PGID path | `_PS0` (DVAL=0) | `_PS3` (DVAL=3) | In perfect? |
|---|---|---|---|---|
| NFCD (surya only) | `\_SB.NFCD` | surya L41177-41186 | L41188-41197 | No |
| CAMS | `\_SB.CAMS` | surya L41636, a52q L52439 | surya L41647, a52q L52450 | No |
| CAMF | `\_SB.CAMF` | surya L41710, a52q L52513 | surya L41721, a52q L52524 | No |
| TSC1 | `\_SB.TSC1` | surya L43538, a52q L54457 | surya L43549, a52q L54468 | No |

Body (all instances): `DEID = Buffer(ESNL){}` (zero 20 B) → `DVAL = 0|3` →
`DEID = PGID` → `If(\_SB.ABD.AVBL) { \_SB.PEP0.FLD0 = DBUF }`.
Writer-local layout (created in each writer, **not** in FLD0):
`DBUF=Buffer(DBFL)` (23 B) with `STAT`@byte0 (8 b), `DVAL`@byte2 (8 b),
`DEID`@bit24 (160 b, 20 B path buffer). Byte 1 unused in every writer.

### Per-field resource mapping vs SM7150 DT

| FLD0-episode element | Sister semantics | SM7150 resource candidate (DT) | Verdict |
|---|---|---|---|
| `FLD0` field unit itself (168 b over ABD.ROP1, attrib `0x15`) | BufferAcc I2C episode write to ABD endpoint, PEP0 channel `0x0001` | `\_SB.ABD.ROP1` GenericSerialBus region — present in perfect, qcabd-bound | **TRANSFERABLE (shipped)** |
| `STAT` byte0 | Created in DBUF, never set/inspected by any `_PS0` body — presumably qcpep reply/status byte | none | **NO-TRACE** |
| byte1 | unused padding in all writers | — | **NO-TRACE** |
| `DVAL` byte2 | `0`=_PS0(D0 on), `3`=_PS3(D3 off) only values ever written | ACPI device D-state, not a rail/GDSC/clock name | **NO-TRACE** (encoding beyond 0/3 unknown) |
| `DEID` bytes3-22 | ASCII device path (`\_SB.NFCD` etc., 10 B PGID incl NUL, zero-padded to 20 B) | device-path lookup by qcpep7150 firmware/driver; **no DT node names this string or its resource set** | **NO-TRACE** |
| writer devices NFCD/CAMS/CAMF/TSC1 | episode targets | NFCD: no NFC node in board DT (grep 0 hits; perfect has I2C3 SE2 controller only). CAMS/CAMF: mainline `dtsi:` has only `titan_top_gdsc: gdsc@ad0c1c4` L492, `cam_cci0/1` L510-516, stub `camcc` L518 — no camss node, no board supplies. TSC1: board `touchscreen@49` `st,stmfts` i2c7 rails `pm6150_l10`/`pm6150l_l7` (`a71:` L1546-1547) traced, but no TSC1 ACPI device in perfect to attach to, and `\_SB.TSC1` path would not resolve | **NO-TRACE** (rails/GDSC exist in DT for TSC1/camera classes; the FLD0 bytes never name them — mapping is qcpep-private) |

Traced count: **1 field shipped** (PEP0.FLD0). ADAPT: **0**.
NO-TRACE: STAT/DVAL/DEID semantics, all 7 writer methods' A71 bodies,
ESNL/DBFL (no consumer), a52q PMGK `UCSI` field. FLD0's 21-byte write
vs 23-byte DBUF (attrib `0x15` vs `DBFL 0x17`) truncation behaviour is
qcpep7150-private — flagged, not decoded.

FLD0 alone is inert: declaring a BufferAcc field performs no access;
sister writers guard every store with `If(\_SB.ABD.AVBL)`.

## 2. SYSM/CLUS trace

### Sister containers (surya == a52q, byte-identical values)

One hierarchy, **not** per-cluster containers:
`\_SB.SYSM(ACPI0010, _UID 0x00100000) > CLUS(ACPI0010, _UID 0x10) > CPU0..7`
(surya L39387-40872, a52q L50421-51906; CPU devices L39495/50529+).
No `_STA` on SYSM/CLUS; CPU `_STA` returns `0x0F`, `_UID` = index 0-7
(not MPIDR — distinct ID spaces; Moorea APIC/PPTT processor IDs are
likewise 0-based indexes).

| Container state | (minResidency, wakeLatency) | Flags/ResCoeff | Entry-register element | A71 DT level |
|---|---|---|---|---|
| SYSM `platform.DRIPS` | (0x2662=9826, 0x19A2=6562) | One / 0x20 | integer `0xB300` (nonstandard slot) | `llcc-off` (9826,6562) `pm:` L60-70 — pair traces |
| CLUS `L3Cluster.D2` | (0x170C=5900, 0x0BB8=3000) | Zero / Zero | integer `0x20` | **none** — DT has no (5900,3000) level |
| CLUS `L3Cluster.D4` | (0x17E6=6118, 0x0BE8=3048) | One / Zero | integer `0x40` | `l3-pc` (6118,3048) `pm:` L37-46 — pair traces |

Per-CPU `_LPI` under CLUS.CPU0-7 (4 states each, FFixedHW PSCI-state
addresses `0xFFFFFFFF/2/0x40000003/0x40000004`) is identical in both
sisters and is **not** this lane: the DT-traced 24-state per-CPU subset
already shipped in `extra-pep0.dsl` (C2 excluded there, no DT level).

### A71 DT cpu-map (harness-parsed from `sm7150.dtsi`)

| Cluster | CPUs | MPIDR (`reg`) set |
|---|---|---|
| `cluster0` (L173-192) | cpu0-5 (`qcom,kryo470`, 1024 dmips) | `{0x0,0x100,0x200,0x300,0x400,0x500}` |
| `cluster1` (L194-201) | cpu6-7 (1740 dmips) | `{0x600,0x700}` |

### Cluster-verdict: NEGATIVE (no container shipped)

1. **Structure**: copying SYSM>CLUS>CPU0-7 duplicates perfect's flat
   `\_SB.CPU0-7` (perfect L1027-1042, same `_HID ACPI0007`/`_UID 0-7`/
   `_STA 0x0F`). An include fragment cannot delete perfect devices —
   this is a perfect-lane restructure, owned elsewhere.
2. **PSCI domain/state IDs**: mainline `psci` node (`dtsi:` L237-244) is
   `compatible="arm,psci-1.0"`, `method="smc"`, single
   `cluster_pd: power-domain-cluster` (`#power-domain-cells=<0>`) —
   **no idle-states, no domain-id/method ids anywhere in `sm7150.dtsi`**
   (harness parse proof). The android `pm-cluster@0 "L3"` (`pm:` L19-70,
   shift 4) gives Linux-LPM `qcom,psci-mode` values `{1,4,0x224,0xC24}`
   (shifted `{0x10,0x40,0x2240,0xC240}`): sister integers `0x20`/`0xB300`
   match **neither** set (`0x40` matching D4's shifted mode is a single
   coincidence; the element is an integer in the entry-register slot,
   not an `FFixedHW` ResourceTemplate — semantics driver-private).
3. **D2 untraced**: (5900,3000) has no A71 DT level (harness set proof);
   DT instead has D1 `l3-wfi` (1260,600) and Cx-off (8467,4562), neither
   present in sister CLUS _LPI.

So: container pattern is **not** transferable without PSCI domain IDs,
and the IDs are absent in DT. The two traced pairs (D4, DRIPS) cannot
ship without the container — orphan `_LPI` has no parent device.

## 3. Missing evidence (exact)

1. **qcpep7150 episode protocol** (`QCOM1419` bind per PEP0-AUDIT Moorea
   INF line): STAT byte meaning/write-back, DVAL encoding beyond 0/3,
   DEID device-path → resource-set lookup (which RPMH rail / GDSC /
   clock per device), 21 B FLD0 write vs 23 B DBUF truncation.
   Source needed: Moorea `Drivers/SOC/PowerManagement/` qcpep7150
   driver source/binary semantics, or stock SEC07150 ACPI dump.
2. **qcabd7150 channel semantics**: `I2cSerialBusV2` first-arg values
   `0x0001` (PEP0) / `0x0002` (PRTC) / `0x0003` (a52q PMGK-UCSI) —
   channel vs speed meaning, ABD endpoint firmware behaviour,
   `_REG` space `0x09` gating. INF bind alone (`qcabd.inf`, PERFECT-AUDIT)
   gives HID only.
3. **Stock A71 (SM7150/SEC07150) ACPI dump** showing PEP0.FLD0 plus the
   actual writer devices present on A71 — or downstream stock DT for
   NFC/camera (board `sm7150-samsung-a71.dts` has no NFC child node and
   no camss node; mainline dtsi camera is gdsc/cci stubs only).
4. **PSCI domain-state-id space** for container `_LPI` entry integers
   (`0x20/0x40/0xB300`): EL3/firmware state definitions mapping them to
   SM7150 L3/DRIPS states, and their relation to the android LPM
   `qcom,psci-mode` encoding (shift 4). Plus Moorea APIC/PPTT _UID-space
   confirmation if a perfect-lane CPU-hierarchy restructure is attempted.

## 4. Harness result

`scripts/test-abd-acpi.py` (stdlib): parses DT cpu-map from
`sm7150.dtsi`, pm-cluster levels/modes/shift from `sdmmagpie-pm.dtsi`,
resource tokens (power-domains/supplies/GDSC/RPMHPD) from dtsi+board
(37 tokens); asserts (a) the single whitelist FLD0 + target region in
perfect + no resource tokens outside DT set, (b) zero containers shipped
+ D2/PSCI-id NEGATIVE proofs + DT cluster MPIDR sets, (c) temp merged
compile (perfect snapshot + fragment in `tmp/phase-abd/harness/`)
**iasl 0 errors / 0 warnings, AML produced, 0 duplicate paths**
(274 objects), no PEP0/ABD redeclaration, (d) seed: invented
`XXXX,64` FLD0 field (speed `0x0009`, attrib `0x09`) in a tmp copy is
rejected in-process **and** via CLI subprocess exit 1
(`logs/phase-abd-seed.log`, 1 FAIL line). Main: **RESULT PASS**.

## 5. Integration recipe (perfect-lane owner)

1. Insert `extra-abd.dsl` at `\_SB` level in a71-perfect (or its
   `Scope(\_SB.PEP0)` block) **after** ABD L50-68 and PEP0 L23-48.
   Do not merge with `extra-pep0.dsl`'s PEP0 scopes in one DSDT
   (PEP0-lane overlap already documented in PEP0-AUDIT) — FLD0 itself
   does not collide (extra-pep0 has no FLD0).
2. Writers only when an NFCD/CAMS/CAMF/TSC1-class device actually
   lands in the perfect DSDT: then add `\_SB.ESNL=0x14`/`DBFL=0x17`
   (sister values above), per-device `PGID`/`DBUF` (STAT@0, DVAL@2,
   DEID@24b/160b), `_S1D/_S2D/_S3D=3`, `_PS0/_PS3` with DVAL 0/3 and
   the `If(\_SB.ABD.AVBL)` guard — verbatim sister shape, no new values.
   Resource mapping stays qcpep-private until evidence item 1 lands.
3. SYSM/CLUS only as a perfect-lane restructure (delete flat CPU0-7,
   nest under SYSM.CLUS) **and** only with traced PSCI domain ids
   (evidence item 4); D2 (5900,3000) must be replaced/suppressed
   (no A71 DT level — D1 1260/600 and Cx-off 8467/4562 are the traced
   levels the sister set lacks).
