# Photo intake — one flash, one boot

Fill one form per flash + boot. Send the photo and this form.
Photo rule: whole screen, top to bottom, in focus, no crop.
Bottom lines matter most. Copy hex values verbatim.

## 1. Flash record
- Date/time: ____
- Img flashed (name + sha-prefix, ASSETS table): ____ / sha256 prefix: ____
- BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)
- heimdall rc: ____ (0 / non-zero: ____; `BOOT upload successful`: yes/no)
- img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash

## 2. Screen transcription (copy exact)
- Exact first line: ____
- Exact last line: ____
- Any line with ASSERT: none / verbatim: ____
- `MemoryBaseAddress=` line: no / yes verbatim: ____
- `Exception at` line: no / yes verbatim: ____
- Screen blank or frozen: yes/no — blank lines before last line: yes/no
- 1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era.

## 3. Outcome class — tick one
A/B/C = Stage 1 classes. D = Stage 2 only (only if FD2 class B).
- [ ] (A) Same Length assert text as FD10 — last line is either `MemoryProtectionSupport.c(529)` ASSERT or `Gcd.c(2791)` ASSERT (record which + hex if shown)
- [ ] (B) Passes DxeCore lines — `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` present, boot past DxeCore init
- [ ] (C) Different hang text — record verbatim, name last line exactly; do not force into (A) or (B)
- [ ] (D) Same Length assert at the same location as FD10 — either candidate text verbatim, same preceding lines

## 4. Next step — 1 line per class
- (A) → Stage 1.5 pristine control only if FD2 class A; then stop and report. Do not flash boot11.
- (B) → Stage 2 boot11 only if FD2 passes DxeCore; Stage 3 outcome-B branch gate.
- (C) → Stop and report verbatim; main agent maps by last line in Stage 3. Do not force into (A)/(B).
- (D) → Stop and report; FD11 delta exonerated here, suspects remain FD3+ memmap window.

Photo taken whole top to bottom: yes/no — bottom line cut off: yes/no
Transcribed all visible lines: yes/no

## 5. Stage-3 sub-branches (fill after outcome class)
Fill after §3 outcome class; record verbatim, do not force into A-D.
- A2 pristine same-hang: yes/no — `(A2) Pristine same hang text`, candidate ASSERT verbatim: ____
- A1a seclog pass: yes/no — `(A1a) seclog passes DxeCore`, sec_log `DxeMain: MemoryBaseAddress=…` present: ____
- A1b seclog same-hang: yes/no — `(A1b) seclog same hang text`, candidate ASSERT verbatim + sec_log: ____
- B1 memmaprev pass: yes/no — `(B1) memmaprev passes DxeCore lines`, `MemoryBaseAddress=` present: ____
- B2 memmaprev same-hang: yes/no — `(B2) memmaprev same hang text`, candidate ASSERT verbatim: ____
- R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only; record: ____
- R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____
- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____
