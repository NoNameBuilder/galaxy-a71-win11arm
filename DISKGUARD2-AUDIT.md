# DISKGUARD2 audit — UniXNU feed sizes + reclaim candidates (REPORT ONLY)

Lane DISKGUARD2. REPORT ONLY — delete NOTHING this lane. NO EMULATION/QEMU,
NO builds. Python harness only (`nice -n 10`); ONE `nice -n 10 timeout 60
du -sb` per feed dir (all rc0, timeout not hit, no partial-token needed);
no recursive python walks (depth-1 listdirs + `statvfs` only). Scratch only
`tmp/phase-diskguard2/` (removed at end, verified absent). Git read-only:
`rev-parse HEAD`/`--short HEAD` in clones `/home/signalss/a71/UniXNU` and
`/home/signalss/a71/UniXNU-sweet` only. Logs: `logs/phase-diskguard2-*.log`.
Harness: `scripts/test-diskguard2.py`.

Sources read: `ASSETS5-AUDIT.md` (DF_FREE 7835652096, gate margin
+393732096, feeds 9 names, UniXNU du 769578600 B),
`FEEDDECIDE-AUDIT.md` (config hardcode census §2), `GENFWDIAG-AUDIT.md` +
`SCMDIAG-AUDIT.md` (R08-era feed token), `FEEDRESTORE4-AUDIT.md` (fetch
created the 9 dirs), `FEEDWEB-AUDIT.md` + `FEEDWEB2-AUDIT.md` (fetch docs
tokens), `FEEDRESTORE6-AUDIT.md` (sibling snapshot-or-absent, see §1).

Path note: project `out/feeds` is ABSENT live (both censuses). The feed
tree measured is `/home/signalss/a71/UniXNU/out/feeds/*` (the `out/feeds`
under the UniXNU clone, as in ASSETS5/FEEDRESTORE4).

## 1. Live census start vs end (sibling may change state mid-lane)

Start (`logs/phase-diskguard2-snapshot-start.log`, rc0) and end
(`logs/phase-diskguard2-snapshot-end.log`, rc0) listdirs are identical:
9 feed names, `mu_basecore-8f10084c` ABSENT at both, `mu_basecore-89034cbb`
PRESENT at both. Exact names (both censuses):
`['AvailabilityVersions-1c8ff76f', 'IOStorageFamily-ad2e13e0', 'UniXNU-sm8550-common-3394c251', 'corecrypto-2023-5ef10490', 'libdispatch-50d3508d', 'libplatform-08d11127', 'libpthread-67dc7894', 'mu_basecore-89034cbb', 'xnu-0b4b910d']`

`FEEDRESTORE6-AUDIT.md`: ABSENT at lane start, PRESENT at lane end
(sibling landed mid-lane). Its tokens (read at end):
`FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE`, `FETCH_ATTEMPT=0`,
`FETCH_RC=NOT-ATTEMPTED` — no refetch ran, consistent with no `8f10084c`
dir appearing this lane; board left BROKEN-schema2. No feed state is
claimed beyond these two snapshots.

Post-cleanup live note (harness `FEED_LIVE` run, after §1 end census):
`mu_basecore-8f10084c` then PRESENT as a symlink
`mu_basecore-8f10084c -> mu_basecore-89034cbb` (relative readlink,
20 B link; sibling FEEDRESTORE7 in flight, audit absent at that
check). No separate du taken for the symlink — its target is the
already-measured `mu_basecore-89034cbb` tree, a dereferencing du
would double-count. §6 estimate therefore still applies to a real
(non-symlink) `8f10084c` dir, not to this link.

