# FD12BUILD audit — canonical FD12 build (full FD11 stack, ZERO omissions) + pack boot12-fd12 img: BUILD PASS, packed

Lane FD12BUILD. Host-only build lane, NO QEMU/emulation ever, no flash/device ops.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (script rsync-copy to scratch;
sentinel shas before/after; none changed). Scratch only `tmp/phase-fd12build/`
(deleted at end, verified absent; packed img in `out/` KEPT).
Coordinator approval (main agent, this lane prompt): ONE build attempt MODE-A
symlink feed per `FD12SPEC4-AUDIT.md` reconciliation + `FD12SPEC2-AUDIT.md`
MODE-A + `FD12SPEC3-AUDIT.md` STOP-v2. NO canonical script edits (tmp-copy
method per `R09FD4-AUDIT.md`). Caps: `MAKEFLAGS=-j2`, EDK2 tmp-copy `-n 2`,
`nice -n 10`, shell timeouts ≤1500 s/command.
Logs: `logs/phase-fd12build-*.log`.

**HEADLINE: BUILD PASS rc0 — MODE-A symlink feed, full canonical stack
(207 memmap-fwregions APPLY this time, 208, 209, heap-fix literal step9b,
heap2 literal; ZERO omissions).** FD 3145728 B sha256
`853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`;
descriptor count 89 both methods; packed `out/Mu-a71-boot12-fd12.img`
sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
1564672 B (>1533952 boot10 token, OVERSIZE FLAG). STOP-v2 scan: S1/S2/S3
all absent in build log. Not flash evidence this lane.

Preliminary note (honest): one shell invocation from wrong wd
(`/home/signalss`) returned rc127 script-not-found before any build code
ran (`logs/phase-fd12build-wdnote.log`); corrected to project wd. The
single build sequence below is the only EDK2 build invocation.

## Method sources (quoted)

- `R09FD4-AUDIT.md` successful MODE-A invocation chain verbatim:
  rsync-copy (`rsync -a --exclude Build --exclude .git --exclude
  __pycache__ "$SRC/" "$UEFI/"`, canonical script line159), tmp script
  copy with ROOT pin + SCRATCH re-guard + EDK2 `-n 2` cap + final FD `cp`
  to scratch `out-fd/`, `EDK_TOOLS_PATH=config feed` via `-u MU_EDK2_DIR
  -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES` so
  `config/a71.env` supplies the feed, post-staging header token
  `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`,
  STOP-scan, pack+embedded-verify method (`scripts/pack-bootimg.py`,
  header v1, gzip mtime=0; embedded==FD byte-equal), desc-count methods
  (source 8-field regex on built-tree `MemoryMapLib.c`; FD parse stride
  `0x48`=72 B from `SEC DEBUG/LOG` at `0xc070`, Name[32]+Addr/Len u64,
  stop at empty/zero-len).
- `FD12SPEC4-AUDIT.md`: 17 tokens reconciled (rows 1,3,4,5,6,7 YES-SYMLINK;
  row2 NAME-ONLY name≠commit; rows 8,9,10 CONDITIONAL canonicalization;
  rows 11,16 UNPROVEN pre-build; rows 12–15 UNAFFECTED; row17 MIXED),
  SR1–SR6 symlink risks with mitigations below.
- `FD12SPEC2-AUDIT.md` MODE-A: no `MU_EDK2_DIR=` override, `-u MU_EDK2_DIR
  -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES`; Gate 3A feed
  present + GenFw exec + MdeModulePkg + brotli; Gate 8 mixed FORBIDDEN.
- `FD12SPEC3-AUDIT.md` STOP-v2 Table A exact substrings: S1
  `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`,
  S2 `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`,
  S3 `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`;
  any-match = STOP NEGATIVE. Gate 3A-GenFds presence-only per §2.
- `scripts/fd-build-windows11.sh` sha
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
  (canonical, steps incl 207 R09 APPLY this time, 208, 209; 221 heap-fix,
  228–229 heap2 literal).
