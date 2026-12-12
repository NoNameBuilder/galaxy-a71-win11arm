# PHOTOREC55-AUDIT — PHOTO-INTAKE.md form re-validated (static only)

Lane PHOTOREC55. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO doc
edits (this audit + `scripts/test-photorec55.py` + logs are the only
writes). Python reads only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-photorec55/` (seed copy, self-cleaned, verified absent at
end). Git read-only. Logs `logs/phase-photorec55-*.log`.

Sources read live: `PHOTO-INTAKE.md` live (48 lines, sha256
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`),
`PHOTOREC54-AUDIT.md` (`PHOTO-CURRENT` + 2 MISSING gaps-not-stale: no
fd12 §5 field, no standalone `(A1)` label),
`DEVSESS57-AUDIT.md` (`SPEC-CURRENT` @
`2093a462536e7c0b38b2ed21b71738c9fe4962f7`, short `2093a46`),
`OUTCOMERC7-AUDIT.md` (`OUTCOME-CURRENT`),
plus live `OUTCOME-AUDIT.md` / `BISECT-PROTOCOL.md` quotes
(`logs/phase-photorec55-live.log`; HEAD
`2093a462536e7c0b38b2ed21b71738c9fe4962f7`, short `2093a46`, at probe
time).
Git diff `2093a462536e7c0b38b2ed21b71738c9fe4962f7..HEAD` (short
`2093a46`, DEVSESS57 probe HEAD),
`897e79cd00d160359fec77611728cadb8a8714a5..HEAD` (short
`897e79c`, PHOTOREC54/DEVSESS56 probe HEAD),
`451ba728982b6820e2fc14e4eb093ed23d8ac89c..HEAD` (short
`451ba72`, DEVSESS55 probe HEAD),
`51b5981fc18f32f29436e2dc46e14815040d69a4..HEAD` (short
`51b5981`, DEVSESS54 probe HEAD),
`62d86e9520239bfe2eca67df3c2bf5b4b7cf298c..HEAD` (short
`62d86e9`, PHOTOREC52 probe HEAD),
`093a3aec29c966d0f660da13fcca2df228e27078..HEAD` (short
`093a3ae`,
OUTCOMERC7 probe HEAD)
over `PHOTO-INTAKE.md` / `OUTCOME-AUDIT.md` /
`BISECT-PROTOCOL.md` = empty (0 B each);
worktree-vs-HEAD over same = empty (`logs/phase-photorec55-git.log`).

## Verdict in one line

`PHOTO-CURRENT`: 0 stale tokens in `PHOTO-INTAKE.md` live (48 lines,
sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
unchanged since PHOTOREC54); every §1–§5 field token matches live
BISECT Stage 1/1.5/2/3, OUTCOME-CURRENT R01–R27, DEVSESS57
`SPEC-CURRENT` @ `2093a46` rows 28–32, and the PIT gate. The 2
PHOTOREC54 MISSING context gaps (no fd12 §5 field, no standalone
`(A1)` label) are still absent and remain gaps-not-stale. Not
`PHOTO-STALE`.

## Check table (check → live quote verbatim → verdict)

