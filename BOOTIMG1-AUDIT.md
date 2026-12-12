# BOOTIMG1-AUDIT — BOOTSEQ1 candidate images on disk: identity, size-fit, embedded-FD, flash-table coverage

Caps honored: LIGHT only (`nice -n 10`), NO builds, NO device/flash/PIT capture,
NO QEMU/emulation ever. Python stdlib only, per-run ≤30s. Scratch only
`tmp/phase-bootimg1/` (deleted at lane end, verified absent). `out/` read-only
(hash before in `logs/phase-bootimg1-probe.log`, hash after in
`logs/phase-bootimg1-out-after.log`; compare in `logs/phase-bootimg1-out-compare.log`:
zero changed/removed, sole addition `Mu-hakios-fd17.img` landed mid-lane by the
FD17 lane itself). No script edits by this lane.

Machine tokens:

BOOTIMG1-VERDICT=BOOTIMG-READY
BOOTIMG1-STEP1=READY
BOOTIMG1-STEP2=READY
BOOTIMG1-STEP3-FD16-FALLBACK=READY
BOOTIMG1-STEP3-FD17=READY
BOOTIMG1-STEP4-R08REV=READY
BOOTIMG1-STEP4-R11REV=READY
BOOTIMG1-STEP4-R09REV=READY
BOOTIMG1-FD15=DIAGNOSTIC-ONLY-VERIFIED
BOOTIMG1-SIZE-Mu-hakios-orig.img=1488896
BOOTIMG1-SIZE-Mu-a71-boot-bisect.img=1517568
BOOTIMG1-SIZE-Mu-a71-boot16-fd16.img=1564672
BOOTIMG1-SIZE-Mu-a71-boot-r08rev.img=1564672
BOOTIMG1-SIZE-Mu-a71-boot-r11rev.img=1564672
BOOTIMG1-SIZE-Mu-a71-boot-r09rev.img=1564672
BOOTIMG1-SIZE-Mu-a71-boot15-fd15.img=1564672
BOOTIMG1-SIZE-Mu-hakios-fd17.img=1564672
BOOTIMG1-BOOT-PARTITION-BYTES=67108864

## Expected values (sources)

BOOTSEQ1-AUDIT.md image table: orig 1488896 B `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188`;
bisect 1517568 B `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`;
FD16 1564672 B `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`;
r08rev 1564672 B `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`;
r11rev 1564672 B `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`;
r09rev 1564672 B `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`.
FD15 trace img (diagnostic-only, present on disk): `Mu-a71-boot15-fd15.img` 1564672 B
`d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed` (FD15BUILD-AUDIT.md + flash table).
FD17 img: ABSENT at probe start (no `out/*fd17*`, no `FD17HAKIOS1-AUDIT.md` in
`logs/phase-bootimg1-probe.log`), then LANDED MID-LANE: `out/Mu-hakios-fd17.img`
mtime 2026-12-12 17:39:27 +0200 and `FD17HAKIOS1-AUDIT.md` appeared during this
lane. Verified live vs that audit's expected values (below): img 1564672 B
`f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56`, embedded FD
3145728 B `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` —
both MATCH. Flash-table tokens measured 0/0 on first FD17 measure (FD17 lane:
"`scripts/flash-a71-boot.sh` not edited"), then 1/1 after a known-sha entry
(`Mu-hakios-fd17.img) EXPECTED="f155fde3…"` line 95) landed during this lane →
FD17 Step3 substitute rule now satisfiable; FD16 remains verified fallback.

Expected embedded FD sha (build audits): orig `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721`
(HAKIOSORIG1); bisect/FD2 `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` (BISECT, source
`out/SILICIUM_UEFI-windows2.fd`); FD16 `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d`
(FD16BUILD); r08rev `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3` (R08FD2);
r11rev `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` (R11FD2);
r09rev `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` (R09FD4);
FD15 `9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013` (FD15BUILD).

## Embedded-FD extraction method (documented, quoted)

HAKIOSORIG1-AUDIT.md embedded verify: "header `ANDROID!` v1 page 2048 kernel_size 1483259;
zlib decompressobj(31) stops at gzip EOF (DTB tail is not a gzip member); plain 3146192 B =
BootShim 464 + FD byte-equal `embedded_eq_fd=True`". FD16BUILD-AUDIT.md pack verify: "header
`ANDROID!` v1 kernel_size 1559078; gzip EOF, mtime `00000000`; plain 3146192 B = BootShim 464
byte-equal + FD byte-equal". Implemented exactly as `scripts/test-hakiosorig1.py:embedded_fd`:
`struct.unpack_from("<9I", img, 8)` → kernel_size, …, page_size, header_version==1; kernel =
`img[page_size:page_size+kernel_size]`; `zlib.decompressobj(31).decompress(kernel)`; embedded FD =
`plain[464:]`, BootShim prefix `plain[:464]`. Method documented → no UNKNOWN-METHOD.

## Identity / fit / embedded / flash coverage (live, `logs/phase-bootimg1-probe.log`)

BOOT partition for fit test: 67108864 B (16384×4096 web-evidence size per BOOTSEQ1; same-session
PIT gate still governs any flash — not claimed here). Flash counts are token counts in
`scripts/flash-a71-boot.sh` (5936 B at final measure, sha256 `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`; was 5828 B/`bbe231ae…` at probe start before the FD17 entry landed mid-lane).

