# GUIDE7-AUDIT — TEST-GUIDE.md end-to-end consistency audit (lane GUIDE7)

Host-only read/grep audit. No edits to any project file other than this
audit, `scripts/test-guide7.py`, and `logs/phase-guide7-*.log`. No
device ops, no git ops. Scratch only `tmp/phase-guide7/`, removed at
lane end (see Cleanup).

TEST-GUIDE.md snapshot audited: sha256
`36a5f6dd62f819e9a7a90eff76be30439a5096ffeddb6e7301d0e552e292732e`
(`logs/phase-guide7-snapshot.log`), 555 lines. The harness recomputes
the live sha and asserts this token.

Sources cross-checked (verbatim tokens in §2): `ISOSPEC-AUDIT.md`,
`GUIDE4-AUDIT.md`, `BISECT-PROTOCOL.md` (incl. GUIDE6 pristine branch),
`PRISTINEBUILD-AUDIT.md`, `FD11BUILD2-AUDIT.md`, `BOOT12PACK-AUDIT.md`,
`VERIFY3-AUDIT.md`, `DSDTFIX-AUDIT.md`, plus live file shas
(`logs/phase-guide7-snapshot.log`) and live read-only runs
(`logs/phase-guide7-validate.log`).

Live artifact snapshot (this lane, `logs/phase-guide7-snapshot.log`):

