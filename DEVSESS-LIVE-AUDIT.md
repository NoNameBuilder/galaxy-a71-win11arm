# DEVSESS-LIVE — live read-only device session

## Verdict
- Verdict: NOT-IN-DOWNLOAD
- PIT gate remains STOP. No `heimdall print-pit` run (detect rc!=0), no PIT capture, no flashing, no reboot, no writes to device.
- Next user action: VolDown+Power into Download mode, then rerun this read-only session.
- PUSH337 redirect note: abandoned before any commit/push in this run; HEAD unchanged `a6111b0fb07f061d2d81dec4e81dd174581eebd3`.

## Step table (verbatim rc + output heads)

| Step | Command | rc | Output (verbatim head) |
|---|---|---|---|
| 1 | `adb devices` | 0 | `List of devices attached` then empty list (no devices) |
| 1b | `adb shell getprop ro.product.device` | not run | condition false: no device in android/recovery listed |
| 2 | `heimdall detect` | 1 | `ERROR: Failed to detect compatible download-mode device.` |
| 3 | `heimdall print-pit` | not run | skipped: detect rc!=0, phone NOT in Download mode |
| 3b | `python3 scripts/pit-parse.py <dump>` | not run | skipped: no new dump captured this session |
| gate | PIT-GO-SIZE vs bisect img 1517568B / boot12 1564672B | not evaluated | no BOOT parsed_int / BOOT_bytes this session; gate remains STOP |

Exact log excerpts (`logs/phase-devsesslive-adb.log`, `logs/phase-devsesslive-heimdall-detect.log`):

```text
$ adb devices
List of devices attached

rc=0
```

```text
$ heimdall detect
ERROR: Failed to detect compatible download-mode device.
rc=1
```

## Tools present (live check)
- `scripts/capture-pit.sh`: present (3528 B, executable)
- `scripts/flash-a71-boot.sh`: present (5216 B, executable)
- `scripts/pit-parse.py`: present (6666 B)

Tools ready for a future Download-mode session; neither capture nor flash script was run this session. No flash regardless (user go-ahead still required).

## PIT file state after
- `tmp/phase-flash-pit.txt`: unchanged stale junk, NOT overwritten this session.
- Size: 389 B
- sha256: `5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`
- Head: `Heimdall v2.2.2` ... `ERROR: Protocol initialisation failed!`

## Caps
Read-only device ops only (`adb devices`, `heimdall detect`); no flashing, no reboot commands, no device writes, no builds, no emulation/QEMU. Harness python3 stdlib only, `nice -n 10`, ≤60 s/run. Scratch only `tmp/phase-devsesslive/`, cleaned and verified absent; post-cleanup rerun PASS.