| Candidate (out/) | Exist | Size B | sha256 (live) | vs expected | Fit ≤67108864 | Kernel B / plain B | Embedded FD size/sha256 | Emb vs expected FD | Emb vs standalone .fd in out/ | Flash basename/sha tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| Mu-hakios-orig.img | yes | 1488896 | 82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188 | MATCH | PASS (margin 65619968) | 1483259 / 3146192 | 3145728 / b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721 | MATCH | NO-STANDALONE | 1 / 1 |
| Mu-a71-boot-bisect.img | yes | 1517568 | c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82 | MATCH | PASS (margin 65591296) | 1513087 / 3146192 | 3145728 / 0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f | MATCH | YES byte-equal `SILICIUM_UEFI-windows2.fd` | 1 / 1 |
| Mu-a71-boot16-fd16.img | yes | 1564672 | daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a | MATCH | PASS (margin 65544192) | 1559078 / 3146192 | 3145728 / 1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d | MATCH | NO-STANDALONE | 1 / 1 |
| Mu-a71-boot-r08rev.img | yes | 1564672 | 7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb | MATCH | PASS (margin 65544192) | 1559085 / 3146192 | 3145728 / 676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3 | MATCH | NO-STANDALONE | 1 / 1 |
| Mu-a71-boot-r11rev.img | yes | 1564672 | cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b | MATCH | PASS (margin 65544192) | 1559099 / 3146192 | 3145728 / 001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e | MATCH | NO-STANDALONE | 1 / 1 |
| Mu-a71-boot-r09rev.img | yes | 1564672 | 10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d | MATCH | PASS (margin 65544192) | 1559206 / 3146192 | 3145728 / 36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa | MATCH | NO-STANDALONE | 1 / 1 |
| Mu-a71-boot15-fd15.img | yes | 1564672 | d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed | MATCH | PASS (margin 65544192) | 1559216 / 3146192 | 3145728 / 9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013 | MATCH | NO-STANDALONE | 1 / 1 |

All embedded parses: `ANDROID!` v1, page 2048, gzip EOF true, mtime `00000000`, BootShim prefix
464 B sha256 `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`,
gzip unused tail 388050 B sha256 `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` (DTB).

Standalone `.fd` in `out/` (11 files, live sizes/shas in probe log): `SILICIUM_UEFI-windows.fd`,
`windows2.fd` … `windows11.fd` (all 3145728 B). Only bisect embedded FD has a standalone hit
(`windows2.fd`, byte-equal). Orig/FD16/splits/FD15/FD17 built FDs were scratch-only at build time and
were never copied to `out/` as `.fd` → NO-STANDALONE (not a mismatch; embedded-vs-expected-FD MATCH
above is the equality evidence for those).

| Mu-hakios-fd17.img (landed mid-lane) | yes | 1564672 | f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56 | MATCH vs FD17HAKIOS1-AUDIT.md | PASS (margin 65544192) | 1559184 / 3146192 | 3145728 / 1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c | MATCH | NO-STANDALONE | 1 / 1 |

FD15 trace img: present, verified above, diagnostic-only — not a BOOTSEQ step image.
FD17 img: landed mid-lane, identity MATCH (see Expected), flash tokens 1/1 at final measure (0/0 at first FD17 measure, entry landed during lane).

## Readiness per BOOTSEQ step

READY = exist + MATCH + fit PASS.

| BOOTSEQ step | Image | Readiness |
|---|---|---|
| Step1 CONTROL | Mu-hakios-orig.img | READY |
| Step2 FD2 bisect | Mu-a71-boot-bisect.img | READY |
| Step3 candidate (FD17 if landed, else FD16 fallback) | Mu-a71-boot16-fd16.img | READY (FD16 fallback); FD17 `Mu-hakios-fd17.img` READY (landed mid-lane, img+embedded MATCH its audit, flash 1/1) |
| Step4 splits B1 order | Mu-a71-boot-r08rev.img → r11rev → r09rev | READY (all three) |

## Verdict

BOOTIMG-READY — all Step1/2/3-fallback/4 images verified (exist, size+sha MATCH expected, fit PASS,
embedded FD MATCH expected FD, flash-table tokens present 1/1 each). No mismatches, none missing.
FD17 landed mid-lane, identity-verified MATCH vs FD17HAKIOS1-AUDIT.md, flash tokens 1/1 at
final measure (0/0 at first FD17 measure; entry landed during lane, named here). FD16 fallback
also READY, so Step3 is covered either way.

## Harness

`scripts/test-bootimg1.py` (stdlib only): live re-hash of all 7 BOOTSEQ candidate imgs + FD17 img;
asserts exist + size + sha MATCH + fit ≤67108864B against pinned values and audit size/verdict tokens (actual
governs: tokens in audit must equal computed values); embedded-FD extraction per method above
asserting plain 3146192, BootShim sha, embedded sha == expected FD; standalone check (bisect
byte-equal to `SILICIUM_UEFI-windows2.fd`, others NO-STANDALONE = no `out/*.fd` hashes to embedded);
flash token counts basename==1 and sha==1 per candidate including FD17;
FD17 token BOOTIMG1-STEP3-FD17=READY.
`--seed` flips the orig size token in a scratch copy of the audit under `tmp/phase-bootimg1/` →
FAIL rc1, copy removed. Harness writes nothing outside `tmp/phase-bootimg1/`.
Runs: PASS pre-cleanup, seed FAIL rc1, PASS post-cleanup (`logs/phase-bootimg1-*.log`).

## Files delivered

- `BOOTIMG1-AUDIT.md` (this file)
- `scripts/test-bootimg1.py`
- `logs/phase-bootimg1-*.log`
- No other files changed. Scratch `tmp/phase-bootimg1/` removed and verified absent at lane end.
