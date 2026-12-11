# TMPRM4 audit — delete reclaimable UniXNU feed caches R1-R8

Lane TMPRM4. COORDINATOR APPROVED deletion of DISKGUARD2 R1-R8 reclaimable
feed caches under `/home/signalss/a71/UniXNU/out/feeds/`. NO EMULATION/QEMU,
NO builds, no git ops. Python harness only (`nice -n 10`, ≤90s; `du` per dir
allowed). Scratch ONLY `tmp/phase-tmprm4/` (guard/delete script, removed at
end, verified absent). Logs: `logs/phase-tmprm4-*.log`.
Harness: `scripts/test-tmprm4.py`.

Sources read: `DISKGUARD2-AUDIT.md` (R1-R8 paths+sizes verbatim below,
347161698 total, BUILD-NEEDED mu_basecore-89034cbb 336274761B NEVER,
symlink 8f10084c->89034cbb note), `FEEDRESTORE7-AUDIT.md` (sibling
snapshot-or-absent: board revert + symlink landed, see Keep-verify).

## DISKGUARD2 R1-R8 targets (verbatim)

| # | Path | Size B |
|---|---|---:|
| R1 | /home/signalss/a71/UniXNU/out/feeds/corecrypto-2023-5ef10490 | 237191824 |
| R2 | /home/signalss/a71/UniXNU/out/feeds/xnu-0b4b910d | 92560217 |
| R3 | /home/signalss/a71/UniXNU/out/feeds/IOStorageFamily-ad2e13e0 | 10622991 |
| R4 | /home/signalss/a71/UniXNU/out/feeds/libdispatch-50d3508d | 3693722 |
| R5 | /home/signalss/a71/UniXNU/out/feeds/libpthread-67dc7894 | 1490446 |
| R6 | /home/signalss/a71/UniXNU/out/feeds/AvailabilityVersions-1c8ff76f | 813839 |
| R7 | /home/signalss/a71/UniXNU/out/feeds/libplatform-08d11127 | 761207 |
| R8 | /home/signalss/a71/UniXNU/out/feeds/UniXNU-sm8550-common-3394c251 | 27452 |

Reclaimable total: 347161698 B. Excluded NEVER:
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb` 336274761 B
BUILD-NEEDED. Symlink path
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` must remain
lexists after (FEEDRESTORE7 revert+symlink state; symlink target must
survive).

## Guards (STOP whole lane, delete NOTHING on any fail — PASS)

Log: `logs/phase-tmprm4-guard-delete.log`. Delete script re-guarded all
8 in-process before any `rmtree`. Per target: exists IS dir (not symlink);
`du -sb` size == audit size exact; parent == feeds dir (no traversal);
target != mu_basecore-89034cbb and != mu_basecore-8f10084c.

- R1 corecrypto-2023-5ef10490 du 237191824==237191824 PASS
- R2 xnu-0b4b910d du 92560217==92560217 PASS
- R3 IOStorageFamily-ad2e13e0 du 10622991==10622991 PASS
- R4 libdispatch-50d3508d du 3693722==3693722 PASS
- R5 libpthread-67dc7894 du 1490446==1490446 PASS
- R6 AvailabilityVersions-1c8ff76f du 813839==813839 PASS
- R7 libplatform-08d11127 du 761207==761207 PASS
- R8 UniXNU-sm8550-common-3394c251 du 27452==27452 PASS
- GUARD_VERDICT PASS

## Deletion (python shutil.rmtree ONLY)

`logs/phase-tmprm4-guard-delete.log`: `shutil.rmtree` each guarded target
only. Deleted 8 dirs, 347161698 B total
(237191824+92560217+10622991+3693722+1490446+813839+761207+27452).
Verify absent each: `lexists_after=False` for all 8.
Feeds after: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` only.

## Keep-verify before/after (PASS)

`logs/phase-tmprm4-guard-delete.log` KEEP_BEFORE / KEEP_AFTER identical:

- mu_basecore-89034cbb dir present both: lexists=True islink=False
  isdir=True.
- mu_basecore-8f10084c symlink present both (FEEDRESTORE7 landed;
  not created here): lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb. Symlink path remains lexists after.
- sweet board sha token unchanged (prefix only): e2485a67 before and
  after, size 972 both. Prefix recorded only, no full sha here.

## Disk (df before/after)

`logs/phase-tmprm4-guard-delete.log` (delete-script instant,
shutil.disk_usage free on /home/signalss/a71; df -B1 line same log):

- DF before free: 8671936512
- DF after free: 9040936960
- DF delta (after-before): 369000448 vs 347161698 deleted (fs block
  rounding / concurrent other-lane fs activity).

## Harness / seed / cleanup

`scripts/test-tmprm4.py` (stdlib): audit tokens (347161698, each deleted
name+path, each size, mu_basecore-89034cbb, mu_basecore-8f10084c,
board prefix e2485a67), live checks (each deleted name absent assert
lexists==False, mu_basecore-89034cbb present isdir-not-link assert,
8f10084c symlink readlink==mu_basecore-89034cbb assert, board prefix
==e2485a67 assert).

- Normal: PASS rc0 (`logs/phase-tmprm4-harness.log`).
- Seed `--seed`: creates `tmp/phase-tmprm4/seedfile` in own scratch,
  asserts-absent on it fails rc1 expected (`logs/phase-tmprm4-seed.log`);
  seed cleans own seedfile (self-cleaned).
- Cleanup: `tmp/phase-tmprm4/` removed, verified absent
  (`logs/phase-tmprm4-cleanup.log`); post-cleanup harness PASS rc0
  (`logs/phase-tmprm4-harness-postclean.log`) + seed FAIL rc1
  (`logs/phase-tmprm4-seed-postclean.log`); 8 targets KEPT deleted,
  mu+symlink KEPT, scratch absent at final check.

Deliverables only: this audit, `scripts/test-tmprm4.py`,
`logs/phase-tmprm4-*.log`.
