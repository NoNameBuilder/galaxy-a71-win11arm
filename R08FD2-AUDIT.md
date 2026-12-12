# R08FD2 audit — V-R08only rebuild+verify+pack (B1-split asset)

Lane R08FD2. Host-only build+verify+pack, NO QEMU ever, no flash/device ops, no git ops.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (script rsync-copies to scratch; sentinel shas before/after below).
Scratch only `tmp/phase-r08fd2/` (deleted at end, verified absent).
Variant V-R08only per `SPLITSPEC-AUDIT.md`: omit step 206 only, heap-fix literal applies, WLAN absent, Heap 2/0.
Prior lane `R08FD-AUDIT.md`: build rc0 59s, FD discarded unverified — this lane rebuilds, verifies, packs.
Logs: `logs/phase-r08fd2-*.log`.

**HEADLINE deviation: 87 brief / 88 partition** — brief arithmetic is 89−2=87, but descriptor count is 88 by both methods below. Per SPLITSPEC the R08 delta interacts with R09 (head split removed by R09 anyway); 87 is unattainable without dropping a second descriptor. Gate asserts 88, not 87.

## Caps

- NO QEMU ever. Compile ONLY with `MAKEFLAGS=-j2` exported and `nice -n 10` (both exported/wrapped; see build log header).
- Script-ignores note: canonical EDK2 `build` line hardcodes `-n 4` and ignores `MAKEFLAGS` for EDK2 job count (BootShim `make` is the only MAKEFLAGS consumer). To enforce the cap, tmp script copy sets EDK2 `-n 2` (commented `R08FD2 cap`). **J2 used: yes** (MAKEFLAGS=-j2 exported + EDK2 -n 2 in tmp copy + nice -n 10 wrapper). No higher parallelism anywhere.
- This is the ONLY build lane. Timeout 1500s. No git ops.

## Safety gate — PASS (`logs/phase-r08fd2-gate.log`)

Canonical script rsync-copies `SRC→$SCRATCH/uefi` (line 159); patches apply only under `$UEFI` (scratch copy). Tmp copy re-guards `SCRATCH` to `tmp/phase-r08fd2` only.
SRC `/home/signalss/a71/uefi` 2.0G (sane). Sentinel-before == pristine pins (6 files, `logs/phase-r08fd2-gate.log`):
MemoryMapLib.c `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`,
a71.fdf `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`,
DXE.inc `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`,
APRIORI.inc `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`,
SiliciumPkg.dsc.inc `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`.
Canonical `out/SILICIUM_UEFI-windows11.fd` untouched (`b6444567…a82`, 3145728 B, before and after).

## Dependency probe — PASS (`logs/phase-r08fd2-depprobe.log`)

Literal omit-206 leaves 207 fwregions rc1 (anchors R08 comment/head). Tmp re-anchored patches replayed on pristine `MemoryMapLib.c` copy: fwregions-minus-msa rc0 (71→74), reserved-minus-msa rc0 (→77), reserved2 rc0 (→88), modem rc0, heap-fix literal rc0, heap2 rc0. WLAN absent throughout. Parsed source tail: `DXE Heap 0x9A917000+0x012E9000` Conv, `PIL ADSP 0x97F00000+0x02980000` Reserv. Re-anchored patch texts are also in scratch (deleted at cleanup); method per `MEMMAPFD-AUDIT.md` tmp-script omit.

## Build — PASS rc0 (`logs/phase-r08fd2-build.log`, `logs/phase-r08fd2-scriptdiff.log`)

