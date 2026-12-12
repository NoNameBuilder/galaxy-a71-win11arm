# PHONEREADY2-AUDIT — PHONE-READY.md re-validation vs live gate/spec docs (static only)

Lane PHONEREADY2. Static only: NO doc edits, NO device ops, NO heimdall
execution, NO builds, NO EMULATION/QEMU in this lane. Python reads only
(`nice -n 10`, ≤60s); git read-only only (not needed). Scratch ONLY
`tmp/phase-phoneready2/` (seed copy, removed at end, verified absent).
Logs `logs/phase-phoneready2-*.log`. Harness `scripts/test-phoneready2.py`.
Deliverables only: this audit, `scripts/test-phoneready2.py`,
`logs/phase-phoneready2-*.log`.

Sources read live: `PHONE-READY.md` (52 lines, see §0),
`PITGATE2-AUDIT.md` (dump 389B rc2 STOP, parser sha §2),
`DEVSESS2-AUDIT.md` (`SPEC-CURRENT` sequence, rows 1-36),
`TEST-GUIDE.md` gate lines `:522-530`, `STOCKSESS3-AUDIT.md`
(`SPEC-CURRENT`, supply-found files-absent, T1-T16),
`PHOTO-INTAKE.md` (§§1-3, via DEVSESS2 row 29),
`STOCK-READY.md` live L40 + L17-18 (via STOCKSESS3 T6/T15),
`scripts/pit-parse.py` (sha live §2), `tmp/phase-flash-pit.txt` (stat only).
Sibling snapshot-or-absent: `STATUS37-AUDIT.md` ABSENT at lane-start
check in this lane (no STATUS37 token asserted live here; if it lands
in-flight, successor-lane recheck).

## Verdict in one line

RUNBOOK-STALE(list): all phone-step tokens (Download mode, print-pit,
parser gate, bisect-first flash, photo, hang recovery) are CURRENT vs
DEVSESS2/TEST-GUIDE/PITGATE2, but the stock-restore step 7 is STALE on
two verbatim tokens (list §2): CP/CSC supply-source mention ABSENT in
PHONE-READY vs PRESENT in STOCK-READY L40/STOCKSESS3 T15, and AP
name/presence (`It is not present locally yet` non-meta name) vs
on-disk `_meta_OS13` AP (`AP-PRESENT: YES`, STOCKSESS3 T6). Flash gate
itself is unchanged STOP (live dump 389B junk, parser rc2) — wording
current, execution gated, not a stale token.

## 0. Live PHONE-READY facts (this lane)

```text
PHONE-READY.md: 52 lines, 4167 B, sha256 a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c
Cap token form as found (test-runbook4/test-runbook5/test-guide28): lines <=52 (got 52)
Live check: len(splitlines()) == 52, i.e. lines <=52 PASS at cap.
`67108864` count in PHONE-READY.md: 0. BOOT token as in PHONE-READY: present
(`BOOT raw_token=... parsed_int=...`, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`).
Web numeric `67108864` is in sources (TEST-GUIDE.md:529, DEVSESS2, PITGATE2) but
absent from PHONE-READY by design: measured-dump-governs, web PIT is not a device dump.
```

Parser sha live match (PITGATE2 §2): live `scripts/pit-parse.py` sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) — byte-identical to PITGATE2 §2 / PITPARSE5 quoted sha → MATCH.
Dump live (PITGATE2 §1, rechecked this lane): `tmp/phase-flash-pit.txt`
size=389, 0 `--- Entry #` blocks, parser rc=2
`BOOT-SIZE-NOT-FOUND` (stdout+stderr `BOOT-SIZE-NOT-FOUND\n`, exit 2,
no `parsed_int`) → `BOOT_bytes` unknown → STOP. PHONE-READY quotes no
parser sha (52-line phone page, literal command only at `:31`); absence
is not stale.

## 1. Per-token table (PHONE-READY quote → matching source → verdict)

