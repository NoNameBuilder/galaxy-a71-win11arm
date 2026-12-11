# HEAP2INT audit — memmap-heap2 integration prep for FD11 script

Lane HEAP2INT. Host-only, no device ops, no FD build, no git ops.
Live script read-only. Scratch only `tmp/phase-heap2int/` (deleted at end).
Sources read: `FD11PREP-AUDIT.md`, `scripts/fd-build-windows11.sh` (full),
`patches/memmap-heap-fix.patch`, `acpi/FD10FV-AUDIT.md`, `acpi/HANG-AUDIT.md`,
`BOOT11-AUDIT.md` (pack precedent), `config/a71.env` (var names only).

## Verdict

**Gate intact on the live script. Real heap2 patch was ABSENT at lane-start
snapshot, then landed mid-run (GCD lane) and stacking-verifies rc0.**
Dummy integration simulates cleanly (see table). FD11 real build is no longer
blocked by the heap2 gate once GCD's file is in place (existing DWC3/vendor
prerequisites are out of this lane); heap2 itself is a NEGATIVE comment-only
patch — no code change expected from it.

## Real heap2 patch status (snapshot at lane start → mid-run landing)

| Item | Value |
|---|---|
| Lane-start check | 2026-12-11T19:09:04Z: **ABSENT** (`ls`: No such file), rechecked absent 19:11:18Z (`logs/phase-heap2int-verify.log`) |
| Mid-run landing | **PRESENT** from 2026-12-11T19:12:03Z (mtime `21:12:03 +0200`), noticed in first cleanup recheck; stable across re-sha |
| sha256 / size | `490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f` / 1445 B |
| Form | **NEGATIVE comment-only** (GCD lane): file header says no memmap defect proven, do-not-resize; 1 hunk `@@ -106,6 +106,12 @@`, +6 comment lines above the `{"DXE Heap", 0x9A917000, 0x012E9000…}` descriptor |
| Target vs slot | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` = script `MEMMAP_C_REL` (L79), slot 9c target (L223) — match |
| Task-3 stacking | **done on tmp target-only copy**, see next subsection |

### Task-3 stacking verify (tmp copy, no build)

Method: pristine Mu `MemoryMapLib.c` copied to `tmp/phase-heap2int/stack/uefi/`
(targets only), script-order predecessors applied with
`patch --batch -p1 -d <tmp-uefi> -i <patch>`, then heap2 `--dry-run` and real
apply on the tmp copy (`logs/phase-heap2int-stack.log`, 2026-12-11T19:13:16Z):

| Step | Result |
|---|---|
| memmap-msa → fwregions | rc0 clean |
| memmap-reserved | rc0, hunk offset −6 |
| memmap-reserved2 | rc0 clean |
| memmap-modem | rc0, hunk offset 26 |
| memmap-heap-fix (9b) | rc0, hunk offset 6 |
| **memmap-heap2-fix `--dry-run` after heap-fix** | **rc0, hunk succeeded at 107 with fuzz 1 (offset 1)** |
| memmap-heap2-fix apply (tmp) | rc0, same fuzz 1; no `.rej` (one `.orig` backup from fuzz, tmp only) |
| post-stack grep | `GCD-AUDIT (heap2 NEGATIVE)` comment at L109, `{"DXE Heap", 0x9A917000…}` at L115 — descriptor unchanged |
| Mu tree | untouched (pristine `DXE Heap` 0x97700000 line still at L48) |

So the real patch fits the 9c slot exactly as the guarded fatal slot expects.
Fuzz 1 is on the leading context lines (heap-fix comment block); patch rc0.

`patches/memmap-heap-fix.patch` present, sha256
`aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975`
(renames `DXE Heap Upper` → `DXE Heap` at 0x9A917000, Conv segment).

## Gate line map (live `scripts/fd-build-windows11.sh`, sha256 `d983760f…25629`)

| # | Element | Lines | Exact content / note |
|---|---|---|---|
| — | `PATCH_HEAP2` assign | 70 | `PATCH_HEAP2="$ROOT/patches/memmap-heap2-fix.patch"` |
| — | `MEMMAP_C_REL` | 79 | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` |
| — | config sourcing (before gate) | 85–91 | exported env wins over `config/a71.env` |
| (a) | pre-copy gate comment | 101–103 | GCD pending, fail before copy/build, override dry-only |
| (a) | `fail()` def | 100 | `fail() { echo "BLOCKED: $*"; exit 1; }` |
| (a) | **pre-copy gate if** | **104** | `if [ ! -f "$PATCH_HEAP2" ] && [ "${FD11_ALLOW_NO_HEAP2:-}" != "1" ]; then` |
| (a) | gate fail msg | 105 | `heap2-gate: … absent at runtime (GCD verdict pending: build BLOCKED …; FD11_ALLOW_NO_HEAP2=1 enables dry testing only, never a real build)` |
| — | other patch presence checks | 107–119 | after gate (`PATCH_HEAP` at 119) |
| — | DWC3 vendor staging check | 135–146 | after gate, before copy |
| — | scratch guards + copy | 149–154 | `rsync -a … "$SRC/" "$UEFI/"` at **154** |
| (d) | `apply_patch()` def | 157–171 | fatal→`fail` (165–167), nonfatal→continue+cleanup (168–169) |
| (d) | patch cmd | **161** | `patch --batch -p1 -d "$UEFI" -i "$pf"` |
| (b) | **9b heap-fix apply** | **216** | `apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal` (comment 213–215) |
| (b) | heap grep assert | 217 | `{"DXE Heap", 0x9A917000` must be present |
| (c) | **9c heap2 slot** | **222–226** | guard `if [ -f "$PATCH_HEAP2" ]` (222); `apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal` (223); else `WARN heap2-gate: … FD11_ALLOW_NO_HEAP2=1 dry testing only (GCD verdict pending)` (225) |

