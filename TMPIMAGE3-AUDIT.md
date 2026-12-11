# TMPIMAGE3 audit — owner ID for 6 UNKNOWN nonzero `tmp/phase-*` dirs (REPORT ONLY)

Lane TMPIMAGE3. REPORT ONLY — delete NOTHING this lane. NO
EMULATION/QEMU, NO builds, no git ops. Python harness only
(`nice -n 10`, ≤60s; depth≤2, no content reads inside the unknown
dirs — names/sizes/mtimes only). Scratch only
`tmp/phase-tmpimage3/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage3-*.log`.
Harness: `scripts/test-tmpimage3.py`.

Sources read: `TMPIMAGE2-AUDIT.md` (UNKNOWN-nonzero 6 rows + method,
below), `TMPIMAGE-AUDIT.md`, `TMPRM1-AUDIT.md`, live `tmp/` listdir.
Primary evidence: `logs/phase-tmpimage3-census.log` (per-dir
names/sizes/mtimes depth≤2 + every grep hit line or NO-HIT).

TMPRM2 sibling snapshot-or-absent: `TMPRM2-AUDIT.md` absent at
census (`TMPRM2_AUDIT_EXISTS False`, glob `*TMPRM2*` = [] ->
TMPRM2_AUDIT_ABSENT). The 3 stale dirs in flight are excluded from
this lane's hunts/classification; snapshot only, still present at
census with TMPIMAGE2 sizes unchanged: `tmp/phase-prodimg2` 161718,
`tmp/phase-vendrv` 77821, `tmp/phase-fd9` 15792 (all newest mtime
2026-12-11). Nothing here deleted them.

## Method

Per UNKNOWN dir: depth≤2 `getsize` census (depth1 files + depth2
files in immediate subdirs; subdirs below depth2 DEEP-SKIPPED, size
PARTIAL where >0), newest mtime. Owner hunt: literal grep of the
dirname token in root `*.md` + `acpi/*.md` (456 files: 343 root +
113 acpi, each ≤512KB cap, 0 skipped) -> verbatim hit lines in the
census log. Contained-filename hunt: grep of the largest depth≤2
file basename (top file) in the same md corpus — required when the
dirname hunt is NO-HIT (no owner hit); run for all 6 here, plus
top-level file basenames where different. Classes:
OWNER-FOUND-STALE (audit cleanup promise + old mtime) /
OWNER-FOUND-ACTIVE (recent mtime or lane-running/live-source hint) /
STILL-UNKNOWN (all hunts NO-HIT apart from census rows).

Tokens as found (census snapshot, probe 2026-12-12T01:16+02:00):

- UNKNOWN_NONZERO_COUNT 6
- OWNER_FOUND_STALE_COUNT 2
- OWNER_FOUND_ACTIVE_COUNT 2
- STILL_UNKNOWN_COUNT 2
- ZERO_PHASE_DIRS_LIVE 22

TMPIMAGE2 baseline rows (verbatim names/sizes/mtimes; live census
below matches every size exactly):

| Path | Size B (depth≤2) | Files | Newest mtime | Deep skipped | TMPIMAGE2 class |
|---|---:|---:|---|---:|---|
| tmp/phase-pack10 | 5816676 | 3 | 2026-12-11 | 1 | UNKNOWN |
| tmp/phase-fd10 | 1668659 | 12 | 2026-12-11 | 12 | UNKNOWN |
| tmp/phase-sectouch | 155793 | 1 | 2026-12-11 | 0 | UNKNOWN |
| tmp/phase-ipa | 117808 | 2 | 2026-12-11 | 0 | UNKNOWN |
| tmp/phase-fvsize | 15792 | 1 | 2026-12-11 | 0 | UNKNOWN |
| tmp/phase-drivers2 | 11997 | 5 | 2026-12-11 | 8 | UNKNOWN |

## Per-dir findings

### tmp/phase-pack10 — STILL-UNKNOWN

Depth≤2: 5816676 B, 3 files, deep_skipped 1 (`work/inputs/`, 5
entries beyond depth2). Top: `work/` only. Files:
`work/SILICIUM_UEFI.fd-bootshim` 3146192,
`work/SILICIUM_UEFI.fd-bootshim.gz` 1141217, `work/a71-kernel`
1529267. Newest mtime 2026-12-11T20:26:51+02:00.

Dirname grep `phase-pack10`: 5 hits, all census rows, no owner:

- `CLEANUP-AUDIT.md:30: | 6232587 | phase-pack10 | 2.4 |`
- `CLEANUP-AUDIT.md:70: | phase-pack10 | 6232587 | 2.4 | too-new |`
- `DISKGUARD-AUDIT.md:131: | tmp/phase-pack10 | 5816676 | SCRATCH-RESIDUE?? |`
- `DISKGUARD-AUDIT.md:213: | tmp/phase-pack10 | 5816676 | SCRATCH-RESIDUE?? |`
- `TMPIMAGE2-AUDIT.md:46: | tmp/phase-pack10 | 5816676 | 3 | 2026-12-11 | 1 | NO-HIT owner (only CLEANUP-AUDIT census + DISKGUARD census hits) | UNKNOWN |`

