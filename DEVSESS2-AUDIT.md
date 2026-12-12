# DEVSESS2-AUDIT — DEVSESS1 sequence re-validated at current HEAD (static only)

Lane DEVSESS2. Static re-validation only: NO heimdall execution, NO
device execution, NO flashing, NO builds, NO emulation/QEMU in this
lane. Python reads only (`nice -n 10`, ≤60s); git read-only. Scratch
only `tmp/phase-devsess2/`, removed and verified absent at end.

Subject: `DEVSESS1-AUDIT.md` §§0-6 (parser `parsed_int` only,
`F = 4096` `APPLICABLE-4096`, bisect-first `1517568` B).

Sources read live: `DEVSESS1-AUDIT.md`, `PITGATE1-AUDIT.md`,
`WEBPIT3-AUDIT.md`, `BISECT-PROTOCOL.md`, `PHOTO-INTAKE.md`,
`PHONE-READY.md`, `STOCK-READY.md`, `STATUS31-AUDIT.md`,
`TEST-GUIDE.md` (gate lines), `scripts/pit-parse.py`.

## Verdict in one line

`SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (parent `d70cea05a5043b663fe39578218da6fc434b43ac`,
the STATUS31 snapshot HEAD). HEAD moved one commit past STATUS31
(`work: push110 record, status30, assets23/24, tmpimage12, hangsynth27 guide42`),
but `git diff --name-only d70cea05 HEAD -- <all DEVSESS1 sources>`
is empty. Since DEVSESS1 landed (`a44c0df1`), only `STOCK-READY.md`
changed (1 line, GUIDE42 L40 fold); DEVSESS1 is silent on stock/CP/CSC,
so that fold stales no DEVSESS1 token. Execution stays gated
(spec-ready ≠ executed): STATUS31 device-gate — photo outstanding,
PIT dump absent, CP/CSC files missing.

## Token table (DEVSESS1 token → live source → verdict)

| # | DEVSESS1 token (§) | Live source quote | Verdict |
|---|---|---|---|
| 1 | SM-A715F only, battery ≥50%, USB data cable direct, bootloader unlocked (§0) | `BISECT-PROTOCOL.md:58-61` "SM-A715F only (not SM-A716*), bootloader already unlocked (no unlock steps here), battery at least 50%, USB data cable (not charge-only) directly into the computer."; `PHONE-READY.md:5` "Model must be SM-A715F only. Battery at least 50%." | MATCH |
| 2 | Old FD10 screen: Stage 0 photo first, no power-cycle, do not reflash boot10/boot11 (§0) | `PHONE-READY.md:9-12` "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet." / "do not reflash boot10/boot11 just to recreate Stage 0." | MATCH |
| 3 | Power off fully VolDn+Power ~10 s (§0) | `PHONE-READY.md:17-19` "Hold **Volume Down + Power** until off." / "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until it powers off / force-reboots." | MATCH |
| 4 | Download Mode VolDn+Power blue SM-A715F; alt `adb reboot download` from recovery; other screen STOP (§0) | `PHONE-READY.md:20-23` "Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F." / "Alt entry (agent): from recovery `adb reboot download`, then continue only on the blue SM-A715F Download screen."; `BISECT-PROTOCOL.md:179-182` same blue-screen + stop rule | MATCH |
| 5 | Plug USB, tell agent "ready" (§0) | `PHONE-READY.md:24-25` "Plug USB, then tell agent "ready". Use a USB data cable (not charge-only), plugged directly into the computer." | MATCH |
| 6 | `adb --version` + `heimdall version` must answer; `adb absent expected` gloss (§0) | `PHONE-READY.md:27` "Agent first: `adb --version` + `heimdall version` must answer, then `sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash." Literal `adb absent expected` is DEVSESS1-only gloss (binary `adb --version` ≠ device listing in Download Mode); no live source contradicts it | MATCH (gloss) |
| 7 | `heimdall detect` positive only; rc≠0/no device STOP (§0,§6) | `PHONE-READY.md:28,45` "`heimdall detect`" / "No positive `heimdall detect`: stop. Do not retry blindly."; `BISECT-PROTOCOL.md:186-190` "Continue only on a positive detect — stop if it does not detect the phone" | MATCH |
| 8 | Sha verify `c4ff708b…cd5c82` (1517568 B) else STOP (§0) | `PHONE-READY.md:27` (row 6 quote); `BISECT-PROTOCOL.md:17` bisect row `1517568 B` + same sha256 | MATCH |
| 9 | Capture literal `heimdall print-pit > tmp/phase-flash-pit.txt` (§1) | `BISECT-PROTOCOL.md:193` "(`heimdall print-pit > tmp/phase-flash-pit.txt`"; `PHONE-READY.md:29` same literal; `TEST-GUIDE.md:510` same literal; `PITGATE1-AUDIT.md:106` same literal | MATCH |
| 10 | G2: Require print-pit rc 0 + non-empty + `--- Entry #` (§1) | `BISECT-PROTOCOL.md:197` = `PHONE-READY.md:30` = `TEST-GUIDE.md:513`: "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash." | MATCH |
| 11 | Parse literal `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` (§2) | `BISECT-PROTOCOL.md:200`, `PHONE-READY.md:31`, `TEST-GUIDE.md:516` — all that literal | MATCH |
| 12 | Parser rc0: `BOOT raw_token={raw_tok} parsed_int={value}` (§2) | `scripts/pit-parse.py:171` `print(f"BOOT raw_token={raw_tok} parsed_int={value}")`; return 0 at `:175` | MATCH |
| 13 | Parser rc2: `BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int` (§2,§6) | `scripts/pit-parse.py:22-23` "Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2. Binary junk safe." / "Exit: 0 found, 2 not found."; code `:166-169` prints `BOOT-SIZE-NOT-FOUND` (stdout+stderr) and `return 2`, no `parsed_int` printed | MATCH |
| 14 | `parsed_int` only — parser no multiplication/conversion (§2.1) | `PITGATE1-AUDIT.md:26` "The parser performs **no multiplication and no unit conversion**."; `scripts/pit-parse.py:57-69` `labelled_int` + "# block size (e.g. 512) is not partition size"; `TEST-GUIDE.md:522` "(parser does no multiplication/conversion)" | MATCH |
| 15 | `BOOT_bytes = parsed_int × F`; GO iff `BOOT_bytes ≥ img_size` (§2.1) | `PITGATE1-AUDIT.md:61-64` "BOOT_bytes = parsed_int × F (F = stated unit→bytes factor)" / "GO iff BOOT_bytes ≥ img_size"; `TEST-GUIDE.md:522` same formula | MATCH |
| 16 | `F = 4096` `APPLICABLE-4096`; `16384 × 4096 = 67108864` B (§2.2,§3) | `WEBPIT3-AUDIT.md:13-17` "`APPLICABLE-4096`… BOOT = `16384 * 4096` = `67108864` B."; `:191` "16384 * 4096 = 67108864 B"; `TEST-GUIDE.md:528-529` "`APPLICABLE-4096` (type8 UFS sourced)…" / "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B… noted as rejected, not applicable." Literal `F = 4096` is DEVSESS1's operator statement of that factor | MATCH |
| 17 | Gate: image size ≤ BOOT size else STOP — do not flash (§2.2) | `TEST-GUIDE.md:521` "Gate: image size must be ≤ BOOT size else STOP — do not flash."; `PHONE-READY.md:34` "Gate: img size must be ≤ BOOT size else STOP — do not flash."; `PITGATE1-AUDIT.md:142` same TEST-GUIDE form | MATCH |
| 18 | Pristine 1488896 B (class-A only) (§3) | `BISECT-PROTOCOL.md:18` pristine row `1488896 B`; `TEST-GUIDE.md:628,643` `1488896 B` | MATCH |
| 19 | Bisect-first 1517568 B, Stage 1 always first (§3,§4) | `BISECT-PROTOCOL.md:17` "1 — FD2 bisect (test first)"; `:163` "## Stage 1 — FD2 bisect image (always first)"; `PITGATE1-AUDIT.md:200-203` "bisect 1517568 B flashes first (Stage 1 always first)… do not flash it [pristine] first by size alone" | MATCH |
| 20 | boot10 1533952 B proven-fit class (§3) | `BISECT-PROTOCOL.md:27` boot10 row `1533952 B`; `TEST-GUIDE.md:648` "1533952 B … superseded boot10 (proven-fit size class)" | MATCH |
| 21 | Seclog 1542144 B (class-A1 only) (§3) | `BISECT-PROTOCOL.md:19` seclog row (only if FD2 class A1) `1542144 B`; `TEST-GUIDE.md:644` `1542144 B` | MATCH |
| 22 | 1564672 B group oversize, `PIT-BOOT-OVERSIZE` (§3,§6) | `BISECT-PROTOCOL.md:20-26` boot11/boot12/memmaprev/r08rev/r11rev/r09rev/boot12-fd12 all `1564672 B`; `TEST-GUIDE.md:524` "`BOOT_bytes < 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`) for 1564672 B images"; `:654` "⚠ oversize vs 1533952 B" | MATCH |
| 23 | Web `67108864` clears all; rejected `8388608` also clears; measured dump governs (§3) | `WEBPIT3-AUDIT.md:191-200` "16384 * 512 = 8388608 B <- rejected candidate" / "every listed threshold clears under **both** candidates — min candidate 8388608 > max threshold 1564672"; `TEST-GUIDE.md:523,530` "`BOOT_bytes` unknown → STOP all" / "Flash gate STOP pending same-session device print-pit…; web PIT is not a device dump." | MATCH |
| 24 | Flash literal `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (§4) | `BISECT-PROTOCOL.md:221`, `PHONE-READY.md:35`, `TEST-GUIDE.md:464`, `STOCK-READY.md:11` — all that literal | MATCH |
| 25 | Downstream literals pristine/seclog/boot12-fd12 (§4) | `BISECT-PROTOCOL.md:287` `heimdall flash --BOOT out/Mu-a71-boot-pristine.img`; `:452` `heimdall flash --BOOT out/Mu-a71-boot-seclog.img`; `PITGATE1-AUDIT.md:149` `heimdall flash --BOOT out/Mu-a71-boot12-fd12.img` | MATCH |
| 26 | Require rc 0 / `BOOT upload successful`; failure: stop, photograph, report, no blind retry (§4,§6) | `BISECT-PROTOCOL.md:224-227` "Require rc 0 / `BOOT upload successful`… On any failure: stop, photograph whatever the phone shows, report the exact host output. Do not retry blindly." | MATCH |
| 27 | No reboot command G1 after `BOOT upload successful` (§5) | `BISECT-PROTOCOL.md:228` = `PHONE-READY.md:39` = `TEST-GUIDE.md:491`: "After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told." | MATCH |
| 28 | Photo rule whole screen top-to-bottom, no crop, bottom lines matter most (§5) | `BISECT-PROTOCOL.md:99-101` "Photograph the **whole screen, top to bottom, in focus, as soon as it freezes** — the last lines at the bottom matter most."; `PHONE-READY.md:10,37` same rule | MATCH |
| 29 | PHOTO-INTAKE §1/§2/§3 fields (§5) | `PHOTO-INTAKE.md:7-28` §1 flash record (`BOOT-SIZE-NOT-FOUND`, `BOOT upload successful: yes/no`, `img size ≤ BOOT size checked: yes/no/not-checked`), §2 transcription (`MemoryBaseAddress=` line, `Exception at` line), §3 "tick one" (A)/(B)/(C)/(D) | MATCH |
| 30 | §5 sub-branch vocabulary A1/A2/A1a/A1b/B1/B2 + R08/R11/R09 (§5) | `PHOTO-INTAKE.md:41-48` §5 fields A2/A1a/A1b/B1/B2/R08/R11/R09 verbatim; standalone class `(A1)` defined at `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines" and gating seclog at `:428` "only if FD2 class A1". Composite: class vocabulary current; no standalone `(A1)` §5 field label (A1a/A1b fields presuppose upstream A1) | MATCH (composite) |
| 31 | `MemoryBaseAddress` discriminator: DxeMain line ⇒ both GCD passed, earliest full-pass proof (§5) | `BISECT-PROTOCOL.md:124-126` "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒ **both** GCD stages passed (full GCD passed). This is the MemoryBaseAddress line; it is the earliest full-pass proof."; `PHOTO-INTAKE.md:18,26` fields | MATCH |
| 32 | SEC 1-line vs DXE 47-line discriminator (§5) | `PHOTO-INTAKE.md:21` "1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era." (tokens: SEC era, DXE era, 47-line, `Exception at`) | MATCH |
| 33 | Hang recovery after photo: VolDn+Power ~10 s (§5) | `PHONE-READY.md:46-47` "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until power-off"; `BISECT-PROTOCOL.md:254` "After the photo, power off with VolDn+Power for 10 s." | MATCH |
| 34 | Abort branches: parser rc2 / heimdall rc≠0 / oversize / F unknown / sha mismatch / no-download-or-freeze (§6) | `PITGATE1-AUDIT.md:217-223` failure table (parser rc2 "No flash this session", eyeball "does not unlock a PITGATE1 flash… GO needs… parser rc 0 + stated `F`"; unit unstated "do not flash on an unstated conversion"; flash failure / no freeze/UI rows); `BISECT-PROTOCOL.md:209-216` rc2 fallback eyeball-for-report + "img size must be ≤ BOOT size else STOP — do not flash." Note `PHONE-READY.md:32` "`BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size… no abort." reconciled by PITGATE1/DEVSESS1: eyeball for report only, never a flash GO | MATCH (composite) |
| 35 | HEAD/blockers context: STATUS31 snapshot HEAD `d70cea05`; blockers photo+PIT+CP/CSC (§§0-6 spec-ready) | `STATUS31-AUDIT.md:16-17` "HEAD is commit `d70cea05`"; `:242-264` "DEVSESS1 §§0-6 is the spec for the session that would clear items 1-2 — spec ready, **execution gated user+device**, not executed here" + PIT dump absent (`tmp/phase-flash-pit.txt` failed log, 0 Entry #). Current HEAD `b604238` parent is `d70cea05…` (git); relevant-file diff empty (verdict line) | MATCH |
| 36 | STOCK-READY GUIDE42 L40 current; DEVSESS1 silent on stock (§ context) | `STOCK-READY.md:40` "Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix… On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4" — GUIDE42 fold committed @`d70cea05` (STATUS31:C1); DEVSESS1 contains no stock/CP/CSC token to stale | MATCH (context) |

Stale count: 0 core tokens. Two DEVSESS1-only literals are
operator glosses over live composite sources, not drift:
`adb absent expected` (row 6) and `F = 4096` (row 16); row 30's
standalone `(A1)` §5 label absence is likewise pre-existing class
vocabulary (BISECT `(A1)`), not a HEAD-drift stale token. No
`STALE` verbatim token to list; verdict is `SPEC-CURRENT`, not
`SPEC-STALE`.

## Harness

- `scripts/test-devsess2.py` (stdlib only, `nice -n 10` ≤60s):
  asserts tokens in this audit — `67108864`, `1517568`, `1488896`,
  `1533952`, `1542144`, `1564672`, `16384`, `APPLICABLE-4096`,
  `SPEC-CURRENT`, `BOOT_bytes = parsed_int × F`, `parsed_int`,
  `BOOT-SIZE-NOT-FOUND`, `exit 2`, `PIT-BOOT-OVERSIZE`,
  `heimdall print-pit > tmp/phase-flash-pit.txt`,
  `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`,
  `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
  `heimdall detect`, `adb absent expected`, `F = 4096`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`,
  `47-line`, `VolDn+Power`, `~10 s`, `BOOT upload successful`,
  `no reboot command`, `do not flash on an unstated conversion`,
  `b604238`, `d70cea05`, `SLOT-ORDER-PROVEN`. Scratch only
  `tmp/phase-devsess2/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-devsess2/`,
  flips token `67108864` → `67108865` in the copy, runs the same
  asserts against the copy → FAIL rc1 expected; production audit
  untouched.
- Logs: `logs/phase-devsess2-harness.log` (PASS rc0),
  `logs/phase-devsess2-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns and `logs/phase-devsess2-cleanup.log`
  (scratch absent).

Deliverables only: this audit (`DEVSESS2-AUDIT.md`),
`scripts/test-devsess2.py`, `logs/phase-devsess2-*.log`.
No heimdall execution, no device ops, no doc edits in this lane.
