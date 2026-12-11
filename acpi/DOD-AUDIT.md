# GPU0 `_DOD` completeness audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope (proposed patch only, no base files edited):
`patches/gpu0-dod-complete.patch` (vs `acpi/perfect2/a71-perfect2.dsl`
only) + `scripts/test-dod-acpi.py` + this audit. Host-only, no device.
`perfect2`/`merged2` DSLs untouched.

## Verdict — NEGATIVE patch (comment-only), stub `Zero` kept

No A71-traced display ID exists to put in `_DOD`. The sister value
`0x00024321` is a camera child ID (the Microsoft CAM0 example value),
not a panel or external-DP ID, and perfect2 has no such child. The
patch therefore keeps `Name (_DOD, Package (0x01) { Zero })` verbatim
and replaces the vague TODO with the traced rationale below. Copying
`0x24321` would enumerate a nonexistent AVS0 on A71.

Proof: `python3 scripts/test-dod-acpi.py` → `logs/phase-dod-harness.log`
(**PASS**, exit 0; iasl base/patched 0 errors, 0 warnings, 58 remarks).
External seed (`--patch tmp/phase-dod/seed.patch`, ID bit flipped
`0x24321 → 0x24322`) → `logs/phase-dod-seed.log` (**FAIL**, exit 1,
`dod-id-not-in-sister-set`). Sister/DT verbatim extracts:
`logs/phase-dod-probe.log`. Scratch `tmp/phase-dod/` removed at end.

Sources:

- **surya / a52q** = Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d,
  cloned this lane to `tmp/phase-dod/Silicium-ACPI/` (harness re-clones
  if absent)
- **perfect2** = `acpi/perfect2/a71-perfect2.dsl` (GPU0 :709–745);
  **merged2** = `acpi/merged2/a71-merged2.dsl` (GPU0 :725–760, same stub)
- **dtsi/a71dts** = `sm7150.dtsi` / `sm7150-samsung-a71.dts` (mainline);
  **r07** = `sm7150-sec-a71-eur-overlay-r07.dts` (stock overlay)
- **MS docs** (fetched this lane):
  - Other ACPI Namespace Objects —
    https://learn.microsoft.com/en-us/windows-hardware/drivers/bringup/other-acpi-namespace-objects
  - Supporting Display Output and ACPI Events —
    https://learn.microsoft.com/en-us/windows-hardware/drivers/display/supporting-display-output
  - ACPI Spec 6.4 App. B Video Extensions —
    https://uefi.org/specs/ACPI/6.4/Apx_B_Video_Extensions/display-specific-methods.html
  - Linux mirror of the spec bitfield (`struct acpi_video_device_attrib`,
    drivers/acpi/acpi_video.c) —
    https://raw.githubusercontent.com/torvalds/linux/master/drivers/acpi/acpi_video.c

## Q1 — Sister `_DOD`: one camera ID, no panel, no external DP

Verbatim (surya:38609–38615 + CHDV :38640–38651; a52q:49648–49654 +
:49679–49690, identical except `QCOM_AVStream_7180`):

```asl
Name (_DOD, Package (0x01)  // _DOD: Display Output Devices
{
    0x00024321
})
Device (AVS0)
{
    Name (_ADR, 0x00024321)  // _ADR: Address
    ...
}
Method (CHDV, ...) { ... "CHILDDEV", Zero, 0x00024321,
    "QCOM_AVStream_7150", Zero,
    "Qualcomm Camera AVStream Mini Driver", ...
    "VEN_QCOM&DEV__AVSTREAM", "QCOM_AVSTREAM" ... }
```

Facts (harness-asserted, both sisters): `_DOD` declared count 1,
decoded ID list exactly `[0x24321]`; that value equals `AVS0._ADR`;
GPU0 children are exactly `GPU0, MON0, AVS0`; `MON0._ADR` returns
`Zero` and `0` is **not** in `_DOD`; `_DOS` count file-wide = 0
(and none under GPU0).

Per MS "Other ACPI Namespace Objects" (camera section): cameras may
be enumerated by the graphics driver, and "this is the identifier
specified in the `_DOD` method provided under the GPU device"; its
ASL example is literally `0x00024321 // The ID for CAM0. It is a
non-VGA device ... vendor-specific ID format in bits 15:0`. The
sisters copied that MS example shape with `AVS0` as the camera child.
So the sister `_DOD` enumerates the **camera**, and contains no
internal-panel entry and no external DP/HDMI bridge entry at all.