Top-file grep (largest file basename): NO-HIT quoted verbatim from
census log: `NO-HIT TOPFILE phase-pack10 largest=work/SILICIUM_UEFI.fd-bootshim token=SILICIUM_UEFI.fd-bootshim`
(0 hits in root+acpi md corpus).

Supplementary (not an md-audit hit, classification unchanged):
`scripts/pack-bootimg.py:180,182,186` writes exactly
`SILICIUM_UEFI.fd-bootshim` / `.gz` / `a71-kernel` into a work dir
(default `tmp/phase-pack`, line 56 — not `phase-pack10`), with no
rmtree/cleanup in the script. Producer tool identified; no audit
owner + no cleanup promise found -> STILL-UNKNOWN.

### tmp/phase-fd10 — OWNER-FOUND-ACTIVE

Depth≤2: 1668659 B, 12 files, deep_skipped 12. Top: `DSDT.aml`
16173, `uefi/`, `work/`. Depth2 files include `uefi/Mu-a71-0.img`
1384448, `uefi/Status.md` 237065, `uefi/build_uefi.py` 17312,
`uefi/Building.md` 3718, `uefi/README.md` 1793, `uefi/LICENSE` 1884,
`uefi/build_active_devices.sh` 2145, `uefi/setup_env.sh` 2611,
`uefi/.gitmodules` 824, `uefi/pip-requirements.txt` 586,
`uefi/.gitignore` 100. Newest mtime 2026-12-11T20:26:13+02:00
(`work/edk2-conf/`).

Dirname grep `phase-fd10`: 68 hits. Owner = FD10 build tree.
Cleanup promises found are for sibling dirs only, NOT this dir:

- `FD10-PLAN.md:260: Scratch \`tmp/phase-fd10prep/\` removed at end of lane (harness rebuilds`
- `acpi/FD10FV-AUDIT.md:149: Scratch \`tmp/phase-fd10fv/\` deleted at lane end (verified empty/absent`
- `FD10-PLAN.md:69: default \`$ROOT/tmp/phase-fd10\` (guard also allows`
- `FD10-PLAN.md:173: # -> out/SILICIUM_UEFI-windows10.fd  (scratch tmp/phase-fd10/, sha+size printed)`

Later lanes cite it as live/preferred snapshot source (lane-running
hint -> ACTIVE, not a stale candidate):

- `acpi/BINSIZE-AUDIT.md:4: Host-only static audit. FD10 tree: \`tmp/phase-fd10/uefi/\`. Cross-checked`
- `acpi/MEMPROT-AUDIT.md:5: snapshot below); FD10 tree \`tmp/phase-fd10/uefi/\` (cited as FD10 tree).`
- `acpi/HOBSRC-AUDIT.md:7: \`tmp/phase-fd10/uefi/.../MemoryMapLib.c\` (89 desc) preferred over live`
- `acpi/GAP529-AUDIT.md:5: \`tmp/phase-fd10/uefi/\`. Prior lanes cited, not recomputed: MEMPROT`
- `acpi/FD10FV-AUDIT.md:84: 2. Snapshot: \`tmp/phase-fd10/DSDT.aml\` (FD10 build tree) 16173 B,`

Top-file grep `Mu-a71-0.img`: 1 hit, census only
(`DISKGUARD-AUDIT.md:108`). Classification rests on the dirname
hits above: OWNER-FOUND-ACTIVE.

### tmp/phase-sectouch — OWNER-FOUND-STALE

Depth≤2: 155793 B, 1 file, deep_skipped 0. Top/file:
`snapshot-base.dsl` 155793. Newest mtime 2026-12-11T23:02:57+02:00.

