# GUIDE3FIX-AUDIT — test-guide3.py superseded ESP token (lane GUIDE3FIX)

Host-only harness edit. No device ops, no git ops.
Only project file edited: `scripts/test-guide3.py`.
`TEST-GUIDE.md` unchanged by this lane: sha256 before and after
identical, `36a5f6dd62f819e9a7a90eff76be30439a5096ffeddb6e7301d0e552e292732e`
(`logs/phase-guide3fix-sha-pre.log`, `logs/phase-guide3fix-sha-post.log`).
Scratch only `tmp/phase-guide3fix/` for this lane, removed at end
(`logs/phase-guide3fix-cleanup.log`); the harness `--seed` mode's
legacy internal scratch `tmp/phase-guide3/` (created by the mandated
seed run, script path unmodified) was also removed at cleanup.

## 1. Repro (pre-fix)

`python3 scripts/test-guide3.py` → rc 1, 36/37
(`logs/phase-guide3fix-repro.log`). Sole failure, verbatim:

```text
FAIL live ESP dest UNKNOWN skip
RESULT pass=36/37 fail=1
```

Assert (name `ESP dest UNKNOWN skip`), expected token in
`scripts/test-guide3.py`:

```python
("ESP dest UNKNOWN skip",
 "ESP slice — **dest UNKNOWN, skip if unknown, do not invent one.**"),
```

This matches `ISOSPEC-AUDIT.md` §4 (guide3 rc1 36/37, sole FAIL
`ESP dest UNKNOWN skip`, pre-existing stale token) and
`GUIDE3-AUDIT.md` edit 5 (original GUIDE3 UNKNOWN wording).

## 2. Ground truth (GUIDE4 supersession)

`GUIDE4-AUDIT.md` mapping row 3: old "ESP slice — dest UNKNOWN, skip
if unknown, do not invent one" replaced by
"ESP slice — **not deployed anywhere.**" — `pe` already carries
identical boot content; primary creates/tests `pe` only
(`skip=1638434 count=1638332`); collapsed contingency only if BDS
ignores `pe` (shrink 3276732s, ESP `skip=34 count=1638400`).
Current `TEST-GUIDE.md` Step 2 step 5 (verbatim head):

```text
ESP slice — **not deployed anywhere.** `pe` already carries the
identical boot content (`EFI/BOOT/BOOTAA64.EFI` and
`EFI/Microsoft/Boot/bootmgfw.efi`+BCD), so the primary deploy
creates/tests `pe` only (1638332 sectors = 838825984 B,
`skip=1638434 count=1638332` above).
```

Contingency tokens present in guide: `3276732s`, ESP
`skip=34 count=1638400` (that host-offset token was already checked
separately by test-guide3 and PASSed pre-fix; unchanged).

## 3. Fix

Minimal edit in `scripts/test-guide3.py` only — expected token and
check name updated, comment citing GUIDE4 supersession added:

```python
# GUIDE4 superseded GUIDE3 ESP-dest-UNKNOWN line: pe-only primary.
("ESP not deployed anywhere",
 "ESP slice — **not deployed anywhere.**"),
```

No other check changed. The separate `ESP slice host offset`
(`skip=34 count=1638400`) token, the `status row corrected` token,
and all GUIDE3/GUIDE2 preservation checks are untouched.

## 4. Results

- Live: `python3 scripts/test-guide3.py` → PASS 37/37, rc 0
  (`logs/phase-guide3fix-harness.log`); sole former failure now
  `PASS live ESP not deployed anywhere`.
- Seed: `python3 scripts/test-guide3.py --seed` (artifact sha
  stripped in scratch copy) → FAIL rc 1, exactly the full-sha token,
  `SEED RESULT fails=1 expectedFAIL=YES`
  (`logs/phase-guide3fix-seed.log`). Seed behaviour unchanged.
- Neighbours (PX): `scripts/test-guide2.py` PASS 32/32 rc 0
  (`logs/phase-guide3fix-guide2.log`); `scripts/test-guide4.py`
  PASS 21/21 rc 0 (`logs/phase-guide3fix-guide4.log`) — confirms
  `ISOSPEC-AUDIT.md` §4 counts and no interference from this fix.
- Post-cleanup re-run: `python3 scripts/test-guide3.py` PASS 37/37
  rc 0 (`logs/phase-guide3fix-postcleanup.log`); harness needs
  nothing from scratch.

## 5. Deliverables / cleanup

- `scripts/test-guide3.py` (edited), `GUIDE3FIX-AUDIT.md` (this file),
  `logs/phase-guide3fix-*.log` (sha-pre, repro, harness, seed,
  guide2, guide4, sha-post, postcleanup, cleanup).
- `tmp/phase-guide3fix/` and the seed-created legacy
  `tmp/phase-guide3/` removed; verified absent in
  `logs/phase-guide3fix-cleanup.log`.