Clone HEADs (read-only `rev-parse`, both censuses identical):
UniXNU `7b12379` / `7b1237932be1c66c85b39ddb702e1473deb1cc3b`;
sweet `d3dd6fd` / `d3dd6fdf9e889f08b2564d92f7fef5b5c913263e`
(matches ASSETS5). Config live token (snapshot logs):
`MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
— points at `8f10084c` (absent as a real dir at both censuses;
symlink per post-cleanup note above), no repoint this lane.

## 2. Disk margin restatement vs 7441920000 gate (volatile — re-measure live)

Recorded DF tokens (`statvfs` project root, snapshot logs):

```
DF_FREE_ASSETS5 7835652096
DF_FREE_START 8078807040
DF_FREE_END 7358517248
Arithmetic (gate): 7441920000
Arithmetic: 7835652096-7441920000=393732096
Arithmetic: 8078807040-7441920000=636887040
Arithmetic: 7358517248-7441920000=-83402752
Arithmetic: 8078807040-7835652096=243154944
Arithmetic: 7358517248-8078807040=-720289792
```

| Snapshot | DF free B | Margin vs 7441920000 |
|---|---:|---:|
| ASSETS5 recorded | 7835652096 | +393732096 PASS |
| DISKGUARD2 start | 8078807040 | +636887040 PASS |
| DISKGUARD2 end | 7358517248 | -83402752 FAIL (below gate) |

Margin token (seed target): +636887040 at start; end margin -83402752.
Free swung -720289792 B start→end within this lane (concurrent lanes;
FEEDRESTORE6's own P3 reads 7644323840 then 8098713600 B mid-lane —
same volatility, no attribution claimed). Verdict: gate PASS at ASSETS5
and at lane start, FAIL at lane end. Any build/fetch decision must
re-measure live; these tokens are snapshot-only.

## 3. Per-feed sizes and classes (ONE du -sb per feed, rc0 all)

Log: `logs/phase-diskguard2-du-feeds.log` (timeout 60 not hit for any).

| Feed dir (`/home/signalss/a71/UniXNU/out/feeds/…`) | du -sb B | Class |
|---|---:|---|
| mu_basecore-89034cbb | 336274761 | BUILD-NEEDED |
| corecrypto-2023-5ef10490 | 237191824 | FETCH-CACHE? / UNKNOWN-USE |
| xnu-0b4b910d | 92560217 | FETCH-CACHE? / UNKNOWN-USE |
| IOStorageFamily-ad2e13e0 | 10622991 | FETCH-CACHE? / UNKNOWN-USE |
| libdispatch-50d3508d | 3693722 | FETCH-CACHE? / UNKNOWN-USE |
| libpthread-67dc7894 | 1490446 | FETCH-CACHE? / UNKNOWN-USE |
| AvailabilityVersions-1c8ff76f | 813839 | FETCH-CACHE? / UNKNOWN-USE |
| libplatform-08d11127 | 761207 | FETCH-CACHE? / UNKNOWN-USE |
| UniXNU-sm8550-common-3394c251 | 27452 | FETCH-CACHE? / UNKNOWN-USE |

Arithmetic: feeds_sum 683436459 (=336274761+237191824+92560217+10622991
+3693722+1490446+813839+761207+27452). FETCH-CACHE? others (8) sum:
347161698. BUILD-NEEDED mu sum: 336274761. 347161698+336274761=683436459.

UniXNU clone one-run du: 769578600 (`logs/phase-diskguard2-du-sweet.log`,
identical to ASSETS5 769578600). 769578600-683436459=86142141 non-feed
remainder (ASSETS4 pre-feed UniXNU du was 86142091; 50 B boundary drift,
snapshot-only).

### BUILD-NEEDED basis (mu_basecore-89034cbb, and any 8f10084c if present)

R08-era token, only quote relied on (GENFWDIAG row 3a; SCMDIAG §3
identical): `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
— the successful R08/R11 EDK2 builds used a mu_basecore feed tree as
`EDK_TOOLS_PATH`/`MU_EDK2_DIR`, no other feed named. Present
`mu_basecore-89034cbb` is at the same fetched commit
`cfb93724a06ff86ff5ba971413368a7809ee42a5` (FEEDRESTORE4; FEEDDECIDE §1:
name mismatch is pin-key only, `89034cbb`=ref branch vs
`8f10084c`=commit branch over the same pin). No `mu_basecore-8f10084c`
present at either census, so no present-`8f` size exists this lane.
Config hardcode census (FEEDDECIDE §2, snapshot-scoped): token
`8f10084c` = 90 matching lines in 46 files, 0 in `scripts/*.sh`,
90 in `*.py` harnesses — deleting/replacing the mu feed without the
coordinator's A/B/C decision breaks that wiring; this lane decides none.

### FETCH-CACHE? basis + UNKNOWN-USE caveat (the other 8)

