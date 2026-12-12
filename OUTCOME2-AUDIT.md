# OUTCOME2-AUDIT — OUTCOME-AUDIT.md decision rows re-validated vs live BISECT/PHOTO (static only)

Lane OUTCOME2. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops, NO doc edits (this audit + `scripts/test-outcome2.py` + logs are the
only writes). Python reads only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-outcome2/` (seed copy, self-cleaned, verified absent at end).
Git read-only. Logs `logs/phase-outcome2-*.log`.

Sources read live: `OUTCOME-AUDIT.md` (188 lines, `DECISION-ROWS: 27`),
`BISECT3-AUDIT.md` (`SPEC-CURRENT`, GUIDE45 fold RESOLVED),
`DEVSESS4-AUDIT.md` (`SPEC-CURRENT` @`99f10af58291a209d548079b0be723a8c8e86e9a`),
`PHOTO-INTAKE.md` (48 lines live), `BISECT-PROTOCOL.md` (543 lines live,
GUIDE45 AP form). HEAD moved during this lane under parallel commits
(`a74fa3a…` at first read, `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` at
live-log read); load-bearing check:
`git diff --name-only 99f10af..HEAD -- BISECT-PROTOCOL.md PHOTO-INTAKE.md OUTCOME-AUDIT.md`
empty (DEVSESS4 sources unchanged since `99f10af`; `logs/phase-outcome2-live.log`).

## Verdict in one line

`OUTCOME-STALE` (narrow): decision rows R01–R27 themselves MATCH live
BISECT/PHOTO (27/27, see table); stale list = (1) §0 snapshot
`PHOTO-INTAKE.md` "37 lines" vs live 48 lines, (2) §2 asset-gate table
missing `out/Mu-a71-boot12-fd12.img` row. PIT `67108864` token MISSING
from OUTCOME/BISECT/PHOTO (live only in DEVSESS4/BISECT3, web candidate,
not a flash GO) — context note, not a row defect. No row-class stale.

Counts (live this lane): `DECISION-ROWS: 27` token == R-row count 27
(R01..R27 sequential, no dup/gap); `AMBIGUITY-ROWS: 8` == AM rows 8;
`NOFLASH-ROWS: 6` == NF rows 6. Row-count discrepancy: none.

## Row-class table (OUTCOME row-class → live quote → verdict)

| # | Row-class checked | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | FD2 Stage 1 context + (A)/(B)/(C) R01–R12 | `BISECT-PROTOCOL.md:163` "## Stage 1 — FD2 bisect image (always first)"; `:233` "- **(A) Same Length assert text as FD10** — last line is either"; `:240` "- **(B) Passes DxeCore lines** — the photo shows"; `:246-247` "`MemoryProfileInit` alone with nothing after it is **not** (B) — that is outcome (C), priming window."; Stage-3 table `:491` "(C) `Failed to Locate "DXE Heap" Memory Region!` last", `:492` "(C) `MemoryProfileInit …` last, nothing after", `:493` "(C) `DxeMain: MemoryBaseAddress=…` last, nothing after", `:494` "(C) `Loading driver <GUID>` / `Loading driver at … <name>.efi` last", `:496` "(C) No text after SEC banner"; `PHOTO-INTAKE.md:21` "1-line `Exception at` only = SEC era; ~47-line dump ending ASSERT = DXE era." (R09/R10), `:25-27` (A)/(B)/(C) tick lines, `:31-33` "(A) → Stage 1.5 pristine control only if FD2 class A" / "(B) → Stage 2 boot11 only if FD2 passes DxeCore" / "(C) → Stop and report verbatim" | MATCH R01–R12 ((A) 529/Gcd → pristine R02/R03; (B) → boot11 R04; (C) subcases R05–R12 NO-FLASH) |
| 2 | Pristine branch R13–R15 | `BISECT-PROTOCOL.md:261` "## Stage 1.5 — pristine control (ONLY if Stage 1 outcome is (A))"; `:295` "- **(A1) Pristine passes DxeCore lines** — the photo shows"; `:301` "- **(A2) Pristine same hang text** — last line is either"; `:308-309` "- Different hang text — record verbatim; map by last line in Stage 3 as outcome (C), do not force it into (A1)/(A2)."; `PHOTO-INTAKE.md:41` "- A2 pristine same-hang: yes/no — `(A2) Pristine same hang text`" | MATCH R13 (A1 → seclog), R14 (A2 NO-FLASH), R15 (different → C) |
| 3 | Seclog branch R16–R18 | `BISECT-PROTOCOL.md:428` "Gate: flash seclog **only if FD2 class A1** (Stage 1.5 outcome (A1):"; `:434-439` "DEBUG reroutes FrameBufferSerialPortLib → SecLogSerialPortLib — screen shows only non-DEBUG ASSERT/console output, GCD DEBUG lines disappear, and absence of GCD lines on a photo ≠ GCD not reached. sec_log (`/proc/last_kmsg`) readout is required instead"; `:462` "- **(A1a) seclog passes DxeCore** — no candidate ASSERT on"; `:467` "- **(A1b) seclog same hang text** — either candidate ASSERT"; `:472` "- Different hang text — record verbatim (+ sec_log); map by"; `PHOTO-INTAKE.md:42-43` "(A1a) seclog passes DxeCore" / "(A1b) seclog same hang text" | MATCH R16/R17/R18 (all NO-FLASH after seclog) |
| 4 | Boot11 branch R19–R21 | `BISECT-PROTOCOL.md:313` "## Stage 2 — boot11 image (ONLY if Stage 1 outcome is (B))"; `:343` "- **(D) Same Length assert at the same location as FD10** —"; `:352` "- **(D-later) Passes DxeCore, hangs/fails later** — MemoryBaseAddress"; `:358` "- **(D-different) Different pre-DxeCore text / no text** —"; `PHOTO-INTAKE.md:24` "A/B/C = Stage 1 classes. D = Stage 2 only (only if FD2 class B).", `:28` "(D) Same Length assert at the same location as FD10", `:34` "(D) → Stop and report; FD11 delta exonerated here, suspects remain FD3+ memmap window." | MATCH R19/R20/R21. Composite note (not stale): Stage-2 `:361-362` "Stop and report with the class letter. Do not flash anything further under this protocol." vs Stage-3 memmaprev gate row 5 — OUTCOME R22/AM7 already keys memmaprev on FD2-B photo + main-agent Stage-3 go, quoting DT-10 `:375-376` (row 5) |
| 5 | Memmaprev branch R22–R24 | `BISECT-PROTOCOL.md:372` "Gate: flash memmaprev **only if FD2 outcome-B photo** (Stage 1 class"; `:375-376` "DT-10 sequence `FD2=B → boot11 D` → memmap-revert variants, FULLREV last"; `:401` "heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img"; `:409` "- **(B1) memmaprev passes DxeCore lines** — the photo shows"; `:415` "- **(B2) memmaprev same hang text** — last line is either"; `:418-420` "cause in R12/R14 or later-stack ... backups `FD12-MM-R12OFF` / `FD12-MM-R14OFF` next."; `:421` "- Different hang text — record verbatim; map by last line in"; `PHOTO-INTAKE.md:44-45` "(B1) memmaprev passes DxeCore lines" / "(B2) memmaprev same hang text" | MATCH R22 (B1 → r08rev, row 6), R23 (B2 NO-FLASH; `FD12-MM-R12OFF`/`FD12-MM-R14OFF` named in BISECT, no such img in Artifacts :17-27), R24 (different → C) |
| 6 | r08rev/r11rev/r09rev splits R22/R25/R26 | `BISECT-PROTOCOL.md:23` "2-B1a — r08rev B1-split R08-only (only after memmaprev (B1) pass photo; **asset only, not a fix**; flash gated on B1 photo only, first single-revert) \| `out/Mu-a71-boot-r08rev.img` \| 1564672 B \| `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`"; `:24` r11rev "only on B1 photo sequence after r08rev split ... (sequence R08→R11→R09), not immediate next flash" `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`; `:25` r09rev "only on B1 photo sequence after r11rev split ... (R08→R11→R09), sequence-gated after r11rev, not immediate next flash" `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`; `PHOTO-INTAKE.md:46` "R08-split next-step (B1 only): `r08rev` flash-gated-on-B1-photo — `out/Mu-a71-boot-r08rev.img`, flash-gated-on-B1-photo only"; `:47` "R11-split next-step (R25, B1-split R11-only, after R08): `r11rev` flash-gated-on-B1-photo-sequence — `out/Mu-a71-boot-r11rev.img`"; `:48` "R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` ... (sequence R08→R11→R09)" | MATCH R22/R25/R26 flash sequence R08→R11→R09, all "not immediate" / sequence-gated. SPLITSPEC wording in OUTCOME R25/R26 paraphrases case ("revert R08 first" vs SPLITSPEC "**Revert R08 first** (flash V-R08only first ...)"; "moves to V-R09only, then V-R11only" verbatim there) — meaning current, wording note only |
| 7 | FD12 R27 | `BISECT-PROTOCOL.md:26` "3-FD12 — boot12-fd12 canonical FD12 (Stage 3 late flash candidate; **asset only, not a fix**; FD12BUILD PASS — present, 89 desc, DXE Heap 0x9A917000+0x012E9000, embedded byte-equal; flash gated separately — explicit go-ahead + pit-parse BOOT size ≥ img size required, not immediate next flash) \| `out/Mu-a71-boot12-fd12.img` \| 1564672 B \| `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`"; OUTCOME R27 token as in audit: "`out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash)" | MATCH on asset/gate/R27 wording. MISSING (live-source gap): `PHOTO-INTAKE.md` 0× `boot12-fd12` / 0× `FD12` (no §5 FD12 field); BISECT Stage-3 table `:479-499` has no FD12 outcome row (only Artifacts `:26`). OUTCOME R27 "boot12-fd12 branches words-only, no next asset named" is accurate. STALE item 2 below is OUTCOME §2, not R27 |
| 8 | PIT gate (all flash rows) | `BISECT-PROTOCOL.md:63` "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash." (same line `:541`); `:193` "(`heimdall print-pit > tmp/phase-flash-pit.txt`"; `:197` "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse."; `:200` "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt"; `:209-216` "If it prints `BOOT-SIZE-NOT-FOUND` (exit 2): fallback — record the raw `tmp/phase-flash-pit.txt` file and eyeball the BOOT size line ... img size must be ≤ BOOT size else STOP — do not flash."; `PHOTO-INTAKE.md:10` "(or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)", `:12` "img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash"; GUIDE45 form `:62` "**BOOT overwrite risk — stock AP present (`AP-PRESENT: YES`).**", `:68-69` "is **present locally now (5853721210 B)**" | MATCH: `BOOT-SIZE-NOT-FOUND` OUTCOME 6× / BISECT 1× / PHOTO 1×, gate wording intact. `67108864` MISSING from OUTCOME/BISECT/PHOTO (0× each, live log); live only `DEVSESS4-AUDIT.md:60` "`16384 × 4096 = 67108864` B" and `BISECT3-AUDIT.md:46` "web `16384 × 4096 = 67108864` B clears arithmetically, measured-dump-governs → STOP all." OUTCOME never uses web size as GO — measured pit-parse ≤ governs, so token absence is not a row defect |
| 9 | Asset gate §2 sizes/sha | BISECT Artifacts `:17-26` sizes/sha vs OUTCOME §2 `:133-141` + live `out/` stat/sha this lane (`logs/phase-outcome2-live.log`): bisect 1517568 `c4ff708b…cd5c82`, pristine 1488896 `d6fb941a…20923be7`, seclog 1542144 `75bfa64c…979e3`, boot11 1564672 `592331d9…4c17`, boot12 1564672 `81fbd008…e3e5`, memmaprev 1564672 `731d8033…01d4`, r08rev 1564672 `7518706f…68bb`, r11rev 1564672 `cacbb7ad…aab4b`, r09rev 1564672 `10cd638f…9dd0d`, boot12-fd12 1564672 `5b82dc20…db15` — all live `out/` size+sha256 equal BISECT row verbatim | MATCH for the 9 §2 rows listed. MISSING: §2 table itself (see stale list 2) |

