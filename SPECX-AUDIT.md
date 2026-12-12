# SPECX audit — asset-name consistency (BISECT-PROTOCOL / OUTCOME / PHOTO-INTAKE)

Lane SPECX. Read-mostly consistency census. **NO emulation/QEMU, NO
builds, no git ops.** Python harness only (`nice -n 10`, ≤60 s/run).
Scratch only `tmp/phase-specx/` (seed copy, self-cleaned; removed at
end, verified absent). Edited files: **none** — no proven wrong
sha/size token in `BISECT-PROTOCOL.md` (see §3). Logs:
`logs/phase-specx-*.log`. Harness: `scripts/test-specx.py`.

Snapshots (sha256, start = close unless noted): `BISECT-PROTOCOL.md`
`beab5865…` 524 lines; `OUTCOME-AUDIT.md` `e706a364…` 164 lines
(OUTCOME3 delta landed: header delta + R25 present — see §2);
`TEST-GUIDE.md` `62b8fdba…`; `ASSETS2-AUDIT.md` `1ee17a44…`;
`PHOTO-INTAKE.md` snapshot-or-absent (PHOTOFORM2 sibling active):
start `fe7cc50e…` 46 lines → close `c64ad970…` 47 lines (sibling added
the r11rev line 47 mid-lane; both states censused, §1/§2).

**Result: zero proven sha/size token mismatches in any checked doc.
Only absences (missing rows/names), reported as spec in §3 — no edits.**

## 1. Census — exact img filename per doc (✓ present / — absent)

Canonical set = `ASSETS2-AUDIT.md` §3 live catalog (13 imgs: 11 boot +
2 carriers). TEST-GUIDE column = "Boot image assets" rows only
(lines 612–633), names per lane scope. PHOTO = close snapshot (47
lines); start-snapshot delta noted below table.

| Img | BISECT-PROTOCOL | OUTCOME | ASSETS2 (§3) | TEST-GUIDE assets | PHOTO |
|---|---|---|---|---|---|
| `Mu-a71-boot-bisect.img` | ✓ | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot-pristine.img` | ✓ | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot-seclog.img` | ✓ | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot-memmaprev.img` | ✓ | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot12.img` | — | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot11.img` | ✓ | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot10.img` | ✓ | — | ✓ | ✓ | — |
| `Mu-a71-boot9.img` | ✓ | ✓ | ✓ | ✓ | — |
| `Mu-a71-boot.img` | — | — | ✓ | ✓ | — |
| `Mu-a71-boot-r08rev.img` | — | ✓ | ✓ | ✓ | ✓ |
| `Mu-a71-boot-r11rev.img` | — | ✓ | ✓ | ✓ | ✓ |
| `a71-esp-rehearsal.img` | — | — | ✓ | — | — |
| `a71-winpe.img` | — | — | ✓ | ✓ | — |

Harness census lines: `logs/phase-specx-harness.log` (`CENSUS …`).
Every boot img appears in ≥1 non-ASSETS2 doc; every canonical img in
≥1 doc (esp-rehearsal: ASSETS2 only). No unknown `.img` basenames in
any checked doc. PHOTO start snapshot (46 lines) lacked the r11rev
row — sibling added line 47 (`out/Mu-a71-boot-r11rev.img`
flash-gated-on-B1-photo-sequence) during this lane; close census
above reflects the 47-line state, harness re-run PASS on both.

Protocol Stage 3 branches name only memmaprev (outcome-B branch,
tokens ✓) and seclog (outcome-A/(A1) branch, tokens ✓); the B1
single-revert next steps are spec-names only (`FD12-MM-R09R18` etc.,
no r08rev/r11rev img names in protocol).

## 2. Sha-prefix/size tokens vs ASSETS2 live values

Prompt-supplied values verified against `ASSETS2-AUDIT.md` §3 — **all
six correct, no correction**: r08rev `7518706f`/1564672,
r11rev `cacbb7ad`/1564672, bisect `c4ff708b`/1517568,
pristine `d6fb941a`/1488896, seclog `75bfa64c`/1542144,
memmaprev `731d8033`/1564672. Also canonical in ASSETS2 §3 (not in
prompt six): boot12 `81fbd008`/1564672, boot11
`592331d9`/1564672, boot10 `ccc3478c`/1533952, boot9
`4e8d31c8`/1533952, boot `f2cd324d`/1519616, esp-rehearsal
`e7b5dc9e`/805340672, winpe `b4147c3c`/1677721600.

Per-doc token state (full sha256 + size unless noted):

- **BISECT-PROTOCOL** Artifacts table (lines 17–22): bisect,
  pristine, seclog, boot11, memmaprev, boot10 — all full sha+size
  match ASSETS2. Detail/prefix tokens match: pristine `d6fb941a`,
  memmaprev `731d8033`, seclog `75bfa64c` (lines 261/375/425 +
  full-sha detail lines 30–44); Stage 1 step-4 size list
  (1517568/1488896/1542144/1564672) matches. **r08rev, r11rev,
  boot12: no name, no sha-prefix, no size token anywhere in
  protocol** (harness STATE lines).