### ID decode — and a correction to the "bit0 = attached" premise

ACPI App. B `_DOD` returns a package of integers, one per attached
device; "attached" is presence in the list, there is no attached
bit. The spec-scheme bitfield (Linux `acpi_video_device_attrib`,
mirroring the spec) is: bits 0–3 display_index, 4–7
display_port_attachment, 8–11 display_type, 12–15 vendor_specific,
16 bios_can_detect, 17 depend_on_vga, 18–20 pipe_id, 21–30 reserved,
31 device_id_scheme. Bit 31 set means the ID follows that scheme;
Linux's comment: if not set, "other fields should be ignored".

| Field | `0x00024321` raw | Meaning if scheme applied |
|---|---|---|
| bit0 (attached?) | 1 | **Not an attached bit** — bit0 is display_index LSB (=1) |
| bits 0–3 index | 1 | instance 1 |
| bits 4–7 port attach | 2 | — |
| bits 8–11 type | 3 | = DVI in spec enum (LCD would be 4) — not a panel |
| bits 12–15 vendor | 4 | — |
| bit16 bios_detect | 0 | matches MS: "cannot be detected by the VGA BIOS" |
| bit17 depend_on_vga | 1 | — |
| bits18–20 pipe / 21–30 rsvd | 0 / 0 | — |
| bit31 scheme | **0** | scheme **not claimed**; per MS bits15:0 (`0x4321`) vendor-specific |

Decode is shown for completeness; with bit31=0 the field readings are
raw slices, not a spec claim. Either way: camera ID, not panel.

## A71 panel / DP hardware trace (why no ID is constructible)

| Item | Trace | `_DOD` consequence |
|---|---|---|
| Panel | `samsung,s6e3fa9-amb667um06`, `reg=<0>` DSI channel, cmd-mode 1080×2400 (DISPLAY-AUDIT.md, a71dts:2022–2024; r07 `dsi_cmd_mode`) | DT-only child; no ACPI panel device/`_ADR`/`_DDC` traced anywhere |
| EDID | a71dts `edid` occurrences = 0 (harness INFO); cmd-mode DSI panel has no EDID interface | No `_DDC`/EDID-derived display ID can be traced |
| MON0 | perfect2/merged2 `MON0._ADR` returns Zero (sister shape) | `Zero` numerically matches MON0, but sisters deliberately exclude MON0 from `_DOD`; MON0 has no display methods |
| DP controller IP | dtsi `sde_dp: displayport-controller@ae90000` (dtsi:1676–1714) `status = "disabled"`; comment: "no DP alt-mode node on A71 connector" | SoC IP present, product-disabled |
| Stock USB-PD props | r07 fragment@23 `qcom,dp-usbpd-detection = <&pm6150_pdphy>` on sde_dp (:2494, fixup :8212–8213); fragment@34 `qcom,dp-aux-switch = <&fsa4480>` (:2865, fixup :8250) | Property plumbing exists in stock overlay… |
| …but consumers disabled | r07 fragment@84 disables fsa4480 target (:4676, fixup :8250); fragment@119 disables `usb_qmp_dp_phy` (:6482, fixup :8334); fragment@118 `maximum-speed = "high-speed"` (:6473). Mainline a71dts mirrors: USB2-only, QMP orientation-switch dropped (:1439–1449), FSA4480 `status="disabled"`, "no analog audio/DP use on A71" (:1856–1861) | No operational DP alt-mode path on A71; no DP connector node enabled |

A spec-scheme panel ID could be *synthesized* (e.g. type=LCD), but no
source traces what ID Qualcomm DXKM expects for the A71 panel, and
the lane rule bars invented IDs. No external-DP ID is traced in any
sister ACPI, BSP INF, or enabled DT node. Verdict: **no ID defensible**
— neither internal nor external.

## Q2 — Stub `Zero` severity

