# PHOTOREC39-AUDIT — PHOTO-INTAKE.md form re-validated (static only)

Lane PHOTOREC39. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO doc
edits (this audit + `scripts/test-photorec39.py` + logs are the only
writes). Python reads only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-photorec39/` (seed copy, self-cleaned, verified absent at
end). Git read-only. Logs `logs/phase-photorec39-*.log`.

Sources read live: `PHOTO-INTAKE.md` live (48 lines, sha256
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`),
`PHOTOREC38-AUDIT.md` (`PHOTO-CURRENT` + 2 MISSING gaps-not-stale: no
fd12 §5 field, no standalone `(A1)` label),
`DEVSESS41-AUDIT.md` (`SPEC-CURRENT` @ probe HEAD
`6fcbe888d16a76a77953317f0918697dbc47a608`, short `6fcbe88`),
`OUTCOMERC7-AUDIT.md` (`OUTCOME-CURRENT`),
plus live `OUTCOME-AUDIT.md` / `BISECT-PROTOCOL.md` quotes
(`logs/phase-photorec39-live.log`; HEAD
`303e82028936ecff8c1f0aa0588822cfece1d4ce`, short `303e820`, at probe
time).
Git diff `046a34b9228f93cce79e75a876f78657bfd7aa2c..HEAD` (short
`046a34b`, PHOTOREC38 probe HEAD),
`6fcbe888d16a76a77953317f0918697dbc47a608..HEAD` (short `6fcbe88`,
DEVSESS41 probe HEAD),
`8aa079a3f3e44afeeba4351f2322b1c39e68e6ea..HEAD` (short
`8aa079a`, PHOTOREC37 probe HEAD),
`cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502..HEAD` (short `cc7d3b7`,
DEVSESS40 probe HEAD),
`093a3aec29c966d0f660da13fcca2df228e27078..HEAD` (short `093a3ae`,
OUTCOMERC7 probe HEAD),
`9e99e450a89a692f4df4c74cdd0f9071b978b7bf..HEAD` (short `9e99e45`, PHOTOREC36 probe HEAD),
`15b63f7062dd51c688103bc94a31935d64574298..HEAD` (short `15b63f7`, PHOTOREC35 probe HEAD),
`0a1a50d0490fe816f3232a587f84af70e4927d56..HEAD` (short `0a1a50d`,
DEVSESS38 probe HEAD),
`feb60d108e2e7c20cf703b6fd4b6ed97dd92158b..HEAD` (short `feb60d1`,
DEVSESS39 probe HEAD),
`cfdbd53255a7923924e467483b7e52ccb9d1950f..HEAD` (short `cfdbd53`),
`284f6d29fdc953532a21600ef5806147f109bac4..HEAD` (short `284f6d2`),
`627871049c702d252f444767e810e6df7c1eb1ca..HEAD` (short `6278710`),
`f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2..HEAD` (short `f5e76ef`),
`9e44f179874847c369589714d11e4745a37d5726..HEAD` (short `9e44f17`)
over `PHOTO-INTAKE.md` / `OUTCOME-AUDIT.md` /
`BISECT-PROTOCOL.md` = empty; worktree-vs-HEAD over same = empty
(`logs/phase-photorec39-git.log`).

## Verdict in one line

`PHOTO-CURRENT`: 0 stale tokens in `PHOTO-INTAKE.md` live (48 lines,
sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
unchanged since PHOTOREC38); every §1–§5 field token matches live
BISECT Stage 1/1.5/2/3, OUTCOME-CURRENT R01–R27, DEVSESS41
`SPEC-CURRENT` @ `6fcbe88` rows 29–32, and the PIT gate. The 2
PHOTOREC38 MISSING context gaps (no fd12 §5 field, no standalone
`(A1)` label) are still absent and remain gaps-not-stale. Not
`PHOTO-STALE`.

## Check table (check → live quote verbatim → verdict)

