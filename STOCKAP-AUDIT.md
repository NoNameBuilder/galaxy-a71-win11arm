# STOCKAP-AUDIT — stock AP tarball expected-filename derivation spec (lane STOCKAP)

## Verdict

BL zip present locally, sha matches prior audits. AP tarball absent locally.
AP filename below is inference from BL filename for shared tokens, plus a
separately repo-recorded exact name. CSC token is NOT derivable from BL
filename. Host-only. No downloads. No web. No URLs recorded here.
Scratch only `tmp/phase-stockap/` (cleaned at end).

Prior negative search stands: `STOCKHUNT-AUDIT.md` scanned 868180 files,
no AP_DXB1 container, no stock DXB1 boot.img; loose `boot-stock-a715f.img`
disqualified there (Android 16 / 2026-11 / Magisk ramdisk), not a substitute.

## 1. Local evidence: recorded BL zip (live this lane)

Recorded path:

```
/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
```

- Exists: yes. `ls -la` + `sha256sum` in `logs/phase-stockap-bl-ls.log`.
- Size: 50958440 bytes. Mode 644.
- sha256: `a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50`
  Same value as `STOCKHUNT-AUDIT.md` and `RECOVERYALT-AUDIT.md`.

Outer zip contents, verbatim names only (python zipfile, read-only;
`logs/phase-stockap-bl-zip.log`):

```
BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5 (64655472 bytes uncompressed)
_FirmwareInfo_Samfw.com.txt (719 bytes uncompressed)
```

Nested `.tar.md5` not listed member-by-member in this lane, per scope.
`testzip` returned None (zip CRCs ok).

Repo-recorded AP path `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`: absent at audit time (same negative as STOCKHUNT Downloads check).

## 2. Build-code tokens FROM THE BL FILENAME ONLY

Verbatim BL filename fields (split on `_`):

| Field | Verbatim token | Reading |
|---|---|---|
| prefix | `BL` | package-type prefix, observed |
| field 2 | `A715FXXSBDXB1` | PDA/build code (`TEST-GUIDE.md` calls `A715FXXSBDXB1` the PDA) |
| field 3 | `A715FXXSBDXB1` | second field, identical to field 2 in this BL name; role not established from BL filename alone |
| field 4 | `MQB77793475` | changelist (label inferred from convention; token verbatim, role not proven by filename alone) |
| field 5 | `REV00` | revision token verbatim |
| suffix | `user_low_ship_MULTI_CERT` | build/cert suffix verbatim |
| outer | `.tar.md5.zip` | inner `.tar.md5` in outer `.zip`, observed |

Plainly: the CSC token is NOT derivable from the BL filename.
No CSC/region code (e.g. an OJM/EUX-class token) appears in the BL name
above. Field 3 repeating the PDA does not prove a CSC value, and no CSC
value is claimed here from BL evidence.

### AP pattern — INFERENCE, every token marked

Inferred from BL-only shared convention (prefix swapped `BL` to `AP`):

```
AP_<PDA>_<CSC?>_<changelist>_REV00_user_low_ship_MULTI_CERT.tar.md5
```

- `AP_` — INFERRED prefix, not in BL filename.
- `<PDA>` — INFERRED reuse of BL field 2, `A715FXXSBDXB1`.
- `<CSC?>` — INFERRED placeholder, UNKNOWN. CSC token NOT derivable from BL filename (see above). Not filled from BL evidence.
- `<changelist>` — INFERRED reuse of BL field 4, `MQB77793475` (label inferred, token verbatim in BL).
- `REV00` — INFERRED reuse of BL field 5.
- `user_low_ship_MULTI_CERT` — INFERRED reuse of BL suffix.
- `.tar.md5` — shared suffix observed on BL inner member; applied to AP by inference.
- Outer `.zip` — INFERRED wrapping, by BL outer-zip symmetry. The repo-recorded name in §3 carries `.zip`.

### Repo-recorded exact AP name (separate evidence, not BL-derived)

`STOCKHUNT-AUDIT.md`, `TEST-GUIDE.md` recovery section, and
`RECOVERYALT-AUDIT.md` all record this exact name:

```
AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
```

Note: its second field repeats the PDA verbatim in repo records. That is
recorded fact about the name string, not a BL derivation, and the semantic
role of that second field is not established locally. Do not relabel it a
proven CSC token from this evidence.

## 3. Flash order / restore path from repo records only

Evidence (`logs/phase-stockap-grep.log`):

