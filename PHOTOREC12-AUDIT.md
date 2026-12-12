# PHOTOREC12-AUDIT — PHOTO-INTAKE.md form re-validated (static only)

Lane PHOTOREC12. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO doc
edits (this audit + `scripts/test-photorec12.py` + logs are the only
writes). Python reads only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-photorec12/` (seed copy, self-cleaned, verified absent at
end). Git read-only. Logs `logs/phase-photorec12-*.log`.

Sources read live: `PHOTO-INTAKE.md` live (48 lines, sha256
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`),
`PHOTOREC11-AUDIT.md` (`PHOTO-CURRENT` + 2 MISSING context gaps: no
fd12 §5 field, no standalone `(A1)` label),
`OUTCOMERC7-AUDIT.md` (`OUTCOME-CURRENT` @
`cfdbd53255a7923924e467483b7e52ccb9d1950f`, short `cfdbd53`; probe HEAD
`af53e403713e7e749e434890088656a83caba748`, short `af53e40`),
`DEVSESS14-AUDIT.md` (`SPEC-CURRENT` @
`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`, short `ee07a9b`),
plus live `OUTCOME-AUDIT.md` / `BISECT-PROTOCOL.md` quotes
(`logs/phase-photorec12-live.log`; HEAD
`af53e403713e7e749e434890088656a83caba748`, short `af53e40`, at probe
time).
Git diff `cfdbd53..HEAD`, `9c3d5ff..HEAD`,
`091054c..HEAD`, `093a3ae..HEAD`, `d658c63..HEAD`,
`4310784..HEAD`, `ee07a9b..HEAD` and `d4e3dd0..HEAD` (short
`d4e3dd061f59b11c9003feb315d0917d55b0ca76`) over `PHOTO-INTAKE.md` /
`OUTCOME-AUDIT.md` / `BISECT-PROTOCOL.md` = empty
(live log; PHOTOREC11 HEAD
`43107844183c2db253e5dc80dbba13461bbedc7f`, short `4310784`;
PHOTOREC10/DEVSESS12 HEAD
`093a3aec29c966d0f660da13fcca2df228e27078`, short `093a3ae`;
PHOTOREC9 HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98`,
short `091054c`; DEVSESS11 HEAD
`9c3d5ffa410b84f2a90885fe2502bff4c666758b`, short `9c3d5ff`;
DEVSESS13 HEAD
`d658c63bb6397e1021b272e12fea61d62c19354b`, short `d658c63`;
DEVSESS14 HEAD `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`,
short `ee07a9b`; full refs
`cfdbd53255a7923924e467483b7e52ccb9d1950f`,
`9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
`091054c9523f6d7ae5a0162f50cc8c838f351d98`,
`093a3aec29c966d0f660da13fcca2df228e27078`,
`d658c63bb6397e1021b272e12fea61d62c19354b`,
`43107844183c2db253e5dc80dbba13461bbedc7f`,
`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`,
`af53e403713e7e749e434890088656a83caba748`).

## Verdict in one line

`PHOTO-CURRENT`: 0 stale tokens in `PHOTO-INTAKE.md` live (48 lines,
sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
unchanged since PHOTOREC11/PHOTOREC10/PHOTOREC9/PHOTOREC8/PHOTOREC7/PHOTOREC6/PHOTOREC5/PHOTOREC4);
every §1–§5 field token matches live BISECT Stage 1/1.5/2/3,
OUTCOME-CURRENT R01–R27, DEVSESS14 `SPEC-CURRENT` @ `ee07a9b`
rows 29–32, and the PIT gate. The 2 PHOTOREC11 MISSING context gaps
(no fd12 §5 field, no standalone `(A1)` label) are still absent and
remain gaps-not-stale. Not `PHOTO-STALE`.

## Check table (check → live quote verbatim → verdict)

