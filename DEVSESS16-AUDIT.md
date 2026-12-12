# DEVSESS16-AUDIT — DEVSESS1 sequence re-validated at current HEAD (static only)

Lane DEVSESS16. Static re-validation only: NO heimdall execution, NO
device execution, NO flashing, NO builds, NO emulation/QEMU in this
lane. Python reads only (`nice -n 10`, ≤60s); git read-only. Scratch
only `tmp/phase-devsess16/`, removed and verified absent at end.

Subject: `DEVSESS1-AUDIT.md` §§0-6 (capture cmd, parser contract,
`F = 4096` `APPLICABLE-4096` `67108864`, bisect-first `1517568` B,
photo discriminators, recovery).

Sources read live: `DEVSESS1-AUDIT.md`, `DEVSESS15-AUDIT.md`
(`SPEC-CURRENT` @`edfd92234d65c254de5f243a84cb297ac6d8d1f9`, short
`edfd922`), `PITGATE14-AUDIT.md` (dump 389B rc2 STOP MATCH, live HEAD
then `de3948362bd730439c2c831342b6714c22606d04`, short `de39483`),
`BISECT3-AUDIT.md` (`SPEC-CURRENT`), `PHOTOREC13-AUDIT.md`
(`PHOTO-CURRENT` @ probe HEAD
`8f8701d67909d456afa73c868cc72b939420fab1`, short `8f8701d`), plus live
`BISECT-PROTOCOL.md`, `PHONE-READY.md`, `TEST-GUIDE.md`,
`PHOTO-INTAKE.md`, `WEBPIT3-AUDIT.md`, `PITGATE1-AUDIT.md`,
`scripts/pit-parse.py` (`logs/phase-devsess16-live.log`). Parser not
re-run this lane (Python reads only); rc2 cited verbatim from PITGATE14.

## Verdict in one line

`SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD
`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (`c10d4bc`, live-probe HEAD).
Since DEVSESS15 (`edfd922`) and PITGATE14 (`de39483`),
`git diff --name-only <prior> HEAD -- <DEVSESS1 core sources>` = empty;
diffs vs `cfdbd53255a7923924e467483b7e52ccb9d1950f` (`cfdbd53`),
`9c3d5ffa410b84f2a90885fe2502bff4c666758b` (`9c3d5ff`),
`091054c9523f6d7ae5a0162f50cc8c838f351d98` (`091054c`),
`be06d14c86055b5476bb9d2747a003d036633f9b` (`be06d14`), `093a3ae`,
`d4e3dd0`, `d658c63`, `ee07a9b`, `4310784`, `af53e40`, `edfd922`,
`de39483`, `8f8701d` and `c10d4bc`
likewise empty over core sources (`logs/phase-devsess16-live.log`;
worktree diff vs HEAD over core also empty).
Execution stays gated (spec-ready ≠ executed): PITGATE14 live dump
still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown
→ STOP all (live re-stat this lane: size 389, `size=389`,
`mtime_ns=1797012606081462440` identical to PITGATE14/DEVSESS15/
PITGATE13/PITGATE12/PITGATE11/PITGATE10, 0 `Entry #` — measured-dump-governs;
parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
= PITPARSE5/PITGATE14 MATCH, 6666 B; PITGATE14 rc=2 verbatim).

## Token table (DEVSESS1 token → live source → verdict)