FEEDWEB docs tokens quoted (FEEDWEB-AUDIT F2 / FEEDWEB2 §0):
"Network access is required for `unixnu fetch`, which updates the module
submodules and fetches Apple source references and a Mu_Basecore tree."
and "Regenerated by ./unixnu fetch" (FEEDWEB Q2 snippet, mu feed
context). FEEDRESTORE4's fetch log shows the same single fetch creating
all 9 dirs (`Cloning into '…/mu_basecore-89034cbb/…'` plus
`git -C …/feeds/libpthread-67dc7894 fetch …`, `…/corecrypto-2023-5ef10490
fetch …`, `…/IOStorageFamily-ad2e13e0 fetch …` lines).

Caveat (why `?` + UNKNOWN-USE, not a firm kernel-only claim): no token
in FEEDWEB/FEEDWEB2 names these 8 feeds individually or states they are
needed only for UniXNU kernel builds. The R08 token above proves only
that the EDK2 build needs a mu feed, not that the other 8 are unused
by any UniXNU kernel build. Local counter-evidence that at least two
feed into the sweet kernel path: sweet `board.toml` [kernel] archives
(FEEDRESTORE6 verbatim quote) lists `"build-corecrypto-14.py"` and
`"build-libpthread-kernel.py"` — so `corecrypto-2023-5ef10490` and
`libpthread-67dc7894` are plausibly kernel-build inputs, still
fetch-regenerable. Per-feed use beyond that: UNKNOWN-USE.

## 4. UniXNU-sweet clone du + .git split

