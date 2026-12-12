# SDDGPT1-AUDIT — verify sdd (LUN3) GPT idx16=logfs from on-disk dumps (lane SDDGPT1)

Host-side census only. NO device ops, NO flash, NO builds, NO QEMU/network.
Python stdlib only (`nice -n 10`, ≤45 s/run). Scratch only
`tmp/phase-sddgpt1/` (removed at end). Builds on `LOGFS3-AUDIT.md`
(PIT #59 LOGFS 8388608 B, by-name→sdd16 inferred, no sdd GPT dump;
9 tables searched, 8 sda GPT bins) and `LOGFS4-AUDIT.md`
(`BYNAME_SDD_GPT=UNVERIFIED` carried unknown).

## Machine tokens (harness asserts these actuals)

- `VERDICT=SDDGPT-NOT-ON-DISK`
- `SDD_GPT_BLOBS=0 SDD_DIGIT_NAMED=0 LUN3_NAMED=0 BYNAME_SDD_GPT=UNVERIFIED`
- `PIT_LOGFS_ENTRY=59 PIT_LOGFS_ID=52 PIT_LOGFS_OFFBLK=3817 PIT_LOGFS_CNTBLK=2048 PIT_LOGFS_BYTES=8388608 PIT_LOGFS_FILEOFF=3 PIT_FLASH=logfs_ufs_8mb.bin`
- `EXPECTED_SDD16_IDX=16 EXPECTED_GPT_NAME=logfs EXPECTED_GPT_SIZE=8388608`
- `BOOTLOG_COUNTS=sda32,sdb2,sdc2,sdd28`
- `SCOPES_SNAPSHOT=project_excl:31631,a71:97458,artifacts_android:5,device_pull:50,harvest_out:6`
- `SCAN64K_CITED_FILES=61 SCAN64K_CITED_EFI_HITS=6 SCAN64K_METHOD=first65536_bytes_sector_aligned_valid_header SCAN64K_RAW_OCCURRENCES_CITED=7`
- `BIN_EFI64K_PROJECT=0 BIN_EFI64K_A71=6 BIN_FILES_SNAPSHOT=project:23,a71:200`
- `GPT_BINS_PARSED=8 GPT_LUN_ATTRIBUTION=sda_LUN0_all GPT_ENTRIES_EACH=36 GPT_POPULATED_PARSED=32 GPT_IDX16_SDA=dqmdbg GPT_LOGFS_ROWS_ALL=0`
- `GPT_HEAD_SHA256=5baa27ff4c1682938c522445ff21237a5c4d2b4858063371090a4b33e7d5571b`
- `GPT_TAIL_SLICE_SHA256=5d354c9d30951a3b2e6beeaf0d710e0c913c2f480e2f23407d37115b24fc0599`
- `PIT_SHA256=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8 PIT_SIZE=23324`
- `BAKGPT_SIZE=22016 BAKGPT_SHA256_16=8c35ed77d232dd06 BAKGPT_ENTRIES=ESP,userdata BAKGPT_LOGFS=NOT-IN-TABLE BAKGPT_CLASS=HOST-BUILT-EXCLUDED`
- `SDDGPT_TOKEN=SDD-GPT-NOT-ON-DISK`

`SCOPES_SNAPSHOT` = LOGFS3-cited scope file counts at census time
(`logs/phase-sddgpt1-census4.log`), `.git`/`Build` pruned; project
excludes this lane's deliverables/scratch (else counts self-shift).
Volatile totals (project/a71 trees are written by other lanes) are
quoted snapshots; the harness asserts the stable invariants live
(cited-dir counts, candidate sets, parses) and prints live totals.

## 1. Dump hunt (task 1)

