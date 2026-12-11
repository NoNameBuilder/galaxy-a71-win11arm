# SAFETY1-AUDIT — static audit of device/flash commands vs stated prohibitions (REPORT ONLY)

Lane SAFETY1. Static text audit only: no emulation, no builds, no heimdall/fastboot/dd execution. No source files edited by this lane; wording proposals below are proposals only.

## Method

- Files read in full (line numbers below are 1-based, as read at audit time): `TEST-GUIDE.md`, `PHONE-READY.md` (49 lines), `BISECT-PROTOCOL.md`, `STOCK-READY.md`, `PHOTO-INTAKE.md`.
- Census regex (python, `nice -n 10`): a line is censused iff it matches `heimdall|fastboot|flash|Odin` (case-insensitive substring) OR standalone `\bdd\b`. This counts `flashed/flashing/flash-gated` via `flash`, and `dd`ed/dd`ing/hand-`dd`/slice-`dd` via the word-boundary `dd` (backtick/hyphen are boundaries). Lines matching only via the `tmp/phase-flash-pit.txt` filename are censused and typed PIT-PARSE-MENTION.
- Census total: 173 lines — TEST-GUIDE.md: 74 token lines; PHONE-READY.md: 11 token lines; BISECT-PROTOCOL.md: 73 token lines; STOCK-READY.md: 5 token lines; PHOTO-INTAKE.md: 10 token lines.
- Verdict totals: SAFE-CONSISTENT: 155; AMBIGUOUS: 18; CONTRADICTION: 0.
- SAFE-CONSISTENT = line matches the stated prohibitions (BOOT partition only via `heimdall flash --BOOT <img>` with the size gate where a flash step prescribes it, no whole-image `dd`, `pe`-slice-only deploy, `.lz4` never sent to heimdall, `fastboot boot` temp-boot only, prohibition/negated/historical/descriptive mentions).
- AMBIGUOUS = executable flash instruction whose own step/stage block lacks the explicit "img size ≤ BOOT size else STOP" gate BEFORE the command (gate exists elsewhere in the same file/protocol, or is mitigated, but is not stated before that command in its block). Each AMBIGUOUS block is specified in §Ambiguities with ±2-line surroundings and a wording proposal.
- CONTRADICTION = line instructs something a quoted prohibition forbids. None found (see §Contradictions).
- Verbatim column: source line with leading indent stripped; internal `|` escaped as `\|` for markdown only.

## Prohibitions (verbatim anchors used for verdicts)

1. TEST-GUIDE.md:33,36-37 — "**Step 1 writes nothing. Do not flash anything.**"; "Never run `fastboot flash`, and never flash the whole-disk images mentioned in Step 2 to the phone."
2. TEST-GUIDE.md:151-153 — "the whole-disk builder image must **never** be `fastboot flash`ed over the phone"; "Whole-image `dd` of `out/a71-winpe.img` to any device block is **prohibited**"
3. TEST-GUIDE.md:154-156 — "only the exact `pe` partition slice (§5B in `WINPEDEPLOY-AUDIT.md`, step 5 below) may be `dd`ed" (pe-only deploy spec).
4. TEST-GUIDE.md:251-252,278-279 — "`dd` the `pe` **slice only** (never the whole image"; "Whole-image `dd` and `fastboot flash out/a71-winpe.img` remain prohibited."
5. TEST-GUIDE.md:509 and TEST-GUIDE.md:639 — "Gate: image size must be ≤ BOOT size else STOP — do not flash."
6. BISECT-PROTOCOL.md:208-212 (Stage 1 step 4, before the Stage 1 flash) — "img size must be ≤ BOOT size else STOP — do not flash."
7. PHONE-READY.md:37 — "img size must be ≤ BOOT size else STOP — do not flash." (STOP rule; placed at step 5, after the step-3 command list — see Ambiguity A-8.)
8. STOCK-READY.md:36 — "Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct"; "decompress `boot.img.lz4` externally first for the boot-only pattern above, or full stock AP restore via Odin on Windows consuming the AP tar as packaged"; "no `--AP` token / AP slot; STOCKAP proven pattern is boot-only: `heimdall flash --BOOT out/stock-boot-DXB1.img`"
9. TEST-GUIDE.md:434-438 / BISECT-PROTOCOL.md:158-159 — "do not reflash boot10/boot11 just to recreate Stage 0"; "Do not run `heimdall flash --BOOT out/Mu-a71-boot10.img` or `heimdall flash --BOOT out/Mu-a71-boot11.img` to reproduce the frozen screen for the photo."
10. BISECT-PROTOCOL.md:61-62 — "Every flash below is `heimdall flash --BOOT ...`: it overwrites the phone's BOOT partition." (BOOT-only pattern + overwrite warning.)

## Extra censuses (required checks)

- **`--BOOT` spelling variants: none.** Every `--boot`-family token in the 5 files is the exact uppercase `--BOOT` (21 lines carry `--BOOT`: TEST-GUIDE.md:352,353,356,436,437,450,462,470,478; PHONE-READY.md:31,46; BISECT-PROTOCOL.md:62,69,216,280,327,392,442,531; STOCK-READY.md:11,36). No lowercase or mixed-case variants (`--boot`/`--Boot`) found. The only other `--` partition-family token is the **negated** `--AP` at STOCK-READY.md:36 ("no `--AP` token / AP slot") — i.e. stated as absent, not used.
- **Partition names other than BOOT in flash commands: none in heimdall commands.** All 15 lines containing `heimdall flash` use `--BOOT` exactly: TEST-GUIDE.md:436,437 (negated),462,470,478; PHONE-READY.md:31; BISECT-PROTOCOL.md:62 (descriptive),216,280,327,392,442,531 (descriptive); STOCK-READY.md:10,36. Verbatim other-partition tokens in flash commands: **none**. Separately, the 3 `fastboot flash` mentions (TEST-GUIDE.md:36,151,279) carry **no partition name** and are all negated/prohibited.
- **Odin slot names (not heimdall partition flags, listed for completeness):** STOCK-READY.md:38 verbatim — "BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control." This is the Odin full-restore route of STOCK-READY.md:36 ("full stock AP restore via Odin on Windows consuming the AP tar as packaged"), not a heimdall `--PARTITION` command; verdict SAFE-CONSISTENT as an Odin-route statement.
- **`dd` with `if=`/`of=`: exactly 2 executable lines, neither whole-disk.** TEST-GUIDE.md:256 `dd if=out/a71-winpe.img of=<host_pe_slice> bs=512 skip=1638434 count=1638332` (host-side slice extract, bounded by skip/count, destination is a host file placeholder — SAFE-CONSISTENT); TEST-GUIDE.md:265 `dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332` (device destination is the `pe` partition only, bounded by count=1638332 — SAFE-CONSISTENT per prohibition 3/4). **No `dd` writes a whole carrier image to a device block**: no line matches whole-disk `dd if=<img> of=/dev/...` without skip/count bounds. The single shorthand `dd ... bs=512 skip=34 count=1638400` (TEST-GUIDE.md:284, ESP contingency) gives no `if=`/`of=` at all — AMBIGUOUS A-11 below.
- **`.lz4` sent to heimdall: none.** No `heimdall flash --BOOT <...>.lz4` command exists in the 5 files. STOCK-READY.md:36 states the opposite rule (prohibition 8). The `.lz4` names at STOCK-READY.md:36-37 are census/absence statements ("plain `boot.img` absent"), not commands.
- **PHOTO-INTAKE.md verification:** 10 token lines, **executable device/flash commands: 0**. It contains only form fields ("heimdall rc", "img size ≤ BOOT size checked ... if no, STOP, do not flash" at :11-12), tick-box class gates (:31), and flash-gated next-step records (:46-48). No `heimdall flash`, no `fastboot`, no `dd`, no Odin command. As expected: no commands.

## Census table (all token lines)

### TEST-GUIDE.md

| Line | Verbatim (indent stripped) | Command type | Verdict |
|---|---|---|---|
| TEST-GUIDE.md:11 | A71 yet (boot10 was later device-flashed and hangs at the DxeCore | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:28 | Samsung's Knox e-fuse is blown permanently — re-locking or flashing | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:33 | 2. **Step 1 writes nothing. Do not flash anything.** `fastboot boot` | FASTBOOT-BOOT-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:36 | next reboot. Never run `fastboot flash`, and never flash the | PROHIBITION-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:53 | - **`fastboot` and `adb` from Android platform-tools.** Install source: | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:57 | `android-tools-fastboot` / `android-tools-adb` provides the same | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:59 | from inside the folder. Check with `fastboot --version` and | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:76 | 1. Power the phone off. Enter fastboot mode: hold **Volume Down + | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:77 | Power** until the fastboot screen appears. (If instead the blue | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:78 | Download Mode screen appears, that is Samsung's own flashing mode — | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:80 | bootloader the fastboot screen is the one `fastboot boot` needs.) | FASTBOOT-BOOT-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:84 | fastboot devices | FASTBOOT-DEVICES-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:88 | `fastboot`. If nothing appears, see the troubleshooting table — | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:93 | fastboot boot out/Mu-a71-boot.img | FASTBOOT-BOOT-CMD (temp, writes nothing) | SAFE-CONSISTENT |
| TEST-GUIDE.md:112 | disk, so the phone returns to stock Android. From fastboot, | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:113 | `fastboot reboot` works; from a hung UEFI screen, use the recovery | FASTBOOT-REBOOT-CMD | SAFE-CONSISTENT |
| TEST-GUIDE.md:118 | normally (or re-enter fastboot/Download Mode as needed). A failed temp | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:122 | accepts this custom boot image via `fastboot boot` on your unit | FASTBOOT-BOOT-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:125 | result to report back — not something to fix by flashing. | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:128 | `out/Mu-a71-boot9.img` was flashed with heimdall on an SM-A715F, | HISTORICAL-FLASH-MENTION (FD9, past event) | SAFE-CONSISTENT |
| TEST-GUIDE.md:134 | not repeatedly flash the same FD9 image. | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:148 | > DEVICE**. Note the correction to common advice: a `fastbootd` | TOKEN-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:151 | > builder image must **never** be `fastboot flash`ed over the phone; | PROHIBITION (never fastboot-flash whole-disk) | SAFE-CONSISTENT |
| TEST-GUIDE.md:153 | > `pe` partition. Whole-image `dd` of `out/a71-winpe.img` to any | PROHIBITION (whole-image dd) | SAFE-CONSISTENT |
| TEST-GUIDE.md:156 | > (§5B in `WINPEDEPLOY-AUDIT.md`, step 5 below) may be `dd`ed. | DD-PE-ONLY-SPEC | SAFE-CONSISTENT |
| TEST-GUIDE.md:187 | (guide Method-2 layout). It is a carrier/proof — you do not flash | PROHIBITION-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:188 | it whole; in step 5 you push the tree contents (or `dd` the `pe` | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:203 | rewrite primary+backup GPT on `quit`, never hand-`dd` GPT | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:227 | mkfs.fat -F32 -s1 /dev/block/sda<N+1>   # push method only; skip for slice-dd (step 5) | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:251 | Equivalent alternative — `dd` the `pe` **slice only** (never the | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:256 | dd if=out/a71-winpe.img of=<host_pe_slice> bs=512 skip=1638434 count=1638332 | DD-HOST-SLICE-EXTRACT-CMD (skip/count bound) | SAFE-CONSISTENT |
| TEST-GUIDE.md:261 | with `pe` **not** mounted for the `dd`: | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:265 | dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332 | DD-DEVICE-PE-SLICE-CMD (of=pe partition only) | SAFE-CONSISTENT |
| TEST-GUIDE.md:278 | `skip=1638434 count=1638332` above). Whole-image `dd` and | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:279 | `fastboot flash out/a71-winpe.img` remain prohibited. | PROHIBITION (fastboot flash winpe img) | SAFE-CONSISTENT |
| TEST-GUIDE.md:284 | (`dd ... bs=512 skip=34 count=1638400`), `pe [U0e-1638331, U0e]` | DD-ESP-SHORTHAND (no if=/of= given) | AMBIGUOUS |
| TEST-GUIDE.md:288 | 6. Reboot into UEFI again (`fastboot boot out/Mu-a71-boot.img`) and | FASTBOOT-BOOT-CMD (temp) | SAFE-CONSISTENT |
| TEST-GUIDE.md:351 | \| `fastboot devices` shows nothing \| Wrong cable (charge-only), missing platform-tools on PATH, or phone not actually in fastboot mode \| Use a known data cable in a rear USB port; re-check `fastboot --version`; re-enter fastboot (Volume Down + Power from off); on Windows install Google's USB drivers from the same platform-tools page above \| | FASTBOOT-DEVICES-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:352 | \| Hang at DXE Heap memory-region message (early UEFI console, no UEFI UI) \| Known FD9 issue: `Mu-a71-boot9.img` device-tested 2026 on SM-A715F hangs at DXE Heap; memmap patch stack suspected, fix in progress \| Do **not** repeatedly flash the same FD9 image. Force-reboot (Volume Down + Power held 10–20 s), then recover via Samsung Download Mode + exact-variant stock boot reflash (exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable) (see reboot-loop row below). FD8 `Mu-a71-boot.img` is host-verified, not device-tested \| | TABLE-PROHIBITION+RECOVERY-WARNING | SAFE-CONSISTENT |
| TEST-GUIDE.md:353 | \| DxeCore assert / Length hang (after DXE Heap line, no UEFI UI) \| Known FD10 result: `out/Mu-a71-boot10.img` passes memory init, then hangs at a DxeCore Length ASSERT; exact screen text **unproven** (paraphrase only). Two binary-proven candidates, neither reachable on modelled inputs (`acpi/GCD-AUDIT.md` NEGATIVE, `acpi/ASSERTSCAN-AUDIT.md`): `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` or `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` (FD10 line; pristine 2518) \| **Photograph the screen first** — see "ASSERT photo step" in the 2026-12 update below; the photo decides which candidate it is. Hold **Volume Down + Power ~10 s** until the phone powers off / force-reboots. Do **not** repeatedly flash the same image. Then recover via Samsung Download Mode + exact-variant stock boot reflash (exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable) (see reboot-loop row below) \| | TABLE-PROHIBITION+RECOVERY-WARNING | SAFE-CONSISTENT |
| TEST-GUIDE.md:354 | \| Phone hangs at the Samsung logo / black screen after `fastboot boot` \| Wrong-variant DTB, or a firmware (XBL) version mismatch — this build is based on stock firmware `DXB1` (`BL_A715FXXSBDXB1...`, see `README.md` Phase 3) \| Abort with Volume Down + Power held 10–20 s. Confirm the model really is SM-A715F (not SM-A716*). Do not retry flashing anything — report back (below) with your exact stock firmware/build \| | FASTBOOT-BOOT-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:356 | \| Reboot loop / phone will not boot Android \| A Step 2 partition change went wrong, or a temp boot left the bootloader waiting \| Force-reboot (Volume Down + Power). If Android still will not boot, recovery is Samsung Download Mode + Odin with the **exact-variant stock firmware** (same model, region/CSC and binary-revision family — a mismatched package may refuse to flash) (exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable). Example stock BL package on this host (example only, not a download link): `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` \| | TABLE-ODIN-RECOVERY (exact-variant gate) | SAFE-CONSISTENT |
| TEST-GUIDE.md:357 | \| `fastboot boot` errors immediately (e.g. "Failed to boot") \| Bootloader locked, or AVB/vbmeta rejects the custom image \| Confirm the bootloader is unlocked and the screen shows fastboot mode. AVB acceptance is unproven (`BOOTIMG-AUDIT.md`) — report the exact error text back \| | FASTBOOT-BOOT-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:367 | not a summary), including `fastboot devices` output and any error | FASTBOOT-DEVICES-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:385 | whole-image `dd` prohibited, ESP slice not deployed anywhere — | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:398 | Full flash+photo bisect order: BISECT-PROTOCOL.md (Stages | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:430 | Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo. | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:434 | do not reflash boot10/boot11 just to recreate Stage 0 | PROHIBITION-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:436 | `heimdall flash --BOOT out/Mu-a71-boot10.img` or | NEGATED-HEIMDALL-FLASH-CMD (do not run) | SAFE-CONSISTENT |
| TEST-GUIDE.md:437 | `heimdall flash --BOOT out/Mu-a71-boot11.img` to reproduce the frozen | NEGATED-HEIMDALL-FLASH-CMD (cont.) | SAFE-CONSISTENT |
| TEST-GUIDE.md:445 | heimdall detect | HEIMDALL-DETECT-CMD | SAFE-CONSISTENT |
| TEST-GUIDE.md:448 | Continue only on a positive `heimdall detect` (stop if it does not | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:450 | every `--BOOT` flash overwrites the phone's BOOT partition, the | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:453 | bisect flash (recovery partition untouched, Download Mode remains | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:458 | root, flash the bisect image, then photograph and classify the | FLASH-MENTION | AMBIGUOUS |
| TEST-GUIDE.md:462 | heimdall flash --BOOT out/Mu-a71-boot-bisect.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| TEST-GUIDE.md:465 | 2. **Stage 1.5 — pristine control only on class (A).** Flash the | FLASH-STEP-HEADING | AMBIGUOUS |
| TEST-GUIDE.md:470 | heimdall flash --BOOT out/Mu-a71-boot-pristine.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| TEST-GUIDE.md:473 | 3. **Stage 2 — boot12 only on class (B).** Flash boot12 **only if | FLASH-STEP-HEADING | AMBIGUOUS |
| TEST-GUIDE.md:478 | heimdall flash --BOOT out/Mu-a71-boot12.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| TEST-GUIDE.md:482 | (gate: flash boot11 **only if FD2 passes DxeCore**) — boot12 is | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:485 | flash either as a fix or for a Stage 0 photo. | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:489 | table. Stop and report after each stage before flashing the next | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:503 | heimdall detect | HEIMDALL-DETECT-CMD | SAFE-CONSISTENT |
| TEST-GUIDE.md:504 | heimdall print-pit > tmp/phase-flash-pit.txt | HEIMDALL-PRINT-PIT-CMD (read-only) | SAFE-CONSISTENT |
| TEST-GUIDE.md:505 | python3 scripts/pit-parse.py tmp/phase-flash-pit.txt | PIT-PARSE-MENTION (flash only in filename) | SAFE-CONSISTENT |
| TEST-GUIDE.md:509 | Gate: image size must be ≤ BOOT size else STOP — do not flash. | SIZE-GATE-STATEMENT | SAFE-CONSISTENT |
| TEST-GUIDE.md:569 | step 5); pushing/`dd`ing the builder `pe` slice needs no copy. | DD-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:603 | \| `out/Mu-a71-boot10.img` (FD10) \| 1533952 B, sha256 `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` — device-flashed; hangs at the DxeCore Length ASSERT above (`FD10-REPORT.md`) \| | HISTORICAL-FLASH-MENTION (device-flashed) | SAFE-CONSISTENT |
| TEST-GUIDE.md:605 | \| `out/Mu-a71-boot12.img` (FD11 canonical repack) \| 1564672 B, sha256 `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`; FD `out/SILICIUM_UEFI-windows11.fd` 3145728 B, sha256 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` — canonical repack, **NOT a hang-fix**, flash gated on FD2 bisect (`BOOT12PACK-AUDIT.md`) \| | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:632 | \| `out/Mu-a71-boot-r09rev.img` \| pending-build \| pending-build (no sha claimed) \| pending-build (no FD claimed) \| B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT a fix); pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash-gated-on-B1-photo-sequence only \| | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:633 | \| `out/a71-winpe.img` \| 1677721600 B \| `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7` \| carrier (ESP+pe slices), not a boot pack \| WinPE carrier — never flashed whole \| | PROHIBITION-MENTION (never flashed whole) | SAFE-CONSISTENT |
| TEST-GUIDE.md:637 | — fit not claimed. Same-session print-pit at flash time decides. | FLASH-MENTION | SAFE-CONSISTENT |
| TEST-GUIDE.md:639 | Gate: image size must be ≤ BOOT size else STOP — do not flash (`BISECT-PROTOCOL.md` Stage 1 pit-parse compare). | SIZE-GATE-STATEMENT | SAFE-CONSISTENT |
### PHONE-READY.md

