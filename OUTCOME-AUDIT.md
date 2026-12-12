# OUTCOME-AUDIT — photo → action spec (static synthesis)

Scope: photo-intake pattern → outcome class → next asset to flash → next
photo request. Host-only docs synthesis. **NO QEMU, NO builds, no device
ops, no git ops.** Scratch only `tmp/phase-outcome/` (deleted at end,
verified absent). Logs `logs/phase-outcome-*.log`.

> **Delta 2026-12-12 (R08DELTA):** §0 snapshot predates R08FD2 landing
> and is superseded for r08rev: `R08FD2-AUDIT.md` PRESENT,
> `out/Mu-a71-boot-r08rev.img` PRESENT 1564672 B sha256
> `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`
> (live re-verified 2026-12-12, matches R08FD2 record). R22, §2 gate
> row, and NF4 updated accordingly; all other rows unchanged. Legacy
> `scripts/test-outcome.py` ABSENT tokens now fail (not edited, per
> lane caps); see `R08DELTA-AUDIT.md`.

> **Delta 2026-12-12 (OUTCOME3):** §0 snapshot predates R11FD2 landing
> and is superseded for r11rev: `R11FD2-AUDIT.md` PRESENT,
> `out/Mu-a71-boot-r11rev.img` PRESENT 1564672 B sha256
> `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`
> (live re-verified 2026-12-12, matches R11FD2 record). R25 and §2
> gate row added accordingly; DECISION-ROWS 24→25; all other rows
> unchanged (AM/NF inspected: no r11rev-absent claim).

> **Delta 2026-12-12 (OUTCOME4):** no r09rev flash row existed and
> `R09FD3-AUDIT.md` is STOP NEGATIVE (no FD/img; `out/Mu-a71-boot-r09rev.img`
> ABSENT at snapshot, no size/sha claimed — live re-checked OUTCOME4,
> pending-build). R26 and §2 gate row added accordingly;
> DECISION-ROWS 25→26; all other rows unchanged (AM/NF inspected:
> no r09rev-absent claim).

