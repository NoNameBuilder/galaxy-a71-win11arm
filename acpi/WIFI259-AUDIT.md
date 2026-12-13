# WIFI259 spec — SECA7150 emission hunt, host-side (phase-wifi-259)

Verdict token: `WIFI259-SECA7150-HUNT-NOT-EVIDENCED-0HIT`
Harness: `scripts/test-wifi259.py` (stdlib only).
Prior spec: `WIFI258-STAGE258-DEM12-FUZZ12-0VIOL` (`docs/audits/wifi/WIFI258-SPEC.md`,
mirror `acpi/WIFI258-AUDIT.md`) §2 left open whether SEC hardware emits
`SECA7150`. This lane hunts that token host-side only. Read-only scans;
no INF edit, no compiling, no device/flash/QEMU, no git. Stream-search
(stdlib `zipfile`/`tarfile`, in-memory only; no full extraction to disk).

Verdict: **NOT-EVIDENCED** — zero hits in every byte range searched below
(BL stored tar bytes, BL lz4-decompressed supplementary scan, AP entry
names, `qcwlan7150.sys` strings). No member+offset hit exists to prove
emission. Scope limits are stated in §§1–4; nothing here proves hardware
never emits the token by a non-string mechanism.

## 1. BL zip — all tar members, stored bytes (harness-pinned census)

File: `~/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
size `50958440` B. Outer zip entries x2: inner
`BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
(file_size `64655472`, compress_size `50957702`) and
`_FirmwareInfo_Samfw.com.txt` (719 B, needles x0).

Inner tar members x21, names+sizes exactly (from `scripts/test-stockzip1.py`
BL_ENTRIES, re-verified live this lane):
`abl.elf.lz4:1194380`, `xbl.elf.lz4:2752506`, `xbl_config.elf.lz4:23169`,
`tz.mbn.lz4:829007`, `hyp.mbn.lz4:235374`, `devcfg.mbn.lz4:20979`,
`aop.mbn.lz4:107425`, `bksecapp.mbn.lz4:52034`, `cmnlib.mbn.lz4:300079`,
`cmnlib64.mbn.lz4:352759`, `keymaster64.mbn.lz4:143483`,
`qupv3fw.elf.lz4:21261`, `sec.elf.lz4:3539`, `apdp.mbn.lz4:3262`,
`msadp.mbn.lz4:3262`, `storsec.mbn.lz4:9518`, `vaultkeeper.mbn.lz4:875695`,
`NON-HLOS.bin.lz4:41544433`, `dspso.bin.lz4:16088910`,
`uefi_sec.mbn.lz4:71794`, `vbmeta.img.lz4:3339`.

Searched-bytes total (sum of member sizes): `64636208` B over 21 members.
Needles per member, every member x0 (first offset -1 each):
`b'SECA7150'` x0, `b'07150'` x0, `'SECA7150'` UTF-16LE x0,
`'07150'` UTF-16LE x0. Bonus needles also x0 per member:
`b'SEC07150'`, `'SEC07150'` UTF-16LE. Totals: each needle x0 / 21 members.
Outer `_FirmwareInfo_Samfw.com.txt` (719 B) also x0 for every needle.

Supplementary (host tooling, NOT harness-pinned): all 21 members are
lz4-frame blobs (magic `04224d18`); decompressing each with host
`lz4.frame` (exploratory, in-memory) gives `116517169` B decompressed,
same needles x0 in every member (elapsed ~3.2 s). The stdlib harness
searches stored tar bytes as tasked; the lz4-inner payloads are inside
that same 21-member set and were additionally scanned host-side.

## 2. AP zip — entry-name census only (contents NOT searched)

File: `~/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
size `5853721210` B. Outer zip entries x2 (live): inner
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5`
(file_size `7367731322`) and `_FirmwareInfo_Samfw.com.txt` (719 B).
Outer-name hits (case-insensitive substring): `sec` x0/2 names,
`07150` x0/2, `seca7150` x0/2.

Inner tar names x12 are the recorded census in
`scripts/test-stockzip1.py` (AP_ENTRIES; AP tar contents were NOT
re-streamed this lane): `boot.img.lz4`, `recovery.img.lz4`, `dtbo.img.lz4`,
`userdata.img.lz4`, `persist.img.lz4`, `misc.bin.lz4`, `vbmeta.img.lz4`,
`vbmeta_samsung.img.lz4`, `metadata.img.lz4`, `super.img.lz4`, `meta-data`,
`meta-data/fota.zip`. Name hits on that recorded list: `sec` x0/12,
`07150` x0/12, `seca7150` x0/12. AP payload bytes were not searched.