| # | Check | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | 48-line form? | `PHOTO-INTAKE.md` = 48 lines live, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` (= PHOTOREC38); `OUTCOME-AUDIT.md:52` "`PHOTO-INTAKE.md` \| PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source"; `OUTCOMERC7-AUDIT.md` "`OUTCOME-CURRENT`: 0 stale items live in `OUTCOME-AUDIT.md`" + §0 48-line token live | MATCH — 48-line token form as found |
| 2 | §1 PIT gate token? | `PHOTO-INTAKE.md:10` "- BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)"; `:12` "- img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash"; `DEVSESS41-AUDIT.md` row 29 `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size checked` MATCH | MATCH — gate token live |
| 3 | §2 discriminators (`MemoryBaseAddress=`, `Exception at`, SEC/DXE)? | `PHOTO-INTAKE.md:18` "- `MemoryBaseAddress=` line: no / yes verbatim: ____"; `:19` "- `Exception at` line: no / yes verbatim: ____"; `:21` "- 1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era."; `DEVSESS41-AUDIT.md` rows 31/32 same `MemoryBaseAddress` + SEC era / DXE era / 47-line discriminators MATCH | MATCH |
| 4 | FD2 branches §3 A/B/C + §4 next steps? | `PHOTO-INTAKE.md:25` "- [ ] (A) Same Length assert text as FD10 — last line is either `MemoryProtectionSupport.c(529)` ASSERT or `Gcd.c(2791)` ASSERT (record which + hex if shown)"; `:26` "- [ ] (B) Passes DxeCore lines — `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` present, boot past DxeCore init"; `:27` "- [ ] (C) Different hang text — record verbatim, name last line exactly; do not force into (A) or (B)"; `:31` "- (A) → Stage 1.5 pristine control only if FD2 class A; then stop and report. Do not flash boot11."; `:32` "- (B) → Stage 2 boot11 only if FD2 passes DxeCore; Stage 3 outcome-B branch gate."; `:33` "- (C) → Stop and report verbatim" | MATCH |
| 5 | D = Stage 2 only (FD2 class B)? | `PHOTO-INTAKE.md:24` "A/B/C = Stage 1 classes. D = Stage 2 only (only if FD2 class B)."; `:28` "- [ ] (D) Same Length assert at the same location as FD10 — either candidate text verbatim, same preceding lines"; `:34` "- (D) → Stop and report; FD11 delta exonerated here, suspects remain FD3+ memmap window." | MATCH |
| 6 | §5 sub-branches A2/A1a/A1b/B1/B2? | `PHOTO-INTAKE.md:41` "- A2 pristine same-hang: yes/no — `(A2) Pristine same hang text`"; `:42` "- A1a seclog pass: yes/no — `(A1a) seclog passes DxeCore`, sec_log `DxeMain: MemoryBaseAddress=…` present: ____"; `:43` "- A1b seclog same-hang: yes/no — `(A1b) seclog same hang text`"; `:44` "- B1 memmaprev pass: yes/no — `(B1) memmaprev passes DxeCore lines`, `MemoryBaseAddress=` present: ____"; `:45` "- B2 memmaprev same-hang: yes/no — `(B2) memmaprev same hang text`" — vs `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines", `:301` "(A2) Pristine same hang text", `:409` "(B1) memmaprev passes DxeCore lines", `:415` "(B2) memmaprev same hang text", `:462` "(A1a) seclog passes DxeCore", `:467` "(A1b) seclog same hang text" | MATCH — labels live; standalone `(A1)` gap = row 9 |
| 7 | r08/r11/r09rev rows §5? | `PHOTO-INTAKE.md:46` "- R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only; record: ____"; `:47` "- R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____"; `:48` "- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____" — vs `BISECT-PROTOCOL.md:23-25` 2-B1a/2-B1b/2-B1c r08rev/r11rev/r09rev same sequence R08→R11→R09 | MATCH |
| 8 | fd12 branches? Dedicated §5 field? | `PHOTO-INTAKE.md` `fd12` count 0, `boot12-fd12` count 0 (live log) — NO dedicated §5 fd12 field. Live sources: `BISECT-PROTOCOL.md:26` "3-FD12 — boot12-fd12 canonical FD12 (Stage 3 late flash candidate; **asset only, not a fix**; … flash gated sepa…" + `out/Mu-a71-boot12-fd12.img`; `OUTCOME-AUDIT.md:107` R27 "`out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash)" … "boot12-fd12 branches words-only, no next asset named" | MISSING (context, not stale) — see STALE/MISSING; generic §1/§2/§3 fields record an fd12 flash per R27 "state §2 fields per branch", no next asset named for a §5 pointer |
| 9 | Standalone `(A1)` §5 label? | `PHOTO-INTAKE.md` §5 (:41-43) carries `(A2)`/`(A1a)`/`(A1b)` but standalone `(A1)` count 0 in §5 (live log regex `\(A1\)(?![ab])` = 0); `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes DxeCore lines" and `:487` "(A1) pristine passes DxeCore lines (MemoryBaseAddress)"; `DEVSESS41-AUDIT.md` row 30 "no standalone `(A1)` §5 field label (A1a/A1b fields presuppose upstream A1)" ruled MATCH (composite) via `PHOTOREC38-AUDIT.md` MISSING #2 | MISSING (context, not stale) — see STALE/MISSING |
| 10 | `67108864` / web-size token? | 0× in `PHOTO-INTAKE.md` live (live log), correctly absent; live only as web candidate: `DEVSESS41-AUDIT.md` "`16384 × 4096 = 67108864` B" (row 16), `SPEC-CURRENT` @ `6fcbe88`; `OUTCOMERC7-AUDIT.md` row 4 same web-only ruling, gate stays measured pit-parse. Form gate stays `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size`, never web-size GO | MATCH — correctly absent, not stale |

## STALE / MISSING verbatim

No STALE item live against `PHOTO-INTAKE.md`. Two MISSING context
gaps from PHOTOREC38, still absent verbatim, neither flips
`PHOTO-CURRENT` → `PHOTO-STALE` (gaps-not-stale):

1. MISSING — dedicated fd12 §5 field. Verbatim absent: `PHOTO-INTAKE.md`
   has 0× `fd12` / 0× `boot12-fd12` (live log), while live
   `BISECT-PROTOCOL.md:26` carries the `3-FD12` candidate row and
   `OUTCOME-AUDIT.md:107` R27 carries "boot12-fd12 branches
   words-only, no next asset named". Gaps-not-stale evidence:
   `PHOTOREC38-AUDIT.md` MISSING #1 + `DEVSESS41-AUDIT.md` STALE-search row
   "`fd12` in `PHOTO-INTAKE.md` §5 (dedicated field) | 0× live …
   `PHOTOREC38-AUDIT.md` MISSING #1, `PHOTO-CURRENT` unchanged";
   `OUTCOMERC7-AUDIT.md` rows 2–3 confirm
   §0 48-line token + §2 `out/Mu-a71-boot12-fd12.img` row live
   (1564672 B, `5b82dc20…ae5db15`). An fd12 photo is recorded by
   generic §1 img/sha, §2 `MemoryBaseAddress=`/`Exception at`
   per-branch fields and §3 A/B/C ticks (R27 "state §2 fields per
   branch"), and with no next asset named there is no §5 next-step
   pointer. PHOTO sha unchanged (`3ea90e22…7156cb`) since PHOTOREC38,
   git diff vs `046a34b` (PHOTOREC38 probe HEAD), vs `6fcbe88`
   (DEVSESS41 probe HEAD), vs `8aa079a` (PHOTOREC37 probe HEAD), vs `cc7d3b7`
   (DEVSESS40 probe HEAD), vs `093a3ae` (OUTCOMERC7 probe HEAD), vs `9e99e45`,
   vs `15b63f7`, vs `0a1a50d`, vs `feb60d1` (DEVSESS39 probe HEAD),
   vs `cfdbd53`, vs `284f6d2`, vs `6278710`, vs `f5e76ef` and vs `9e44f17`
   over PHOTO = empty (live log), so no drift introduced this lane.
2. MISSING — standalone `(A1)` §5 label. Verbatim: §5 carries
   `(A2)`/`(A1a)`/`(A1b)` (`PHOTO-INTAKE.md:41-43`) but no standalone
   `(A1)` field (live log §§39-48 regex count 0, excluding A1a/A1b);
   `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes DxeCore
   lines". Gaps-not-stale evidence: `PHOTOREC38-AUDIT.md` MISSING #2
   + `DEVSESS41-AUDIT.md` row 30 composite MATCH
   ("no standalone `(A1)` §5 field label — `PHOTOREC38-AUDIT.md`
   MISSING #2, not stale", `SPEC-CURRENT` @
   `6fcbe88`). PHOTO sha unchanged
   since PHOTOREC38, so no drift introduced this lane.

