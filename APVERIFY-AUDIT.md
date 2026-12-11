# APVERIFY-AUDIT — user-supplied stock AP+BL zip verify (lane APVERIFY)

## Verdict

BL+AP pair complete on disk. BL sha256 matches STOCKAP token. AP sha256
recorded here once (audit-only, see tradeoff). Plain `boot.img`: NO.
`boot.img.lz4`: YES, first tar entry, 17972985 bytes.

AP_SHA256_AUDIT_ONLY=e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00
BL_SHA256=a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50
FIRMWAREINFO_SHA256=80daa81f48e8928827f804a34156f9d7cf2df2d7dc6160748d3b4296c674146f
BOOT_IMG_LZ4=boot.img.lz4:17972985
BOOT_IMG_PLAIN=ABSENT

Host-only, python stdlib only, `nice -n 10`. No emulation, no builds,
no full extraction: zip central directory + 719B FirmwareInfo member +
AP tar header streaming only (member data skipped in-stream, never
written to disk). Scratch only `tmp/phase-apverify/` (cleaned at end).
Probe log: `logs/phase-apverify-probe.log`.

## 1. Exact byte sizes (stat)

| Zip | Path | Size bytes |
|---|---|---:|
| AP | `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` | 5853721210 |
| BL | `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | 50958440 |

## 2. Zip members (central directory) + FirmwareInfo

AP zip members (name / file_size / compress_size):

| Member | file_size | compress_size |
|---|---:|---:|
| `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5` | 7367731322 | 5853720324 |
| `_FirmwareInfo_Samfw.com.txt` | 719 | 276 |

BL zip members (name / file_size / compress_size):

| Member | file_size | compress_size |
|---|---:|---:|
| `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` | 64655472 | 50957702 |
| `_FirmwareInfo_Samfw.com.txt` | 719 | 276 |

`_FirmwareInfo_Samfw.com.txt`: 719 bytes in both zips, byte-identical
(AP == BL). sha256:
`80daa81f48e8928827f804a34156f9d7cf2df2d7dc6160748d3b4296c674146f` (both zips).

Decoded text verbatim (719 bytes, CRLF line endings):

```text
=================================================
=================================================

https://samfw.com ~~ Samsung Firmware Download
https://mifirm.net ~~ Xiaomi Firmware Download 

=================================================
=================================================

This firmware is official from Samsung Cloud Server. 
Uploaded and sharing in Samfw.com. 
Of course, we recommend you are using official Samsung tool like Samsung Smart Switch or Samsung Kies. 
Samfw.com will not responsible for any damage caused by using the files on this website

USE AT YOUR OWN RISK

=================================================
=================================================
```

## 3. AP tar peek (headers only, ≤25 entries)

Zip AP tar member opened as a stream (`zipfile.open` -> `tarfile.open(mode="r|*")`).
Iteration stopped at end of tar (12 entries, under the 25 cap; no plain
`boot.img` encountered, so the boot.img+5 stop never triggered). Member
data was skipped in-stream by tarfile iteration only; no member contents
were extracted to disk.

| # | Tar entry name | Size bytes |
|---:|---|---:|
| 1 | `boot.img.lz4` | 17972985 |
| 2 | `recovery.img.lz4` | 31707720 |
| 3 | `dtbo.img.lz4` | 870998 |
| 4 | `userdata.img.lz4` | 1568179110 |
| 5 | `persist.img.lz4` | 1651 |
| 6 | `misc.bin.lz4` | 2530 |
| 7 | `vbmeta.img.lz4` | 3339 |
| 8 | `vbmeta_samsung.img.lz4` | 2588 |
| 9 | `metadata.img.lz4` | 1287 |
| 10 | `super.img.lz4` | 4963065115 |
| 11 | `meta-data` | 0 |
| 12 | `meta-data/fota.zip` | 785908564 |

Answer: plain `boot.img` present? **NO** (`BOOT_IMG_PLAIN=ABSENT`).
`boot.img.lz4` present? **YES, entry 1, 17972985 bytes**
(`BOOT_IMG_LZ4=boot.img.lz4:17972985`). Note the recorded size is the
.lz4 member size inside the tar; no decompressed boot size is claimed.

## 4. SHA256 (streaming, chunked hashlib)

- BL zip sha256: `a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50` — MATCHES STOCKAP-AUDIT token
  `a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50`.
- AP zip sha256: `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00` — computed ONCE in this lane
  (streaming, `nice -n 10`), recorded in this audit ONLY.

Tradeoff, explicit: the harness must NOT re-hash AP (5.5GB). It asserts
this audit token (`AP_SHA256_AUDIT_ONLY=...`) plus live AP size/member
metadata and the live AP tar first entry instead. Tradeoff: harness
PASS alone does not prove the AP bytes are unchanged since this audit;
an AP changed while keeping size/members/first-entry would still pass
until a future lane recomputes the full hash. BL (48MB) IS re-hashed
live by the harness on every run.

## 5. Pattern verdict vs STOCKAP inference

STOCKAP-AUDIT.md inference / repo-recorded exact name:

```
AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
```

Actual AP zip filename on disk:

```
AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip
```

Tokens match except one extra token: `_meta_OS13` sits between
`MULTI_CERT` and `.tar.md5` in both the zip name and its inner tar
member name. Recorded fact only; no meaning is invented for
`_meta_OS13` here. The second field still repeats the PDA
(`A715FXXSBDXB1`); per STOCKAP §2 the CSC token remains underivable
from the BL filename, and it is not relabelled a proven CSC token here.

Inner members follow the same pattern (`...tar.md5` inside `.zip`,
plus `_FirmwareInfo_Samfw.com.txt`) as the BL zip.

## 6. Stock-restore readiness verdict

- BL+AP pair complete on disk? YES: both zips present at exact sizes
  above; BL sha matches; AP sha recorded (§4); zip members as listed.
- `boot.img` inside AP tar? Plain `boot.img`: NO. `boot.img.lz4`: YES
  (entry 1, 17972985 bytes, §3).
- Heimdall path per STOCKAP §3 is boot-only
  (`heimdall flash --BOOT out/stock-boot-DXB1.img`, after extracting
  boot.img from the AP tar). That extraction + lz4 decompress step is
  NOT done in this lane (no-extraction cap) and is not claimed ready;
  it remains a future step. No Odin slot steps are invented here.
- CP/CSC tokens: out of scope in this lane, not verified here (only the
  supplied AP+BL pair was verified). No claim is made that a CP/CSC
  package is present on disk.

## Deliverables and cleanup

- `APVERIFY-AUDIT.md` — this file.
- `scripts/test-apverify.py` — stdlib harness: exact sizes, exact
  member lists, live BL sha256, FirmwareInfo sha + AP==BL identity,
  AP tar first-entry token (`boot.img.lz4:17972985`), audit tokens
  (AP sha audit-only, plain-boot absent). Never re-hashes AP (§4).
- `logs/phase-apverify-probe.log`, `logs/phase-apverify-harness.log`,
  `logs/phase-apverify-seed.log`, `logs/phase-apverify-postclean.log`.
- Seed: tmp copy of harness with BL sha prefix flipped
  (`a6d6...` -> `b6d6...`) must FAIL rc1 (see seed log).
- Scratch `tmp/phase-apverify/` cleaned at end, verified absent;
  harness re-run post-cleanup must PASS (see postclean log).