- `GENFW3-AUDIT.md`: GenFw 335784 B exec ELF via symlink path
  (`MAKE_RC=0`, size token 335784, magic `7f454c46`).

## SR1–SR6 symlink-risk mitigations (per FD12SPEC4, as applied this lane)

- SR1 Write-through: build outputs in scratch copy only
  (`WORKSPACE=$SCRATCH/uefi`, EDK2 `Build/` + `Conf` under
  `tmp/phase-fd12build/work|uefi`); feed used read-only exec
  (GenFw/GenFds execute from expected path, no build-artifact writes
  directed at feed). Feed HEAD re-read after; sentinel-after log.
- SR2 Path canonicalization (rows 8–10): literal header token checked
  (`EDK_TOOLS_PATH   = .../mu_basecore-8f10084c/BaseTools` present in
  build log) AND both feed roots recorded by realpath
  (`.../mu_basecore-8f10084c` → realpath `.../mu_basecore-89034cbb`);
  in-tree scratch-Mu token absent from PACKAGES_PATH (Gate 8 single-root).
- SR3 Name/commit split (row 2): recorded as NAME-ONLY — HEAD measured
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` via expected path, never
  claimed as `8f10084c` commit content; transfer proven only by this
  build log with no S1/S2/S3.
- SR4 Symlink fragility: B2 rechecked `lexists/islink/readlink/realpath`
  live pre-build (target token `mu_basecore-89034cbb`).
- SR5 Wrapper/`..` resolution: GenFw reached via expected path
  (exists/exec/size 335784, B2); build invoked bare `GenFw` via PATH
  (`BinWrappers/PosixLike` then `Source/C/bin`) successfully rc0.
- SR6 `.git` via symlink: HEAD file read via expected path for identity;
  script `git -C "$UEFI"` runs in tmp copy (rsync excludes `.git`), so
  feed-side git state not relied on for build provenance (SOURCE_DATE_EPOCH
  fallback in scratch copy).

## Pre-gates B1–B5 — all PASS (`logs/phase-fd12build-gate.log`)

| # | Gate | Result |
|---|---|---|
| B1 | Disk free ≥7441920000 B live arithmetic (`shutil.disk_usage` + statvfs) | PASS — `8616783872` B live |
| B2 | Feed MODE-A via expected path | PASS — `lexists=True exists=True islink=True readlink=mu_basecore-89034cbb realpath=.../mu_basecore-89034cbb isdir=True`; HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` match=True; GenFw `exists=True exec=True mode=0o100755 size=335784`; `MdeModulePkg` present; brotli `c/include` present; Gate 3A-GenFds via expected path: `FfsInfStatement.py` 56034 B line620 `Trying to apply common rule`, line519 `Packing binaries from inf file`; `Section.py` 6664 B line134 `is not same with file type` (presence-only, FD12SPEC3 §2) |
| B3 | Sentinel in-tree GenFw sha prefix before | PASS — `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd` prefix `2055ecdee465e3e4` |
| B4 | Canonical script sha == `f047066b…` (python read) | PASS — `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`; live lines 206/207/208/209, 221–222, 228–229, 304 recorded |
| B5 | r09rev img present token | PASS — `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` (python ≤16MB read) |

Also at gate: 6 sentinel pins == pristine; canonical FD
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B before; `out/Mu-a71-boot12-fd12.img` absent before (no collision).

## Tmp-copy edits — every diff line (`logs/phase-fd12build-scriptdiff.log`, `bash_n PASS`)

Canonical script copied to `tmp/phase-fd12build/fd-build-fd12.sh`;
canonical NEVER edited. Tmp-copy-only changes (R09FD4 chain minus omission):

1. `cd "$(dirname "$0")/.."` → `cd "/home/signalss/galaxy-a71-win11arm"` (ROOT pin).
2. `SCRATCH="${FD11_SCRATCH:-$ROOT/tmp/phase-fd11}"` → FD12BUILD comment +
   `SCRATCH="$ROOT/tmp/phase-fd12build"`.