| # | PHONE-READY user-step token (live quote) | Matching source doc (verbatim) | Verdict |
|---|---|---|---|
| 1 | Download-mode step: `:20-23` "Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F. If another screen shows, stop and tell the agent." + "Alt entry (agent): from recovery `adb reboot download`, then continue only on the blue SM-A715F Download screen." (normalized: `blue Download Mode screen showing model SM-A715F`) | DEVSESS2 row 4: `PHONE-READY.md:20-23` same blue-screen + `adb reboot download` alt; `BISECT-PROTOCOL.md:179-182` same | CURRENT |
| 2 | print-pit capture step: `:29` "`heimdall print-pit > tmp/phase-flash-pit.txt` — same session, before flash; do not reuse old pit file." + `:30` "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash." | DEVSESS2 rows 9-10 (same literals `BISECT-PROTOCOL.md:193,197` = `TEST-GUIDE.md:510,513` = PHONE `:29-30`); PITGATE2 §4 next-GO requires same fresh capture | CURRENT (live dump size=389 junk rc2 → gate blocks; wording current, execution STOP) |
| 3 | Parser gate step: `:31` "`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`"; `:32` "Record pit-parse line `BOOT raw_token=... parsed_int=...`; `BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size in raw `tmp/phase-flash-pit.txt`, no abort."; `:33` record BOOT size with unit, state conversion next to `parsed_int` before ≤ compare, "do not flash on an unstated conversion"; `:34` "Gate: img size must be ≤ BOOT size else STOP — do not flash." | DEVSESS2 rows 11-17,34 (`TEST-GUIDE.md:516,520-522` same literals/formula `BOOT_bytes = parsed_int × F`, parser no multiplication/conversion); PITGATE2 §1 exit-2 contract (`BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int`) + "eyeball … does not unlock a flash GO" — DEVSESS2 row 34 composite reconciliation: eyeball for report only, GO needs parser rc 0 + stated `F`; PHONE `:33-34` preserves that gate | CURRENT (composite; `:32` eyeball wording read with `:33-34` + PITGATE2 §4, never a flash GO on eyeball alone) |
| 4 | Bisect-first flash step: `:4` "FD2 first."; `:27` "`sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash."; `:35` "`heimdall flash --BOOT out/Mu-a71-boot-bisect.img`" | DEVSESS2 rows 8,19,24 (bisect-first 1517568 B Stage 1 always first; same flash literal `BISECT-PROTOCOL.md:221` = `TEST-GUIDE.md:464`); `TEST-GUIDE.md:524` "bisect 1517568 B, smallest Stage-1 candidate" | CURRENT |
| 5 | Photo fields: `:10` "Photograph the **whole screen, top to bottom**, in focus, all lines, no crop. Bottom lines matter most."; `:37-38` "photograph the FULL screen, top to bottom, all lines, no crop. Send the photo to the agent."; `:39` "After `BOOT upload successful`, run no reboot command: the phone reboots itself."; `:40` "Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo. Agent transcribes all visible lines (hex verbatim, last line first) and records outcome class (A)/(B)/(C)." | DEVSESS2 rows 27-29 (`no reboot command` = `BISECT-PROTOCOL.md:228` = `TEST-GUIDE.md:491`; whole-screen rule `BISECT-PROTOCOL.md:99-101`; PHOTO-INTAKE §1/§2/§3 fields `PHOTO-INTAKE.md:7-28`) | CURRENT |
| 6 | Hang recovery VolDn+Power: `:17-19` "Hold **Volume Down + Power** until off. If hung/stuck, hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until it powers off / force-reboots."; `:46-47` "If hung/stuck after photo: hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until power-off, then tell agent." | DEVSESS2 rows 3,33 (`PHONE-READY.md:17-19,46-47`; `BISECT-PROTOCOL.md:254` "After the photo, power off with VolDn+Power for 10 s.") | CURRENT |
| 7 | BOOT numeric gate (67108864-or-BOOT): PHONE `:32-34` symbolic BOOT only (`BOOT raw_token=`, `parsed_int`, `≤ BOOT`); `67108864` count 0 in PHONE-READY | `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F` (`:522`), "`BOOT_bytes` unknown → STOP all" (`:523`), `PIT-BOOT-OVERSIZE` (`:524`), `APPLICABLE-4096` (`:528`), `BOOT_bytes=67108864 (16384×4096=67108864 B)` (`:529`), "Flash gate STOP pending same-session device print-pit … web PIT is not a device dump." (`:530`); DEVSESS2 row 23 + PITGATE2 §1/§4: web `67108864` clears arithmetically but does not govern, measured-dump-governs | CURRENT (absence of `67108864` in PHONE is correct form; BOOT token present) |
| 8 | 52-line cap: PHONE live 52 lines (§0); no `52` token inside PHONE-READY itself (count 0) | Cap form as found in live harnesses `scripts/test-runbook4.py`, `scripts/test-runbook5.py`, `scripts/test-guide28.py`: `lines <=52 (got 52)`; GUIDE28/GUIDE32 record PHONE-READY 49 → 52 lines current | CURRENT |
| 9 | Stock CP/CSC supply-source: PHONE `:48-52` step 7 quotes only AP + "CSC/OJM-only or BL-only files cannot restore the boot partition." + "Do not invent restore steps — ask the agent." Verbatim ABSENT tokens in PHONE-READY (counts 0): `SUPPLY-SOURCE-FOUND`, `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`, `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CP-PRESENT: NO`, `slot readiness 2/4` | `STOCKSESS3-AUDIT.md` T15 (`SPEC-CURRENT` additive): `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + exact CP/CSC/HOME_CSC `.tar.md5` tokens "named at source — user download same-package needed"; T7/T12: `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`, `slot readiness 2/4`, STOP until supplied (files-absent, source-found ≠ on-disk) | STALE/MISSING (see §2 S1) |
| 10 | Stock AP name/presence: PHONE `:49` "`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`" (non-meta token); `:50` "It is not present locally yet; until it arrives the phone may not boot Android after a `--BOOT` flash." | `STOCKSESS3-AUDIT.md` T6: `STOCK-READY.md:17-18,30` exact on-disk name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` (5853721210 B), `AP-PRESENT: YES`; live this lane: meta name present in `~/Downloads` (5853721210 B), literal non-meta PHONE name absent. Note conflict: `TEST-GUIDE.md:540` still lists the non-meta name as exact (matches PHONE), STOCK-READY/STOCKSESS3 record the `_meta_OS13` on-disk name — PHONE token matches TEST-GUIDE form, mismatches STOCKSESS3 on-disk form | STALE (see §2 S2; literal non-meta filename absent live, stock AP tarball present under meta name) |
| 11 | Gate context flowers: `:42` "img size must be ≤ BOOT size else STOP — do not flash." (step 5 repeat); `:45` "No positive `heimdall detect`: stop. Do not retry blindly." | DEVSESS2 rows 7,17; PITGATE2 §4 GO/STOP table (BOOT_bytes unknown → STOP all; `16384 × 4096 = 67108864` web clears size-only, `PIT-BOOT-OVERSIZE` for 1564672 B class) | CURRENT |