Scopes searched (recursive file counts above): project
`/home/signalss/galaxy-a71-win11arm` (31631 excl. deliverables),
plus LOGFS3-cited dump dirs `/home/signalss/a71/artifacts/android`
(5), `/home/signalss/a71/tmp/work/device-pull` (50),
`/home/signalss/a71/tmp/harvest2/out` (6), plus whole-tree sweep
`/home/signalss/a71` (97458, superset of the cited dirs).

Name sweep (basename regex `sdd|lun3|gpt`, case-insens.):
project_excl hits=4 (`scripts/make-gpt.py` + its `__pycache__`,
`tmp/phase-dwc3/.../UsbMsdDxe.efi` false positive,
`tmp/phase-winpe-real1/disk.img.bak-gpt` host-built, §2);
a71 hits=94, all source/driver false positives
(`SdDxe*`/`UsbMsdDxe*`/`SdDevice.c`/`Gpt*.c|h` etc.).
Strict tokens across both trees: basenames matching `sdd<digit>`
= **0**, containing `lun3` = **0** (`SDD_DIGIT_NAMED=0 LUN3_NAMED=0`).
Files matching `gpt*.bin` = exactly the 8 known sda bins (§2);
no other `gpt*.bin`, `*sdd*`, or `*lun3*` blob exists under any
searched name.

Content scan (`EFI PART`, first 65536 bytes, sector-aligned with
valid rev/hdrsize fields — stated method): all 61 files in the
3 cited dirs → 7 raw string occurrences, 6 valid hits, all
known sda bins (the 7th is a stray unaligned string inside
`artifacts/android/partitions/full-20261202/xbl.elf`@48812,
rev/hdrsize=0, not a GPT header)
(`gpt-head.bin`@4096 ×2 copies, `gpt-sda-head-before-rename.bin`@4096,
`gpt-after-rename.bin`@0, `gpt-tail.bin`@8192 ×2 slices).
All `.bin` files tree-wide, first 64 KiB: project 0/23 hits,
a71 6/200 hits (same 6 files) — no hidden GPT blob under a
generic `.bin` name in either tree.
Method limit: backup headers beyond 64 KiB are missed by this
scan — that affects exactly the 2 known tail files whose backup
header sits at offset 159744 (§2, parsed full-file there); every
other file in the cited dirs was also scanned full-content
during census (`logs/phase-sddgpt1-census1.log`, tar members
not unpacked — stated limit).

## 2. GPT parses — per-LUN table (task 2)

Stdlib `struct` parse (header: cur/bak LBA, entry LBA/num/size;
entries: type GUID, first/last LBA, UTF-16LE name; 4096-B sectors).
All 8 candidate bins attribute to **sda / LUN0** (36 entries,
32 populated, idx22 `recovery` 82726912 B, idx32
`userdata`/`darwin`); LOGFS row in none of them.

| LUN | GPT file(s) | entries/populated | LOGFS row |
|---|---|---|---|
| 0 (sda) | `artifacts/android/gpt-head.bin` (163840 B, sha256 in tokens) | 36/32, hdr@4096 | NOT-IN-TABLE (idx16=`dqmdbg` 16777216 B) |
| 0 (sda) | `device-pull/gpt-head.bin` (byte-identical to above) | 36/32 | NOT-IN-TABLE |
| 0 (sda) | `device-pull/gpt-sda-head-before-rename.bin` (163922 B) | 36/32, hdr@4096 | NOT-IN-TABLE |
| 0 (sda) | `device-pull/gpt-after-rename.bin` (41039 B, hdr@0) | 36/32, idx32=`darwin` | NOT-IN-TABLE |
| 0 (sda) | `device-pull/gpt-sda-tail-before-rename.bin` (163922 B, backup hdr@159744, entries@28672) | 36/32 | NOT-IN-TABLE |
| 0 (sda) | `harvest2/out/gpt-tail.bin` (163840 B, backup hdr@159744, entries@28672) | 36/32, idx32=`darwin` | NOT-IN-TABLE |
| 0 (sda) | `artifacts/android/gpt-tail.bin` + `device-pull/gpt-tail.bin` (12288 B slices, byte-identical, sha256 in tokens) | hdr-only @8192, cur=31218687 bak=1 num=36, entry array ABSENT from slice | NOT-PARSED-HEADER-ONLY |
| 1 (sdb) | — none on disk — | — | NOT-ON-DISK |
| 2 (sdc) | — none on disk — | — | NOT-ON-DISK |
| 3 (sdd) | — none on disk — | — | **NOT-ON-DISK** |

