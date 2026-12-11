# PIL ext INF SEC07150 completion — ADSP/CDSP/qcpilEXT (phase-pilext)

Lane: replacement parallel lane AQ. Host-only, no device.
No DSL fragment, FD file, other patch, or staging file edited
(`scripts/stage-drivers.py` / `out/driver-manifest.json` are
AO-lane files, landed concurrently; read-only list check only
— see Integration).
Deliverables: `patches/moorea-pil-ext-subsys.patch`,
`scripts/test-pil-ext.py`, this audit, `logs/phase-pilext-*.log`.

**Verdict: patch ready.** 7 `&SUBSYS_SEC07150` Models lines added
(qcpilEXT ×1, ext_adsp ×3, ext_cdsp ×3), each an immediate twin
after its `&SUBSYS_IDP07150` line — the exact duplication pattern
of `patches/moorea-pil-pgm.patch` (which did the same for
ext_mpss AMSS/PIL/PDSR). Exactly **one** region value corrected:
ext_adsp `MemoryReservation 0x1E00000 → 0x2800000` (DT ADSP size).
Harness `scripts/test-pil-ext.py` → **PASS** exit 0, 42 checks
(`logs/phase-pilext-harness.log`); `--seed-corrupt` → **FAIL**
exit 1, 2 checks (`logs/phase-pilext-seed.log`). Patch sha256
`6db013cdf3b07a8302692523c9b4abd8ca68954b91877ec97ec6867a65287422`.

Sources: Moorea BSP shallow clone
`Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f648c1e12c6dfa38821229b0e95c7`
in `tmp/phase-pilext/moorea/` (removed after run; recreate:
`git clone --depth 1 https://github.com/Project-Aloha/windows_silicon_qcom_moorea tmp/phase-pilext/moorea && git -C tmp/phase-pilext/moorea checkout 3a2f39b`;
harness re-clones automatically if absent). DT:
local `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`.
Raw quotes: `logs/phase-pilext-extract.log`.

## Inventory (full-tree decode scan, 109 INFs)

Scan method: every `*.inf` decoded (UTF-16LE), searched for
`DEV_14DF`, `QCOM14DF`, `PGCM`, `PIL_Device_Ext`, `qcpil*`
filenames. Filename glob `pil|ext` alone matches 23 files
(mostly unrelated `*ext*` INFs: timer/PMIC/audio/BT/cellular
extensions) — none of those contains a PIL-device binding.

PIL-related INFs found: **5** — 2 `qcpil*` filenames, 4
`DEV_14DF`/`PIL_Device_Ext`-bearing ext INFs, 1 plain-HID base.
`PGCM` occurs in exactly 1 INF (base). All INFs UTF-16LE+BOM/CRLF;
line numbers below are decoded-text.

