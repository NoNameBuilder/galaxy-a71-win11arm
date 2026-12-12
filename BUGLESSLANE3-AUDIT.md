# BUGLESSLANE3-AUDIT — memmap-heap-fix precondition gap closed (fwregions located, chain proven)

Lane BUGLESSLANE3 round 3. LIGHT host-only, NO builds, NO device/flash,
NO QEMU/network. Python stdlib + system `patch` on scratch copies only,
`nice -n 10`, timeout 10 s/patch. Scratch ONLY `tmp/phase-buglesslane3/`
(cleaned, verified absent at end). Logs `logs/phase-buglesslane3-*.log`.
Harness `scripts/test-buglesslane3.py`. Original trees read-only source;
never edited in place (harness re-hashes source+patches before/after).

## Verdict

`BUGLESSLANE3-FWREGIONS-INSUFFICIENT-MSA+RESERVED-REQUIRED-HEAPFIX-RC0-CANONICAL`
— fwregions patch IS on disk (live listing below), but fwregions alone
does NOT satisfy the heap-fix preimage, and fwregions itself does not
apply to pristine. Tasked sequences from pristine both fail at the
fwregions step: A `fwregions -> reserved2 -> heap-fix` rc `[1,0,1]`,
B `fwregions -> heap-fix` rc `[1,1]` (`--fuzz=0`, never forced).
The exact heap-fix preimage is produced only by the canonical chain
`msa -> fwregions -> reserved` (reserved2/modem are offset-only there):
on that chain heap-fix applies rc0, and the renamed
`{"DXE Heap", 0x9A917000, 0x012E9000, ...}` line is the sole exact-name
heap descriptor (DXE Heap Upper x0). Round-2 gap (BUGLESSLANE2 §2/§5:
heap-fix rc1 `Hunk #1 FAILED at 94.` on pristine+reserved2) is thus
explained and closed, with fwregions positioned at FD17 step 6 of 18.

## 1. fwregions patch located (live patches/ listing)

`patches/` listing live at audit time includes
`a71pkg-memmap-fwregions.patch` (plus msa/reserved/reserved2/modem/
memmap-heap-fix/memmap-heap2-fix; full filtered listing in harness log
`PATCHES-DIR ...` lines). NOT-ON-DISK path (§5) does not apply.

| patch file | size B | live sha256 | diff headers verbatim | hunk verbatim |
|---|---|---|---|---|
| `patches/a71pkg-memmap-fwregions.patch` | 2363 | `f288505573cb79b05a948d78c46617f43ca21d975e408e97eff9a006e35bb16a` | `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` / `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `@@ -45,14 +45,19 @@` |
| `patches/a71pkg-memmap-msa.patch` | 1523 | `2e08f24a0113d4b3f183e98ace2e413960dcd1137bde4e82b3f0432e1e9016ef` | same MemoryMapLib.c a/b headers | `@@ -45,7 +45,14 @@` |
| `patches/a71pkg-memmap-reserved.patch` | 1715 | `8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd` | same MemoryMapLib.c a/b headers | `@@ -63,7 +63,18 @@` |
| `patches/a71pkg-memmap-reserved2.patch` | 3579 | `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67` | same MemoryMapLib.c a/b headers | `@@ -33,14 +33,40 @@` |
| `patches/a71pkg-memmap-modem.patch` | 1108 | `b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd` | same MemoryMapLib.c a/b headers | `@@ -44,6 +44,12 @@` |
| `patches/memmap-heap-fix.patch` | 1282 | `aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975` | same MemoryMapLib.c a/b headers | `@@ -94,7 +94,13 @@` |
| `patches/memmap-heap2-fix.patch` (header-only here, not applied) | 1445 | `490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f` | same MemoryMapLib.c a/b headers (after 6-line `#` preamble) | `@@ -106,6 +106,12 @@` |

