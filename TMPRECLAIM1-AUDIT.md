# TMPRECLAIM1 audit — verify DISKGROWTH1 reclaim candidates (report only)

Lane TMPRECLAIM1. Report only — delete NOTHING this lane,
NO EMULATION/QEMU, NO builds, no git ops. Python harness only
(`nice -n 10` ≤90s; probe elapsed 0.891s; `du -sb` per dir
≤60s timeout budget, all rc0 no partial (fd10 0.667s,
drivers2 0.028s, pack10 0.003s); depth≤2 listings plus
newest walk capped depth≤4, named files ≤55s, none capped).
Scratch only `tmp/phase-tmpreclaim1/` (probe script, removed
at end, verified absent). Logs: `logs/phase-tmpreclaim1-*.log`
(probe `logs/phase-tmpreclaim1-probe.log`, start
2026-12-12T01:57:39+0200).
Harness: `scripts/test-tmpreclaim1.py`.

Sources read: `DISKGROWTH1-AUDIT.md` (candidates
`tmp/phase-fd10` 929689528B, `tmp/phase-drivers2` 430722241B,
`tmp/phase-pack10` 6232587B; stockxbl excluded KEEPER; df
probe1 8914292736), `TMPIMAGE7-AUDIT.md` (28 dirs excl. own,
`STALE_CANDIDATE_COUNT 0`, stockxbl keeper 4194304B),
`TMPIMAGE6-AUDIT.md` (fd10/drivers2/pack10 ACTIVE-UNKNOWN
baselines, same du sizes).

## Reconcile TMPIMAGE7 stale-0 — why these were NOT stale

TMPIMAGE7 classification rule, verbatim substance: "STALE-
CANDIDATE = not active/keeper AND mtime older than 24h at
probe (cutoff 2026-12-11T01:51:09+02:00; both dir mtime and
newest depth≤2 mtime checked)"; "All other <24h dirs are
ACTIVE-UNKNOWN, conservatively not candidates this lane."
TMPIMAGE7 table at probe 2026-12-12T01:51:09+02:00:
fd10 ACTIVE-UNKNOWN (<24h, 5.42h), drivers2 ACTIVE-UNKNOWN
(<24h, 6.76h dir / 3.90h newest), pack10 ACTIVE-UNKNOWN
(<24h, 5.40h). TMPIMAGE6 (01:47:49) same class/baselines:
fd10 5.36h, pack10 5.35h, drivers2 3.85h newest.
So DISKGROWTH1 "largest reclaim candidate" (§5/§7 ranking
by untouched size) never meant STALE at that hour: sizes
byte-identical since TMPIMAGE6/7, but newest mtimes are
2026-12-11 evening, <24h at every probe so far. They cross
24h only on 2026-12-12 evening (per-dir below) — exactly
DISKGROWTH1 §7: "they cross 24h on 2026-12-12 evening if
owners do not clean" / TMPIMAGE7: "re-census then before
any deletion decision."

## Live checks (probe 2026-12-12T01:57:39+0200)

DF_FREE_NOW 8911900672 (gate 7441920000,
margin 1469980672; arithmetic
8911900672-7441920000=1469980672). DISKGROWTH1 probe1
8914292736 margin 1472372736; delta -2392064 volatile.

In-flight lanes <1h (probe): RECENT_ROOT_MD_LT1H_COUNT 192,
RECENT_LOGS_LT1H_COUNT 1799. Tail audits: DISKGROWTH1
01:56:09, RELEASE15 01:56:20, HEALTH28 01:56:38, WEBPIT1
01:56:56; logs/inventory: phase-hangsynth18-snapshot
01:56:07, phase-push96 (live dir), phase-status19-inventory
01:57:13, phase-health29 head 01:57:12 (superseding),
phase-webpit1 logs 01:57:08-14. Briefed current set
status19/release15/hangsynth18/health28/webpit1/push96 (+
push/health/status/release/hangsynth/webpit/diskgrowth
series) — candidate stems fd10/drivers2/pack10 match NONE
(probe LANE_MATCH match_any=False exact_match=False each).

| Path | du -sb B (live, rc0) | Dir mtime | Newest file mtime (depth≤4) | Age h at probe | 24h crossing (newest+24h) |
|---|---|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 2026-12-11T20:26:08+0200 | 2026-12-11T20:26:37+0200 uefi/Build/a71Pkg/DEBUG_CLANGPDB/a71.map | 5.517 | 2026-12-12T20:26:37+02:00 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 2026-12-11T19:05:26+0200 | 2026-12-11T21:56:52+0200 moorea-pristine/.git | 4.013 | 2026-12-12T21:56:52+02:00 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 2026-12-11T20:26:51+0200 | 2026-12-11T20:26:51+0200 work/a71-kernel | 5.513 | 2026-12-12T20:26:51+02:00 |

