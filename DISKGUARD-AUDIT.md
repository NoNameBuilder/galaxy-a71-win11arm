# DISKGUARD audit — big consumers + deletion-candidate classification (REPORT ONLY)

Lane DISKGUARD. REPORT ONLY — delete NOTHING this lane. NO EMULATION/QEMU,
NO builds, no git ops performed. Scratch only `tmp/phase-diskguard/`
(census scripts, removed at end, verified absent). Logs:
`logs/phase-diskguard-*.log`. Harness: `scripts/test-diskguard.py`.

Sources read: `ASSETS4-AUDIT.md` (DF token `DF_FREE 8024834048`,
UniXNU du `86142091` B, gate `7441920000` B, gate margin `+582914048`),
`ASSETS3-AUDIT.md` (13 imgs census, sizes match live below). Lane summary
facts (given, not re-derived beyond caps): `tmp/stockxbl/xbl.elf` LIVE
build input (never candidate), `vendor/drivers` 766 files needed for
builds (not candidate), UniXNU clone KEPT (not candidate).

Method (python only, `nice -n 10`, ≤90s, no file reads for sizes — sizes
via `os.path.getsize` stat only; no full recursive walks over `vendor/`
or UniXNU): depth counting from a target dir — depth1 = file directly in
target, depth2 = file in target/subdir. Dir sums are depth≤2 from the
named target, cap 20000 files/target else CAP-SKIP recorded partial
(no cap hit this lane; max seen logs 3121 files). `logs/phase-diskguard-census.log`
(primary), `logs/phase-diskguard-census2.log` (depth1 aggregates).
UniXNU/uefi/Downloads depth1 only, no walk into subdirs.

## 1. Disk gate restated (ASSETS4 numbers) + live verdict

Recorded primary token: DF_FREE 8024834048
Arithmetic: 8024834048-8724459520=-699625472
Arithmetic (gate margin): 8024834048-7441920000=582914048

| Reading | Bytes | vs gate 7441920000 |
|---|---:|---:|
| ASSETS4 recorded | 8024834048 | +582914048 PASS |
| ASSETS3 baseline | 8724459520 | +1282539520 |
| DISKGUARD live (statvfs, census log) | 9270173696 | +1828253696 PASS |

Live arithmetic: 9270173696-7441920000=1828253696; live minus ASSETS4
recorded = 9270173696-8024834048=1245339648 (free rose since ASSETS4;
concurrent lanes — no attribution claimed).

Gate verdict: live free 9270173696 B ≥ 7441920000 B build gate — PASS,
margin +1828253696 B (ASSETS4 sweep margin was +582914048 B).

## 2. Project top-level consumers (depth≤2 sums from target)

| Target | Depth≤2 bytes | Files counted | Coverage |
|---|---:|---:|---|
| out/ | 2534746865 | 25 | complete flat listdir (see §3) |
| tmp/ | 541302562 | 19 | PARTIAL depth≤2 from tmp/ (12 dirs beyond depth skipped) |
| logs/ | 27388443 | 3121 | depth≤2, 0 dirs skipped |
| scripts/ | 3545015 | 373 | depth≤2, 0 dirs skipped |
| root files (depth1) | 2424494 | 320 | audits/txt/build files at repo root |
| acpi/ | 1981024 | 134 | depth≤2, 0 dirs skipped |
| patches/ | 176009 | 54 | depth≤2, 0 dirs skipped |
| config/ | 202 | 1 | depth≤2, 0 dirs skipped |
| vendor/ | 11997 | 5 | PARTIAL depth≤2 only — 10 dirs beyond depth skipped, deep tree NOT walked; true total unknown, NOT 11997 |

Vendor depth1 names (census2 log): drivers/ (14 immediate entries),
dwc3-host/ (1 immediate entry), no top files. `vendor/drivers` depth≤2
alone: 95190 B, 16 files, 33 dirs beyond depth2 skipped. The given
summary fact `vendor/drivers` 766 files needed for builds was NOT
re-counted this lane (would need a walk past the depth cap); live
depth1 count observed: 14 entries (5 files + 9 dirs).

