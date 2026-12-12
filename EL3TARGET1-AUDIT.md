# EL3TARGET1 audit — el3-cnt-enable.patch target in hakios tree FD17 built from

Lane EL3TARGET1. LIGHT: no builds, no device/flash, no QEMU.
Python stdlib grep/read only (harness also reads git blobs via
`git show`/`git ls-tree`, read-only), `nice -n 10`, <=45 s. Scratch only
`tmp/phase-el3target1/` (seed copy there, deleted at end; see Cleanup).
Logs: `logs/phase-el3target1-*.log`. Read-only on all trees (hash spot
below). Inputs read first: `SECPRINT1-AUDIT.md` (Moorea specimen order
`PlatformAssemblyInitialize` `_ModuleEntryPoint:23 < SecEntry:70 <
SecMain:110 PrintFirmwareVersion`), `CNTFRQ1-AUDIT.md` (FD16/FD17
patch=YES write=YES matrix + FD17 literal evidence),
`FD17HAKIOS1-AUDIT.md` (mapping table), `patches/el3-cnt-enable.patch`.

## Verdict

`EL3TARGET-HAKIOS-CONFIRMED`

| item | result | evidence |
|---|---|---|
| 1a hakios-devices clone alone holds target | NO-MATCH (expected sibling split) | `hakios-devices@85f10e23b8185adf854df78f63a721a0012b6240`: 1676 files, `PlatformHelper.S`=0, `ModuleEntryPoint.S`=0 (`logs/phase-el3target1-probe.log`) |
| 1b assembled hakios tree target file/function | YES | FD17HAKIOS1-AUDIT.md:31-32 sibling layout `(hakios-devices/, UniXNU/, uefi/)`; uefi sibling clone `0ae47b9ee63aacc8bca7122e3572eecc284e92d6` (:25) holds `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`, blob `375012cfa962cf20c34d5db7b2b04f2d23277c60`, `ASM_FUNC (PlatformAssemblyInitialize)` x1 |
| 1c `msr cntfrq_el0` / `19200000` in pristine clone | NO (0/0) | pristine stub quoted below; counts `cntfrq_el0`=0, `cnthctl_el2`=0, `19200000`=0, `msr cntfrq`=0 in both pristine specimens |
| 1d patch applied in FD17 build copy | YES (audit/log evidence; build copy gone) | FD17HAKIOS1-AUDIT.md:64 `el3-cnt-enable ... \| PlatformHelper.S \| APPLIES (git apply --check rc0)`; `logs/phase-fd17hakios1-mapping.log` `patching file Silicon/Qualcomm/MooreaPkg/.../PlatformHelper.S` + `el3-cnt-enable APPLIES`; `logs/phase-fd17hakios1-mapping2.log` el3 tokens True, applied sha `2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441`; CNTFRQ1-AUDIT.md:135-137 FD17 `<Q 19200000` x1 @FD `0x73030` |
| 2 PlatformHelper body divergence (pristine Moorea vs pristine hakios-uefi) | NONE | same git blob `375012cfa962cf20c34d5db7b2b04f2d23277c60`; per-token table Task 2. Applied-vs-pristine diff = patch lines only |
| 3 `_ModuleEntryPoint` order in hakios (FD17-rev) specimen | YES, before SecEntry | FD17 rev `bl PlatformAssemblyInitialize :17 < ldr x0,SecEntry :54 < blr x0 :60`; line/register shift vs live Moorea specimen `:23/:63/:70 blr x1` only, order unchanged |

Hash spot (read-only trees, before/after same in harness):
Moorea live `PlatformHelper.S` sha256
`a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8` (212 B);
live `ModuleEntryPoint.S` sha256
`1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39`;
patch sha256 `408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2`.

## Task 1 — hakios tree target, pristine vs FD17-applied distinction

Patch header target exact (`patches/el3-cnt-enable.patch:1-2`):

```
--- a/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S
+++ b/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S
```

FD17HAKIOS1 mapping names the same target
(`FD17HAKIOS1-AUDIT.md:64`): `el3-cnt-enable (patches/el3-cnt-enable.patch)`
-> `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`
| APPLIES (`git apply --check` rc0).