## Harness / seed / cleanup

- `scripts/test-photorec39.py` (stdlib only, `nice -n 10` ≤60s): asserts
  tokens in this audit — `PHOTO-CURRENT`, `OUTCOME-CURRENT`,
  `SPEC-CURRENT`, `PRESENT (landed, 48 lines)`, `BOOT-SIZE-NOT-FOUND`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`,
  `47-line`, `67108864`,
  `303e82028936ecff8c1f0aa0588822cfece1d4ce`, `303e820`,
  `046a34b9228f93cce79e75a876f78657bfd7aa2c`, `046a34b`,
  `6fcbe888d16a76a77953317f0918697dbc47a608`, `6fcbe88`,
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, `cc7d3b7`,
  `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`, `8aa079a`,
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`, `9e99e45`,
  `15b63f7062dd51c688103bc94a31935d64574298`, `15b63f7`,
  `0a1a50d0490fe816f3232a587f84af70e4927d56`, `0a1a50d`,
  `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, `feb60d1`,
  `284f6d29fdc953532a21600ef5806147f109bac4`, `284f6d2`,
  `627871049c702d252f444767e810e6df7c1eb1ca`, `6278710`,
  `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`, `f5e76ef`,
  `9e44f179874847c369589714d11e4745a37d5726`, `9e44f17`,
  `093a3aec29c966d0f660da13fcca2df228e27078`, `093a3ae`,
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`, `cfdbd53`,
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  `out/Mu-a71-boot12-fd12.img`, `5b82dc20…ae5db15`, `1564672`,
  `boot12-fd12 branches words-only, no next asset named`,
  `MemoryProtectionSupport.c(529)`, `Gcd.c(2791)`,
  `r08rev`, `r11rev`, `r09rev`, `10cd638f…99dd0d`, `(A2)`, `(A1a)`,
  `(A1b)`, `(B1)`, `(B2)`, `PHOTOREC38`, `OUTCOMERC7`, `DEVSESS41`,
  `DEVSESS40`, `DEVSESS39`, `tmp/phase-photorec39/`, `test-photorec39` — plus live checks:
  PHOTO == 48 lines + sha, §1 PIT gate, §2 discriminators, §3/§4
  FD2 A/B/C/D branches, §5 A2/A1a/A1b/B1/B2 + R08/R11/R09 rows,
  `fd12` absent in PHOTO + standalone `(A1)` absent in §5 (both
  gaps-not-stale), `67108864` absent in PHOTO, OUTCOME
  `PRESENT (landed, 48 lines)` + R27 fd12, BISECT `3-FD12` row,
  OUTCOMERC7 `OUTCOME-CURRENT`, DEVSESS41 `SPEC-CURRENT` @ `6fcbe88`,
  PHOTOREC38 `PHOTO-CURRENT`. Scratch only `tmp/phase-photorec39/`,
  self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-photorec39/`, flips
  token `PHOTO-CURRENT` → `PHOTO-STALE` in the copy, validates copy →
  FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-photorec39-live.log`,
  `logs/phase-photorec39-git.log`,
  `logs/phase-photorec39-harness.log` (PASS rc0),
  `logs/phase-photorec39-seed.log` (FAIL rc1 expected),
  `logs/phase-photorec39-pass-postclean.log` (post-cleanup PASS rc0),
  `logs/phase-photorec39-cleanup.log` (scratch absent).

Deliverables only: this audit (`PHOTOREC39-AUDIT.md`),
`scripts/test-photorec39.py`, `logs/phase-photorec39-*.log`. No doc
edited, no build, no device ops in this lane.
