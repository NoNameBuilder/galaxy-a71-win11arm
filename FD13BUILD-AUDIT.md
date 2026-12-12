# FD13BUILD audit — exact FD12 canonical stack (ZERO omissions, seclog NOT stacked) + pack boot13-fd13 img: BUILD PASS, packed

Lane FD13BUILD. Host-only build lane, NO QEMU/emulation ever, no flash/device ops.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (script rsync-copy to scratch;
sentinel shas before/after; none changed). Scratch only `tmp/phase-fd13build/`
(deleted at end, verified absent; packed img in `out/` KEPT).
Caps: `MAKEFLAGS=-j2`, EDK2 tmp-copy `-n 2` (canonical `-n 4` ignores MAKEFLAGS),
`nice -n 10`, shell timeouts ≤1500 s/command.
Logs: `logs/phase-fd13build-*.log`.

**HEADLINE: BUILD PASS rc0 — exact FD12 stack with TWO goals addressed:
(a) FUZZFIX3-patched `scripts/stage-drivers.py` (new sha
`9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`) regression-proved
(staged 13 INFs patched + VERIFY PASS 13, see Stage regression), and the
FUZZFIX3-patched `scripts/extract-stock-drivers.py` (`c437d61a…50916`) exercised
in the real build (`extracted 42 drivers, missing 0: none`);
(b) seclog-restore DECISION: NOT stacked — evidence below, exact FD12 stack built.**
FD 3145728 B sha256
`9e56c15337c499b613d9ef5f4833b430d03531ceca846c5b74ef7b45e5600991`;
descriptor count 89 both methods, parsed `DXE Heap 0x9A917000+0x012E9000`;
packed `out/Mu-a71-boot13-fd13.img`
sha256 `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be`
1564672 B (>1533952 boot10 token, OVERSIZE FLAG). STOP-v2 scan: S1/S2/S3
all absent in build log. Not flash evidence this lane.

## Seclog decision (goal b): NO — do NOT stack `patches/a71pkg-seclog-restore.patch`

Read first: the patch is one line — restores
`SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf`
in `Platforms/Samsung/a71Pkg/a71.dsc` `[LibraryClasses]` (after windows-acpi
drops it; `logs/phase-fd13build-gate.log` SECLOG_PATCH section).

Evidence it would KILL current FB output (fails the stacking condition):

- Library-class override semantics: restoring the `SerialPortLib` override
  reroutes DEBUG for ALL modules from the SiliciumPkg default
  `FrameBufferSerialPortLib`
  (`SiliciumPkg.dsc.inc:162 SerialPortLib|SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf`,
  gate log `FB_DEFAULT_LINE`) to SecLog. It replaces FB, it does not add to it.
- `SecLogSerialPortLib.c` (live tree, read-only) header: "SerialPortLib that
  appends the EDK2 debug log to Samsung's sec_log buffer" at `0xA1600000`,
  magic `LOGM`, kernel exposes it as `/proc/last_kmsg`. `SerialPortWrite`
  returns 0 silently when `*SecLogField(4) != SEC_LOG_MAGIC` — no FB/display
  write anywhere in the file (`FB_write=False` in gate log). Screen text
  (file:line ASSERT/DEBUG) is therefore NOT restored on-screen by this patch;
  it is diverted to sec_log or dropped when LOGM is absent.
- Measured prior build (`SECLOGFD-AUDIT.md`, canonical FD11 + seclog 1b):
  "With the restore, DEBUG reroutes FrameBufferSerialPortLib ->
  SecLogSerialPortLib: screen shows only non-DEBUG ASSERT/console output,
  GCD DEBUG lines disappear… **Kills FB diagnostics — not a fix.**"
  Build-log evidence there: `SecLogSerialPortLib` occurrences 19,
  `FrameBufferSerialPortLib` occurrences 0; decompressed inner FV FrameBuffer
  glyph/`Display_Reserved` counts collapse to 0.
- `SECLOG-AUDIT.md` §4 same reading: "Screen then shows only non-DEBUG
  ASSERT/console output; GCD DEBUG lines no longer appear on photo."