## STALE / MISSING (verbatim)

1. STALE — `OUTCOME-AUDIT.md:52` verbatim:
   "`PHOTO-INTAKE.md` | PRESENT (landed, 37 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source"
   Live `PHOTO-INTAKE.md` is 48 lines (`logs/phase-outcome2-live.log`);
   §5 sub-branches `:39-48` postdate the §0 snapshot. §0 fields §1–§4
   description still accurate; only the "37 lines" count is stale.
   Decision rows do not consume the count.
2. MISSING — `OUTCOME-AUDIT.md` §2 gate table `:131-141` lists 9 imgs
   (bisect..r09rev) and `:143-146` oversize sentence verbatim:
   "Oversize-flag imgs named verbatim from ASSETS §3: `Mu-a71-boot11.img`, `Mu-a71-boot12.img`, `Mu-a71-boot-memmaprev.img` at 1564672 B (+30720 B over boot10) and `Mu-a71-boot-seclog.img` at 1542144 B (+8192 B)."
   No `out/Mu-a71-boot12-fd12.img` §2 row, although R27 itself carries
   the oversize-flag + pit-parse gate and BISECT `:26` lists the img.
3. MISSING-token (context, not row stale): `67108864` 0× in
   OUTCOME/BISECT/PHOTO live; present in `DEVSESS4-AUDIT.md` /
   `BISECT3-AUDIT.md` as the rejected-as-GO web candidate (row 8).
