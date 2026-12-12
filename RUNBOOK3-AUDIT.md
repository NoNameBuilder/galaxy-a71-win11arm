# RUNBOOK3-AUDIT — PHONE-READY consistency vs current docs

Lane caps honoured: no QEMU/emulation, no builds, no git ops. Python
harness only (`nice -n 10`, timeout 60). Scratch only
`tmp/phase-runbook3/` (consistency checker + seed copy; removed,
verified absent — `logs/phase-runbook3-cleanup.log`: `SCRATCH_ABSENT_OK`).
Only candidate edit file: `PHONE-READY.md` — **unchanged** (no mismatch
proven, §2). Logs: `logs/phase-runbook3-*.log`.

Inputs read: `PHONE-READY.md` (48 lines, sha256
`d25c2439f9407a16b1d4d6a6b2a142938839cd1bff9a68f86434b40b33b94325` —
matches RUNBOOK2 record), `TEST-GUIDE.md` (GUIDE13/14 asset rows),
`BISECT-PROTOCOL.md` (GUIDE10 pit gate), `PHOTO-INTAKE.md` (46 lines,
PHOTOFORM2 §5 sub-branches), `RUNBOOK2-AUDIT.md`.

## 1. Claim-by-claim table (PHONE-READY every step vs source verbatim)

Whitespace-normalised, bold/backtick-stripped. Evidence log:
`logs/phase-runbook3-consistency.log` (26 claim tokens `in_phone=True`).

| PHONE-READY claim | Source verbatim | Verdict |
|---|---|---|
| `FD2 first` (L4) | BISECT Stage 1 title/L157 "FD2 bisect image (always first)"; TEST L455 "Stage 1 — FD2 bisect first (always)" | match |
| `SM-A715F only` (L5); `Battery at least 50%` (L5) | BISECT L53-54 "SM-A715F only (not SM-A716*) … battery at least 50%"; TEST L43/L61 | match (capital = sentence start, RUNBOOK2 artefact) |
| Stage 0: photograph now before rebooting, do not power-cycle (L9-10) | BISECT L136-139 Stage 0 "(before any power cycle)"; TEST L404-406 "photograph it now, before rebooting" | match |
| `whole screen, top to bottom`, in focus, all lines, no crop, bottom lines matter most, send photo (L11-12); step 4 `FULL screen, top to bottom` (L33) | BISECT Photo rule L93-95 "whole screen, top to bottom, in focus … last lines at the bottom matter most"; PHOTO-INTAKE L4-5 same; TEST L409-410 | match (`FULL` = orchestration variant, already in RUNBOOK2, not a command/button) |
| `Do not press Power, Volume, or any button` (L13) | BISECT L141 verbatim | match |
| `Do not unplug/replug` (L13) | BISECT L141-142 "Do not unplug/replug anything…" | match |
| `do not reflash boot10/boot11 just to recreate Stage 0` (L14) | BISECT L154-155; TEST L432-433 verbatim | match |
| `Stage 0 skipped — phone already off` (L15) | BISECT L153-154; TEST L431-432 verbatim | match |
| Step 1: Hold `Volume Down + Power` until off; hung: `Volume Down + Power ~10 s` / `(VolDn+Power for 10 seconds)` until power-off/force-reboots (L19-21) | BISECT L166-168 "hold Volume Down + Power (VolDn+Power) for 10 seconds until it turns off / force-reboots"; TEST L353 "Volume Down + Power ~10 s" | match (component tokens present; `)` placement is a checker artefact, cf. RUNBOOK2) |
| Step 2: `Volume Down + Power` until warning screen — `blue Download Mode screen showing model SM-A715F`; other screen → stop/tell agent (L22-24) | BISECT L173-176 buttons fallback "hold Volume Down + Power … Continue only on the blue Download Mode screen showing model SM-A715F. If you land somewhere else … stop and report" | match (`warning screen` = brief spec word before the verbatim blue-screen phrase, flagged since RUNBOOK; BISECT L170-172 proven recovery+`adb reboot download` path is fallback-compatible, not contradicted) |
| Step 3: USB data cable (not charge-only), plugged directly into computer (L25-26) | TEST L51-52 verbatim; BISECT L55 | match |
| `tell agent "ready"` (L25) | orchestration wording, no source command | not a mismatch (RUNBOOK2 same) |
| `heimdall detect` (L28) | BISECT L180; TEST L444/L502 | match verbatim |
| `heimdall print-pit > tmp/phase-flash-pit.txt` (L29) | BISECT L187; TEST L503 | match verbatim |
| `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` (L30) | BISECT L193 (GUIDE10) | match verbatim |
| `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L31) | BISECT L208; TEST L461 | match verbatim |
| Step 4: phone boots after flash; as soon as it freezes photograph, send photo, do not power off unless told (L32-34) | BISECT L215-217 "Photograph the whole screen immediately when it freezes"; TEST L486 | match |
| `img size must be ≤ BOOT size else STOP — do not flash` (L36) | BISECT L204 verbatim "img size must be ≤ BOOT size else STOP — do not flash"; TEST L633 variant "image size must be ≤ BOOT size else STOP" | match (PHONE = BISECT gate owner verbatim) |
| Any heimdall error/non-zero/no `BOOT upload successful`: stop, photograph + exact error text (L37-38) | BISECT L211-214 "Require rc 0 / `BOOT upload successful` … On any failure: stop, photograph … report the exact host output"; PHOTO-INTAKE L11 rc/`BOOT upload successful` field | match |
| No positive `heimdall detect`: stop, do not retry blindly (L39) | BISECT L183-184 positive detect; L213-214 "Do not retry blindly"; TEST L447 | match |
| Step 6: hung after photo → `Volume Down + Power ~10 s` until power-off, tell agent (L40-41) | BISECT L240/L491 VolDn+Power 10 s after photo; TEST L487-488 | match |
| Step 7: exact AP tarball `AP_A715FXXSBDXB1…tar.md5.zip` (L42-43) | TEST L514; BISECT L61 verbatim | match verbatim |
| AP `not present locally yet`; phone `may not boot Android after a --BOOT flash`; Recovery/Download Mode remain reachable (L44-46) | TEST L352/L448-453 "not present locally yet … may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable"; BISECT L62-66 recovery untouched/Download available | match |
| `CSC/OJM-only or BL-only files cannot restore the boot partition` (L46-47) | TEST L518-519; STOCKAP-AUDIT verbatim | match |
| `Do not invent restore steps — ask the agent` (L48) | orchestration, no conflicting source step | not a mismatch |

## 2. Deltas since RUNBOOK2 — no proven mismatch, no edit

| Delta | Check | Verdict |
|---|---|---|
| GUIDE13/14 asset rows added to TEST-GUIDE (`## Boot image assets` L625 r08rev, L626 r11rev) | Consistency log ASSET rows: live `Mu-a71-boot-bisect.img` (1517568 B, sha `c4ff708b…82`) exists and matches TEST L616 + BISECT L17 exactly; `Mu-a71-boot-r08rev.img` (1564672 B, `7518706f…bb`) and `Mu-a71-boot-r11rev.img` (1564672 B, `cacbb7ad…4b`) exist live and match TEST rows + GUIDE13/GUIDE14 audits. PHONE flashes only the bisect img (Stage 1); r08/r11 are B1-split gated-on-photo branch assets outside PHONE Stage-1 scope, no PHONE claim about them | no mismatch, no edit |
| GUIDE10 pit-parse gate in BISECT (Stage 1 step 4) | PHONE L29-30/L36 already carries print-pit + `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` + gate verbatim (BISECT L187/L193/L204); checker PIT_GATE phone=True bisect=True (TEST L633 "image size" variant noted) | no mismatch, no edit |
| PHOTOFORM2 sub-branches in PHOTO-INTAKE §5 (A2/A1a/A1b/B1/B2/R08-split, L39-46) + §1-4 fields (img/sha-prefix, BOOT size from pit-parse, rc, transcription incl. `MemoryBaseAddress=`/`Exception at`, outcome A–D) | PHONE photo steps (Stage 0 L9-12, step 4 L32-34) match the shared photo rule (PHOTO-INTAKE L4-5). Checker: PHONE contains no `PHOTO-INTAKE`, `MemoryBaseAddress=`, `Exception at`, or outcome-class wording (the `B1` substring hit is inside the AP filename — artefact). PHONE says only "Send the photo to the agent" — it references no form/doc, so per brief threshold there is no implication mismatch; missing pointer is **report-only spec**: candidate line `Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.` — not added | report-only, no edit |