> **Delta 2026-12-12 (GUIDE35 fold-in / R09FD4):** §0 snapshot predates R09FD4 landing
> and is superseded for r09rev: `R09FD4-AUDIT.md` PRESENT PASS,
> `out/Mu-a71-boot-r09rev.img` PRESENT 1564672 B sha256
> `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
> (live re-verified 2026-12-12, matches R09FD4 record; FD
> `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`
> / 3145728 B, counts 87/87, WLAN 1 Heap 2/1). R26 and §2 gate
> row updated accordingly; DECISION-ROWS stays 26; all other rows
> unchanged.

DECISION-ROWS: 27
AMBIGUITY-ROWS: 8
NOFLASH-ROWS: 6

## 0. Snapshot inventory (snapshot-or-absent, stated each)

| Input | Snapshot state this lane |
|---|---|
| `BISECT-PROTOCOL.md` | PRESENT — Stages 0/1/1.5/2/3, classes A/B/C/D, sub-branches A1/A2, B1/B2, A1a/A1b, D-later/D-different, pit gate Stage 1 step 4 |
| `acpi/HANGSYNTH4-AUDIT.md` | PRESENT — `TREE-LEAVES: 14` (DT-01..DT-14 unchanged), `LIVE-RESIDUALS-V4: 4` ranked (i) unmodelled photo text > (ii) EL3 CNTVCR freeze > (iii) live corruption > (iv) joint memmap interaction; §3 SEC 1-line vs DXE 47-line `Exception at` forms |
| `PHOTO-INTAKE.md` | PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source |
| `PHOTOFORM-AUDIT.md` (sibling) | PRESENT — field→source mapping only; this spec keys off landed `PHOTO-INTAKE.md`, not off the sibling audit |
| `ASSETS-AUDIT.md` | PRESENT — live img names/sha256/sizes, oversize flags > boot10 1533952 B class (§2 below) |
| `SPLITSPEC-AUDIT.md` | PRESENT — B1-gated single-reverts V-R08only/V-R09only/V-R11only; §4 order: **revert R08 first** (only PRE-DxeCore-RED row of R08/R09/R11), flash V-R08only first |
| `R08FD2-AUDIT.md` (sibling) | PRESENT (2026-12-12 delta, supersedes snapshot) — img `out/Mu-a71-boot-r08rev.img` 1564672 B sha256 `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`, FD `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3` / 3145728 B, counts 88/88, WLAN 0 Heap 2/0 (R08FD2 record; live re-verified R08DELTA) |
| `R11FD2-AUDIT.md` (sibling) | PRESENT (2026-12-12 delta, supersedes snapshot) — img `out/Mu-a71-boot-r11rev.img` 1564672 B sha256 `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`, FD `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` / 3145728 B, counts 86/86, WLAN 1 Heap 2/0 (R11FD2 record; live re-verified OUTCOME3) |
| `R09FD4-AUDIT.md` (sibling) | PRESENT PASS (2026-12-12 GUIDE35 fold-in, supersedes OUTCOME4 snapshot) — img `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` / 3145728 B, counts 87/87, WLAN 1 Heap 2/1 (R09FD4 record; live re-verified GUIDE35) |

Intake fields used (from `PHOTO-INTAKE.md`): §1 `Img flashed` (+sha-prefix,
BOOT size, heimdall rc, size-gate checked), §2 exact first line, exact last
line, ASSERT verbatim-or-none, `MemoryBaseAddress=` no/yes-verbatim,
`Exception at` no/yes-verbatim, blank-or-frozen + blank-lines-before-last,
bottom-cut-off + transcribed-all (footer). Classes per `BISECT-PROTOCOL.md`.

Residual tie-in (HANGSYNTH4, no reorder): `Exception at` photos → residual
(i) narrowed / (iii) if corrupt-instruction; silent frozen no-text →
residual (ii) window; B1/B2 split outcomes → residual (iv) joint memmap.
`Exception at` is a transcription discriminator, not a class: such photos
tick (C) unless a candidate `Length` ASSERT is also the last line.

## 1. Decision table (pattern → class → next asset → next photo request)

One row per reachable (img-flashed context × intake pattern). "next photo
request" is exactly one line per row: what to photograph/transcribe after
that next flash (for NO-FLASH rows: the re-take/stop photo instead).
Frozen = screen frozen at photo time (intake §2 blank-or-frozen).

| Row | Img flashed (§1) | Pattern: first / last line · ASSERT · `MemoryBaseAddress=` · `Exception at` · frozen | Class | Next asset to flash (exact img) | Asset gate | Next photo request (1 line) |
|---|---|---|---|---|---|---|
| R01 | none / boot10 context (Stage 0, do not reflash boot10) | first: any readable · last: any · ASSERT: any/none · `MemoryBaseAddress=`: any · `Exception at`: any · frozen: yes/no | Stage 0 context (not A/B/C/D) | `out/Mu-a71-boot-bisect.img` | size-gate: img size must be ≤ BOOT size else STOP (pit-parse, Stage 1 step 4; `BOOT-SIZE-NOT-FOUND` → eyeball fallback) | Photo whole screen top-to-bottom in focus, all lines last-first, hex verbatim, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/frozen fields filled. |
| R02 | `out/Mu-a71-boot-bisect.img` | first: SEC banner · last: `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` · ASSERT: yes verbatim · `MemoryBaseAddress=`: yes above it · `Exception at`: no · frozen: yes | (A) 529 sub-case | `out/Mu-a71-boot-pristine.img` | size-gate: img size must be ≤ BOOT size else STOP (1517568 B bisect class, within 1533952 B proven-fit; pit-parse still required) | Next photo: whole screen, last line first, record which candidate ASSERT verbatim + §2 `MemoryBaseAddress=`/`Exception at`/frozen fields. |
| R03 | `out/Mu-a71-boot-bisect.img` | first: SEC banner · last: `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` · ASSERT: yes verbatim · `MemoryBaseAddress=`: no · `Exception at`: no · frozen: yes | (A) Gcd sub-case | `out/Mu-a71-boot-pristine.img` | size-gate: img size must be ≤ BOOT size else STOP (pit-parse; `BOOT-SIZE-NOT-FOUND` → eyeball fallback) | Next photo: whole screen, last line first, ASSERT verbatim + `BaseAddress/Length/MinimalMemorySizeNeeded` hex verbatim if shown. |
| R04 | `out/Mu-a71-boot-bisect.img` | first: SEC banner · last: post-DxeCore text or UI, not a Length ASSERT · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: no (proceeds past DxeCore init) | (B) | `out/Mu-a71-boot11.img` | ⚠ oversize-flag `out/Mu-a71-boot11.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo: whole screen at freeze/UI, last line first, §2 fields verbatim incl. any `Loading driver` line after `MemoryBaseAddress=`. |
| R05 | `out/Mu-a71-boot-bisect.img` | first: SEC banner · last: `MemoryProfileInit MemoryProfileContext - 0x...` · ASSERT: none · `MemoryBaseAddress=`: no · `Exception at`: no · frozen: yes | (C) priming hang | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send this photo + full transcription last-line-first; re-take only if bottom cut off (§3 AM6). |
| R06 | `out/Mu-a71-boot-bisect.img` | first: SEC banner · last: `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` · ASSERT Length: no · `MemoryBaseAddress=`: yes (last line) · `Exception at`: no · frozen: yes, nothing after | (C) D8–D13 middle hang (not B) | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send this photo + full transcription; state frozen=yes with `MemoryBaseAddress=` as exact last line. |
| R07 | any flashed img | first: SEC banner · last: `Failed to Locate "DXE Heap" Memory Region!` · ASSERT: none/other · `MemoryBaseAddress=`: no · `Exception at`: no · frozen: yes | (C) SEC heap-lookup fail | NO-FLASH — none (stop and report; do not reflash) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription with heap-fail line as exact last line first. |
| R08 | any flashed img | first: any · last: `Loading driver <GUID>` / `Loading driver at … <name>.efi` · ASSERT: none · `MemoryBaseAddress=`: yes/no per stage · `Exception at`: no · frozen: yes | (C) driver-load hang | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; name the driver/GUID in the exact last `Loading driver` line. |
| R09 | any flashed img | first: `Synchronous Exception at 0x%llx` (1 line, no padding) · last: same 1 line · ASSERT: none · `MemoryBaseAddress=`: no · `Exception at`: yes verbatim · frozen: yes | (C) SEC-era exception (HANGSYNTH4 residual i/iii) | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; state 1-line `Exception at` only, no blank lines before it. |
| R10 | any flashed img | first: (blank)(blank)`Synchronous Exception at 0x%016lx` · last: `ASSERT [DxeCore\|ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE` · ASSERT: yes but not `Length` · `MemoryBaseAddress=`: as shown · `Exception at`: yes verbatim · frozen: yes | (C) DXE-era exception, ~47-line dump | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; count dump lines and give exact last ASSERT line verbatim. |
| R11 | any flashed img | first: SEC banner only · last: SEC banner (no new line) · ASSERT: none · `MemoryBaseAddress=`: no · `Exception at`: no · frozen: yes/blank | (C) no text after SEC banner | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; state exact first=last line and blank/frozen verbatim. |
| R12 | any flashed img | first: any · last: other-module ASSERT / deadloop text, no DxeCore candidate · ASSERT: yes verbatim (not Length, not 438) · `MemoryBaseAddress=`: no · `Exception at`: no · frozen: yes | (C) other-ASSERT hang | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; give exact module token of the last ASSERT line first. |
| R13 | `out/Mu-a71-boot-pristine.img` (only after FD2 class A) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: no (pristine passes where FD2 hung) | (A1) | `out/Mu-a71-boot-seclog.img` | ⚠ oversize-flag `out/Mu-a71-boot-seclog.img` 1542144 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo: whole screen at freeze/UI last-first + sec_log (`/proc/last_kmsg`) readout — screen GCD absence on seclog = routing, ≠ not reached. |
| R14 | `out/Mu-a71-boot-pristine.img` | first: SEC banner · last: either candidate Length ASSERT verbatim (`MemoryProtectionSupport.c(529)` or `Gcd.c(2791)`) · ASSERT: yes · `MemoryBaseAddress=`: no for Gcd / yes-above for 529 · `Exception at`: no · frozen: yes | (A2) outside-stack | NO-FLASH — none (stop and report; pristine-base lane) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; record which candidate ASSERT + hex values if shown, last line first. |
| R15 | `out/Mu-a71-boot-pristine.img` | first/last: different hang text (any of R05–R12 last lines) · ASSERT/`MemoryBaseAddress=`/`Exception at`/frozen: per that last line | (C) by last line (not A1/A2) | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription verbatim; do not force into (A1)/(A2). |
| R16 | `out/Mu-a71-boot-seclog.img` (only after A1) | first: any · last: non-ASSERT console/UI text · ASSERT candidate: none on screen · `MemoryBaseAddress=`: no on screen (SecLog routing) but yes in sec_log · `Exception at`: no · frozen: no | (A1a) seclog passes | NO-FLASH — none (stop and report; branch done) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + sec_log readout showing `MemoryBaseAddress=` in sec_log; note GCD screen absence = routing. |
| R17 | `out/Mu-a71-boot-seclog.img` | first: any · last: either candidate Length ASSERT verbatim on screen · ASSERT: yes · `MemoryBaseAddress=`: per sec_log · `Exception at`: no · frozen: yes | (A1b) seclog same hang | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + sec_log lines; give candidate ASSERT verbatim as exact last line. |
| R18 | `out/Mu-a71-boot-seclog.img` | first/last: different hang text (+sec_log) · fields per last line (R05–R12 forms) | (C) by last line (not A1a/A1b) | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + sec_log readout verbatim; do not force into (A1a)/(A1b). |
| R19 | `out/Mu-a71-boot11.img` (only after FD2 class B) | first/last: same candidate Length ASSERT, same location + same preceding lines as FD10 · ASSERT: yes verbatim · `MemoryBaseAddress=`: per sub-case · `Exception at`: no · frozen: yes | (D) | `out/Mu-a71-boot-memmaprev.img` | ⚠ oversize-flag `out/Mu-a71-boot-memmaprev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo: whole screen at freeze, last-first, ASSERT verbatim + preceding `MemoryBaseAddress=`/`MemoryProfileInit` lines + hex if shown. |
| R20 | `out/Mu-a71-boot11.img` | first: SEC banner · last: `Loading driver …` naming XhciDxe/XhciPciEmulation or later post-DxeCore text · ASSERT Length: no · `MemoryBaseAddress=`: yes · `Exception at`: no · frozen: yes (later hang) | (D-later) | NO-FLASH — none (stop and report; DWC3-dispatch lane) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; give exact last `Loading driver` GUID/name first. |
| R21 | `out/Mu-a71-boot11.img` | first/last: different pre-DxeCore text or no text (R05–R12 forms) · fields per last line | (D-different) → treat as (C) | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription verbatim; do not relabel as (D). |
| R22 | `out/Mu-a71-boot-memmaprev.img` (only after FD2 B, via R19/D path) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: no (memmaprev passes) | (B1) | `out/Mu-a71-boot-r08rev.img` — present, 1564672 B, sha256 `7518706f…1868bb`; flash-gated-on-B1-photo only (SPLITSPEC first revert: R08, V-R08only) | ⚠ oversize-flag `out/Mu-a71-boot-r08rev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo (only after that img is flashed on B1): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. |
| R23 | `out/Mu-a71-boot-memmaprev.img` | first: SEC banner · last: either candidate Length ASSERT verbatim · ASSERT: yes · `MemoryBaseAddress=`: no for Gcd / yes-above for 529 · `Exception at`: no · frozen: yes | (B2) | NO-FLASH — none (stop and report; `FD12-MM-R12OFF`/`FD12-MM-R14OFF` are spec-only, no img in ASSETS) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription; record which candidate ASSERT + hex values if shown. |
| R24 | `out/Mu-a71-boot-memmaprev.img` | first/last: different hang text (R05–R12 forms) · fields per last line | (C) by last line (not B1/B2) | NO-FLASH — none (stop and report) | n/a no img; any future flash gated: img size must be ≤ BOOT size else STOP | No next flash: send photo + transcription verbatim; do not force into (B1)/(B2). |
| R25 | `out/Mu-a71-boot-r08rev.img` (only after B1-outcome via R22, and R08-split in B1 sequence; sequence-gated, not immediate next flash) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT (R08-split FAIL pattern) · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: yes (V-R08only fails DxeCore, no pass) | (B1-split R11-only) | `out/Mu-a71-boot-r11rev.img` — present, 1564672 B, sha256 `cacbb7ad…0aab4b`; flash-gated-on-B1-photo-sequence only (SPLITSPEC §4: revert R08 first, then R11/R09 sequence-gated — R08 only PRE-DxeCore-RED row of R08/R09/R11; SPLITSPEC diagnostic order, distinct from flash sequence R08→R11→R09: a V-R08only FAIL exonerates R08, moves to V-R09only, then V-R11only) | ⚠ oversize-flag `out/Mu-a71-boot-r11rev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo (only after that img is flashed on B1-sequence): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. |
| R26 | `out/Mu-a71-boot-r11rev.img` (only after B1-outcome via R22, and R11-split in B1 sequence; sequence-gated, not immediate next flash) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT (R11-split FAIL pattern) · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: yes (V-R11only fails DxeCore, no pass) | (B1-split R09-only) | `out/Mu-a71-boot-r09rev.img` — present, 1564672 B, sha256 `10cd638f…99dd0d`; flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09; SPLITSPEC §4 quoted diagnostic order, distinct from flash sequence: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only") | ⚠ oversize-flag `out/Mu-a71-boot-r09rev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo (only after that img is flashed on B1-sequence): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. |
| R27 | `out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash) | first: SEC banner · last: per branch — post-DxeCore text not a Length ASSERT / either candidate Length ASSERT verbatim / different hang text (R05–R12 forms) · ASSERT Length: per branch · `MemoryBaseAddress=`: per branch verbatim · `Exception at`: per branch · frozen: per branch | (FD12 outcome by last line — pass / same-ASSERT / different→(C)) | NO-FLASH — none (stop and report; boot12-fd12 branches words-only, no next asset named) | ⚠ oversize-flag `out/Mu-a71-boot12-fd12.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | No next flash: send photo + transcription verbatim, last line first; state §2 fields per branch; do not reflash unchanged. |