Live pristine source (read-only):
`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
(and hakios copy `/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`,
same sha, harness-asserted), 9123 B, sha256
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`.
FD17 mapping row verbatim (FD17HAKIOS1:57):
`| memmap-fwregions (\`patches/a71pkg-memmap-fwregions.patch\`) | \`MemoryMapLib.c\` | APPLIES |`;
heap-fix row (FD17HAKIOS1:62):
`| memmap-heap-fix (\`patches/memmap-heap-fix.patch\`) | \`MemoryMapLib.c\` | APPLIES (in canonical sequence; alone on pristine it would be NO-OP) |`.

### Preimage: what heap-fix needs vs what fwregions adds

Heap-fix hunk `@@ -94,7 +94,13 @@` needs, verbatim (context then removed line):

```
   {"PIL IPA FW", 0x9A900000, 0x00010000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
   {"PIL IPA GSI", 0x9A910000, 0x00005000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
   {"PIL GPU", 0x9A915000, 0x00002000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
-  {"DXE Heap Upper", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
```

Live pristine MemoryMapLib.c has none of those four lines: pristine
heap area is exactly (lines 47-49):

```
  {"PIL Reserved", 0x8AB00000, 0x0CB00000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},
  {"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"Sched Heap", 0x9BC00000, 0x00400000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},
```

Fwregions-added lines (its `+` side, verbatim key lines) satisfy only
the precursor, NOT the heap-fix preimage — its Upper line differs in
both base and length, and it adds no PIL IPA lines:

```
+  {"PIL CDSP Heap Tail", 0x97700000, 0x00800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
+  {"PIL ADSP", 0x97F00000, 0x02800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
+  {"PIL NPU", 0x9A880000, 0x00080000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
+  {"DXE Heap Upper", 0x9A900000, 0x01300000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
```

Fwregions also has its own precondition: its removed lines are exactly
msa-added lines (harness-asserted verbatim both sides):

```
-  {"DXE Heap", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
-  {"DXE Heap Upper", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
-  // WLAN MSA (wlan_msa_mem 0x9A700000+0x180000) sits inside the stock
```

The exact heap-fix preimage is added by **reserved** (R11), consuming
the fwregions Upper line: reserved removes
`{"DXE Heap Upper", 0x9A900000, 0x01300000, ...}` and adds the three
PIL IPA context lines plus the exact removed heap-fix line:

```
+  {"PIL IPA FW", 0x9A900000, 0x00010000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
+  {"PIL IPA GSI", 0x9A910000, 0x00005000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
+  {"PIL GPU", 0x9A915000, 0x00002000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
+  {"DXE Heap Upper", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
```

So the precondition chain is `msa (R08) -> fwregions (R09) -> reserved
(R11) -> heap-fix (R18)`; reserved2 (R12) and modem (R10, comment-only)
touch other MemoryMapLib.c regions and only shift heap-fix by offsets
(+26 reserved2 lines above it, +6 modem lines above it), proven by
tree D rc0 without reserved2 (§2). PATCHSTACK1:114-117 quotes the same
full substack: `(E) after the full FD memmap substack (msa, fwregions,
reserved, reserved2, modem, heap-fix; ...)`.

## 2. Sequence proof on fresh copies (`patch -p1`, fuzz recorded, never forced)

Form per invocation: `nice -n 10 patch --batch --fuzz=0 -p1 -d <tree> -i <patch>`
(timeout 10 s). Fuzz is 0 in every step below (recorded per step in
harness log `APPLY ... fuzz=0`); offsets at fuzz=0 are exact-context
shifts, not fuzz. Each tree starts from a fresh pristine copy.

