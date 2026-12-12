# BOOTLANE2 audit — binary-level hang-discriminator census across boot images

Lane BOOTLANE2 (BOOT round 2, LIGHT host-only). Python stdlib only,
`nice -n 10`, no builds/device/flash/QEMU/network/disassemblers.
Scratch only `tmp/phase-bootlane2/` (seed copy there in `--seed` run,
removed in-run; dir deleted + verified absent at end). Logs
`logs/phase-bootlane2-*.log`. Images read-only (hash-spot: live sha ==
pinned below, identical before/after probes).

**VERDICT: `BOOTLANE2-CENSUS-NAMED`** — all 5 images live MATCH audit
pins (no drift, none missing: `MISSING-IMG=none`); FD-scope string census
+ module sizes measured live per image (§2–§4); timer source chain
re-verified live (§3). Discriminator read vs BOOTLANE1 §7: D1 timer
strings split orig vs FD2/FD16/FD17/FD18 (0/0 vs 1/1) in raw FD scope;
D3 memmap names split orig/FD2 (Kernel×1/Payload×1) vs FD16/FD17/FD18
(Kernel×5/Payload×2 substring counts); D5 DxeCore sizes split
189488→214576→216112; D6 DisplayDxe DEPEX splits 126 (orig/FD17/FD18)
vs 162 (FD2/FD16). Static presence only — no runtime claim.

Inputs read first: `BOOTLANE1-AUDIT.md` (§7 D1/D3/D5/D6, §4 timer),
`TIMERASSERT1-AUDIT.md` / `CNTFRQ1-AUDIT.md` / `EL3TARGET1-AUDIT.md`
(timer chain + el3 target quotes), `FD2BIN1-AUDIT.md` (FD parse/module
method: outer FV walk + LZMA inner FV), `MEMMAPFD2-AUDIT.md` /
`FD17DESC1-AUDIT.md` (descriptor name counts), `BOOTIMG1-AUDIT.md`
(image paths + size/sha pins; FD18 pin `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41`
from FD18 audits quoted in BOOTIMG1-era pins chain, live MATCH §1).

## §1 Image inventory (live MATCH vs audit quotes)

Extraction per FD2BIN1/BOOTIMG1 method: Android boot header v1,
kernel_size at img+8, kernel at offset 2048, gzip
`zlib.decompressobj(31)` to gzip EOF, plain = 464 B BootShim +
3145728 B FD.

| img | path | size B | sha256 (live == pinned) | FD sha256 (live) | vs audit |
|---|---|---|---|---|---|
| orig | `out/Mu-hakios-orig.img` | 1488896 | `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | MATCH |
| FD2 bisect | `out/Mu-a71-boot-bisect.img` | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | MATCH |
| FD16 | `out/Mu-a71-boot16-fd16.img` | 1564672 | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` | MATCH |
| FD17 | `out/Mu-hakios-fd17.img` | 1564672 | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | MATCH |
| FD18 | `out/Mu-hakios-fd18.img` | 1564672 | `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4` | MATCH |

Drift headline per img: **none** (all 5 size+sha MATCH). Missing img: none.

## §2 String census per img

**Caveat (stated): whole-image byte counts are presence signals, not
descriptor counts.** Two scopes measured live:

- **Raw `.img` bytes: all 6 strings count 0 in all 5 images** (kernel is
  gzip-compressed; ASCII census on raw img bytes is vacuous — verified,
  harness-asserted). Raw-img scope therefore carries no discriminator;
  census below uses the **embedded FD scope** (decompressed plain[464:]),
  offsets are FD offsets. This is the same scope as MEMMAPFD2/FD17DESC1
  raw-FD token counts (inner-FV LZMA payloads are not visible in raw FD,
  so inner-module copies of these strings do not appear — e.g. raw-FD
  `DXE Heap`×3 vs inner-FV×42 FD2-era, FD2BIN1).
- ASCII exact byte search, count + first-3 offsets.

