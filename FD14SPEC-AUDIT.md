# FD14SPEC-AUDIT — FD14 integration as copy-based patch to build script (NO build this lane)

Lane FD14SPEC. Host-only spec lane, NO build/EDK2 compile, NO emulation/QEMU ever.
Python stdlib only (`nice -n 10`). Scratch only `tmp/phase-fd14spec/` (tested on
scratch copy only, deleted at end, verified absent). Live
`scripts/fd-build-windows11.sh` NEVER edited (FD13BUILD owns the one build slot);
original Mu tree `/home/signalss/a71/uefi` never edited. Deliverable patch:
`patches/fd14-stack.patch` (sha256
`1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c`,
3473 B, **+19/−4 lines**: 15 insertion lines + 4 output-rename additions;
4 deletions are only the windows11 output lines).

Inputs read: `FD12BUILD-AUDIT.md` (FD12 canonical chain, ZERO omissions),
`TRACEPATCH1-AUDIT.md` (T01–T07, stack after heap-fix/heap2),
`CNTFIX1-AUDIT.md` (snapshot below), live script sha snapshot below.

## Live script snapshot (state actual)

| Item | Value |
|---|---|
| Live `scripts/fd-build-windows11.sh` sha256 | `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` |
| History pin given | `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` — **match, unchanged** |
| Lines | 314 |

## Prerequisites state (snapshot-or-absent, at lane start)

| Prerequisite | State |
|---|---|
| CNTFIX1 patch `patches/el3-cnt-enable.patch` | **PRESENT**, sha256 `408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2` — included in patch (see §Stack) |
| TRACEPATCH1 patch `patches/sec-dxe-trace.patch` | **PRESENT**, sha256 `a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7` — included in patch |
| FD13BUILD sibling | **FD13BUILD absent**: no `FD13BUILD-AUDIT.md`, no `out/*fd13*`/`out/*boot13*` img at snapshot. FD14 *build* prerequisite not yet satisfied; this lane is spec-only and takes no build slot. Patch base is the `f047066b…` script; if FD13BUILD lands a live-script change first, the FD14 build lane must re-check `patch` apply (context) before use. |

## Stack order (patched copy; FD12 canonical steps unchanged)

Exact anchors quoted from live script (pre-patch line numbers):