Decision: condition (a) of the brief (restores on-screen SEC/DXE assert text
WITHOUT removing current FB output) is FALSE. Seclog NOT stacked; build is the
exact FD12 stack with zero omissions, no other delta. Build log token:
`PATCH seclog-restore applied present=False` (`logs/phase-fd13build-verify.log`).

## Method sources (quoted)

- `FD12BUILD-AUDIT.md` full invocation chain: rsync-copy (`rsync -a --exclude
  Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"`, canonical
  script line159), tmp script copy with ROOT pin + SCRATCH re-guard + EDK2
  `-n 2` cap + final FD `cp` to scratch `out-fd/`, `EDK_TOOLS_PATH=config feed`
  via `-u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES`
  so `config/a71.env` supplies the feed, post-staging header token
  `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`,
  STOP-scan, pack+embedded-verify (`scripts/pack-bootimg.py`, header v1,
  gzip mtime=0; embedded==FD byte-equal), desc-count methods (source 8-field
  regex on built-tree `MemoryMapLib.c`; FD parse stride `0x48`=72 B from
  `SEC DEBUG/LOG` at `0xc070`, Name[32]+Addr/Len u64, stop at empty/zero-len).
- FD12 FD reference: sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`
  desc 89 heap `0x9A917000+0x012E9000` parsed 1 Upper 0 (FD12BUILD-AUDIT).
- `scripts/fd-build-windows11.sh` live sha actual
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
  (matches expected f047066b; canonical, steps incl 207 memmap-fwregions,
  208, 209; 221 heap-fix, 228–229 heap2 literal).
- `FUZZFIX3-AUDIT.md`: stage-drivers.py new sha
  `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
  supersedes `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
  extract-stock-drivers.py sha
  `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`;
  baselines `staged 13 INFs (13 patched)` + `VERIFY PASS: 13 INFs match hashes`.
- `scripts/pack-bootimg.py` sha
  `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
  (hardened FUZZFIX2 pin, measured at gate).
- MODE-A feed: `config/a71.env` vars govern (`MU_EDK2_DIR` =
  `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` symlink ->
  `mu_basecore-89034cbb`, NOT repointed; `A71_STOCK_XBL=tmp/stockxbl/xbl.elf`
  keeper 4194304 B, never deleted; `MU_SILICIUM_SRC=/home/signalss/a71/uefi`).

## Stage regression (goal a) — PASS (`logs/phase-fd13build-stage.log`)

Honest chain note: `scripts/stage-drivers.py` is NOT invoked by
`fd-build-windows11.sh` (grep absent in canonical script); the build chain
exercises the other FUZZFIX3-patched script, `extract-stock-drivers.py`
(line 275), in the real build. Stage-drivers regression therefore ran as a
scratch staging with the new pinned sha, FUZZFIX3 seed method (13 patch-target
INF pre-images synthesized in UTF-16LE under scratch, real `vendor/` untouched):

```
sha256 9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5  scripts/stage-drivers.py
applied patches/moorea-a71-subsys.patch: 4 INF(s)
applied patches/moorea-amss-subsys.patch: 1 INF(s)
applied patches/moorea-pil-pgm.patch: 2 INF(s)
applied patches/moorea-pil-ext-subsys.patch: 3 INF(s)
applied patches/audio-subsys-fix.patch: 2 INF(s)
applied patches/mcfg-subsys-fix.patch: 1 INF(s)
staged 13 INFs (13 patched) -> tmp/phase-fd13build/staging (pil_ext_patch: APPLIED)
stage_rc=0
VERIFY PASS: 13 INFs match tmp/phase-fd13build/driver-manifest.json hashes
verify_rc=0
```

13 INFs patched, verify PASS — FUZZFIX3-patched stage-drivers.py still stages
correctly. In the real EDK2 build: `extracted 42 drivers, missing 0: none`
(build log token), i.e. FUZZFIX3-patched extract-stock-drivers.py also stages
correctly in situ.

## Pre-gates — all PASS (`logs/phase-fd13build-gate.log`)