| # | Check | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | 48-line form? | `PHOTO-INTAKE.md` = 48 lines live, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` (= PHOTOREC11, = PHOTOREC10, = PHOTOREC9, = PHOTOREC8, = PHOTOREC7, = PHOTOREC6, = PHOTOREC5, = PHOTOREC4); `OUTCOME-AUDIT.md:52` "`PHOTO-INTAKE.md` \| PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source"; `OUTCOMERC7-AUDIT.md` "`OUTCOME-CURRENT`: 0 stale items live in `OUTCOME-AUDIT.md`" + §0 48-line token live | MATCH — 48-line token form as found |
| 2 | §1 PIT gate token? | `PHOTO-INTAKE.md:10` "- BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)"; `:12` "- img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash"; `DEVSESS14-AUDIT.md:77` row 29 `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size checked` MATCH | MATCH — gate token live |
| 3 | §2 discriminators (`MemoryBaseAddress=`, `Exception at`, SEC/DXE)? | `PHOTO-INTAKE.md:18` "- `MemoryBaseAddress=` line: no / yes verbatim: ____"; `:19` "- `Exception at` line: no / yes verbatim: ____"; `:21` "- 1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era."; `DEVSESS14-AUDIT.md:79-80` rows 31–32 same `MemoryBaseAddress` + SEC era / DXE era / 47-line discriminators MATCH | MATCH |
| 4 | FD2 branches §3 A/B/C + §4 next steps? | `PHOTO-INTAKE.md:25` "- [ ] (A) Same Length assert text as FD10 — last line is either `MemoryProtectionSupport.c(529)` ASSERT or `Gcd.c(2791)` ASSERT (record which + hex if shown)"; `:26` "- [ ] (B) Passes DxeCore lines — `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` present, boot past DxeCore init"; `:27` "- [ ] (C) Different hang text — record verbatim, name last line exactly; do not force into (A) or (B)"; `:31` "- (A) → Stage 1.5 pristine control only if FD2 class A; then stop and report. Do not flash boot11."; `:32` "- (B) → Stage 2 boot11 only if FD2 passes DxeCore; Stage 3 outcome-B branch gate."; `:33` "- (C) → Stop and report verbatim" | MATCH |
| 5 | D = Stage 2 only (FD2 class B)? | `PHOTO-INTAKE.md:24` "A/B/C = Stage 1 classes. D = Stage 2 only (only if FD2 class B)."; `:28` "- [ ] (D) Same Length assert at the same location as FD10 — either candidate text verbatim, same preceding lines"; `:34` "- (D) → Stop and report; FD11 delta exonerated here, suspects remain FD3+ memmap window." | MATCH |
| 6 | §5 sub-branches A2/A1a/A1b/B1/B2? | `PHOTO-INTAKE.md:41` "- A2 pristine same-hang: yes/no — `(A2) Pristine same hang text`"; `:42` "- A1a seclog pass: yes/no — `(A1a) seclog passes DxeCore`, sec_log `DxeMain: MemoryBaseAddress=…` present: ____"; `:43` "- A1b seclog same-hang: yes/no — `(A1b) seclog same hang text`"; `:44` "- B1 memmaprev pass: yes/no — `(B1) memmaprev passes DxeCore lines`, `MemoryBaseAddress=` present: ____"; `:45` "- B2 memmaprev same-hang: yes/no — `(B2) memmaprev same hang text`" — vs `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines", `:301` "(A2) Pristine same hang text", `:409` "(B1) memmaprev passes DxeCore lines", `:415` "(B2) memmaprev same hang text", `:462` "(A1a) seclog passes DxeCore", `:467` "(A1b) seclog same hang text" | MATCH — labels live; standalone `(A1)` gap = row 9 |
| 7 | r08/r11/r09rev rows §5? | `PHOTO-INTAKE.md:46` "- R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only; record: ____"; `:47` "- R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____"; `:48` "- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____" — vs `BISECT-PROTOCOL.md:23-25` 2-B1a/2-B1b/2-B1c r08rev/r11rev/r09rev same sequence R08→R11→R09 | MATCH |
| 8 | fd12 branches? Dedicated §5 field? | `PHOTO-INTAKE.md` `fd12` count 0, `boot12-fd12` count 0 (live log) — NO dedicated §5 fd12 field. Live sources: `BISECT-PROTOCOL.md:26` "3-FD12 — boot12-fd12 canonical FD12 (Stage 3 late flash candidate; **asset only, not a fix**; … flash gated separately — explicit go-ahead + pit-parse BOOT size ≥ img size required, not immediate next flash)" + `out/Mu-a71-boot12-fd12.img`; `OUTCOME-AUDIT.md:107` R27 "`out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash)" … "boot12-fd12 branches words-only, no next asset named" | MISSING (context, not stale) — see STALE/MISSING; generic §1/§2/§3 fields record an fd12 flash per R27 "state §2 fields per branch", no next asset named for a §5 pointer |
| 9 | Standalone `(A1)` §5 label? | `PHOTO-INTAKE.md` §5 (:41-43) carries `(A2)`/`(A1a)`/`(A1b)` but standalone `(A1)` count 0 in §5 (live log regex `\(A1\)(?![ab])` = 0); `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes DxeCore lines"; `DEVSESS14-AUDIT.md:78` row 30 "no standalone `(A1)` §5 field label (A1a/A1b fields presuppose upstream A1)" ruled MATCH (composite) | MISSING (context, not stale) — see STALE/MISSING |
| 10 | `67108864` / web-size token? | 0× in `PHOTO-INTAKE.md` live (live log), correctly absent; live only as web candidate: `DEVSESS14-AUDIT.md:64,71` "`16384 × 4096 = 67108864` B" (rows 16/23), `SPEC-CURRENT` @ `ee07a9b`; `OUTCOMERC7-AUDIT.md` row 4 same web-only ruling, gate stays measured pit-parse. Form gate stays `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size`, never web-size GO | MATCH — correctly absent, not stale |

## STALE / MISSING verbatim

No STALE item live against `PHOTO-INTAKE.md`. Two MISSING context
gaps from PHOTOREC11, still absent verbatim, neither flips
`PHOTO-CURRENT` → `PHOTO-STALE` (gaps-not-stale):

1. MISSING — dedicated fd12 §5 field. Verbatim absent: `PHOTO-INTAKE.md`
   has 0× `fd12` / 0× `boot12-fd12` (live log), while live
   `BISECT-PROTOCOL.md:26` carries the `3-FD12` candidate row and
   `OUTCOME-AUDIT.md:107` R27 carries "boot12-fd12 branches
   words-only, no next asset named". Gaps-not-stale evidence:
   `PHOTOREC11-AUDIT.md` MISSING #1 + `DEVSESS14-AUDIT.md:102`
   "`fd12` in `PHOTO-INTAKE.md` §5 (dedicated field) | 0× live …
   `PHOTOREC11-AUDIT.md` MISSING #1, `PHOTO-CURRENT` unchanged";
   `OUTCOMERC7-AUDIT.md` rows 2–3 confirm
   §0 48-line token + §2 `out/Mu-a71-boot12-fd12.img` row live
   (1564672 B, `5b82dc20…ae5db15`). An fd12 photo is recorded by
   generic §1 img/sha, §2 `MemoryBaseAddress=`/`Exception at`
   per-branch fields and §3 A/B/C ticks (R27 "state §2 fields per
   branch"), and with no next asset named there is no §5 next-step
   pointer. PHOTO sha unchanged (`3ea90e22…7156cb`) since PHOTOREC11,
   git diff vs `ee07a9b` (DEVSESS14 HEAD) and vs `4310784`
   (PHOTOREC11 HEAD) and vs `d658c63` (DEVSESS13 HEAD) and vs `093a3ae`
   (PHOTOREC10/DEVSESS12 HEAD) and vs `091054c`
   (PHOTOREC9 HEAD) and vs `9c3d5ff` (DEVSESS11 HEAD) and vs
   `cfdbd53` (PHOTOREC8/OUTCOMERC7 prior HEAD) over PHOTO = empty
   (live log), so no drift introduced this lane.
2. MISSING — standalone `(A1)` §5 label. Verbatim: §5 carries
   `(A2)`/`(A1a)`/`(A1b)` (`PHOTO-INTAKE.md:41-43`) but no standalone
   `(A1)` field (live log §§39-48 regex count 0, excluding A1a/A1b);
   `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes DxeCore
   lines". Gaps-not-stale evidence: `PHOTOREC11-AUDIT.md` MISSING #2
   + `DEVSESS14-AUDIT.md:78` row 30 composite MATCH
   ("A1a/A1b fields presuppose upstream A1", `SPEC-CURRENT` @
   `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`). PHOTO sha unchanged
   since PHOTOREC11, so no drift introduced this lane.