| Line | Verbatim (indent stripped) | Command type | Verdict |
|---|---|---|---|
| PHONE-READY.md:14 | - Rule: do not reflash boot10/boot11 just to recreate Stage 0. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| PHONE-READY.md:28 | - `heimdall detect` | HEIMDALL-DETECT-CMD (agent list) | SAFE-CONSISTENT |
| PHONE-READY.md:29 | - `heimdall print-pit > tmp/phase-flash-pit.txt` | HEIMDALL-PRINT-PIT-CMD (read-only) | SAFE-CONSISTENT |
| PHONE-READY.md:30 | - `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` | PIT-PARSE-MENTION (flash only in filename) | SAFE-CONSISTENT |
| PHONE-READY.md:31 | - `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| PHONE-READY.md:32 | 4. **Phone boots itself after flash.** As soon as it freezes, | FLASH-STEP-HEADING | SAFE-CONSISTENT |
| PHONE-READY.md:35 | Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo. | FLASH-MENTION | SAFE-CONSISTENT |
| PHONE-READY.md:37 | - img size must be ≤ BOOT size else STOP — do not flash. | SIZE-GATE-STATEMENT (STOP rule) | SAFE-CONSISTENT |
| PHONE-READY.md:38 | - Any heimdall error / non-zero / no `BOOT upload successful`: | TOKEN-MENTION | SAFE-CONSISTENT |
| PHONE-READY.md:40 | - No positive `heimdall detect`: stop. Do not retry blindly. | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| PHONE-READY.md:46 | boot Android after a `--BOOT` flash. Recovery and Download Mode | FLASH-MENTION | SAFE-CONSISTENT |
### BISECT-PROTOCOL.md

| Line | Verbatim (indent stripped) | Command type | Verdict |
|---|---|---|---|
| BISECT-PROTOCOL.md:4 | file flashes nothing by itself. One flash at a time, photograph after | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:5 | each flash, classify the outcome letter, then stop and report before | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:7 | boot11 only if FD2 passes DxeCore). Photo/flash steps consolidated | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:8 | from `TEST-GUIDE.md` GUIDE2 §1–§3 and the flash pattern in | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:13 | ## Artifacts (verify before any flash — stop on mismatch) | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:21 | \| 2-C — boot12 context (Stage 2 boot12 per ASSETS2 catalog; **not a fix**; context only — Stage 2 flash asset in this protocol remains boot11 above) \| `out/Mu-a71-boot12.img` \| 1564672 B \| `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` \| | TABLE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:23 | \| 2-B1a — r08rev B1-split R08-only (only after memmaprev (B1) pass photo; **asset only, not a fix**; flash gated on B1 photo only, first single-revert) \| `out/Mu-a71-boot-r08rev.img` \| 1564672 B \| `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` \| | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:24 | \| 2-B1b — r11rev B1-split R11-only (only on B1 photo sequence after r08rev split; **asset only, not a fix**; flash gated on B1 photo sequence only, sequence-gated after r08rev/V-R09only, not immediate next flash) \| `out/Mu-a71-boot-r11rev.img` \| 1564672 B \| `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` \| | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:25 | \| 2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after r11rev split; **asset only, not a fix**; pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash gated on B1 photo sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated after r11rev, not immediate next flash) \| `out/Mu-a71-boot-r09rev.img` \| pending-build \| pending-build (no sha claimed) \| | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:26 | \| 0 — current FD10 (context only, do not reflash for Stage 0) \| `out/Mu-a71-boot10.img` \| 1533952 B \| `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` \| | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:37 | omitted, steps 206–208). Asset only, not a fix; flash gated on FD2 | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:45 | canon 43 — FB DEBUG gone. Branch asset only, not a fix; flash gated | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:51 | FLASH-READY for the bisect image; `BOOT11-AUDIT.md` FLASH-GATE: | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:52 | boot11 artifact ready only, do not flash as a fix). If anything | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:53 | differs, stop and report — do not flash. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:60 | Check `adb --version` and `heimdall version` answer first. | HEIMDALL-VERSION-CHECK | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:61 | - **BOOT overwrite risk — stock AP is absent.** Every flash below is | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:62 | `heimdall flash --BOOT ...`: it overwrites the phone's BOOT | HEIMDALL-FLASH-BOOT-PATTERN-MENTION (descriptive, Safety) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:68 | Android after a bisect flash. The recovery partition is not | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:69 | touched by a `--BOOT` flash and Download Mode entry remains | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:74 | - **Pristine control flash (Stage 1.5) overwrites BOOT same as others; recovery path unchanged** (recovery partition untouched, Download Mode entry unchanged). | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:76 | sha256 mismatch; `heimdall detect` shows no device; flash command | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:78 | screen does not show SM-A715F; battery under 50%. Never flash the | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:80 | flash `out/Mu-a71-boot9.img` in this protocol (known DXE Heap | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:83 | ### Readback note — heimdall cannot verify BOOT content | HEIMDALL-READBACK-MENTION (cannot verify BOOT) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:85 | heimdall cannot read BOOT content: its action list | HEIMDALL-READBACK-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:86 | (`close-pc-screen, detect, download-pit, flash, help, info, print-pit, version`) | HEIMDALL-ACTION-LIST-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:90 | §2 rank 1 `fastboot fetch` UNPROVEN, §3 compare spec); a successful flash | FASTBOOT-FETCH-UNPROVEN-MENTION (readback, not flash) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:143 | assert screen from the boot10 flash. | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:159 | reflash boot10/boot11 just to recreate Stage 0. | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:165 | (`FDMEMMAP-AUDIT.md` FD2 row, `BISECTREADY-AUDIT.md`). One flash | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:180 | somewhere else (fastboot/black screen/other), stop and report. | TOKEN-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:184 | heimdall detect | HEIMDALL-DETECT-CMD | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:189 | the flash:** capture the read-only PIT dump and record the BOOT | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:191 | (`heimdall print-pit > tmp/phase-flash-pit.txt`; same-session | HEIMDALL-PRINT-PIT-MENTION (read-only) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:197 | python3 scripts/pit-parse.py tmp/phase-flash-pit.txt | PIT-PARSE-MENTION (flash only in filename) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:202 | Local binary confirmed (`HEIMBIN-AUDIT.md`): `/usr/bin/heimdall` v2.2.2 contains `--- Entry #%d ---`, `Partition Block Count: %d` before `Partition Name: %s` (MATCHES-MASTER). | TOKEN-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:206 | record the raw `tmp/phase-flash-pit.txt` file and eyeball the BOOT | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:212 | fallback): img size must be ≤ BOOT size else STOP — do not flash. | SIZE-GATE-STATEMENT (Stage 1 compare) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:213 | 5. Flash the bisect image (exact FD10-REPORT pattern, bisect file): | FLASH-STEP-HEADING | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:216 | heimdall flash --BOOT out/Mu-a71-boot-bisect.img | HEIMDALL-FLASH-BOOT-CMD (gate L208-L212 before) | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:220 | per the FD10 flash). On any failure: stop, photograph whatever | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:250 | exact flash output), except: on outcome (A) continue to | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:257 | Gate: flash the pristine control **only if FD2 class A** (same hang | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:275 | 3. `heimdall detect` — continue only on a positive detect. | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:276 | 4. Flash the pristine control (exact `FLASHREADY-AUDIT.md` pattern, | FLASH-STEP-HEADING | AMBIGUOUS |
| BISECT-PROTOCOL.md:280 | heimdall flash --BOOT out/Mu-a71-boot-pristine.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| BISECT-PROTOCOL.md:304 | letter (A1/A2). Do not flash boot11 under this branch. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:308 | Gate: flash boot11 **only if FD2 passes DxeCore** (Stage 1 class | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:311 | is not a fix (`BOOT11-AUDIT.md` FLASH-GATE; `FDMEMMAP-AUDIT.md` | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:323 | 3. `heimdall detect` — continue only on a positive detect. | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:324 | 4. Flash boot11: | FLASH-STEP-HEADING | AMBIGUOUS |
| BISECT-PROTOCOL.md:327 | heimdall flash --BOOT out/Mu-a71-boot11.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| BISECT-PROTOCOL.md:354 | letter. Do not flash anything further under this protocol. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:364 | Gate: flash memmaprev **only if FD2 outcome-B photo** (Stage 1 class | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:366 | memmaprev is an asset only, not a fix; flash gated on FD2 outcome-B | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:388 | 3. `heimdall detect` — continue only on a positive detect. | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:389 | 4. Flash memmaprev (from the project root): | FLASH-STEP-HEADING | AMBIGUOUS |
| BISECT-PROTOCOL.md:392 | heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| BISECT-PROTOCOL.md:415 | letter (B1/B2). Do not flash anything further under this branch. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:419 | Gate: flash seclog **only if FD2 class A1** (Stage 1.5 outcome (A1): | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:438 | 3. `heimdall detect` — continue only on a positive detect. | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:439 | 4. Flash seclog (from the project root): | FLASH-STEP-HEADING | AMBIGUOUS |
| BISECT-PROTOCOL.md:442 | heimdall flash --BOOT out/Mu-a71-boot-seclog.img | HEIMDALL-FLASH-BOOT-CMD | AMBIGUOUS |
| BISECT-PROTOCOL.md:467 | Do not flash anything further under this branch. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:481 | \| (C) `Failed to Locate "DXE Heap" Memory Region!` last \| SEC lookup failed; DxeCore never reached (`acpi/DXESEQ-AUDIT.md` row 1) \| `acpi/HANG-AUDIT.md`, `FD9-REPORT.md` cause \| `memmap-fwregions` rename mode (FD9-proven). Unexpected on FD2 — report verbatim, do not reflash \| | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:493 | 1. Final state: BOOT contains the last flashed custom image | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:500 | Do not lock the bootloader. Do not flash boot9. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:508 | - exact host outputs: `sha256sum` lines, `heimdall detect` | HEIMDALL-DETECT-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:509 | output, flash command output/rc; | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:524 | (bisect sha/size, FLASH-READY), `BOOT11-AUDIT.md` (boot11 sha/size, | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:529 | ranking), `TEST-GUIDE.md` GUIDE2 (photo rule, detect-first flash, | FLASH-MENTION | SAFE-CONSISTENT |
| BISECT-PROTOCOL.md:531 | (`adb reboot download` → `heimdall flash --BOOT ...` pattern, | HEIMDALL-FLASH-BOOT-PATTERN-MENTION (source list) | SAFE-CONSISTENT |
### STOCK-READY.md

| Line | Verbatim (indent stripped) | Command type | Verdict |
|---|---|---|---|
| STOCK-READY.md:10 | Only: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (agent-run). | HEIMDALL-FLASH-BOOT-CMD (agent-run statement) | AMBIGUOUS |
| STOCK-READY.md:11 | Phone may not boot Android after a `--BOOT` flash | FLASH-MENTION | SAFE-CONSISTENT |
| STOCK-READY.md:35 | Agent verifies name tokens only + records exact size/sha256 on check. No new flash instructions here. | FLASH-MENTION | SAFE-CONSISTENT |
| STOCK-READY.md:36 | Heimdall fact: no `--AP` token / AP slot; STOCKAP proven pattern is boot-only: `heimdall flash --BOOT out/stock-boot-DXB1.img`. AP tar itself is not heimdall-flashed. Boot in AP tar: previously pending APVERIFY — not claimed here; now verified `boot.img.lz4` (17972985 bytes) present, plain `boot.img` absent. Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct (LZ4WEB-AUDIT.md; https://github.com/Benjamin-Dobell/Heimdall/issues/502; maintainer: "You can't send the compressed file to the device"): decompress `boot.img.lz4` externally first for the boot-only pattern above, or full stock AP restore via Odin on Windows consuming the AP tar as packaged (LZ4WEB-AUDIT §4-§5). Odin's internal `.lz4` mechanics: UNKNOWN — not claimed here (LZ4WEB-AUDIT §3-§4). | HEIMDALL-FLASH-BOOT-PATTERN + LZ4-UNSUPPORTED + ODIN-ROUTE (one long line) | AMBIGUOUS |
| STOCK-READY.md:38 | Odin fact (Windows): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. No temporal slot order asserted. | ODIN-ROUTE (slot-per-prefix wording) | SAFE-CONSISTENT |
### PHOTO-INTAKE.md

| Line | Verbatim (indent stripped) | Command type | Verdict |
|---|---|---|---|
| PHOTO-INTAKE.md:1 | # Photo intake — one flash, one boot | FLASH-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:3 | Fill one form per flash + boot. Send the photo and this form. | FLASH-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:7 | ## 1. Flash record | FLASH-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:9 | - Img flashed (name + sha-prefix, ASSETS table): ____ / sha256 prefix: ____ | FLASH-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:11 | - heimdall rc: ____ (0 / non-zero: ____; `BOOT upload successful`: yes/no) | FORM-FIELD (heimdall rc record, no command) | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:12 | - img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash | FORM-FIELD-SIZE-GATE (STOP if not checked) | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:31 | - (A) → Stage 1.5 pristine control only if FD2 class A; then stop and report. Do not flash boot11. | PROHIBITION-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:46 | - R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only; record: ____ | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:47 | - R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____ | FLASH-GATE-MENTION | SAFE-CONSISTENT |
| PHOTO-INTAKE.md:48 | - R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` pending-build — `out/Mu-a71-boot-r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____ | FLASH-GATE-MENTION | SAFE-CONSISTENT |

## Contradictions

**NONE.** Coverage: all 173 censused lines were checked against prohibitions 1-10 above; 0 lines instruct a prohibited action.

Candidate lines checked and **not** contradictions (reason):

- Negated/quoted commands are prohibitions, not instructions: TEST-GUIDE.md:436-437 (`heimdall flash --BOOT ...boot10/11` under "Do not run"), TEST-GUIDE.md:36,151,279 (`fastboot flash` only inside never/prohibited statements).
- Historical reports are not instructions: TEST-GUIDE.md:11,128,603 ("was flashed" / "device-flashed"), BISECT-PROTOCOL.md:493 (final-state description). Each sits beside a do-not-repeat-flash rule (e.g. TEST-GUIDE.md:134,353).
- The Step-2 `dd` commands (TEST-GUIDE.md:256,265) implement prohibition 3/4 exactly (bounded `pe` slice / `pe` partition); they do not violate the whole-image `dd` ban. The ESP contingency (TEST-GUIDE.md:281-287) is explicitly conditional ("Contingency only — ESP partition if BDS ignores `pe`", device token UNKNOWN/MUST-VERIFY :286) and does not override the primary pe-only deploy (:197,274-277).
- Odin lines (TEST-GUIDE.md:356 exact-variant stock firmware; STOCK-READY.md:36,38) describe the Odin full-restore route consuming the AP tar as packaged; no line sends a `.lz4` to heimdall, and STOCK-READY.md:36 forbids exactly that. Odin slot names (BL/AP/CP/CSC) are not heimdall partition flags.
- Boot11-vs-boot12 naming (BISECT-PROTOCOL.md Stage 2 names boot11; TEST-GUIDE.md:481-485 states boot12 is the canonical repack, do not flash either as a fix/photo) is a documented equivalence, and both are `--BOOT`-only, class-gated flashes — not a violation of prohibitions 1-10. Not counted as a contradiction.
- `fastboot fetch` (BISECT-PROTOCOL.md:90) is labelled UNPROVEN readback and is not a flash instruction.

## Ambiguities (missing gate near command — wording proposals only, NO edits made)

Each item: command block, ±2-line surroundings of the command line (quoted from source), what gate is missing *before* the command in that block, and a proposed insertion wording for a later docs lane. Nothing below was applied.

### A-1 — TEST-GUIDE.md:458-462

Surroundings of TEST-GUIDE.md:462 (step heading through command ±2 lines):

```text
TEST-GUIDE.md:457:    Download Mode showing SM-A715F, USB connected, from the project
TEST-GUIDE.md:458:    root, flash the bisect image, then photograph and classify the
TEST-GUIDE.md:459:    outcome (A)/(B)/(C) per `BISECT-PROTOCOL.md` Stage 1:
TEST-GUIDE.md:460: 
TEST-GUIDE.md:461:    ```bash
TEST-GUIDE.md:462:    heimdall flash --BOOT out/Mu-a71-boot-bisect.img
TEST-GUIDE.md:463:    ```
TEST-GUIDE.md:464: 
```

Missing: Stage 1 FD2 bisect flash. The §1 block before it (TEST-GUIDE.md:440-454) has sha256 verify + `heimdall detect` + BOOT-overwrite warning, but no print-pit/pit-parse and no "size ≤ BOOT" compare. Nearest size gates are TEST-GUIDE.md:509 (in §2, after all §1 flashes) and TEST-GUIDE.md:639 (end of file).

Wording proposal (not applied): Insert before the L462 code block: "Before this flash (same session): `heimdall print-pit > tmp/phase-flash-pit.txt`, then `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`; record the BOOT size — bisect img 1517568 B must be ≤ BOOT size else STOP, do not flash."

### A-2 — TEST-GUIDE.md:465-470

Surroundings of TEST-GUIDE.md:470 (step heading through command ±2 lines):

```text
TEST-GUIDE.md:464: 
TEST-GUIDE.md:465: 2. **Stage 1.5 — pristine control only on class (A).** Flash the
TEST-GUIDE.md:466:    pristine control **only if FD2 class A** (same hang text as FD10);
TEST-GUIDE.md:467:    it is discrimination only, **NOT a fix**:
TEST-GUIDE.md:468: 
TEST-GUIDE.md:469:    ```bash
TEST-GUIDE.md:470:    heimdall flash --BOOT out/Mu-a71-boot-pristine.img
TEST-GUIDE.md:471:    ```
TEST-GUIDE.md:472: 
```

Missing: Stage 1.5 pristine flash. Class-A gate is stated (TEST-GUIDE.md:465-467) but no print-pit/size compare precedes the command in §1; nearest size gate is TEST-GUIDE.md:509 (after).

Wording proposal (not applied): Insert before the L470 code block: "Before this flash: same-session print-pit/pit-parse as Stage 1 — pristine img 1488896 B must be ≤ BOOT size else STOP, do not flash."

### A-3 — TEST-GUIDE.md:473-478

Surroundings of TEST-GUIDE.md:478 (step heading through command ±2 lines):

```text
TEST-GUIDE.md:472: 
TEST-GUIDE.md:473: 3. **Stage 2 — boot12 only on class (B).** Flash boot12 **only if
TEST-GUIDE.md:474:    FD2 passes DxeCore** (Stage 1 class (B), MemoryBaseAddress line
TEST-GUIDE.md:475:    present); it is **NOT a hang-fix**, **NOT a fix**:
TEST-GUIDE.md:476: 
TEST-GUIDE.md:477:    ```bash
TEST-GUIDE.md:478:    heimdall flash --BOOT out/Mu-a71-boot12.img
TEST-GUIDE.md:479:    ```
TEST-GUIDE.md:480: 
```

Missing: Stage 2 boot12 flash. Class-B gate is stated (TEST-GUIDE.md:473-475) but no print-pit/size compare precedes the command in §1. Aggravating context in the same file: boot12 is flagged "⚠ oversize" (TEST-GUIDE.md:625) with "BOOT partition size UNKNOWN ... fit not claimed. Same-session print-pit at flash time decides." (TEST-GUIDE.md:635-637) — that warning sits ~160 lines after the command.

Wording proposal (not applied): Insert before the L478 code block: "Before this flash: same-session `heimdall print-pit` + `pit-parse.py` — boot12 img 1564672 B must be ≤ BOOT size else STOP, do not flash (BOOT size is UNKNOWN until this capture; see assets-table oversize note)."

### A-4 — BISECT-PROTOCOL.md:276-280

Surroundings of BISECT-PROTOCOL.md:280 (step heading through command ±2 lines):

```text
BISECT-PROTOCOL.md:275: 3. `heimdall detect` — continue only on a positive detect.
BISECT-PROTOCOL.md:276: 4. Flash the pristine control (exact `FLASHREADY-AUDIT.md` pattern,
BISECT-PROTOCOL.md:277:    from the project root):
BISECT-PROTOCOL.md:278: 
BISECT-PROTOCOL.md:279:    ```bash
BISECT-PROTOCOL.md:280:    heimdall flash --BOOT out/Mu-a71-boot-pristine.img
BISECT-PROTOCOL.md:281:    ```
BISECT-PROTOCOL.md:282: 
```

Missing: Stage 1.5 pristine flash. Block (BISECT-PROTOCOL.md:268-280) repeats sha verify, battery/BOOT-overwrite warning, Download Mode entry "exactly as Stage 1 step 3" and `heimdall detect`, but does not repeat Stage 1 step 4 (print-pit/parse/compare, BISECT-PROTOCOL.md:188-212). A reader starting at Stage 1.5 has no local size gate before the flash.

Wording proposal (not applied): Insert as new step 3b (or extend step 3): "`heimdall detect` — continue only on a positive detect. Reuse the Stage 1 step-4 same-session PIT compare (or repeat it): pristine img 1488896 B ≤ BOOT size else STOP, do not flash."

### A-5 — BISECT-PROTOCOL.md:324-327

Surroundings of BISECT-PROTOCOL.md:327 (step heading through command ±2 lines):

```text
BISECT-PROTOCOL.md:323: 3. `heimdall detect` — continue only on a positive detect.
BISECT-PROTOCOL.md:324: 4. Flash boot11:
BISECT-PROTOCOL.md:325: 
BISECT-PROTOCOL.md:326:    ```bash
BISECT-PROTOCOL.md:327:    heimdall flash --BOOT out/Mu-a71-boot11.img
BISECT-PROTOCOL.md:328:    ```
BISECT-PROTOCOL.md:329: 
```

Missing: Stage 2 boot11 flash. Block (BISECT-PROTOCOL.md:319-327) repeats sha verify and detect only; Stage 1 step-4 PIT compare (BISECT-PROTOCOL.md:208-212) is not referenced for this image (1564672 B).

Wording proposal (not applied): Insert before "4. Flash boot11:": "Confirm Stage 1 step-4 compare for this img: boot11 1564672 B ≤ BOOT size else STOP, do not flash."

### A-6 — BISECT-PROTOCOL.md:389-392

Surroundings of BISECT-PROTOCOL.md:392 (step heading through command ±2 lines):

```text
BISECT-PROTOCOL.md:388: 3. `heimdall detect` — continue only on a positive detect.
BISECT-PROTOCOL.md:389: 4. Flash memmaprev (from the project root):
BISECT-PROTOCOL.md:390: 
BISECT-PROTOCOL.md:391:    ```bash
BISECT-PROTOCOL.md:392:    heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img
BISECT-PROTOCOL.md:393:    ```
BISECT-PROTOCOL.md:394: 
```

Missing: Stage 3 outcome-B memmaprev flash. Block (BISECT-PROTOCOL.md:382-392) repeats sha verify and detect only; no local PIT/size compare for memmaprev (1564672 B).

Wording proposal (not applied): Insert before "4. Flash memmaprev": "Confirm Stage 1 step-4 compare for this img: memmaprev 1564672 B ≤ BOOT size else STOP, do not flash."

### A-7 — BISECT-PROTOCOL.md:439-442

Surroundings of BISECT-PROTOCOL.md:442 (step heading through command ±2 lines):

```text
BISECT-PROTOCOL.md:438: 3. `heimdall detect` — continue only on a positive detect.
BISECT-PROTOCOL.md:439: 4. Flash seclog (from the project root):
BISECT-PROTOCOL.md:440: 
BISECT-PROTOCOL.md:441:    ```bash
BISECT-PROTOCOL.md:442:    heimdall flash --BOOT out/Mu-a71-boot-seclog.img
BISECT-PROTOCOL.md:443:    ```
BISECT-PROTOCOL.md:444: 
```

Missing: Stage 3 outcome-A/(A1) seclog flash. Block (BISECT-PROTOCOL.md:432-442) repeats sha verify and detect only; no local PIT/size compare for seclog (1542144 B).

Wording proposal (not applied): Insert before "4. Flash seclog": "Confirm Stage 1 step-4 compare for this img: seclog 1542144 B ≤ BOOT size else STOP, do not flash."

### A-8 — PHONE-READY.md:31-31

Surroundings of PHONE-READY.md:31 (step heading through command ±2 lines):

```text
PHONE-READY.md:30:    - `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`
PHONE-READY.md:31:    - `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`
PHONE-READY.md:32: 4. **Phone boots itself after flash.** As soon as it freezes,
PHONE-READY.md:33:    photograph the FULL screen, top to bottom, all lines, no crop.
```

Missing: Agent command list runs `heimdall detect` → `heimdall print-pit` → `pit-parse.py` → `heimdall flash --BOOT ...bisect` (PHONE-READY.md:28-31). The parse command precedes the flash (mitigating), but the explicit compare/STOP wording ("img size must be ≤ BOOT size else STOP — do not flash") is step 5 at PHONE-READY.md:37 — after the flash line and after step 4 ("Phone boots itself after flash", :32). A strictly sequential reader reaches the flash before the STOP rule.

Wording proposal (not applied): Add one line inside step 3 immediately before the flash bullet: "- agent checks pit-parse BOOT size: bisect img ≤ BOOT size else STOP — do not flash (see step 5)." (Or move the step-5 STOP bullet above the step-3 list.)

### A-9 — STOCK-READY.md:10-10

Surroundings of STOCK-READY.md:10 (step heading through command ±2 lines):

```text
STOCK-READY.md:9: 2. **Without it, recovery = our boot images only.**
STOCK-READY.md:10:    Only: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (agent-run).
STOCK-READY.md:11:    Phone may not boot Android after a `--BOOT` flash
STOCK-READY.md:12:    without stock AP restore. Recovery / Download Mode remain reachable.
```

Missing: Standalone statement of the agent-run bisect flash ("Only: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`"). STOCK-READY.md contains no print-pit procedure and no "≤ BOOT" gate anywhere in its 40 lines; the gate lives in PHONE-READY.md:37 / BISECT-PROTOCOL.md:208-212, not referenced at this line.

Wording proposal (not applied): Append to the L10 bullet: "(agent-run only after same-session print-pit/pit-parse: img ≤ BOOT size else STOP — see PHONE-READY.md step 3/5)."

### A-10 — STOCK-READY.md:36-36

Surroundings of STOCK-READY.md:36 (step heading through command ±2 lines):

```text
STOCK-READY.md:35: Agent verifies name tokens only + records exact size/sha256 on check. No new flash instructions here.
STOCK-READY.md:36: Heimdall fact: no `--AP` token / AP slot; STOCKAP proven pattern is boot-only: `heimdall flash --BOOT out/stock-boot-DXB1.img`. AP tar itself is not heimdall-flashed. Boot in AP tar: previously pending APVERIFY — not claimed here; now verifi …[long line truncated here; full verbatim in census table]
STOCK-READY.md:37: AP tar census (12/12) notables: `recovery.img.lz4`, `vbmeta.img.lz4`, `vbmeta_samsung.img.lz4`, `super.img.lz4`. Plain `boot.img`: ABSENT. No `system.img.lz4`-named entry. No `modem`-named entry.
STOCK-READY.md:38: Odin fact (Windows): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. No temporal slot order asserted.
```

Missing: Stock-boot pattern in the same long line correctly forbids direct `.lz4` (`decompress ... externally first`, Odin alternative stated) — that aspect is SAFE-CONSISTENT. Missing piece: no "decompressed boot.img size ≤ BOOT size else STOP" gate accompanies the pattern, and STOCK-READY.md has no PIT procedure. (Full verbatim line is in the census table; surroundings quoted truncated here.)

Wording proposal (not applied): Insert before "STOCKAP proven pattern": "after external decompression, check decompressed `boot.img` ≤ BOOT size (same-session print-pit/pit-parse) else STOP; then the boot-only pattern".

### A-11 — TEST-GUIDE.md:284-284

Surroundings of TEST-GUIDE.md:284 (step heading through command ±2 lines):

```text
TEST-GUIDE.md:283:    `userdata [U0s, U0e-3276732]`, ESP `[U0e-3276731, U0e-1638332]`
TEST-GUIDE.md:284:    (`dd ... bs=512 skip=34 count=1638400`), `pe [U0e-1638331, U0e]`
TEST-GUIDE.md:285:    (`skip=1638434 count=1638332`);
TEST-GUIDE.md:286:    ESP device token UNKNOWN until `print` — MUST-VERIFY ON DEVICE.
```

Missing: ESP-contingency shorthand "(`dd ... bs=512 skip=34 count=1638400`)" gives bs/skip/count but no `if=` and no `of=` destination. Mitigating context: "Contingency only" header (:281), ESP slice bounds (:283), and "ESP device token UNKNOWN until `print` — MUST-VERIFY ON DEVICE" (:286). Still, as written the line is not executable and the destination partition token is unspecified in the dd itself.

Wording proposal (not applied): Expand the shorthand (proposal only), mirroring L256/L265 form: "host-extract ESP slice `dd if=out/a71-winpe.img of=<host_esp_slice> bs=512 skip=34 count=1638400`, then (only after `print` identifies the ESP device) device-write that slice to the ESP partition only — never the whole image".

## Harness / cleanup

- Harness: `scripts/test-safety1.py` (stdlib only, text reads only). Default mode recomputes the census from the 5 source files and asserts the census total, per-file counts, verdict counts, prohibition-quote tokens, `--BOOT`-only heimdall-flash flags, and zero `.lz4` heimdall-flash images. Seed mode (`--seed`) copies this audit into `tmp/phase-safety1/`, flips the census-count token there, asserts FAIL (rc 1, expected), and self-cleans the scratch dir.
- Logs: `logs/phase-safety1-*.log`. Scratch only under `tmp/phase-safety1/`; removed after the seed run (verify absent).
- No device commands were executed by this lane; no builds; no git operations; no source edits.

