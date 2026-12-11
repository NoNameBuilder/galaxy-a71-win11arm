# DisplayReEnablerDxe adjudication (lane DG)

Host-only, no device. Original Mu tree `/home/signalss/a71/uefi`
read-only; copies under `tmp/phase-dispdxe/` (cleaned at lane end).
Deliverables: this audit, `patches/a71pkg-fv-trim-fix.patch`,
`scripts/test-dispdxe.py`, `logs/phase-dispdxe-*.log`.

## Verdict: INERT-BLOAT — drop the fv-trim hunk

`DisplayReEnablerDxe` is a panel-neutral DisplayPower Off→On protocol
toggle (below). It contains no panel IDs, no register offsets and no
DSI/panel init sequences, so it cannot corrupt Samsung DSI init with
Xiaomi sequences (not evidenced-HARMFUL). It is also not NEEDED: zero
of 27 Samsung packages in the tree package it, including custom-display
Samsung boards that boot Windows without it. On a71 it would at best
run a redundant power cycle delegated to Samsung's own stock
`DisplayDxe`, at a small size cost. Reopening requires on-device
evidence (see FD9 instruction).

## 1. Prior verdicts (the conflict, quoted)

CO — `acpi/MU-SISTER-AUDIT.md:127` (row 15, surya vs a71):

> **Reject sync.** Entry toggles DisplayPower Off→On
> (`DisplayReEnablerDxe.c` ReEnableDisplay). Device-binary-specific
> (Xiaomi panel init); a71 display proven on Darwin without it, and
> a71's GOP hang is already handled by row 9 pins. No evidence Samsung
> DisplayDxe needs the toggle; adding a power-cycle DXE blind is
> speculative

CO residual, `MU-SISTER-AUDIT.md:321-325`: surya's DisplayReEnabler
inclusion is a recorded sister fact but **rejected** as a sync target,
"device-binary-specific".

CP — `acpi/FVINV-AUDIT.md:119`:

> **CONFIRMED sister-missing packaging gap → patch adds it**
> (source-buildable; panel necessity unproven, see caveat in patch
> header)

CP patch, `patches/a71pkg-fv-trim.patch:8-20`: surya
`DXE.inc:61`/`APRIORI.inc:80` package it, a71 omits it, DSC already
builds it; caveat in the patch itself: "sister presence is proof of
packaging gap, not proof the a71 BOE panel needs the off/on toggle;
keep/drop is a device decision." Patch hunks (`:57-82`) add
`INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf`
after `DisplayDxe` in both a71 inc files.

Both agree on the facts (surya has it, a71 omits it, DSC builds it).
They disagree only on whether to sync it. Source evidence below
upholds CO's outcome (do not add) but falsifies CO's mechanism
("Xiaomi panel init" — there is none in this module), and falsifies
CP's inference (packaging gap ⇒ add) against the Samsung table (§3).

## 2. Source analysis — what it actually touches

Source: `Silicon/Qualcomm/QcomPkg/Drivers/DisplayReEnablerDxe/`
(identical in tree and in the tmp copy the harness parses).