4. MISSING-field (live-source gap, not row stale): PHOTO-INTAKE has no
   FD12 §5 field; BISECT Stage-3 decision table has no FD12 row (row 7).

No AP stale in OUTCOME: `AP-PRESENT` 0×, `present locally yet` 0×,
`stock AP is absent` 0× in `OUTCOME-AUDIT.md` live; BISECT live carries
the GUIDE45 `AP-PRESENT: YES` form (`BISECT3-AUDIT.md` SPEC-CURRENT,
flag RESOLVED). No edits made to any source doc in this lane.

## Harness / seed / cleanup

- `scripts/test-outcome2.py` (stdlib only, `nice -n 10` ≤60s): asserts
  tokens in this audit — `OUTCOME-STALE`, `67108864`,
  `BOOT-SIZE-NOT-FOUND`, R27 token `5b82dc20…ae5db15`,
  `out/Mu-a71-boot12-fd12.img`, full fd12 sha
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`,
  `DECISION-ROWS: 27`, gate line verbatim, `AP-PRESENT: YES`,
  `5853721210`, `SPEC-CURRENT`, `tmp/phase-outcome2/`, `test-outcome2`
  — plus live checks: OUTCOME R-row count == `DECISION-ROWS` token
  == 27, BISECT gate/AP/fd12 tokens + 543 lines, PHOTO 48 lines +
  §5 r09rev token. Scratch only `tmp/phase-outcome2/`, self-cleaned
  every exit.
- Seed `--seed`: copies this audit into `tmp/phase-outcome2/`, flips
  token `67108864` → `67108865` in the copy, validates copy → FAIL
  rc1 expected; production audit untouched.
- Logs: `logs/phase-outcome2-live.log`,
  `logs/phase-outcome2-harness.log` (PASS rc0),
  `logs/phase-outcome2-seed.log` (FAIL rc1 expected),
  `logs/phase-outcome2-pass-postclean.log`,
  `logs/phase-outcome2-cleanup.log` (scratch absent).

Deliverables only: this audit (`OUTCOME2-AUDIT.md`),
`scripts/test-outcome2.py`, `logs/phase-outcome2-*.log`. No doc edited,
no build, no device ops in this lane.