| string | orig | FD2 | FD16 | FD17 | FD18 |
|---|---|---|---|---|---|
| `ArmArchTimerLib.c` | 0 [] | 1 [0xaa78] | 1 [0xaa78] | 1 [0xaa78] | 1 [0xaa78] |
| `TimerFreq` | 0 [] | 1 [0xac40] | 1 [0xac40] | 1 [0xac40] | 1 [0xac40] |
| `DXE Heap` | 3 [0x9510,0xa10a,0xb340] | 3 [0xa810,0xb432,0xc340] | 3 [0xa810,0xb432,0xc850] | 3 [same FD16] | 3 [same FD16] |
| `DXE Heap Upper` | 0 | 0 | 0 | 0 | 0 |
| `DRAM Above Kernel` | 1 [0xb148] | 1 [0xc148] | 5 [0xc148,0xc1d8,0xc2b0,…] | 5 [same FD16] | 5 [same FD16] |
| `DRAM Above Payload` | 1 [0xb1d8] | 1 [0xc1d8] | 2 [0xc460,0xc4f0] | 2 [same FD16] | 2 [same FD16] |

Reads (presence signals only, not descriptor counts — e.g. FD18 raw-FD
`DRAM Above Kernel` substring count stays 5 because D3 renames
`… 2/3/4/5` still contain the base substring; descriptor-level distinct
counts are FD18DESC1/CHANGEDESC1 territory, not re-derived here):
timer strings (D1) present iff R01-linked (FD2/FD16/FD17/FD18), absent
orig; `DXE Heap Upper` absent everywhere in raw FD scope (heap-fix
final form, cf. FD17DESC1 parsed-absent); Kernel/Payload substring
counts split 1/1 (orig/FD2, 71-desc table) vs 5/2 (FD16/FD17/FD18,
89-desc table) — the D3-era split, presence-level only.

## §3 Timer source chain re-verify (live, source-side only)

| link | file:line (live tree) | verbatim |
|---|---|---|
| reg read | `Mu_Basecore/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S:47` | `ASM_FUNC(ArmReadCntFrq)` |
| reg read | same `:48` | `mrs   x0, cntfrq_el0           // Read CNTFRQ` |
| getter call | `Mu_Basecore/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c:32` | `TimerFreq = ArmGenericTimerGetTimerFreq ();` |
| **assert** | same `:34` (`ArmArchTimerLib.c:34`) | `ASSERT (TimerFreq != 0);` |

