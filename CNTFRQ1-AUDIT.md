# CNTFRQ1 audit — per-build CNTFRQ write / SEC assert presence (orig/FD2/FD16/FD17)

Lane CNTFRQ1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib
grep/strings only, `nice -n 10`, <=45 s. Scratch only
`tmp/phase-cntfrq1/` (deleted at end; see Cleanup). Logs:
`logs/phase-cntfrq1-*.log`. Read-only on trees/`out/`.
Inputs read first: `TIMERASSERT1-AUDIT.md`, `patches/el3-cnt-enable.patch`,
`FD17HAKIOS1-AUDIT.md`, `FD16BUILD-AUDIT.md`, `SECTE1-AUDIT.md`,
`FD17BIN1-AUDIT.md` (plus `CNTFIX1-AUDIT.md`, `patches/fd14-stack.patch`).

## Verdict

`CNTFRQ-TABLE-NAMED` — all 4x3 cells resolved (no unresolved cells).
Incoming hardware `CNTFRQ_EL0` value left by XBL/EL3 remains
UNRESOLVED per TIMERASSERT1-AUDIT.md:128 (not a per-build cell).

| build | el3-cnt patch in stack | SEC assert path (`ArmArchTimerLib.c` / `TimerFreq != 0`) | CNTFRQ_EL0 write in built SEC | CNTHCTL_EL2 enable (distinct) |
|---|---|---|---|---|
| orig | NO | NO (0 / 0) | NO | NO |
| FD2 | NO | YES (1 / 1) | NO | NO |
| FD16 | YES | YES (1 / 1) | YES (patch, set-if-zero 19200000) | YES (patch, EL2-only) |
| FD17 | YES | YES (1 / 1) | YES (patch, set-if-zero 19200000) | YES (patch, EL2-only) |

Matrix short: orig patch=NO assert=NO; FD2 patch=NO assert=YES;
FD16 patch=YES assert=YES; FD17 patch=YES assert=YES.

## Task 1 — el3-cnt-enable patch in stack per build

Patch mechanism (`patches/el3-cnt-enable.patch:19-22`, quoted):
`mrs x0, cntfrq_el0` / `cbnz x0, 2f` / `ldr x0, =19200000` /
`msr cntfrq_el0, x0` — set-if-zero write of 19200000 in
`PlatformAssemblyInitialize` (`PlatformHelper.S`, MooreaPkg
PlatformSecLib), called first from `_ModuleEntryPoint` before
`SecMain` (CNTFIX1-AUDIT.md:28-30).