Top consumers within measured coverage: out/ (2534746865) >> tmp/
partial (541302562) >> logs/ (27388443) >> scripts/ (3545015) >
root files (2424494) > acpi/ (1981024) > patches/ (176009) >
config/ (202). vendor/ true size is unmeasured beyond depth2 partial.

## 3. out/ images — individual sizes (listdir out/ only)

Live out/ entries: 25 (13 .img + 11 .fd at 3145728 B each +
`driver-manifest.json` 122097 B). The 13 .img names/sizes match
ASSETS3/ASSETS4 exactly (no new/vanished/mismatch claimed this lane;
live listdir checkable in census log + harness).

| Image | Size (B) |
|---|---:|
| out/a71-winpe.img | 1677721600 |
| out/a71-esp-rehearsal.img | 805340672 |
| out/Mu-a71-boot-memmaprev.img | 1564672 |
| out/Mu-a71-boot12.img | 1564672 |
| out/Mu-a71-boot11.img | 1564672 |
| out/Mu-a71-boot-r08rev.img | 1564672 |
| out/Mu-a71-boot-r11rev.img | 1564672 |
| out/Mu-a71-boot-seclog.img | 1542144 |
| out/Mu-a71-boot10.img | 1533952 |
| out/Mu-a71-boot9.img | 1533952 |
| out/Mu-a71-boot.img | 1519616 |
| out/Mu-a71-boot-bisect.img | 1517568 |
| out/Mu-a71-boot-pristine.img | 1488896 |

13-img sum: 2500021760 B. Check: 2500021760 + 11×3145728 (34603008) +
122097 = 2534746865 = out/ depth≤2 total in §2.

## 4. UniXNU + uefi (depth1 only, no walk)

`/home/signalss/a71/UniXNU` top entries (28: 13 files + 15 dirs):
top files full sum 233825 B (largest: devices.toml 192080,
components.toml 20474). Dir depth1-partial sums (immediate files only,
subdirs NOT walked — NOT comparable to full size): scripts 2069476
(286 files), reports 1458063 (4), .git 247734 (5), docs 159694 (4),
local-tools 35957 (10), assets 28076 (2), package 6091 (3),
templates 953 (1), all other dirs 0 immediate files. Depth1-partial
grand total = 4239869 B (immediate files only). Full clone size per
ASSETS4 one-run du: 86142091 B — not re-run this lane. Clone KEPT.

`/home/signalss/a71/uefi` depth1 names only (COPY-ONLY, no walk):
25 entries — 11 files, full depth1 file sum 1652486 B (Mu-a71-0.img
1384448, Status.md 237065, build_uefi.py 17312, Building.md 3718,
setup_env.sh 2611, build_active_devices.sh 2145, LICENSE 1884,
README.md 1793, .gitmodules 824, pip-requirements.txt 586,
.gitignore 100); 14 dirs named only, not walked (.git, .github,
Binaries, BootShim, Build, Common, Conf, Mu_Basecore, Platforms,
Resources, Silicium-ACPI, Silicon, logs, tmp).

## 5. tmp/ subdirs (depth≤2 inside each subdir; names classified only)

Coverage note: §2 tmp/ row is depth≤2 from tmp/ itself; rows below are
depth≤2 inside each subdir, so the two tables are not additive-exact.
Owner-lane lookup: grep of `ASSETS*-AUDIT.md` for tmp subdir tokens
found only phase-assets/phase-assets2/phase-assets3/phase-assets4
scratch tokens — no ASSETS token assigns an owner lane to any subdir
listed below. Owner = unknown for all rows except stockxbl (given
LIVE fact) and phase-diskguard (this lane). Zero-size rows may be
active-lane scratch currently empty — size zero is not proof of
abandonment. Full list with per-file detail: census log lines 40-85.

