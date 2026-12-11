# FD10 firmware-volume audit (FD10FV)

Host-only, no device ops, no FD rebuild. Lane FD10FV.
Artifact: `out/SILICIUM_UEFI-windows10.fd` 3145728 B sha256
`11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd`
(FD10-REPORT.md). Baseline: `out/SILICIUM_UEFI-windows9.fd` 3145728 B
sha256 `4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc`
(FD9-REPORT.md / acpi/FVSIZE-AUDIT.md), parsed live in this lane.
Method: stdlib-only own parser (`scripts/test-fd10fv.py`, pattern from
`scripts/test-fvsize.py` / `scripts/test-fd9.py` read-only): outer
FVMAIN_COMPACT walk, GUIDED LZMA section (`EE4E5898-3914-4259-9D6E-DC7BD79403CF`,
FORMAT_ALONE) decompress, inner FVMAIN FFS walk (GUID, size, sections,
UI name, AcpiTables RAW payloads, 8-aligned offsets). Raw-FD string
counts by `bytes.count` (FD10-REPORT.md method).

## Verdict

**No FV defect in FD10. No reclaim needed for FD11.** FVMAIN free
2352 B is auto-size slack only (total auto-grows); FVMAIN_COMPACT free
1534496 B covers the DWC3 host pair (139264 B worst case) with
1395232 B to spare even if stored fully uncompressed.

## 1. FV table FD9 vs FD10 (recomputed from bytes)

Accounting (GenFv, as in acpi/FVSIZE-AUDIT.md):
inner taken = inner header + sum align8(FFS);
compact taken = outer header (72) + sum align8(outer FFS) + 4096.

| Level | FD9 | FD10 | Delta |
|---|---|---|---|
| FD size | 3145728 B | 3145728 B | 0 |
| Inner FV (FVMAIN) FvLength | 9162752 B | **9093120 B** | −69632 B (17 blocks) |
| Inner header | 120 B | 120 B | 0 |
| Inner FFS count | 96 | **95** | −1 (DisplayReEnablerDxe) |
| Inner FFS raw sum | 9162281 B | 9090361 B | −71920 B |
| **FVMAIN taken / free** | **9162688 / 64 B** | **9090768 / 2352 B** | taken −71920, free +2288 |
| LZMA usize / blob len (inner base +8) | 9162760 B | 9093128 B | −69632 B |
| Outer (FVMAIN_COMPACT) FvLength | 3145728 B | 3145728 B | 0 |
| Outer FFS | SEC 499640 B + FV_IMAGE 1107962 B | SEC 499640 B + FV_IMAGE **1107423 B** | FV_IMAGE −539 B |
| GUIDED section / compressed len | 1107938 / 1107914 B | 1107399 / **1107375 B** | −539 B |
| **FVMAIN_COMPACT taken / free** | **1611776 / 1533952 B** | **1611232 / 1534496 B** | taken −544, free +544 |

Full 95-module FD10 list (GUID, size, UI name, offset) is printed by
the harness in `logs/phase-fd10fv-harness.log` (`FFS ...` lines);
95 = 96 FD9 modules − DisplayReEnablerDxe, no additions.

## 2. Module delta FD9 → FD10

| Category | Modules |
|---|---|
| Only in FD9 (removed) | `BB137A47-96F3-4A7B-BFA3-BDBFF9678076` DisplayReEnablerDxe, 72288 B — **GONE in FD10**, as intended by fv-trim-fix (`scripts/fd-build-windows10.sh` step 3). GUID absent from the FFS walk; UI string absent from the decompressed blob. |
| Only in FD10 (added) | **none** |
| Size-changed (exactly 2) | AcpiTables `7E374E25-8E01-4FEE-87F2-390C23C606CD` 19850 → **20234 B** (+384; merged7 DSDT payload +381 B, see §4); first FFS `FC510EE7-FFDC-11D4-BD41-0080C73C8881` (no UI section) 1180 → **1164 B** (−16) |
| Unchanged notable | UiApp `462CAA21-7614-4503-836E-8AB6F4662331` present, **136288 B** (identical size); DxeCore `D6A2CB7F-6A18-4E2F-B43B-9920A733700A` present, **216112 B** (identical); all other 92 common modules identical size and name |

Arithmetic check: 9162688 (FD9 taken) − 72288 (Display) + 384 (Acpi)
− 16 (first FFS) = 9090768 (FD10 taken) — exact. No anomalies: every
inner FFS offset is 8-aligned, every size ≥ 24 B, no renames, no other
size changes among the 94 common modules.

## 3. Heap descriptors in raw FD (permanent harness check)

| String in raw FD bytes | FD9 | FD10 |
|---|---|---|
| `DXE Heap\0` | 1 @ 0xa810 (SEC lookup string) | **2** @ 0xa810 + 0xc850 (descriptor) |
| `DXE Heap Upper` | 1 @ 0xc850 | **0** |
| `DXE Heap` total substring | 3 | 3 |

The third substring hit (@ 0xb432 both FDs) is the SEC log literal
`Failed to Locate "DXE Heap" Memory Region!` — not a descriptor, and
not counted by the two asserts above. FD10 restored the exact
`DXE Heap` descriptor name at the 0x9A917000 conventional segment
(`patches/memmap-heap-fix.patch`), so SEC lookup succeeds; FD9 had
only the lookup string. Harness asserts 2/0 on every run.

