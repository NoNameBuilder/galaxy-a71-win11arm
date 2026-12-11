# RFS0 `_CRS` + PIL loading audit — NEGATIVE verdict (phase-rfs0)

Lane: replacement parallel ACPI lane O. Host-only, no device.
`acpi/extra-amss-deps.dsl` read-only for this lane (not edited);
`acpi/a71-perfect.dsl`, `acpi/moorea-fixed/`, FD files untouched
(other lanes own them).

**Verdict: NEGATIVE.** No real RFS0 `_CRS` patch is possible on
A71 evidence without inventing an address. The only deliverable
patch, `patches/amss-rfs0-crs.patch`, is comment-only: it
replaces the RFS0 header comment in `extra-amss-deps.dsl` with
the NEGATIVE justification below and changes no ASL. The
sister `_CRS` is an unfilled Qualcomm template whose three
slots read `0xAAAAAAAA`-family constants that are never
assigned; the A71 DT provides **zero** eligible static rmtfs
regions (one size-only, base-0 dynamic node; mainline has no
rmtfs node at all). Proof is programmatic:
`scripts/test-rfs0-acpi.py` → **PASS** (patch applies, DT parse
proof, merged DSDT iasl 0 errors / 0 warnings, 6144-byte AML,
1327-line temp merge). Logs: `logs/phase-rfs0-harness.log`,
`logs/phase-rfs0-iasl.log`, `logs/phase-rfs0-patch-apply.log`.

Regions traced: **154** distinct DT `(base,size)` reg pairs
across the four stock DT sources; **1** rmtfs-semantic node;
**0** eligible static RFS0 regions.

## Sources

| Abbrev | Source |
|---|---|
| surya / a52q | Silicium-ACPI@d95abf4 (`d95abf48088db3ee186d9c218d924fdfecd0673d`) `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`, `Platforms/Samsung/a52q/Decompiled/DSDT.dsl`. Scratch clone in `tmp/phase-rfs0/Silicium-ACPI/` (removed after run; recreate: `git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-rfs0/Silicium-ACPI && git -C tmp/phase-rfs0/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d`) |
| mb | windows_silicon_qcom_moorea@3a2f39b (`3a2f39bc612f648c1e12c6dfa38821229b0e95c7`), sparse checkout in `tmp/phase-rfs0/moorea/`: `Drivers/Cellular/RemoteFS/{Normal,ExternalFS1FS2,ReadOnlyFS1FS2}`, `Drivers/SOC/HexagonLoader`, `Drivers/SOC/Transports`, `Drivers/Subsystems/CombinedSubsystem`, `Drivers/Subsystems/ProtectionDomainServiceRegistry`, `docs/DTs` (filled IDP/QRD DTs). INFs UTF-16LE. `.sys` evidence below is strings-only; no binary executed. |
| ml-dtsi / ml-a71 | local `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` / `sm7150-samsung-a71.dts` |
| and-dtsi / r07 | local `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi` / `arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` |
| live | `/home/signalss/a71/hakios-devices/a71/tmp/live.dts` (stock live FDT dump; audit-only conflict evidence, harness parses stock dtsi sources) |
| drivers | `linux-android/drivers/uio/msm_sharedmem/msm_sharedmem.c`, `linux-mainline/drivers/soc/qcom/rmtfs_mem.c`, `linux-mainline/drivers/remoteproc/qcom_q6v5_pas.c` |

## Sister RFS0 / PILC / TFTP dump