| Path | Size B (depth≤2 inside subdir) | Class |
|---|---:|---|
| tmp/phase-image | 540104008 | SCRATCH-RESIDUE?? |
| tmp/phase-pack10 | 5816676 | SCRATCH-RESIDUE?? |
| tmp/phase-fd10 | 1668659 | SCRATCH-RESIDUE?? |
| tmp/phase-sectouch | 155793 | SCRATCH-RESIDUE?? |
| tmp/phase-prodimg2 | 161718 | SCRATCH-RESIDUE?? |
| tmp/phase-ipa | 117808 | SCRATCH-RESIDUE?? |
| tmp/phase-vendrv | 77821 | SCRATCH-RESIDUE?? |
| tmp/phase-fd9 | 15792 | SCRATCH-RESIDUE?? |
| tmp/phase-fvsize | 15792 | SCRATCH-RESIDUE?? |
| tmp/phase-feedtoml | 10599 | SCRATCH-RESIDUE?? |
| tmp/phase-push69 | 1145 | SCRATCH-RESIDUE?? |
| tmp/phase-drivers2 | 11997 | SCRATCH-RESIDUE?? |
| tmp/stockxbl | 4195023 | NEVER |
| tmp/phase-audiostk | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-checkfix | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-dispdxe | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-fd10prep | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-fd11prep | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-hang | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-heap2int | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-merge7 | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-merge8 | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-muperfect | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-preinj | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-prodimg | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-release2 | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-rtcflash | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-safety1 | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-seclog | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-spkamp | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-taswin | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-touch | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-wimstage | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-winhostspec | 0 | SCRATCH-RESIDUE?? |
| tmp/phase-winpechk | 0 | SCRATCH-RESIDUE?? |

tmp/ root files (depth1, census log): err.txt 0, gap529-chksum.log
3031, gap529-gcd.log 3398, gap529-memprot.log 1881, phase-flash-pit.txt
389, phase-mcfgint-validate.txt 516, phase-push42-tree.txt 18377,
pushlist.txt 1733, pushlist2.txt 1777 — all small, class
SCRATCH-RESIDUE?? by the same owner-unknown rule.

Note: tmp/phase-prodimg2 (161718) sorts above tmp/phase-sectouch
(155793) in size; both listed with exact sizes regardless of row order.

## 6. Downloads (USER-DATA context, depth1 only, dirs not walked)

`/home/signalss/Downloads`: 178 entries — 162 files, depth1 file sum
47985617722 B; 16 dirs named only in census log (APKs, Archives,
Documents, Executables, Images, Misc, Music, SAMFW (1).COM_… ,
Scripts, SteaMidra-6.6.6-linux, T505_LOADER_BIT7, Torrents, Videos,
acpi-tables, node_modules, t500-fl), sizes excluded (no walk).

Largest depth1 files (full names+sizes for all 178: census log):

| File | Size B |
|---|---:|
| SAMFW.COM_SM-S931B_EUX_S931BXXUCDZIF_fac.zip | 28837725506 |
| AP_A715FXXSBDXB1_…_meta_OS13.tar.md5.zip | 5853721210 |
| COMBINATION_FAC_FAQ0_A715FXXU6AUH1_BITB_HYBRID_BL-BDXB1.tar.md5 | 3659765854 |
| SAMFW.COM_COMBINATION_SM-A715F_A715FXXU6AUH1.zip | 1723793457 |
| archlinux-x86_64.iso | 1317568512 |
| winpe_desktop_NODRIVERS.zip | 611718614 |
| NikGapps-crdroid-official-arm64-16-20260223-signed.zip | 471229202 |
| PixelifyNext-BETA-v7.0.zip | 449029984 |

## 7. Candidates table (classification only — coordinator/user decide)

NEVER = never a deletion candidate this lane. EVIDENCE = record to keep.
SCRATCH-RESIDUE?? = owner-lane unknown, coordinator/user decide.
USER-DATA = never candidate, listed for context only.
No deletion recommendations beyond this classification.