Excluded: `tmp/phase-winpe-real1/disk.img.bak-gpt` (22016 B,
512-B-sector GPT @512, entries `ESP` 134217728 B + `userdata`
939489280 B only) — host-built WinPE image per LOGFS3, not an
A71 device table; LOGFS NOT-IN-TABLE there too.

No sdd GPT blob was found, so no idx16 name/size could be
compared against PIT #59 from a GPT. For the record, PIT #59
(re-parsed live, lines 915–926 of `tmp/phase-flash-pit.txt`):
`Identifier: 52`, `Partition Block Size/Offset: 3817`,
`Partition Block Count: 2048`, `File Offset (Obsolete): 3`,
`Partition Name: LOGFS`, `Flash Filename: logfs_ufs_8mb.bin`
→ expected sdd GPT row (LOGFS3 inference, still GPT-unverified):
idx16, name `logfs`, 2048×4096 = 8388608 B, LBA 3817–5864.
Boot-log priority corroboration unchanged (LOGFS3 §1):
`device-pull/last_kmsg.txt:7604` "sdd: sdd1 … sdd28" (28 =
LUN3 PIT core count), `:7599` sda32, `:7593-7594` sdc2/sdb2.

## 3. Verdict (task 3)

`SDD-GPT-NOT-ON-DISK` — no sdd/LUN3 GPT dump exists in the
project tree or any LOGFS3-cited dump dir (name sweep +
full `.bin`/cited-dir `EFI PART` scan + parse of all 8
candidate bins, every one sda/LUN0). Therefore
`SDDGPT-VERIFIED` and `SDDGPT-DIFF` are both unreachable from
on-disk dumps: idx16=`logfs` on sdd remains the LOGFS3
PIT+boot-log inference, and `BYNAME_SDD_GPT=UNVERIFIED`
(LOGFS4) stays carried — closing it needs a device-side
read-only GPT pull (e.g. dd of LUN3 PGPT area), out of scope
for this host-only lane.

## Harness / seed / cleanup

- `scripts/test-sddgpt1.py` (stdlib, `nice -n 10`, ≤45 s):
  audit-token asserts + live re-scan/re-parse — cited-dir
  counts 5/50/6, first-64KiB `EFI PART` hit set over cited
  files and over all `.bin` in project+a71, `sdd<digit>`/
  `lun3` name invariants, `gpt*.bin` set == known 8, stdlib
  GPT parse of all 8 bins (36/32, idx16 `dqmdbg`, no logfs,
  idx22 recovery size) + 2 header-only slices, bak-gpt
  512-B parse, PIT #59 fields + size/sha256, boot-log
  sda32/sdd28 lines, hash spots (gpt-head/tail/PIT).
- `--seed`: flips `VERDICT=SDDGPT-NOT-ON-DISK`→`SDDGPT-VERIFIED`
  in a `tmp/phase-sddgpt1/` copy → FAIL rc1, production audit
  untouched, seed copy self-removed.
- Logs: `logs/phase-sddgpt1-census*.log`,
  `logs/phase-sddgpt1-harness.log`,
  `logs/phase-sddgpt1-seed.log`,
  `logs/phase-sddgpt1-postclean.log`,
  `logs/phase-sddgpt1-cleanup.log`.
- Scratch `tmp/phase-sddgpt1/` removed at lane end; post-cleanup
  harness re-run PASSes, scratch absent.