| Node | surya | a52q | Notes |
|---|---|---|---|
| RFS0 | `:39233-39272` HID `QCOM1417`, `_DEP {IPC0}`, `_SUB` alias, `_CRS` 3-slot dummy (below); `Scope _STA` `:39274-39287` (`SOID==0x0194 && PLST==One` → 0 else `0x0B`) | `:50267-50306` identical shape, HID `QCOM0817`; `_STA` `:50308-50321` same codes | No `_DSD` on RFS0 in either (see below) |
| PILC | `:29197-29204` HID `QCOM14DF`, `_STA 0x0F`, no `_DEP`/`_CRS`; `Scope _SUB` `:29636-29647` returns `IDPA7150` if `SOID==0x01EF` | `:40704-40707` HID `QCOM04DF`, no `_STA`; `Scope _SUB` `:41197-41208` returns `IDPA7180` | Header-only in both |
| TFTP | `:29626-29634` HID `QCOM148B`, `_SUB` alias, `_DEP {IPC0}`, no `_CRS` | `:41177-41185` HID `QCOM048B`, same | Header-only in both |
| PDSR | `:29582-29592` HID `QCOM14DC`, `_DEP {PEP0,GLNK,IPC0}`, no `_CRS` | `:41085-41095` HID `QCOM04DC`, same | (for `_DEP`-resolve check) |
| IPC0 / GLNK | IPC0 `:39158-39166` `_DEP {GLNK}`; GLNK `:39168-39208` IRQ `_CRS` | IPC0 `:50192-50200`; GLNK `:50202-50242` | chain context only |

Current A71 fragment (`extra-amss-deps.dsl`, phase-AMSS) already
carries PILC/TFTP/PDSR/IPC0/GLNK headers and RFS0 header-only
(`_DEP {IPC0}`, HID `QCOM1417`, `_SUB` alias). This lane changes
none of that.

### Exactly why the sister RFS0 `_CRS` is dummy (quoted)

surya `:39241-39271` (a52q `:50275-50305` identical):

```asl
Method (_CRS, 0, NotSerialized)
{
    Name (RBUF, ResourceTemplate ()
    {
        Memory32Fixed (ReadWrite, 0x88888888, 0x99999999, _Y01)
        Memory32Fixed (ReadWrite, 0x11111111, 0x22222222, _Y02)
        Memory32Fixed (ReadWrite, 0x33333333, 0x44444444, _Y03)
    })
    CreateDWordField (RBUF, \_SB.RFS0._CRS._Y01._BAS, RMTA)
    CreateDWordField (RBUF, \_SB.RFS0._CRS._Y01._LEN, RMTL)
    CreateDWordField (RBUF, \_SB.RFS0._CRS._Y02._BAS, RFMA)
    CreateDWordField (RBUF, \_SB.RFS0._CRS._Y02._LEN, RFML)
    CreateDWordField (RBUF, \_SB.RFS0._CRS._Y03._BAS, RFAA)
    CreateDWordField (RBUF, \_SB.RFS0._CRS._Y03._LEN, RFAL)
    RMTA = \_SB.RMTB
    RMTL = \_SB.RMTX
    RFMA = \_SB.RFMB
    RFML = \_SB.RFMS
    RFAA = \_SB.RFAB
    RFAL = \_SB.RFAS
    Return (RBUF)
}
```

The template values are overwritten before `Return`, from
`\_SB.RMTB/RMTX/RFMB/RFMS/RFAB/RFAS`, defined once at surya
`:92-97` (a52q `:129-134`):

```asl
Name (RMTB, 0xAAAAAAAA)
Name (RMTX, 0xBBBBBBBB)
Name (RFMB, 0xCCCCCCCC)
Name (RFMS, 0xDDDDDDDD)
Name (RFAB, 0xEEEEEEEE)
Name (RFAS, 0x77777777)
```

Assignment search (whole sister DSDT, and whole Silicium-ACPI
tree): each of the six names occurs **exactly twice** in
surya/a52q — its `Name` definition above and its read in `_CRS`.
Nothing ever assigns them a real base/size (the one extra
tree-wide hit, LG caymanslm `ACPO` at `:44934-44935`, also only
*reads* `RMTB/RMTX` into a package). So at runtime the sister
`_CRS` returns base/len triples
(`0xAAAAAAAA/0xBBBBBBBB`, `0xCCCCCCCC/0xDDDDDDDD`,
`0xEEEEEEEE/0x77777777`): an unfilled template hook, not a
placeholder MMIO map. Copying it would emit nonsense
base/length pairs (`0xBBBBBBBB`-byte windows at `0xAAAAAAAA`).