| # | DEVSESS1 token (§) | Live source quote | Verdict |
|---|---|---|---|
| 1 | SM-A715F only, battery ≥50%, USB data cable direct, bootloader unlocked (§0) | `BISECT-PROTOCOL.md:58-60` "SM-A715F only (not SM-A716*), bootloader already unlocked (no unlock steps here), battery at least 50%, USB data cable (not charge-only) directly into the computer."; `PHONE-READY.md:5` "Model must be SM-A715F only. Battery at least 50%." | MATCH |
| 2 | Old FD10 screen: Stage 0 photo first, no power-cycle, do not reflash boot10/boot11 (§0) | `PHONE-READY.md:9-12` "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet." / "do not reflash boot10/boot11 just to recreate Stage 0." | MATCH |
| 3 | Power off fully VolDn+Power ~10 s (§0) | `PHONE-READY.md:17-19` "Hold **Volume Down + Power** until off." / "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until it powers off / force-reboots." | MATCH |
| 4 | Download Mode VolDn+Power blue SM-A715F; alt `adb reboot download` from recovery; other screen STOP (§0) | `PHONE-READY.md:20-23` "Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F." / "Alt entry (agent): from recovery `adb reboot download`, then continue only on the blue SM-A715F Download screen."; `BISECT-PROTOCOL.md:179-182` same blue-screen + stop rule | MATCH |
| 5 | Plug USB, tell agent "ready" (§0) | `PHONE-READY.md:24-25` "Plug USB, then tell agent "ready". Use a USB data cable (not charge-only), plugged directly into the computer." | MATCH |
| 6 | `adb --version` + `heimdall version` must answer; `adb absent expected` gloss (§0) | `PHONE-READY.md:27` "Agent first: `adb --version` + `heimdall version` must answer, then `sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash." Literal `adb absent expected` is DEVSESS1-only gloss (binary `adb --version` ≠ device listing in Download Mode); no live source contradicts it | MATCH (gloss) |
| 7 | `heimdall detect` positive only; rc≠0/no device STOP (§0,§6) | `PHONE-READY.md:28,45` "`heimdall detect`" / "No positive `heimdall detect`: stop. Do not retry blindly."; `BISECT-PROTOCOL.md:186-190` "Continue only on a positive detect — stop if it does not detect the phone" | MATCH |
| 8 | Sha verify `c4ff708b…cd5c82` (1517568 B) else STOP (§0) | `PHONE-READY.md:27` (row 6 quote); `BISECT-PROTOCOL.md:17` bisect row `1517568 B` + same sha256; live `out/` sha this lane `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (`logs/phase-devsess16-live.log`) | MATCH |
| 9 | Capture literal `heimdall print-pit > tmp/phase-flash-pit.txt` (§1) | `BISECT-PROTOCOL.md:193` "(`heimdall print-pit > tmp/phase-flash-pit.txt`"; `PHONE-READY.md:29` same literal; `TEST-GUIDE.md:510` same literal; `PITGATE1-AUDIT.md:106` same literal | MATCH |
| 10 | G2: Require print-pit rc 0 + non-empty + `--- Entry #` (§1) | `BISECT-PROTOCOL.md:197` = `PHONE-READY.md:30` = `TEST-GUIDE.md:513`: "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash." | MATCH |
| 11 | Parse literal `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` (§2) | `BISECT-PROTOCOL.md:200`, `PHONE-READY.md:31`, `TEST-GUIDE.md:516` — all that literal | MATCH |
| 12 | Parser rc0: `BOOT raw_token={raw_tok} parsed_int={value}` (§2) | `scripts/pit-parse.py:171` `print(f"BOOT raw_token={raw_tok} parsed_int={value}")`; return 0 at `:175` | MATCH |
| 13 | Parser rc2: `BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int` (§2,§6) | `scripts/pit-parse.py:22-23` "Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2. Binary junk safe." / "Exit: 0 found, 2 not found."; code `:166-169` prints `BOOT-SIZE-NOT-FOUND` and `return 2`, no `parsed_int`. Live: PITGATE14 rc=2 on 389B dump (row 35) | MATCH |
| 14 | `parsed_int` only — parser no multiplication/conversion (§2.1) | `PITGATE1-AUDIT.md:26` "The parser performs **no multiplication and no unit conversion**."; `scripts/pit-parse.py:69` "# block size (e.g. 512) is not partition size"; `TEST-GUIDE.md:522` "(parser does no multiplication/conversion)" | MATCH |
| 15 | `BOOT_bytes = parsed_int × F`; GO iff `BOOT_bytes ≥ img_size` (§2.1) | `PITGATE1-AUDIT.md:62` "BOOT_bytes = parsed_int × F (F = stated unit→bytes factor)"; `TEST-GUIDE.md:522` same formula | MATCH |
| 16 | `F = 4096` `APPLICABLE-4096`; `16384 × 4096 = 67108864` B (§2.2,§3) | `WEBPIT3-AUDIT.md:13,17` "`APPLICABLE-4096`…" / "BOOT = `16384 * 4096` = `67108864` B."; `TEST-GUIDE.md:528-529` "`APPLICABLE-4096` (type8 UFS sourced)…" / "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B… noted as rejected, not applicable." Literal `F = 4096` is DEVSESS1's operator statement of that factor | MATCH |
| 17 | Gate: image size ≤ BOOT size else STOP — do not flash (§2.2) | `TEST-GUIDE.md:521` "Gate: image size must be ≤ BOOT size else STOP — do not flash."; `PHONE-READY.md:34` "Gate: img size must be ≤ BOOT size else STOP — do not flash."; `BISECT-PROTOCOL.md:63` "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash." | MATCH |
| 18 | Pristine 1488896 B (class-A only) (§3) | `BISECT-PROTOCOL.md:18` pristine row `1488896 B`; live `out/` stat 1488896 (this lane, `logs/phase-devsess16-live.log`) | MATCH |
| 19 | Bisect-first 1517568 B, Stage 1 always first (§3,§4) | `BISECT-PROTOCOL.md:17` "1 — FD2 bisect (test first)"; `:163` "## Stage 1 — FD2 bisect image (always first)"; `:219` "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse)."; live `out/` stat 1517568 | MATCH |
| 20 | boot10 1533952 B proven-fit class (§3) | `BISECT-PROTOCOL.md:27` boot10 row `1533952 B`; `TEST-GUIDE.md:524` boot10 proven-fit class | MATCH |
| 21 | Seclog 1542144 B (class-A1 only) (§3) | `BISECT-PROTOCOL.md:19` seclog row (only if FD2 class A1) `1542144 B`; live stat 1542144 | MATCH |
| 22 | 1564672 B group oversize, `PIT-BOOT-OVERSIZE` (§3,§6) | `BISECT-PROTOCOL.md:20-26` boot11/boot12/memmaprev/r08rev/r11rev/r09rev/boot12-fd12 all `1564672 B`; `TEST-GUIDE.md:524` "`BOOT_bytes < 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`) for 1564672 B images" | MATCH |
| 23 | Web `67108864` clears all; rejected `8388608` also clears; measured dump governs (§3) | `WEBPIT3-AUDIT.md:17-18,144-146` "BOOT = `67108864` B" / rejected 512B candidate; `TEST-GUIDE.md:523,530` "`BOOT_bytes` unknown → STOP all" / "Flash gate STOP pending same-session device print-pit…; web PIT is not a device dump."; `PITGATE14-AUDIT.md:17-21` same measured-dump-governs rule | MATCH |
| 24 | Flash literal `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (§4) | `BISECT-PROTOCOL.md:221`, `PHONE-READY.md:35`, `TEST-GUIDE.md:464` — all that literal | MATCH |
| 25 | Downstream literals pristine/seclog (§4) | `BISECT-PROTOCOL.md:287` `heimdall flash --BOOT out/Mu-a71-boot-pristine.img`; `:452` `heimdall flash --BOOT out/Mu-a71-boot-seclog.img` | MATCH |
| 26 | Require rc 0 / `BOOT upload successful`; failure: stop, photograph, report, no blind retry (§4,§6) | `BISECT-PROTOCOL.md:224-227` "Require rc 0 / `BOOT upload successful`… On any failure: stop, photograph whatever the phone shows, report the exact host output. Do not retry blindly." | MATCH |
| 27 | No reboot command G1 after `BOOT upload successful` (§5) | `BISECT-PROTOCOL.md:228` = `PHONE-READY.md:39`: "After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told." | MATCH |
| 28 | Photo rule whole screen top-to-bottom, no crop, bottom lines matter most (§5) | `BISECT-PROTOCOL.md:99-101` "Photograph the **whole screen, top to bottom, in focus, as soon as it freezes** — the last lines at the bottom matter most."; `PHONE-READY.md:10,37` same rule | MATCH |
| 29 | PHOTO-INTAKE §1/§2/§3 fields (§5) | `PHOTO-INTAKE.md:7-28` §1 flash record (`BOOT-SIZE-NOT-FOUND`, `BOOT upload successful: yes/no`, `img size ≤ BOOT size checked: yes/no/not-checked`), §2 transcription (`MemoryBaseAddress=` line, `Exception at` line), §3 "tick one" (A)/(B)/(C)/(D); 48 lines live, sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` = PHOTOREC13 `PHOTO-CURRENT` | MATCH |
| 30 | §5 sub-branch vocabulary A1/A2/A1a/A1b/B1/B2 + R08/R11/R09 (§5) | `PHOTO-INTAKE.md:41-48` §5 fields A2/A1a/A1b/B1/B2/R08/R11/R09 verbatim; standalone class `(A1)` defined at `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines". Composite: class vocabulary current; no standalone `(A1)` §5 field label (A1a/A1b fields presuppose upstream A1) — `PHOTOREC13-AUDIT.md` MISSING #2, not stale | MATCH (composite) |
| 31 | `MemoryBaseAddress` discriminator: DxeMain line ⇒ both GCD passed, earliest full-pass proof (§5) | `BISECT-PROTOCOL.md:124-126` "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒ **both** GCD stages passed (full GCD passed). This is the MemoryBaseAddress line; it is the earliest full-pass proof."; `PHOTO-INTAKE.md:18,26` fields | MATCH |
| 32 | SEC 1-line vs DXE 47-line discriminator (§5) | `PHOTO-INTAKE.md:21` "1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era." (tokens: SEC era, DXE era, 47-line, `Exception at`) | MATCH |
| 33 | Hang recovery after photo: VolDn+Power ~10 s (§5) — recovery token | `PHONE-READY.md:46-47` "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until power-off"; `BISECT-PROTOCOL.md:254` "After the photo, power off with VolDn+Power for 10 s." Recovery context unchanged: `PHONE-READY.md:50` "Recovery and Download Mode remain reachable."; `BISECT-PROTOCOL.md:70-72` "The recovery partition is not touched by a `--BOOT` flash and Download Mode entry remains available" | MATCH |
| 34 | Abort branches: parser rc2 / heimdall rc≠0 / oversize / F unknown / sha mismatch / no-download-or-freeze (§6) | `PITGATE1-AUDIT.md:217-223` failure table (parser rc2 "No flash this session", eyeball "does not unlock a PITGATE1 flash… GO needs… parser rc 0 + stated `F`"; unit unstated "do not flash on an unstated conversion"); `BISECT-PROTOCOL.md:209-216` rc2 fallback eyeball-for-report + "img size must be ≤ BOOT size else STOP — do not flash." Note `PHONE-READY.md:32` "`BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size… no abort." reconciled by PITGATE1/DEVSESS1: eyeball for report only, never a flash GO | MATCH (composite) |
| 35 | HEAD/blockers context: PITGATE14 dump 389B rc2 STOP, parser MATCH (§§0-6 spec-ready, execution gated) | `PITGATE14-AUDIT.md:17-21` "live dump is still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all"; `:25-40` live dump `size=389 mtime_ns=1797012606081462440`, rc=2 stdout/stderr; `:54-64` live parser sha `d3ed18c8…271b572` MATCHes `PITPARSE5-AUDIT.md`. Live re-stat this lane: dump 389B `size=389` `mtime_ns=1797012606081462440` = PITGATE14 value, 0 `Entry #` (`logs/phase-devsess16-live.log`); parser sha256 full `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) = PITPARSE5/PITGATE14 | MATCH |
| 36 | Since DEVSESS15: no DEVSESS1-source diff to `c10d4bc`; DEVSESS1 silent on stock/AP-present (§ context) | `BISECT-PROTOCOL.md:62` "stock AP present (`AP-PRESENT: YES`)"; `:68-69` "is **present / locally now (5853721210 B)**" (split lines 68-69); `:74-75` "until stock / BOOT is restored from the AP file" (543 lines, sha256 `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585` = BISECT3 `SPEC-CURRENT`). `PHONE-READY.md:48-51` "`AP-PRESENT: YES`" / "It is present locally now (5853721210 B)" / `SUPPLY-SOURCE-FOUND` / "Recovery and Download Mode remain reachable." DEVSESS1 contains no stock/CP/CSC/AP-present token to stale; `git diff edfd922..HEAD` over DEVSESS1 core sources = empty (this lane); same vs `cfdbd53`, `9c3d5ff`, `091054c`, `be06d14`, `093a3ae`, `d4e3dd0`, `d658c63`, `de39483`, `4310784`, `af53e40`, `8f8701d`, `c10d4bc`; PHOTOREC13 `PHOTO-CURRENT` sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` unchanged | MATCH (context) |