Sequence notes (no new order invented): FD2 first (R02–R04 context);
pristine only on A (R13–R15); seclog only on A1 (R16–R18); boot11 only
on B (R19–R21); memmaprev on the B/D path (`FD2=B → boot11 D →
memmap-revert variants`, DT-10 quoted in protocol Stage 3 B-branch);
single-revert splits only on B1, **R08 first** per `SPLITSPEC-AUDIT.md`
§4 (R22; R11-only R25 sequence-gated after R08, then R11, then R09;
R09-only R26 sequence-gated after R11, sequence R08→R11→R09,
present 1564672 B ⚠ oversize (>1533952 B, fit NOT claimed); pit gate still required).
Terminal rows stop: protocol Stage 1.5/2/3 step "stop and
report"; never flash `out/Mu-a71-boot9.img` in this protocol.

## 2. Asset gate (per-row column source)

Gate rule (every flash row above): same-session `heimdall print-pit` →
`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` → record BOOT size
(`BOOT raw_token=... parsed_int=...`); **img size must be ≤ BOOT size else
STOP — do not flash**. `BOOT-SIZE-NOT-FOUND` (exit 2) alone is not STOP:
fallback = keep raw pit file + eyeball BOOT size line, then apply the same
≤ gate (protocol Stage 1 step 4). No BOOT size / not-checked = NO-FLASH
(NF3). `BOOT-SIZE-NOT-FOUND` wording and size-gate wording are harness
tokens.