| tree | sequence | step rcs (fuzz=0) | verbatim key stdout |
|---|---|---|---|
| A (tasked) | fwregions -> reserved2 -> heap-fix | `[1, 0, 1]` | fwregions `Hunk #1 FAILED at 45.` / `1 out of 1 hunk FAILED -- saving rejects to file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c.rej`; reserved2 clean; heap-fix `Hunk #1 FAILED at 94.` |
| B (tasked, no reserved2) | fwregions -> heap-fix | `[1, 1]` | fwregions `Hunk #1 FAILED at 45.`; heap-fix `Hunk #1 FAILED at 94.` |
| C (canonical, FD17 MM steps 5-12 subset) | msa -> fwregions -> reserved -> reserved2 -> modem -> heap-fix | `[0, 0, 0, 0, 0, 0]` | reserved `succeeded at 57 (offset -6 lines)`; modem `succeeded at 70 (offset 26 lines)`; heap-fix `succeeded at 100 (offset 6 lines)` |
| D (canonical minus reserved2/modem) | msa -> fwregions -> reserved -> heap-fix | `[0, 0, 0, 0]` | heap-fix `succeeded at 68 (offset -26 lines)` (reserved2 absence = -26 offset only) |
| E (stage probe, stops pre-heap-fix) | msa -> fwregions -> reserved | `[0, 0, 0]` | reserved `succeeded at 57 (offset -6 lines)`; heap state after each stage in §3 |

Post-apply copy sha256/size (harness-asserted, unseeded):

| tree end | size B | sha256 |
|---|---|---|
| A (reserved2 only applied) | 11104 | `62df5db0e18d89e54fe8b4d3662945ebcf14d6ea28383f47a12a415d70108020` |
| B (unchanged pristine) | 9123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| C (canonical incl. heap-fix) | 13521 | `9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b` |
| D (canonical, no reserved2/modem) | 11167 | `d7bc0ee20e1984a82add5605596a2f92cd5d00e6c077a74124ede257e9fe5233` |
| E (pre-heap-fix, after reserved) | 10822 | `a8081afe77f34ef46d5426ace840f9b75246d664d47a7d1de088a59272972926` |

Reject sets: A/B leave only `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c.rej`;
C/D/E leave no `.rej`. No `--force` used anywhere. A/B failure cause is
the missing msa+reserved precondition (fwregions fails first at 45;
heap-fix then still lacks the 0x9A917000 Upper line and PIL IPA
context), NOT reserved2: B without reserved2 fails identically, and D
without reserved2/modem succeeds rc0 once msa+fwregions+reserved ran.

## 3. Heap-name end state (exact-name descriptor lines, sole-site proof)

Counts are exact-name lines `{"DXE Heap",` / `{"DXE Heap Upper",`
(comment mentions in heap-fix additions excluded by the `{"` anchor).
Four verbatim stage lines (≤4 quotes):

```
  {"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"DXE Heap Upper", 0x9A900000, 0x01300000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"DXE Heap Upper", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
```

| stage (copy) | `{"DXE Heap",` count | sole such line | `{"DXE Heap Upper",` count | sole such line |
|---|---|---|---|---|
| pristine (B end) | 1 | 0x97700000+0x04500000 line above | 0 | — |
| E after msa+fwregions | 0 | — (fwregions removed the msa low DXE Heap segment) | 1 | 0x9A900000+0x01300000 line above |
| E after reserved (pre-heap-fix) | 0 | — | 1 | 0x9A917000+0x012E9000 line above |
| C/D end (post heap-fix) | 1 | 0x9A917000+0x012E9000 line above — same addr/len as the removed Upper line, renamed | 0 | — |

Renamed-sole-site proof: post-heap-fix there is exactly one
`{"DXE Heap",` descriptor line and zero `{"DXE Heap Upper",` lines in
both C and D copies (harness `check_end`), at the former Upper range
`0x9A917000+0x012E9000`. This matches FD17DESC1 attribution
`R18=1` (`DXE Heap` rename, range `0x9A917000+0x012E9000`) and
FD17HAKIOS1:79 final line, quoted in §4 table note. A-end keeps the
pristine 0x97700000 DXE Heap line x1 (heap-fix rejected) — not
heap-fix evidence, same trap BUGLESSLANE2 §4 flagged.

## 4. Canonical FD17 stack restated (18 APPLIES rows, FD17HAKIOS1:50-75)

