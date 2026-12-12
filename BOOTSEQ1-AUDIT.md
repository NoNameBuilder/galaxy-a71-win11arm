# BOOTSEQ1-AUDIT — minimal device sequence to find DXE hang delta (fewest flashes)

Caps honored: LIGHT only (`nice -n 10`), NO emulation/QEMU ever, NO builds
(FD17HAKIOS1 is the sole build lane; absent at this audit → Step3 is
READY-PENDING, below), NO device/flash ops in this lane, NO guide edits
(`TEST-GUIDE.md` untouched; audit only). Python stdlib harness only.
Scratch only `tmp/phase-bootseq1/` (removed at delivery, verified absent).
Evidence: `logs/phase-bootseq1-*.log`. Decision rows reused verbatim from
`BISECT-PROTOCOL.md` + `OUTCOME-AUDIT.md` (R01–R27, NF1–NF6) — not rewritten.

PIVOT note: prior SUITERUN4-triage WIP discarded per user override
(`tmp/phase-suitetriage3/` + `logs/phase-suitetriage3-*.log` removed,
verified absent). `SUITERUN4-AUDIT.md` retained untouched for later.

Machine tokens:

BOOTSEQ1-STEP1-ORIG=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188
BOOTSEQ1-STEP2-BISECT=c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
BOOTSEQ1-STEP3-FD16=daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a
FD17HAKIOS1-STATUS=READY-PENDING
BOOTSEQ1-VALIDATOR-REAL=INTAKE-INCOMPLETE
BOOTSEQ1-VALIDATOR-TARGET=INTAKE-COMPLETE
BOOTSEQ1-WORST-FLASHES=6

## Live state (recomputed this lane, `logs/phase-bootseq1-*.log`)

| Item | Actual |
|---|---|
| `scripts/capture-pit.sh` sha256 | `51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270` |
| `scripts/flash-a71-boot.sh` sha256 | `bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637` (known-sha table: 16 entries; orig = entry 16, HAKIOSPREP1) |
| `scripts/pit-parse.py` sha256 | `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` |
| `scripts/validate-photo-intake.py` sha256 | `5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb` (matches FUZZ36 claim) |
| Validator on real `PHOTO-INTAKE.md` | rc1 `INTAKE-INCOMPLETE` (blank template, 28 fields missing) — expected pre-boot state; per-boot target rc0 `INTAKE-COMPLETE` |
| Stale PIT dump | `tmp/phase-flash-pit.txt` 389 B junk (Dec 11, `ERROR: Protocol initialisation failed!`) — NEVER trust; same-session recapture replaces it (`capture-pit.sh` always writes fresh) |
| FD17HAKIOS1 | `FD17HAKIOS1-AUDIT.md` ABSENT, no `*fd17*`/`*boot17*` img in `out/` at audit time → Step3 falls back to FD16 (`READY-PENDING`); recheck live at Step3 gate |

BOOT gate facts: web hint BOOT = 67108864 B (16384×4096) is WEB-EVIDENCE,
NOT a dump (`flash-plan.py` prints exactly that warning). On-device PIT
dump same-session is STILL required before every flash step; no step
below flashes on the web hint.

## Images on disk (all paths repo-root relative; verify live before use)