| File | Size | sha256 (live) |
|---|---|---|
| `out/Mu-a71-boot.img` | 1519616 B | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` |
| `out/SILICIUM_UEFI-windows8.fd` | 3145728 B | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` |
| `out/Mu-a71-boot10.img` | 1533952 B | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` |
| `out/Mu-a71-boot11.img` | 1564672 B | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` |
| `out/Mu-a71-boot12.img` | 1564672 B | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` |
| `out/Mu-a71-boot-bisect.img` | 1517568 B | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |
| `out/Mu-a71-boot-pristine.img` | 1488896 B | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` |
| `out/SILICIUM_UEFI-windows11.fd` | 3145728 B | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` |
| `out/a71-winpe.img` | 1677721600 B | `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7` |
| `scripts/stage-drivers.py` | — | `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` |

Live read-only runs this lane: `validate.py` rc1 sole FAIL `iso-present`
(drivers PASS 110 INFs); `stage-drivers.py --verify vendor/drivers` rc0
`VERIFY PASS: 109 INFs match .../out/driver-manifest.json hashes`
(`logs/phase-guide7-validate.log`).

Claims inventoried: 57

## 1. Claim inventory (every numbered step/claim, TEST-GUIDE.md lines)

| ID | Section / lines | Claim (short) | Verdict |
|---|---|---|---|
| C01 | Intro L8-15 | No Windows boot proven on real A71; Step 2 success != full Windows | R10 stale-harmless (framing predates boot10 device-flash evidence) |
| C02 | Intro L13-15 | Mu-Silicium sister status (phoenix Boot X, surya PE/UEFI-only) | ok (not contradicted by listed audits) |
| C03 | Intro L17-20 | WinPE step follows WINPE-AUDIT host-only; on-device MUST-VERIFY | ok |
| C04 | Safety 1, L24-30 | Unlock wipes + trips Knox; guide assumes already unlocked, no unlock steps | ok (R18) |
| C05 | Safety 2, L31-35 | Step 1 writes nothing; `fastboot boot` RAM-only; never `fastboot flash` Step-2 images | ok (R18) |
| C06 | Safety 3, L36-37 | Step 2 erases Android userdata; back up first | ok |
| C07 | Prereq, L41-46 | SM-A715F only; SM-A716* excluded (wrong DTB, brick risk) | ok (R18) |
| C08 | Prereq, L47-48 | Already-unlocked bootloader; no unlock/exploit steps provided | ok (R18) |
| C09 | Prereq, L49-50 | USB data cable (not charge-only), direct to computer | ok (R18) |
| C10 | Prereq, L51-58 | `fastboot`/`adb` from official platform-tools; version checks | ok |
| C11 | Prereq, L59-60 | Battery at least 50% | ok (R18) |
| C12 | Prereq, L61-67 | Release `v0.1.0-alpha` files + `(cd out && sha256sum -c ../SHA256SUMS.txt)` | ok (R15) |
| C13 | Step 1.1, L74-78 | Power off; VolDn+Power to fastboot (Download Mode != fastboot) | ok |
| C14 | Step 1.2, L79-87 | `fastboot devices` confirm; stop if absent | ok |
| C15 | Step 1.3, L88-97 | `fastboot boot out/Mu-a71-boot.img` (FD8+BootShim via pack-bootimg) | ok (R15 file live) |
| C16 | Step 1.4, L99-108 | Expected UEFI/Boot Manager; button nav VolUp/VolDn/Power; no touch/USB kbd | ok |
| C17 | Step 1.5, L109-112 | Leaving Step 1: reboot/`fastboot reboot`; nothing written | ok |
| C18 | Step 1 recovery, L114-117 | Black/hung: VolDn+Power 10-20 s force-reboot | ok |
| C19 | Step 1 caveats, L119-123 | ABL/`fastboot boot` acceptance (vbmeta/AVB) unproven | ok (conditional gate for C32) |
| C20 | Step 1 FD9 note, L125-132 | FD9 `boot9` heimdall-flashed, DXE Heap hang; FD8 img host-verified not device-tested | ok |
| C21 | Step 2 danger, L136-156 | `pe` slot exact 838825984 B (~800 MiB) not 4 GiB; whole-image dd prohibited; MUST-VERIFY | ok (R12) |
| C22 | Step 2.1, L158-159 | Finish Step 1 first; do not attempt Step 2 until UEFI boots | ok |
| C23 | Step 2.2, L160-168 | Driverless WinPE zip download; tree tokens; no `bootmgfw.efi` in zip (builder synthesises) | ok (R13/R12) |
| C24 | Step 2.3, L169-176 | Builder cmd pinned `--size-mib 1600 --esp-mib 800 --fd ...windows8.fd` | ok (R13) |
| C25 | Step 2.3, L178-187 | Built artifact `a71-winpe.img` 1677721600 B sha `b4147c3c...`; ESP+`pe` layout; carrier not flashed whole | ok (R13) |
| C26 | Step 2.4, L188-212 | Recovery `parted` shrink: `mkpart userdata/pe`, 1638332s exact, GPT tail caveat | ok (R12) |
| C27 | Step 2.4, L214-218 | 1 MiB alignment variant 1638400s (+68) | ok (R12) |
| C28 | Step 2.4, L219-226 | Format tokens `mke2fs`/`mkfs.fat -F32 -s1`, alias MUST-VERIFY | ok (R12) |
| C29 | Step 2.5, L227-247 | Contents-push primary; manual `bootmgfw.efi` copy only for direct zip push | ok (R12) |
| C30 | Step 2.5, L249-270 | Alternative `dd` `pe` slice only `skip=1638434 count=1638332`; skip `mkfs.fat` then | ok (R12) |
| C31 | Step 2.5, L272-285 | ESP slice not deployed anywhere; `pe` only; collapsed ESP contingency if BDS ignores `pe` | ok (R12) |
| C32 | Step 2.6, L286-295 | Reboot UEFI (`fastboot boot ...boot.img`), boot WinPE from `pe`; BootOrder UNKNOWN; BISECT pointer | ok conditional on C19/C22 (R12) |
| C33 | Step 2 expected, L297-301 | Expected WinPE menu/desktop; BCD fix UNKNOWN | ok |
| C34 | Step 2 meaning, L303-307 | WinPE boot != full Windows (drivers missing) | ok |
| C35 | Step 3, L314-324 | User supplies Win11 ARM64 ISO; builder `--iso`/env vs validate `config/a71.env` split | ok (R11) |
| C36 | Step 3 blocker, L326-332 | UFS driver absent in BSP; `uke-ufs-sm7150-port.patch` unproven | ok (R17 context) |
| C37 | Step 3 blocker, L333-336 | Touch driver absent; touch patch comment-only | R9 stale-harmless |
| C38 | Step 3 blocker, L337-338 | Charger/battery/GPU/camera/audio/sensors absent expected | ok (not contradicted by listed audits) |
| C39 | Step 3 gate, L340-341 | Attemptable only with device-tested UFS + user ISO; Step 2 is ceiling | ok |
| C40 | Troubleshooting, L345-353 | 7 symptom rows (no-device, DXE Heap, DxeCore assert, Samsung logo, no boot entry, reboot loop, fastboot error) | R5 blocks-user (recovery rows), rest ok |
| C41 | Report back, L355-368 | Photo + exact outputs + step failed + model/firmware/unlock state | ok |
| C42 | References, L370-386 | Audit/script pointers incl. WinPE deploy correction | ok (R6 note: pre-boot12/bisect/pristine) |
| C43 | Update §1, L396-423 | ASSERT photograph first; 90x100 no scrollback; two exact candidates | ok |
| C44 | Update §1, L425-440 | Reflash boot10/boot11 only for photo; heimdall cmds L434-435 | R1+R2+R4 blocks-user |
| C45 | Update §2, L442-457 | PIT capture: `heimdall detect` first, `print-pit > tmp/phase-flash-pit.txt`, read-only | ok (R16) |
| C46 | Update §3, L461-471 | Samsung AP tarball exact filename; only AP restores boot; `~/Downloads/` | ok (R11-adjacent; absence warning R5) |
| C47 | Update §3, L472-507 | Win11 ARM64 ISO: outside repo, placeholder path, validate no name/size/magic, export + config lines, rerun validate | ok (R11) |
| C48 | Update §3, L508-516 | Local WinPE zip usable; manual copy only for direct push (builder synthesises in image) | ok (R12) |
| C49 | Update §3, L517-519 | Optional `sudo pacman -S ntfs-3g` later only | ok |
| C50 | Update §4, L528-531 | uke UFS outputs staged `vendor/drivers/Storage/UKEUFS/` per WINDOWS-HOST-GUIDE §4 | R8 stale-harmless |
| C51 | Update §4, L532-534 | tas256X staged `vendor/drivers/tas256X_win/` holding exactly inf+sys+cat | R7 stale-harmless |
| C52 | Update §4, L536-540 | Pass `--drivers-dir vendor/drivers` explicitly or builder omits; not Secure-Boot signed | ok (R17) |
| C53 | Update §5, L546 | boot10 row: 1533952 B sha `ccc3478c...abc032`, hangs at Length ASSERT | ok (R14) |
| C54 | Update §5, L547 | boot11 row: 1564672 B sha `592331d9...4c17`; FD windows11 sha `5989059b...50da1`; NOT a fix | R3+R4 blocks-user |
| C55 | Update §5, L548 | WinPE row: 1677721600 B sha `b4147c3c...`, ESP 838860800 + `pe` 838825984, `pe`-only deploy | ok (R13/R12) |
| C56 | Update §5, L549 | ACPI validator merged8 exit 0, 74/0/45, CAMP PASS | ok file-presence (R17); counts not re-run this lane |
| C57 | Update §5, L550 | GCD negative: no memmap patch justified; Length `0x966000` vs Minimal `0x1D2000` | ok (source audits not in listed set; no contradiction found) |

## 2. Contradiction table

Severity: `blocks-user` = wrong cmd/path/sha or missing gate on a
destructive/flash step · `stale-harmless` = wrong/old statement, user
action unchanged · `ok` = matches current truth.

| ID | TEST-GUIDE claim (lines) | Current truth | Source verbatim token | Severity |
|---|---|---|---|---|
| R1 | §1 L425-436: reflash boot10/boot11 `only to get the photo` / same hang expected | BISECT Stage 0: do not reflash to recreate; Stage 1 FD2 bisect first, Stage 2 boot11-class only if FD2 class (B); pristine Stage 1.5 only if FD2 class (A) | `do not reflash boot10/boot11 just to recreate Stage 0` (`BISECT-PROTOCOL.md` L136-137); gate `flash boot11 **only if FD2 passes DxeCore**` (L267-269) | blocks-user |
| R2 | §1 L431-436: heimdall flash cmds with only Download-Mode/USB precondition stated | Verify sha/size table first, `heimdall detect` positive-only, stop conditions; every `--BOOT` flash overwrites BOOT and stock AP is absent locally (Android may stay unbootable) | `stock AP is absent` / `Until it arrives, the phone may not boot Android after a bisect flash` (`BISECT-PROTOCOL.md` L39-51); artifacts table L15-20 | blocks-user |
| R3 | §5 L547: FD `out/SILICIUM_UEFI-windows11.fd` sha256 `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` | Live FD at that path is the FD11BUILD2 canonical-defaults rebuild, different sha; old FD overwritten, standalone old FD unavailable | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` (`FD11BUILD2-AUDIT.md` L57; `BOOT12PACK-AUDIT.md` L35) | blocks-user |
| R4 | §1 L435 + §5 L547: `out/Mu-a71-boot11.img` presented as current flash/status artifact | boot11 superseded by boot12 canonical repack (same size, new sha/FD inside); neither is a fix, flash gated FD2+photo first. Note repo tension: `BISECT-PROTOCOL.md` Stage 2 still names boot11 — GUIDE8 must reconcile, not silently keep both | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` (`BOOT12PACK-AUDIT.md` L43); `NOT a hang-fix` (L109-111) | blocks-user |
| R5 | Troubleshooting L348-352: recover via Download Mode + exact-variant stock boot reflash (AP assumed available) | Exact AP tarball is not present locally yet; recovery partition untouched but Android BOOT may not restore until AP downloaded (guide §3 L461-471 download step not linked from these rows) | `is **not present locally yet**` (`BISECT-PROTOCOL.md` L43-45) | blocks-user |
| R6 | §5 status table L544-550: only boot10/boot11/WinPE/ACPI/GCD rows; no bisect/pristine/boot12 rows (guide L394 pointer only) | Live bisect + pristine + boot12 artifacts exist with recorded shas in BISECT artifacts table; user verifying from §5 alone misses Stage 1/1.5 images | bisect `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` 1517568 B; pristine `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` 1488896 B (`BISECT-PROTOCOL.md` L17-19; `PRISTINEBUILD-AUDIT.md` L90) | stale-harmless |
| R7 | §4 L532-534: tas256X `staged at vendor/drivers/tas256X_win/` holding exactly inf+sys+cat (present tense) | Live `vendor/drivers/tas256X_win/` absent; guide L523-526 itself says build on Windows host first, so action unchanged | `tas256X_win/` absent in vendor (`VERIFY3-AUDIT.md` L60) | stale-harmless |
| R8 | §4 L528-531: uke outputs staged under `vendor/drivers/Storage/UKEUFS/` | Live paths: `vendor/drivers/Storage/UKEUFS` absent, `vendor/drivers/uke_ufs/` README-only with 0 INFs (allowlist token `uke_ufs`); guide attributes path to WINDOWS-HOST-GUIDE proposal, build-first action unchanged | `uke_ufs/` README-only (0 INFs) (`VERIFY3-AUDIT.md` L60-61) | stale-harmless |
| R9 | Step 3 L333-336: touch driver absent, touch patch comment-only documenting absence | Vendor trio `fingertips556a/FingerTipS556A.{inf,sys,cat}` present with recorded hashes but allowlist-ignored (`EXTRA-IGNORED`), not staged; Step 3 gate unchanged | trio sha `9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9` (`VERIFY3-AUDIT.md` L55) | stale-harmless |
| R10 | Intro L8-20: status cites only FD8/BOOTIMG/RELEASE host proof, no boot10 device-flash hang framing | boot10 later device-flashed and hangs at DxeCore Length ASSERT (guide itself L349/L546); intro claim direction (nothing proven) still true, framing old | boot10 sha/size live match (R14); hang per `FD10-REPORT.md` via guide L546 | stale-harmless |
| R11 | Step 3 L314-324 + §3 L472-507: ISO via builder env/`--iso`, validate via `config/a71.env` only, exists-only, no filename/size/magic check, both lines given | Matches ISOSPEC exactly; live `config/a71.env` has no `WIN11ARM_ISO` line and live validate rc1 sole FAIL `iso-present` | `Path(iso).exists()` only (`ISOSPEC-AUDIT.md` L38-42); `load_env()` reads **only** `config/a71.env` (L9) | ok |
| R12 | Step 2 L136-295 + §5 L548: `pe`-only primary deploy (1638332s/838825984B, contents-push, `dd skip=1638434 count=1638332`), ESP nowhere, contingency only | Matches GUIDE4/ESPDEST rank-1 exactly; no primary ESP partition creation or ESP-slice deploy step remains | `ESP slice — **not deployed anywhere.**` (guide L272; `GUIDE4-AUDIT.md` L34 rank-1 summary) | ok |
| R13 | Step 2.3 L175-187 + §5 L548: WinPE artifact 1677721600 B sha `b4147c3c...`, pinned builder params, ESP 838860800 + `pe` 838825984 layout | Live `out/a71-winpe.img` matches size+sha exactly (snapshot table above) | `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7` | ok |
| R14 | §5 L546: boot10 1533952 B sha `ccc3478c...abc032` | Live `out/Mu-a71-boot10.img` matches size+sha exactly | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | ok |
| R15 | Prereq L61-67: release files at `out/`, verify `(cd out && sha256sum -c ../SHA256SUMS.txt)` | Live `SHA256SUMS.txt` entries match live `Mu-a71-boot.img` (`f2cd324d...`) and `SILICIUM_UEFI-windows8.fd` (`eb07c963...`) sizes/shas (snapshot) | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` | ok |
| R16 | §2 L442-457: PIT capture detect-first, read-only, `heimdall print-pit > tmp/phase-flash-pit.txt` | Matches BISECT Stage 1 step 4 same-session PIT-before-flash (GUIDE5 promotion); guide omits BOOT-size-line record, pointer L394 covers order | `heimdall print-pit > tmp/phase-flash-pit.txt` (`BISECT-PROTOCOL.md` L169) | ok |
| R17 | §4 L536-540 + Step 3: `--drivers-dir vendor/drivers` explicit or builder omits; builder refuses to fake apply. Guide cites no stage-drivers sha | Live stage sha is DSDTFIX post-edit `7b45ef9c...` (merged8 added last to `DSDT_CANDIDATES`); no old `db6c118e...` sha appears in guide (grep negative). VERIFY3 `out/`-manifest rc1 note is superseded by live verify rc0 this lane | `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (`DSDTFIX-AUDIT.md` L86) | ok |
| R18 | Safety/Prereq L22-60: SM-A715F only, already unlocked, data cable, battery >=50%, no unlock steps | Matches BISECT Safety model/battery/cable/unlock tokens exactly | `SM-A715F only (not SM-A716*)` (`BISECT-PROTOCOL.md` L35) | ok |

Counts: blocks-user 5 (R1-R5) · stale-harmless 5 (R6-R10) · ok 8
(R11-R18). Total contradiction-table rows: 18.

## 3. Steps referencing superseded artifacts

1. §1 L434 `heimdall flash --BOOT out/Mu-a71-boot10.img` — as a
   reflash-to-reproduce-photo target: superseded by BISECT Stage 0
   "do not reflash" + FD2-first order (R1). boot10 file/sha itself OK (R14).
2. §1 L435 `heimdall flash --BOOT out/Mu-a71-boot11.img` — boot11 as
   flash target without FD2 class-(B) gate; boot11 superseded by
   boot12 repack (R1/R4). Repo tension: BISECT Stage 2 still names
   boot11; GUIDE8 lane must pick boot12 there too or explicitly note
   boot11≡boot12 functionally (delta = embedded FD only, BOOT12PACK L77-87).
3. §5 L547 boot11 status row + paired FD sha `5989059b...` — FD path
   superseded (live `b6444567...`, R3); boot11 img sha still live-true
   as a historical artifact (snapshot), status row as "current" stale.
4. §5 L544-550 status table omission — no bisect
   (`c4ff708b...`, Stage 1), pristine (`d6fb941a...`, Stage 1.5, GUIDE6
   branch), or boot12 (`81fbd008...`) rows (R6). Guide has zero
   `boot12`/`boot-pristine`/`boot-bisect` tokens (grep negative this lane);
   only the L394 `BISECT-PROTOCOL.md` pointer.
5. ESP slice deploy — none in primary deploy (R12 ok). Residual ESP
   mentions are layout description (L181-183), prohibition context
   (L152-154), production-image ESP (Step 3), and the collapsed,
   BDS-gated contingency `dd ... skip=34 count=1638400` (L279-285).
   No step creates an ESP partition or `dd`s the ESP slice primarily.
6. Old stage-drivers sha — none. Guide never cites `db6c118e...`
   (VERIFY3 live-sha, superseded by DSDTFIX `7b45ef9c...`, live match
   this lane, R17). Guide also never cites a DSDT-candidate list, so
   DSDTFIX's merged8-default change creates no guide contradiction.
7. §4 staging present-tense paths (R7/R8) — `tas256X_win/` absent,
   `Storage/UKEUFS/` absent vs live `uke_ufs/` README-only.

## 4. Fix spec for follow-up GUIDE8 lane (proposed edits only — NOT applied)

No edit made this lane. GUIDE8 applies exactly these, then updates
`scripts/test-guide2.py` boot11-token checks if its flash-cmd tokens
change (test-guide2 currently asserts both heimdall boot10/boot11 cmds).

**G8-1 — §1 reflash paragraph (L425-436).** Old: "flashing again is only
useful **to get the photo** ... `boot11` is built and hash-checked but
is **NOT a fix** ... flash it (or `boot10`) only to reproduce the frozen
screen for the photo" + cmd block L433-436 (`heimdall flash --BOOT
out/Mu-a71-boot10.img` / `...boot11.img`). New: replace with BISECT
order, no boot10/boot11 reflash to recreate Stage 0; verify shas from
BISECT artifacts table first (`sha256sum out/Mu-a71-boot-bisect.img
out/Mu-a71-boot-pristine.img out/Mu-a71-boot12.img`), `heimdall detect`
positive-only, BOOT-overwrite/AP-absent warning, Stage 1 FD2 bisect
`heimdall flash --BOOT out/Mu-a71-boot-bisect.img` photograph+classify,
Stage 1.5 pristine only on class (A), Stage 2 boot12 only on class (B),
all **NOT a fix**. Keep photo rule above (L398-423) unchanged.

**G8-2 — §5 status table (L544-550).** Old L547 boot11 row: `| out/Mu-a71-boot11.img (FD11) | 1564672 B, sha256 592331d9...; FD out/SILICIUM_UEFI-windows11.fd ... sha256 5989059b... — artifact ready only, NOT a fix...`. New: (a) boot11 row marked superseded/historical (img sha kept, FD sha note removed or marked prior-FD); (b) new boot12 row `1564672 B, sha256 81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5; FD out/SILICIUM_UEFI-windows11.fd 3145728 B sha256 b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82 — canonical repack, NOT a hang-fix, flash gated on FD2 bisect (BOOT12PACK-AUDIT.md)`; (c) new bisect row `c4ff708b...82, 1517568 B — Stage 1 first`; (d) new pristine row `d6fb941a...e7, 1488896 B — Stage 1.5 only if FD2 class A, not a fix`.

**G8-3 — Recovery rows (L348-352).** Insert into DXE Heap / assert /
reboot-loop rows after "stock boot reflash": "(exact AP tarball named
in §3 below must be downloaded first — it is not present on this host
yet; until it arrives the phone may not boot Android after a `--BOOT`
flash, recovery/Download Mode remain reachable)".

**G8-4 — §4 drivers (L528-534).** Old tas: "staged at
`vendor/drivers/tas256X_win/` holding exactly ...". New: "build on the
Windows host, then stage at `vendor/drivers/tas256X_win/` (not present
on this host yet) holding exactly ...". Old uke: "outputs staged under
`vendor/drivers/Storage/UKEUFS/` per WINDOWS-HOST-GUIDE §4
(guide-proposed subdir...)". New: append "(this host currently has
only `vendor/drivers/uke_ufs/README-STAGING.txt`, no uke INF staged;
reconcile the subdir name with WINDOWS-HOST-GUIDE before staging)".

**G8-5 — Step 3 touch (L333-336).** Old: "No Windows touch driver ...
exists in this project (the touch patch is comment-only...)". New:
"no staged/proven Windows touch driver (vendor holds an un-staged
allowlist-ignored `fingertips556a` trio; the touch patch is
comment-only...)".

**G8-6 — BISECT pointer (L394).** Optional one-line hardening: change
"Full flash+photo bisect order: BISECT-PROTOCOL.md" to "... (Stages
0-3 incl. 1.5 pristine control; boot12 supersedes boot11 pending
protocol update)". Also flag for the GUIDE8 owner: BISECT-PROTOCOL
Stage 2/artifacts still canonize boot11 — either update protocol to
boot12 in GUIDE8 scope or record the equivalence note in TEST-GUIDE.

**No-change list (verified ok this lane):** ISO spec R11, ESP/`pe`
deploy R12, WinPE artifact/params R13, boot10 row R14, release verify
R15, PIT R16, stage-drivers/`--drivers-dir` R17, safety/prereq R18.

## 5. Harness + existing harnesses

`scripts/test-guide7.py` (stdlib only): asserts contradiction-table
severity counts (blocks-user 5 / stale-harmless 5 / ok 8 = 18 rows),
inventory count token (57 claims, C01-C57 sequential), TEST-GUIDE live
sha equals recorded token above, and verbatim source tokens
(BISECT gates, FD11BUILD2/BOOT12PACK/PRISTINEBUILD/BISECT shas,
ISOSPEC exists-only + config-only, GUIDE4 ESP-nowhere, VERIFY3
tas-absent, DSDTFIX `7b45ef9c...`). Seed: flip first `blocks-user`
severity token in a `tmp/phase-guide7/` audit copy → count assert
FAILs rc1.

Existing harnesses run live this lane (`logs/phase-guide7-existing-harnesses.log`, report only):
`test-guide2.py` rc0 32/32 · `test-guide3.py` rc0 37/37 ·
`test-guide4.py` rc0 21/21. (Note: guide2/guide3 still PASS on boot11
flash/sha tokens — semantic staleness R1/R4 is not caught by them;
GUIDE8 must update those tokens with G8-1/G8-2.)

Logs: `logs/phase-guide7-{snapshot,validate,existing-harnesses,harness,seed,harness-postcleanup,cleanup}.log`.

## Cleanup

`tmp/phase-guide7/` (seed copy only) removed at lane end, verified
absent in `logs/phase-guide7-cleanup.log`; harness re-run post-cleanup
must PASS. Deliverables only: `GUIDE7-AUDIT.md`, `scripts/test-guide7.py`,
`logs/phase-guide7-*.log`. TEST-GUIDE.md unchanged (sha above).
