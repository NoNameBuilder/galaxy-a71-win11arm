# GUIDE12 audit — TEST-GUIDE assets section vs live `out/` (verify)

Lane GUIDE12. Read-only check of `TEST-GUIDE.md` `## Boot image assets`
(GUIDE11 EOF append, 10 rows) vs live `out/*.img`. No QEMU, no builds,
no git ops. Live sha256 via `nice sha256sum` (`logs/phase-guide12-live.log`).
Scratch only `tmp/phase-guide12/` (seed self-cleans; removed, verified absent).

## Result: no mismatch — `TEST-GUIDE.md` NOT edited

Guide sha256 unchanged by this lane: `61b6a8b0a9948873500c749c6d9d9fa314f8b76eb80a961eca37a4ee70d7388f` (post-check).

| Row (`out/…`) | Guide size/sha256-prefix | Live size/sha256-prefix | Verdict |
|---|---|---|---|
| Mu-a71-boot-bisect.img | 1517568 / `c4ff708b` | 1517568 / `c4ff708b` | match |
| Mu-a71-boot-pristine.img | 1488896 / `d6fb941a` | 1488896 / `d6fb941a` | match |
| Mu-a71-boot-seclog.img | 1542144 ⚠ oversize / `75bfa64c` | 1542144 / `75bfa64c` | match |
| Mu-a71-boot-memmaprev.img | 1564672 ⚠ oversize / `731d8033` | 1564672 / `731d8033` | match |
| Mu-a71-boot12.img | 1564672 ⚠ oversize / `81fbd008` | 1564672 / `81fbd008` | match |
| Mu-a71-boot11.img | 1564672 ⚠ oversize / `592331d9` | 1564672 / `592331d9` | match |
| Mu-a71-boot10.img | 1533952 / `ccc3478c` | 1533952 / `ccc3478c` | match |
| Mu-a71-boot9.img | 1533952 / `4e8d31c8` | 1533952 / `4e8d31c8` | match |
| Mu-a71-boot.img | 1519616 / `f2cd324d` | 1519616 / `f2cd324d` | match |
| a71-winpe.img | 1677721600 / `b4147c3c` | 1677721600 / `b4147c3c` | match |

Full 64-char shas in both guide rows and `logs/phase-guide12-live.log` agree
byte-for-byte (harness asserts full sha, not only prefix). Oversize flags
correct: flagged rows are exactly the boot imgs >1533952 B boot10 class
(seclog/memmaprev/boot12/boot11); a71-winpe carrier exempt (ASSETS §4).
Footnote wording vs `ASSETS-AUDIT.md` §4: identical sentence
(`oversize = larger than boot10 1533952 B proven-fit class; BOOT partition
size UNKNOWN (no real print-pit sample), margin uncomputable — fit not
claimed. Same-session print-pit at flash time decides.`); guide then adds
the GUIDE11 gate line (not in ASSETS, as recorded there).

Extra live img not a guide row: `out/a71-esp-rehearsal.img` 805340672 B /
`e7b5dc9e…415be` — matches ASSETS §1 live table; excluded from guide rows
by design (ASSETS §4 paste block, GUIDE11). Not a mismatch.

## New imgs since ASSETS (r08rev)

Snapshot-or-absent: **ABSENT**. `out/Mu-a71-boot-r08rev.img` not present;
no `R08FD2-AUDIT.md` sibling landed in repo. `R08FD-AUDIT.md` on record:
ABORTED-BY-USER, no img created, scratch FD discarded unverified, not packed.
No missing-row candidate, no row added. Live `out/*.img` set (11 files)
equals ASSETS §1 set — nothing new since ASSETS.

## Harness / seed / cleanup

`scripts/test-guide12.py` (stdlib): parses TEST-GUIDE assets rows, live
sha256+size asserts per row, oversize-flag + footnote-token asserts,
unlisted-live-img check (rehearsal allowlisted, see above).

- Normal: PASS rc0, 54/54 (`logs/phase-guide12-test.log`).
- Seed `--seed` (tmp guide copy, first row sha first char flipped
  `c4ff708b→04ff708b`): FAIL rc1 expected, 49/51 (`logs/phase-guide12-test-seed.log`).
- Scratch `tmp/phase-guide12/` absent after runs (`SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-guide12.py`,
`logs/phase-guide12-*.log`. `TEST-GUIDE.md` untouched (no proven mismatch).