Dirname grep `phase-sectouch`: 9 hits. Owner audit in `acpi/`
(missed by TMPIMAGE2's root-only hunt):

- `acpi/SECTOUCH-AUDIT.md:1: # SEC Y771 touch emit adjudication — NEGATIVE zero-scope (phase-sectouch, DR lane)`
- `acpi/SECTOUCH-AUDIT.md:6: Clones lived in \`tmp/phase-sectouch/\` (kernel-a71@1ba7a90,`
- `acpi/SECTOUCH-AUDIT.md:7: exynos9810-woa@6e2cacf1, cleaned at end); harness LIVE mode recomputes`
- `acpi/SECTOUCH-AUDIT.md:162: Exclusive-pin9 claimants == [TSC1]. RECORDED fallbacks stated when`
- `acpi/SECTOUCH-AUDIT.md:163: clones/local DT absent post-cleanup. \`--seed\` injects TSC2 SCSY0761`
- census-only: `DISKGUARD-AUDIT.md:133,216`, `DOCPUSH-AUDIT.md:52` (sparse-checkout mention), `TMPIMAGE2-AUDIT.md:49`

Caveat on the cleanup promise: the quoted promise (lines 6-7) is
for the clones ("cleaned at end"), and lines 162-163 state RECORDED
fallbacks apply "when clones/local DT absent post-cleanup". Live
dir no longer holds the clones — only the harness snapshot file
remains. Supplementary script check confirms the residue source:
`scripts/test-sectouch.py:59` `SCRATCH = ROOT / "tmp" / "phase-sectouch"`,
lines 219-221 write `snapshot-base.dsl` on every run, and the only
`rmtree` (line 457) removes the temp merge dir, never the snapshot;
audit lines 160-163 describe the snapshot as harness temp output.
Top-file grep: `NO-HIT TOPFILE phase-sectouch largest=snapshot-base.dsl token=snapshot-base.dsl`
(0 md hits — filename itself is harness-internal, not audit-named).

Owner lane finished (audit delivered), clones cleaned as promised,
harness-recreated snapshot residue + old (2026-12-11) mtime ->
OWNER-FOUND-STALE, with the clones-vs-whole-dir wording caveat
above for the coordinator.

### tmp/phase-ipa — STILL-UNKNOWN

Depth≤2: 117808 B, 2 files, deep_skipped 0. Top: `harness/`.
Files: `harness/merged-ipa.dsl` 104933, `harness/DSDT.aml` 12875.
Newest mtime 2026-12-11T19:42:46+02:00.

Dirname grep `phase-ipa`: 13 hits, no owner — substring log-name
hits + census rows only:

- `ACPI-CHECK.md:764: Logs: \`logs/phase-ipa-check-{pre,post}-{merged4,merged3}.log\`,`
- `ACPI-CHECK.md:765: \`logs/phase-ipa-check-dt-evidence.log\`, \`logs/phase-ipa-check-diff.log\`,`
- `CLEANUP-AUDIT.md:31: | 117808 | phase-ipa | 46.4 |`
- `CLEANUP-AUDIT.md:71: | phase-ipa | 117808 | 46.4 | too-new |`
- `DISKGUARD-AUDIT.md:135: | tmp/phase-ipa | 117808 | SCRATCH-RESIDUE?? |`
- `DISKGUARD-AUDIT.md:217: | tmp/phase-ipa | 117808 | SCRATCH-RESIDUE?? |`
- `TMPIMAGE2-AUDIT.md:50: | tmp/phase-ipa | 117808 | 2 | 2026-12-11 | 0 | NO-HIT owner (hits are \`phase-ipa-check-*\` log names in ACPI-CHECK.md + CLEANUP/DISKGUARD census) | UNKNOWN |`

Top-file grep: NO-HIT quoted verbatim: `NO-HIT TOPFILE phase-ipa largest=harness/merged-ipa.dsl token=merged-ipa.dsl`
(0 hits). STILL-UNKNOWN.

### tmp/phase-fvsize — OWNER-FOUND-STALE

Depth≤2: 15792 B, 1 file, deep_skipped 0. Top/file:
`merged6-harness/DSDT.aml` 15792. Newest mtime
2026-12-11T22:59:39+02:00.

Dirname grep `phase-fvsize`: 9 hits. Owner audit in `acpi/`
(missed by TMPIMAGE2's root-only hunt), explicit cleanup promise:

- `acpi/FVSIZE-AUDIT.md:213: Scratch \`tmp/phase-fvsize/\` removed at lane end (harness recreates`
- `acpi/FVSIZE-AUDIT.md:214: \`tmp/phase-fvsize/merged6-harness/\` only when recompiling a present`
- `acpi/FVSIZE-AUDIT.md:55: FD9 cross-check (harness-asserted, \`logs/phase-fvsize-harness.log\`):`
- census-only: `DISKGUARD-AUDIT.md:138,220`, `TMPIMAGE2-AUDIT.md:53`

Live content is exactly the harness-recreated path named in the
promise (`merged6-harness/DSDT.aml`). Top-file grep `DSDT.aml`
hits 62 generic md rows (other lanes' DSDT.aml, not owner-specific)
— decisive evidence is the dirname promise above. Owner lane
finished, removal promised, residue present, old mtime ->
OWNER-FOUND-STALE.

### tmp/phase-drivers2 — OWNER-FOUND-ACTIVE

Depth≤2 (PARTIAL — deep_skipped 8, not the tree size): 11997 B,
5 files. Top: `moorea-pristine/` only. Depth2 files:
`moorea-pristine/CODE_OF_CONDUCT.md` 5251,
`moorea-pristine/LICENSE.md` 2971, `moorea-pristine/README.md`
2009, `moorea-pristine/.gitattributes` 1515,
`moorea-pristine/.gitignore` 251. Newest mtime
2026-12-11T21:56:52+02:00 (`moorea-pristine/.git/`).

Dirname grep `phase-drivers2`: 73 hits. Original cleanup promise
superseded — later audits treat `moorea-pristine` as the live
default BSP source (live-source hint -> ACTIVE):

- `DRIVERS-AUDIT.md:183: Lane AR (host-only, scratch \`tmp/phase-drivers2/\` only, clones removed at`
- `VENDORPOP-AUDIT.md:21: | 2 | BSP source \`tmp/phase-drivers2/moorea-pristine\` @\`3a2f39b\` | present, \`.git/HEAD\` + \`rev-parse HEAD\` = \`3a2f39bc612f648c1e12c6dfa38821229b0e95c7\`, INF count 109 (case-insens. and lowercase). No re-clone needed |`
- `VENDRV-AUDIT.md:31: | \`--src\` / \`--source DIR\` | \`tmp/phase-drivers2/moorea-pristine\` (\`DEFAULT_SRC\`) | pristine BSP tree |`
- `VENDRV-AUDIT.md:160: is only needed if \`tmp/phase-drivers2/moorea-pristine\` is gone — the`
- `CLEANUP-AUDIT.md:28: | 430722241 | phase-drivers2 | 83.8 |` (full-walk size; depth≤2 11997 is NOT the tree size)

Top-file grep `CODE_OF_CONDUCT.md`: 2 generic tree-listing hits
(`acpi/SURYACLONE-AUDIT.md:35`, `acpi/UKESTAGE-AUDIT.md:63`), not
owner evidence. Classification rests on the dirname hits:
OWNER-FOUND-ACTIVE. Not a candidate; must not be judged by its
11997 depth≤2 partial size.

## Summary table

| Path | Size B (depth≤2) | Files | Newest mtime | Deep skipped | Class |
|---|---:|---:|---|---:|---|
| tmp/phase-pack10 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 1 | STILL-UNKNOWN |
| tmp/phase-fd10 | 1668659 | 12 | 2026-12-11T20:26:13+02:00 | 12 | OWNER-FOUND-ACTIVE |
| tmp/phase-sectouch | 155793 | 1 | 2026-12-11T23:02:57+02:00 | 0 | OWNER-FOUND-STALE |
| tmp/phase-ipa | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 0 | STILL-UNKNOWN |
| tmp/phase-fvsize | 15792 | 1 | 2026-12-11T22:59:39+02:00 | 0 | OWNER-FOUND-STALE |
| tmp/phase-drivers2 | 11997 | 5 | 2026-12-11T21:56:52+02:00 | 8 | OWNER-FOUND-ACTIVE |

Zero-size update (count-only, no per-dir hunt): DISKGUARD/TMPIMAGE2
said ZERO_PHASE_DIRS 22; live census (excl. this lane's scratch)
ZERO_PHASE_DIRS_LIVE 22 — count unchanged, membership churned
(TMPIMAGE2-era `phase-feedrestore3`/`phase-health7` no longer
listed; `phase-amssrecover`/`phase-push71` now zero-size; full
live names list in census log §ZERO-SIZE). Live nonzero phase-*
now 11 excl. self (new since TMPIMAGE2: `phase-shafix30`,
`phase-triage1` — not hunted this lane).

## Candidate specs (OWNER-FOUND-STALE only — coordinator decides)

| Path | Size B (depth≤2, complete; re-guard before any deletion) |
|---|---:|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-sectouch | 155793 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fvsize | 15792 |

Stale total: 171585 B. Deletion NOT performed this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage3.py` (stdlib, `nice -n 10`): audit tokens
(UNKNOWN_NONZERO_COUNT 6, OWNER_FOUND_STALE_COUNT 2,
OWNER_FOUND_ACTIVE_COUNT 2, STILL_UNKNOWN_COUNT 2,
ZERO_PHASE_DIRS_LIVE 22, TMPRM2_AUDIT_ABSENT, REPORT ONLY, and
each `tmp/phase-*` unknown dirname token), count-token regex guard.

- Normal: PASS rc0 (`logs/phase-tmpimage3-harness.log`).
- Seed `--seed` (copy `tmp/phase-tmpimage3/seed-audit.md`, count
  token flipped 6→999): FAIL rc1 expected
  (`logs/phase-tmpimage3-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage3-harness-postclean.log`), seed FAIL rc1
  (`logs/phase-tmpimage3-seed-postclean.log`), scratch absent
  verified (`logs/phase-tmpimage3-cleanup.log` + final check).

Deliverables only: this audit, `scripts/test-tmpimage3.py`,
`logs/phase-tmpimage3-*.log`.
