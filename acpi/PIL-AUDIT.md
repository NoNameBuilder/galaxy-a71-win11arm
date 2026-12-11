# PIL PGCM region adjudication — winner `0x8D000000+0x8C00000` (phase-pil)

Lane: replacement parallel ACPI/INF lane U. Host-only, no device.
No DSL fragment, FD file, or other lane's script/patch edited.
Deliverables: `patches/moorea-pil-pgm.patch`,
`scripts/test-pil-regions.py`, this audit, `logs/phase-pil-*.log`.

**Winner: modem `0x8D000000 + 0x8C00000`**, from (a) stock downstream
A71 EUR r07 overlay fragment@54, corroborated by (b) mainline and
(c) hakios PILDxe cfg. Loser preserved: base-DTB
`0x8B000000+0x8400000`. Moorea PGCM `0x8B000000+0xCF00000` matches
**neither** (harness parse proof, below).

Patch verified: applies to temp decoded Moorea copies, patched lines
carry winner strings, UTF-16LE+BOM round-trip OK
(`logs/phase-pil-inf.log`, sha256
`d476fad2ac1673e0976357e9602ab94e0aa9a501ba8bc4c4113359b445595bf5`).
Harness `scripts/test-pil-regions.py` → **PASS** exit 0
(`logs/phase-pil-harness.log`); seed run
`--seed-corrupt` (winner size corrupted in temp INF) → **FAIL**
exit 1 (`logs/phase-pil-seed.log`). Final `phase-pil-inf.log` is the
clean (non-seed) run.

## Sources

| Abbrev | Source |
|---|---|
| and-dtsi / r07 | `LineageOS/android_kernel_samsung_a71@1ba7a90fd164cd9e1137d72e63949178e73afc51` shallow clone in `tmp/phase-pil/android_kernel_samsung_a71/` (removed after run; recreate: `git clone --depth 1 https://github.com/LineageOS/android_kernel_samsung_a71 tmp/phase-pil/android_kernel_samsung_a71 && git -C tmp/phase-pil/android_kernel_samsung_a71 checkout 1ba7a90fd164cd9e1137d72e63949178e73afc51`). Files: `arch/arm64/boot/dts/qcom/sdmmagpie.dtsi`, `arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`. Local `/home/signalss/a71-mainline/linux-android` (HEAD `c8f7691c7ad8`) carries identical values/line numbers (harness default run uses it, PASS). |
| ml-dtsi / ml-a71 | local `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` / `sm7150-samsung-a71.dts` (no `.git` in that tree; commit not available, path-cited). |
| hakios | local `/home/signalss/a71/hakios-devices` branch `devices` @ `9e2e6e7b` (present, no clone needed). Region evidence is the PILDxe cfg `a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/uefipil.cfg`, **not** `a71/dts/a71.dts` (that file only includes `sm7150.dtsi` + two memory nodes, :1-26, no PIL regions). |
| mb | `Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f648c1e12c6dfa38821229b0e95c7` shallow clone in `tmp/phase-pil/moorea/` (removed after run). INFs UTF-16LE. `.sys` evidence strings-only. |

## Evidence hierarchy (applied explicitly)

