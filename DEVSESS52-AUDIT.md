# DEVSESS52-AUDIT — DEVSESS1 sequence re-validated at current HEAD (static only)

Lane DEVSESS52. Static re-validation only: NO heimdall execution, NO
device execution, NO flashing, NO builds, NO emulation/QEMU ever in
this lane. Python reads only (`nice -n 10`, ≤60s); git read-only.
Scratch only `tmp/phase-devsess52/`, removed and verified absent at end.

Subject: `DEVSESS1-AUDIT.md` §§0-6 (capture cmd, parser contract,
`F = 4096` `APPLICABLE-4096` `67108864`, bisect-first `1517568` B,
photo discriminators, recovery).

Sources read live: `DEVSESS1-AUDIT.md`, `DEVSESS51-AUDIT.md`
(`SPEC-CURRENT` @`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`, short
`c9a00b1`), `PITGATE49-AUDIT.md` (dump 389B rc2 STOP MATCH @ live
snapshot HEAD `b05a20147283bc93b26ea093abdf3135f4655439`, short
`b05a201`), `BISECT3-AUDIT.md` (`SPEC-CURRENT` @
`3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, short `3e1bd6f`),
`PHOTOREC49-AUDIT.md` (`PHOTO-CURRENT`),
plus live `BISECT-PROTOCOL.md`, `PHONE-READY.md`, `TEST-GUIDE.md`,
`PHOTO-INTAKE.md`, `WEBPIT3-AUDIT.md`, `PITGATE1-AUDIT.md`,
`scripts/pit-parse.py` (`logs/phase-devsess52-live.log`,
`logs/phase-devsess52-git.log`).
Parser not re-run this lane (Python reads only); rc2 cited verbatim
from PITGATE49.

## Verdict in one line

`SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD
`084b8602c93b7afb3c05d294901737e15c15b150` (`084b860`, snapshot at
probe; concurrent sibling commits may advance HEAD, core diffs below
bind to this snapshot).
Diff vs `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (`c9a00b1`, DEVSESS51 probe HEAD),
vs `b05a20147283bc93b26ea093abdf3135f4655439` (`b05a201`, PITGATE49 probe HEAD),
vs `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (`22f5a82`, DEVSESS50 probe HEAD),
vs `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (`954e2cf`, PITGATE48/STOCKSESS52 probe HEAD),
vs `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (`31625b1`, PHOTOREC48 probe HEAD),
vs `78804753edcc5090b748c4ad85ee2f88d1893a62` (`7880475`, DEVSESS49 probe HEAD),
vs `5a9f9a653b970576cb4b732a6039686bdcc1090d` (`5a9f9a6`),
vs `1c025a60d27608f4427fccb4072dd4f9fe483401` (`1c025a6`, PHOTOREC46 probe HEAD),
vs `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (`83b26d7`, DEVSESS48 probe HEAD),
vs `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (`2651c07`, PHOTOREC45 probe HEAD),
vs `052739acc5e0033be362b0cd9f55ceedf240a307` (`052739a`, STOCKSESS49 probe HEAD),
vs `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (`1e2bc1a`, DEVSESS47 probe HEAD),
vs `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (`c4c2eed`, PHOTOREC44 probe HEAD),
vs `efb36023bb45727d245b83479d39736c3a5250cd` (`efb3602`, DEVSESS46 probe HEAD),
vs `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (`3e1bd6f`, BISECT3 HEAD),
vs `02b8b911b30f575552769d24127ce2cc0b00c618` (`02b8b91`, PHOTOREC43 probe HEAD),
vs `093a3aec29c966d0f660da13fcca2df228e27078` (`093a3ae`, OUTCOMERC7 probe HEAD)
over DEVSESS1 core sources = empty (0 B each for the diffs run this lane,
`logs/phase-devsess52-live.log`, `logs/phase-devsess52-git.log`); worktree-vs-HEAD over core empty.
Execution stays gated (spec-ready ≠ executed): PITGATE49 live dump
still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown
→ STOP all (live re-stat this lane: size 389,
`mtime_ns=1797012606081462440` identical to PITGATE49/DEVSESS51,
0 `Entry #` — measured-dump-governs; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
= PITPARSE5/PITGATE49 MATCH, 6666 B; PITGATE49 rc=2 verbatim).

