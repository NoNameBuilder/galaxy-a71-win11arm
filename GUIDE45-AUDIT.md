# GUIDE45-AUDIT — stale AP-absent wording in BISECT-PROTOCOL.md fixed in place

Lane GUIDE45. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops, NO downloads. Python harness only (`nice -n 10`, <=60s per run);
git read-only except the one in-place doc edit below. Scratch ONLY
`tmp/phase-guide45/` (seed copy, self-cleaned, verified absent at end).
Logs `logs/phase-guide45-*.log`. Harness `scripts/test-guide45.py`.
ONLY edited doc: `BISECT-PROTOCOL.md`. Deliverables only: edited
`BISECT-PROTOCOL.md`, this audit, `scripts/test-guide45.py`,
`logs/phase-guide45-*.log`.

## Verdict in one line

Stale proven: BISECT Safety AP-absent wording (`:62`, `:67-69`,
`:74-75`) contradicted on-disk AP present (meta name, 5853721210 B).
Minimal in-place replacement of ONLY that wording (6 lines changed,
543 lines kept, BOOT gate/flash words untouched). No gate loosening.

## Evidence — flag, live tokens, on-disk AP

Flag (`DEVSESS3-AUDIT.md:91`, STALE-search table, verbatim row):
"`is **not` + `present locally yet**` (`BISECT-PROTOCOL.md:68-69`,
split across lines: "is **not / present locally yet**. Until it
arrives…") | STILL LIVE in `BISECT-PROTOCOL.md` Safety — contradicts
`PHONE-READY.md:48-50` `AP-PRESENT: YES`. Flagged verbatim as a
live-source-vs-live-source context stale, NOT a DEVSESS1 token".
Context note only in DEVSESS3 (no DEVSESS1 token flipped there).

BISECT live pre-edit (this lane, grep with line numbers;
`logs/phase-guide45-live.log`): `BISECT:62` "**BOOT overwrite risk —
stock AP is absent.**"; `BISECT:67`
"`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`"
(non-meta name); `BISECT:69` "present locally yet**. Until it
arrives, the phone may not boot"; `:74-75` "until the AP file is
downloaded and stock BOOT is restored".

On-disk AP (`STOCKZIP1-AUDIT.md:13-14` "`AP-PRESENT: YES`" §1 table
`:52` AP zip `5853721210` B, §4 `:197`|`AP`|`YES`| meta name;
re-stat this lane, `logs/phase-guide45-live.log`):
`AP_DISK name=AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip size=5853721210`.
Same exact-variant AP, meta form — absent wording genuinely stale,
not a different AP. Pre-edit `git status`/`git diff` for
`BISECT-PROTOCOL.md` empty (clean, 543 lines).

Precedent (same class, fixed): `GUIDE44-AUDIT.md:64-86` (§Fix S2)
folded PHONE-READY step 7 from non-meta name + "It is not present
locally yet" to meta name + `AP-PRESENT: YES` + `5853721210 B`
(`PHONE-READY.md:48-50` live), gate tokens preserved. GUIDE45
applies the identical fold to the BISECT Safety copy of the wording.

## Fix — before / after (BISECT-PROTOCOL.md:62-75 only)

Before:

```text
- **BOOT overwrite risk — stock AP is absent.** Every flash below is
  Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
  `heimdall flash --BOOT ...`: it overwrites the phone's BOOT
  partition. The exact-variant stock AP tarball that can restore
  stock BOOT,
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  (`TEST-GUIDE.md` GUIDE2 §3, `RECOVERYALT-AUDIT.md`), is **not
  present locally yet**. Until it arrives, the phone may not boot
  Android after a bisect flash. The recovery partition is not
  touched by a `--BOOT` flash and Download Mode entry remains
  available, so you can always re-enter Download Mode for the next
  stage or a later stock restore — but do not start Stage 1 unless
  you accept the phone staying unbootable-to-Android until the AP
  file is downloaded and stock BOOT is restored.
```

After:

```text
- **BOOT overwrite risk — stock AP present (`AP-PRESENT: YES`).** Every flash below is
  Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
  `heimdall flash --BOOT ...`: it overwrites the phone's BOOT
  partition. The exact-variant stock AP tarball that can restore
  stock BOOT,
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  (`TEST-GUIDE.md` GUIDE2 §3, `RECOVERYALT-AUDIT.md`), is **present
  locally now (5853721210 B)**. Until stock BOOT is restored from it, the phone may not boot
  Android after a bisect flash. The recovery partition is not
  touched by a `--BOOT` flash and Download Mode entry remains
  available, so you can always re-enter Download Mode for the next
  stage or a later stock restore — but do not start Stage 1 unless
  you accept the phone staying unbootable-to-Android until stock
  BOOT is restored from the AP file.
```

