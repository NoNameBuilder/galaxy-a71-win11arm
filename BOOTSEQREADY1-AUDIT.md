# BOOTSEQREADY1-AUDIT — exact Step0→Step1→Step2 runbook for next device session

Caps honored: LIGHT (`nice -n 10`), NO device commands at all (no adb /
heimdall execution — presence checks only: `command -v`, `--version`),
NO flash, NO PIT capture, NO builds, NO QEMU. Python stdlib harness only.
Scratch only `tmp/phase-bootseqready1/` (seed copy; removed, verified
absent). Evidence: `logs/phase-bootseqready1-*.log`. Sources:
`BOOTSEQ1-AUDIT.md` (steps/gates/branch matrix), `BOOTCHK1-AUDIT.md`
(DEVICE-NOT-IN-DOWNLOAD evidence; PIT 389 B sha `5288ab75…b45b`;
pit-parse rc2; FD17 READY-PENDING), `PHOTO-INTAKE.md` current state.

BOOTSEQREADY-VERDICT=READY
CAPTURE-PIT-SHA=51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270
PIT-PARSE-SHA=b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930
FLASH-SCRIPT-SHA=bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3
VALIDATOR-SHA=5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb
PIT-FILE-SHA=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8
PIT-FILE-SIZE=23324
PIT-PARSE-RC=0
PIT-PARSE-TOKEN=parsed_int=16384
VALIDATOR-RC=1
VALIDATOR-TOKEN=INTAKE-INCOMPLETE
ORIG-IMG-SIZE=1488896
ADB-PATH=/usr/bin/adb
HEIMDALL-PATH=/usr/bin/heimdall
FD17HAKIOS1-STATUS=IMG-PRESENT-AUDIT-ABSENT

VERDICT: **READY** — every task/BOOTCHK1 pin below MATCHES live, runbook
gates ordered (harness index checks). One stale snapshot pin named:
BOOTSEQ1's flash-script snapshot (`bbbe0cf7…`) differs from live
(`bbe231ae…`); live matches the current task pin, and the flash script's
own internal gates (PIT parse, size, known-sha) re-verify at flash time.
Stale snapshot is not a readiness gap; it is recorded so nobody trusts
the old snapshot sha.

## Token table (live recomputed this lane, read-only)

| Item | Live actual | Pin checked vs | Result |
|---|---|---|---|
| `scripts/capture-pit.sh` sha256 | `51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270` | BOOTCHK1 + BOOTSEQ1 `51c38c40…0270` | MATCH |
| `scripts/pit-parse.py` sha256 | `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` | BOOTCHK1 + BOOTSEQ1 `b09d0adb…a930` | MATCH |
| `scripts/flash-a71-boot.sh` sha256 | `bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3` | current task pin `bbe231ae…` MATCH; BOOTSEQ1 snapshot `bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637` differs (superseded snapshot, named above) | MATCH (current pin) |
| `scripts/validate-photo-intake.py` sha256 | `5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb` | BOOTSEQ1 `5ed9f29e…9305bb` | MATCH |
| `tmp/phase-flash-pit.txt` | 23324 B, sha256 `c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8` | BOOTCHK1 expected 389 B `5288ab75…b45b` — CHANGED mid-lane 17:38:59 (concurrent main-agent same-session capture replaced the junk; actual governs per task) | MATCH (actual) |
| pit-parse on current PIT file | rc0 `BOOT raw_token=16384 parsed_int=16384` (BOOT_bytes 67108864) | BOOTCHK1 rc2 on junk — superseded by live same-session dump | MATCH (actual; PIT-GO proven live) |
| Validator on real `PHOTO-INTAKE.md` | rc1 `INTAKE-INCOMPLETE` | expected rc1 pre-boot (BOOTSEQ1) | MATCH — no anomaly |
| `out/Mu-hakios-orig.img` | 1488896 B (stat size only this lane; no re-hash — BOOTIMG1 lane owns hashing) | BOOTCHK1/BOOTSEQ1 size 1488896 | MATCH (size) |
| `out/Mu-a71-boot-bisect.img` | 1517568 B (stat size only) | BOOTSEQ1 Step2 size 1517568 | MATCH (size) |
| adb / heimdall presence | `/usr/bin/adb` (1.0.41), `/usr/bin/heimdall` (v2.2.2), `--version` rc0 each, host-only — no device execution this lane | presence only | MATCH |
| FD17HAKIOS1 | img landed mid-lane: `out/Mu-hakios-fd17.img` 1564672 B present (stat only), `FD17HAKIOS1-AUDIT.md` absent → `IMG-PRESENT-AUDIT-ABSENT` | BOOTCHK1/BOOTSEQ1 `READY-PENDING` at their audit times | CHANGED mid-lane (actual governs; Step 3 gate re-verifies live — Step0–2 unaffected) |

