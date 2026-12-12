# R11FD2 audit — V-R11only rebuild+verify+pack (B1-split asset)

Lane R11FD2. Host-only build+verify+pack, NO QEMU ever, no flash/device ops, no git ops on project repo.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (script rsync-copies to scratch; sentinel shas before/after below).
Scratch only `tmp/phase-r11fd2/` (deleted at end, verified absent).
Variant V-R11only per `SPLITSPEC-AUDIT.md`: omit step 208 reserved, 206/207/209 literal, heap-fix rename semantic, WLAN present, Heap 2/0, count 86.
Prior lane `R11FD-AUDIT.md`: ABORTED-BY-USER (resource stop), no build/pack/harness, no img — superseded by this lane (state recorded; gate log only in prior lane).
Logs: `logs/phase-r11fd2-*.log`.

## Caps

- NO QEMU ever. Compile ONLY with `MAKEFLAGS=-j2` exported and `nice -n 10` (see build log header).
- Script-ignores note (R08FD2 lesson): canonical EDK2 `build` line hardcodes `-n 4` and ignores `MAKEFLAGS` for EDK2 job count (BootShim `make` is the only MAKEFLAGS consumer). Tmp script copy sets EDK2 `-n 2` (commented `R11FD2 cap`). **J2 used: yes** (MAKEFLAGS=-j2 exported + EDK2 -n 2 in tmp copy + nice -n 10 wrapper). No higher parallelism anywhere.
- This is the ONLY build lane. Timeout 1500s. No git ops on project repo.

## Safety gate — PASS (`logs/phase-r11fd2-gate.log`)

Canonical script rsync-copies `SRC→$SCRATCH/uefi` (line 159, `--exclude Build --exclude .git`); patches apply only under `$UEFI` (scratch copy, `patch -d "$UEFI"`). Copy-semantics proof in gate log. Tmp copy re-guards `SCRATCH` to `tmp/phase-r11fd2` only.
SRC `/home/signalss/a71/uefi` 2.0G (sane). Disk free at gate: 7441920000 B available (`df -B1`, 99% — other lanes; build tree fit, see cleanup).
Sentinel-before == pristine pins (6 files, `logs/phase-r11fd2-gate.log`):
MemoryMapLib.c `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`,
a71.fdf `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`,
DXE.inc `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`,
APRIORI.inc `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`,
SiliciumPkg.dsc.inc `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`.
Sentinel-after == before (`logs/phase-r11fd2-sentinel-after.log`); change would be STOP NEGATIVE — none.
Canonical `out/SILICIUM_UEFI-windows11.fd` untouched (`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`, 3145728 B, before and after).
Catalog delta record only: `out/Mu-a71-boot-r08rev.img` now present on host, sha256 `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` (1564672 B) — guide edit NOT this lane.

## Dependency probe — PASS (`logs/phase-r11fd2-depprobe.log`)

Literal omit-208: 206 memmap-msa rc0 (71→73), 207 memmap-fwregions rc0 (→75), 209 memmap-reserved2 rc0 (→86), modem rc0; heap-fix literal rc1 (anchors R11 IPA lines + `0x9A917000` tail), heap2 rc1 (comment-only anchor) — expected per SPLITSPEC. WLAN MSA present, tail `DXE Heap Upper 0x9A900000+0x01300000` present before rename, PIL IPA absent. No re-anchored memmap patch needed (206/207/209 all literal).

## Build — PASS rc0 (`logs/phase-r11fd2-build.log`, `logs/phase-r11fd2-scriptdiff.log`)