Conclusion: `PHONE-READY.md` unchanged — 48 lines (≤55), sha256
`d25c2439f9407a16b1d4d6a6b2a142938839cd1bff9a68f86434b40b33b94325`.

## 3. Harnesses

| Run | Result | Log |
|---|---|---|
| `scripts/test-runbook.py` (legacy, pre) | PASS rc0, 42/42 | `logs/phase-runbook3-old-pre.log` |
| `scripts/test-runbook.py` (legacy, post — no edit, sha unchanged) | PASS rc0, 42/42 | `logs/phase-runbook3-old-post.log` |
| `scripts/test-runbook3.py` (new) | PASS rc0, 15/15 — Download-mode button tokens, pit-parse cmd + gate tokens (referenced), flash cmd, lines 48 ≤55, source tokens in BISECT/TEST | `logs/phase-runbook3-harness.log` |
| `scripts/test-runbook3.py --seed` | FAIL rc1 as required, 14 pass / 2 fail (flipped `Volume Down + Power`→`Volume Up + Power` in `tmp/phase-runbook3/seed-PHONE-READY.md`; failing: button-verbatim + `~10 s` tokens; production untouched PASS) | `logs/phase-runbook3-seed.log` |
| post-cleanup `scripts/test-runbook3.py` | PASS rc0, 15/15 | `logs/phase-runbook3-harness-postclean.log` |

Legacy harness not edited (no token changed — no edit made).
Consistency checker (scratch, removed): `logs/phase-runbook3-consistency.log`.

## 4. Cleanup / deliverables

Scratch `tmp/phase-runbook3/` removed, verified absent after post-cleanup
rerun (`logs/phase-runbook3-cleanup.log`). Deliverables only:
`RUNBOOK3-AUDIT.md` (this), `scripts/test-runbook3.py`,
`logs/phase-runbook3-*.log`. `PHONE-READY.md` excluded — unchanged,
no proven fix.