Order proof (char offsets, `logs/phase-heap2int-harness.log` GATE-MAP):
PATCH_HEAP2 assign 4367 (L70) < pre-copy gate 6069 (L104) < fail msg 6151
(L105) < rsync 10022 (L154) < patch-cmd 10415 (L161) < modem nonfatal 14924
(L212) < heap-fix 15211 (L216) < heap grep 15275 (L217) < heap2 guard 15675
(L222) < heap2 apply 15708 (L223) < WARN 15787 (L225) < xhci 16087 (L230) <
dwc3 16637 (L237). Full stack segment: … → memmap-modem (nonfatal, L212) →
memmap-heap-fix (9b, fatal) → memmap-heap2-fix (9c, fatal, guarded) →
xhci-input → dwc3-host (LAST).

### (d) Override semantics

- Test at L104 is exact string compare against `"1"` (`${FD11_ALLOW_NO_HEAP2:-}`):
  unset/empty/`0`/`yes`/any other value → gate fires. Only `=1` bypasses.
- Bypass is labelled dry-testing-only in three places: header L35, gate fail
  message L105, slot WARN L225. On the bypass path the slot still prints the
  loud WARN (L225) — it never applies anything silently.
- When the patch file exists, the gate passes regardless of the override and
  the slot applies it **fatal** (apply failure → `fail`, L165–167).

## Dummy-patch integration simulation (task 2)

Honest method: **no live/full script run.** Verbatim lines extracted from the
live script (`fail()` L100, gate block L104–106, slot block L222–226,
`apply_patch()` L157–171) into mini bash scripts under `tmp/phase-heap2int/`
with tmp `PATCH_HEAP2`/`UEFI` paths. Dummy present-case: comment-only dummy
patch against a tmp fixture tree mirroring the `patch -p1 -d "$UEFI"` layout
(`Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`), anchored on
the post-heap-fix `{"DXE Heap", 0x9A917000…}` descriptor line — i.e. slot
position/anchoring only, **not** a real heap-fix stacking proof.

| Case | Setup | Result | Log |
|---|---|---|---|
| absent, no override | extracted gate, tmp absent path | rc1 `BLOCKED: heap2-gate: …`, no GATE-PASSED | `logs/phase-heap2int-harness.log` |
| absent, `FD11_ALLOW_NO_HEAP2=0` | same | rc1 (only exact `1` bypasses) | same |
| absent, `FD11_ALLOW_NO_HEAP2=1` | same | rc0 gate passes (`GATE-PASSED`) | same |
| absent + override=1, slot | extracted slot, stub `apply_patch` | rc0, WARN line printed, stub never called | same |
| dummy present | extracted `apply_patch()`+slot, tmp fixture UEFI | rc0 `PATCH memmap-heap2-fix applied`, dummy comment in fixture, no `.rej` | same |
| `bash -n` live script | — | rc0 | `logs/phase-heap2int-verify.log` |

Harness: `scripts/test-heap2int.py` PASS rc0 (token-order/gate-map asserts +
above simulations). Seed `--seed` (swap heap-fix/heap2 apply tokens in a tmp
script copy): **FAIL rc1, exactly 4 asserts** (`logs/phase-heap2int-seed.log`).

## Landing-day command spec (GCD patch lands → build FD11)

Env prerequisites are read from `config/a71.env` by the script (var names
only, values stay there): `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC`,
`A71_CLANG_BIN`; optional names: `MERGED8_DSDT`/`MERGED7_DSDT`/`MERGED6_DSDT`,
`FD11_VENDOR_DWC3`. `FD11_ALLOW_NO_HEAP2` must **not** be set for a real build.

1. Build (gate auto-passes once `patches/memmap-heap2-fix.patch` exists;
   slot 9c then applies it fatal after heap-fix):
   `env -u FD11_ALLOW_NO_HEAP2 bash scripts/fd-build-windows11.sh`
   → `out/SILICIUM_UEFI-windows11.fd`
2. Pack (BOOT11-AUDIT precedent):
   `python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows11.fd --out out/Mu-a71-boot11.img`
3. Verify heap strings in raw FD (FD10FV §3 permanent check; expect `2 0`):
   `python3 -c "import pathlib; b=pathlib.Path('out/SILICIUM_UEFI-windows11.fd').read_bytes(); print(b.count(b'DXE Heap\x00'), b.count(b'DXE Heap Upper'))"`

## Deliverables / cleanup

- `HEAP2INT-AUDIT.md` (this file), `scripts/test-heap2int.py`
- `logs/phase-heap2int-*.log` (verify, harness, seed, stack, harness-postclean, cleanup)
- Scratch `tmp/phase-heap2int/` deleted at lane end; harness post-cleanup
  re-run recreates only its own workdir transiently and removes it.