`_DSD` search: surya/a52q each contain exactly one `_DSD` —
BTNS generic-buttons (surya `:43616`, a52q `:54511`). RFS0,
PILC and TFTP carry no `_DSD` and no firmware-name data on
either sister. There is no traced `_DSD` pattern to adopt.

## DT remoteproc / reserved-memory / rmtfs table

Stock values per task rule; live-vs-overlay conflict preserved
in the last table. Harness parses all four stock files.

### Remoteprocs (PIL load targets)

| Node | Evidence | Memory region | Firmware name |
|---|---|---|---|
| `remoteproc_mpss` (ml) | ml-dtsi `:2577-2612`, compatible `qcom,sm7150-mpss-pas` `:2578`, reg `0x04080000+0x4040` `:2579` (stub `pil_modem: mss@4080000` `:484-486`, `+0x100`); glink-edge modem SPI449 `:2606-2611`; enabled ml-a71 `:1685-1687` | `<&pil_modem_mem>` `:2597` | mainline pas data `modem.mdt`, PAS 4, smem 421, ssctl `0x12` (`qcom_q6v5_pas.c:1181-1196`, binds `:1512`) |
| `pil_modem` (stock android) | and-dtsi `:2619-2643`, compatible `qcom,pil-tz-generic` `:2620`, reg `0x4080000+0x100` `:2621`, `qcom,pas-id <4>` `:2638` | `<&pil_modem_mem>` `:2634` | `qcom,firmware-name = "modem"` `:2633` |
| `remoteproc_adsp` (ml) | ml-dtsi `:2341-2365`, `qcom,sm7150-adsp-pas` `:2342`, reg `0x62400000+0x100` `:2343`; enabled ml-a71 `:1677-1679` | `<&adsp_mem>` `:2344` | android: `qcom,lpass@62400000` pil-tz-generic, PAS 1, firmware `"adsp"` (and-dtsi `:2437-2457`) |
| `remoteproc_cdsp` (ml) | ml-dtsi `:2487-2510`, `qcom,sm7150-cdsp-pas` `:2488`, reg `0x08300000+0x100000` `:2489`; enabled ml-a71 `:1681-1683` | `<&cdsp_mem>` `:2490` | android pil-tz-generic PAS 18, firmware `"cdsp"`, `<&pil_cdsp_mem>` `:2588-2594` |

No `mba_region` / `mpss_region` labels exist in any A71 DT
searched (names are `pil_modem_mem` / `modem_mem`; the Linux
MSS driver's `mba.mbn` image name,
`qcom_q6v5_mss.c:2226ff`, is that driver's constant, not a DT
node). ml-a71 adds no reserved-memory or rmtfs node (only the
three `status = "okay"` enables above).

### Reserved-memory (stock base values)

ml-dtsi `reserved-memory` `:254-380`, 21 reg children;
and-dtsi `:491-660`, 27 children (7 size-only `shared-dma-pool`
alloc-ranges nodes have no `reg`). Region rows that differ
between sources are in the conflict table below; identical rows
(modem-family peers): `hyp 0x85700000+0x600000`,
`xbl_aop 0x85d00000+0x2ff000`, `sec_apps 0x85fff000+0x1000`,
`smem 0x86000000+0x200000`, `cmd_db 0x0c3f000c+0x8` (ml `:259-283`;
and `:496-518`).

**None of these 48 children is rmtfs-semantic** (name, label,
compatible, or reg-names mentioning rmtfs): harness parse proof
in `logs/phase-rfs0-harness.log` (`ml-dtsi rmtfs-semantic=0`,
`and-dtsi` lists only the single node below).

### The one rmtfs node (all sources agree: base 0, size only)

```dts
qcom,rmtfs_sharedmem@0 {            /* and-dtsi:2482-2488 */
    compatible = "qcom,sharedmem-uio";
    reg = <0x0 0x200000>;
    reg-names = "rmtfs";
    qcom,client-id = <0x00000001>;
    qcom,guard-memory;
};
```

Identical in the Moorea BSP's own filled IDP DT
(`mb docs/DTs/sdmmagpie.dts.filled.txt:2469-2475`, reg
`<0x0 0x200000>`) and in the live FDT (`live.dts:3791-3797`).
Mainline ml-dtsi / ml-a71 / r07 contain **zero** rmtfs
mentions (r07 has no rmtfs override; its reserved fragments
@51–@64 only retarget the regions below).