| File:line | Content | Meaning |
|---|---|---|
| `DisplayReEnablerDxe.inf:4` | `FILE_GUID = BB137A47-96F3-4A7B-BFA3-BDBFF9678076` | module GUID (absent from FD7 FV, FVINV-AUDIT.md:119) |
| `DisplayReEnablerDxe.inf:7,16-19` | `ENTRY_POINT = ReEnableDisplay`; libs `DebugLib`, `UefiDriverEntryPoint`, `UefiBootServicesTableLib` only | no hardware libs |
| `DisplayReEnablerDxe.inf:21-25` | `[Protocols] gEfiDisplayPowerStateProtocolGuid`; `[Depex] TRUE` | single protocol dep, no panel dep |
| `DisplayReEnablerDxe.c:1-4` | includes `DebugLib.h`, `UefiBootServicesTableLib.h`, `Protocol/EFIDisplayPwr.h` only | no MDSS/DSI/MMIO headers |
| `DisplayReEnablerDxe.c:16` | `LocateProtocol(&gEfiDisplayPowerStateProtocolGuid, …)` | binds by protocol GUID only — no panel-ID check anywhere |
| `DisplayReEnablerDxe.c:17-20` | locate failure → `return Status` | clean no-op if no producer installed |
| `DisplayReEnablerDxe.c:22-23` | `SetDisplayPowerState(…, EfiDisplayPowerStateOff)` | power off backlight+display (header below) |
| `DisplayReEnablerDxe.c:29-30` | `gBS->Stall (1000)` | 1000 µs stall; sole numeric constant in the file |
| `DisplayReEnablerDxe.c:32-33` | `SetDisplayPowerState(…, EfiDisplayPowerStateOn)` | power on again via the same protocol |
| `EFIDisplayPwr.h:48-49` | `EFI_DISPLAY_POWER_PROTOCOL_GUID {0xf352021d,0x9593,0x4432,{0xbf,0x04,0x67,0xb9,0xf3,0xb7,0x60,0x08}}` | `F352021D-9593-4432-BF04-67B9F3B76008`, also `QcomPkg.dec:93` |
| `EFIDisplayPwr.h:73-79,138-142` | states Unknown/Off/On; struct = `Revision` + `SetDisplayPowerState` + `GetDisplayPowerState` only | Off = "power off both the backlight and display", On = power on both |

Negative evidence (harness-asserted over the whole `.c`, 40 lines):
hex constants `0x…` — none; tokens `Mmio|Write32|Write64|DSI|MDSS` —
none; panel tokens (`panel`, `nt36672`, `huaxing`, `tianma`, `S6E3FA`,
`ANA6705`, `boe`, `timing`) — none. There are no MDSS/DSI register
writes, no panel init sequences and no hardcoded panel IDs or timings
in this module to apply — right or wrong — to a Samsung panel. All
panel-specific work, if the toggle runs, is performed inside the
producer driver's own `SetDisplayPowerState` implementation.

DSC chain (built ≠ packaged): `Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc:50-54`
lists `QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf` in
`[Components]` unconditionally; it is reached by every board via
`MooreaPkg.dsc.inc:25` (a71/surya: `a71.dsc:35`/`surya.dsc:35`) and by
Rennell boards via `RennellPkg.dsc.inc:25`. DSC inclusion only builds
the `.efi` (RELEASE PE is 2560 B in `Build/a71Pkg/…/DisplayReEnablerDxe.efi`).
Packaging into an FV is per-board: `<pkg>.fdf:82-83` includes
`Include/APRIORI.inc` then `Include/DXE.inc`, and only pkgs that list
the INF there ship it (surya does; a71/a52q/no Samsung pkg does, §3).

## 3. Samsung-platform FV evidence

Tree-wide scan (harness): token `DisplayReEnabler` in any
`Platforms/Samsung/*/Include/*.inc`, `*.fdf` or `*.dsc` — **0 hits,
0/27 Samsung pkgs**. Carriers are exclusively non-Samsung: Xiaomi
(surya, equuleus, lavender, miatoll, polaris DXE+APRIORI; nitrogen
DXE only), OnePlus (enchilada), Nothing (pong).

| Platform | Vendor / SoC chain | `USE_CUSTOM_DISPLAY_DRIVER` | DisplayDxe packaging | ReEnabler in FV incs? | Windows OK without it? |
|---|---|---|---|---|---|
| a71 | Samsung, Moorea SM7150-AA (`a71.dsc:26,35`) | 1 (`a71.dsc:26`) | `DXE.inc:67`, `APRIORI.inc:82` (stock binary) | No (pristine) | n/a here; display proven on Darwin without it (MU-SISTER row 15), GOP hang handled by pins `a71.dsc:116-117` (4096×1080), not by this toggle |
| a52q | Samsung, Rennell SM7125 (`a52q.dsc:26,28`) | 0 (`a52q.dsc:26`) — SimpleFb branch taken | `DXE.inc:60`/`APRIORI.inc:79` inside dead `==1` branch; SimpleFb at `:62`/`:81` | No | Yes — `Status.md:4742` Display ✅, `:4750` Windows Boot ✅ |
| b4q | Samsung | 1 | `DXE.inc:73` (inside `==1` at `:72`) | No | Yes — `Status.md:2154` Main Display ✅, `:2162` Windows Boot ✅ |
| gts8p | Samsung | 1 | `DXE.inc:72` (inside `==1` at `:71`) | No | Yes — `Status.md:2434` Display ✅, `:2442` Windows Boot ✅ |
| b5q | Samsung (control) | 1 | `DXE.inc:81` | No | No — `Status.md:1476` Windows Boot ❌; excluded from the success set, still carries no ReEnabler |
| surya | Xiaomi, Moorea SM7150-AC (`surya.dsc:26,35`) | 1 | `DXE.inc:60` | **Yes** — `DXE.inc:61`, `APRIORI.inc:80`, immediately after DisplayDxe | Yes (MU-SISTER §1) — the contrast case, not a Samsung precedent |