Notes on rows 2/3/11: live flash STOP is unchanged (PITGATE2 verdict:
dump still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no
`parsed_int`, `BOOT_bytes` unknown → STOP all candidates). That is the
runbook working as written (`:30` rc0/non-empty/`--- Entry #` required,
`:34` ≤ gate, `:43-45` stop rules), not stale wording. Spec-current
(DEVSESS2 `SPEC-CURRENT`) ≠ dump landed ≠ flash GO.

## 2. RUNBOOK-STALE list (verbatim tokens)

Verdict token: RUNBOOK-STALE

- S1 — CP/CSC supply-source MISSING in PHONE-READY: tokens
  `SUPPLY-SOURCE-FOUND`,
  `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`,
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
  are ABSENT in `PHONE-READY.md` (each count 0, live) and PRESENT in
  `STOCK-READY.md:40` / STOCKSESS3 T15. Files still absent
  (`CP-PRESENT: NO`, `slot readiness 2/4`, STOCKSESS3 T7) — supply
  source found is not files on disk; PHONE step 7 neither states the
  source nor the 2/4 readiness. No PHONE token claims "no supply
  source", so this is MISSING-additive vs STOCKSESS3, listed STALE
  per lane instruction to flag absent/present tokens verbatim.
- S2 — AP name/presence STALE in PHONE-READY: PHONE tokens
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  + `It is not present locally yet` (`:49-50`) vs STOCKSESS3 T6 /
  `STOCK-READY.md:17-18` on-disk token
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`,
  `AP-PRESENT: YES`, 5853721210 B. Live `~/Downloads` stat this lane
  confirms meta file present, literal non-meta PHONE filename absent.

No other stale token found: rows 1-8, 11 CURRENT. In particular
`67108864` absence in PHONE (row 7) and `52` absence inside PHONE
(row 8) are correct forms, not stale. `STATUS37-AUDIT.md` ABSENT
snapshot above; no STATUS37 fold claimed.

## 3. Harness / seed / cleanup

- `scripts/test-phoneready2.py` (stdlib only, `nice -n 10` ≤60s):
  asserts audit tokens — `RUNBOOK-STALE`, `67108864`, BOOT forms
  `BOOT raw_token=` + `Gate: img size must be ≤ BOOT size else STOP — do not flash.`,
  `lines <=52 (got 52)`, `52 lines`, `BOOT-SIZE-NOT-FOUND`, `exit 2`,
  `parsed_int`, `BOOT_bytes = parsed_int × F`, `APPLICABLE-4096`,
  `PIT-BOOT-OVERSIZE`, `SPEC-CURRENT`, full parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
  `size=389`, `measured-dump-governs`, `web PIT is not a device dump`,
  print-pit/pit-parse/flash literals, `1517568`, bisect sha
  `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`,
  `VolDn+Power`, `~10 s`, `blue Download Mode screen showing model SM-A715F`,
  `Fill PHOTO-INTAKE.md (one form per flash + boot)`,
  `BOOT upload successful`, `no reboot command`, supply-source +
  exact CP/CSC/HOME_CSC tokens, `CP-PRESENT: NO`, `slot readiness 2/4`,
  both AP name tokens, `It is not present locally yet`,
  `AP-PRESENT: YES`, `5853721210`, `STATUS37-AUDIT.md` ABSENT token —
  plus live checks: PHONE-READY exactly 52 lines + counts
  (`67108864`=0, `SUPPLY-SOURCE-FOUND`=0, `CP_A715F`=0) + BOOT/print-pit/
  parse/flash/VolDn tokens normalized, dump stat size 389 + 0
  `--- Entry #`, parser rc2 verbatim on live dump, parser sha256 match,
  `STOCK-READY.md` 42 lines with L40 supply-source form, `TEST-GUIDE.md`
  `:522-530` gate tokens. Audit path override
  `PHONEREADY2_AUDIT=<path>` for seed. Scratch only
  `tmp/phase-phoneready2/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-phoneready2/`,
  flips token `67108864` → `67108865` (all occurrences) in the copy,
  runs same asserts against copy → FAIL rc1 expected; production
  audit untouched; seed copy removed by harness.
- Logs: `logs/phase-phoneready2-harness.log` (PASS rc0),
  `logs/phase-phoneready2-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns (`logs/phase-phoneready2-postclean.log`,
  `logs/phase-phoneready2-seed-postclean.log`) and
  `logs/phase-phoneready2-cleanup.log` (scratch absent).

Deliverables only: this audit (`PHONEREADY2-AUDIT.md`),
`scripts/test-phoneready2.py`, `logs/phase-phoneready2-*.log`.
No doc edits, no device ops, no heimdall execution in this lane.