Driver semantics prove base 0 is intentional, not a carveout
address: downstream `msm_sharedmem.c` uses only
`resource_size(clnt_res)` (`:149`), then
`dma_alloc_coherent(...)` (`:174`) allocates the region
dynamically and shares it with MPSS client 1
(`MPSS_RMTS_CLIENT_ID 1`, `:26`; `compatible "qcom,sharedmem-uio"`
`:225-226`). The mainline driver is a different shape again:
`rmtfs_mem.c` needs a `qcom,rmtfs-mem` node resolved through
`of_reserved_mem_lookup()` (`:182-184`, `:310-311`) — i.e. a
child of `reserved-memory` with a static reg — and **no such
node exists in sm7150.dtsi**.

`qcom,memshare` is not an alternative source: and-dtsi
`:786-811` clients 0/2 size 0, client 3 size `0x500000`,
client-id 1, no `reg` anywhere; r07 client_4 (`:4250-4262`:
`memory-region <0x67>`, peripheral `0x2000000`, reserved
`0x4000000`, client-id 3 — then fragment@65 `:8837-8848`
rewrites `memory-region` to `<0x0>`, conflict preserved).
Memshare regions are negotiated allocations, not static regs.

### Stock-vs-live conflict (preserved, not resolved)

Live FDT carries the **base DTB** values (no dtbo applied);
r07 fragments override to the mainline values (ml-dtsi comment
`:285-289` states its addresses are the stock dtbo runtime
values):

| Region | base DTB = live FDT | r07 overlay fragment | mainline ml-dtsi |
|---|---|---|---|
| modem `pil_modem_mem` | `0x8B000000+0x8400000` (and `:532-536`; live `:17776-17781`) | `0x8D000000+0x8C00000` frag@54 `:4135-4141` (symbol `:8293`) | `0x8D000000+0x8C00000` `:376-379` |
| adsp `pil_adsp_mem` | `0x95700000+0x1E00000` (and `:550-554`; live `:17797-17802`) | `0x97F00000+0x2800000` frag@57 `:4159-4165` | same `:304-307` |
| cdsp `pil_cdsp_mem` | `0x93900000+0x1E00000` (and `:544-548`; live `:17790-17795`) | `0x96100000+0x1E00000` frag@56 `:4151-4157` | same `:371-374` |
| `removed_region` | `0x86200000+0x2D00000` (and `:520-524`; live `:17762-17767`) | `0x86200000+0x5600000` frag@52 `:4119-4125` | same `:290-293` |
| `qseecom_mem` | `0x9E400000+0x1400000` (and `:586-590`; live `:17839-17844`) | `0x9E400000+0x2400000` frag@63 `:4207-4213` | same `:355-358` (mainline folds the TA region into this node; and-dtsi `qseecom_ta_mem` is size-only `0x1000000` `:614-620`, r07 frag@51 size `0x2000000` `:4111-4117`) |
| `wlan_msa_mem` | `0x97500000+0x180000` (and `:556-560`) | `0x9A700000+0x180000` frag@58 `:4167-4173` | same `:309-312` |
| rmtfs | `<0x0 0x200000>` (and, live, Moorea IDP) | (absent) | (absent) |

Eligibility is unaffected by this conflict: every variant of
every row is either non-rmtfs or the same base-0 rmtfs node.

## Verdict per element

Eligible RFS0 `_CRS` region := rmtfs-semantic node **and**
nonzero static base **and** nonzero size **and** inside
`reserved-memory` (or mainline `qcom,rmtfs-mem`, which
`of_reserved_mem_lookup` requires). Sister shape needs three
slots (RMT/RFM/RFA); DT supplies zero eligible regions.

