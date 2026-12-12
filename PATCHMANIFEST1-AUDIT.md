# PATCHMANIFEST1 audit — FD17 applied vs validated-not-applied patches

Lane PATCHMANIFEST1. LIGHT, spec only. No builds, no device/flash, no
QEMU/network. Python stdlib grep/read + sha256 only, `nice -n 10`, ≤45s.
Scratch only `tmp/phase-patchmanifest1/` (seed copy only; deleted,
verified absent). Logs `logs/phase-patchmanifest1-*.log`. Harness
`scripts/test-patchmanifest1.py`. Patches/trees/audits read-only
(sha256 spot in harness before/after via live re-hash asserts).

## Verdict

`PATCHMANIFEST-NAMED`

**MISMATCH: none** — 7 of 8 patches: live sha256 MATCHES the audit
token. 1 gap named, not a mismatch: gpu-v2 has NO-AUDIT-SHA-TOKEN
(GMUOVERLAP1-AUDIT.md gives path/hunk/checker result but no full v2
sha256; only the rejected v1 sha truncated `655bc02a…78f`).

`in-FD17=2` (reserved2, memmap-heap-fix). `missing=6` (D1, D2, D3, D4,
D5, gpu-v2).

## Task 1+2 — per-patch manifest (exists / live sha / FD17 inclusion)

FD17 inclusion is controlled by the FD17HAKIOS1-AUDIT.md mapping table
(lines 50-72): 18 APPLIES rows (15 patches + 3 script steps, line 74),
2 NOT-APPLICABLE, 1 `sec-dxe-trace | EXCLUDED` (a different patch,
not D1). Quoted rows verbatim where present; otherwise the token
ABSENT-FROM-MAPPING.