Where the file lives in the hakios assembly: `hakios-devices` alone is the
device/board repo (`85f10e2` per FD17HAKIOS1-AUDIT.md:5); it contains no
`PlatformHelper.S` and no `ModuleEntryPoint.S` (NO-MATCH, scope: full
`git ls-tree -r 85f10e2...`, 1676 files). FD17 was assembled in sibling
layout (FD17HAKIOS1-AUDIT.md:31-32: `(hakios-devices/, UniXNU/, uefi/)`,
`a71/board.toml` references `{uefi}` packages). The target sits in the
uefi sibling (Mu-Silicium uefi clone `0ae47b9ee63aacc8bca7122e3572eecc284e92d6`,
FD17HAKIOS1-AUDIT.md:25), installed into `tmp/phase-fd17hakios1/uefi/` for
the FD17 build — that scratch copy is gone
(`tmp/phase-fd17hakios1/` exists=False), so applied state rests on the
FD17HAKIOS1/mapping-log evidence in the table above, not a live re-read.

Pristine uefi-sibling target (git blob at FD17 rev `0ae47b9...`, identical
to live Moorea specimen; live uefi HEAD `6f7443ae...` descends from
`0ae47b9...` and the blob is unchanged):

```
/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S
8: ASM_FUNC (PlatformAssemblyInitialize)
9:   // Nothing to do Here.
10:   ret
```

`PlatformAssemblyInitialize` present: YES x1 (`:8`). `msr cntfrq_el0` /
`19200000` in pristine clone: **N** — `cntfrq_el0` x0, `cnthctl_el2` x0,
`19200000` x0, `msr   cntfrq_el0` x0, `msr   cnthctl_el2` x0, `CurrentEL` x0,
`cbnz` x0. FD17HAKIOS1-AUDIT.md:48 pristine quote agrees:
`PlatformHelper.S content // Nothing to do Here. + ret`.
Pristine-vs-applied: pristine = stub above (no cntfrq lines); FD17 applied
copy = stub + patch body (Task 2), evidenced by mapping row/log + canonical
grep el3 tokens (`cnthctl_el2`/`cntfrq_el0`/`19200000` True,
FD17HAKIOS1-AUDIT.md:86) + applied-file sha `2caf2056...` in
`logs/phase-fd17hakios1-mapping2.log`, corroborated by CNTFRQ1-AUDIT.md:135
FD17 binary literal x1 @`0x73030`.

## Task 2 — specimen divergence: Moorea vs hakios PlatformAssemblyInitialize body

Pristine-vs-pristine diff: **none** — same blob
`375012cfa962cf20c34d5db7b2b04f2d23277c60`, byte-identical stub lines 8-10.
Per-tree token counts (Moorea live `/home/signalss/a71/uefi/...MooreaPkg/...`
= hakios FD17-rev uefi sibling):

| token | Moorea pristine | hakios pristine (FD17 rev) |
|---|---|---|
| `PlatformAssemblyInitialize` | 1 | 1 |
| `// Nothing to do Here.` | 1 | 1 |
| `cntfrq_el0` | 0 | 0 |
| `cnthctl_el2` | 0 | 0 |
| `19200000` | 0 | 0 |
| `CurrentEL` (EL2 guard) | 0 | 0 |
| `cbnz` (set-if-zero) | 0 | 0 |

Applied-body delta (patch only, FD17 applied copy per Task 1 evidence;
`patches/el3-cnt-enable.patch` counts: `cntfrq_el0` x2, `cnthctl_el2` x2,
`19200000` x1, `msr cntfrq_el0` x1, `msr cnthctl_el2` x1):

```
12:   mrs   x0, CurrentEL
13:   cmp   x0, #0x8
14:   b.ne  1f
15:   mrs   x1, cnthctl_el2
16:   orr   x1, x1, #(BIT0 | BIT1)
17:   msr   cnthctl_el2, x1
18: 1:
19:   mrs   x0, cntfrq_el0
20:   cbnz  x0, 2f
21:   ldr   x0, =19200000
22:   msr   cntfrq_el0, x0
23: 2:
```