- Current `TEST-GUIDE.md` recovery wording (troubleshooting, reboot-loop
  row): recovery is Samsung Download Mode + Odin with the exact-variant
  stock firmware (same model, region/CSC and binary-revision family; a
  mismatched package may refuse to flash). It adds: exact AP tarball must
  be downloaded first, is not present on this host yet, the phone may not
  boot Android after a `--BOOT` flash until it arrives, and
  recovery/Download Mode remain reachable meanwhile.
- `TEST-GUIDE.md` §3 search words: search model `A715F` and PDA
  `A715FXXSBDXB1`; place the exactly named AP file in `~/Downloads/`;
  CSC/OJM-only or BL-only files cannot restore the boot partition.
- No repo line enumerates an Odin slot order as a sequence. The only
  root-`.md` co-line with all of BL/AP/CP/CSC is `STOCKHUNT-AUDIT.md`
  describing a different device's (SM-S931B) zip members in order:
  `BL/AP/CP/HOME_CSC/CSC`. Zip member order is not proven Odin slot
  order, and it is not an A715F instruction. No ordered slot sequence is
  claimed as repo-proven here.
- Heimdall: no `--AP` token in any root `.md` (grep: 0 lines). Heimdall
  has no AP slot in this repo's proven pattern. Proven pattern is
  boot-only, after extracting `boot.img` from the AP tar:
  `heimdall flash --BOOT out/stock-boot-DXB1.img`
  (`STOCKHUNT-AUDIT.md`, `RECOVERYALT-AUDIT.md`). The AP tarball itself
  is not heimdall-flashed under this spec.
- Stock restore via Odin on Windows, words only (no URL): in Odin on a
  Windows host, load each package file into the slot matching its own
  filename prefix (BL file to BL slot, AP file to AP slot, CP file to CP
  slot, CSC/HOME_CSC file to CSC slot), exact-variant files only, then
  use Odin's flash control. Prefix-to-slot is the naming convention;
  no temporal slot order is asserted. This is distinct from the
  boot-only heimdall `--BOOT` spec above.

## 4. Does validate.py check AP? No.

`scripts/validate.py` grep for `AP_`, `A715FXXSBDXB1`, `DXB1`,
`MQB77793475`, `MULTI_CERT`, `stock` (and case-sensitive `AP`): 0 hits
each (`logs/phase-stockap-grep.log`). Its checks are `config-exists`,
`partition-sizes`, `iso-present`, `drivers-present`, `image-size`,
`gpt-header-sig`, `gpt-header-crc`, `gpt-entries-crc`, `gpt-entries`,
doc presence. It makes no AP/stock filename, size, or hash check.
Expectation of none confirms.

## 5. User checklist spec

1. Search for this exact filename, character for character:
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
   Search strings if the exact name is not listed: model `A715F`, PDA
   `A715FXXSBDXB1` (words only, no URL in this audit).
2. Expected inner member by BL outer-zip symmetry (inference): inner
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   inside the `.zip`. Inside that tar, `boot.img.lz4`/`boot.img` and
   `recovery.img` are the needed members (prior audits; not locally
   proven for an AP not yet on host).
3. Reject: BL-only files, CSC/OJM-only files, any different PDA build,
   region, or revision token. Only this AP file can supply stock boot.
4. Size: UNKNOWN locally. No AP size is recorded on this host, and no
   size is invented here. Do not judge the AP by the BL zip size
   (50958440 bytes is the BL zip only). Record the actual size and
   sha256 when the file arrives.
5. Place it at
   `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`,
   then say "AP here". Next steps then follow §3: unzip, extract and
   decompress boot, verify header/sha, then heimdall `--BOOT` spec, or
   full exact-variant Odin restore on a Windows host.

## Deliverables and cleanup

- `STOCKAP-AUDIT.md` — this file.
- `scripts/test-stockap.py` — stdlib harness: BL filename token asserts
  against live fs/zip listing (sha, size, outer members verbatim, token
  parse). If BL absent, asserts audit tokens + absence verdict instead.
  AP present/absent at recorded path both handled (parse if present).
  `<filename>` mode token-validates one name. Seed: flipped build-code
  token in a synthetic name must FAIL (see seed log).
- `logs/phase-stockap-bl-ls.log`, `logs/phase-stockap-bl-zip.log`,
  `logs/phase-stockap-grep.log`, `logs/phase-stockap-harness.log`,
  `logs/phase-stockap-seed.log`, `logs/phase-stockap-postclean.log`.
- Scratch `tmp/phase-stockap/` cleaned at end; harness re-run
  post-cleanup must PASS (see postclean log).