1. **(a) stock downstream** — closest to shipped BL/DXB1 device.
   Within (a), the **EUR r07 overlay wins over the base dtsi**: a
   DTBO fragment's `reg` replaces the base node's `reg` at runtime,
   and r07 is the A71-EUR-specific overlay (symbol table r07:8293
   `pil_modem_mem = "/fragment@54:target:0"`). Mainline states the
   same rule in-tree (ml-dtsi:285-289: addresses use "the stock dtbo
   runtime values (fragments @52-@64), not the base-DTB ones, so
   PIL/TZ firmware loads land where the secure world expects").
2. **(b) mainline** `sm7150.dtsi` — used only where (a) is silent;
   here it agrees with (a)-r07.
3. **(c) hakios XNU/PILDxe cfg** — lowest: the XNU loader chose its
   own regions and may differ; used as corroboration only. Here it
   also agrees with (a)-r07.

Application: (a) contains two candidate values (base vs r07). The
overlay rule picks r07 `0x8D000000+0x8C00000`. (b) and (c) agree, so
the task's "(a) vs (b) disagree → pick (a)" branch does not trigger;
the internal (a) conflict is preserved below with variant risk
(section "Unresolved"). No value was tie-broken by (b)/(c).

## (a) Stock downstream — reserved-memory + PIL nodes

`sdmmagpie.dtsi` `reserved_memory: reserved-memory` :491-493
(`#address-cells=<2>`, `#size-cells=<2>`). Base-DTB values:

| Node | Line | reg |
|---|---|---|
| `removed_region@86200000` | :520-524 | `0x86200000+0x2D00000` |
| `pil_modem_mem: modem_region@8b000000` | :532-536 | **`0x8B000000+0x8400000`** (loser) |
| `pil_cdsp_mem: cdsp_regions@93900000` | :544-548 | `0x93900000+0x1E00000` |
| `pil_adsp_mem: pil_adsp_region@95700000` | :550-554 | `0x95700000+0x1E00000` |

No `mpss_region`/`mba_region`-labelled nodes exist in (a); the modem
label is `pil_modem_mem` / `modem_region`.

PIL/remoteproc consumers (base dtsi, node start lines as printed):

| Subsystem | Node | Evidence | memory-region |
|---|---|---|---|
| ADSP | `qcom,lpass@62400000` :2437 | `qcom,pil-tz-generic` :2438, `qcom,pas-id=<1>` :2451, `qcom,firmware-name="adsp"` :2456 | `<&pil_adsp_mem>` :2457 |
| CDSP | turing pil-tz-generic (pas-id 18) | `qcom,pas-id=<18>` :2588, `qcom,firmware-name="cdsp"` :2593 | `<&pil_cdsp_mem>` :2594 |
| MPSS/modem | `pil_modem: qcom,mss@4080000` :2619 | `qcom,pil-tz-generic` :2620, `qcom,firmware-name="modem"` :2633, `qcom,pas-id=<4>` :2638 | `<&pil_modem_mem>` :2634 |

`sm7150-sec-a71-eur-overlay-r07.dts` fragments (all `target=<0xffffffff>`,
`__overlay__` reg replaces the base node):

| Fragment | Lines | reg | Symbol (r07:8290s) |
|---|---|---|---|
| @52 `removed_region` | :4119-4125, reg :4123 | `0x86200000+0x5600000` | :8291 |
| @54 `pil_modem_mem` | :4135-4141, reg :4139 | **`0x8D000000+0x8C00000`** (winner) | :8293 |
| @56 `pil_cdsp_mem` | :4151-4157, reg :4155 | `0x96100000+0x1E00000` | :8295 |
| @57 `pil_adsp_mem` | :4159-4165, reg :4163 | `0x97F00000+0x2800000` | :8296 |

## (b) Mainline

`sm7150.dtsi` `reserved_memory: reserved-memory` :254; comment
:285-289 quoted above. Values:

| Node | Lines | reg |
|---|---|---|
| `removed_region: removed_mem: removed@86200000` | :290-293 | `0x86200000+0x5600000` (= r07 @52) |
| `pil_adsp_mem: adsp_mem: adsp@97f00000` | :304-307 | `0x97F00000+0x2800000` (= r07 @57) |
| `pil_cdsp_mem: cdsp_mem: cdsp@96100000` | :371-374 | `0x96100000+0x1E00000` (= r07 @56) |
| `pil_modem_mem: modem_mem: modem@8d000000` | :376-379 | **`0x8D000000+0x8C00000`** (= r07 @54) |

Consumers: `remoteproc_adsp` (`qcom,sm7150-adsp-pas` :2342,
`memory-region=<&adsp_mem>` :2344), `remoteproc_cdsp`
(`qcom,sm7150-cdsp-pas` :2488, `<&cdsp_mem>` :2490),
`remoteproc_mpss` (`qcom,sm7150-mpss-pas` :2578,
`<&pil_modem_mem>` :2597, glink-edge modem :2606-2611); stub
`pil_modem: mss@4080000` :484-486. `sm7150-samsung-a71.dts` adds no
reserved-memory (enables the three remoteprocs :1677-1687).

## (c) hakios PILDxe cfg

`uefipil.cfg`: `[RETAIL]` :22, `[AUTO]` :35 (both allowlist-only /
empty by design, :23-38), `[ADSP]` :56-64 (`ResvMemoryStart
0x97f00000` :61, `ResvMemorySize 0x2800000` :62),
`[CDSP]` :66-74 (`0x96100000` :71, `0x1e00000` :72),
`[MODEM]` :76-84 (`0x8d000000` :81, `0x8c00000` :82). All three
equal the r07/mainline (dtbo-runtime) values. Conflict preserved:
`a71/board.dts:87-96` warns the stock tree says ADSP
`0x95700000+0x1e00000` but "the bootloader relocates the region"
(live tree `0x97f00000+0x2800000`) — i.e. even the r07 values may
not be the final runtime map on every unit/boot path.

## (d) Moorea BSP INFs — every PGCM/region registry value

Full-tree scan (all `*.inf`, decoded UTF-16LE) for
`PGCM|BaseAddress|PilConfig|SubsystemLoad|MemoryAddress|MemoryReservation|MemoryAlignment`
plus region-size literals. PGCM occurs in exactly one INF.

| INF | HID / Models (encoding) | Region registry values (current) |
|---|---|---|
| `Drivers/SOC/HexagonLoader/qcpil7150.inf` (148 lines) | :44 plain `ACPI\QCOM14DF` (single line, no `&SUBSYS_` variants) | `[SubsysReg_7150]` :98; `HKR, PGCM, BaseAddress, 0x8B000000` :107; `HKR, PGCM, Size, 0xCF00000` :108; `HKR, IMEM, BaseAddress 0x146AA000 / Offset 0x94C` :111-112. Wired by `Addreg = PILACL, SubsysReg_common, SubsysReg_7150` :51. |
| `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` (127 lines) | :46-51 `&SUBSYS_IDP07150`/`&SUBSYS_QRD07150` ×3 devices (AMSS `DEV_141E`, PIL `DEV_14DF`, PDSR `DEV_14DC`) | `[SubsysReg_common]` `SubsystemLoad\MODEM, MemoryAlignment 0x400000` :77; `[SubsysReg_7150]` `MemoryAddress 0x8B000000` :81; `[SubsysReg_MSM]` `MemoryReservation 0x8400000` :85. Wired :73. |
| `Extensions/HexagonLoader/qcpilEXT7150.inf` (68 lines) | :31-34 `DEV_14DF&SUBSYS_IDP07150/IDPA7150/QRD07150/QRDA7150` | :42-46 alignments (MBA/WCNSS/IPA `0x100000`, VENUS 0, GFXSUC `0x1000`); reservations: WCNSS `0x180000` :50, VENUS `0x500000` :52, IPA `0x100000` :54, GFXSUC `0x5000` :56. No addresses. |
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf` | :132-135 ADSP `DEV_141D&SUBSYS_*` (4), :136-139 PIL (4), :140-143 PDSR (4) | :173 `SubsystemLoad\ADSP, MemoryAlignment 0x100000`; :177 `MemoryReservation 0x1E00000`. No address. |
| `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf` | :103-106 CDSP `DEV_1423&SUBSYS_*` (4), :107-110 PIL (4), :111-114 PDSR (4) | :149 `SubsystemLoad\CDSP, MemoryAlignment 0x100000`; :153 `MemoryReservation 0x1E00000`. No address. |
| `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | :55-59/:73-77 AMSS `&SUBSYS_IDP07150/QRD07150/IDPA7150/QRDA7150`+plain; ADSP/CDSP/SPSS plain :46-52/:64-70 | No region addresses/sizes. :402 `0\AMSS "Interfaces" = TFTP, PIL_TZ, GLINK` (loading chain, not a region). |

Moorea's own filled DTs agree with the base map, not with PGCM size:
`docs/DTs/sdmmagpie.dts.filled.txt` :534-537 modem
`0x8B000000+0x8400000`, :546-549 cdsp `0x93900000+0x1E00000`,
:552-555 adsp `0x95700000+0x1E00000` (same in `sdmmagpiep-idp`,
`-qrd`, `-atp`, `-rumi` variants). No Moorea DT or INF contains
`0xCF00000` or `0x8D000000` for the modem.

## Truth table + overlap (harness-parsed, `logs/phase-pil-harness.log`)

| Candidate | (base,size) | End | In parsed DT set? |
|---|---|---|---|
| Moorea PGCM (current INF) | `0x8B000000+0xCF00000` | `0x97F00000` | **NONE** — matches no reserved node in any source |
| Winner: r07 @54 = ml-dtsi = hakios [MODEM] | `0x8D000000+0x8C00000` | `0x95C00000` | r07 `pil_modem_mem -> fragment@54` (line 4138); ml `modem_mem: modem@8d000000` (line 376) |
| Loser: base sdmmagpie DTB | `0x8B000000+0x8400000` | `0x93400000` | and-dtsi `pil_modem_mem: modem_region@8b000000` (line 532) |

Overlaps: PGCM∩winner = `0x8C00000` (winner ⊂ PGCM window);
PGCM∩loser = `0x8400000` (loser ⊂ PGCM window);
winner∩loser = `0x6400000` (`[0x8D000000,0x93400000)`).
Parsed counts: and-dtsi 20 reg pairs, r07 22 fragment pairs,
ml-dtsi 21 pairs (size-only shared-dma-pool nodes excluded).

## Provenance of `0x8B000000+0xCF00000` (losing value)

- **Base `0x8B000000`: traced.** It is the generic sdmmagpie
  IDP/QRD/ATP/RUMI base-DTB modem address (Moorea filled DTs above;
  stock and-dtsi:532; ext_mpss INF:81). Not A71-EUR runtime.
- **Size `0xCF00000`: untraced.** Occurs only at qcpil7150.inf:108
  in the whole Moorea tree; equals no reserved node's size in (a),
  (b), (c), or Moorea DTs. End `0x97F00000` coincides with r07 ADSP
  start / r07 CDSP end; in the *base* map it spans the contiguous
  run modem(`0x8B-0x934`)+video(`0x934-0x939`)+cdsp(`0x939-0x957`)
  +adsp(`0x957-0x975`) plus `0xA00000` slack — consistent with a
  PIL loader pool sized for the IDP7150 generic map, but this is a
  hypothesis, not traced evidence (see Unresolved).
- **PGCM semantics:** `qcpil7150.sys` strings contain only
  `PGCM`/`BaseAddress`/`Size`/`PILConfig` registry names near
  `SubsystemLoad`/`MemoryReservation`/`MemoryAddress` (:25e68
  region in strings dump); no string labels PGCM as modem-only or
  as a multi-subsystem pool. Patch follows the predecessor framing
  (RFS0-AUDIT.md:254-259: PGCM = PIL memory config, IDP7150 values
  matching neither A71 variant) and this lane's instruction.
  Integration must confirm PGCM semantics before applying to a
  device image (see Unresolved #3).

## ADSP/CDSP check (audit only — no patch)

| Subsystem | Moorea INF value | Base DT (a) | r07/ml/hakios (winner map) | Verdict |
|---|---|---|---|---|
| ADSP | ext_adsp:177 reservation `0x1E00000`, no address | `0x95700000+0x1E00000` (size matches) | `0x97F00000+0x2800000` (size differs) | **Mismatch vs winner map** — size stale if r07 map applies; no address to patch. Follow-up lane. |
| CDSP | ext_cdsp:153 reservation `0x1E00000`, no address | `0x93900000+0x1E00000` | `0x96100000+0x1E00000` (size matches, base differs) | Size OK under both maps; address absent (PIL/TZ-assigned). No action. |
| WCNSS (info) | qcpilEXT:50 reservation `0x180000`, no address | `wlan_msa 0x97500000+0x180000` | `0x9A700000+0x180000` (r07 @58) | Size OK both maps. |

Same treatment would patch ext_adsp reservation
`0x1E00000→0x2800000` **only** under a separate ADSP lane decision;
not done here (audit only, per task).

## Patch (`patches/moorea-pil-pgm.patch`, decoded-text diff form)

Same form as `patches/moorea-amss-subsys.patch` (decoded UTF-16LE
text; apply to decoded copy, re-encode UTF-16LE+BOM/CRLF to ship):

1. `Drivers/SOC/HexagonLoader/qcpil7150.inf` :107-108 — PGCM
   `BaseAddress 0x8B000000→0x8D000000`, `Size 0xCF00000→0x8C00000`.
   **Value-change only**: this INF's Models pattern is plain
   `ACPI\QCOM14DF` (:44), no `&SUBSYS_` line exists to duplicate,
   so no SEC07150 line is added (task condition not met here).
2. `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` — MODEM
   `MemoryAddress 0x8B000000→0x8D000000` (:81),
   `MemoryReservation 0x8400000→0x8C00000` (:85), plus
   `&SUBSYS_SEC07150` duplicates after each `&SUBSYS_IDP07150`
   Models line (:46 AMSS, :48 PIL, :50 PDSR). Pattern justification:
   this INF *does* carry SUBSYS Models lines, and sister project
   patches (`moorea-a71-subsys.patch`, `moorea-amss-subsys.patch`)
   establish IDP07150→SEC07150 duplication (MSM lines only; this
   file has no APQ/NMODEM lines to avoid). Without the SEC lines
   the ext values can never bind an SEC07150 device.

Verified: `git apply` (abs path) on temp decoded copies exit 0;
grep shows PGCM :107-108 and MODEM :84/:88 (post-shift) winner
strings; 3× `SUBSYS_SEC07150`; UTF-16LE+BOM round-trip preserves
strings (`logs/phase-pil-inf.log`).

## Integration steps

1. Apply patch to decoded copies of the two INFs in the Moorea tree
   (or extend `scripts/patch-moorea-infs.py` TARGETS/special-case —
   that script is another lane's; do not edit it here). Re-encode
   UTF-16LE+BOM, preserve CRLF, re-sign catalogs as usual for BSP.
2. Note the AMSS-lane special-case (`AMSS-AUDIT.md` qcsubsys
   section) must also cover `qcsubsys_ext_mpss7150.inf` if the
   script path is chosen instead of direct patch application;
   this patch's 3 SEC lines overlap that future script change for
   this file — apply one, not both.
3. Re-run: `python3 scripts/test-pil-regions.py --moorea <tree>`
   (defaults: local a71-mainline DTs + hakios cfg; clone args per
   harness docstring for pinned commits) → expect PASS exit 0.
   Seed check: `--seed-corrupt` → expect FAIL exit 1.
4. Wire PILC/AMSS `_SUB = SEC07150` in the DSDT (fragment gap:
   `extra-amss-deps.dsl` PILC has HID+`_STA` only, no `_SUB`) or
   the extension INF stays inert — base plain-HID PGCM values
   (step 1) apply regardless.
5. Confirm PGCM semantics (Unresolved #3) and run an on-device
   PIL/TZ load test before claiming modem start. TZ auth mechanics
   out of scope here.

## Unresolved / variant risk (preserved, not resolved)

1. **Base vs r07 (regional/overlay variant risk).** Winner assumes
   the A71 EUR r07 dtbo is applied (shipped configuration).
   Units/boot paths that run the base DTB without dtbo — or a
   different regional overlay revision — see the loser map
   `0x8B000000+0x8400000` (and different ADSP/CDSP neighbours).
   RFS0-AUDIT.md preserves the related live-FDT-vs-overlay conflict
   (`live.dts` carrying base values); hakios `board.dts:87-96`
   further notes bootloader relocation of ADSP. Mitigation: none
   in INF form (one static value); device test per-region needed.
2. **(a) vs (b)/(c) agreement is total** for the modem (r07 = ml =
   hakios), so no hierarchy tie-break was exercised; if a future
   ml-dtsi revision moves the region, (a)-r07 still wins per
   hierarchy.
3. **PGCM pool hypothesis.** If PGCM is a multi-subsystem loader
   pool (base-map contiguous run modem..adsp ends `0x97500000`,
   PGCM ends `0x97F00000`), sizing it to the modem region alone
   (`0x8C00000`, ending `0x95C00000`) could starve ADSP/CDSP/WCNSS
   loads that lacked explicit addresses in their ext INFs. The
   ext_mpss MODEM MemoryAddress patch is correct under either
   reading; the PGCM size change is the risky half. Confirm in
   `qcpil7150.sys` disassembly (not done here) before device use.
4. **Ext INF binding.** Until DSDT `_SUB` wiring exists, ext_mpss
   SEC lines are inert (harmless).
5. **Loading itself unproven** (TZ authentication, TFTP transport,
   RFS0 windows) — region correctness only, per task scope.

## Harness

`scripts/test-pil-regions.py` (stdlib): brace-stack DTS parse
(ancestor cells, 2/2 fallback for overlay fragments), symbol-table
resolution for r07, overlap table for the 3 candidates, winner-in-
named-node assertion (prints `pil_modem_mem -> fragment@54`,
`modem_mem: modem@8d000000`), hakios cfg parse, temp-copy patch
apply + winner-string assertions on PGCM/MODEM lines, UTF-16LE
round-trip, built-in seed self-check; `--seed-corrupt` corrupts the
temp PGCM size → FAIL exit 1. Logs: `logs/phase-pil-harness.log`
(PASS), `logs/phase-pil-seed.log` (FAIL, expected),
`logs/phase-pil-inf.log` (patch apply + grep), plus
`logs/phase-pil-extract.log` (raw evidence dump). Scratch clones in
`tmp/phase-pil/` removed at end of lane.