## 4. DSDT proof (merged7, 16173 B)

Method (stated as required): **three-way compare, primary = iasl
recompile**.

1. FD payload: AcpiTables FFS RAW DSDT section (16177 B incl. 4 B
   section header) payload **16173 B** sha256
   `a27d8bb262258dada2512dc43ba871367981fd6ac5b7a1acb5a9a7dd469aa56e`.
2. Snapshot: `tmp/phase-fd10/DSDT.aml` (FD10 build tree) 16173 B,
   same sha256, byte-equal to the FD payload.
3. Independent recompile in this lane: `iasl acpi/merged7/a71-merged7.dsl`
   (155793 B, sha256 `315e300a32274bef2fd99cb8179890c2b3933fb4822915fd4f827ea54e514f8c`)
   in own scratch → 16173 B `a27d8bb2…`, byte-equal to both above
   (`logs/phase-fd10fv-probe2.log`; harness repeats this per run into
   `tmp/phase-fd10fv/iasl-harness/` and removes it after comparing).

Vs FD9: merged6 DSDT 15792 B `dab10e0d…` → merged7 **16173 B
(+381 B)**. The other 8 ACPI tables (APIC, DBG2, FACP, FACS, GTDT,
IORT, PPTT, SSDT) are byte-identical FD9 → FD10; table set is the
same 9 signatures, CSRT/MCFG still absent.

## 5. FD11 headroom verdict (DWC3 host pair)

DWC3-AUDIT Rennell pair PE sizes: XhciDxe 98304 B +
XhciPciEmulationDxe 40960 B = **139264 B**.

- Binding cap (FVMAIN_COMPACT vs fixed 3 MiB FD): free **1534496 B**.
  Worst case (pair stored 100% uncompressed, ignoring compression and
  the small per-file FFS/UI/DEPEX overhead of a few hundred bytes):
  1534496 − 139264 = **1395232 B remaining** (~11× the pair). Fits
  with an order of magnitude to spare; empirical compression is far
  better (FD9: +209912 B decompressed added only +14776 B compact).
- FVMAIN level: free 2352 B is `<4096 B` block slack only.
  `a71.fdf [FV.FvMain]` sets `NumBlocks = 0` (auto-size, harness
  re-asserts the FDF rule when the Mu tree is locatable): the
  decompressed total grows by whole 0x1000 blocks as modules are
  added — FD10 itself shrank 17 blocks after the Display drop.
  The 2352 B figure must never be read as available capacity.
- **Reclaim still unnecessary.** The FVSIZE-AUDIT UNUSED-BLOAT set
  stays NEGATIVE: no size need at either level, and SetupBrowser
  (162438 B, present unchanged in FD10) is consumed by the packaged
  UiApp (136288 B, present). Recorded as
  `patches/fd10fv-note.patch` — NEGATIVE, comment-only, zero hunks.
- Caveats unchanged from DWC3-AUDIT: compressed delta is only known
  at FD11 build time (expect well under the 139264 B worst case);
  the pair still needs vendoring (`.efi`/`.inf`/`.depex`) and a
  device bind test — headroom says nothing about DWC3 host-mode
  ownership vs `UsbfnDwc3Dxe` or VBUS sourcing on device.

## 6. Harness, seed, deliverables

- `scripts/test-fd10fv.py` — stdlib harness asserting everything
  above: FD10/FD9 FV numbers exact (FD9 live-parsed when present,
  embedded constants fallback when absent — `--skip-fd9` forces the
  fallback path), module delta, heap 2/0, DSDT (embedded sha always;
  snapshot when present; iasl recompile of merged7 per run, workdir
  cleaned after compare), FD11 headroom math, NEGATIVE patch form.
  PASS exit 0 on FD10 (`logs/phase-fd10fv-harness.log`), including
  post-cleanup re-runs (`logs/phase-fd10fv-harness-postclean.log`).
- Seed: `--seed` copies the FD to `tmp/phase-fd10fv/seed.fd`, flips
  one byte at offset 0x28 (outer FV header `_FVH` signature), parses
  the seeded copy → **FAIL exit 1**, exactly 2 asserts (FD sha256,
  outer `_FVH` signature) — `logs/phase-fd10fv-seed.log`. Pointing
  `--fd` at any hand-flipped tmp copy FAILs the same way.
- `patches/fd10fv-note.patch` — NEGATIVE comment-only (zero hunks);
  no FV defect proven, so no functional patch is warranted.
- Logs: `logs/phase-fd10fv-probe.log`, `logs/phase-fd10fv-probe2.log`,
  `logs/phase-fd10fv-harness.log`, `logs/phase-fd10fv-seed.log`,
  `logs/phase-fd10fv-seed-external.log`,
  `logs/phase-fd10fv-fallback.log` (--skip-fd9 embedded fallback PASS),
  `logs/phase-fd10fv-harness-postclean.log`,
  `logs/phase-fd10fv-cleanup.log`.

Scratch `tmp/phase-fd10fv/` deleted at lane end (verified empty/absent
in the cleanup log); the harness recreates only its iasl workdir
transiently and removes it, so post-cleanup PASS leaves no scratch.
No git ops, no device ops, no FD rebuild. Host-only byte audit:
nothing here proves FD10 boots on device.