EL2 `cnthctl_el2` guard lines and CNTFRQ set-if-zero lines exist only via
this patch in FD17; pristine specimens have neither. No other body
divergence between Moorea and hakios-uefi specimens.

## Task 3 — order in hakios tree (_ModuleEntryPoint before SecEntry)

Hakios FD17-rev specimen:
`Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`
at uefi rev `0ae47b9ee63aacc8bca7122e3572eecc284e92d6` (blob
`0c05ffa35647ef771284b5a308165c9e9a03cd59`), 63 lines:

```
15: ASM_FUNC (_ModuleEntryPoint)
17:   bl    ASM_PFX (PlatformAssemblyInitialize)
36: ASM_PFX (MainEntryPoint):
54:   ldr   x0, =ASM_PFX (SecEntry)
60:   blr   x0
```

Order: `bl PlatformAssemblyInitialize :17 < SecEntry load :54 < blr x0 :60`
— **YES**, patch write site executes before transfer to `SecEntry` in the
FD17 hakios specimen. (SECPRINT1 chain then continues `SecEntry ->
SecMain:110 PrintFirmwareVersion`, unchanged by this lane.)

Moorea/live specimen (SECPRINT1-AUDIT.md Task 3, live HEAD
`ModuleEntryPoint.S`, 73 lines) for comparison — line/register shift only:

```
15: ASM_FUNC (_ModuleEntryPoint)
23:   bl    ASM_PFX (PlatformAssemblyInitialize)
63:   ldr   x1, =ASM_PFX (SecEntry)
70:   blr   x1
```

Exact differing lines vs FD17-rev specimen: call site `:17` vs `:23`;
SecEntry load `ldr x0` `:54` vs `ldr x1` `:63`; transfer `blr x0` `:60` vs
`blr x1` `:70`; FD17-rev `blr x1` x0 / live `blr x0` x0. Order relation
identical. NO-MATCH scope note: `hakios-devices@85f10e2` alone has no
`ModuleEntryPoint.S` (0/1676 files); order evidence is the uefi-sibling
SEC specimen at the FD17 rev, which is the tree FD17 built from.

Boot-priority read: confirmed for FD17 — target, pristine stub, patch
application, and write-before-SecEntry order all match the Moorea specimen
SECPRINT1 proved, so CNTFRQ1's FD17 patch=YES/write=YES matrix cell stands
on the hakios tree itself, not only on the live Moorea clone.

## Harness

`scripts/test-el3target1.py` (stdlib, <=30 s): live re-grep of actual
trees — patch header/tokens/sha; Moorea live stub counts (0s) + sha;
FD17-rev (`0ae47b9...`) PlatformHelper blob `375012c...` + body equality
with Moorea live; FD17-rev ModuleEntryPoint order (`:17<:54<:60`, `blr x0`
x1/`blr x1` x0) vs live HEAD order (`:23<:63<:70`); hakios-devices@85f10e2
NO-MATCH counts (1676 files, 0/0); FD17HAKIOS1/CNTFRQ1/SECPRINT1 audit
tokens; FD17 mapping/mapping2 log tokens + applied sha; FD17 build-copy
absence; this audit's verdict token. `--seed`: flips
`PlatformAssemblyInitialize`->`PlatformAssemblyInitializ9` in a tmp copy of
Moorea PlatformHelper.S under `tmp/phase-el3target1/` (harness deletes the
scratch dir), pinned-token check on the seed copy must FAIL rc1. Logs:
`logs/phase-el3target1-harness.log` (PASS rc0),
`logs/phase-el3target1-seed.log` (FAIL rc1), cleanup +
post-cleanup reruns logged likewise (`logs/phase-el3target1-probe.log`
precursor census).

## Cleanup

Scratch `tmp/phase-el3target1/` deleted after runs and verified absent
(`logs/phase-el3target1-cleanup.log`); harness re-run post-cleanup PASS,
seed post-cleanup FAIL rc1 (see postclean logs). Trees/FDs read-only
throughout (hash spot above). Deliverables ONLY: this audit,
`scripts/test-el3target1.py`, `logs/phase-el3target1-*.log`.
