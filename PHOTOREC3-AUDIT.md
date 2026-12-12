# PHOTOREC3-AUDIT — PHOTO-INTAKE.md form re-validated vs live BISECT/OUTCOME/DEVSESS (static only)

Lane PHOTOREC3. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops, NO doc edits (this audit + `scripts/test-photorec3.py` + logs are the
only writes). Python reads only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-photorec3/` (seed copy, self-cleaned, verified absent at end).
Git read-only. Logs `logs/phase-photorec3-*.log`.

Sources read live: `PHOTO-INTAKE.md` live (48 lines, sha256
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
`git diff HEAD` 0 B at HEAD `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`),
`OUTCOME3-AUDIT.md` (`OUTCOME-CURRENT`, §0 48 confirmed),
`GUIDE46-AUDIT.md` (§0 `37 → 48` + §2 boot12-fd12 row),
`BISECT3-AUDIT.md` (`SPEC-CURRENT`), `DEVSESS4-AUDIT.md` (`SPEC-CURRENT`
@`99f10af58291a209d548079b0be723a8c8e86e9a`), `PITGATE2-AUDIT.md`
(STOP rc2), plus live `BISECT-PROTOCOL.md` / `OUTCOME-AUDIT.md` lines
quoted below (`logs/phase-photorec3-live.log`).

## Verdict in one line

`PHOTO-CURRENT`: 0 stale tokens in `PHOTO-INTAKE.md` live (48 lines);
every §1–§5 field token matches live BISECT Stage 1/1.5/2/3, OUTCOME
R22/R25–R27, DEVSESS4 rows 29–32, and the PITGATE2 STOP gate.
Two verbatim MISSING context gaps (no dedicated fd12 §5 field; no
standalone `(A1)` §5 label) do not flip the verdict — see below.

## Check table (check → live quote verbatim → verdict)

| # | Check | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | 48-line form? | `PHOTO-INTAKE.md` = 48 lines (live log); `OUTCOME-AUDIT.md:52` "\| `PHOTO-INTAKE.md` \| PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source \|" (= GUIDE46 "After" :25); `OUTCOME3-AUDIT.md:20` "`OUTCOME-CURRENT`: 0 stale items remain in `OUTCOME-AUDIT.md` live." | MATCH — OUTCOME3 §0 48 confirmed still live |
| 2 | §1 PIT gate token? | `PHOTO-INTAKE.md:10` "- BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)"; `:12` "- img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash"; `PITGATE2-AUDIT.md:17-19` "live dump is still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all" | MATCH — gate token + STOP field live; execution stays STOP rc2 |
| 3 | §2 discriminators (`MemoryBaseAddress=`, exception dump forms)? | `PHOTO-INTAKE.md:18` "- `MemoryBaseAddress=` line: no / yes verbatim: ____"; `:19` "- `Exception at` line: no / yes verbatim: ____"; `:21` "- 1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era."; `DEVSESS4-AUDIT.md` row 31 "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒ **both** GCD stages passed", row 32 same SEC/DXE 47-line line | MATCH — discriminator lines verbatim |
| 4 | FD2 branches §3 A/B/C + §4 next steps? | `PHOTO-INTAKE.md:25` "- [ ] (A) Same Length assert text as FD10 — last line is either `MemoryProtectionSupport.c(529)` ASSERT or `Gcd.c(2791)` ASSERT (record which + hex if shown)"; `:26` "- [ ] (B) Passes DxeCore lines — `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` present, boot past DxeCore init"; `:31` "- (A) → Stage 1.5 pristine control only if FD2 class A; then stop and report. Do not flash boot11."; `:32` "- (B) → Stage 2 boot11 only if FD2 passes DxeCore; Stage 3 outcome-B branch gate." — vs `BISECT-PROTOCOL.md:233` "(A) Same Length assert text as FD10", `:240` "(B) Passes DxeCore lines", `:263` "Gate: flash the pristine control **only if FD2 class A**", Stage 2 gate `:313` "ONLY if Stage 1 outcome is (B)" | MATCH |
| 5 | D = Stage 2 only (FD2 class B)? | `PHOTO-INTAKE.md:24` "A/B/C = Stage 1 classes. D = Stage 2 only (only if FD2 class B)."; `:28` "- [ ] (D) Same Length assert at the same location as FD10 — either candidate text verbatim, same preceding lines"; `:34` "- (D) → Stop and report; FD11 delta exonerated here, suspects remain FD3+ memmap window." — vs `BISECT-PROTOCOL.md:343` "(D) Same Length assert at the same location as FD10", `:347-351` "the FD11 delta (DWC3 pair, merged8) did **not** cause the FD10 hang … exonerates them for this hang. Suspects remain the FD3+ memmap window (Stage 3)." | MATCH |
| 6 | A1/A2/B1/B2 sub-branches §5? | `PHOTO-INTAKE.md:41` "- A2 pristine same-hang: yes/no — `(A2) Pristine same hang text`"; `:42` "- A1a seclog pass: yes/no — `(A1a) seclog passes DxeCore`, sec_log `DxeMain: MemoryBaseAddress=…` present: ____"; `:43` "- A1b seclog same-hang: yes/no — `(A1b) seclog same hang text`"; `:44` "- B1 memmaprev pass: yes/no — `(B1) memmaprev passes DxeCore lines`, `MemoryBaseAddress=` present: ____"; `:45` "- B2 memmaprev same-hang: yes/no — `(B2) memmaprev same hang text`" — vs `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines", `:301` "(A2) Pristine same hang text", `:409` "(B1) memmaprev passes DxeCore lines", `:415` "(B2) memmaprev same hang text", `:462` "(A1a) seclog passes DxeCore", `:467` "(A1b) seclog same hang text" | MATCH — all §5 sub-branch labels live; standalone `(A1)` label absence = context (MISSING below) |
| 7 | r08/r11/r09rev rows §5? | `PHOTO-INTAKE.md:46` "- R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only; record: ____"; `:47` "- R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____"; `:48` "- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____" — vs `BISECT-PROTOCOL.md:23` "2-B1a — r08rev B1-split R08-only (only after memmaprev (B1) pass photo; … flash gated on B1 photo only, first single-revert)", `:24` "2-B1b — r11rev B1-split R11-only … (sequence R08→R11→R09)", `:25` "2-B1c — r09rev B1-split R09-only … R09FD4 PASS — present, 87 desc, Heap 2/1, WLAN present"; `OUTCOME-AUDIT.md:102` R22 "`out/Mu-a71-boot-r08rev.img` — present, 1564672 B, sha256 `7518706f…1868bb`; flash-gated-on-B1-photo only" | MATCH — R08→R11→R09 sequence + gates live |
| 8 | fd12 branches? | `PHOTO-INTAKE.md` `fd12` count 0, `boot12-fd12` count 0 (live log) — NO dedicated §5 fd12 field. Live sources: `BISECT-PROTOCOL.md:26` "\| 3-FD12 — boot12-fd12 canonical FD12 (Stage 3 late flash candidate; **asset only, not a fix**; FD12BUILD PASS — present, 89 desc, DXE Heap 0x9A917000+0x012E9000, embedded byte-equal; flash gated separately — explicit go-ahead + pit-parse BOOT size ≥ img size required, not immediate next flash) \| `out/Mu-a71-boot12-fd12.img` \| 1564672 B \| `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` \|"; `OUTCOME-AUDIT.md:107` R27 "`out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash)" … "(FD12 outcome by last line — pass / same-ASSERT / different→(C))" … "NO-FLASH — none (stop and report; boot12-fd12 branches words-only, no next asset named)" … "state §2 fields per branch; do not reflash unchanged." | MISSING (context, not stale) — see STALE/MISSING below; generic §1/§2/§3 fields record an fd12 flash per R27 "§2 fields per branch", and R27 names no next asset for a §5 pointer |
| 9 | `67108864` / web-size token? | 0× in `PHOTO-INTAKE.md` live, 0× correctly absent (live log); live only as web candidate: `DEVSESS4-AUDIT.md:60` "`16384 × 4096 = 67108864` B", `BISECT3-AUDIT.md:46` "web `16384 × 4096 = 67108864` B clears arithmetically, measured-dump-governs → STOP all." Form gate stays measured pit-parse (`BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size`), never web-size GO | MATCH — correctly absent, not stale |