Stale count: 0 DEVSESS1 core tokens. Two DEVSESS1-only literals are
operator glosses over live composite sources, not drift:
`adb absent expected` (row 6) and `F = 4096` (row 16); row 30's
standalone `(A1)` §5 label absence is likewise pre-existing class
vocabulary (BISECT `(A1)`, `PHOTOREC13-AUDIT.md` MISSING #2), not a
HEAD-drift stale token. No `STALE` DEVSESS1 token to list; verdict
is `SPEC-CURRENT`, not `SPEC-STALE`.

## STALE search (verbatim)

| Candidate (verbatim) | Live status | DEVSESS1 impact |
|---|---|---|
| `is **not` + `present locally yet**` (`BISECT-PROTOCOL.md:68-69` pre-GUIDE45) | ABSENT from `BISECT-PROTOCOL.md` live (count 0 this lane, `logs/phase-devsess16-live.log`; split-line `present locally now (5853721210 B)` at `:68-69`). Flagged verbatim in DEVSESS3:91 and ruled RESOLVED by GUIDE45/`BISECT3-AUDIT.md` (`SPEC-CURRENT`). NOT a DEVSESS1 token | None — DEVSESS1 never quoted it |
| `It is not present locally yet` (pre-GUIDE44 PHONE-READY step 7) | ABSENT from `PHONE-READY.md` (count 0 this lane; replaced by `It is present locally now (5853721210 B)` at `:50`) | None — DEVSESS1 never quoted it; step 7 is outside §§0-6 |
| `AP_A715FXXSBDXB1_…_MULTI_CERT.tar.md5.zip` (non-meta AP name, `TEST-GUIDE.md:540`) | Still live in `TEST-GUIDE.md` §3 Downloads (via BISECT3); PHONE-READY `:49` and BISECT `:67` carry the `_meta_OS13` form. Outside BISECT/DEVSESS1 scope (BISECT3 rows) | Context only — DEVSESS1 quotes no AP filename; does not flip `SPEC-CURRENT` |
| Gate loosening (BOOT `≤` gate / STOP lines removed since DEVSESS15) | NO — `PHONE-READY.md:34,42`, `TEST-GUIDE.md:521`, `BISECT-PROTOCOL.md:63,219,541` ≤ STOP lines intact (rows 17, 34); DEVSESS1 core sources diff vs `edfd922` empty this lane | None |
| `fd12` in `PHOTO-INTAKE.md` §5 (dedicated field) | 0× live (this lane); `PHOTOREC13-AUDIT.md` MISSING #1, `PHOTO-CURRENT` unchanged | None — DEVSESS1 §5 records fd12 via generic §1/§2/§3; no DEVSESS1 token staled |

## Harness

- `scripts/test-devsess16.py` (stdlib only, `nice -n 10` ≤60s):
  asserts tokens in this audit — `67108864`, `1517568`, `1488896`,
  `1533952`, `1542144`, `1564672`, `16384`, `APPLICABLE-4096`,
  `SPEC-CURRENT`, `PHOTO-CURRENT`,
  `BOOT_bytes = parsed_int × F`, `parsed_int`, `BOOT-SIZE-NOT-FOUND`,
  `exit 2`, `PIT-BOOT-OVERSIZE`,
  `heimdall print-pit > tmp/phase-flash-pit.txt`,
  `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`,
  `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
  `heimdall detect`, `adb absent expected`, `F = 4096`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`,
  `47-line`, `VolDn+Power`, `~10 s`, `BOOT upload successful`,
  `no reboot command`, `do not flash on an unstated conversion`,
  `cfdbd53`, `9c3d5ff`, `091054c`, `be06d14`, `093a3ae`, `d4e3dd0`,
  `d658c63`, `ee07a9b`, `4310784`, `af53e40`, `edfd922`, `de39483`,
  `8f8701d`, `c10d4bc`,
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`,
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`,
  `be06d14c86055b5476bb9d2747a003d036633f9b`,
  `093a3aec29c966d0f660da13fcca2df228e27078`,
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76`,
  `d658c63bb6397e1021b272e12fea61d62c19354b`,
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`,
  `43107844183c2db253e5dc80dbba13461bbedc7f`,
  `af53e403713e7e749e434890088656a83caba748`,
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9`,
  `de3948362bd730439c2c831342b6714c22606d04`,
  `8f8701d67909d456afa73c868cc72b939420fab1`,
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`,
  `389B`, `size=389`, `mtime_ns=1797012606081462440`, full parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
  `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`,
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`,
  `AP-PRESENT: YES`, `present locally yet`,
  `RESOLVED`, `measured-dump-governs`, `PITGATE14`, `PITGATE13`,
  `PHOTOREC13`, `PHOTOREC12`, `BISECT3`, `DEVSESS15`, `DEVSESS14`,
  `tmp/phase-devsess16/`, `test-devsess16`. Scratch only
  `tmp/phase-devsess16/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-devsess16/`,
  flips token `67108864` → `67108865` in the copy, runs the same
  asserts against the copy → FAIL rc1 expected; production audit
  untouched.
- Logs: `logs/phase-devsess16-live.log` (git HEAD/diff + read-only
  stat/sha/token probe),
  `logs/phase-devsess16-harness.log` (PASS rc0),
  `logs/phase-devsess16-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns and `logs/phase-devsess16-cleanup.log`
  (scratch absent).

Deliverables only: this audit (`DEVSESS16-AUDIT.md`),
`scripts/test-devsess16.py`, `logs/phase-devsess16-*.log`.
No heimdall execution, no device ops, no doc edits in this lane.