Tmp copy `tmp/phase-r08fd2/fd-build-r08rev2.sh`: OMIT R08 step 206 (`a71pkg-memmap-msa.patch` omitted, R-number comment), re-anchored 207/208 tmp patches, heap-fix literal kept, merged8 default, DWC3 on; ROOT pinned, SCRATCH guard → phase-r08fd2, EDK2 `-n 2` cap (above), FD to scratch `out-fd/SILICIUM_UEFI-r08rev.fd` (canonical FD untouched). `bash -n` OK. Diff vs canonical preserved in scriptdiff log.

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  bash tmp/phase-r08fd2/fd-build-r08rev2.sh > logs/phase-r08fd2-build.log 2>&1
# BUILD_RC=0, EDK2 - Done -, Build total 00:00:40 (00:13:03→00:14:04)
```

No `memmap-msa` PATCH line (omitted); all other steps applied rc0 including `memmap-heap-fix` + `memmap-heap2-fix` literal.

| FD | Value |
|---|---|
| sha256 | `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3` |
| size | **3145728 B** |
| built-tree MemoryMapLib.c sha256 | `54a659a69a2713f5cce9c1d93a27296bae7c03ec92431210ba227e5e632a5c8d` |

## Verify — PASS (`logs/phase-r08fd2-verify.log`)

- Descriptor counts, both methods == 88 (window 87 brief / 88 partition; deviation=headline above):
  source regex (8-field tokens, built tree) **88**; FD parse (stride 0x48=72 B from `SEC DEBUG/LOG` at `0xc070`, Name[32]+Addr/Len u64) **88**.
- Strings raw FD: `WLAN MSA` **0 (absent)** / `DXE Heap\0` **2** / `DXE Heap Upper` **0** (Heap 2/0 ✔).
- Strings inner (parsed descriptor array): WLAN MSA absent, DXE Heap 1 / Upper 0, parsed `DXE Heap 0x9A917000+0x012E9000` Conv @`0xc808`; PIL CDSP Heap Tail `0x97700000+0x800000`, PIL ADSP, PIL NPU, PIL IPA FW/GSI/GPU each 1 (R09/R11 kept).
- Tokens raw+inner agree: WLAN MSA absent, DXE Heap 2/Upper 0.

## Pack — PASS rc0 (`logs/phase-r08fd2-pack.log`)

BOOT12PACK method verbatim (`scripts/pack-bootimg.py`, header v1, gzip mtime=0), only `--fd`/`--out`/`--work-dir` names changed:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-r08fd2/out-fd/SILICIUM_UEFI-r08rev.fd \
  --out out/Mu-a71-boot-r08rev.img \
  --work-dir tmp/phase-r08fd2/work-pack
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot-r08rev.img` | **1564672 B** | **`7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`** |

Embedded verify (in verify log): header `ANDROID!` v1, kernel_size 1559085; gzip EOF mtime 0, plain 3146192 B = BootShim 464 (byte-equal, sha `33465060…ce4bfd`) + FD **byte-equal** to built FD (sha `676167cc…680a1a3`); embedded raw WLAN 0 / Heap 2 / Upper 0.

## State

B1-split asset only (V-R08only): flash gated on photos per BISECT-PROTOCOL Stage 3 B1 (outcome-B1 assumed). **NOT a fix** — no device evidence this lane; discriminating power per SPLITSPEC matrix only.

## Harness

`scripts/test-r08fd2.py` (stdlib): pinned FD/img sha+size, Android header v1, gzip/plain split, BootShim prefix byte-equal, embedded FD byte-equal to pinned sha, FD descriptor parse ==88 with `DXE Heap 0x9A917000+0x012E9000`, raw tokens Heap 2/Upper 0/WLAN 0, PIL tokens present, audit tokens, live sentinel shas == pristine pins.
Seed `--seed`: embedded plain FD copied to `tmp/phase-r08fd2/seed-plain.fd`, descriptor name byte flipped `DXE Heap`→`DXE Heaq`, seeded verify must FAIL rc1; production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r08fd2.py` | PASS (rc0), pre-cleanup | `logs/phase-r08fd2-harness.log` |
| `python3 scripts/test-r08fd2.py --seed` | FAIL as required (rc1) | `logs/phase-r08fd2-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r08fd2-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r08fd2/` (build tree ~971M, pack work dir, probe dir, tmp script/patches, seed copies); deleted entirely, verified absent (`logs/phase-r08fd2-cleanup.log`), harness re-run PASS post-cleanup, sentinel-after == before (`logs/phase-r08fd2-sentinel-after.log`). No other paths written besides this audit, `scripts/test-r08fd2.py`, `out/Mu-a71-boot-r08rev.img`, and `logs/phase-r08fd2-*.log`. Canonical FD and original Mu tree untouched. No QEMU, no git, no flash.