Log: `logs/phase-diskguard2-du-sweet.log` (one du each, rc0; live tee
missed the pipe, lines transcribed verbatim from the live run output in
that log's NOTE — no re-run performed).

| Path | du -sb B |
|---|---:|
| /home/signalss/a71/UniXNU-sweet | 403224 |
| /home/signalss/a71/UniXNU-sweet/.git | 140377 |
| sweet non-.git (arithmetic 403224-140377) | 262847 |

Sweet total 403224 B matches ASSETS5 exactly. `.git` measured by du
only (no recursive walk of `.git` contents this lane). Sweet clone is
KEPT (device repo for fetch `-D ../UniXNU-sweet`); its `.git` 140377 B
is recorded for the split, not a reclaim spec below.

## 5. Reclaim candidate specs (path + size; coordinator decides; NOTHING deleted)

Refetch-regenerates evidence: quotes in §3 ("Regenerated by ./unixnu
fetch"; fetch "fetches Apple source references and a Mu_Basecore tree")
plus FEEDRESTORE4 observed rc0 fetch creating all 9 dirs. UNKNOWN
residue: whether a future `unixnu fetch` cleans unknown/extra entries
under `out/feeds/` is UNVERIFIED (FEEDDECIDE §3 risk iii), and no
token states fetch requires network-free/offline regeneration — F2
quote says network is required. Reclaim therefore = delete only on
coordinator approval, expecting a networked refetch to regenerate.

Engineer-sized candidates (BUILD-NEEDED mu excluded; sweet `.git`
excluded as KEPT-clone internals):

| # | Path | Size B | Class | Regeneration |
|---|---|---:|---|---|
| R1 | /home/signalss/a71/UniXNU/out/feeds/corecrypto-2023-5ef10490 | 237191824 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R2 | /home/signalss/a71/UniXNU/out/feeds/xnu-0b4b910d | 92560217 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R3 | /home/signalss/a71/UniXNU/out/feeds/IOStorageFamily-ad2e13e0 | 10622991 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R4 | /home/signalss/a71/UniXNU/out/feeds/libdispatch-50d3508d | 3693722 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R5 | /home/signalss/a71/UniXNU/out/feeds/libpthread-67dc7894 | 1490446 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R6 | /home/signalss/a71/UniXNU/out/feeds/AvailabilityVersions-1c8ff76f | 813839 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R7 | /home/signalss/a71/UniXNU/out/feeds/libplatform-08d11127 | 761207 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |
| R8 | /home/signalss/a71/UniXNU/out/feeds/UniXNU-sm8550-common-3394c251 | 27452 | FETCH-CACHE? / UNKNOWN-USE | ./unixnu fetch (quote §3) |

Reclaimable total if R1–R8 all approved: 347161698 B. Largest single
candidate corecrypto 237191824 B is 68% of that total. Excluded:
`mu_basecore-89034cbb` 336274761 B BUILD-NEEDED (§3), sweet clone
403224 B + its `.git` 140377 B KEPT, UniXNU clone 769578600 B KEPT.
Deleting R1–R8 breaks any UniXNU kernel build until refetch; it does
not by itself break the R08-shaped EDK2 build (mu token only, §3).

## 6. FEEDRESTORE6 refetch headroom estimate (8f dir ≈ 89034cbb size)

Estimate input (spec arithmetic): hypothetical real
`mu_basecore-8f10084c` dir ≈ present `mu_basecore-89034cbb` size
336274761 B (same fetched commit per FEEDDECIDE/FEEDHASH; a schema2
fetch creates the new-name dir in addition, it does not shrink the
existing tree). FEEDRESTORE6 itself attempted no fetch
(`FETCH_ATTEMPT=0`, P1 STOP), so this is a forward estimate only.

| Baseline DF | Margin now | After +336274761 B 8f dir | Margin after |
|---:|---:|---:|---:|
| 7835652096 (ASSETS5) | +393732096 | 7499377335 | +57457335 PASS, thin |
| 8078807040 (lane start) | +636887040 | 7742532279 | +300612279 PASS |
| 7358517248 (lane end) | -83402752 | 7022242487 | -419677513 FAIL |

Even reclaiming all R1–R8 (+347161698 B) at the lane-end DF gives
7705678946 B, margin +263758946 PASS, but then adding the 8f dir:
7705678946-336274761=7369404185 B, margin -72515815 — still below
gate if DF stays at lane-end level. Verdict: headroom at ASSETS5/start
snapshots was positive but thin; at the lane-end snapshot there is NO
headroom for an additional 8f-sized tree, with or without R1–R8
reclaim, until free space recovers by ≥72515815 B beyond the
reclaim-then-8f level (≥419677513 B beyond lane-end free with no
reclaim). Re-measure live immediately before any refetch; DF swung
720289792 B within this lane.

## Harness / seed / cleanup

`scripts/test-diskguard2.py` (stdlib, `nice -n 10`, ≤90s): audit tokens
(each of the 9 feed names, each feed size, feeds_sum 683436459, others
347161698, reclaimable 347161698, DF tokens 7835652096/8078807040/
7358517248, gate 7441920000, margins +393732096/+636887040/-83402752,
8f-estimate 336274761 and after-8f margins +57457335/+300612279/
-419677513/-72515815, UniXNU du 769578600, sweet 403224/.git 140377/
non-.git 262847, HEAD shorts+fulls, config MU_EDK2_DIR token, R08
`EDK_TOOLS_PATH` token, FEEDDECIDE census 90/46, FEEDRESTORE6 verdict
+ FETCH_ATTEMPT=0 tokens, refetch quotes, BUILD-NEEDED/FETCH-CACHE?/
UNKNOWN-USE class tokens), live checks (UniXNU feeds listdir printed
snapshot-only `FEED_LIVE`, project `out/feeds` existence + 8f presence
printed not asserted, live free printed `DF_FREE_LIVE` with
`GATE_LIVE_PASS`/`GATE_LIVE_FAIL_BELOW_GATE` verdict printed not
asserted — DF is volatile across concurrent lanes, §2; audit tokens
are the hard assert). No du re-run in harness, no walks beyond
depth-1 listdir.

- Normal: PASS rc0 (`logs/phase-diskguard2-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-diskguard2/seed-audit.md`,
  margin token `636887040`→`636887041` all occurrences in copy):
  FAIL rc1 expected (`logs/phase-diskguard2-seed.log`); production
  audit untouched (sha256 before/after in harness), seed copy removed.
- Post-cleanup rerun + seed + scratch-absent verification:
  `logs/phase-diskguard2-harness-postclean.log`,
  `logs/phase-diskguard2-seed-postclean.log`,
  `logs/phase-diskguard2-cleanup.log` (`SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-diskguard2.py`,
`logs/phase-diskguard2-*.log`. Nothing deleted this lane.