Order below is the FD17HAKIOS1 mapping-table order (`18 APPLIES
(15 patches + 3 script steps)`, FD17HAKIOS1:74). MemoryMapLib.c column
is header-derived live (`--- a/`/`+++ b/` targets parsed by harness
for the 6 MM patches + heap2; other rows from their patch headers /
FD17HAKIOS1 target column). R-rows from FD17DESC1:94-99:
`**R08=1** (\`WLAN MSA\`)`, `**R09=3** (PIL CDSP Heap Tail / PIL ADSP /
PIL NPU)`, `**R11=3** (PIL IPA FW / PIL IPA GSI / PIL GPU)`,
`**R12=13** (6 Reserv carves + 7 Conv segments incl. same-name shrunk
DRAM Above Kernel/Payload)`, `**R18=1** (\`DXE Heap\` rename, range
\`0x9A917000+0x012E9000\`)`, `R10/R19 comment-only negatives`.

| # | FD17 delta (patch file) | touches MemoryMapLib.c? | split attribution / note |
|---|---|---|---|
| 1 | windows-acpi (`patches/a71pkg-windows-acpi.patch`) | N (a71.dsc, a71.fdf, AcpiTables.inf) | — |
| 2 | mu-sister-sync (`patches/a71pkg-mu-sister-sync.patch`) | N (a71.dsc) | — |
| 3 | fv-trim-fix (`patches/a71pkg-fv-trim-fix.patch`) | N (DXE.inc, APRIORI.inc) | — |
| 4 | moorea-fixed-acpi (`patches/a71pkg-moorea-fixed-acpi.patch`) | N (AcpiTables.inf) | — |
| 5 | memmap-msa (`patches/a71pkg-memmap-msa.patch`) | Y | R08=1 WLAN MSA; creates DXE Heap 0x03000000 + Upper 0x9A880000 |
| 6 | memmap-fwregions (`patches/a71pkg-memmap-fwregions.patch`) | Y | R09=3 PIL CDSP Heap Tail/PIL ADSP/PIL NPU; Upper -> 0x9A900000+0x01300000 |
| 7 | memmap-reserved (`patches/a71pkg-memmap-reserved.patch`) | Y | R11=3 PIL IPA FW/GSI/GPU; Upper -> 0x9A917000+0x012E9000 (heap-fix preimage) |
| 8 | memmap-reserved2 (`patches/a71pkg-memmap-reserved2.patch`) | Y | R12=13 DRAM Above Kernel/Payload splits; heap offset +26 only |
| 9 | gic-timer-fix (`patches/a71pkg-gic-timer-fix.patch`) | N (a71.dsc) | — (interleaved non-MM step between reserved2 and modem) |
| 10 | memmap-modem (`patches/a71pkg-memmap-modem.patch`) | Y | R10 comment-only negative; heap offset +6 only |
| 11 | memmap-heap-fix (`patches/memmap-heap-fix.patch`) | Y | R18=1 rename Upper 0x9A917000 -> DXE Heap (sole site, §3) |
| 12 | memmap-heap2-fix (`patches/memmap-heap2-fix.patch`) | Y | R19 comment-only negative; header-only in this lane (PATCHSTACK1:118-122 fuzz=0 note) |
| 13 | el3-cnt-enable (`patches/el3-cnt-enable.patch`) | N (PlatformHelper.S) | — |
| 14 | xhci-input (`patches/a71pkg-xhci-input.patch`) | N (DXE.inc, SiliciumPkg.dsc.inc) | — |
| 15 | dwc3-host (`patches/a71pkg-dwc3-host.patch`) | N (DXE.inc, APRIORI.inc) | — |
| 16 | moorea-fixed AML step (`acpi/moorea-fixed/*.aml`) | N (script copy to Silicium-ACPI AMLs) | script step, no patch header |
| 17 | merged9 DSDT step (`acpi/merged9/a71-merged9.dsl`, `iasl -vw 6035`) | N (Silicium-ACPI DSDT.aml) | script step, no patch header |
| 18 | DWC3 vendor step (`vendor/dwc3-host/Binaries/`) | N (uefi Binaries/a71 drivers) | script step, no patch header |

