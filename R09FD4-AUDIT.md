# R09FD4 audit — V-R09only FD build retry with restored MODE-A feed: BUILD PASS, packed

Lane R09FD4 (successor to R09FD2/R09FD3 STOPs). Host-only build lane,
NO QEMU/emulation ever, no flash/device ops, no git ops on project repo.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (script
rsync-copy to scratch; sentinel shas before/after; change would be STOP —
none). Scratch only `tmp/phase-r09fd4/` (deleted at end, verified
absent; packed img in `out/` KEPT).
Variant V-R09only per `SPLITSPEC-AUDIT.md`: omit step207 only, 208
re-anchored reserved-minus-fwregions, heap-fix neutralized head
semantic (U1 set), heap2 neutralized U2-A `if false; then`, WLAN
present, expect 87 both methods, Heap 2/1.
Coordinator approval (main agent, this lane prompt = B0 record): ONE FD
build attempt per `R09RESOLVE-AUDIT.md` literals (unchanged) +
`SPLITSPEC-AUDIT.md` V-R09only + `FD12SPEC2-AUDIT.md` MODE-A (feed now:
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
symlink→`89034cbb` HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`,
GenFw binary BUILT exec per `GENFW3-AUDIT.md`) + `FD12SPEC3-AUDIT.md`
STOP-v2. Pack r09rev img ONLY on build PASS.
Logs: `logs/phase-r09fd4-*.log`.

**HEADLINE: BUILD PASS rc0 — MODE-A restored config feed cured the
ScmDxeLA failure that STOPped R09FD2/R09FD3 under MODE-B/mixed.**
FD 3145728 B sha256
`36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`;
descriptor count 87 both methods; packed
`out/Mu-a71-boot-r09rev.img` sha256
`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`.
STOP-v2 scan: S1/S2/S3 all absent in build log. **NOT a fix** — B1-split
asset only, no device evidence this lane.

## Method sources (quoted)

- `R09RESOLVE-AUDIT.md` U1 set (§1.2): commented 221
  `# apply_patch memmap-heap-fix ... # NEUTRALIZED (V-R09only: literal rc1, head semantic kept)`,
  head grep `grep -q '{"DXE Heap", 0x97700000, 0x03000000' ... || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"`,
  CDSP/ADSP/NPU absence greps; U1b (in-script Upper grep) excluded.
  U2 (§2.2): line228 replaced by two MEMMAPFD comment lines +
  `if false; then`, lines229–232 verbatim (else-WARN expected).
- `SPLITSPEC-AUDIT.md` V-R09only: omit 207, 208 re-anchored emits on
  R08 Upper `0x9A880000+0x01380000`: `PIL IPA FW 0x9A880000+0x00010000` +
  `PIL IPA GSI 0x9A890000+0x00005000` + `PIL GPU 0x9A895000+0x00002000` +
  tail `DXE Heap Upper 0x9A897000+0x012F9000`; count 87; Heap 2/1.
- `FD12SPEC2-AUDIT.md` §1 Gate 3A + §2 step2 MODE-A: no `MU_EDK2_DIR=`
  override, `-u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH
  -u UNIXNU_PACKAGES` so `config/a71.env` supplies the feed;
  post-staging header token
  `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
  must appear, PACKAGES_PATH must contain config feed not in-tree.
  Gate 8 mixed FORBIDDEN.
- `FD12SPEC3-AUDIT.md` §1 STOP-v2 Table A: S1
  `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`,
  S2 `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`,
  S3 `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`;
  any-match = STOP NEGATIVE. §2 Gate 3A-GenFds: feed
  `FfsInfStatement.py` + `Section.py` present + emitter strings
  (`Trying to apply common rule`, `Packing binaries from inf file` in
  FfsInfStatement; `is not same with file type` in Section) —
  presence-only per spec.
- `R09FD3-AUDIT.md` + `logs/phase-r09fd3-*.log`: MODE-B failure record
  + exact tmp-script invocation chain (scriptdiff verbatim copied here,
  lane name r09fd4; MODE-B `MU_EDK2_DIR=$PWD/tmp/...` delta replaced by
  MODE-A §2 step2 `-u` set).
- `R08FD2-AUDIT.md`/`R11FD2-AUDIT.md`: successful-build invocation
  (`MAKEFLAGS=-j2`, tmp EDK2 `-n 2`, `nice -n 10`, `timeout 1500`,
  `env -u MERGED8_DSDT ...`), scripts steps 206–209 semantics,
  verify method (source 8-field regex; FD parse stride `0x48` from
  `SEC DEBUG/LOG`), BOOT12PACK pack method.
- `GENFW3-AUDIT.md`: GenFw 335784 B exec ELF via symlink path
  (`MAKE_RC=0`, size token 335784).
- `FEEDRESTORE7-AUDIT.md`: symlink `8f10084c`→`89034cbb` (readlink
  `mu_basecore-89034cbb`), HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`.
- `config/a71.env`: `MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`.

## Pre-gates B0–B4 — all PASS (`logs/phase-r09fd4-gate.log`)

| # | Gate | Result |
|---|---|---|
| B0 | G0 coordinator approval | PASS — this lane prompt (quoted in header) |
| B1 | Disk free ≥7441920000 B (`shutil.disk_usage`) | PASS — `9009774592` B live |
| B2 | Feed MODE-A | PASS — config path resolves (`lexists=True exists=True islink=True readlink=mu_basecore-89034cbb realpath=.../mu_basecore-89034cbb`); HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` match=True; GenFw via expected path `exists=True exec=True mode=0o100755 size=335784`; `MdeModulePkg` present; brotli `c/include` present; Gate 3A-GenFds: `FfsInfStatement.py` line620 `Trying to apply common rule`, line519 `Packing binaries from inf file`; `Section.py` line134 `is not same with file type` (presence-only) |
| B3 | Sentinel in-tree GenFw sha prefix before | PASS — `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd` prefix `2055ecdee465e3e4` |
| B4 | Canonical script untouched sha record (python read) | PASS — `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` match=True; live lines 206/207/208/209, 221/222, 228–232, 304 match R09RESOLVE quotes |

Also at gate: 6 sentinel pins == pristine (MemoryMapLib.c
`3f4872e5…bfde99`, a71.dsc `ed82f9d7…f58cc53`, a71.fdf `1d943f43…9687f`,
DXE.inc `80118fd8…dac3`, APRIORI.inc `44be3474…55a5a`,
SiliciumPkg.dsc.inc `8938eec2…8132`); canonical FD
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B noted before; no concurrent build (pgrep self-match only);
`out/Mu-a71-boot-r09rev.img` absent before.

## Depprobe — PASS (`logs/phase-r09fd4-depprobe.log`)

Tmp-only re-anchored patch
`tmp/phase-r09fd4/a71pkg-memmap-reserved-minus-fwregions.patch`
(scratch only, deleted at cleanup; full text in depprobe log):
post-206 operand
`{"DXE Heap Upper", 0x9A880000, 0x01380000, …Conv…}` →
lane comment prose + exactly `{"PIL IPA FW", 0x9A880000, 0x00010000, …Reserv…}`,
`{"PIL IPA GSI", 0x9A890000, 0x00005000, …}`, `{"PIL GPU", 0x9A895000, 0x00002000, …}`,
`{"DXE Heap Upper", 0x9A897000, 0x012F9000, …Conv…}`.
Replay: 206 rc0 →73, literal 208 dry-run rc1 expected, re-anchored 208
rc0 →76 exact descriptors, 209 rc0 →87, modem rc0 (fuzz 2),
heap-fix/heap2 literal dry-run rc1 both expected. WLAN present
throughout; CDSP/ADSP/NPU absent. `final count=87`.

## Tmp-copy edits — every diff line (`logs/phase-r09fd4-scriptdiff.log`, `bash_n PASS`)

Canonical script copied to `tmp/phase-r09fd4/fd-build-r09rev4.sh`;
canonical NEVER edited. Tmp-copy-only changes (verbatim from diff):

1. `cd "$(dirname "$0")/.."` → `cd "/home/signalss/galaxy-a71-win11arm"` (ROOT pin).
2. `SCRATCH="${FD11_SCRATCH:-$ROOT/tmp/phase-fd11}"` →
   `# R09FD4 ROOT pinned (tmp copy under tmp/phase-r09fd4/)` +
   `SCRATCH="$ROOT/tmp/phase-r09fd4"`.
3. `PATCH_RES="$ROOT/patches/a71pkg-memmap-reserved.patch"` →
   `PATCH_RES="$ROOT/tmp/phase-r09fd4/a71pkg-memmap-reserved-minus-fwregions.patch"`.
4. SCRATCH guard case → `"$ROOT"/tmp/phase-r09fd4|"$ROOT"/tmp/phase-r09fd4/*` only.
5. Line207 `apply_patch memmap-fwregions ...` →
   `# OMIT R09 step207 memmap-fwregions (a71pkg-memmap-fwregions.patch omitted, V-R09only)`.
6. Lines221–222 → U1 set (§1.2 verbatim): commented heap-fix line,
   head grep `{"DXE Heap", 0x97700000, 0x03000000`, 3 absence greps
   (PIL CDSP Heap Tail / PIL ADSP / PIL NPU).
7. Line228 `if [ -f "$PATCH_HEAP2" ]; then` → U2-A two MEMMAPFD comment
   lines + `if false; then`; lines229–232 verbatim.
8. Build line `-n 4` → `# R09FD4 cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)` + `-n 2`.
9. Final FD `cp` → scratch `out-fd/SILICIUM_UEFI-r09rev.fd`
   (canonical `out/SILICIUM_UEFI-windows11.fd` never overwritten).

## Caps

NO EMULATION/QEMU ever. `MAKEFLAGS=-j2` exported, EDK2 tmp-copy
`-n 2`, `nice -n 10`, `timeout 1500`. J2 used: yes. Shell timeouts
≤1500 s/command (build invocation `timeout 1500`).

## Build — PASS rc0, ONE invocation (`logs/phase-r09fd4-build.log`)

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES \
  bash tmp/phase-r09fd4/fd-build-r09rev4.sh > logs/phase-r09fd4-build.log 2>&1
# BUILD_RC=0 (captured), EDK2 - Done -, Build total 00:01:10
```

MODE-A feed tokens in build log: `EDK_TOOLS_PATH   =
/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
present; PACKAGES_PATH contains config feed, no
`tmp/phase-r09fd4/uefi/Mu_Basecore:` in-tree entry (verify log:
`in-tree-scratch-Mu token=False`) — Gate 8 both-config-feed satisfied,
mixed NOT used. Patch phase: `memmap-msa`, re-anchored
`memmap-reserved`, `memmap-reserved2`, `xhci-input`, `dwc3-host`
applied; NO `memmap-fwregions` applying line; NO executed
memmap-heap-fix/heap2-fix apply; U2 else-WARN marker present.
STOP-v2 scan of build log (`logs/phase-r09fd4-verify.log`):
`STOP-scan S1 present=False`, `S2 present=False`, `S3 present=False`.

| FD | Value |
|---|---|
| sha256 | `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` |
| size | **3145728 B** |
| built-tree MemoryMapLib.c sha256 | `fcc6c9a7ce8b714d4cc2f2f69bf5c796d262390acb48b4101a1ba81b09312550` |

## Verify — PASS (`logs/phase-r09fd4-verify.log`)

Method (R08FD2/R11FD2): source 8-field regex on built-tree
MemoryMapLib.c; FD parse stride `0x48`=72 B from `SEC DEBUG/LOG` at
`0xc070`, Name[32]+Addr/Len u64, stop at empty/zero-len.

- Descriptor counts: source **87**, FD parse **87** (descriptor count 87 ✓).
- Heap (step9b semantic): parsed exact-name `DXE Heap` count **1**
  (`0x97700000+0x03000000` Conv @`0xc658`) — rename/head semantic
  present; raw `DXE Heap\0` **2**; `DXE Heap Upper` raw **1** / parsed
  **1** (`0x9A897000+0x012F9000` Conv) → Heap 2/1 ✓.
- `WLAN MSA` raw **1** / parsed **1** (`0x9A700000+0x180000` Reserv).
- `PIL CDSP Heap Tail`/`PIL ADSP`/`PIL NPU` raw **0** / parsed absent.
- Shifted IPA parsed: `PIL IPA FW 0x9A880000+0x10000`,
  `PIL IPA GSI 0x9A890000+0x00005000`, `PIL GPU 0x9A895000+0x00002000`.
- `VERIFY_PASS=True`.

Sentinel-after == before (`logs/phase-r09fd4-sentinel-after.log`):
all 6 pins identical; in-tree GenFw prefix `2055ecdee465e3e4`;
canonical FD untouched `b6444567…132a82` 3145728 B;
canonical script `f047066b…5695e`; scratch source_count=87.

## Pack — PASS rc0 (`logs/phase-r09fd4-pack.log`)

BOOT12PACK method verbatim (`scripts/pack-bootimg.py`, header v1,
gzip mtime=0), only `--fd`/`--out`/`--work-dir` names changed:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-r09fd4/out-fd/SILICIUM_UEFI-r09rev.fd \
  --out out/Mu-a71-boot-r09rev.img \
  --work-dir tmp/phase-r09fd4/work-pack
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot-r09rev.img` | **1564672 B** | **`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`** |

Embedded verify (pack log): header `ANDROID!` v1, kernel_size
1559206; gzip EOF, mtime bytes `00000000`, plain 3146192 B =
BootShim 464 (byte-equal, sha `33465060…ce4bfd`) + FD **byte-equal**
to built FD (sha `36a8fc07…333fa`, `byte_equal_to_built=True`);
embedded raw Heap 2 / Upper 1 / WLAN 1. **BOOT gate note: img
1564672 B > 1533952 B boot10 size token → OVERSIZE FLAG
(`oversize_flag=True`)** — flash requires pit-parse BOOT size ≥ img.

## State

B1-split asset only (intended V-R09only, `out/Mu-a71-boot-r09rev.img`):
flash gated on B-branch photos in sequence (R08→R11→R09 per
OUTCOME/SPLITSPEC) + BOOT-size gate above. **NOT a fix** — no device
evidence this lane. MODE-A restored feed + BUILT GenFw (GENFW3) is
the delta vs R09FD3 MODE-B STOP; heap-fix literal never ran (head
semantic kept per R09RESOLVE U1/U2).

## Harness

`scripts/test-r09fd4.py` (stdlib): pinned FD/img sha+size, header v1,
gzip/plain split, BootShim prefix byte-equal, embedded FD byte-equal
to pinned sha, FD descriptor parse ==87 (descriptor count 87 token)
with `DXE Heap 0x97700000+0x03000000` exact-name count 1 + Upper
shifted, raw Heap 2/1/WLAN 1/CDSP-ADSP-NPU 0, gate/depprobe/build/
scriptdiff/verify/pack/sentinel-after log evidence, MODE-A
`EDK_TOOLS_PATH` token, STOP-v2 S1/S2/S3 absent, audit tokens, live
sentinel shas == pristine pins, canonical script/FD pinned.
Seed `--seed`: embedded plain FD copied to `tmp/phase-r09fd4/`,
descriptor name byte flipped `DXE Heap`→`DXE Heaq`-class, seeded
verify must FAIL rc1; production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r09fd4.py` | PASS (rc0), pre-cleanup | `logs/phase-r09fd4-harness.log` |
| `python3 scripts/test-r09fd4.py --seed` | FAIL as required (rc1) | `logs/phase-r09fd4-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r09fd4-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-r09fd4-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r09fd4/` (built tree, probe dir, tmp
script/patch, work-pack, seed copies, build FD copy inside scratch);
deleted entirely, verified absent (`logs/phase-r09fd4-cleanup.log`),
harness re-run PASS post-cleanup, sentinel-after == before.
Packed img in `out/` KEPT (deliverable). No other paths written
besides this audit, `scripts/test-r09fd4.py`,
`logs/phase-r09fd4-*.log`, and `out/Mu-a71-boot-r09rev.img`.
Canonical FD and original Mu tree untouched. No QEMU, no git ops
on project repo, no flash.