| Element | Verdict | Reason |
|---|---|---|
| RFS0 `_CRS` (3 Memory32Fixed) | **NEGATIVE — do not emit** | Sister values are never-assigned `0xAAAA…` constants (quoted above); A71 DT traced regions = 154 pairs, rmtfs-semantic = 1 (base 0, dynamic), eligible = 0. Any emitted base/len would be invented. Patch is comment-only. |
| RFS0 `_DSD` firmware-name data | **NEGATIVE — none exists** | Neither sister has `_DSD` on RFS0/PILC/TFTP (only BTNS `_DSD` in each DSDT). Nothing traced to copy. |
| RFS0 header (`_HID QCOM1417`, `_DEP {IPC0}`, `_SUB`) | **ADAPT (already in fragment)** | Kept as-is by phase-AMSS; Moorea RemoteFS INFs all plain `ACPI\QCOM1417` (`mb Drivers/Cellular/RemoteFS/*/qcremotefs7150.inf:43`). This lane does not edit it. |
| RFS0 `Scope _STA` (SOID/PLST) | **SKIP** | Needs `\_SB.SOID`/`\_SB.PLST`, absent from a71-perfect.dsl; copying breaks or invents. As phase-AMSS. |
| PILC header + `_STA 0x0F` | **ADOPT (already in fragment)** | surya verbatim; Moorea `qcpil7150.inf:44` plain `ACPI\QCOM14DF`. No `_CRS` in either sister — nothing to add. |
| PILC `Scope _SUB` (SOID→`IDPA7150`) | **SKIP** | Returns IDP7150, wrong for SEC07150; `\_SB.SOID` absent. |
| TFTP header (`_DEP {IPC0}`) | **ADOPT (already in fragment)** | surya verbatim; `QcTftpKmdf.inf:34` plain `ACPI\QCOM148B`; no `_CRS` in sisters, no TFTP node in any A71 DT (Windows-side transport). |
| PDSR header | **ADOPT (already in fragment)** | surya verbatim `_DEP {PEP0,GLNK,IPC0}`; harness re-proves resolution. |

Supporting inference (flagged, not proof): surya ships this
exact dummy-`_CRS` DSDT and Mu-Silicium status marks surya
WLAN ✅ / Mobile Data ✅ (`logs/mu-silicium-status-excerpts.txt:58,67`;
a52q WLAN ✅ `:265`, Mobile Data ❌ `:275`). The Moorea
RemoteFS/PIL stack therefore tolerates absent-or-dummy RFS0
resources on at least surya; A71 with *no* `_CRS` (header-only,
current fragment state) is the conservative equivalent.
Whether A71 specifically tolerates it is unproven (no device
test in this lane).

## PIL loading chain on Windows — who loads the modem firmware?

Traced chain (enumeration is solved by phase-AMSS `_DEP`s;
*loading* remains unproven on A71):

1. `qcsubsys` (AMSS, `QCOM141E`) opens three interfaces for the
   AMSS image: TFTP, PIL-TZ, GLINK —
   `qcsubsys7150.inf:402` (`HKR, 0\AMSS, "Interfaces" =
   %GUID_TFTP_INTERFACE%, %GUID_DEVINTERFACE_PIL_TZ%,
   %GUID_DEVINTERFACE_GLINK%`; GUID strings `:498-501`).
2. `qcpil7150.sys` (PILC, `QCOM14DF`) publishes the PIL-TZ
   interface, authenticates/loads subsystem ELF images
   (`SubsystemLoad`, "Tree ELF image authentication failed",
   TZ unlock/define-memory requests by processor ID — strings
   in `mb Drivers/SOC/HexagonLoader/qcpil7150.sys`), and is
   started with a userspace helper (`QcSkExt7150.exe`,
   `qcpil7150.inf:67`). Its memory config comes from the INF
   registry, **not ACPI**: `PilConfig`/`PGCM BaseAddress
   0x8B000000, Size 0xCF00000` and `IMEM 0x146AA000+0x94C`
   (`qcpil7150.inf:100-112`) — IDP7150 values that match **neither**
   A71 variant (base/live `0x8B000000+0x8400000`, r07/mainline
   `0x8D000000+0x8C00000`). Flagged conflict / separate INF gap;
   not fixable from RFS0 `_CRS`.