| # | Step | Anchor (live line) | Change in fd14-stack.patch |
|---|---|---|---|
| 1–4 | windows-acpi → mu-sister-sync → fv-trim-fix → moorea-fixed-acpi | lines 179, 187, 197, 203 | none |
| 5–8 | memmap-msa → memmap-fwregions(207) → memmap-reserved(208) → memmap-reserved2(209) | lines 206–209 (`apply_patch memmap-fwregions …` line 207) | none |
| 8b | gic-timer-fix | line 212 | none |
| 9 | memmap-modem (non-fatal) | line 217 | none |
| 9b | memmap-heap-fix (fatal) | line 221: `apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal`; line 222 grep: `grep -q '`{"DXE Heap", 0x9A917000`' …` | none |
| 9c | memmap-heap2-fix gate block | lines 228–232: `if [ -f "$PATCH_HEAP2" ]; then` / `apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal` (line 229) … closing `fi` (line 232) | none — this `fi` is the trace anchor |
| **9d** | **sec-dxe-trace (FD14 new)** | inserted immediately after heap2 `fi` (live line 232), before xhci-input comment (live line 233) | `PATCH_TRACE` var after `PATCH_HEAP=…` (live line 80) + fail-gate after heap gate (live line 124); `apply_patch sec-dxe-trace "$PATCH_TRACE" "Silicon/Silicium/SiliciumPkg/Sec/Sec.c" fatal` + T01/T07 greps |
| **9e** | **el3-cnt-enable (FD14 new)** | inserted immediately after 9d block, still before xhci-input and before compile | `PATCH_CNT` var + fail-gate (same anchors); `apply_patch el3-cnt-enable "$PATCH_CNT" "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S" fatal` + `cnthctl_el2` grep |
| 10 | xhci-input | line 236: `apply_patch xhci-input "$PATCH_XHCI" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal` | none (now follows 9e) |
| 11 | dwc3-host (LAST Mu patch) | line 243 | none |

TRACEPATCH1 anchor basis (`TRACEPATCH1-AUDIT.md` §FD14 stack): "immediately
after the heap2-gate block (`:229`), before `xhci-input` (`:236`)". The patch
honours that literally: trace is the first insertion after the heap2 `fi`.

CNTFIX1 position basis (`CNTFIX1-AUDIT.md` §Stack position for FD14): "patch
order vs existing stack is irrelevant; it must simply be present before the
FD14 build compiles `PlatformSecLib`" (file-disjoint from FD12 stack). FD14
instantiates that as step 9e (after trace, before xhci-input/dwc3-host/build) —
any pre-compile slot satisfies CNTFIX1; 9e is the concrete chosen slot. CNT
patch is present, so it is included (not omitted, not invented).

Trace tokens T01–T07 (from `patches/sec-dxe-trace.patch`, TRACEPATCH1 table):
T01 `T01 SEC heap-found`, T02 `T02 SEC DxeCore-load start`,
T03 `T03 SEC DxeCore-load end`, T04 `T04 DxeCore entry`,
T05 `T05 GCD init start`, T06 `T06 GCD add-loop end …`,
T07 `T07 pre-MemoryBaseAddress`. Patch asserts the T01 and T07 endpoints in
the copied tree; all 7 hunks applied fatal-or-fail via `apply_patch … fatal`
(`patch --batch -p1` rc nonzero fails the build script).

## Output names (existing pattern verified from script)

Live pattern quoted: line 59 `# Output: out/SILICIUM_UEFI-windows11.fd.`,
lines 311–314 `cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"` / `echo
"Windows FD v11: out/SILICIUM_UEFI-windows11.fd"` (same shape in
windows9/windows10 scripts). FD12 pack pattern (`FD12BUILD-AUDIT.md`):
`out/Mu-a71-boot12-fd12.img`. FD14 names per pattern: script output
`out/SILICIUM_UEFI-windows14.fd`; packed img `out/Mu-a71-boot14-fd14.img`
(packing is the separate `scripts/pack-bootimg.py` step, stated in patch
comment). Patch renames only the 4 functional output lines (311–314);
header comment block intentionally untouched — no other script changes
(vars, gates, 9d/9e blocks, output rename are the whole patch).

## Apply + syntax test (scratch copy only)

- Harness copies live script to `tmp/phase-fd14spec/apply/scripts/`, runs
  `patch --batch -p1`: **patch_rc=0** (clean apply).
- `bash -n` on patched copy: **rc0** ("bash -n syntax ok on patched copy").
- Diff vs live script: **+19/−4** (23 changed lines); deletions only the 4
  windows11 output lines; patched copy byte-identical to generator work copy
  (`cmp` rc0 at generation time).
- Live script sha after test: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
  — **unchanged** (harness asserts before/after).
- Logs: `logs/phase-fd14spec-*.log`.

## Expected FD14 verification checklist (for the FD14 build lane)

1. Build log: `PATCH sec-dxe-trace applied` and `PATCH el3-cnt-enable applied`
   tokens, in order after `PATCH memmap-heap2-fix applied`, before
   `PATCH xhci-input applied`; STOP-v2 S1/S2/S3 absent (FD12BUILD method).
2. Descriptor count **89** both methods (source 8-field regex on built-tree
   `MemoryMapLib.c` + FD parse stride `0x48` from `SEC DEBUG/LOG` at `0xc070`)
   — expected unchanged: trace/CNT patches are file-disjoint from MemoryMapLib.c.
3. Heap parse: exact-name `DXE Heap` count 1 at `0x9A917000+0x012E9000`,
   `DXE Heap Upper` 0, `WLAN MSA` raw/parsed 1 (FD12 canonical values).
4. Strings: T01–T07 literals present in built FD strings
   (`T01 SEC heap-found` … `T07 pre-MemoryBaseAddress`) in a DEBUG build;
   built-tree `PlatformHelper.S` contains `cnthctl_el2`/`cntfrq_el0`.
5. FD size 3145728 B; pack `--fd out/SILICIUM_UEFI-windows14.fd --out
   out/Mu-a71-boot14-fd14.img`; embedded FD byte-equal to built FD; oversize
   flag vs 1533952 B boot10 token checked before any flash decision.
6. Sentinel shas + live script/Mu tree untouched (FD12BUILD method).

## Harness

`scripts/test-fd14spec.py` (stdlib): live sha pin `f047066b…`, patch static
tokens (+19/−4, deletions only windows11 output), trace/CNT patch sha pins,
clean apply to scratch copy (patch_rc=0), `bash -n` rc0, patched-copy order
heap2 < sec-dxe-trace < el3-cnt-enable < xhci-input, windows14/boot14-fd14
names, audit tokens, live sha unchanged. Seed `--seed`: flips `sec-dxe-trace`
→ `sec-dxe-trace-seedflip` in a tmp patch copy under `tmp/phase-fd14spec/`;
verify must FAIL rc1, production patch/audit/script untouched, scratch removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd14spec.py` | PASS (rc0), pre-cleanup | `logs/phase-fd14spec-harness.log` |
| `python3 scripts/test-fd14spec.py --seed` | FAIL as required (rc1) | `logs/phase-fd14spec-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-fd14spec-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-fd14spec-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-fd14spec/`; deleted entirely, verified absent
(`logs/phase-fd14spec-cleanup.log`), harness re-run PASS post-cleanup.
Deliverables only: this audit, `scripts/test-fd14spec.py`,
`logs/phase-fd14spec-*.log`, `patches/fd14-stack.patch`. No build, no QEMU,
no git, no Mu-tree edits, live build script untouched.