| # | Gate | Result |
|---|---|---|
| B1 | Disk free ≥7441920000 B live before build | PASS — `disk_free=47177875456` (gate); initial df free 47354576896 B |
| B2 | Feed MODE-A via expected path | PASS — `lexists=True exists=True islink=True readlink=mu_basecore-89034cbb realpath=.../mu_basecore-89034cbb isdir=True`; HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` match=True; GenFw `exists=True exec=True size=335784 size335784=True`; `MdeModulePkg` present; brotli `c/include` present; Gate 3A-GenFds: `FfsInfStatement.py` 56034 B lines 519/620, `Section.py` 6664 B line134 (presence-only) |
| B3 | Sentinel in-tree GenFw sha prefix before | PASS — `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd` |
| B4 | Canonical script sha == `f047066b…` (actual measured) | PASS — `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`; live lines 206/207/208/209, 221–222, 228–229, 304 recorded |
| B5 | r09rev img present token | PASS — `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` |

Also at gate: 6 sentinel pins == pristine; canonical FD
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B before; `out/Mu-a71-boot13-fd13.img` absent before (no collision);
stage-drivers sha == new FUZZFIX3 pin; pack-bootimg sha == `d57095fd…845a`;
stockxbl 4194304 B sha `abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500`.
Disk after build+pack: free 46291927040 B (`logs/phase-fd13build-sentinel-after.log`).

## Tmp-copy edits — every diff line (`logs/phase-fd13build-scriptdiff.log`, `bash_n PASS`)

Canonical script copied to `tmp/phase-fd13build/fd-build-fd13.sh`;
canonical NEVER edited. Tmp-copy-only changes (FD12 chain verbatim, names adapted):

1. `cd "$(dirname "$0")/.."` → `cd "/home/signalss/galaxy-a71-win11arm"` (ROOT pin).
2. `SCRATCH="${FD11_SCRATCH:-$ROOT/tmp/phase-fd11}"` →
   `# FD13BUILD scratch (exact FD12 stack, seclog NOT stacked)` +
   `SCRATCH="$ROOT/tmp/phase-fd13build"`.
3. SCRATCH guard case → `"$ROOT"/tmp/phase-fd13build|"$ROOT"/tmp/phase-fd13build/*` only.
4. Build line `-n 4` → `# FD13BUILD cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)` + `-n 2`.
5. Final FD `cp` → scratch `out-fd/SILICIUM_UEFI-fd13.fd`
   (canonical `out/SILICIUM_UEFI-windows11.fd` never overwritten).

ZERO omissions: 207 `apply_patch memmap-fwregions` present and applied,
208 `memmap-reserved`, 209 `memmap-reserved2`, 221–222 heap-fix literal
(`{"DXE Heap", 0x9A917000`), 228–229 heap2 literal `if [ -f "$PATCH_HEAP2" ]`
— no OMIT/if-false edits, NO seclog step inserted (asserted at copy time:
`seclog-restore` absent from tmp script).

## Caps

NO EMULATION/QEMU ever. `MAKEFLAGS=-j2` exported, EDK2 tmp-copy `-n 2`,
`nice -n 10`, `timeout 1500`. J2 used: yes (MAKEFLAGS exported; EDK2 `-n 2`
cap governs parallel build jobs per FD12 history).

## Build — PASS rc0, ONE invocation (`logs/phase-fd13build-build.log`)

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES \
  bash tmp/phase-fd13build/fd-build-fd13.sh > logs/phase-fd13build-build.log 2>&1
# BUILD_RC=0 (appended), - Done -, Build total time: 00:01:08
```

MODE-A feed token in build log: `EDK_TOOLS_PATH   =
/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
present; PACKAGES_PATH feed portion is config feed, no
`tmp/phase-fd13build/uefi/Mu_Basecore:` in-tree entry (verify log:
`in-tree-scratch-Mu token PACKAGES_PATH mixed present=False`) — Gate 8
satisfied, mixed NOT used.
Patch phase applied: `memmap-msa`, `memmap-fwregions` (207), `memmap-reserved`
(208), `memmap-reserved2` (209), `memmap-heap-fix`, `memmap-heap2-fix`,
`xhci-input`, `dwc3-host`, windows-acpi, mu-sister-sync, fv-trim-fix,
moorea-fixed-acpi, gic-timer-fix (all tokens True in verify log);
`PATCH seclog-restore applied present=False` (decision above).
`extracted 42 drivers, missing 0: none` in build log (extract-stock-drivers.py
in situ). FVMAIN 99% (9232384 B total, 1776 B free), FVMAIN_COMPACT 52%
(3145728 B total, 1504448 B free — FD12: 1504464 B free used, 16 B delta,
see Delta).
STOP-v2 scan of build log (`logs/phase-fd13build-verify.log`):
`STOP-scan S1 present=False`, `S2 present=False`, `S3 present=False`
(S1 PE32-vs-DXE_DEPEX ScmDxeLA, S2 common-rule, S3 Packing-binaries — exact
FD12SPEC3 substrings in harness).