Device state carried from BOOTCHK1 (not re-probed this lane, per caps):
`DEVICE-NOT-IN-DOWNLOAD` — user must put phone in Download Mode before
Step 0 (exact action in Step 0 gate). BOOT gate fact: same-session PIT
dump governs every flash; web hint 67108864 B is NOT a dump.

## Runbook — exact commands, next device session (main agent executes)

Global rules: run from repo root `/home/signalss/galaxy-a71-win11arm/`.
Never flash on a cropped photo. Never reflash the same image hoping for
a different result. Never flash `out/Mu-a71-boot9.img`. Battery < 50% →
STOP. Any STOP below → no flash that step; photo + report host output
verbatim.

### Step 0 — detect + same-session PIT GO gate (no flash this step)

Gate precondition (user action first): if the phone shows a frozen
screen, photograph the whole screen FIRST (top-to-bottom, in focus)
before pressing any button. Power off if hung: hold VolDn+Power 10 s.
Then, from off, hold VolDn+Power until the blue SM-A715F Download Mode
screen shows with USB connected. Continue ONLY on that blue screen.

```bash
nice -n 10 heimdall detect
# expect rc0 / device detected. rc1 "Failed to detect compatible
# download-mode device" -> STOP: phone not in Download Mode.
adb --version        # host sanity only, expect rc0
heimdall version     # host sanity only, expect rc0
bash scripts/capture-pit.sh --img out/Mu-hakios-orig.img
# expect rc0 and token: PIT-GO BOOT_bytes=<parsed_int*4096> img=1488896
# always writes a FRESH capture (overwrites whatever dump is present).
# rc2 PIT-STOP (parser) / rc3 PIT-STOP-TOO-SMALL or img missing /
# rc4 PIT-STOP-HEIMDALL -> STOP, NO FLASH. Report output verbatim.
nice -n 10 python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
# expect rc0: "BOOT raw_token=<tok> parsed_int=<value>"
# rc2 BOOT-SIZE-NOT-FOUND -> STOP, NO FLASH (same-session PIT not GO).
```

Step 0 gate: `heimdall detect` rc0 AND capture output `PIT-GO` AND
pit-parse rc0 on the fresh dump — all three, same session, immediately
before Step 1 dry-run. Missing any one → STOP.

### Step 1 — orig control flash (dry-review first, then execute)

Gate precondition: Step 0 gate passed for `out/Mu-hakios-orig.img`
(fresh PIT-GO this session, img 1488896 ≤ BOOT_bytes), battery ≥ 50%.

```bash
bash scripts/flash-a71-boot.sh out/Mu-hakios-orig.img
# dry-run review, expect rc0:
#   sha_gate=KNOWN MATCH expected=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188
#   size_gate=PASS (1488896 <= <BOOT_bytes>)
#   "heimdall flash --BOOT out/Mu-hakios-orig.img"
#   "dry-run: nothing executed"
# rc!=0 / sha or size gate refuse / PIT parse != GO -> STOP, NO FLASH.
# >>> USER GO-AHEAD REQUIRED HERE (each flash) <<<
PITGO=1 bash scripts/flash-a71-boot.sh out/Mu-hakios-orig.img --execute
# expect rc0 / "BOOT upload successful".
# rc!=0 or no "BOOT upload successful" -> STOP, photo duty, report
# exact host output. Do not retry blindly. Do not reflash same img.
```

Then photo intake (below) for this boot. Branch (BOOTSEQ1 matrix):
PASS past DXE (class B) → Step 2. SAME-HANG (class A) → STOP, delta
identified in 1 flash (outside-stack suspicion; caveat in BOOTSEQ1).
DIFFERENT (class C) → STOP + report verbatim by exact last line.

### Step 2 — FD2 bisect flash (branch condition: Step 1 class B only)