Diff: `git diff --numstat` 6 insertions / 6 deletions
(`logs/phase-guide45-diff.log`); changed lines `:62`, `:67`, `:68`,
`:69`, `:74`, `:75` only; 543 lines kept. Surrounding gate/flash
words untouched: gate line `:63` "Gate for any `--BOOT` flash:
image size must be ≤ BOOT size else STOP — do not flash." and the
`heimdall flash --BOOT ...` overwrite sentence byte-identical;
may-not-boot / recovery-reachable / accept-unbootable warnings kept,
now keyed to restoring stock BOOT from the on-disk AP file instead
of downloading it. Stale tokens `stock AP is absent`, non-meta AP
name, `present locally yet`, `Until it arrives` removed.

## Related harnesses (bisect/pit/devsess/stock; run pre+post, NOT edited)

Token-assert grep over the family first: direct BISECT AP-absent
assert only in `scripts/test-bisectproto.py` (`:27,:59,:63`
AP_NAME / "stock AP filename" / "stock AP is absent");
`test-devsess3.py` / stock family assert `AP-PRESENT` in their own
audits/files, not BISECT wording. Full family list (30), rc pre ->
post (`logs/phase-guide45-old-pre.log`, `logs/phase-guide45-old-post.log`):

| Family | Harnesses | Pre rc | Post rc |
|---|---|---|---|
| bisect (3) | `test-bisect-pack.py` | 0 | 0 |
| | `test-bisectready.py` | 0 | 0 |
| | `test-bisectproto.py` | 0 (52 passes) | 1 (50 passes, 2 fails) |
| devsess (3) | `test-devsess1.py`, `test-devsess2.py`, `test-devsess3.py` | 0 | 0 |
| pit (11) | `test-pitgate1.py`, `test-pitgate2.py`, `test-pitparse.py`, `test-pitparse3.py`, `test-pitparse4.py`, `test-pitparse5.py`, `test-pitweb.py`, `test-webpit1.py`, `test-webpit2.py`, `test-webpit3.py` | 0 | 0 |
| | `test-pit.py` | 1 | 1 (unchanged) |
| stock (13) | `test-stockap.py`, `test-stockboot.py`, `test-stockhunt.py`, `test-stockready.py`, `test-stockready2.py`, `test-stockready3.py`, `test-stockready4.py`, `test-stocksess1.py`, `test-stocksess2.py`, `test-stocksess3.py`, `test-stockzip1.py`, `test-webstock1.py`, `test-webstock2.py` | 0 | 0 |

Post-edit `test-bisectproto.py` rc1 is exactly its 2 stale asserts
("FAIL doc token: stock AP filename", "FAIL doc token: stock AP
absent warning"; `logs/phase-guide45-old-bisectproto-post.log`) —
the GUIDE44 pattern: fixing the doc intentionally flips the old
harness that asserted the stale wording; harness not edited.
`test-pit.py` rc1 pre-existing both sides, unrelated
("FAIL a71-winpe.img size == 67108864 (64 MiB) :: 1677721600",
`logs/phase-guide45-pit-pre.log`). Totals: pre 29x rc0 + 1x rc1;
post 28x rc0 + 2x rc1. Extra post-only corroboration:
`scripts/test-safety1.py` rc0 (`logs/phase-guide45-old-safety1-post.log`).

## New harness / seed / cleanup

- `scripts/test-guide45.py` (stdlib only, `nice -n 10`, <=60s):
  asserts BISECT tokens `AP-PRESENT: YES` (as written post-edit),
  meta AP name, `5853721210`, "present locally now", preserved
  gate token "Gate for any `--BOOT` flash: image size must be
  ≤ BOOT size else STOP — do not flash.", may-not-boot /
  unbootable-until-restored warnings, stale tokens (`stock AP is
  absent`, non-meta AP name, `present locally yet`, `Until it
  arrives`) absent, line count 543, plus this audit's tokens.
  Env `GUIDE45_BISECT=<path>` overrides BISECT path.
- Seed `--seed`: copies BISECT-PROTOCOL.md to `tmp/phase-guide45/`,
  flips `AP-PRESENT: YES` -> `AP-PRESENT: NO` in the copy, validates
  copy -> FAIL rc1 expected; production untouched; scratch
  self-cleaned every exit.
- Logs: `logs/phase-guide45-live.log`,
  `logs/phase-guide45-diff.log`, `logs/phase-guide45-old-pre.log`,
  `logs/phase-guide45-old-post.log`,
  `logs/phase-guide45-old-bisectproto-post.log`,
  `logs/phase-guide45-pit-pre.log`,
  `logs/phase-guide45-old-safety1-post.log`,
  `logs/phase-guide45-harness.log` (PASS rc0),
  `logs/phase-guide45-seed.log` (FAIL rc1 expected), post-cleanup
  reruns and `logs/phase-guide45-cleanup.log` (scratch absent).

Deliverables only: edited `BISECT-PROTOCOL.md`, this audit
(`GUIDE45-AUDIT.md`), `scripts/test-guide45.py`,
`logs/phase-guide45-*.log`. No harness edited, no other doc edited.