| Path | Impact | Evidence / limit |
|---|---|---|
| UEFI GOP boot logo + Windows basic display (current design) | **Unaffected (LOW)** | Firmware DisplayDxe drives the panel before the OS (DISPLAY-AUDIT.md:152–159; GPU-AUDIT.md:33,95); GOP needs no `_DOD`. Decisive sister evidence: sisters' `_DOD` also contains **no panel entry** (sole entry is the camera), yet their Windows display path is GOP-based — panel enumeration via `_DOD` is demonstrably not how the sister panel appears. Limit: host-only lane; "unaffected" means "`_DOD` Zero cannot be the cause", not an A71 device boot claim |
| DXKM accelerated display (future) | **HIGH — complete enumeration blocker, but not sole blocker** | MS: `_DOD` "required if integrated controller supports output switching" (Other ACPI Objects table; Supporting Display Output: `ACPI_METHOD_DISPLAY_DOD` enumerates attached devices). `{Zero}` yields only ID 0 = MON0, which has no `_BCL/_DDC/_DCS` — no real display child to enumerate. But DXKM bind is **already unproven on sisters** (Mu-Silicium GPU ❌ in Windows, GPU-AUDIT.md:90–93) despite their valid `_DOD`, and A71 also lacks the full GPU0 `_CRS`/`_DEP`/IMM/VFE chain. An invented ID now would not unblock it |

`Zero` is a placeholder, not a claim "panel 0 attached". Empty
package vs `{Zero}` for a future DXKM lane is a device-test question
this host lane cannot settle; sister shape is kept meanwhile.

## Moorea BSP / DXKM expectations

`patches/moorea-a71-subsys.patch:34-41`: `Drivers/Graphics/DXKM/qcdx7150.inf`
matches `ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150` → `QCDX_Inst_IDP_7150`.
The INF match is on GPU0's HID/SUBSYS only; no BSP text/INF in-tree
references `_DOD` or a panel child ID (project grep; Moorea clone
carries only `DSDT_Minimal.asl` + IORT, IORT names `\_SB.GPU0` /
`GPU0.AVS0`, no `_DOD`). Match-on-INF ≠ bound-and-working
(GPU-AUDIT.md DXKM status). `_DOD` completeness is therefore
necessary-but-not-sufficient for DXKM, and currently unreachable.

## Patch rationale

`patches/gpu0-dod-complete.patch`: comment-only, 4 lines → 10 lines
above the untouched `Name (_DOD, Package (0x01) { Zero })` in
perfect2 GPU0. Records: sister ID is AVS0/MS-CAM0 not panel/DP,
no AVS0/panel child in perfect2, cmd-mode no-EDID panel, DP disabled,
keep Zero, replace only with a traced display-child `_ADR`.
No `_DOS` added (sisters have none file-wide; MS requires `_DOS`
only with output switching/brightness support, untraced here).
merged2 carries the identical stub (harness-asserted); applying the
same comment there is a separate trivial follow-up, out of scope.

## Residual

- DXKM bind remains unproven regardless of `_DOD` (sister GPU ❌;
  missing `_CRS` full set, `_DEP` chain IMM0/IMM1/PILC/RPEN/TREE,
  Moorea/QRD evidence). `_DOD` verdict here removes a false lead:
  do not debug black-screen-after-handoff as "_DOD Zero" on the GOP
  path; first suspects remain GOP handoff/basicdisplay.
- A real panel `_DOD` ID needs stock A71 ACPI or a BSP DXKM
  child-ID table naming the panel child's `_ADR` — then add that
  child + `_ADR` + ID together, internal first.
- AVS0 camera `_DOD` entry belongs to the camera lane (needs
  IMM0/VFE0/MMU0 `_DEP` satisfaction), not this lane.

## Harness

`python3 scripts/test-dod-acpi.py` (stdlib; `--dtsi/--a71dts/
--perfect2/--merged2/--patch/--surya/--a52q` overrides): decodes
sister/perfect2/merged2 `_DOD` int lists with bitfield INFO;
asserts sisters `[0x24321]` = AVS0 camera (CHDV AVStream/Camera/
CHILDDEV), MON0 Zero excluded, `_DOS`=0, children GPU0/MON0/AVS0;
asserts perfect2+merged2 stub `[0]` with `_CRS` window+IRQ intact;
asserts DT DP-disabled/USB2/FSA4480-off/panel traces; applies the
patch to a temp perfect2 copy under `tmp/phase-dod/harness/`,
asserts patched IDs ⊆ sister ∪ {0} **and** negative stub unchanged
`[0]` + DOD-AUDIT comment, GPU0 once; iasl 0 errors both, no new
warnings vs base; internal seed `0x24322` rejected
(`dod-id-not-in-sister-set`). Measured: PASS exit 0
(`logs/phase-dod-harness.log`, iasl 0/0/58 base and patched);
separate seeded-patch run FAIL exit 1 (`logs/phase-dod-seed.log`).