| INF | HID / Models before | SEC07150 after patch | Region registry keys before → after | DT source |
|---|---|---|---|---|
| `Drivers/SOC/HexagonLoader/qcpil7150.inf` (148 lines) | :44 plain `ACPI\QCOM14DF`, **0 SUBSYS lines** (negative) | none — plain-HID binding, no SUBSYS line exists to duplicate | `PGCM BaseAddress 0x8B000000` :107, `Size 0xCF00000` :108 → **unchanged here** (winner values via `moorea-pil-pgm.patch`) | modem winner `0x8D000000+0x8C00000` (PIL-AUDIT) |
| `Extensions/HexagonLoader/qcpilEXT7150.inf` (68) | :31-34 `DEV_14DF&SUBSYS_IDP07150/IDPA7150/QRD07150/QRDA7150` (PIL only) | **+1** :32 `DEV_14DF&SUBSYS_SEC07150` after IDP :31 | alignments MBA/WCNSS/VENUS/IPA/GFXSUC :42-46; reservations WCNSS `0x180000` :50, VENUS `0x500000` :52, IPA `0x100000` :54, GFXSUC `0x5000` :56 → **all unchanged** (no ADSP/CDSP keys: count 0) | — (no ADSP/CDSP keys to correct) |
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf` (479) | ADSP `DEV_141D` :132-135, PIL `DEV_14DF` :136-139, PDSR `DEV_14DC` :140-143 (each IDP/IDPA/QRD/QRDA) | **+3**: `DEV_141D` :133, `DEV_14DF` :138, `DEV_14DC` :143 (each after its IDP line) | `[PIL_Reg_common]` `SubsystemLoad\ADSP MemoryAlignment 0x100000` :173; `[PIL_Reg_MSM]` `MemoryReservation 0x1E00000` :177 → **`0x2800000`** (only correction). Wired via `[PIL_Device_Ext.NT.HW] Addreg = PIL_Reg_common, PIL_Reg_MSM` :169-170. **No `MemoryAddress` key** (count 0) | `sm7150.dtsi:304-307` `adsp@97f00000 <0 0x97f00000 0 0x2800000>`; hakios `uefipil.cfg:56-62` agrees exact |
| `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf` (353) | CDSP `DEV_1423` :103-106, PIL `DEV_14DF` :107-110, PDSR `DEV_14DC` :111-114 (each ×4) | **+3**: `DEV_1423` :104, `DEV_14DF` :109, `DEV_14DC` :114 | `[PIL_Reg_MSM]` `SubsystemLoad\CDSP MemoryReservation 0x1E00000` :153 → **unchanged** (already == DT size). Alignment `0x100000` :149. **No `MemoryAddress` key** (count 0) | `sm7150.dtsi:371-374` `cdsp@96100000 <0 0x96100000 0 0x1e00000>`; hakios `uefipil.cfg:66-72` agrees exact |
| `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` (127) | :46-51 AMSS `DEV_141E`/PIL `DEV_14DF`/PDSR `DEV_14DC` × IDP/QRD (baseline) | already done by `moorea-pil-pgm.patch` (+3) — **not re-patched here** (disjoint files) | MODEM addr/resv winner values via pil-pgm patch | modem winner (PIL-AUDIT) |

## Region corrections — per INF, modem-pattern test

Modem fix pattern (`moorea-pil-pgm.patch`): correct an **existing**
`MemoryAddress` to the DT base and an **existing**
`MemoryReservation` to the DT size, only where the current value
mismatches the winner (r07-overlay/mainline/hakios) map.

- **ext_adsp: CORRECTED (1 value).** `MemoryReservation 0x1E00000`
  = stock-base DT size (`sdmmagpie.dtsi:550-554`
  `0x95700000+0x1E00000`, pre-overlay loser) ≠ winner size
  `0x2800000` → patched to `0x2800000`. Direct analogue of the
  MODEM reservation fix (`0x8400000` base size → `0x8C00000`
  winner size). No `MemoryAddress` key exists — none invented
  (address correction has no key to apply to; PIL/TZ assigns).
- **ext_cdsp: NO CHANGE.** `MemoryReservation 0x1E00000` already
  equals DT size under both winner and base maps (base differs
  only in base address, `0x93900000`, and there is no address key).
- **qcpilEXT: NO CHANGE.** Carries no ADSP/CDSP keys at all
  (harness negative: count 0 before and after). Its other
  reservations (WCNSS/VENUS/IPA/GFXSUC) are outside ADSP/CDSP
  scope and byte-unchanged (harness collateral assert).
- **base qcpil7150: NO CHANGE here.** PGCM pair already corrected
  by `moorea-pil-pgm.patch`; re-patching would conflict.

DT ground truth re-verified locally (not re-derived from scratch;
MEMMAP-FW-AUDIT §1, `acpi/MEMMAP-FW-AUDIT.md:27-55`): ADSP
`0x97F00000+0x2800000` (`sm7150.dtsi:304-307`, hakios cfg
`uefipil.cfg:61-62`), CDSP `0x96100000+0x1E00000`
(`sm7150.dtsi:371-374`, cfg `:71-72`) — hakios vs DT **agree
exact** for both; stock-base conflicts preserved above, not used.
Corrected ADSP reservation is consistent with the FD heap-split
Reserv segment `0x97F00000+0x2800000` (MEMMAP-FW-AUDIT §2).

## Bind verdict per subsystem

Binding mechanics (PILC-AUDIT): base INF binds by plain HID;
extension INFs bind only via `&SUBSYS_<value>` hardware IDs
generated when the ACPI device carries `_SUB`.

| Subsystem / section | Verdict |
|---|---|
| Modem (ext_mpss) | **DONE** by `moorea-pil-pgm.patch` (SEC ×3 + winner MODEM addr/resv). Untouched here. |
| PIL ext-generic (qcpilEXT `PIL_Device_Ext`) | **SEC added.** Binds once PILC carries `_SUB=SEC07150` (`patches/amss-pilc-subsys.patch`; PILC-AUDIT). Registers MBA/WCNSS/VENUS/IPA/GFXSUC load params. |
| ADSP via PIL (ext_adsp `PIL_Device_Ext` → `PIL_Reg_*`) | **SEC added (DEV_14DF line).** With PILC `_SUB`, registers ADSP alignment + **corrected** reservation `0x2800000`. This is the load-bearing ADSP line today. |
| CDSP via PIL (ext_cdsp `PIL_Device_Ext` → `PIL_Reg_*`) | **SEC added (DEV_14DF line).** With PILC `_SUB`, registers CDSP alignment + reservation `0x1E00000` (already DT size). |
| PDSR sections in ext_adsp/ext_cdsp (`DEV_14DC`) | **SEC added.** PDSR ACPI device already carries `_SUB` alias (`extra-amss-deps.dsl:79`) → bindable today, same as PDSR in ext_mpss under pil-pgm patch. |
| ADSP own device (`DEV_141D`, `SUBSYS_Device_ADSP_ext`) / CDSP own device (`DEV_1423`, `SUBSYS_Device_CDSP_ext`) | **SEC added, still inert today.** No ACPI device with HID `QCOM141D`/`QCOM1423` exists in any DSL (grep 0 across `a71.dsl`, `a71-perfect.dsl`, `extra-*.dsl`) → no device can match. Lines mirror the IDP pattern for when a DSL lane adds those devices (+`_SUB`); not claimed bindable now. |
| Base driver (qcpil7150, plain HID) | **Negative — no SEC line needed/possible.** Binds by `ACPI\QCOM14DF` regardless of `_SUB`; PGCM values come from pil-pgm patch. |

## Patch (`patches/moorea-pil-ext-subsys.patch`)

Decoded-text unified diff (same form as `moorea-pil-pgm.patch`:
LF headers, CRLF content lines; apply to decoded copies,
re-encode UTF-16LE+BOM/CRLF to ship). 3 files, 7 SEC insertions
+ 1 value change, nothing else (harness collateral asserts:
non-Models lines byte-identical except the ADSP reservation).

Verified: `git apply --whitespace=nowarn` **and** `patch -p1`
both exit 0 on fresh CRLF decoded copies; decode grep shows
1/3/3 SEC lines and ADSP reservation `0x2800000`
(`logs/phase-pilext-patch-apply.log`,
`logs/phase-pilext-patch-gen.log`).

## Integration recipe

1. **INF application:** decode the 3 INFs UTF-16LE→text
   (preserve CRLF), `git apply patches/moorea-pil-ext-subsys.patch`
   (or `patch -p1`), re-encode UTF-16LE+BOM/CRLF, re-sign
   catalogs. File set is **disjoint** from
   `patches/moorea-pil-pgm.patch` (base + ext_mpss) → order
   between the two patches is irrelevant; both are required.
2. **staging script (AO lane — exact update):**
   `scripts/stage-drivers.py` landed concurrently during this
   lane (not edited here); its explicit `PATCHES` list
   (`scripts/stage-drivers.py:41-45`) currently ends with
   `"patches/moorea-pil-pgm.patch",` and does **not** yet
   include this patch. AO/integrator must add exactly one
   line after it:
   `"patches/moorea-pil-ext-subsys.patch",`
   so the applied set contains both pil patches (disjoint
   files, same decode→apply→re-encode pipeline). This lane
   did not touch `scripts/stage-drivers.py` /
   `out/driver-manifest.json` (AO owns them).
3. **PILC `_SUB` dependency (recap, PILC-AUDIT):** without
   `_SUB` on PILC, PnP generates only the plain hardware ID —
   base binds, every ext SEC line stays inert. With
   `patches/amss-pilc-subsys.patch` (`Alias (\_SB.PSUB, _SUB)`,
   PSUB `SEC07150` at `a71.dsl:12`) + this patch's DEV_14DF SEC
   lines, the `PIL_Device_Ext` sections of qcpilEXT/ext_mpss/
   ext_adsp/ext_cdsp bind onto PILC and register their
   `SubsystemLoad\*` params (merge of subkeys is the BSP
   design). Either patch order vs step 1; both required
   before ext binding works.
4. **Re-verify:** `python3 scripts/test-pil-ext.py` → PASS
   exit 0; `--seed-corrupt` → FAIL exit 1. Also re-run
   `scripts/test-pil-regions.py` (modem baseline) and
   `scripts/test-pilc-subsys.py` (DSL side) after integration.

## Residual (unchanged, not solved here)

Enumeration ≠ loading. TZ-authenticated PIL loading, PGCM
pool-vs-modem semantics (PIL-AUDIT Unresolved #3 — this patch
does not touch PGCM), TFTP transport, and the missing
ADSP/CDSP ACPI devices (`QCOM141D`/`QCOM1423`) all stand
between binding and subsystem start. On-device PIL/TZ load
test still required before claiming ADSP/CDSP/modem start.

## Harness

`scripts/test-pil-ext.py` (stdlib): brace-stack DT parse of
`sm7150.dtsi` reserved-memory (adsp/cdsp regions + line
numbers printed), hakios cfg corroboration when present,
BEFORE inventory on unpatched source (incl. qcpil7150/ext_mpss
negatives), fresh temp decoded tree under
`tmp/phase-pil-ext/harness/` (Moorea auto-cloned @3a2f39b if
absent), patch apply, AFTER asserts (SEC counts, immediate-twin
adjacency, DEV_14DF SEC presence per INF, no duplicate SEC
lines, reservation == DT-parsed size, MemoryAddress/QcpilEXT
negatives, collateral byte-compare, UTF-16LE round-trip,
in-memory seed self-check). Logs:
`logs/phase-pilext-harness.log` (PASS, 42 checks),
`logs/phase-pilext-seed.log` (FAIL exit 1, expected),
`logs/phase-pilext-extract.log`,
`logs/phase-pilext-patch-apply.log`,
`logs/phase-pilext-patch-gen.log`.
Scratch clones in `tmp/phase-pilext/` removed at lane end.