Reading: the two Samsung boards most like a71 (custom stock
DisplayDxe, `USE_CUSTOM==1`: b4q, gts8p) ship Windows ✅ + Display ✅
with no ReEnabler anywhere in their FDF chains, and a52q (the
MU-SISTER PILDxe counter-example board) does the same on SimpleFb.
"Missing vs surya" is therefore a vendor-pattern difference, not a
Samsung packaging defect.

## 4. a71 DisplayDxe and panel data

a71 GOP is the stock XBL binary `Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
(323584 B, `DisplayDxe.inf` GUID `4138022F-06C7-4F79-9C94-7E33B511A4E7`),
packaged at `DXE.inc:67`. Host string evidence from that binary
(harness-asserted):

- DisplayPower protocol GUID bytes (`F352021D-…`) occur exactly once —
  consistent with the stock driver being the protocol producer (or a
  consumer; install-vs-locate is not distinguishable from bytes alone,
  and either way ReEnabler's locate-fail path is a clean no-op).
- Samsung panel machinery is embedded in DisplayDxe itself:
  `samsung_panel_power_up`, `samsung_panel_reset`,
  `samsung_check_support_panel`, `samsung_panel_select_xml_data`, and
  the built-in panel list (`Panel_boe_amoled_fhd_plus_dsc_cmd.xml`,
  `ss_dsi_panel_S6E3FA9_…`, `ss_dsi_panel_ANA6705_…`,
  `ss_dsi_panel_NT36672A_…`). Panel selection/init for the A71 panel
  already lives in the Samsung binary; a71 `RAW.inc` accordingly
  carries no panel-XML FREEFORM (contrast surya `RAW.inc`:
  `Panel_huaxing_nt36672c_fhd_vid.xml`, `Panel_tianma_nt36672c_fhd_vid.xml`
  — external QC panel data for the generic driver).
- DT: `Resources/DTBs/a71.dtb` string scan finds `mdss_dsi_pll@ae94a00`
  / `qcom,mdss_dsi_pll_10nm` and other mdss/dsi nodes (mdss ×58,
  dsi ×36) but no `panel` string at all (×0) — panel compatible/
  selection is not in the DTB; it is in the XBL DisplayDxe above.
  (String-scan evidence only; no full DT parse in this lane.)

So on a71 the toggle, if packaged after DisplayDxe (surya placement),
would bind the protocol and delegate Off→On to Samsung's own
`SetDisplayPowerState`, which re-runs Samsung's own panel power
sequences — no Xiaomi writes are introduced, and no Samsung panel ID
is consulted by ReEnabler itself (there is no panel-ID code at all).

## 5. Verdict reasoning

- **Not NEEDED.** No evidence a71's DisplayDxe alone is insufficient
  in a way this toggle fixes: the known a71 GOP defect (stock
  DisplayDxe `MaxMode=0xFFFFFFFF` / `{4096,1080}` QueryMode hang) is
  already pinned by `a71.dsc:116-117`, and ReEnabler does not touch
  modes. No Samsung sister uses it (§3); b4q/gts8p prove Samsung
  custom-display + Windows without it.
- **Not HARMFUL (as defined: hardcoded Xiaomi panel sequence corrupts
  Samsung DSI init).** §2 falsifies the premise: zero register/DSI
  writes, zero panel IDs/timings in the module. The residual generic
  risk — a redundant Off/1 ms/On power cycle of a just-initialised
  Samsung panel, which could flicker or disturb the XBL/GOP mode
  state inside DisplayDxe's binary-only implementation — is real but
  unquantified and unevidenced as corruption; it is a reason not to
  add the driver blind, not an evidenced wrong-write. CO's
  "Xiaomi panel init" mechanism is therefore corrected, while CO's
  reject-sync outcome stands.
- **INERT-BLOAT.** Panel-neutral by construction: unconditional
  `LocateProtocol` → Off → `Stall (1000)` → On, no panel-ID gating
  to bind on the A71 panels (S6E3FA9/ANA6705/BOE-FHD+ list lives in
  DisplayDxe, §4). If the protocol is absent it returns at `.c:17-20`
  doing nothing; if present (likely, §4) it performs a redundant
  cycle through Samsung's own code. Cost is small (2560 B RELEASE PE
  plus FFS alignment; FVINV headroom was 1549400 B compressed) but
  buys nothing evidenced. DROP.

## 6. FD9 instruction

1. **DROP the DisplayReEnabler hunk from `patches/a71pkg-fv-trim.patch`**
   (both hunks, patch lines 57-82, and its `ADDED` bullet lines 8-20
   are superseded by this audit). Do not apply fv-trim as-is in the
   FD9 stack. Dropping loses nothing else: those two hunks are the
   patch's only diff hunks.
2. Apply `patches/a71pkg-fv-trim-fix.patch` instead for the a71
   Include files: comment-only documented omission vs pristine
   `DXE.inc`/`APRIORI.inc`, zero INF lines, FV contents unchanged
   (FDF comments are not packaged). It is mutually exclusive with the
   fv-trim hunks — either edit fv-trim to remove them and then apply
   the fix, or apply the fix alone; do not stack fix on unedited
   fv-trim. Omitting both is functionally identical.
3. Reopen only with on-device evidence (e.g. a71 panel left off after
   XBL handoff in UEFI despite the GOP pins, fixed by the toggle);
   then re-add at exactly the surya placement (after DisplayDxe,
   `USE_CUSTOM_DISPLAY_DRIVER==1` branch, both inc files).

## 7. Patch + harness

`patches/a71pkg-fv-trim-fix.patch`: unified diff vs pristine a71
`DXE.inc`/`APRIORI.inc` (the corrected final state), header carries
the DROP instruction above. Harness `scripts/test-dispdxe.py`
applies it rc0 on pristine tmp copies and asserts zero ReEnabler INF
lines in the patched texts, while the original fv-trim is asserted
to add exactly two (conflict fixture).

Harness (stdlib): parses the tmp-copy source (lane tmp copy preferred;
else fresh copy from the Mu tree into `tmp/phase-dispdxe/`, removed
after parsing; else the embedded fixture fallback, stated in its
docstring and labelled `FIXTURE-FALLBACK`, exit BLOCKED), asserts
the §2 empty panel-ID/register/hex sets and `Stall (1000)`
Off→On order, the surya/a71/a52q presence lines, the 0/27 Samsung
scan, Status.md rows, a71 DisplayDxe GUID/string evidence, a71.dtb
string counts, audit tokens, and the patch apply-test. `--seed`
increments the sole numeric constant in the parsed tmp-copy text,
`Stall (1000)` → `Stall (1001)` (the panel-ID set is empty, so there
is no panel constant to increment) — must FAIL. Logs:
`logs/phase-dispdxe-harness.log` (PASS), `logs/phase-dispdxe-harness-seed.log`
(FAIL), `logs/phase-dispdxe-enum.log` (raw scan).

## 8. Residuals / NOT proven

- No device run: whether Samsung DisplayDxe's `SetDisplayPowerState`
  Off→On is visually/ electrically benign on A715F is binary-only
  and unproven either way; the verdict needs no such proof because
  need, not safety, is the bar for adding it.
- Surya's reason for carrying it (presumably generic-QC DisplayDxe +
  external panel XML behaviour) is inference from §4 contrast, not
  proven by any surya DisplayDxe source/binary in this tree (no
  `Binaries/surya` DisplayDxe.efi present to scan).
- DisplayPower GUID occurrence in a71 DisplayDxe.efi proves presence,
  not producer-vs-consumer role (§4).
- DSC `[Components]` inclusion builds the module for every board;
  removing it from `QcomPkg.dsc.inc` is shared-tree scope and is
  deliberately not proposed — packaging omission is the per-board
  control.
