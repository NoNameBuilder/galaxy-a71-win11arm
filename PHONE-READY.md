# Phone ready — one page, phone steps only

You do the phone steps. The agent does the computer steps.
Do not run the agent commands yourself. FD2 first.
Model must be SM-A715F only. Battery at least 50%.

## First check — old FD10 screen (before step 1)

- If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet.
- Photograph the **whole screen, top to bottom**, in focus, all lines, no crop. Bottom lines matter most. Send the photo to the agent.
- Do not press Power, Volume, or any button. Do not unplug/replug.
- Rule: do not reflash boot10/boot11 just to recreate Stage 0.
- If off already, write "Stage 0 skipped — phone already off", go step 1.

## Phone steps

1. **Power off phone fully.** Hold **Volume Down + Power** until off.
   If hung/stuck, hold Volume Down + Power ~10 s (VolDn+Power for
   10 seconds) until it powers off / force-reboots.
2. **Download mode, from off.** Hold Volume Down + Power until the
   warning screen — the blue Download Mode screen showing model
   SM-A715F. If another screen shows, stop and tell the agent.
   Alt entry (agent): from recovery `adb reboot download`, then continue only on the blue SM-A715F Download screen.
3. **Plug USB, then tell agent "ready".** Use a USB data cable (not
   charge-only), plugged directly into the computer.
   Agent commands (agent runs these, 1 line each, not you):
   Agent first: `adb --version` + `heimdall version` must answer, then `sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash.
   - `heimdall detect`
   - `heimdall print-pit > tmp/phase-flash-pit.txt` — same session, before flash; do not reuse old pit file.
   Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.
   - `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`
   Record pit-parse line `BOOT raw_token=... parsed_int=...`; `BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size in raw `tmp/phase-flash-pit.txt`, no abort.
   Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.
   Gate: img size must be ≤ BOOT size else STOP — do not flash.
   - `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`
4. **Phone boots itself after flash.** As soon as it freezes,
   photograph the FULL screen, top to bottom, all lines, no crop.
   Send the photo to the agent. Do not power off yet unless told.
   After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told.
   Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo. Agent transcribes all visible lines (hex verbatim, last line first) and records outcome class (A)/(B)/(C).
5. **STOP rules — agent stops, you send photos:**
   - img size must be ≤ BOOT size else STOP — do not flash.
   - Any heimdall error / non-zero / no `BOOT upload successful`:
     stop, photograph error text, send photo + exact error text.
   - No positive `heimdall detect`: stop. Do not retry blindly.
6. **If hung/stuck after photo:** hold Volume Down + Power ~10 s
   (VolDn+Power for 10 seconds) until power-off, then tell agent.
7. **Stock restore needs AP tarball.** Exact file on disk now (`AP-PRESENT: YES`):
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
   It is present locally now (5853721210 B); until same-package CP+CSC arrive the phone may not boot Android after a `--BOOT` flash. Recovery and Download Mode remain reachable. CSC/OJM-only or BL-only files cannot restore the boot partition.
   Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates): `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source — user download same-package needed.
   Still absent on disk: `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, slot readiness 2/4. Do not invent restore steps — ask the agent.