## Token table (DEVSESS1 token → live source → verdict)

| # | DEVSESS1 token (§) | Live source quote | Verdict |
|---|---|---|---|
| 1 | SM-A715F only, battery ≥50%, USB data cable direct, bootloader unlocked (§0) | `BISECT-PROTOCOL.md:58` "SM-A715F only (not SM-A716*), bootloader" (continuation `already unlocked…, battery at least 50%, USB data cable (not charge-only) directly into the computer.`); `PHONE-READY.md:5` "Model must be SM-A715F only. Battery at least 50%." | MATCH |
| 2 | Old FD10 screen: Stage 0 photo first, no power-cycle, do not reflash boot10/boot11 (§0) | `PHONE-READY.md:9` "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet."; `:12` "Rule: do not reflash boot10/boot11 just to recreate Stage 0." | MATCH |
| 3 | Power off fully VolDn+Power ~10 s (§0) | `PHONE-READY.md:17-19` "Hold **Volume Down + Power** until off." / "hold Volume Down + Power ~10 s (VolDn+Power for / 10 seconds) until it powers off" | MATCH |
| 4 | Download Mode VolDn+Power blue SM-A715F; alt `adb reboot download` from recovery; other screen STOP (§0) | `PHONE-READY.md:20-23` "Hold Volume Down + Power until the / warning screen — the blue Download Mode screen showing model / SM-A715F. If another screen shows, stop and tell the agent." / "Alt entry (agent): from recovery `adb reboot download`, then continue only on the blue SM-A715F Download screen." | MATCH |
| 5 | Plug USB, tell agent "ready" (§0) | `PHONE-READY.md:24-25` "**Plug USB, then tell agent "ready".** Use a USB data cable (not / charge-only), plugged directly into the computer." | MATCH |
| 6 | `adb --version` + `heimdall version` must answer; `adb absent expected` gloss (§0) | `PHONE-READY.md:27` "Agent first: `adb --version` + `heimdall version` must answer, then `sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash." Literal `adb absent expected` is DEVSESS1-only gloss (binary `adb --version` ≠ device listing in Download Mode); no live source contradicts it | MATCH (gloss) |
| 7 | `heimdall detect` positive only; rc≠0/no device STOP (§0,§6) | `PHONE-READY.md:28,45` "`heimdall detect`" / "No positive `heimdall detect`: stop. Do not retry blindly."; `BISECT-PROTOCOL.md:186,189-190` "`heimdall detect`" / "Continue only on a positive detect — stop if it does not detect the phone" | MATCH |
| 8 | Sha verify `c4ff708b…cd5c82` (1517568 B) else STOP (§0) | `PHONE-READY.md:27` (row 6 quote); `BISECT-PROTOCOL.md:17` bisect row `1517568 B` + same sha256; live `out/` sha this lane `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (`logs/phase-devsess52-live.log`) | MATCH |
| 9 | Capture literal `heimdall print-pit > tmp/phase-flash-pit.txt` (§1) | `BISECT-PROTOCOL.md:193` "(`heimdall print-pit > tmp/phase-flash-pit.txt`…"; `TEST-GUIDE.md:510` same literal; `PHONE-READY.md:29` same literal | MATCH |
| 10 | G2: Require print-pit rc 0 + non-empty + `--- Entry #` (§1) | `BISECT-PROTOCOL.md:197`: "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash." | MATCH |
| 11 | Parse literal `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` (§2) | `BISECT-PROTOCOL.md:200` "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt" | MATCH |
| 12 | Parser rc0: `BOOT raw_token={raw_tok} parsed_int={value}` (§2) | `scripts/pit-parse.py:171` `print(f"BOOT raw_token={raw_tok} parsed_int={value}")` | MATCH |
| 13 | Parser rc2: `BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int` (§2,§6) | `scripts/pit-parse.py:22` "Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2. Binary junk safe."; code `:156-157` prints `BOOT-SIZE-NOT-FOUND` and `return 2`, no `parsed_int`. Live: PITGATE49 rc=2 on 389B dump (row 35) | MATCH |
| 14 | `parsed_int` only — parser no multiplication/conversion (§2.1) | `PITGATE1-AUDIT.md:26` "The parser performs **no multiplication and no unit conversion**."; `scripts/pit-parse.py:69` "return None  # block size (e.g. 512) is not partition size"; `TEST-GUIDE.md:522` "(parser does no multiplication/conversion)" | MATCH |
| 15 | `BOOT_bytes = parsed_int × F`; GO iff `BOOT_bytes ≥ img_size` (§2.1) | `PITGATE1-AUDIT.md:62` "BOOT_bytes = parsed_int × F        (F = stated unit→bytes factor)"; `TEST-GUIDE.md:522` "BOOT_bytes = parsed_int × F (F = stated unit→bytes factor; parser does no multiplication/conversion)." | MATCH |
| 16 | `F = 4096` `APPLICABLE-4096`; `16384 × 4096 = 67108864` B (§2.2,§3) | `WEBPIT3-AUDIT.md:13,17` "`APPLICABLE-4096`: the 4096B rule's stated condition…" / "BOOT = `16384 * 4096` = `67108864` B."; `TEST-GUIDE.md:528-529` "`APPLICABLE-4096` (type8 UFS sourced)…" / "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B… noted as rejected, not applicable." Literal `F = 4096` is DEVSESS1's operator statement of that factor | MATCH |
| 17 | Gate: image size ≤ BOOT size else STOP — do not flash (§2.2) | `TEST-GUIDE.md:521` "Gate: image size must be ≤ BOOT size else STOP — do not flash."; `BISECT-PROTOCOL.md:63` "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash." | MATCH |
| 18 | Pristine 1488896 B (class-A only) (§3) | `BISECT-PROTOCOL.md:18` pristine row `1488896 B`; live `out/` stat 1488896 (this lane, `logs/phase-devsess52-live.log`) | MATCH |
| 19 | Bisect-first 1517568 B, Stage 1 always first (§3,§4) | `BISECT-PROTOCOL.md:17` "1 — FD2 bisect (test first)" `1517568 B`; `:163` "## Stage 1 — FD2 bisect image (always first)"; `:219` "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse)."; live `out/` stat 1517568 | MATCH |
| 20 | boot10 1533952 B proven-fit class (§3) | `BISECT-PROTOCOL.md:27` boot10 row `1533952 B`; live stat 1533952 (`out/Mu-a71-boot10.img`) | MATCH |
| 21 | Seclog 1542144 B (class-A1 only) (§3) | `BISECT-PROTOCOL.md:19` seclog row (only if FD2 class A1) `1542144 B`; live stat 1542144 | MATCH |
| 22 | 1564672 B group oversize, `PIT-BOOT-OVERSIZE` (§3,§6) | `BISECT-PROTOCOL.md:20-26` boot11/boot12/memmaprev/r08rev/r11rev/r09rev/boot12-fd12 all `1564672 B`; `TEST-GUIDE.md:524` "`BOOT_bytes < 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`) for 1564672 B images" | MATCH |
| 23 | Web `67108864` clears all; rejected `8388608` also clears; measured dump governs (§3) | `WEBPIT3-AUDIT.md:17` "BOOT = `67108864` B"; `TEST-GUIDE.md:523,530` "`BOOT_bytes` unknown → STOP all" / "Flash gate STOP pending same-session device print-pit…; web PIT is not a device dump."; `PITGATE49-AUDIT.md:19-21` "Web BOOT `67108864` clears every candidate size arithmetically but does not govern — measured-dump-governs rule" | MATCH |
| 24 | Flash literal `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (§4) | `BISECT-PROTOCOL.md:221` "heimdall flash --BOOT out/Mu-a71-boot-bisect.img" | MATCH |
| 25 | Downstream literals pristine/seclog (§4) | `BISECT-PROTOCOL.md:287,452` "heimdall flash --BOOT out/Mu-a71-boot-pristine.img" / "heimdall flash --BOOT out/Mu-a71-boot-seclog.img" (live probe this lane, `logs/phase-devsess52-live.log`) | MATCH |
| 26 | Require rc 0 / `BOOT upload successful`; failure: stop, photograph, report, no blind retry (§4,§6) | `BISECT-PROTOCOL.md:224-227` "Require rc 0 / `BOOT upload successful` (device reboots after, per the FD10 flash). On any failure: stop, photograph whatever the phone shows, report the exact host output. Do not retry blindly." | MATCH |
| 27 | No reboot command G1 after `BOOT upload successful` (§5) | `BISECT-PROTOCOL.md:228`: "After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen…" | MATCH |
| 28 | Photo rule whole screen top-to-bottom, no crop, bottom lines matter most (§5) | `BISECT-PROTOCOL.md:99-101` "Photograph the **whole screen, top to bottom, in / focus, as soon as it freezes** — the last lines at the bottom matter most."; `PHOTO-INTAKE.md:4-5` "Photo rule: whole screen, top to bottom, in focus, no crop. Bottom lines matter most." | MATCH |
| 29 | PHOTO-INTAKE §1/§2/§3 fields (§5) | `PHOTO-INTAKE.md:10,12,18,19` §1 `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size checked: yes/no/not-checked`, §2 `MemoryBaseAddress=` line, `Exception at` line; 48 lines live, sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` = PHOTOREC49 `PHOTO-CURRENT` | MATCH |
| 30 | §5 sub-branch vocabulary A1/A2/A1a/A1b/B1/B2 + R08/R11/R09 (§5) | `PHOTO-INTAKE.md:41-48` §5 fields A2/A1a/A1b/B1/B2/R08/R11/R09 verbatim (PHOTOREC49 rows 6-7); standalone class `(A1)` defined at `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines (MemoryBaseAddress)". Composite: no standalone `(A1)` §5 field label — `PHOTOREC49-AUDIT.md` MISSING #2, not stale | MATCH (composite) |
| 31 | `MemoryBaseAddress` discriminator: DxeMain line ⇒ both GCD passed, earliest full-pass proof (§5) | `BISECT-PROTOCOL.md:124-126` "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒ **both** GCD stages passed (full GCD passed). This is the MemoryBaseAddress line; it is the earliest full-pass proof."; `PHOTO-INTAKE.md:18` field | MATCH |
| 32 | SEC 1-line vs DXE 47-line discriminator (§5) | `PHOTO-INTAKE.md:21` "1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era." (tokens: SEC era, DXE era, 47-line, `Exception at`) | MATCH |
| 33 | Hang recovery after photo: VolDn+Power ~10 s (§5) — recovery token | `PHONE-READY.md:46-47` "hold Volume Down + Power ~10 s / (VolDn+Power for 10 seconds) until power-off"; `BISECT-PROTOCOL.md:254` "After the photo, power off with VolDn+Power for 10 s." Recovery context: `PHONE-READY.md:50` "Recovery and Download Mode remain reachable." | MATCH |
| 34 | Abort branches: parser rc2 / heimdall rc≠0 / oversize / F unknown / sha mismatch / no-download-or-freeze (§6) | `BISECT-PROTOCOL.md:206` "do not flash on an unstated conversion"; `:209-212` parser-rc2 eyeball fallback "for the report" (record raw file, eyeball BOOT size line; GO still needs rc 0 + stated `F` per DEVSESS1 §6 / `TEST-GUIDE.md:523` "`BOOT_bytes` unknown → STOP all"); `PHONE-READY.md:32-33` eyeball-for-report, then "do not flash on an unstated conversion" (DEVSESS51 row 34 composite, unchanged) | MATCH (composite) |
| 35 | HEAD/blockers context: PITGATE49 dump 389B rc2 STOP MATCH, parser MATCH (§§0-6 spec-ready, execution gated) | `PITGATE49-AUDIT.md:17-21` "live dump is still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all"; `:28` "`size=389 mtime_ns=1797012606081462440`"; `:37-39` `rc=2` `stdout='BOOT-SIZE-NOT-FOUND\n'`; `:54-58` live parser sha `d3ed18c8…271b572` MATCHes `PITPARSE5-AUDIT.md`. Live re-stat this lane: dump 389B `size=389` `mtime_ns=1797012606081462440` = PITGATE49 value, 0 `Entry #` (`logs/phase-devsess52-live.log`); parser sha256 full `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) = PITPARSE5/PITGATE49 | MATCH |
| 36 | Since DEVSESS51: no DEVSESS1-source diff to `084b860`; DEVSESS1 silent on stock/AP-present (§ context) | `BISECT-PROTOCOL.md:62` "stock AP present (`AP-PRESENT: YES`)"; `:68-69` "is **present / locally now (5853721210 B)**" (543 lines, sha256 `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585` = BISECT3 `SPEC-CURRENT`). `PHONE-READY.md:48-50` "`AP-PRESENT: YES`" / "It is present locally now (5853721210 B)" / "Recovery and Download Mode remain reachable." DEVSESS1 contains no stock/CP/CSC/AP-present token to stale (live count `present locally`=0, `AP-PRESENT`=0, `stock`=0 this lane); `git diff 084b860..HEAD` snapshot / `c9a00b1..HEAD` / `b05a201..HEAD` / `22f5a82..HEAD` / `954e2cf..HEAD` / `31625b1..HEAD` / `7880475..HEAD` / `5a9f9a6..HEAD` / `1c025a6..HEAD` / `83b26d7..HEAD` / `2651c07..HEAD` / `052739a..HEAD` / `1e2bc1a..HEAD` / `c4c2eed..HEAD` / `efb3602..HEAD` / `3e1bd6f..HEAD` / `02b8b91..HEAD` / `093a3ae..HEAD` over DEVSESS1 core sources = empty (0 bytes each this lane, `logs/phase-devsess52-git.log`); PHOTOREC49 `PHOTO-CURRENT` sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` unchanged | MATCH (context) |

Stale count: 0 DEVSESS1 core tokens. Two DEVSESS1-only literals are
operator glosses over live composite sources, not drift:
`adb absent expected` (row 6) and `F = 4096` (row 16); row 30's
standalone `(A1)` §5 label absence is likewise pre-existing class
vocabulary (BISECT `(A1)`, `PHOTOREC49-AUDIT.md` MISSING #2), not a
HEAD-drift stale token. No `STALE` DEVSESS1 token to list; verdict
is `SPEC-CURRENT`, not `SPEC-STALE`.

## STALE search (verbatim)

| Candidate (verbatim) | Live status | DEVSESS1 impact |
|---|---|---|
| `is **not` + `present locally yet**` (`BISECT-PROTOCOL.md:68-69` pre-GUIDE45) | ABSENT from `BISECT-PROTOCOL.md` live (normalized count 0 this lane, `logs/phase-devsess52-git.log`; split-line `present locally now (5853721210 B)` at `:68-69`). Flagged verbatim in DEVSESS3:91 and ruled RESOLVED by GUIDE45/`BISECT3-AUDIT.md` (`SPEC-CURRENT`) | None — DEVSESS1 never quoted it |
| `It is not present locally yet` (pre-GUIDE44 PHONE-READY step 7) | ABSENT from `PHONE-READY.md` (normalized count 0 this lane; replaced by `It is present locally now (5853721210 B)` at `:50`) | None — DEVSESS1 never quoted it; step 7 is outside §§0-6 |
| `stock AP is absent:` + `not present locally yet` (`TEST-GUIDE.md:450-453`) | LIVE verbatim in `TEST-GUIDE.md` "**BOOT overwrite risk — stock AP is absent:**" / "is **not present locally / yet**" (split lines, count `stock AP is absent` = 1, normalized `present locally yet` = 1 this lane). Pre-existing context class ruled in `BISECT3-AUDIT.md` (TEST-GUIDE AP-absent prose, outside `BISECT-PROTOCOL.md` scope); core diff vs `084b860` empty | None — DEVSESS1 contains no stock/AP-present token; TEST-GUIDE prose is not a DEVSESS1 §§0-6 token |
| Gate loosening (BOOT `≤` gate / STOP lines removed since DEVSESS51) | NO — `TEST-GUIDE.md:521`, `BISECT-PROTOCOL.md:63,219` ≤ STOP lines intact (rows 17, 34); DEVSESS1 core sources diff vs `084b860` empty this lane | None |
| `fd12` in `PHOTO-INTAKE.md` §5 (dedicated field) | 0× live (PHOTOREC49 row 8 this lane chain); `PHOTOREC49-AUDIT.md` MISSING #1, `PHOTO-CURRENT` unchanged | None — DEVSESS1 §5 records fd12 via generic §1/§2/§3; no DEVSESS1 token staled |

## Harness

- `scripts/test-devsess52.py` (stdlib only, `nice -n 10` ≤60s):
  asserts tokens in this audit — `67108864`, `1517568`, `1488896`,
  `1533952`, `1542144`, `1564672`, `16384`, `8388608`,
  `APPLICABLE-4096`, `SPEC-CURRENT`, `SPEC-STALE`, `PHOTO-CURRENT`,
  `BOOT_bytes = parsed_int × F`, `parsed_int`, `BOOT-SIZE-NOT-FOUND`,
  `exit 2`, `PIT-BOOT-OVERSIZE`,
  `heimdall print-pit > tmp/phase-flash-pit.txt`,
  `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`,
  `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
  `heimdall detect`, `adb absent expected`, `F = 4096`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`,
  `47-line`, `VolDn+Power`, `~10 s`, `BOOT upload successful`,
  `no reboot command`, `do not flash on an unstated conversion`,
  `084b8602c93b7afb3c05d294901737e15c15b150`, `084b860`,
  `b05a20147283bc93b26ea093abdf3135f4655439`, `b05a201`,
  `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`, `c9a00b1`,
  `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`, `954e2cf`,
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, `22f5a82`,
  `5a9f9a653b970576cb4b732a6039686bdcc1090d`, `5a9f9a6`,
  `78804753edcc5090b748c4ad85ee2f88d1893a62`, `7880475`,
  `1c025a60d27608f4427fccb4072dd4f9fe483401`, `1c025a6`,
  `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`, `83b26d7`,
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b`, `2651c07`,
  `052739acc5e0033be362b0cd9f55ceedf240a307`, `052739a`,
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, `1e2bc1a`,
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, `c4c2eed`,
  `efb36023bb45727d245b83479d39736c3a5250cd`, `efb3602`,
  `02b8b911b30f575552769d24127ce2cc0b00c618`, `02b8b91`,
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, `3e1bd6f`,
  `093a3aec29c966d0f660da13fcca2df228e27078`, `093a3ae`,
  `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`, `31625b1`,
  `389B`, `size=389`, `mtime_ns=1797012606081462440`, full parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
  `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`,
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`,
  `AP-PRESENT: YES`, `present locally yet`, `stock AP is absent`,
  `RESOLVED`, `measured-dump-governs`, `PITGATE49`, `PITGATE48`,
  `PHOTOREC49`, `PHOTOREC48`, `BISECT3`, `DEVSESS51`, `DEVSESS50`,
  `DEVSESS1`, `tmp/phase-devsess52/`, `test-devsess52` — plus live
  read-only checks: dump 389B/0 `Entry #`/junk, parser sha+6666 B
  (not re-run), BISECT 543 lines+sha, PHOTO 48 lines+sha+`fd12`
  absent+standalone `(A1)` absent+`67108864` absent, `out/` sizes +
  bisect sha, `16384*4096=67108864`. Scratch only
  `tmp/phase-devsess52/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-devsess52/`,
  flips token `67108864` → `67108865` in the copy, runs the same
  asserts against the copy → FAIL rc1 expected; production audit
  untouched.
- Logs: `logs/phase-devsess52-live.log` (read-only stat/sha/token
  probe + git diffs),
  `logs/phase-devsess52-harness.log` (PASS rc0),
  `logs/phase-devsess52-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns (`logs/phase-devsess52-harness-postclean.log`,
  `logs/phase-devsess52-seed-postclean.log`) and
  `logs/phase-devsess52-cleanup.log` (scratch absent).

Deliverables only: this audit (`DEVSESS52-AUDIT.md`),
`scripts/test-devsess52.py`, `logs/phase-devsess52-*.log`.
No heimdall execution, no device ops, no doc edits in this lane.