## 3. qcwlan7150.sys — strings + subsystem-ID read mechanism

File: `vendor/drivers/Drivers/WLAN/qcwlan7150.sys`, size `2604808`,
sha256 `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`
(same pin as WIFI258 §1). Strings census (this lane, deterministic):
ASCII runs `[ -~]{4,}` x20446, UTF-16LE runs x613.

Needle counts (ASCII string ci-count / UTF-16LE string ci-count / raw):
`SECA7150` 0/0/0, `SEC07150` 0/0/0, `07150` 0/0/0, `7150` 0/0/0,
`SUBSYS` (uppercase raw) 0/0/0, `SUBSYS_` 0/0/0, `VEN_QCOM` 0/0/0,
`DEV_142B` 0/0/0, `fuse` 0/0/0.

Case-insensitive `subsys` ASCII strings x6, exact (offset, text):
`0x193fd0 WlanOpenSubsysInterface`;
`0x194070 fail to Send request to the subsys status 0x%x`;
`0x194128 fail to Send request to the subsys status for vermgr 0x%x`;
`0x194198 %s: get vermgr memory address from Subsys 0x%p, size %d`;
`0x194208 WlanCloseSubsysInterface`;
`0x1cdb98 requesting subsys 0x%x`.
Raw `Subsys` x3 at `0x193fd8`, `0x1941bb`, `0x194211`; raw `subsys` x3 at
`0x19408c`, `0x194144`, `0x1cdba3`. Proximity: strings within ±512 B of
any of the x6 containing `SUBSYS_`/`7150`/`07150`/`SECA7150`/`VEN_QCOM`/
`DEV_142B`/`fuse` (ci): x0.

Mechanism tokens present (ASCII string/raw): `IoGetDeviceProperty` x1 at
`0x2736ce`, `NdisMGetDeviceProperty` x1 at `0x272fe6`,
`MpReadRegistryConfiguration` x1 at `0x198bb0`, `NdisOpenConfiguration`
raw x2, `NdisReadConfiguration` raw x1, `NdisCloseConfiguration` raw x1,
`Registry` ci-strings x24, `registry key` ci-strings x1.
Mechanism/board tokens absent (x0): `ZwOpenKey`, `ZwQueryValueKey`,
`ZwEnumerateKey`, `RtlQueryRegistryValues`, `IoOpenDeviceRegistryKey`,
`WdfDeviceQueryProperty`, `HardwareID`, `CompatibleID`, `DeviceDesc`,
`\Registry`, `CurrentControlSet`, `HKEY`, `socinfo` (ci), `BoardId`,
`fuse` (ci).

Reading: the driver has generic device-property and NDIS
registry-configuration read paths, but no `SUBSYS_`/`7150`/board/fuse
token in or near its `subsys` strings; the x6 `subsys` hits are the
subsystem (SS) interface — open/close, vermgr/MSA-memory status,
subsystem-restart request — not a subsystem-ID read. The `SUBSYS_xxx`
suffix in the INF hardware IDs is supplied by the OS/ACPI parent PnP
id, a path with no string footprint in this `.sys`. Strings-only scope:
a numeric (non-string) board/socinfo register read would leave no
string trace and is neither evidenced nor excluded here.

## 4. Verdict

Emission **NOT-EVIDENCED** host-side in the exact searched scope:
BL stored `64636208` B / 21 members all-needles x0 (plus supplementary
lz4-decompressed `116517169` B / 21 members x0), AP names
outer x2 + recorded inner x12 hits x0 (AP contents not searched),
`qcwlan7150.sys` `2604808` B strings needle counts x0 with the x6
`subsys` strings being SS-interface, not subsystem-ID. The
`SECA7150` INF entries (WIFI258 §2) therefore remain what WIFI258
called them: unproven-emission, harmless-if-dead entries. No INF edit.

## 5. Harness

`scripts/test-wifi259.py`: baseline PASS rc0 re-proves §§1–4 live
(BL stream scan, AP outer names + recorded inner names, sys string
census) and reproduces the census on scratch samples built in
`tmp/phase-wifi-259/` (synthetic zip/tar members with planted needles
at known offsets, chunk-boundary needle). Internal fuzz: 12 mutations
of scratch samples must be rejected, <=2s/case. `--seed N` mutates a
scratch sample and must FAIL rc1. Scratch deleted after every run.