- **OUTCOME-AUDIT**: §2 gate table gives full sha+size for 8 imgs
  (bisect, pristine, seclog, boot11, memmaprev, boot12, r08rev,
  r11rev) — all match ASSETS2. R22 (memmaprev→B1 next asset):
  r08rev `7518706f…1868bb` + 1564672 B ✓. R25 (r08rev→r11rev,
  OUTCOME3-landed sequence row): r11rev `cacbb7ad…0aab4b` +
  1564672 B ✓. Header deltas + §0 inventory carry full r08rev/
  r11rev shas matching. (Lane-brief "R11 row": OUTCOME3 has landed,
  so the r11rev successor row is R25; the literal R11 decision row
  is the (C) no-text-after-SEC row and carries no img sha/size.)
- **PHOTO-INTAKE**: zero sha/size tokens for any img in either
  snapshot (§1 field is generic "name + sha-prefix, ASSETS table").
  Only exact img names: r08rev (line 46, both snapshots) and r11rev
  (line 47, close snapshot) — gated-on-B1 wording, no digits to
  mismatch.
- **TEST-GUIDE assets rows** (612–633): 12 rows (11 boot + winpe),
  every full sha+size verbatim ASSETS2 §3. esp-rehearsal row absent.
- **ASSETS2** itself: §2 live rows and §3 catalog agree for
  r08rev/r11rev; §4 spec rows match §3.

## 3. Mismatches (proven only) + missing-row specs (no edits)

**Proven wrong-token mismatches: none.** No sha-prefix, full-sha, or
size digit in any checked doc contradicts ASSETS2. Therefore
`BISECT-PROTOCOL.md` was **not edited** (start hash = close hash
`beab5865…`).

Absences — report-only per lane rule (protocol structure owned by
GUIDE lanes; do not add rows here). Paste-ready specs (verbatim
ASSETS2 §3 rows) for the owning lanes:

| # | Absence | Spec (owning lane to apply) |
|---|---|---|
| A1 | Protocol Artifacts table: no r08rev row | `\| \`out/Mu-a71-boot-r08rev.img\` \| 1564672 B ⚠ oversize \| \`7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb\` \| r08rev \`676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3\` (embedded only) \| B1-split R08-only gated-on-photo (V-R08only, NOT a fix) \|` |
| A2 | Protocol Artifacts table: no r11rev row | `\| \`out/Mu-a71-boot-r11rev.img\` \| 1564672 B ⚠ oversize \| \`cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b\` \| r11rev \`001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e\` (embedded only) \| B1-split R11-only gated-on-photo (V-R11only, NOT a fix) \|` |
| A3 | Protocol Artifacts table: no boot12 row | `\| \`out/Mu-a71-boot12.img\` \| 1564672 B ⚠ oversize \| \`81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5\` \| windows11 \`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82\` \| Stage 2 boot12, NOT a hang-fix \|` |
| A4 | TEST-GUIDE assets: no esp-rehearsal row | `\| \`out/a71-esp-rehearsal.img\` \| 805340672 B \| \`e7b5dc9ec37080b57000d00673bb013d43fe95de1d4f8345f9701d61762415be\` \| n/a (ESP rehearsal carrier) \| non-boot rehearsal carrier \|` |

Documented divergence (not a token mismatch, no action): Stage 2
asset is boot11 in protocol/OUTCOME but boot12 in TEST-GUIDE
narrative/assets ("Stage 2 boot12"); OUTCOME AM8 already records
the tie-break (sha-prefix verbatim vs protocol table `592331d9…`
boot11 / `81fbd008…` boot12; do not swap without main-agent
instruction). Protocol's boot11 tokens are correct for the boot11
file per ASSETS2 — swapping them to boot12 values would create the
mismatch. A1–A3 also imply protocol Stage 3 B1 text could name
`out/Mu-a71-boot-r08rev.img` (then r11rev) as gated next assets
(OUTCOME R22/R25 wording) — structure call for the GUIDE lane.

## 4. Harness / seed / old-harness rc / cleanup

`scripts/test-specx.py` (stdlib): parses ASSETS2 §3 as canonical;
prompt-six vs canonical; census asserts (boot imgs in ≥1
non-ASSETS2 doc, no unknown `.img`); wrong-token line checks (64hex
on an img line must be canonical img/embedded-FD sha; abbreviated
`prefix…suffix` must match an img on the line; table-line sizes
must be canonical or ref tokens 1533952/3145728; assets rows
claiming a sha must carry canonical sha+size); protocol
r08rev/r11rev/boot12 ABSENT state as found. PHOTO absent would be
tolerated snapshot state (not absent this lane).

- Normal: PASS rc0, 175 passes (`logs/phase-specx-harness.log`).
- Seed `--seed`: flips bisect sha prefix `c4ff708b→04ff708b` in a
  **tmp protocol copy** (`tmp/phase-specx/protocol-seed.md` — tmp
  protocol copy used even in this no-edit lane, since the
  line-token checks target protocol rows; production untouched,
  hash-asserted): FAIL rc1 expected, 2 fails (assets-row canonical
  sha + 64hex-on-line) (`logs/phase-specx-seed.log`). Seed copy
  self-cleans.
- Old harnesses (task conditional on a protocol edit — none made;
  run read-only anyway for the rc record): `test-bisectproto.py`
  rc0 (52 passes), `test-guide9.py` rc0 (69), `test-guide10.py`
  rc0 (23) — `logs/phase-specx-old-*.log`.
- Post-cleanup rerun: PASS rc0 (`logs/phase-specx-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-specx-seed-postclean.log`), scratch
  absent verified (`logs/phase-specx-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-specx.py`,
`logs/phase-specx-*.log`. `BISECT-PROTOCOL.md` NOT edited.