3. `QcTftpKmdf.sys` (TFTP, `QCOM148B`) is the file transport:
   a TFTP server over the IPC/GLink socket (`tftp_server.c`,
   `\DriverData\Qualcomm\TFTP` strings), by which image files
   reach the loader/modem side. `qcsubsys` likewise resolves
   the WLAN PD firmware through the remote FS path
   `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`
   (`qcsubsys7150.inf:464`, PD `msm/modem/wlan_pd` `:505`).
4. RemoteFS (`qcremotefs7150.sys`, RFS0) serves the modem
   filesystem from HLOS partitions (`/boot/modem_fs1`,
   `/boot/modem_fs2`, `/boot/modem_fsg` strings; QMI
   `qmi_rmtfs_register_service`) — i.e. step 3's
   `\rfs\msm\mpss\...` reads are served through this driver,
   over IPC0/GLink, with the rmtfs shared-memory window
   negotiated dynamically (the base-0 DT node), not mapped
   from an ACPI `_CRS` on any traced SM7150 system.
5. DT/Linux analogue for comparison: `qcom,pil-tz-generic`
   with `qcom,firmware-name = "modem"`, PAS id 4 (and-dtsi
   `:2633-2638`); mainline PAS driver loads `modem.mdt` into
   `pil_modem_mem` (above). On Windows the equivalent
   `MBA`/`modem.mdt` *fetch* path (TFTP file request vs PIL
   driver reading the HLOS filesystem directly) is **not
   traced to A71 success** — no sister evidence names the
   exact file source, and the PGCM registry mismatch (step 2)
   means the Moorea PIL config as shipped does not describe
   A71 memory. **PIL/TZ loading on A71/Windows: unproven.**

## Integration steps (for the merge agent)

1. Apply the patch to `acpi/extra-amss-deps.dsl` *before*
   merging fragments into `a71-perfect.dsl`:
   `git apply -p1 patches/amss-rfs0-crs.patch` from the repo
   root (verified clean by `git apply` and by `patch -p1` on
   temp copies, `logs/phase-rfs0-patch-apply.log`). Comment-only;
   no AML change.
2. Merge order unchanged (phase-AMSS): wlan fragment, then
   deps fragment, inside `Scope (\_SB)`.
3. Re-run `python3 scripts/test-rfs0-acpi.py` → expect PASS,
   `VERDICT: NEGATIVE`, iasl 0 errors.
4. Do **not** add RFS0 `_CRS`/`_DSD`, the sister dummy template,
   or the SOID/PLST `_STA` without new traced evidence.
   Revisit only if a static 3-region RMT/RFM/RFA carveout map
   (or a Windows-side rmtfs allocation contract) is traced
   from firmware — the TODO is recorded in the patch comment.
5. Separate follow-ups (not this lane): PIL PGCM registry
   values for A71 (INF `SubsysReg_7150`), RemoteFS variant
   choice (Normal vs ExternalFS1FS2 vs ReadOnlyFS1FS2 — all
   three INFs bind plain `QCOM1417`; packaging decision), and
   an on-device PIL/TFTP loader test.

## Harness result

`scripts/test-rfs0-acpi.py` (stdlib): temp merged DSDT =
snapshot copy of `a71-perfect.dsl` (1043 lines used) +
`extra-wlan-bt.dsl` + temp copy of `extra-amss-deps.dsl` with
`amss-rfs0-crs.patch` applied → 1327 lines → iasl **0 errors,
0 warnings**, 67 remarks (sister-style `Name`-in-method etc.
from a71-perfect/wlan fragments), **6144-byte AML**.
Assertions PASS: patch applies; DT sources exist; 154 DT reg
pairs parsed; ml-dtsi 21 reserved children / 0 rmtfs-semantic,
and-dtsi 27 children / 1 rmtfs-semantic (`:2482`,
`(0x0, 0x200000)`, ineligible), r07/ml-a71 0 semantic;
eligible = 0; duplicate Device names = 0 (53 defs); PDSR
`{PEP0,GLNK,IPC0}` / TFTP `{IPC0}` / RFS0 `{IPC0}` resolve;
PILC present; SEC07150 present. Exit 0. Scratch clones in
`tmp/phase-rfs0/` removed after run.
