# FD17PREP1-AUDIT — FD17 image wired into flash gate (entry 17)

Verdict: **FD17PREP-READY**

Integration only. No build, no device, no QEMU, no flash execution in this
lane (`--execute` forbidden; dry-run + stub heimdall only). Scratch only
`tmp/phase-fd17prep1/` (deleted after tests, verified absent; see cleanup).
Logs: `logs/phase-fd17prep1-*.log`. PIT parse lines are filtered from all
lane logs per user instruction (boot-line / size-line / raw-token lines
removed; grep count 0 in dry-run + verify logs).

## Why (BOOTSEQ1 substitute rule)

BOOTSEQ1-AUDIT.md: "if FD17 lands before Step3, main agent re-verifies its
audit img sha/size live and confirms a known-sha table entry exists in
`scripts/flash-a71-boot.sh` before substitution; until then FD16 above is
the Step3 image." This lane performs that re-verify + entry addition, so
Step3 may substitute `out/Mu-hakios-fd17.img` for FD16. Boot priority /
Step3 prerequisite satisfied by this entry (no flash performed here).

## Image live verify (`logs/phase-fd17prep1-verify.log`)

| Field | Live | Expected (FD17HAKIOS1-AUDIT.md) |
|---|---|---|
| Path | `out/Mu-hakios-fd17.img` exists | same |
| Size | 1564672 B | 1564672 B |
| sha256 (full) | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` |

Match: yes (actual governs; no mismatch, edit proceeded). entries=17 after.

## Table edit (one line, existing format — HAKIOSPREP1 entry-16 pattern)

Live pre-edit count 16; format matches HAKIOSPREP1 description exactly
(`<basename>)<spaces to col 29>EXPECTED="<64hex>" ;;` in the
`case "$BASE" in ... esac` Gate-4 table). Added after entry 16
`Mu-hakios-orig.img`, before `esac`:

```
Mu-hakios-fd17.img)        EXPECTED="f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56" ;;
```

Diff block only (full in verify log):

```
@@ -92,6 +92,7 @@ case "$BASE" in
   Mu-hakios-orig.img)        EXPECTED="82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188" ;;
+  Mu-hakios-fd17.img)        EXPECTED="f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56" ;;
 esac
```

No other behavior changes. Counts: before 16, after 17. New script sha256:
`f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`.

## Dry-run proofs (existing PIT read-only, no capture, no execute)

Existing `tmp/phase-flash-pit.txt` used read-only via the script default
(no `capture-pit.sh` run, no `--pit` synthetic file). Stub method quoted
from HAKIOSPREP1-AUDIT.md: "Stub logs every call; flash calls must stay 0.
Never `--execute`." Stub heimdall first in PATH logs `kind=<arg1>` per call
and exits 99 on `flash` (any real flash attempt would fail loudly);
`flash_calls` counts `kind=flash` stub lines. Per lane CAPS, no `--execute`
argument was passed in any leg — the stub-heimdall leg is every dry leg
above run under that stub PATH, rc as tabled, flash_calls=0.

Evidence: `logs/phase-fd17prep1-dryrun.log` (PIT parse lines filtered).

| Leg | Image / PIT | rc | Token (verbatim, filtered log) | Stub flash |
|---|---|---:|---|---:|
| FD17 dry | `out/Mu-hakios-fd17.img` + existing PIT | 0 | `sha_gate=KNOWN MATCH expected=f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56`; `size_gate=PASS (1564672 <= 67108864)`; `heimdall flash --BOOT out/Mu-hakios-fd17.img`; `dry-run: nothing executed` | 0 |
| Flipped-sha copy | scratch copy, same basename `Mu-hakios-fd17.img`, byte 0 flipped + existing PIT | 1 | `REFUSE rc1: sha mismatch Mu-hakios-fd17.img live=3fd17a65… expected=f155fde3…` | 0 |
| Oversize copy | scratch sparse 100 MiB (104857600 B), same basename + existing PIT | 1 | `REFUSE rc1: oversize img_size=104857600 > BOOT_bytes=67108864`; `STOP — do not flash.` | 0 |
| Orig regression | `out/Mu-hakios-orig.img` + existing PIT | 0 | `sha_gate=KNOWN MATCH expected=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | 0 |

Regression spot (task 4): orig still rc0 KNOWN. No capture, no device.

## Harness

`scripts/test-fd17prep1.py` (stdlib, `nice -n 10`, <<45s): recomputes FD17
sha/size live, asserts table entries=17 + FD17 sha token + added line
verbatim in script, runs FD17 dry rc0 + flipped rc1 + oversize rc1 + orig
rc0 under stub heimdall with existing PIT (no `--execute`), filters PIT
parse lines from printed output, self-cleans `tmp/phase-fd17prep1/`.
`--seed`: scratch copy of the flash script under
`tmp/phase-fd17prep1/scripts/` (pit-parse symlinked) with the FD17
entry-sha first digit flipped -> dry-run of the copy rc1 `sha mismatch`,
harness exits 1 by design, scratch removed. Post-cleanup normal run PASS
rc0 required. Logs: `logs/phase-fd17prep1-harness.log`,
`logs/phase-fd17prep1-seed.log`,
`logs/phase-fd17prep1-harness-postcleanup.log`,
`logs/phase-fd17prep1-cleanup.log`.

## Files delivered

- `scripts/flash-a71-boot.sh` — one known-sha line added (above).
- `FD17PREP1-AUDIT.md` — this file.
- `scripts/test-fd17prep1.py` — harness.
- `logs/phase-fd17prep1-*.log` — verify + dry-run + harness + seed + cleanup logs.

No other files changed. No flash executed; Step3 substitution still needs
same-session capture-pit + user GO at flash time (BOOTSEQ1 per-step gate).