Tmp copy `tmp/phase-r11fd2/fd-build-r11rev2.sh`: OMIT R11 step 208 (`a71pkg-memmap-reserved.patch` omitted, R-number comment `OMIT R11 step 208`), 206/207/209 literal, heap-fix rename semantic (replace step 221 with rename of existing tail `DXE Heap Upper 0x9A900000+0x01300000` → `DXE Heap` same addr/len/type, grep updated `0x9A917000`→`0x9A900000`, Upper-absence assert), heap2 block neutralized (comment-only, rc1 anchor, zero descriptor bytes); merged8 default, DWC3 on; ROOT pinned, SCRATCH guard → phase-r11fd2, EDK2 `-n 2` cap (above), FD to scratch `out-fd/SILICIUM_UEFI-r11rev.fd` (canonical FD untouched). `bash -n` OK. Diff vs canonical preserved in scriptdiff log.

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  bash tmp/phase-r11fd2/fd-build-r11rev2.sh > logs/phase-r11fd2-build.log 2>&1
# BUILD_RC=0, EDK2 - Done -, Build total 00:00:58 (00:19:23→00:21:02)
```

No `memmap-reserved` PATCH line (omitted); 206/207/209 literal applied rc0; heap-fix rename semantic applied; heap2 neutralized echo only.

| FD | Value |
|---|---|
| sha256 | `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` |
| size | **3145728 B** |
| built-tree MemoryMapLib.c sha256 | `4d2779aef12d65a74b90d69249698dcfe9295a9dfe6a526bc98df891b0c9497f` |

## Verify — PASS (`logs/phase-r11fd2-verify.log`)

- Descriptor counts, both methods == 86 (expect 86; no deviation): source regex (8-field tokens, built tree) **86**; FD parse (stride 0x48=72 B from `SEC DEBUG/LOG` at `0xc070`, Name[32]+Addr/Len u64) **86**.
- Strings raw FD: `WLAN MSA` **1 (present)** / `DXE Heap\0` **2** / `DXE Heap Upper` **0** (Heap 2/0 ✔).
- Strings inner (parsed descriptor array): WLAN MSA present 1 (`0x9A700000+0x180000` Reserv), DXE Heap 1 / Upper 0, parsed `DXE Heap 0x9A900000+0x01300000` Conv @`0xc778`; PIL CDSP Heap Tail `0x97700000+0x800000`, PIL ADSP, PIL NPU each 1 (R09 kept); PIL IPA FW/GSI/GPU absent (R11 omitted).
- Tokens raw+inner agree: WLAN MSA present, DXE Heap 2/Upper 0.

## Pack — PASS rc0 (`logs/phase-r11fd2-pack.log`)

BOOT12PACK method verbatim (`scripts/pack-bootimg.py`, header v1, gzip mtime=0), only `--fd`/`--out`/`--work-dir` names changed:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-r11fd2/out-fd/SILICIUM_UEFI-r11rev.fd \
  --out out/Mu-a71-boot-r11rev.img \
  --work-dir tmp/phase-r11fd2/work-pack
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot-r11rev.img` | **1564672 B** | **`cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`** |

Embedded verify (in verify log): header `ANDROID!` v1, kernel_size 1559099; gzip EOF mtime 0, plain 3146192 B = BootShim 464 (byte-equal, sha `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`) + FD **byte-equal** to built FD (sha `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e`); embedded raw WLAN 1 / Heap 2 / Upper 0.

## State

B1-split asset only (V-R11only): flash gated on B-branch photos per BISECT-PROTOCOL Stage 3 B1 (outcome-B1 assumed). **NOT a fix** — no device evidence this lane; discriminating power per SPLITSPEC matrix only. Supersedes R11FD abort record.

## Harness

`scripts/test-r11fd2.py` (stdlib): pinned FD/img sha+size, Android header v1, gzip/plain split, BootShim prefix byte-equal, embedded FD byte-equal to pinned sha, FD descriptor parse ==86 with `DXE Heap 0x9A900000+0x01300000`, raw tokens Heap 2/Upper 0/WLAN 1, PIL R09 present / IPA absent, audit tokens (incl. r08rev catalog sha `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`), live sentinel shas == pristine pins.
Seed `--seed`: embedded plain FD copied to `tmp/phase-r11fd2/seed-plain.fd`, descriptor name byte flipped `DXE Heap`→`DXE Heaq`, seeded verify must FAIL rc1; production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r11fd2.py` | PASS (rc0), pre-cleanup | `logs/phase-r11fd2-harness.log` |
| `python3 scripts/test-r11fd2.py --seed` | FAIL as required (rc1) | `logs/phase-r11fd2-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r11fd2-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r11fd2/` (build tree, pack work dir, probe dir, tmp script, seed copies); deleted entirely, verified absent (`logs/phase-r11fd2-cleanup.log`), harness re-run PASS post-cleanup, sentinel-after == before (`logs/phase-r11fd2-sentinel-after.log`). No other paths written besides this audit, `scripts/test-r11fd2.py`, `out/Mu-a71-boot-r11rev.img`, and `logs/phase-r11fd2-*.log`. Canonical FD and original Mu tree untouched. No QEMU, no git ops on project repo, no flash.