Walk depth≤4 entries: fd10 2775 capped=False, drivers2 695
capped=False, pack10 13 capped=False. All three du sizes
byte-identical to DISKGROWTH1/TMPIMAGE7/TMPIMAGE6 tokens
(929689528 guard token, 430722241, 6232587).

Contents top-level (names only) + depth≤2 class:
- fd10 (3): `DSDT.aml|uefi|work`; depth2 uefi = EDK2 tree
  (.github/Binaries/BootShim/Build/... build_uefi.py) +
  work/edk2-conf → build scratch/worktree, newest is Build
  output a71.map. No live input role shown.
- drivers2 (1): `moorea-pristine`; depth2 .git/Drivers/
  Extensions/Libraries/ProvisioningPkgs/Services/Settings/
  docs + README → pristine driver-copy tree, NOT build
  output. Scratch-class path (tmp/phase-*) but possible
  re-extraction source — extra guard below (confirm
  vendor/drivers copy suffices before any deletion).
- pack10 (1): `work`; depth2 work/inputs + work/
  SILICIUM_UEFI.fd-bootshim[.gz] + work/a71-kernel →
  build/package scratch.
- xbl.elf inside (depth≤4 name search): fd10 hits=0,
  drivers2 hits=0, pack10 hits=0. None is keeper content.

stockxbl-keeper: separate path
`/home/signalss/galaxy-a71-win11arm/tmp/stockxbl` (isdir
True), `tmp/stockxbl/xbl.elf` isfile True size 4194304,
top `_FirmwareInfo_Samfw.com.txt|xbl.elf`. All candidates
is_stockxbl_path=False, ≠ that path. KEEPER — excluded,
never a candidate, safe untouched this lane.

## Verdicts (delete NOTHING here; deletion cmd spec words only)

Guard set for every RECLAIMABLE-GUARD-SPEC below, all must
pass at execution time or verdict reverts to HOLD:
G1 re-run `du -sb` == token size; G2 now ≥ 24h crossing
above AND newest mtime unchanged (re-walk depth≤4);
G3 recheck audits/logs <1h — stem still matches no active
lane; G4 path ≠ tmp/stockxbl and tmp/stockxbl/xbl.elf
(4194304) still present untouched; G5 coordinator approval.
Then spec words only: `rm -rf -- <exact path>` (fd10:
`rm -rf -- /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10`;
drivers2: `rm -rf -- /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2`
plus G6 confirm vendor/drivers pristine copy suffices
else HOLD; pack10:
`rm -rf -- /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10`).
NOT executed this lane.

| Path | Size B | Age h | Verdict now (<24h, ACTIVE-UNKNOWN) |
|---|---:|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 5.517 | HOLD now (reason: <24h ACTIVE-UNKNOWN class, crossing 2026-12-12T20:26:37+02:00) — RECLAIMABLE-GUARD-SPEC after crossing+G1..G5 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 4.013 | HOLD now (reason: <24h ACTIVE-UNKNOWN, crossing 2026-12-12T21:56:52+02:00; pristine-copy caution G6) — RECLAIMABLE-GUARD-SPEC after crossing+G1..G6 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5.513 | HOLD now (reason: <24h ACTIVE-UNKNOWN class, crossing 2026-12-12T20:26:51+02:00) — RECLAIMABLE-GUARD-SPEC after crossing+G1..G5 |

Reclaimable now: 0 B. Total reclaimable after guards:
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B.

Projected df if all three reclaimed after guards (volatile,
re-measure live): 8911900672+1366644356=10278545028 projected
DF; projected margin 10278545028-7441920000=2836625028
vs gate 7441920000 PASS.
Arithmetic: 8911900672+1366644356=10278545028
Arithmetic: 10278545028-7441920000=2836625028

## Harness / seed / cleanup

`scripts/test-tmpreclaim1.py` (stdlib, `nice -n 10`): audit
tokens (929689528 guard token, 430722241, 6232587, total
1366644356 + arithmetic 929689528+430722241=1360411769 and
1360411769+6232587=1366644356, DF_FREE_NOW 8911900672,
gate 7441920000 + margin 1469980672 + arithmetic
8911900672-7441920000=1469980672, projected 10278545028 +
margin 2836625028 + arithmetic tokens, ages 5.517/4.013/
5.513, crossing times, HOLD and RECLAIMABLE-GUARD-SPEC
tokens, full paths, stockxbl-keeper token
`tmp/stockxbl/xbl.elf` + 4194304 + KEEPER); live assert
stockxbl/xbl.elf present; live DF printed snapshot-only.

- Normal: PASS rc0 (`logs/phase-tmpreclaim1-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-tmpreclaim1/seed-audit.md`,
  size token flipped 929689528->929689529, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpreclaim1-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpreclaim1-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpreclaim1-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpreclaim1-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpreclaim1.py`,
`logs/phase-tmpreclaim1-*.log`. Delete NOTHING this lane.