| Img (verbatim, ASSETS) | Size B | sha256 (ASSETS / protocol) | Gate class |
|---|---|---|---|
| `out/Mu-a71-boot-bisect.img` | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | ≤1533952 B proven-fit class; pit gate still required |
| `out/Mu-a71-boot-pristine.img` | 1488896 | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` | ≤1533952 B proven-fit class; pit gate still required |
| `out/Mu-a71-boot-seclog.img` | 1542144 | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` | ⚠ oversize-flag (>1533952 B, fit NOT claimed) |
| `out/Mu-a71-boot11.img` | 1564672 | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | ⚠ oversize-flag (>1533952 B, fit NOT claimed) |
| `out/Mu-a71-boot-memmaprev.img` | 1564672 | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` | ⚠ oversize-flag (>1533952 B, fit NOT claimed) |
| `out/Mu-a71-boot12.img` | 1564672 | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | ⚠ oversize-flag — named verbatim per ASSETS; **not** a protocol next-asset above (Stage 2 asset is boot11; see AM8) |
| `out/Mu-a71-boot-r08rev.img` | 1564672 | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo; pit gate still required |
| `out/Mu-a71-boot-r11rev.img` | 1564672 | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |
| `out/Mu-a71-boot-r09rev.img` | 1564672 | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |
| `out/Mu-a71-boot12-fd12.img` | 1564672 | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); Stage 3 late flash candidate, device-gated; pit gate still required |

Oversize-flag imgs named verbatim from ASSETS §3: `Mu-a71-boot11.img`,
`Mu-a71-boot12.img`, `Mu-a71-boot-memmaprev.img` at 1564672 B (+30720 B
over boot10) and `Mu-a71-boot-seclog.img` at 1542144 B (+8192 B). For
these BOOT-partition fit is unknown until same-session print-pit.

## 3. Ambiguity rows (pattern → >1 class; tie-break field stated)

| Row | Ambiguous pattern (intake fields alone) | Classes it could map to | Tie-break photo/intake field needed (state exactly) |
|---|---|---|---|
| AM1 | `MemoryBaseAddress=` yes, no Length ASSERT last | (B) vs (C) R06 vs (D-later) vs (A1)/(B1) by stage | §1 `Img flashed` + §2 frozen yes/no + exact line after `MemoryBaseAddress=` (proceeds = pass-family; frozen-on-it = R06; later `Loading driver` = R20) |
| AM2 | Candidate Length ASSERT is exact last line | (A) vs (A2) vs (A1b) vs (B2) vs (D) — same text, five stages | §1 `Img flashed` verbatim (bisect=A, pristine=A2, seclog=A1b, memmaprev=B2, boot11=D); no text-only tie-break exists |
| AM3 | ASSERT present (any) | Length-ASSERT classes (A/A2/B2/D) vs (C) DXE-exception `(438)` vs (C) other-module | §2 ASSERT verbatim full token + `Exception at` yes/no (word `Length` ⇒ plain assert row; `CpuExceptionHandlerLib.c(438)` ⇒ R10) |
| AM4 | `Exception at` yes | (C) SEC-era R09 vs (C) DXE-era R10 (both residual i, different windows) | §2 blank-lines-before-last yes/no + dump line count + padding form (`0x%llx` 1-line vs `0x%016lx` ~47-line ending `(438)`) |
| AM5 | ASSERT none + `MemoryBaseAddress=` no + frozen yes | (C) priming R05 vs heap-lookup R07 vs no-text R11 vs other R12 | §2 exact first line + exact last line verbatim (`MemoryProfileInit…` / `Failed to Locate…` / SEC-banner-only / other text) |
| AM6 | ASSERT none + `MemoryBaseAddress=` no on screen (seclog stage) or bottom cut off = yes | (A1a) routing vs (C) not-reached; any class vs cropped-fake-ASSERT | sec_log (`/proc/last_kmsg`) `MemoryBaseAddress=` readout (seclog) and footer `bottom line cut off: yes/no` → re-take whole screen before classifying |
| AM7 | FD2 class (B) photo in hand | next = boot11 (Stage 2) vs memmaprev (Stage 3 B-branch) — both gated on B | §1 `Img flashed` history: boot11 not yet flashed → boot11 first (R19); boot11 already flashed with (D) → memmaprev (R22 context). Main-agent Stage 3 go still required |
| AM8 | Stage 2 asset name in sources | `out/Mu-a71-boot11.img` (protocol Artifacts/Stage 2) vs `out/Mu-a71-boot12.img` (ASSETS "Stage 2 boot12 canonical repack", same 1564672 B oversize) | §1 `Img flashed` sha-prefix verbatim vs protocol table (`592331d9…` boot11 / `81fbd008…` boot12); do not swap without main-agent instruction — this spec flashes boot11 per protocol |

## 4. NO-FLASH rows (no flash; action verbatim style)

| Row | Pattern / condition | Action (verbatim style from protocol) |
|---|---|---|
| NF1 | Photo unreadable: blurry/crop/bottom cut off, not all lines transcribed (footer bottom-cut-off=yes or transcribed-all=no) | Do not flash. "Photograph the whole screen, top to bottom, in focus, as soon as it freezes" again; "A cropped bottom edge can fake a missing ASSERT line" — note cut-off, re-take, then classify. |
| NF2 | heimdall error: `heimdall detect` no device, rc non-zero, no `BOOT upload successful`, sha mismatch, battery <50%, Download screen model ≠ SM-A715F | "On failure: stop, photograph, report exact host output. Do not retry blindly." Continue only on positive detect; stop on mismatch. |
| NF3 | BOOT size unknown: pit-parse not run / `BOOT-SIZE-NOT-FOUND` with no eyeballed fallback size / size-gate checked = not-checked | Do not flash. Capture `heimdall print-pit`, parse or eyeball BOOT size, then "img size must be ≤ BOOT size else STOP — do not flash" (mandatory for ⚠ oversize imgs in §2). |
| NF4 | Next asset absent/unverified (any img whose live sha/size ≠ ASSETS/protocol/R08FD2 table; r08rev present per §2 but still B1-photo + pit gated) | Do not flash that filename. "stop and report — do not flash" on mismatch; asset must exist + sha/size match before any flash row unlocks. |
| NF5 | Terminal classes R05–R12, R14/R15, R16–R18, R20/R21, R23/R24 (C / A2 / A1a / A1b / D-later / D-different / B2) | Stop and report with photo + transcription + class letter. "Do not flash anything further under this branch/protocol"; never flash `out/Mu-a71-boot9.img`; never reflash same img hoping for different result. |
| NF6 | Pattern maps to >1 class with tie-break field missing (AM1–AM8, e.g. §1 img blank, sec_log missing on seclog, ASSERT verbatim missing) | Do not flash, do not force a class. "Do not force it into (A) or (B)" — report verbatim fields present, request exactly the AM tie-break field named in §3. |

## 5. Harness / seed / logs

- `scripts/test-outcome.py` (stdlib only): tokens `MemoryBaseAddress=`,
  `BOOT-SIZE-NOT-FOUND`, size-gate wording `img size must be ≤ BOOT size
  else STOP`, class labels A1/A2/B1/B2 (+ A1a/A1b/D-later), `Exception at`,
  oversize-flag img names verbatim, R08-first + r08rev present
  `7518706f…` (2026-12-12 delta; legacy ABSENT tokens superseded)
  + r11rev present `cacbb7ad…` R25 (2026-12-12 OUTCOME3 delta)
  + r09rev present `10cd638f…` R26 (2026-12-12 GUIDE35 fold-in, R09FD4 PASS),
  decision-row count vs `DECISION-ROWS` token, ambiguity/NO-FLASH row counts.
- Seed `--seed`: copies this audit to `tmp/phase-outcome/`, strips every
  `B1` token in the tmp copy, seeded verify must FAIL rc1; production
  audit untouched.
- Cleanup: `tmp/phase-outcome/` removed, verified absent; harness re-run
  PASS post-cleanup. Logs: `logs/phase-outcome-*.log`.
  Deliverables only: this audit, `scripts/test-outcome.py`,
  `logs/phase-outcome-*.log`.