FD17 el3 `msr cntfrq_el0`-class literal — **source-side only** (applied
FD17 build copy gone, EL3TARGET1; no binary literal claim this lane
beyond CNTFRQ1's prior count). Live source of the applied body is the
patch itself, target `PlatformHelper.S`
(`patches/el3-cnt-enable.patch:1-2` header), body lines:

```
19: +  mrs   x0, cntfrq_el0
20: +  cbnz  x0, 2f
21: +  ldr   x0, =19200000
22: +  msr   cntfrq_el0, x0
```

Pristine live stub (unpatched, `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`):
`:8 ASM_FUNC (PlatformAssemblyInitialize)` / `:9 // Nothing to do Here.`
— `cntfrq_el0` ×0 in pristine (harness-asserted). The `19200000` /
`cntfrq_el0` tokens exist live only via the patch above.

## §4 Module-level sizes (reusable parser reused, no new parser)

Reusable FV/FFS parser **exists** in `scripts/`:
`scripts/test-fd2bin1.py:81-131` (`embedded`/`fv_start`/`walk`/`inner_of`,
same pattern in `test-fd17bin1.py`). Reused verbatim-pattern walk this
lane (outer FV at FD+0, inner FV at base 8 after LZMA `FORMAT_ALONE`
decompress of the FV_IMAGE GUID_DEFINED section) — no new parser written
beyond this reuse. Limit: sizes are FFS/section payload sizes from the
walk; no PE disassembly, no translated/code-size claim beyond section
lengths.

| img | SEC FFS / TE (0x12) | inner FFS | DxeCore (0x05) FFS / PE32 | DisplayDxe FFS / PE32 / DEPEX |
|---|---|---|---|---|
| orig | 360376 / 360104 | 92 | 189488 / 189440 | 323770 / 323584 / 126 |
| FD2 | 495544 / 495272 | 94 | 214576 / 214528 | 323806 / 323584 / 162 |
| FD16 | 499640 / 499368 | 97 | 216112 / 216064 | 323806 / 323584 / 162 |
| FD17 | 499640 / 499368 | 97 | 216112 / 216064 | 323770 / 323584 / 126 |
| FD18 | 499640 / 499368 | 97 | 216112 / 216064 | 323770 / 323584 / 126 |

SEC GUID `9AFFB503-E643-4141-8B90-17E8588B1D35` type 0x03 all sides;
DxeCore GUID `D6A2CB7F-6A18-4E2F-B43B-9920A733700A`; DisplayDxe GUID
`4138022F-06C7-4F79-9C94-7E33B511A4E7` type 0x07. Matches FD2BIN1
(orig/FD2 rows) and FD17BIN1 (FD16/FD17 rows) independently re-measured.

## §5 Discriminator mapping (BOOTLANE1 §7 → this census)

| disc | census split (this lane, live) |
|---|---|
| D1 timer assert exposure | orig `ArmArchTimerLib.c`/`TimerFreq` 0/0; FD2/FD16/FD17/FD18 1/1 (FD scope; SEC TE offsets CNTFRQ1) |
| D3 memmap 71→89 | Kernel/Payload substring 1/1 (orig/FD2) vs 5/2 (FD16/FD17/FD18); `DXE Heap Upper` 0 all |
| D5 DxeCore R01 relink | DxeCore FFS 189488 (orig) → 214576 (FD2) → 216112 (FD16/FD17/FD18) |
| D6 DisplayDxe DEPEX gate | DEPEX 126 (orig/FD17/FD18) vs 162 (FD2/FD16); PE 323584 identical all |

## Harness

`scripts/test-bootlane2.py` (stdlib only, `nice -n 10`, ≤60 s): live
re-hash all 5 imgs (size+sha pins §1) + FD sha pins; raw-img census
all-0 assert; FD census counts+first-3 offsets per §2 table; module
sizes per §4 via reused walk; timer source lines §3 (ArchTimerSupport
:47/:48, ArmArchTimerLib.c:32/:34, patch :19-22, pristine stub);
audit tokens. `--seed`: FD17 embedded FD copied to
`tmp/phase-bootlane2/seed-fd17.fd`, `TimerFreq` byte flipped at FD
0xac40, pinned fd17 census check on seeded copy must FAIL rc1 (scratch
removed in-run).

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-bootlane2.py` | PASS rc0 | `logs/phase-bootlane2-harness.log` |
| `nice -n 10 python3 scripts/test-bootlane2.py --seed` | FAIL as required rc1 | `logs/phase-bootlane2-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-bootlane2-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-bootlane2-seed-postcleanup.log` |

Cleanup: `tmp/phase-bootlane2/` deleted entirely, verified absent
(`logs/phase-bootlane2-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-bootlane2.py`,
`logs/phase-bootlane2-*.log`.

## Verdict

`BOOTLANE2-CENSUS-NAMED` — 5/5 imgs MATCH (size+sha, no drift, none
missing); FD census (raw-img all-0 due gzip, FD scope §2) + module
sizes (§4, parser reused from `scripts/test-fd2bin1.py`) measured live;
timer chain `cntfrq_el0` read (`AArch64ArchTimerSupport.S:48`) →
`ArmArchTimerLib.c:32`/`:34 ASSERT` re-verified, el3 `msr cntfrq_el0`
source-side patch lines 19-22 (`19200000` set-if-zero) only.
