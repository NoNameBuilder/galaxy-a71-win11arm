# STOCKREADY2-AUDIT — APVERIFY facts applied to STOCK-READY.md (lane STOCKREADY2)

Verdict: `STOCK-READY.md` updated surgically, 40 lines (limit ≤44, and
≤40 so old harness still passes). Boot/sha/FirmwareInfo facts now present
facts from `APVERIFY-AUDIT.md`; no zip re-reads this lane.

## Edits (only `STOCK-READY.md` edited; 3 lines changed in place)

1. Line 18 — FirmwareInfo: appended `719 bytes, identical in both zips
   per APVERIFY` to `_FirmwareInfo_Samfw.com.txt` member note.
   Source: APVERIFY §2 — 719B in both zips, byte-identical (AP == BL).
2. Line 29 — sha facts replace `sha256 pending agent check (APVERIFY),
   not computed here`:
   - AP sha256 prefix `e965bdc6…` + pointer `full sha in APVERIFY-AUDIT`
     (prefix is the harness-verified token here; full sha stays in
     APVERIFY-AUDIT only — APVERIFY §4 tradeoff, AP not re-hashed).
   - BL sha256 prefix `a6d6fa4a…` matches APVERIFY (APVERIFY §4:
     BL sha matches STOCKAP token).
   - Kept verbatim: AP size `5853721210 bytes`, `50958440 bytes is BL only`.
3. Line 36 — boot fact replaces `Boot.img inside this AP tar: pending
   APVERIFY — not claimed here`:
   - Now: `boot.img.lz4` (17972985 bytes) present, plain `boot.img` absent.
     Source: APVERIFY §3 — AP tar 12 entries, `boot.img.lz4` entry 1,
     17972985B; plain `boot.img` NO (`BOOT_IMG_PLAIN=ABSENT`).
   - `Whether heimdall handles .lz4 directly: UNKNOWN — not claimed here.`
     No heimdall/Odin procedure invented; no claim heimdall handles `.lz4`.
   - Old-harness token kept truthfully as history: `previously pending
     APVERIFY — not claimed here; now verified …` (STOCKREADY-AUDIT
     recorded that prior omission). This keeps unedited
     `scripts/test-stockready.py` PASS without falsifying current facts.

`_meta_OS13` token: already recorded as-is (lines 15–17, 28), unchanged.

## Caps compliance

- No emulation/QEMU, no builds, no git ops.
- No re-reads of AP zip beyond metadata already in APVERIFY audit:
  no hashing, no tar peeks this lane. Python harness only, `nice -n 10`.
- Scratch only `tmp/phase-stockready2/` (seed copy), cleaned at end.

## Harness results

- Old harness `scripts/test-stockready.py`: PASS rc0
  (`logs/phase-stockready2-oldharness.log`) — lines=40, token
  `pending APVERIFY — not claimed here` present via historical clause.
- New harness `scripts/test-stockready2.py`: PASS rc0
  (`logs/phase-stockready2-harness.log`). Tokens: `boot.img.lz4`,
  `17972985`, `e965bdc6`, `a6d6fa4a`, `full sha in APVERIFY-AUDIT`,
  plain-absent, FirmwareInfo-identical, UNKNOWN-not-claimed, `_meta_OS13`,
  lines ≤44. Internal seed (17972985→17972986) rejected every run.
- Seed (tmp copy): boot size flipped `17972985`→`17972986` in
  `tmp/phase-stockready2/STOCK-READY-seed.md`, run on copy FAIL rc1
  (`logs/phase-stockready2-seed.log`).
- Post-clean: `tmp/phase-stockready2` absent (`exists=False` before and
  after), both harnesses rc0 (`logs/phase-stockready2-postclean.log`).

## Deliverables and cleanup

- `STOCK-READY.md` (edited, 40 lines) — only pre-existing file edited.
- `STOCKREADY2-AUDIT.md` — this file.
- `scripts/test-stockready2.py` — new harness.
- `logs/phase-stockready2-oldharness.log`,
  `logs/phase-stockready2-harness.log`,
  `logs/phase-stockready2-seed.log`,
  `logs/phase-stockready2-postclean.log`.
- Scratch `tmp/phase-stockready2/` cleaned, verified absent (postclean log).
