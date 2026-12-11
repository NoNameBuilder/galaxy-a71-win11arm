# FLASHREADY audit — host flash-tool readiness for FD2 bisect (lane FLASHREADY)

Host-only verify, NO `heimdall detect`, NO flash, no device ops, no
git ops. Scratch only `tmp/phase-flashready/` (deleted at end, see
Cleanup). Phone state is user-controlled; the main agent flashes
later per the spec block below. Sources read: `BISECTREADY-AUDIT.md`,
`BISECT-PROTOCOL.md`, `FD10-REPORT.md`, `scripts/test-bisectready.py`
(header tokens reused read-only), `TEST-GUIDE.md` (buttons note via
`BISECT-PROTOCOL.md`).

## 1. heimdall version (live)

| Check | Observed |
|---|---|
| Binary | `/usr/bin/heimdall` present, executable |
| `heimdall version` rc | 0 |
| `heimdall version` output | `v2.2.2` |

Binary present and answering; NOT a missing-binary NEGATIVE.
Log: `logs/phase-flashready-inventory.log`.

## 2. Bisect image re-verify (live)

| Artifact | Path | Size | sha256 |
|---|---|---|---|
| Boot image (bisect, FD2) | `out/Mu-a71-boot-bisect.img` | 1517568 B | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |

Whole-file sha + size == `BISECTREADY-AUDIT.md` (1517568 B,
`c4ff708b...c5c82`). Header sanity (tokens from
`scripts/test-bisectready.py`, read-only reuse):

| Check | Expected | Observed |
|---|---|---|
| Header | `ANDROID!`, v1, header_size 1648, page_size 2048 | match |
| Addrs | kernel `0x10008000`, ramdisk `0x11000000`, tags `0x10000100` | match |
| second / recovery_dtbo / os_version | 0 / 0 / 0 | match |
| kernel_size | 1513087 = gzip 1125037 + DTB 388050 | 1513087 |
| gzip | mtime 0, decompresses to EOF, consumed 1125037 B | match |
| DTB after gzip | magic `d00dfeed`, trailing 388050 B | match |
| File layout | header page + kernel pages + ramdisk page = 1517568 B | match |

## 3. Exact flash commands spec (main agent only — NOT run here)

From project root `/home/signalss/galaxy-a71-win11arm`, USB data
cable (not charge-only) directly into the computer, battery >= 50%,
SM-A715F only, bootloader already unlocked (`BISECT-PROTOCOL.md`
Safety). Every flash overwrites BOOT; stock AP restore file absent
locally — see protocol Safety warning before starting.

Download-Mode entry (buttons):

1. Power off: hold **Volume Down + Power for 10 seconds** until it
   turns off / force-reboots.
2. Buttons fallback (from powered-off): hold **Volume Down + Power**
   per the `TEST-GUIDE.md` Step 1 note. Continue only on the blue
   Download Mode screen showing model **SM-A715F**; if you land
   somewhere else (fastboot/black screen/other), stop and report.
   (Proven FD10 alternative, `FD10-REPORT.md`: boot into recovery,
   connect USB, `adb reboot download`.)
3. USB connected, from project root — detect is a main-agent step
   at flash time (this lane ran NO detect):

```bash
heimdall detect
```

Continue only on a positive detect; stop if no device detected.

4. Flash (exact `BISECT-PROTOCOL.md` / `FD10-REPORT.md` pattern,
   bisect file, from project root):

```bash
heimdall flash --BOOT out/Mu-a71-boot-bisect.img
```

Expected success (FD10 proven pattern, `FD10-REPORT.md` lines 42–44;
note `logs/phase-flash10.log` named there is absent locally —
`ls` rc2 in inventory log — so tokens are sourced from the report
text, not a local log file):

- rc = 0
- output contains `BOOT upload successful`
- device rebooting after (`BISECT-PROTOCOL.md` Stage 1 step 5)

Failure / stop tokens (protocol stop conditions — stop, photograph,
report exact host output, do not retry blindly, do not improvise):

- rc != 0, or no `BOOT upload successful` in output
- `heimdall detect` shows no device (main-agent step 3 above)
- sha256/size mismatch vs section 2 table (verify before flash)
- Download Mode screen does not show SM-A715F
- battery under 50%

## 4. USB / device note

This lane ran NO `heimdall detect` and NO flash: phone state is
user-controlled and was not probed. The main agent will run
`heimdall detect` at flash time (spec step 3) and continue only on
a positive detect in Samsung Download Mode (SM-A715F screen).

## Harness / seed

`scripts/test-flashready.py` (stdlib, `heimdall version` subprocess
rc0 + non-empty-output asserts, img sha/size asserts, header sanity
tokens above): PASS rc0, 19/19 (`logs/phase-flashready-test.log`).

Seed `--seed` (header_version byte flip at offset 40 in
`tmp/phase-flashready/seed/` copy): FAIL rc1 expected — sha +
header_version asserts fail, production untouched
(`logs/phase-flashready-test-seed.log`).

## Verdict

**FLASH-READY (host-side).** heimdall `v2.2.2` rc0 present;
`out/Mu-a71-boot-bisect.img` sha/size/header/gzip/DTB layout match
`BISECTREADY-AUDIT.md`; exact main-agent flash spec above (buttons
Download-Mode entry, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`
from project root, `BOOT upload successful` + rc0 success tokens)
recorded. No device/USB claim made here — detect is main-agent
at flash time. Nothing flashed in this lane.

## Cleanup / logs

- `tmp/phase-flashready/` deleted, verified absent. Post-cleanup
  harness PASS rc0 (`logs/phase-flashready-test-postclean.log`,
  `logs/phase-flashready-test-final.log` after final seed-clean).
- Logs: `logs/phase-flashready-inventory.log`,
  `logs/phase-flashready-test.log`,
  `logs/phase-flashready-test-seed.log`,
  `logs/phase-flashready-test-postclean.log`,
  `logs/phase-flashready-test-final.log`,
  `logs/phase-flashready-cleanup.log`.
- Deliverables: this audit, `scripts/test-flashready.py`,
  `logs/phase-flashready-*.log`. Target image not rebuilt/modified.