| Step | Image | Size B | sha256 (full) | Flash-plan |
|---|---|---|---|---|
| 1 CONTROL | `out/Mu-hakios-orig.img` | 1488896 | `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | `table_match=true` 16 entries (HAKIOSPREP1 dry rc0) |
| 2 FD2 bisect | `out/Mu-a71-boot-bisect.img` | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | `table_match=true` |
| 3 Windows candidate | `out/Mu-a71-boot16-fd16.img` | 1564672 | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | `table_match=true` (FD16BUILD dry gate PASS) |
| 4a split R08 | `out/Mu-a71-boot-r08rev.img` | 1564672 | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | `table_match=true` |
| 4b split R11 | `out/Mu-a71-boot-r11rev.img` | 1564672 | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | `table_match=true` |
| 4c split R09 | `out/Mu-a71-boot-r09rev.img` | 1564672 | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | `table_match=true` |

FD17HAKIOS1 substitute rule: if FD17 lands before Step3, main agent
re-verifies its audit img sha/size live and confirms a known-sha table
entry exists in `scripts/flash-a71-boot.sh` before substitution; until
then FD16 above is the Step3 image. No FD17 path/sha is claimed here.

Oversize note: Steps 3/4 images (1564672 B) exceed the 1533952 B boot10
class — fit is NOT claimed from size history; same-session PIT gate
(img ≤ BOOT_bytes) governs every step (OUTCOME §2 gate class).

## Per-step gate commands (main agent executes; lanes never flash)

Step 0 — before ANY flash (no flash this step):

```bash
# If phone still shows frozen FD10/assert screen: photograph whole screen
# FIRST (top-to-bottom, in focus) before pressing any button (Stage 0).
# Power off if hung: hold VolDn+Power for 10 seconds (recovery line below).
# Enter Download Mode: VolDn+Power from off, OR adb reboot download from
# recovery. Continue ONLY on blue screen showing model SM-A715F.
heimdall detect            # require rc0 / device detected; else STOP
adb --version              # sanity (protocol Safety)
heimdall version           # sanity
sha256sum out/Mu-hakios-orig.img out/Mu-a71-boot-bisect.img out/Mu-a71-boot16-fd16.img
# every sha/size must match the table above, else STOP
```

Per flash step S with image `<img>` (run Step 0 detect again each step;
capture-pit fresh per step, immediately before that step's dry-run):

```bash
bash scripts/capture-pit.sh --img <img>
# require rc0 and token: PIT-GO BOOT_bytes=<parsed_int*4096> img=<size>
# PIT parse != GO (PIT-STOP / PIT-STOP-TOO-SMALL / PIT-STOP-HEIMDALL /
# BOOT-SIZE-NOT-FOUND) -> NO FLASH this step. STOP and report.
bash scripts/flash-a71-boot.sh <img>
# dry-run review: sha_gate=KNOWN MATCH expected=<full sha>,
# size_gate=PASS (<size> <= <BOOT_bytes>), printed
# "heimdall flash --BOOT <img>", "dry-run: nothing executed"
# >>> USER GO-AHEAD REQUIRED HERE (each flash, main agent executes) <<<
PITGO=1 bash scripts/flash-a71-boot.sh <img> --execute
# require rc0 / "BOOT upload successful"; else STOP, photo, report
# exact host output. Do not retry blindly. Do not reflash same img.
```

Recovery-from-hang (quoted, `BISECT-PROTOCOL.md` Stage 1 step 2):
"Power the phone off: hold **Volume Down + Power (VolDn+Power) for 10
seconds** until it turns off / force-reboots". After photo, same
VolDn+Power 10 s between steps.

STOP rules (any step): PIT parse ≠ `PIT-GO` → no flash; phone not in
Download Mode (`heimdall detect` rc!=0 / no device / model ≠ SM-A715F)
→ stop; battery < 50% → stop; sha/size gate refuse → stop; flash rc!=0
or no `BOOT upload successful` → stop + photo; never flash
`out/Mu-a71-boot9.img`; never reflash same image hoping for a
different result (protocol Safety + OUTCOME NF2/NF3/NF5).

## Photo duty — ONE per boot (simplified)

Exactly one photo duty per flashed boot: photograph the full screen
text, whole screen top-to-bottom in focus, as soon as it freezes (or
reaches UI), no crop (bottom lines matter most). Then fill ONLY the
validator-critical fields from that one photo + host outputs:

- (c) `DXE Heap` line seen?: verbatim line or `none` — record exact
  text (`Failed to Locate "DXE Heap" Memory Region!` is class C/R07
  if last line; pristine heap line is `DXE Heap 0x97700000+...` form).
- (e) photo ref: `Photo file ref: <path>` + `Photo taken whole top to
  bottom: yes` (if bottom cut off: `bottom line cut off: yes` → re-take
  whole screen before classifying, NF1; do not flash next step on a
  cropped photo).
- (b) assert lines verbatim: `Exact last line:`, `Any line with
  ASSERT:` (verbatim or `none`), `MemoryBaseAddress=` line
  (verbatim or `no`), `Exception at` (verbatim or `no`).
- (a) §1 flash record from host outputs (img name + sha-prefix, BOOT
  size from pit-parse, heimdall rc / `BOOT upload successful` yes/no,
  img ≤ BOOT checked yes) and tick exactly one §3 class box.

Validator target per boot (quoted token): rc0 `INTAKE-COMPLETE` from
`scripts/validate-photo-intake.py <filled-intake-copy>`. The real
blank `PHOTO-INTAKE.md` stays rc1 `INTAKE-INCOMPLETE` until a boot
fills a copy — that rc1 is the current verified state, not a failure
of this sequence.

## Sequence + branch matrix

Outcome vocabulary reused: candidate Length ASSERTs verbatim are
`ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0`
and `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`;
pass proof is `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...`
present AND boot proceeds past DxeCore init (MemoryBaseAddress alone
frozen-on-it = C/R06, AM1 tie-break by frozen + next line).
Different-hang (C) sub-forms R05–R12 map by exact last line; terminal
C/A2 rows are NO-FLASH (NF5).

| Step | Image (one duty: photo + §critical fields) | Branch: PASS past DXE Heap/DxeCore | Branch: SAME-HANG (candidate ASSERT exact last) | Branch: DIFFERENT (C by last line) |
|---|---|---|---|---|
| 1 CONTROL | `out/Mu-hakios-orig.img` (hakios as-is, 71 desc, pristine heap) | Expected per user → Step 2 | Outside-stack suspicion rises (pristine hakios stack itself hangs, our patches absent; analog of A2/R14) → STOP, identified in 1 flash | STOP + report verbatim (NF5) |
| 2 FD2 bisect | `out/Mu-a71-boot-bisect.img` (only if Step1 PASS) | FD3-era delta (R04 context) → Step 3 | FD2-era delta identified (R02/R03: windows-acpi/moorea-fixed stack; Step1 PASS exonerates pristine base) → STOP, 2 flashes | STOP + report (NF5) |
| 3 candidate | FD17HAKIOS if READY else `out/Mu-a71-boot16-fd16.img` (only if Step2 PASS) | Windows-candidate boots past DXE (FD16 = FD15 minus trace, timer+merged9 clean) → STOP candidate found, 3 flashes | Delta ∈ FD3..FD16 clean stack → Step 4 splits | STOP + report (NF5) |
| 4 splits | `out/Mu-a71-boot-r08rev.img` → `out/Mu-a71-boot-r11rev.img` → `out/Mu-a71-boot-r09rev.img` (only if Step2 PASS + Step3 SAME-HANG; B1 order R08→R11→R09) | That single revert removed the delta → named R08/R11/R09 suspect → STOP at that flash | That revert exonerated → next split; all three hang → joint/other (B2: R12/R14 territory) → STOP | STOP + report by last line (NF5) |

Notes (no new decision rows invented):

- Step1 SAME-HANG caveat: orig was built by hakios-origin tooling
  (HAKIOSORIG1 FD `b908c665…`), while protocol pristine control
  `out/Mu-a71-boot-pristine.img` (`d6fb941a…`) is our-build pristine.
  Orig-hang therefore ⇒ outside-our-patch-stack suspicion, not the
  protocol-exact A2 verdict; pristine.img is an OPTIONAL +1
  confirmation the main agent may insert, excluded from minimal count.
- Step2 SAME-HANG normally unlocks protocol Stage 1.5 pristine
  (R02/R03 → pristine). Minimal sequence skips it: Step1 orig PASS
  already exonerates the pristine stack (build-path caveat above).
- Step4 protocol gate deviation (stated): OUTCOME gates splits on a
  memmaprev B1 photo (R22, via boot11 D/R19). Minimal sequence per
  task substitutes Step3 FD16 SAME-HANG as full-stack hang proof and
  goes straight to splits in B1 order. Protocol-exact variant inserts
  boot11 + memmaprev after Step2 PASS (+2 flashes, counted below).

## Flash count to identification

| Path | Flashes |
|---|---|
| Step1 hang/different (terminal) | 1 |
| Expected Step1 PASS → Step2 SAME-HANG (FD2-era) | 2 |
| Step1+2 PASS → Step3 PASS (candidate boots) | 3 |
| …→ Step3 SAME-HANG → first split (r08rev) PASS | 4 |
| …→ r11rev PASS / r09rev PASS-or-all-hang terminal | 5 / 6 |
| **Worst case (minimal sequence above)** | **6** |
| Protocol-exact variant (+boot11 +memmaprev gates, +optional pristine.img after Step2-A) | 8 (9 with pristine.img) |

## Harness

`scripts/test-bootseq1.py` (stdlib only, `nice -n 10` not required —
pure reads + subprocess to `flash-plan.py`/`validate-photo-intake.py`):
recomputes sha256+size live for orig/bisect/FD16/r08/r11/r09 and
asserts they equal the full shas/sizes quoted in this audit; runs
`flash-plan.py` for orig+bisect (and FD16) asserting `table_match=true`
with basename+sha tokens; runs validator on real `PHOTO-INTAKE.md`
asserting rc1 + `INTAKE-INCOMPLETE` matches `BOOTSEQ1-VALIDATOR-REAL`
token above; asserts FD17 READY-PENDING state matches live absence
(or, if FD17 lands, that this audit is stale → FAIL loudly rather
than silently pass). `--seed` flips the orig sha token in a scratch
copy of the audit → FAIL rc1 (expected), copy removed. Post-cleanup
PASS rerun required. Logs: `logs/phase-bootseq1-*.log`.

## Files delivered

- `BOOTSEQ1-AUDIT.md` (this file)
- `scripts/test-bootseq1.py`
- `logs/phase-bootseq1-*.log`
- No other files changed (no guide edits, no builds, no device ops).