## Harness / seed / cleanup

- `scripts/test-photorec12.py` (stdlib only, `nice -n 10` ≤60s): asserts
  tokens in this audit — `PHOTO-CURRENT`, `OUTCOME-CURRENT`,
  `SPEC-CURRENT`, `PRESENT (landed, 48 lines)`, `BOOT-SIZE-NOT-FOUND`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`,
  `47-line`, `67108864`,
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`, `cfdbd53`,
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`, `9c3d5ff`,
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`, `091054c`,
  `093a3aec29c966d0f660da13fcca2df228e27078`, `093a3ae`,
  `d658c63bb6397e1021b272e12fea61d62c19354b`, `d658c63`,
  `43107844183c2db253e5dc80dbba13461bbedc7f`, `4310784`,
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`, `ee07a9b`,
  `af53e403713e7e749e434890088656a83caba748`, `af53e40`,
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  `out/Mu-a71-boot12-fd12.img`, `5b82dc20…ae5db15`, `1564672`,
  `boot12-fd12 branches words-only, no next asset named`,
  `r08rev`, `r11rev`, `r09rev`, `10cd638f…99dd0d`, `(A2)`, `(A1a)`,
  `(A1b)`, `(B1)`, `(B2)`, `PHOTOREC11`, `OUTCOMERC7`, `DEVSESS14`,
  `tmp/phase-photorec12/`, `test-photorec12` — plus live checks:
  PHOTO == 48 lines + sha, §1 PIT gate, §2 discriminators, §3/§4
  FD2 A/B/C/D branches, §5 A2/A1a/A1b/B1/B2 + R08/R11/R09 rows,
  `fd12` absent in PHOTO + standalone `(A1)` absent in §5 (both
  gaps-not-stale), `67108864` absent in PHOTO, OUTCOME
  `PRESENT (landed, 48 lines)` + R27 fd12, BISECT `3-FD12` row,
  OUTCOMERC7 `OUTCOME-CURRENT`, DEVSESS14 `SPEC-CURRENT` @ `ee07a9b`,
  PHOTOREC11 `PHOTO-CURRENT`. Scratch only `tmp/phase-photorec12/`,
  self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-photorec12/`, flips
  token `PHOTO-CURRENT` → `PHOTO-STALE` in the copy, validates copy →
  FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-photorec12-live.log`,
  `logs/phase-photorec12-harness.log` (PASS rc0),
  `logs/phase-photorec12-seed.log` (FAIL rc1 expected),
  `logs/phase-photorec12-pass-postclean.log` (post-cleanup PASS rc0),
  `logs/phase-photorec12-cleanup.log` (scratch absent).

Deliverables only: this audit (`PHOTOREC12-AUDIT.md`),
`scripts/test-photorec12.py`, `logs/phase-photorec12-*.log`. No doc
edited, no build, no device ops in this lane.
