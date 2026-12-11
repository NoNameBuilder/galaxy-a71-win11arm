# README-STATUS-AUDIT — device-test honesty update (lane ED)

Host-only docs lane. No git commit/push by this lane (separate push
lane owns git); edits left uncommitted in the working tree.

## Snapshot rule (existence at edit time)

- Lane start + README edit time: `STOCKBOOT-AUDIT.md` ABSENT,
  `acpi/HANG-AUDIT.md` ABSENT, `BISECT-AUDIT.md` (root and `acpi/`)
  ABSENT. README therefore says bisect/fix investigation "in
  progress" and points recovery at `TEST-GUIDE.md`, citing no
  not-yet-landed filenames as present.
- Final recheck (after edits): `STOCKBOOT-AUDIT.md` PRESENT (EB lane
  landed mid-run, after README edits); HANG/BISECT audits still
  absent. Push lane may add a `STOCKBOOT-AUDIT.md` pointer later;
  this lane did not retro-edit after its landing.

## Facts recorded (user device test, 2026, SM-A715F)

- `heimdall flash --BOOT out/Mu-a71-boot9.img` (FD9-packed, sha256
  `4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143`
  per `BOOTIMG9-AUDIT.md`) succeeded (BOOT upload 100%).
- Phone boots to early UEFI memory-init console, prints DXE Heap
  memory-region message, then hangs; no UEFI UI. No Windows reached.
- FD8 and boot9 predecessors not device-tested. Suspect (EA lane):
  memmap patch stack (heap split + 89 descriptors) vs stock Mu
  memory layout — recorded as suspected, not proven, in README.

## Diff summary

`git diff --numstat` (working tree vs HEAD, this lane only):

| File | Added | Deleted |
|---|---:|---:|
| `README.md` | 32 | 7 |
| `TEST-GUIDE.md` | 10 | 0 |

- `README.md`: new "Device test status — FD9 boot image hangs (read
  first)" section near top (hang facts, do-not-flash boot9
  expectation, FD8 not device-tested, suspected memmap area,
  Download Mode + stock boot recovery pointer to `TEST-GUIDE.md`);
  contradicting claims corrected (next section); FD8 release asset
  annotated host-verified NOT device-tested with its RELEASE-AUDIT
  sha256.
- `TEST-GUIDE.md`: Step 1 "Known FD9 hang" note pointer (FD9/boot9
  distinguished from FD8 Step 1 image) + troubleshooting row for
  hang at DXE Heap message (known FD9 issue, recovery steps,
  do-not-repeatedly-flash warning).
- New: `scripts/test-readme-status.py`, this audit,
  `logs/phase-readme-harness.log`, `logs/phase-readme-seed.log`.

## Claims audited (README + TEST-GUIDE scan)

Corrected in README (4 statements):

1. Before: "Host-side research scaffold only. No device was touched"
   → Project lanes made no device writes; one user FD9 device test
   since run (see Device test status).
2. Before: "Nothing in repo or Release assets has been boot-tested
   on a real Galaxy A71" → FD9 boot9 device-tested once, hangs at
   DXE Heap, reached no UEFI UI/Windows; nothing has successfully
   booted. ("No Windows boot proof" claim retained — still true.)
3. Before: "`Mu-a71-boot.img` (testable via `fastboot boot`)"
   → annotated with sha256 `f2cd324d…` (matches `RELEASE-AUDIT.md`),
   host-verified, NOT device-tested.
4. Before: "Not proven / missing: no device boot yet" and "Nothing
   here has been run on hardware. Do not flash any output."
   → "no successful device boot yet (FD9 test hung)"; closing
   paragraph records the one FD9 test and do-not-flash boot9.

Left unchanged (verified qualified/historical, not contradicting):
"not bootable" (GPT rehearsal, negated), "Windows Boot ❌" sister
table quote, Phase 2/3 sections headed host-side with their own
"never flashed / do not flash" notes, safety rule "fastboot boot
only. Do NOT flash" (still the guidance; the FD9 test was a
user-run heimdall flash recorded as fact, not endorsed).
TEST-GUIDE scan hits "windows boots"/"bootable": only negated
"unbootable" (storage-wipe warning); no unqualified claims.

## Harness

`python3 scripts/test-readme-status.py` (stdlib): asserts DXE Heap /
FD9 / SM-A715F / Download Mode + stock boot strings in README, FD8
NOT-device-tested note, do-not-flash boot9 warning, TEST-GUIDE DXE
Heap troubleshooting row, no unqualified `windows boots` /
`boots windows` / `bootable` claims (same-line allowlist negations:
"not bootable", "no windows boots", "never boots", "not proven",
"no windows boot proof", "unproven", "do not flash", "hangs",
"not device-tested", "no uefi ui", "unbootable", "❌"), and README
release-asset sha256(s) matching `RELEASE-AUDIT.md` when present
(`Mu-a71-boot9.img` lines excluded — FD9 is not a release asset).

- Normal: `RESULT PASS` exit 0 (`logs/phase-readme-harness.log`).
- Seed (`--seed`, tmp copy with DXE Heap lines removed):
  `RESULT FAIL (seed, expected)` exit 1 (`logs/phase-readme-seed.log`).

## Uncommitted status + push-lane instructions

This lane made NO git add/commit/push. Working-tree status for this
lane's paths (`git status --short`, read-only capture at lane end):

```
 M README.md
 M TEST-GUIDE.md
?? README-STATUS-AUDIT.md
?? scripts/test-readme-status.py
```

Push lane: stage exactly these paths (logs are gitignored bulk
evidence, do not force-add):

```bash
git add -- README.md TEST-GUIDE.md README-STATUS-AUDIT.md scripts/test-readme-status.py
git diff --cached --stat   # review; expect README +32/-7, TEST-GUIDE +10/-0, audit + harness new
python3 scripts/test-readme-status.py   # expect RESULT PASS before committing
```

Note: on-disk README is the DH-lane working-tree version; if pushed
`main` README differs, reconcile in the push lane — this lane
edited the working-tree file only, per orders.

Scratch `tmp/phase-readme/` (seed copy) removed at lane end.