Gate precondition: Step 1 outcome class B (passes DxeCore:
`DxeMain: MemoryBaseAddress=0x...` present, boot past DxeCore init) per
the Step 1 photo intake. If Step 1 was A or C → STOP, never reach here.
Between steps: VolDn+Power 10 s to power off, re-enter Download Mode,
then repeat Step 0 detect + fresh capture for the new image (fresh
same-session dump immediately before this step's dry-run):

```bash
nice -n 10 heimdall detect
# expect rc0; else STOP (same class as Step 0 rc1 stop).
bash scripts/capture-pit.sh --img out/Mu-a71-boot-bisect.img
# expect rc0 and token: PIT-GO BOOT_bytes=<parsed_int*4096> img=1517568
# any rc!=0 / PIT-STOP* token -> STOP, NO FLASH.
nice -n 10 python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
# expect rc0 "BOOT raw_token=<tok> parsed_int=<value>"; rc2 -> STOP.
bash scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img
# dry-run review, expect rc0:
#   sha_gate=KNOWN MATCH expected=c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
#   size_gate=PASS (1517568 <= <BOOT_bytes>)
#   "dry-run: nothing executed"
# rc!=0 / gate refuse -> STOP, NO FLASH.
# >>> USER GO-AHEAD REQUIRED HERE <<<
PITGO=1 bash scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img --execute
# expect rc0 / "BOOT upload successful"; else STOP + photo + report.
```

Then photo intake for this boot. Branch: PASS (B) → Step 3 per
BOOTSEQ1 (FD17HAKIOS1 if READY at that gate, else FD16
`out/Mu-a71-boot16-fd16.img`; not part of this runbook). SAME-HANG (A)
→ FD2-era delta identified, STOP, 2 flashes. DIFFERENT (C) → STOP +
report verbatim (NF5).

### Photo intake — ONE per flashed boot (after Step 1 and Step 2)

As soon as the boot freezes (or reaches UI): photograph the full
screen, top-to-bottom in focus, no crop (bottom lines matter most),
before pressing any button. Fill a COPY of `PHOTO-INTAKE.md` from that
one photo + host outputs: §1 flash record (img + sha-prefix, BOOT size
from pit-parse, heimdall rc / `BOOT upload successful` yes/no, img ≤
BOOT checked yes), §2 verbatim lines (`Exact last line:`, ASSERT line
or `none`, `MemoryBaseAddress=` line, `Exception at`, DXE Heap line
verbatim or `none`), photo ref + `Photo taken whole top to bottom:
yes` (bottom cut off → re-take whole screen before classifying; do not
flash next step on a cropped photo), tick exactly one §3 class
(A same-hang / B pass / C different). Validator target on the filled
copy: rc0 `INTAKE-COMPLETE`. The real blank `PHOTO-INTAKE.md` stays
rc1 `INTAKE-INCOMPLETE` until a boot fills a copy — verified current
state, not a failure.

Recovery between steps (quoted, BISECT-PROTOCOL Stage 1): hold
**Volume Down + Power for 10 seconds** until it turns off /
force-reboots. After `BOOT upload successful` the phone reboots itself;
run no reboot command.

## Harness

`scripts/test-bootseqready1.py` (stdlib only, `nice -n 10` subprocess
wrapping, host-only: never runs adb/heimdall — `shutil.which` presence
only): asserts audit tokens vs live script shas (4 scripts), PIT
size+sha, pit-parse rc2/token on current PIT, validator rc1 +
`INTAKE-INCOMPLETE` on real `PHOTO-INTAKE.md`, orig img stat size only
(no re-hash), adb/heimdall paths, FD17 status token vs live computed
state (img/audit presence),
and runbook gate order via `index()` comparisons (Step 0 detect <
`PIT-GO`; per Step 1/Step 2 slice: `PIT-GO` < env-gated execute-env
token < flash execute flag). `--seed` flips the capture-pit sha token
in a scratch copy under `tmp/phase-bootseqready1/` → FAIL rc1, scratch
removed. Post-cleanup PASS rerun rc0 required. Logs:
`logs/phase-bootseqready1-*.log`.

## Files delivered

- `BOOTSEQREADY1-AUDIT.md` (this file, incl. runbook)
- `scripts/test-bootseqready1.py`
- `logs/phase-bootseqready1-*.log`
- No other files changed (no device ops, no flash/PIT capture, no builds).