Outside the 18: `fd11-defaults` + `fd14-stack` NOT-APPLICABLE (target
script absent in hakios tree), `sec-dxe-trace` EXCLUDED (FD17HAKIOS1:70-72).
Fwregions position: step 6, after msa (5), before reserved (7),
reserved2 (8), modem (10), heap-fix (11) — i.e. two MM steps before
heap-fix, and reserved (not reserved2) is the step that creates the
exact heap-fix preimage. PATCHMANIFEST1 controls FD17 inclusion only
for its 8-patch FD18 set (`in-FD17=2`: reserved2, memmap-heap-fix);
the full 18-delta FD17 order above is FD17HAKIOS1's mapping.

## 5. NOT-ON-DISK path

Not taken: fwregions patch found on disk (§1 live listing + sha).
For completeness the basis had it been absent would have been the
`patches/` listing evidence plus FD17HAKIOS1:57 mapping row quoting
`patches/a71pkg-memmap-fwregions.patch` — stated here only so the
branch is explicit; no such verdict is issued.

## 6. Failures table (rc!=0 — never forced)

| tree/step | target | fuzz | failed hunk header verbatim | stdout verbatim |
|---|---|---|---|---|
| A fwregions | Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c | 0 | `@@ -45,14 +45,19 @@` | `Hunk #1 FAILED at 45.` / `1 out of 1 hunk FAILED -- saving rejects to file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c.rej` |
| A heap-fix | same | 0 | `@@ -94,7 +94,13 @@` | `Hunk #1 FAILED at 94.` / `1 out of 1 hunk FAILED -- saving rejects to file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c.rej` |
| B fwregions | same | 0 | `@@ -45,14 +45,19 @@` | `Hunk #1 FAILED at 45.` |
| B heap-fix | same | 0 | `@@ -94,7 +94,13 @@` | `Hunk #1 FAILED at 94.` |

No other rejects. C/D/E all rc0 at fuzz=0 (offsets are exact-context
shifts). Root cause both times: msa precondition absent for fwregions
(pristine single DXE Heap 0x04500000 vs fwregions removals of msa
lines), and msa+fwregions+reserved precondition absent for heap-fix
(no 0x9A917000 Upper line / PIL IPA context) — the round-2 gap,
now closed by the canonical chain proof in C/D/E.

## Harness

`scripts/test-buglesslane3.py` (stdlib, ≤60 s): live `patches/` filtered
listing + pins/headers/hunks for 6 applied MM patches + heap2
header-only, source pin (hakios MM == uefi pristine), static preimage
asserts (§1: fwregions Upper 0x9A900000 != heap-fix removed
0x9A917000 line; reserved adds exact line + IPA lines, reserved2
contains no PIL IPA; fwregions removals == msa additions), fresh-copy
trees A (`[1,0,1]`), B (`[1,1]`), C (canonical rc0 x6 with reserved
offset -6, modem offset 26, heap-fix offset 6 texts), D (no
reserved2/modem rc0 x4, heap-fix offset -26 text), E (stage heap
lines after fwregions/reserved), rej sets (A/B MM.rej only, C/D/E
none), post sha256 A-E (§2 table), heap-name sole-site exact-line
counts C/D (§3), audit tokens. `--seed` flips heap-fix added name
`{"DXE Heap", 0x9A917000,` -> `{"DXE Heaq", 0x9A917000,` in a patch
copy under `tmp/phase-buglesslane3/seed/` -> C marker/sha asserts
FAIL rc1 (seed dir self-removed with scratch). Default run removes
scratch; post-cleanup run -> PASS rc0, scratch absent.

Evidence: `logs/phase-buglesslane3-harness.log` (PASS),
`logs/phase-buglesslane3-seed.log` (seed FAIL rc1),
`logs/phase-buglesslane3-cleanup.log` (scratch deleted, verified
absent), `logs/phase-buglesslane3-harness-postcleanup.log`
(PASS rc0). Deliverables only: this audit,
`scripts/test-buglesslane3.py`, `logs/phase-buglesslane3-*.log`.
Scratch `tmp/phase-buglesslane3/` deleted, verified absent.