| # | Check | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | 48-line form? | `PHOTO-INTAKE.md` = 48 lines live, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` (= PHOTOREC54); `OUTCOME-AUDIT.md:52` "`PHOTO-INTAKE.md` \| PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source"; `OUTCOMERC7-AUDIT.md` "`OUTCOME-CURRENT`: 0 stale items live in `OUTCOME-AUDIT.md`" + §0 48-line token live | MATCH — 48-line token form as found |
| 2 | §1 PIT gate token? | `PHOTO-INTAKE.md:10` "- BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)"; `:12` "- img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash"; `DEVSESS57-AUDIT.md` row 29 `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size checked` MATCH | MATCH — gate token live |
| 3 | §2 discriminators (`MemoryBaseAddress=`, `Exception at`, SEC/DXE)? | `PHOTO-INTAKE.md:18` "- `MemoryBaseAddress=` line: no / yes verbatim: ____"; `:19` "- `Exception at` line: no / yes verbatim: ____"; `:21` "- 1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era."; `DEVSESS57-AUDIT.md` rows 31/32 same `MemoryBaseAddress` + SEC era / DXE era / 47-line discriminators MATCH | MATCH |
| 4 | FD2 branches §3 A/B/C + §4 next steps? | `PHOTO-INTAKE.md:25` "- [ ] (A) Same Length assert text as FD10 — last line is either `MemoryProtectionSupport.c(529)` ASSERT or `Gcd.c(2791)` ASSERT (record which + hex if shown)"; `:26` "- [ ] (B) Passes DxeCore lines — `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` present, boot past DxeCore init"; `:27` "- [ ] (C) Different hang text — record verbatim, name last line exactly; do not force into (A) or (B)"; `:31` "- (A) → Stage 1.5 pristine control only if FD2 class A; then stop and report. Do not flash boot11."; `:32` "- (B) → Stage 2 boot11 only if FD2 passes DxeCore; Stage 3 outcome-B branch gate."; `:33` "- (C) → Stop and report verbatim" | MATCH |
| 5 | D = Stage 2 only (FD2 class B)? | `PHOTO-INTAKE.md:24` "A/B/C = Stage 1 classes. D = Stage 2 only (only if FD2 class B)."; `:28` "- [ ] (D) Same Length assert at the same location as FD10 — either candidate text verbatim, same preceding lines"; `:34` "- (D) → Stop and report; FD11 delta exonerated here, suspects remain FD3+ memmap window." | MATCH |
| 6 | §5 sub-branches A2/A1a/A1b/B1/B2? | `PHOTO-INTAKE.md:41` "- A2 pristine same-hang: yes/no — `(A2) Pristine same hang text`"; `:42` "- A1a seclog pass: yes/no — `(A1a) seclog passes DxeCore`, sec_log `DxeMain: MemoryBaseAddress=…` present: ____"; `:43` "- A1b seclog same-hang: yes/no — `(A1b) seclog same hang text`"; `:44` "- B1 memmaprev pass: yes/no — `(B1) memmaprev passes DxeCore lines`, `MemoryBaseAddress=` present: ____"; `:45` "- B2 memmaprev same-hang: yes/no — `(B2) memmaprev same hang text`" — vs `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines", `:301` "(A2) Pristine same hang text", `:409` "(B1) memmaprev passes DxeCore lines", `:415` "(B2) memmaprev same hang text", `:462` "(A1a) seclog passes DxeCore", `:467` "(A1b) seclog same hang text" | MATCH — labels live; standalone `(A1)` gap = row 9 |
| 7 | r08/r11/r09rev rows §5? | `PHOTO-INTAKE.md:46` "- R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only; record: ____"; `:47` "- R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____"; `:48` "- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____" — vs `BISECT-PROTOCOL.md:23-25` 2-B1a/2-B1b/2-B1c r08rev/r11rev/r09rev same sequence R08→R11→R09 | MATCH |
| 8 | fd12 branches? Dedicated §5 field? | `PHOTO-INTAKE.md` `fd12` count 0, `boot12-fd12` count 0 (live log) — NO dedicated §5 fd12 field. Live sources: `BISECT-PROTOCOL.md:26` "3-FD12 — boot12-fd12 canonical FD12 (Stage 3 late flash candidate; **asset only, not a fix**; … flash gated separately…" + `out/Mu-a71-boot12-fd12.img`; `OUTCOME-AUDIT.md:107` R27 "`out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash)" … "boot12-fd12 branches words-only, no next asset named" | MISSING (context, not stale) — see STALE/MISSING; generic §1/§2/§3 fields record an fd12 flash per R27 "state §2 fields per branch", no next asset named for a §5 pointer |
| 9 | Standalone `(A1)` §5 label? | `PHOTO-INTAKE.md` §5 (:41-43) carries `(A2)`/`(A1a)`/`(A1b)` but standalone `(A1)` count 0 in §5 (live log regex `\(A1\)(?![ab])` = 0); `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes DxeCore lines"; `DEVSESS57-AUDIT.md` row 30 "no standalone `(A1)` §5 field label (A1a/A1b fields presuppose upstream A1)" ruled MATCH (composite) via `PHOTOREC54-AUDIT.md` MISSING #2 | MISSING (context, not stale) — see STALE/MISSING |
| 10 | `67108864` / web-size token? | 0× in `PHOTO-INTAKE.md` live (live log), correctly absent; live only as web candidate: `DEVSESS57-AUDIT.md` "`16384 × 4096 = 67108864` B" (row 16), `SPEC-CURRENT` @ `2093a46`; `OUTCOMERC7-AUDIT.md` row 4 same web-only ruling, gate stays measured pit-parse. Form gate stays `BOOT-SIZE-NOT-FOUND`, `img size ≤ BOOT size`, never web-size GO | MATCH — correctly absent, not stale |

## STALE / MISSING verbatim

No STALE item live against `PHOTO-INTAKE.md`. Two MISSING context
gaps from PHOTOREC54, still absent verbatim, neither flips
`PHOTO-CURRENT` → `PHOTO-STALE` (gaps-not-stale):

1. MISSING — dedicated fd12 §5 field. Verbatim absent: `PHOTO-INTAKE.md`
   has 0× `fd12` / 0× `boot12-fd12` (live log), while live
   `BISECT-PROTOCOL.md:26` carries the `3-FD12` candidate row and
   `OUTCOME-AUDIT.md:107` R27 carries "boot12-fd12 branches
   words-only, no next asset named". Gaps-not-stale evidence:
   `PHOTOREC54-AUDIT.md` MISSING #1 + `DEVSESS57-AUDIT.md` STALE-search row
   "`fd12` in `PHOTO-INTAKE.md` §5 (dedicated field) | 0× live …
   `PHOTOREC54-AUDIT.md` MISSING #1, `PHOTO-CURRENT` unchanged";
   `OUTCOMERC7-AUDIT.md` rows 2–3 confirm
   §0 48-line token + §2 `out/Mu-a71-boot12-fd12.img` row live
   (1564672 B, `5b82dc20…ae5db15`). An fd12 photo is recorded by
   generic §1 img/sha, §2 `MemoryBaseAddress=`/`Exception at`
   per-branch fields and §3 A/B/C ticks (R27 "state §2 fields per
   branch"), and with no next asset named there is no §5 next-step
   pointer. PHOTO sha unchanged (`3ea90e22…7156cb`) since PHOTOREC54,
   git diff vs `2093a46` (DEVSESS57 probe HEAD), vs `897e79c` (PHOTOREC54 probe HEAD), vs `451ba72` (DEVSESS55 probe HEAD),
   vs `51b5981` (DEVSESS54 probe HEAD),
   vs `62d86e9` (PHOTOREC52 probe HEAD), vs `093a3ae` (OUTCOMERC7 probe HEAD) over PHOTO = empty (live log), so no
   drift introduced this lane.
2. MISSING — standalone `(A1)` §5 label. Verbatim: §5 carries
   `(A2)`/`(A1a)`/`(A1b)` (`PHOTO-INTAKE.md:41-43`) but no standalone
   `(A1)` field (live log §§39-48 regex count 0, excluding A1a/A1b);
   `BISECT-PROTOCOL.md:295` defines "(A1) Pristine passes DxeCore
   lines". Gaps-not-stale evidence: `PHOTOREC54-AUDIT.md` MISSING #2
   + `DEVSESS57-AUDIT.md` row 30 composite MATCH
   ("no standalone `(A1)` §5 field label — `PHOTOREC54-AUDIT.md`
   MISSING #2, not stale", `SPEC-CURRENT` @
   `2093a462536e7c0b38b2ed21b71738c9fe4962f7`).
   PHOTO sha unchanged since PHOTOREC54, so no drift introduced
   this lane.

## Harness / seed / cleanup

- `scripts/test-photorec55.py` (stdlib only, `nice -n 10` ≤60s): asserts
  tokens in this audit — `PHOTO-CURRENT`, `PHOTO-STALE`, `OUTCOME-CURRENT`,
  `SPEC-CURRENT`, `PRESENT (landed, 48 lines)`, `BOOT-SIZE-NOT-FOUND`,
  `MemoryBaseAddress=`, `Exception at`, `SEC era`, `DXE era`,
  `47-line`, `67108864`,
  `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, `2093a46`,
  `897e79cd00d160359fec77611728cadb8a8714a5`, `897e79c`,
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c`, `451ba72`,
  `51b5981fc18f32f29436e2dc46e14815040d69a4`, `51b5981`,
  `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c`, `62d86e9`,
  `093a3aec29c966d0f660da13fcca2df228e27078`, `093a3ae`,
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  `out/Mu-a71-boot12-fd12.img`, `5b82dc20…ae5db15`, `1564672`,
  `boot12-fd12 branches words-only, no next asset named`,
  `MemoryProtectionSupport.c(529)`, `Gcd.c(2791)`,
  `r08rev`, `r11rev`, `r09rev`, `10cd638f…99dd0d`, `(A2)`, `(A1a)`,
  `(A1b)`, `(B1)`, `(B2)`, `PHOTOREC54`, `PHOTOREC53`, `OUTCOMERC7`,
  `DEVSESS57`, `DEVSESS56`,
  `tmp/phase-photorec55/`, `test-photorec55` — plus live checks:
  PHOTO == 48 lines + sha, §1 PIT gate, §2 discriminators, §3/§4
  FD2 A/B/C/D branches, §5 A2/A1a/A1b/B1/B2 + R08/R11/R09 rows,
  `fd12` absent in PHOTO + standalone `(A1)` absent in §5 (both
  gaps-not-stale), `67108864` absent in PHOTO, OUTCOME
  `PRESENT (landed, 48 lines)` + R27 fd12, BISECT `3-FD12` row,
  OUTCOMERC7 `OUTCOME-CURRENT`, DEVSESS57 `SPEC-CURRENT` @ `2093a46`,
  PHOTOREC54 `PHOTO-CURRENT`. Scratch only `tmp/phase-photorec55/`,
  self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-photorec55/`, flips
  token `PHOTO-CURRENT` → `PHOTO-STALE` in the copy, validates copy →
  FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-photorec55-live.log`,
  `logs/phase-photorec55-git.log`,
  `logs/phase-photorec55-harness.log` (PASS rc0),
  `logs/phase-photorec55-seed.log` (FAIL rc1 expected),
  `logs/phase-photorec55-pass-postclean.log` (post-cleanup PASS rc0),
  `logs/phase-photorec55-cleanup.log` (scratch absent).

Deliverables only: this audit (`PHOTOREC55-AUDIT.md`),
`scripts/test-photorec55.py`, `logs/phase-photorec55-*.log`. No doc
edited, no build, no device ops in this lane.