3. SCRATCH guard case → `"$ROOT"/tmp/phase-fd12build|"$ROOT"/tmp/phase-fd12build/*` only.
4. Build line `-n 4` → `# FD12BUILD cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)` + `-n 2`.
5. Final FD `cp` → scratch `out-fd/SILICIUM_UEFI-fd12.fd`
   (canonical `out/SILICIUM_UEFI-windows11.fd` never overwritten).

ZERO omissions: 207 `apply_patch memmap-fwregions` present and applied,
208 `memmap-reserved`, 209 `memmap-reserved2`, 221–222 heap-fix literal
(`{"DXE Heap", 0x9A917000`), 228–229 heap2 literal `if [ -f "$PATCH_HEAP2" ]`
— no OMIT/if-false edits (asserted at copy time).

## Caps

NO EMULATION/QEMU ever. `MAKEFLAGS=-j2` exported, EDK2 tmp-copy `-n 2`,
`nice -n 10`, `timeout 1500`. J2 used: yes. Shell timeouts ≤1500 s/command
(build invocation `timeout 1500`).

## Build — PASS rc0, ONE invocation (`logs/phase-fd12build-build.log`)

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES \
  bash tmp/phase-fd12build/fd-build-fd12.sh > logs/phase-fd12build-build.log 2>&1
# BUILD_RC=0 (captured), EDK2 - Done -, Build total 00:01:08
```

MODE-A feed token in build log: `EDK_TOOLS_PATH   =
/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
present; PACKAGES_PATH feed portion is config feed, no
`tmp/phase-fd12build/uefi/Mu_Basecore:` in-tree entry (verify log:
`in-tree-scratch-Mu token=False`) — Gate 8 satisfied, mixed NOT used.
Patch phase applied: `memmap-msa`, `memmap-fwregions` (207), `memmap-reserved`
(208), `memmap-reserved2` (209), `memmap-heap-fix`, `memmap-heap2-fix`,
`xhci-input`, `dwc3-host` (all tokens True in verify log).
STOP-v2 scan of build log (`logs/phase-fd12build-verify.log`):
`STOP-scan S1 present=False`, `S2 present=False`, `S3 present=False`.

| FD | Value |
|---|---|
| sha256 | `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` |
| size | **3145728 B** |
| built-tree MemoryMapLib.c sha256 | `8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121` |

## Verify — PASS (`logs/phase-fd12build-verify.log`)

Method (R09FD4): source 8-field regex on built-tree MemoryMapLib.c;
FD parse stride `0x48`=72 B from `SEC DEBUG/LOG` at `0xc070`,
Name[32]+Addr/Len u64, stop at empty/zero-len.

- Descriptor counts: source **89**, FD parse **89** (descriptor count 89 ✓).
  FD11-canonical expectation: `FD12SPEC2-AUDIT.md` §6 / `FD12SPEC4-AUDIT.md`
  B7 pin **89** both methods for canonical FD11 stack; `FD11BUILD2-AUDIT.md`
  gives canonical FD sha `b6444567…132a82` 3145728 B with raw `DXE Heap\0`/`DXE Heap Upper`
  **2 / 0** (no explicit desc-count token in FD11BUILD2 — measured-only
  cross-check, value matches the FD12SPEC canonical 89).
- Heap (step9b literal): parsed exact-name `DXE Heap` count **1**
  (`0x9A917000+0x012E9000` Conv @`0xc850`) — exact-name present;
  raw `DXE Heap\0` **2**; `DXE Heap Upper` raw **0** / parsed **0**.
- `WLAN MSA` raw **1** / parsed **1** (`0x9A700000+0x180000` Reserv).
- Canonical fwregions segment form (207 applied, vs r09rev measured):
  FD12 `DXE Heap Upper` **absent** (raw 0/parsed 0), `PIL IPA FW
  0x9A900000+0x10000`, `PIL IPA GSI 0x9A910000+0x5000`, `PIL GPU
  0x9A915000+0x2000`, `DXE Heap 0x9A917000+0x012E9000`;
  r09rev (207 omitted) `DXE Heap Upper` **present 1**
  (`0x9A897000+0x012F9000`), heap `0x97700000+0x03000000`, desc 87.
  Measured: `fwregions_segment_form FD12 Upper_present=False r09rev Upper_present=True`
  — canonical 207+heap-fix form confirmed, R09 omission NOT present.