| FD | Value |
|---|---|
| sha256 | `9e56c15337c499b613d9ef5f4833b430d03531ceca846c5b74ef7b45e5600991` |
| size | **3145728 B** |
| built-tree MemoryMapLib.c sha256 | `8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121` (same as FD12) |

## Verify — PASS (`logs/phase-fd13build-verify.log`, `logs/phase-fd13build-delta.log`)

Method (FD12): source 8-field regex on built-tree MemoryMapLib.c;
FD parse stride `0x48`=72 B from `SEC DEBUG/LOG` at `0xc070`,
Name[32]+Addr/Len u64, stop at empty/zero-len.

- Descriptor counts: source **89**, FD parse **89** (descriptor count 89 ✓,
  `descriptor_count=89` parsed @`0xc070`).
- Heap (step9b literal, still required and applied): parsed exact-name
  `DXE Heap` count **1** (`0x9A917000+0x012E9000` Conv @`0xc850`);
  raw `DXE Heap\0` **2**; `DXE Heap Upper` raw **0** / parsed **0**.
- `WLAN MSA` raw **1** / parsed **1** (`0x9A700000+0x180000` Reserv).
- Canonical fwregions segment form (207 applied): `DXE Heap Upper` **absent**,
  `PIL IPA FW 0x9A900000+0x10000`, `PIL IPA GSI 0x9A910000+0x5000`,
  `PIL GPU 0x9A915000+0x2000`, `DXE Heap 0x9A917000+0x012E9000` — same
  segment addresses as FD12 (verify log desc lines).
- `VERIFY_PASS=True`.

Sentinel-after == before (`logs/phase-fd13build-sentinel-after.log`):
all 6 pins identical; in-tree GenFw prefix `2055ecdee465e3e4`;
canonical FD untouched `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B; canonical script `f047066b…5695e`; feed HEAD still
`cfb93724a06ff86ff5ba971413368a7809ee42a5`; stockxbl keeper intact 4194304 B.

## Delta vs FD12 — recorded honestly (`logs/phase-fd13build-delta.log`)

Outer (raw FD bytes): FD13 vs FD12 embedded FD differ in **1072459 bytes**
(equal length 3145728 B). This is LZMA cascade, not a code delta: the
compressed FVMAIN section at `0x7a018` has `ssize` FD13=1137448 vs
FD12=1137427 (+21 B; compact used +16 B in build logs), and compressed bytes
differ downstream of the first inner change (merged range
`0x88d89-0x18fb3e` in raw FD).

Inner (decompressed FVMAIN, FORMAT_ALONE LZMA, both 9232392 B):
**398 diff bytes** total in 48 gap-64 ranges, composed of:

- 44 ranges len 69 = PE32 RSDS/PDB70 records: 16-byte RSDS GUID differs per
  module (lld xxHash64 build GUID class — the expected tolerated delta,
  e.g. inner `0x233a4 fd13=b411c75470063fdb…4c4c4420 5044422e "LLDB.PDB" /home/signal…`
  vs `fd12=ed00ceb5bf657922…` same PDB path suffix); GUID bytes differ,
  record body identical.
- 3 single-byte diffs at inner `0x607504/0x77f284/0x854c10`: embedded scratch
  path `tmp/phase-fd13build` vs `tmp/phase-fd12build` (digit `3` vs `2`).
- 1 single-byte diff at inner `0x68ef44`: embedded build-date UTF-16
  `12/12/2026` vs `12/11/2026` (day digit).

No other inner diff: no code, data, descriptor, or FV-layout delta in the
decompressed inner FV. Expected tolerated delta (PcdDxe-class RSDS PDB70 GUID
bytes, lld xxHash64) is present across 44 module records in place of the
single-record shorthand; plus the 4 explained path/date digit bytes above.
Everything else vs FD12: identical invocation chain, patches, feed, sizes
(FD 3145728 B, img 1564672 B), descriptor count 89, heap parse.

## Pack — PASS rc0 (`logs/phase-fd13build-pack.log`)

FD12 method verbatim (`scripts/pack-bootimg.py` sha `d57095fd…33845a`,
header v1, gzip mtime=0), only `--fd`/`--out`/`--work-dir` names changed:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-fd13build/out-fd/SILICIUM_UEFI-fd13.fd \
  --out out/Mu-a71-boot13-fd13.img \
  --work-dir tmp/phase-fd13build/work-pack
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot13-fd13.img` | **1564672 B** | **`704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be`** |

