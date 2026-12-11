# LZ4WEB-AUDIT — heimdall .lz4 support via web evidence (lane LZ4WEB)

## Verdict

LZ4WEB_VERDICT=UNSUPPORTED

Scope of verdict: heimdall itself (v2.2.2-era, Benjamin-Dobell upstream
and the maintained Grimler fork) does **not** support flashing
`.lz4`-compressed Samsung images directly / auto-decompressing them.
External `lz4` decompression before `heimdall flash` remains required.
Full stock AP restore via Odin on Windows is a separate route (§4).

Prior local lane: `LZ4-AUDIT.md` verdict UNKNOWN from local evidence
only (help appendix 0 hits, binary `/usr/bin/heimdall` lz4 count 0,
top-level census 100 occ / 77 lines). This lane adds web evidence;
delta in §3. `STOCKREADY3-AUDIT.md` was absent at lane start (glob: no
files); `STOCK-READY.md` line 36 at lane start read verbatim:
"Heimdall fact: no `--AP` token / AP slot; STOCKAP proven pattern is
boot-only: `heimdall flash --BOOT out/stock-boot-DXB1.img`. AP tar
itself is not heimdall-flashed. Boot in AP tar: previously pending
APVERIFY — not claimed here; now verified `boot.img.lz4` (17972985
bytes) present, plain `boot.img` absent. Whether heimdall handles
`.lz4` directly: UNKNOWN — not claimed here."

Caps: no emulation/QEMU, no builds, no heimdall device commands, no
binaries downloaded. Websearch (3 specified queries) + webfetch of
upstream repo/issue pages and one guide only. Python harness only,
`nice -n 10`. Scratch only `tmp/phase-lz4web/` (cleaned at end).
`STOCK-READY.md` NOT edited this lane (spec wording only, §5).

## 1. Query log

Full log with verbatim titles/URLs: `logs/phase-lz4web-search.log`.
Queries run verbatim via websearch, top hits:

Q1 `heimdall lz4 boot.img support` — `[Feature] Support Image Lz4 ·
Issue #1743 · tiann/KernelSU · GitHub`
(https://github.com/tiann/KernelSU/issues/1743); `Using Heimdall to
flash your phone - RichBits - Richard Barnes`
(https://richard.science/blog/2020-04-06-android-10-galaxy-s7-edge.html);
`How To Guide … Samsung Galaxy S23 | XDA Forums`
(https://xdaforums.com/t/flash-samsung-stock-firmware-custom-recovery-or-kernel-using-heimdall-macos-linux-samsung-galaxy-s23.4682100);
`Heimdall does not accept boot.img and boot.tar files as firmware
packages. · Issue #528 · Benjamin-Dobell/Heimdall · GitHub`
(https://github.com/Benjamin-Dobell/Heimdall/issues/528);
`Samsung S10 exynos - flash system.img issue -Heimdall advice | XDA
Forums`
(https://xdaforums.com/t/samsung-s10-exynos-flash-system-img-issue-heimdall-advice.4661015);
`GitHub - Benjamin-Dobell/Heimdall …`
(https://github.com/Benjamin-Dobell/Heimdall).

Q2 `heimdall flash lz4 compressed image Samsung` — same S10 XDA
thread; `Flashing stock rom for Samsung devices with Heimdall | XDA
Forums` (https://xdaforums.com/t/flashing-stock-rom-for-samsung-devices-with-heimdall.4288637);
S24 and S23 XDA guides (URLs in search log);
`How to flash Samsung devices using a Linux machine · GitHub`
(https://gist.github.com/wendimust/0fb7c71cf6da0bb44a018f7eba356c83);
`Flash Samsung factory image packages on Linux · GitHub`
(https://gist.github.com/Linux4/243e4aab83867e2b3f4322c2a0eb5a3e);
`GitHub - aljosasavic/heimdall-apple-silicon …`
(https://github.com/aljosasavic/heimdall-apple-silicon) — its README
script "extracts the tarballs and `lz4`-decompresses every partition
image" before issuing `heimdall flash`.

Q3 `upstream heimdall README/help lz4 github Benjamin-Dobell/Heimdall`
— `GitHub - Benjamin-Dobell/Heimdall …`
(https://github.com/Benjamin-Dobell/Heimdall);
`Heimdall/Linux/README at master` and
`Heimdall/README.md at master` (URLs in search log);
`GitHub - lz4/lz4: Extremely Fast Compression algorithm · GitHub`
(https://github.com/lz4/lz4 — the lz4 library itself, not heimdall);
`Benjamin Dobell / Heimdall · GitLab`
(https://gitlab.com/BenjaminDobell/Heimdall).

Webfetches: Benjamin-Dobell repo
(https://github.com/Benjamin-Dobell/Heimdall), Grimler fork
(https://git.sr.ht/~grimler/Heimdall), KernelSU #1743, Benjamin-Dobell
issue search `lz4` (3 results: #502, #481, #377), Benjamin-Dobell #502,
richard.science guide. One fetch failed and is recorded as failure,
not evidence: `https://git.sr.ht/~grimler/Heimdall/tree/v2.2.2`
(HTTP 418).

## 2. Evidence quotes + URLs

### 2.1 Decisive upstream maintainer statement (Benjamin-Dobell #502)

Source: https://github.com/Benjamin-Dobell/Heimdall/issues/502
("Question: Flash from compressed file", opened Dec 3, 2021 by ivanjx:
"I have flash files with lz4 compression but i want to be able to flash
it without needing to extract it fully.")

Henrik Grimler (Grimler91, maintainer of the v2.x fork line), Dec 14,
2021, verbatim:

> You can't send the compressed file to the device, but it could be automatically extracted on-the-fly by heimdall

Reading: present-tense "can't send the compressed file" = not
supported then; "could be automatically extracted" = hypothetical
future feature, not a shipped capability. The asker closed the issue
as completed after saying he would try reading the lz4 header himself
("i will try to just read it from the lz4 header and if it does not
exist i will just throw an error") — no upstream merge is recorded on
the fetched issue page. Grimler91's follow-up on the same issue notes
Samsung's lz4 frames: header uncompressed size present only with
specific flags ("lz4 needs to be invoked with `--content-size`", and
`-B6` "to get an archive identical to Samsung's") — i.e. even the
hypothetical on-the-fly path had header-size obstacles.

Issue search `lz4` on the upstream repo (fetched
https://github.com/Benjamin-Dobell/Heimdall/issues?q=is%3Aissue+lz4)
returns only 3 results (#502 above, #481 "new devices not supported",
#377 a Windows libusb build issue) — no shipped `.lz4` flash feature
issue/PR is recorded there.

### 2.2 Maintained fork identity + no liblz4 dependency (v2.2.2)

Source: https://git.sr.ht/~grimler/Heimdall

- The fork carries the `v2.2.2` ref (log entry: commit `d9554e7f` —
  "v2.2.2", Henrik Grimler) — this is the maintained line behind the
  local `/usr/bin/heimdall` v2.2.2 (`HEIMHELP-AUDIT.md` §1).
- README dependency line (Ubuntu), verbatim: "on ubuntu: `cmake g++`
  `pkg-config libusb-1.0.0-dev qt6-base-dev and zlib1g-dev`". Alpine
  line lists `libusb-dev` likewise. There is no liblz4 dependency
  listed: no liblz4 linkage in the v2.2.2-era build docs, consistent
  with the local binary byte count 0 (`LZ4-AUDIT.md` §2).

Distinction — library vs image format: `zlib` (gzip) serves the
Heimdall Firmware Package container (upstream Linux README: files
"archived in a single TAR file then the TAR archive will be compressed
via gzip compression",
https://github.com/Benjamin-Dobell/Heimdall/blob/master/Linux/README),
not Samsung `.lz4` partition images. A gzip package container is not
`.lz4` image support.

### 2.3 Upstream README/help silence (Benjamin-Dobell)

Source: https://github.com/Benjamin-Dobell/Heimdall — README describes
the tool only as flashing "firmware (aka ROMs) onto Samsung mobile
devices" over USB via Loke / "Odin 3 protocol", USB handled by
"libusb". No `.lz4`, decompression, or compressed-image mention. This
matches the local v2.2.2 help census (0 hits) from `LZ4-AUDIT.md`.

### 2.4 Direct statement: heimdall takes boot.img without lz4

Source: https://github.com/tiann/KernelSU/issues/1743 (KernelSU issue,
fetched; tiann is KernelSU owner, not a heimdall maintainer — weaker
authority, corroborating only):

> As far as i know, odin and heimdall both support boot.img without lz4.

Same issue, rsuntk (Contributor): "Unpack the lz4 archive and patch
it. Also, if you use ODIN to flash your phone, then repack it to
tarball file (without compress it to lz4 again) and it should work."

### 2.5 Every worked workflow decompresses externally first

Source: https://richard.science/blog/2020-04-06-android-10-galaxy-s7-edge.html
(fetched): "Install lz4 (you will need this later to uncompress
files)", then `lz4 -dm *.lz4`, "The important ones end in .img and
.bin. These are what we're going to flash", then
`heimdall flash --BOOT boot.img …`.

Same pattern in search snippets across Q1/Q2 (URLs in search log):
XDA S23/S24 guides step "Now decompress all the partition files using
`lz4 -dm *.lz4`" before `heimdall detect` / `heimdall flash --BOOT
boot.img`; XDA stock-rom thread conclusion "The .img, .bin files must
be decompressed first, not a great deal just had to 'lz4 -d' those"
(https://xdaforums.com/t/flashing-stock-rom-for-samsung-devices-with-heimdall.4288637);
XDA S10 thread: "Heimdall requires img and bin files. The
system.img.lz4 must be decompressed prior to mapping in
Heimdall-frontend"
(https://xdaforums.com/t/samsung-s10-exynos-flash-system-img-issue-heimdall-advice.4661015);
Magisk A3 gist: `lz4 -d boot.img.lz4` before flashing the patched
`.img`. No fetched/searched workflow flashes a `.lz4` file directly
with `heimdall flash`.

## 3. Verdict reasoning + delta vs local UNKNOWN

| Hypothesis | Web evidence | Present? |
|---|---|---|
| SUPPORTED (heimdall auto-decompresses `.lz4`) | Shipped feature in upstream/fork docs, release, or a workflow flashing `.lz4` directly | No: maintainer calls on-the-fly extraction hypothetical ("could be"), guides unanimously decompress externally first |
| UNSUPPORTED (direct `.lz4` not supported) | Maintainer: "You can't send the compressed file to the device"; no liblz4 in v2.2.2 build deps; decompress-first required in all workflows | Yes: §2.1 + §2.2 + §2.5 |

Verdict: **UNSUPPORTED** for direct `.lz4` flashing by heimdall
itself (canonical token at top). Scope limits: this does not claim
Odin's internal handling of `.lz4` members inside AP `.tar.md5`
packages (§4), nor that external decompression always suffices for
every partition (the S10 thread's system.img AVB-footer caveat is
partition-specific; boot.img guides decompress + flash plain
`boot.img` routinely).

Delta vs local UNKNOWN (`LZ4-AUDIT.md`): local evidence (help 0,
binary 0) could not distinguish absent-feature from
absent-documentation. The web record adds a positive maintainer
statement that the compressed file cannot be sent as-is and that
auto-extraction was only a possibility, plus v2.2.2-era dependency
evidence (no liblz4) and unanimous decompress-first workflows.
UNKNOWN → UNSUPPORTED. Local facts unchanged: `boot.img.lz4` 17972985
bytes present in AP tar, plain `boot.img` absent.

## 4. Distinctions (liblz4 vs image format vs Odin packaging)

- **liblz4 library usage:** no evidence heimdall links/uses liblz4 in
  v2.2.2-era code (fork README deps: libusb + zlib; local binary lz4
  byte count 0). The `lz4/lz4` repo in Q3 results is the compression
  library project itself, unrelated to heimdall.
- **Image-format handling:** `heimdall flash --<partition> <filename>`
  sends the given file's bytes to the partition. Maintainer #502:
  compressed bytes cannot be sent as the partition content; any
  on-the-fly decompression would be new heimdall code, proposed in
  2021, not evidenced as shipped by v2.2.2.
- **Odin-only `.tar.md5` / `.lz4` packaging:** Samsung AP packages
  store members as `.lz4` inside `.tar.md5` for Odin's AP slot.
  Heimdall has no AP slot (repo record, `STOCKAP-AUDIT.md` §3) and
  every heimdall workflow unpacks the tar and decompresses members
  externally first, flashing plain `.img`/`.bin`. Odin-on-Windows
  full-package restore remains the route that consumes the AP tar as
  packaged (§5); this audit makes no claim about Odin's internal
  decompression mechanics beyond the quoted issue lines in §2.4.

## 5. Implication for STOCK-READY line (spec only, not edited)

`STOCK-READY.md` was NOT edited in this lane (STOCKREADY3 sibling may
be editing it). Spec wording for whoever edits that line: replace the
closing sentence "Whether heimdall handles `.lz4` directly: UNKNOWN —
not claimed here." with wording to this effect (keep the verified
`boot.img.lz4` 17972985 bytes / plain-absent facts unchanged):

"Heimdall does not handle `.lz4` directly (LZ4WEB-AUDIT: maintainer —
"You can't send the compressed file to the device"; no liblz4 in
v2.2.2): decompress `boot.img.lz4` externally first, then boot-only
`heimdall flash --BOOT <decompressed boot.img>`, or full Odin-on-
Windows AP restore."

## 6. Harness

`scripts/test-lz4web.py` (stdlib only, local reads only):

- Default: asserts audit tokens (canonical verdict token exactly
  once, upstream URLs https://github.com/Benjamin-Dobell/Heimdall/issues/502
  and https://git.sr.ht/~grimler/Heimdall, exact maintainer quote
  fragments, `lz4 -dm *.lz4`, `boot.img.lz4`, `17972985`), internal
  flipped-verdict seed check.
- `--seed`: copies this audit to `tmp/phase-lz4web/`, flips the
  verdict token's value to the SUPPORTED word in the copy, validates
  the copy → FAIL rc1 expected; scratch copy removed.
- `<path>`: validates an audit copy instead of the production audit.

Results: `logs/phase-lz4web-harness.log`,
`logs/phase-lz4web-seed.log`, `logs/phase-lz4web-postclean.log`.

## 7. Deliverables / cleanup

- `LZ4WEB-AUDIT.md` — this file.
- `scripts/test-lz4web.py` — harness above.
- `logs/phase-lz4web-search.log`, `logs/phase-lz4web-harness.log`,
  `logs/phase-lz4web-seed.log`, `logs/phase-lz4web-postclean.log`.
- Scratch `tmp/phase-lz4web/` deleted at lane end, verified absent
  (postclean log).