- `VERIFY_PASS=True`.

Sentinel-after == before (`logs/phase-fd12build-sentinel-after.log`):
all 6 pins identical; in-tree GenFw prefix `2055ecdee465e3e4`;
canonical FD untouched `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B; canonical script `f047066b…5695e`; scratch source_count=89;
feed HEAD still `cfb93724a06ff86ff5ba971413368a7809ee42a5`.

## Pack — PASS rc0 (`logs/phase-fd12build-pack.log`)

BOOT12PACK/R09FD4 method verbatim (`scripts/pack-bootimg.py`, header v1,
gzip mtime=0), only `--fd`/`--out`/`--work-dir` names changed:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-fd12build/out-fd/SILICIUM_UEFI-fd12.fd \
  --out out/Mu-a71-boot12-fd12.img \
  --work-dir tmp/phase-fd12build/work-pack
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot12-fd12.img` | **1564672 B** | **`5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`** |

Embedded verify (pack log): header `ANDROID!` v1, kernel_size 1559137;
gzip EOF, mtime bytes `00000000`, plain 3146192 B = BootShim 464
(byte-equal, sha `33465060…ce4bfd`) + FD **byte-equal** to built FD
(sha `853c87ce…bb9dd7`, `byte_equal_to_built=True`);
embedded raw Heap0 2 / Upper 0 / WLAN 1. **BOOT gate note: img
1564672 B > 1533952 B boot10 size token → OVERSIZE FLAG
(`oversize_flag=True`)** — flash requires pit-parse BOOT size ≥ img.

## State

Canonical FD12 asset (`out/Mu-a71-boot12-fd12.img`): full FD11 stack,
MODE-A symlink feed (`cfb93724…` via `mu_basecore-8f10084c` name),
BUILT GenFw 335784 (GENFW3) + feed GenFds present (Gate 3A), STOP-v2
clean. Flash gated separately (explicit go-ahead + BOOT-size gate above);
no device evidence this lane.

## Harness

`scripts/test-fd12build.py` (stdlib): pinned FD/img sha+size, header v1,
gzip/plain split, BootShim prefix byte-equal, embedded FD byte-equal
to pinned sha, FD descriptor parse ==89 (descriptor count 89 token)
with `DXE Heap 0x9A917000+0x012E9000` exact-name count 1 + Upper absent,
raw Heap0 2/Upper 0/WLAN 1, canonical CDSP/ADSP/NPU present, gate/build/
scriptdiff/verify/pack/sentinel-after log evidence, MODE-A
`EDK_TOOLS_PATH` token, full-stack applied tokens incl 207/heap-fix/heap2,
STOP-v2 S1/S2/S3 absent, audit tokens, live sentinel shas == pristine
pins, canonical script/FD pinned.
Seed `--seed`: embedded plain FD copied to `tmp/phase-fd12build/`,
descriptor name byte flipped `DXE Heap`→`DXE Heaq`-class, seeded
verify must FAIL rc1; production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd12build.py` | PASS (rc0), pre-cleanup | `logs/phase-fd12build-harness.log` |
| `python3 scripts/test-fd12build.py --seed` | FAIL as required (rc1) | `logs/phase-fd12build-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-fd12build-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-fd12build-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-fd12build/` (built tree, tmp script, work-pack,
seed copies, build FD copy inside scratch); deleted entirely, verified
absent (`logs/phase-fd12build-cleanup.log`), harness re-run PASS
post-cleanup, sentinel-after == before.
Packed img in `out/` KEPT (deliverable). No other paths written besides
this audit, `scripts/test-fd12build.py`, `logs/phase-fd12build-*.log`,
and `out/Mu-a71-boot12-fd12.img`. Canonical FD and original Mu tree
untouched. No QEMU, no git ops on project repo, no flash.