| Path | Size B | Class |
|---|---:|---|
| tmp/stockxbl/xbl.elf | 4194304 | NEVER |
| vendor/drivers | 95190 depth≤2 PARTIAL (summary fact: 766 files needed, not re-counted) | NEVER |
| vendor/ | 11997 depth≤2 PARTIAL (true total unmeasured) | NEVER |
| /home/signalss/a71/UniXNU | 86142091 | NEVER |
| out/ (13 imgs) | 2500021760 | NEVER |
| logs/ | 27388443 | EVIDENCE |
| root files (320, depth1) | 2424494 | EVIDENCE |
| tmp/phase-image | 540104008 | SCRATCH-RESIDUE?? |
| tmp/phase-pack10 | 5816676 | SCRATCH-RESIDUE?? |
| tmp/phase-fd10 | 1668659 | SCRATCH-RESIDUE?? |
| tmp/phase-prodimg2 | 161718 | SCRATCH-RESIDUE?? |
| tmp/phase-sectouch | 155793 | SCRATCH-RESIDUE?? |
| tmp/phase-ipa | 117808 | SCRATCH-RESIDUE?? |
| tmp/phase-vendrv | 77821 | SCRATCH-RESIDUE?? |
| tmp/phase-fd9 | 15792 | SCRATCH-RESIDUE?? |
| tmp/phase-fvsize | 15792 | SCRATCH-RESIDUE?? |
| tmp/phase-drivers2 | 11997 | SCRATCH-RESIDUE?? |
| tmp/phase-feedtoml | 10599 | SCRATCH-RESIDUE?? |
| tmp/phase-push69 | 1145 | SCRATCH-RESIDUE?? |
| tmp/phase-* (22 zero-size subdirs) | 0 each | SCRATCH-RESIDUE?? |
| Downloads (162 depth1 files) | 47985617722 | USER-DATA |

Zero-size tmp/phase-* names (24): phase-audiostk, phase-checkfix,
phase-dispdxe, phase-fd10prep, phase-fd11prep, phase-hang,
phase-heap2int, phase-merge7, phase-merge8, phase-muperfect,
phase-preinj, phase-prodimg, phase-release2, phase-rtcflash,
phase-safety1, phase-seclog, phase-spkamp, phase-taswin, phase-touch,
phase-wimstage, phase-winhostspec, phase-winpechk (22 names; the
this-lane scratch tmp/phase-diskguard is excluded — removed at end,
not a candidate row). Biggest scratch-residue??
candidate by measured size: tmp/phase-image 540104008 B.

Harness NEVER-class path tokens (exact substrings checked by
`scripts/test-diskguard.py`): the five NEVER rows above, verbatim.

## Harness / seed / cleanup

`scripts/test-diskguard.py` (stdlib, `nice -n 10`, ≤90s): audit tokens
(DF_FREE as found `DF_FREE 8024834048`, gate `7441920000`, margin
`+582914048`, UniXNU `86142091`, live DF token `9270173696` as recorded
snapshot — live free re-read and gate-asserted, expected-img sizes,
EVIDENCE/SCRATCH-RESIDUE??/USER-DATA class tokens, the five NEVER-row
tokens verbatim), live checks (out 13 img names+sizes == ASSETS3/4,
stockxbl/xbl.elf size 4194304, vendor/drivers + UniXNU dirs present,
live free ≥ gate printed as DF_FREE_LIVE). No walks in harness beyond
out/ listdir + single-file stats.

- Normal: PASS rc0 (`logs/phase-diskguard-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-diskguard/seed-audit.md`,
  NEVER→SAFE flip: every `NEVER` replaced by `SAFE` in the copy):
  FAIL rc1 expected (`logs/phase-diskguard-seed.log`); seed copy
  self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-diskguard-harness-postclean.log`),
  seed FAIL (`logs/phase-diskguard-seed-postclean.log`), scratch absent
  verified (`logs/phase-diskguard-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-diskguard.py`,
`logs/phase-diskguard-*.log`.