Embedded verify (pack log): header `ANDROID!` v1, kernel_size 1559163;
gzip EOF, mtime bytes `00000000`, plain 3146192 B = BootShim 464
(byte-equal, sha `33465060…ce4bfd`) + FD **byte-equal** to built FD
(sha `9e56c153…0991`, `byte_equal_to_built=True`);
embedded raw Heap0 2 / Upper 0 / WLAN 1. **BOOT gate note: img
1564672 B > 1533952 B boot10 size token → OVERSIZE FLAG
(`oversize_flag=True`)** — flash requires pit-parse BOOT size ≥ img.

## State

FD13 asset (`out/Mu-a71-boot13-fd13.img`): exact FD12 canonical stack
(207 memmap-fwregions APPLY, 208, 209, heap-fix literal step9b, heap2
literal; ZERO omissions), MODE-A symlink feed (`cfb93724…` via
`mu_basecore-8f10084c` name), FUZZFIX3 stage-drivers regression PASS
(13 INFs patched + VERIFY PASS) and extract-stock in-situ PASS (42 drivers),
seclog-restore NOT stacked (kills FB diagnostics — decision above),
STOP-v2 clean, inner delta vs FD12 = RSDS GUIDs + path/date digits only.
Flash gated separately; no device evidence this lane.

## Harness

`scripts/test-fd13build.py` (stdlib): pinned FD/img sha+size, header v1,
gzip/plain split, BootShim prefix byte-equal, embedded FD byte-equal live
re-verified against pinned FD sha, FD descriptor parse ==89 (descriptor
count 89 token) with `DXE Heap 0x9A917000+0x012E9000` exact-name count 1 +
Upper absent, raw Heap0 2/Upper 0/WLAN 1, canonical CDSP/ADSP/NPU + IPA
present, gate/build/scriptdiff/stage/gate-seclog/verify/delta/pack/
sentinel-after log evidence, MODE-A `EDK_TOOLS_PATH` token, full-stack
applied tokens incl 207/heap-fix/heap2, seclog NOT-applied token,
stage 13-patched + VERIFY-PASS tokens, extract-42 token, STOP-v2 S1/S2/S3
absent, audit tokens (FD sha as found, size 3145728, heap token), live
sentinel shas == pristine pins, canonical script/FD pinned, disk gate token.
Seed `--seed`: audit copy under `tmp/phase-fd13build/` with FD-sha token
flipped (last hex digit) must FAIL rc1; production img/audit untouched,
seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd13build.py` | PASS (rc0), pre-cleanup | `logs/phase-fd13build-harness.log` |
| `python3 scripts/test-fd13build.py --seed` | FAIL as required (rc1) | `logs/phase-fd13build-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-fd13build-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-fd13build-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-fd13build/` (built tree, tmp script, work-pack,
seed copies, stage seed/staging, build FD copy inside scratch); deleted
entirely, verified absent (`logs/phase-fd13build-cleanup.log`), harness
re-run PASS post-cleanup, sentinel-after == before. Any
`tmp/phase-health299` scratch from the redirected prior lane verified absent
in cleanup log (feeds + `tmp/stockxbl` KEPT, untouched).
Packed img in `out/` KEPT (deliverable). No other paths written besides
this audit, `scripts/test-fd13build.py`, `logs/phase-fd13build-*.log`,
and `out/Mu-a71-boot13-fd13.img`. Canonical FD, original Mu tree, symlink
feed, and sweet board.toml untouched. No QEMU, no flash.