## STALE / MISSING verbatim

No STALE item live against `PHOTO-INTAKE.md`. Two MISSING context gaps,
flagged verbatim, neither flips `PHOTO-CURRENT` → `PHOTO-STALE`:

1. MISSING — dedicated fd12 §5 field. Verbatim absent: `PHOTO-INTAKE.md`
   has 0× `fd12` / 0× `boot12-fd12` (live log), while live
   `BISECT-PROTOCOL.md:26` carries the `3-FD12` candidate row and
   `OUTCOME-AUDIT.md:107` R27 carries "(FD12 outcome by last line —
   pass / same-ASSERT / different→(C))" with "boot12-fd12 branches
   words-only, no next asset named". Classified context, not stale:
   `OUTCOME3-AUDIT.md` row 5 recorded "PHOTO no FD12 §5 field /
   BISECT Stage-3 table no FD12 row, live-source gap not row stale";
   an fd12 photo is recorded by the generic §1 img/sha, §2
   `MemoryBaseAddress=`/`Exception at` per-branch fields and §3 A/B/C
   ticks (exactly R27's "state §2 fields per branch"), and with no
   next asset named there is no §5 next-step pointer to fill.
2. MISSING — standalone `(A1)` §5 label. Verbatim: `PHOTO-INTAKE.md`
   §5 carries `(A2)`/`(A1a)`/`(A1b)` (:41-43) but no standalone `(A1)`
   field; `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes
   DxeCore lines". Classified composite, not stale:
   `DEVSESS4-AUDIT.md` row 30 "no standalone `(A1)` §5 field label
   (A1a/A1b fields presuppose upstream A1)" ruled MATCH (composite),
   and DEVSESS4 stale count 0 (`SPEC-CURRENT`).

Context only — NOT PHOTO stale (do not flip verdict):

- `BISECT-PROTOCOL.md` Stage 2 `(D-later)` (:352) / `(D-different)`
  (:358, "map by last line in Stage 3 as outcome (C)") have no §3 tick
  of their own in PHOTO; they record via §3 (B)/(C) + §4 (C)
  map-by-last-line. Same composite class as DEVSESS4 row 29
  (§3 "tick one" (A)/(B)/(C)/(D) MATCH).

## Harness / seed / cleanup

- `scripts/test-photorec3.py` (stdlib only, `nice -n 10` ≤60s): asserts
  tokens in this audit — `PHOTO-CURRENT`, `OUTCOME-CURRENT`,
  `PRESENT (landed, 48 lines)`, `BOOT-SIZE-NOT-FOUND`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`, `47-line`,
  `67108864`, `SPEC-CURRENT`, `99f10af58291a209d548079b0be723a8c8e86e9a`,
  `out/Mu-a71-boot12-fd12.img`, `5b82dc20…ae5db15`, `r08rev`, `r11rev`,
  `r09rev`, `10cd638f…99dd0d`, `tmp/phase-photorec3/`, `test-photorec3`
  — plus live checks: PHOTO == 48 lines, §1/§2/§3/§4/§5 tokens above,
  `fd12` absent in PHOTO, OUTCOME `PRESENT (landed, 48 lines)` + R27
  fd12 short token, BISECT `3-FD12` row, DEVSESS4/BISECT3
  `SPEC-CURRENT`, OUTCOME3 `OUTCOME-CURRENT`, PITGATE2
  `BOOT-SIZE-NOT-FOUND`. Scratch only `tmp/phase-photorec3/`,
  self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-photorec3/`, flips
  token `PHOTO-CURRENT` → `PHOTO-STALE` in the copy, validates copy →
  FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-photorec3-live.log`,
  `logs/phase-photorec3-harness.log` (PASS rc0),
  `logs/phase-photorec3-seed.log` (FAIL rc1 expected),
  `logs/phase-photorec3-pass-postclean.log` (post-cleanup PASS rc0),
  `logs/phase-photorec3-cleanup.log` (scratch absent).

Deliverables only: this audit (`PHOTOREC3-AUDIT.md`),
`scripts/test-photorec3.py`, `logs/phase-photorec3-*.log`. No doc
edited, no build, no device ops in this lane.