- orig: **NO**. Pristine hakios PlatformHelper.S quoted in
  FD17HAKIOS1-AUDIT.md:48 as `// Nothing to do Here.` + `ret`
  (pre-patch state covers orig base); live grep of
  `HAKIOSORIG1-AUDIT.md`/`FD2-REPORT.md`/`FD2BIN1-AUDIT.md` for
  `el3-cnt|PlatformHelper|cntfrq|19200000|cnthctl`: 0 hits each
  (`logs/phase-cntfrq1-probe.log` precursor shell census). Patch is
  an FD14-stack addition (CNTFIX1-AUDIT.md:58-64 "Stack position for
  FD14 ... Apply on top of the FD12 stack"), postdating orig.
- FD2: **NO**. TIMERASSERT1-AUDIT.md:74 quoted: "`19200000` count
  **0**. Only occurrence: our later patch
  `patches/el3-cnt-enable.patch:21` ... — FD14-stack patch per
  CNTFIX1-AUDIT.md, absent from FD2 stack (FD2-REPORT.md mentions:
  0; live stub unpatched)". Introduction point is
  `patches/fd14-stack.patch:8` `+PATCH_CNT="$ROOT/patches/el3-cnt-enable.patch"`
  and `:34` `+apply_patch el3-cnt-enable ... PlatformHelper.S fatal`.
- FD16: **YES**. FD16BUILD-AUDIT.md:26 quoted: "FD16 = canonical
  FD12 stack + fd14-stack script changes + el3-cnt-enable + merged9
  AML/DSL + heap-fix/heap2, WITHOUT sec-dxe-trace"; :30
  "`apply_patch el3-cnt-enable` in the workcopy patches ONLY the
  scratch rsync copy `$SCRATCH/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`";
  :31 patch order includes el3-cnt-enable (heap-fix, heap2-fix,
  el3-cnt-enable, xhci-input, dwc3-host); :56 built-tree
  `PlatformHelper.S` tokens True (`cnthctl_el2`, `cntfrq_el0`,
  `19200000`), sha `2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441`.
- FD17: **YES**. FD17HAKIOS1-AUDIT.md:64 table row: el3-cnt-enable
  (`patches/el3-cnt-enable.patch`) -> `PlatformHelper.S` | APPLIES
  (`git apply --check` rc0); :86 canonical grep asserts OK incl.
  el3 tokens `cnthctl_el2`/`cntfrq_el0`/`19200000`. Note :71:
  fd14-stack *file* patch is NOT-APPLICABLE for FD17 (target script
  absent in hakios tree) but "its uefi deltas mapped individually
  above" — el3 is one of those mapped deltas, so YES.

## Task 2 — SEC assert-path presence (live strings census, 4 builds)

Method reused from FD2BIN1/SECTE1 (SECTE1-AUDIT.md:20-31 quoted):
Android boot header v1, kernel size at img+8, kernel at offset 2048,
gzip via `zlib.decompressobj(31)` stopping at gzip EOF; plain =
464 B BootShim + 3145728 B FD; outer FV/FFS walk, SEC is first outer
FFS at FD+0x48 GUID `9AFFB503-E643-4141-8B90-17E8588B1D35` type
0x03, sections [0x18 240 B, 0x12 TE]. ASCII strings >=8 over whole
TE payload. Census actuals (`logs/phase-cntfrq1-probe.log`):

| build | img (B/sha prefix) | FD sha prefix | SEC FFS B / TE B | TE sha256 | TE hdr | ascii>=8 unique | `ArmArchTimerLib.c` | `TimerFreq != 0` |
|---|---|---|---|---|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | 1488896 / `82aad9fb` | `b908c665` | 360376 / 360104 | `1338b760ce238630626eeec5a069950c8a3d776842cdf18ceb3d648425124b42` | nsec 79 entry 0x57000 | 272 | 0 | 0 |
| FD2 `out/Mu-a71-boot-bisect.img` | 1517568 / `c4ff708b` | `0c30ac8a` | 495544 / 495272 | `451d762c609ccec8b4b2564012723c7025723c7ce4d047331d349f5853eea5f7` | nsec 111 entry 0x78000 | 276 | 1 @TE 0xa920 | 1 @TE 0xaae8 |
| FD16 `out/Mu-a71-boot16-fd16.img` | 1564672 / `daf48e92` | `1b12a6d2` | 499640 / 499368 | `c0dc86a06c7a1f7ef214c9a4c3371c3e378832a56c079fc74a59b80d8e4535e5` | nsec 111 entry 0x79000 | 287 | 1 @TE 0xa920 | 1 @TE 0xaae8 |
| FD17 `out/Mu-hakios-fd17.img` | 1564672 / `f155fde3` | `1521ec9d` | 499640 / 499368 | `bf6aa25d11d7b3d4d1d7eccd71335492db31719ec1d153339c728ae8ec6bc33c` | nsec 111 entry 0x79000 | 287 | 1 @TE 0xa920 | 1 @TE 0xaae8 |

Cross-checks MATCH: SECTE1-AUDIT.md:36-37 orig/FD2 SEC FFS+TE
shas/sizes and :106-107 FD2-only offsets 0xA920/0xAAE8;
FD17BIN1-AUDIT.md:53-55 "SEC ... 499640 B both ... TE 499368 B
both" and :80 TE sha prefixes `bf6aa25d`/`c0dc86a0`, :132
"`ArmArchTimerLib.c` in SEC TE 1/1" for FD16/FD17 (this lane adds
actual `TimerFreq != 0` 1/1 both, same offsets as FD2).
Timer-containing ascii strings: orig `[]`, FD2/FD16/FD17 exactly
`['ArmArchTimerLib.c', 'TimerFreq != 0']`.
Assert semantics (TIMERASSERT1-AUDIT.md:36-44,62,96-112):
`TimerFreq = ArmGenericTimerGetTimerFreq()` -> `ArmReadCntFrq()`
-> `mrs x0, cntfrq_el0`; SEC-reachable via
`SecMain -> PrintFirmwareVersion -> DEBUG("\n") ->
FrameBufferSerialPortLib -> MicroSecondDelay -> NanoSecondDelay ->
GetPlatformTimerFreq -> ASSERT (TimerFreq != 0)`. Orig lacks the
string because orig SecLogSerialPortLib pulls no TimerLib
(TIMERASSERT1-AUDIT.md:94; SECTE1 R01 relink is the FD2 change).

## Task 3 — CNTFRQ-write vs enable distinction (beyond the patch)

Patch does TWO distinct things (`patches/el3-cnt-enable.patch:12-22`):
(1) EL2-only enable: `CurrentEL == 0x8` branch sets
`cnthctl_el2 |= BIT0|BIT1` (EL1PCTEN|EL1PCEN) via
`msr cnthctl_el2, x1`; (2) CNTFRQ write after the branch merges:
`mrs x0, cntfrq_el0; cbnz x0, 2f; ldr x0, =19200000;
msr cntfrq_el0, x0` — set-if-zero only. It does NOT touch CNTVCR
(no token in patch), CNTV_CTL, or CNTCR.EN ("CNTCR.EN is EL3-owned
(XBL) and cannot be set from here", patch:11; CNTFIX1-AUDIT.md:20-23).

Beyond-patch tree source (live scoped grep, `logs/phase-cntfrq1-probe.log`):
- MooreaPkg + a71Pkg (`uefi/Silicon/Qualcomm/MooreaPkg` 5 files +
  `uefi/Platforms/Samsung/a71Pkg` 13 files, extensions
  .S/.c/.h/.inc/.dsc): `cntfrq_el0`=0, `cnthctl_el2`=0,
  `cntvcr`/`CNTVCR`=0, `19200000`=0, `ArmWriteCntFrq`=0,
  `ArmGenericTimerSetTimerFreq`=0 in both trees;
  `PlatformAssemblyInitialize`=1 (the Moorea PlatformHelper.S stub).
- Live Moorea `PlatformHelper.S` quoted (stub, unpatched):
  `ASM_FUNC (PlatformAssemblyInitialize)` / `// Nothing to do Here.` /
  `ret` — writes nothing, enables nothing.
- Write primitive exists but is dead: feed
  `ArmGenericTimerPhyCounterLib.c:49` `ArmGenericTimerSetTimerFreq (`
  definition, `:53` `ArmWriteCntFrq (FreqInHz);`, `:62`
  `return ArmReadCntFrq ();`; Virt variant same setter :49/:53;
  header decl `ArmGenericTimerCounterLib.h:32`. Live scoped count:
  `ArmGenericTimerSetTimerFreq` = 3 files x1 (header + Phy def +
  Virt def) in feed ArmPkg, 0 files in uefi `Silicon/` and
  `Platforms/` — zero callers (TIMERASSERT1-AUDIT.md:73 same result).

Binary corroboration per build (8-byte little-endian 19200000
literal-pool search in SEC FFS; register-name strings are absent
from all TEs, count 0, so strings alone cannot show the write):
orig 0, FD2 0, FD16 1 and FD17 1, both at FD offset 0x73030
(inside SEC FFS). This matches Task 1 exactly: the literal exists
iff the patch was compiled in.

Per-build Task 3 summary: orig/FD2 — no CNTFRQ write and no
CNTHCTL enable in built SEC (stub PlatformHelper, dead primitive
only, no CNTVCR token anywhere scoped). FD16/FD17 — CNTFRQ write
YES solely via the el3 patch applied in the built tree (FD16
built-tree sha/tokens FD16BUILD-AUDIT.md:56; FD17 mapping+grep
FD17HAKIOS1-AUDIT.md:64,86; FD17BIN1-AUDIT.md:133-134 "el3-cnt-enable
-> SEC TE same size, normalized-equal (compiled in both)"), plus
the separate EL2-only CNTHCTL enable in the same patch; no other
writer beyond the patch in any build.

Boot-priority read: FD2 is the exposed cell — assert present, no
writer (fires iff incoming CNTFRQ_EL0==0). FD16/FD17 keep the
assert but program CNTFRQ_EL0 set-if-zero before SecMain, so the
zero path is closed by SEC itself (a nonzero XBL value, right or
wrong, is preserved). Orig has neither assert nor writer in SEC.

## Harness

`scripts/test-cntfrq1.py` (stdlib, <=45 s): live re-extraction of
all 4 imgs (pinned img/FD/SEC-FFS/TE sha+size, TE hdr nsec/entry),
strings census (`ArmArchTimerLib.c`/`TimerFreq != 0` counts+offsets
0/1/1/1, ascii>=8 unique 272/276/287/287), `<Q 19200000` SEC counts
0/0/1/1 with FD offset 0x73030 for FD16/FD17, patch tokens
(`cntfrq_el0` x2, `cnthctl_el2` x2, `19200000` x1, msr lines),
live Moorea stub (cntfrq/cnthctl/19200000/msr all 0, stub line x1),
Moorea+a71Pkg scoped zeros (incl. CNTVCR), feed setter 3 defs/decl
with 0 callers in uefi Silicon/Platforms, TIMERASSERT1/SECTE1/
FD16BUILD/FD17HAKIOS1/FD17BIN1 audit tokens, this audit's verdict
and matrix tokens. `--seed`: flips `TimerFreq` byte in a tmp copy
of FD17 SEC TE under `tmp/phase-cntfrq1/` (harness deletes it),
pinned TE sha check must FAIL rc1. Logs:
`logs/phase-cntfrq1-harness.log` (PASS rc0),
`logs/phase-cntfrq1-seed.log` (FAIL rc1), post-cleanup reruns
`logs/phase-cntfrq1-harness-postcleanup.log` /
`logs/phase-cntfrq1-seed-postcleanup.log`,
`logs/phase-cntfrq1-cleanup.log`, probe `logs/phase-cntfrq1-probe.log`.

## Cleanup

Scratch `tmp/phase-cntfrq1/` deleted after runs and verified
absent; harness re-run post-cleanup PASS, seed post-cleanup FAIL
rc1 (see postclean logs). Trees/`out/` read-only throughout.
Deliverables ONLY: this audit, `scripts/test-cntfrq1.py`,
`logs/phase-cntfrq1-*.log`.