| patch | exists path | live sha256 (audit token) | target file(s) from header | FD17 inclusion | FD17 FD binary cross-check (where audits provide) |
|---|---|---|---|---|---|
| reserved2 | Y `patches/a71pkg-memmap-reserved2.patch` 3579 B | `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67` MATCH (PATCHSTACK1-AUDIT.md:70-73; RESERVED2HUNT1-AUDIT.md:14-17) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` `@@ -33,14 +33,40 @@` | IN FD17. Row verbatim: `\| memmap-reserved2 (\`patches/a71pkg-memmap-reserved2.patch\`) \| \`MemoryMapLib.c\` \| APPLIES \|` (FD17HAKIOS1:59) | FD17HAKIOS1:78-79 `descriptor source count 71 -> 89`; FD17DESC1-AUDIT.md:58-63 count 89, table byte-identical to FD16 (`common=89 only_fd17=0 only_fd16=0`), R12=13 incl. same-name shrunk `DRAM Above Kernel`/`DRAM Above Payload` segments (:94-98) — split present under bare duplicate names (D3 renames absent, below) |
| memmap-heap-fix | Y `patches/memmap-heap-fix.patch` 1282 B | `aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975` MATCH (FD16BUILD-AUDIT.md:18 `1282 B sha` token; HEAP2INT-AUDIT.md:52; no sha token in FD17HAKIOS1/PATCHSTACK1, name row only) | `MemoryMapLib.c` `@@ -94,7 +94,13 @@` (`DXE Heap Upper` -> `DXE Heap` rename) | IN FD17. Row verbatim: `\| memmap-heap-fix (\`patches/memmap-heap-fix.patch\`) \| \`MemoryMapLib.c\` \| APPLIES (in canonical sequence; alone on pristine it would be NO-OP) \|` (FD17HAKIOS1:62) | Positive: FD17DESC1:64-71 heap idx28 `{"DXE Heap", 0x9A917000, 0x012E9000, …}`, parsed `DXE Heap` x1, `DXE Heap Upper` x0; FD17HAKIOS1:149-152 same (`0x9A917000 + 0x012E9000`), final source line :79 |
| D1 sec-heap | Y `patches/sec-heap-lookup-fix.patch` 1777 B | `daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df` MATCH (PATCHSTACK1:38-39) | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` `@@ -55,19 +55,21 @@` | ABSENT-FROM-MAPPING (no `sec-heap-lookup-fix` row in FD17HAKIOS1:50-72; `sec-dxe-trace EXCLUDED` :72 is a different patch) | No Sec.c binary token in FD17DESC1 (descriptor parse only). Heap x1 present (above) makes the D1 defect latent/unreachable (SECFIX1-AUDIT.md:83-88) — heap presence is NOT proof D1 code applied. SECFIX1:11-13 `NOT-APPLIED anywhere; FD17 owns applying` is superseded by the actual FD17 build mapping: not applied |
| D2 framebuffer-zero | Y `patches/silicbug1-d2-framebuffer-zero.patch` 1847 B | `bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792` MATCH (PATCHSTACK1:43-44) | `Sec/Sec.c` `@@ -23,14 +23,17 @@` | ABSENT-FROM-MAPPING | No binary token in audits (debug-only `ClearFrameBuffer` Sec.c code, SILICBUG2-AUDIT.md:40-75). Mapping absence controls |
| D3 dram-unique | Y `patches/silicbug1-d3-dram-unique.patch` 4033 B | `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f` MATCH (PATCHSTACK1:48-49) | `MemoryMapLib.c` `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@` (renames segments 2-5 + Payload 2) | ABSENT-FROM-MAPPING (reserved2 split is in FD17, its D3 renames are not) | Negative by identical-table token: FD17 table byte-identical to FD16 (`only_fd17=0`, FD17DESC1:79-88), and FD16/built89 carries bare duplicates x5 `DRAM Above Kernel` + x2 `DRAM Above Payload` (PATCHSTACK1:96-99, SILICBUG3-AUDIT.md:65-70). D3 would have altered names vs FD16; none altered |
| D4 qtimer-skipdebug | Y `patches/silicbug1-d4-qtimer-skipdebug.patch` 3035 B | `1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828` MATCH (PATCHSTACK1:54-55) | `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` `@@ -63,6 +63,9 @@` + `MemoryMapLib.c` `@@ -101,7 +101,7 @@` (QTIMER `0x00110000` -> `0x00100000`) | ABSENT-FROM-MAPPING | Negative direct: FD17DESC1:103-114 overlap table still lists `QTIMER` / `APSS_WDT_TMR1` overlap `0x100000` in FD17 and FD16 (`both`). D4 shrink would remove that overlap; still present |
| D5 sec-deadloop | Y `patches/silicbug1-d5-sec-deadloop.patch` 1978 B | `dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055` MATCH (PATCHSTACK1:63-64) | `Sec/Sec.c` 5 hunks `@@ -103,6 +103,7 @@` … `@@ -152,6 +156,7 @@` (`CpuDeadLoop ();` x5) | ABSENT-FROM-MAPPING | No binary token in audits (Sec.c fatal-path code, SILICBUG2:115-140). Mapping absence controls |
| gpu-v2 | Y `patches/merged10-gpu0-crs-v2.patch` 1732 B | `44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc` NO-AUDIT-SHA-TOKEN (GMUOVERLAP1:97-101 gives path, `@@ -1036,6 +1036,14 @@`, +8/-0, checker PASS; no full v2 sha anywhere in `*-AUDIT.md`) | `acpi/merged9/a71-merged9.dsl` (GPU0 `_CRS`, orig lines 1033-1041) | ABSENT-FROM-MAPPING (no `merged10-gpu0-crs-v2` row; FD17HAKIOS1:68 merged9 DSDT step is the predecessor, unpatched) | Negative: FD17 used merged9 as-is — `merged9 DSDT step (\`acpi/merged9/a71-merged9.dsl\`, \`iasl -vw 6035\`) … APPLIES (16327 B)` (FD17HAKIOS1:68), compiled DSDT.aml sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` byte-equal provided `.aml` (:91-93). gpu-v2 (+8 GPU0 lines) would change that DSDT; GMUOVERLAP1:13-14 `NOT-APPLIED, supersedes rejected v1`, scratch-only checker PASS |

Gap named (only sha gap): gpu-v2 audit-sha token absent. Live sha
above is the actual; FD18 owner should pin it before applying.

## Task 3 — FD18 delta list (spec only, no build)

Patches NOT in FD17, in PATCHSTACK1 clean order
(`PATCHSTACK-APPLIES-CLEAN (reserved2 -> D1 -> D2 -> D3 -> D4 -> D5)`,
PATCHSTACK1:11). reserved2 is first in that order but is already in
FD17, so it drops out of the delta; its prerequisite role remains:
in a fresh FD18 stack reserved2 must still precede D3 (D3 header
`APPLY ORDER: after patches/a71pkg-memmap-reserved2.patch`, does not
apply to pristine; PATCHSTACK1:101-105, RESERVED2HUNT1:18-21). On an
FD17-equivalent already-patched tree the D3 context is already
post-reserved2.

FD18-DELTA-ORDER: D1(sec-heap-lookup-fix) -> D2(framebuffer-zero) -> D3(dram-unique) -> D4(qtimer-skipdebug) -> D5(sec-deadloop)

1. `patches/sec-heap-lookup-fix.patch` (D1, Sec.c)
2. `patches/silicbug1-d2-framebuffer-zero.patch` (D2, Sec.c)
3. `patches/silicbug1-d3-dram-unique.patch` (D3, MemoryMapLib.c; post-reserved2)
4. `patches/silicbug1-d4-qtimer-skipdebug.patch` (D4, MemoryInitPei.c + MemoryMapLib.c QTIMER)
5. `patches/silicbug1-d5-sec-deadloop.patch` (D5, Sec.c)

gpu-v2 ACPI-branch (separate tree/order from PATCHSTACK1 uefi-source
patches): apply `patches/merged10-gpu0-crs-v2.patch` to
`acpi/merged9/a71-merged9.dsl` before iasl compiles the DSDT — i.e.
at the FD17 merged9 DSDT step position (FD17HAKIOS1:68
`iasl -vw 6035` -> `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml`),
before iasl / DSDT.aml copy, not interleaved with
reserved2 -> D1..D5. Quoted GMUOVERLAP1 position evidence:
`Exported \`patches/merged10-gpu0-crs-v2.patch\` (NOT-APPLIED,
supersedes rejected v1)` (:13-14); `1 hunk \`@@ -1036,6 +1036,14 @@\`,
+8 lines / −0, entirely inside GPU0 \`_CRS\` (orig lines 1033–1041)`
(:97-99); patch header `NOT-APPLIED: exportable patch only; repo
ACPI DSL untouched.` Caveat carried to FD18 spec (GMUOVERLAP1:103-107):
union coverage identical, descriptor boundaries differ; whether DXKM
enumerates split fragments identically is an on-device question.

Silicium-bugless priority note: D1-D5 are the SILICIUMBUG1 validated
fixes (SECFIX1/SILICBUG2/SILICBUG3, all `NOT-APPLIED anywhere; FD17
owns applying` — FD17HAKIOS1 actual build took none of them).
reserved2 + memmap-heap-fix need no re-apply (already in FD17).

## Harness

`scripts/test-patchmanifest1.py` (stdlib, ≤30s): live sha256 asserts
for all 8 patches (MATCH vs audit token; gpu-v2 asserts live sha NOT
in GMUOVERLAP1 + path/NOT-APPLIED tokens, verdict NO-AUDIT-SHA-TOKEN),
header target parsing, FD17HAKIOS1 mapping asserts (18 APPLIES rows;
reserved2/memmap-heap-fix rows present; D1-D5/gpu-v2 substrings
absent), FD17DESC1 cross-check tokens (heap exact, `only_fd17=0`,
QTIMER overlap `0x100000`), PATCHSTACK1 clean-order token, and this
audit's manifest tokens (verdict, MISMATCH line, in/missing counts,
FD18-DELTA-ORDER exact string, all 8 shas). `--seed` flips D1 sha
`daa822eb` -> `000822eb` in a copy under `tmp/phase-patchmanifest1/seed/`
-> FAIL rc1; seed dir self-removed. Default run removes scratch;
post-cleanup run -> PASS rc0.

Evidence: `logs/phase-patchmanifest1-harness.log` (PASS),
`logs/phase-patchmanifest1-seed.log` (seed FAIL rc1),
`logs/phase-patchmanifest1-cleanup.log` (scratch deleted, verified
absent), `logs/phase-patchmanifest1-harness-postcleanup.log` (PASS rc0).

Deliverables only: this audit, `scripts/test-patchmanifest1.py`,
`logs/phase-patchmanifest1-*.log`. No new patches authored/applied.
Scratch `tmp/phase-patchmanifest1/` deleted, verified absent.
