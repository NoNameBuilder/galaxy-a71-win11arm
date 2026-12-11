# SHAFIX40 audit — test-guide22/23 r09rev present-token fix (post-GUIDE36)

Lane SHAFIX40. **NO EMULATION/QEMU, NO builds/compiles.** Python harness
only (`timeout 60 nice -n 10`, ≤60 s each). Scratch only
`tmp/phase-shafix40/` (seed subdirs `guide22/`, `guide23/`; removed,
verified absent). Logs: `logs/phase-shafix40-*.log`.
Edited only: `scripts/test-guide22.py`, `scripts/test-guide23.py`.

Sources: `GUIDE36-AUDIT.md` §3/§4 (guide22 rc1 17 passes / 9 fails,
guide23 rc1 21 passes / 14 fails; asset-absent check still FAIL actual;
pending flips by design), `GUIDE35-AUDIT.md` §1–§2 spec tokens,
`R09FD4-AUDIT.md` real tokens: img `out/Mu-a71-boot-r09rev.img`
**1564672 B** sha256
`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
(prefix `10cd638f`), FD **3145728 B embedded-only** sha256
`36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`,
desc **87** (87 desc, Heap 2/1, WLAN present). Live img re-hashed this
lane this value before edits: `exists=True size=1564672
sha256=10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`.

## 1. Repro (verbatim, pre-edit)

`logs/phase-shafix40-repro-guide22.log`: rc1, `RESULT passes=17 fails=9`
— FAILs: doc tokens `pending-build`, `feed-blocked`,
`R09FD3 STOP NEGATIVE` (as r09rev row wording), `no size/sha claimed`;
source `OUTCOME R26 R09FD3 STOP NEGATIVE`; row `pending-build`,
`no invented size 1564672`, `no invented sha256`; asset
`FAIL r09rev asset absent pending-build (no img hash)`.

`logs/phase-shafix40-repro-guide23.log`: rc1, `RESULT passes=21 fails=14`
— FAILs: doc tokens `pending-build`, `feed-blocked`, `STOP NEGATIVE`,
`no size/sha claimed`, `pending-build (no sha claimed)`; source
`OUTCOME R26 R09FD3 STOP NEGATIVE`, `GUIDE22 protocol pending-build`,
`GUIDE22 protocol feed-blocked`; row `pending-build`, size col
`pending-build (1564672 B ⚠ oversize)`, sha col
`pending-build (10cd638f…full)`, `no invented size 1564672`,
`no invented sha256`; asset `FAIL r09rev asset absent pending-build
(no img hash)`.

Matches GUIDE36 §3 actuals exactly (17/9, 21/14). Class (b): docs are
post-GUIDE36 live-present; harnesses asserted pre-fold-in pending/absent.

## 2. Live rows read before token change (mirrored forms quoted)

BISECT-PROTOCOL.md (r08rev L23 / r11rev L24 / r09rev L25): size col
`1564672 B`, sha col backticked full sha — r08
`` `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` ``,
r11 `` `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` ``,
r09 `` `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` ``;
r09 row also `R09FD4 PASS — present, 87 desc, Heap 2/1, WLAN present`.
No FD col in BISECT rows — FD pinned via OUTCOME source token in
guide22 (see §3), not invented in the row.

TEST-GUIDE.md (r08rev L642 / r11rev L643 / r09rev L644): size col
`1564672 B ⚠ oversize` (all three), sha col backticked full sha
(r08 `7518706f…`, r11 `cacbb7ad…`, r09 `10cd638f…full` above), FD col
`<rev> \`<full FD sha>\` (embedded only)` — r08
`r08rev \`676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3\` (embedded only)`,
r11 `r11rev \`001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e\` (embedded only)`,
r09 `r09rev \`36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa\` (embedded only)`;
r09 branch col adds `R09FD4 PASS, 87 desc, Heap 2/1, WLAN present`.

In-harness r08/r11 form already present (preserved verbatim):
`r09rev row immediately after r11rev row` check
(`r09[0] == r11[0] + 1`) in both harnesses — kept unchanged.

## 3. Token updates (only r09rev pending/absent asserts)

Preserved unchanged: image path / `r09rev` / `2-B1c` / `B1-split R09-only`
/ gated-on-sequence / `flash-gated-on-B1-photo-sequence` /
`R08→R11→R09` / `asset only, not a fix` (guide22) / `NOT a fix`
(guide23) / pipes+cols counts / row-after-r11rev / historical source
tokens that still pass live (`R09FD3-AUDIT.md STOP NEGATIVE`,
`OUTCOME4-AUDIT.md ABSENT`, `ASSETS3-AUDIT.md …ABSENT`).

guide22 (`BISECT-PROTOCOL.md`): dropped doc/source tokens
`pending-build`, `feed-blocked`, `STOP NEGATIVE`, `no size/sha claimed`,
`OUTCOME … pending-build`, `OUTCOME R09FD3 STOP NEGATIVE`; added
`R09FD4 PASS`, `87 desc`, `Heap 2/1`, `1564672 B`, full img sha,
`10cd638f` prefix; OUTCOME source now full img sha + full FD sha +
`R09FD4-AUDIT.md`. Row: `pending-build`/no-size/no-sha negatives →
`cols[2] == "1564672 B"` and `cols[3] == \`<full img sha>\``
(r08/r11 form), `R09FD4 PASS`/`87 desc`/`Heap 2/1` in row,
`pending-build not in row`, positive 64-hex + prefix. Asset:
absent-check → present + size 1564672 + live sha256 == full sha.

guide23 (`TEST-GUIDE.md`): dropped `pending-build`, `feed-blocked`,
`STOP NEGATIVE`, `no size/sha claimed`, `pending-build (no sha claimed)`,
OUTCOME/BISECT pending+feed+STOP source tokens; added `R09FD4 PASS`,
`87 desc`, `Heap 2/1`, `1564672 B ⚠ oversize`, full img sha, `10cd638f`
prefix, full FD sha, `(embedded only)`; sources OUTCOME full img+FD
sha, BISECT full img sha + `87 desc`. Row: size col
`== "1564672 B ⚠ oversize"`, sha col `== \`<full img sha>\``, FD col
`== r09rev \`<36a8fc07…full>\` (embedded only)` (r08/r11 form),
`pending-build not in row`, positive size/prefix/64-hex/FD.
Asset: absent-check → present + size 1564672 + live sha256.

Seeds (both): was strip `r09rev`→`z09z`; now flip img sha token
`10cd638f…`→`00cd638f…` (first char) in scratch copy only,
production untouched asserted, seed copy + scratch self-clean.
Scratch retargeted `tmp/phase-guide22|23/` → `tmp/phase-shafix40/guide22|23/`
per lane caps.

## 4. Results

| Run | rc | RESULT | Log |
|---|---|---|---|
| guide22 normal | 0 | passes=38 fails=0 | `logs/phase-shafix40-harness-guide22.log` |
| guide23 normal | 0 | passes=47 fails=0 | `logs/phase-shafix40-harness-guide23.log` |
| guide22 `--seed` (sha flip) | 1 | seed passes=35 fails=4 | `logs/phase-shafix40-seed-guide22.log` |
| guide23 `--seed` (sha flip) | 1 | seed passes=44 fails=4 | `logs/phase-shafix40-seed-guide23.log` |
| post-cleanup guide22 / guide23 | 0 / 0 | 38/0, 47/0 | `logs/phase-shafix40-harness-guide*-postclean.log` |
| post-cleanup seeds | 1 / 1 | 35/4, 44/4 | `logs/phase-shafix40-seed-guide*-postclean.log` |

Seed FAILs are the flipped-sha doc/row/col/prefix checks only;
`seed: production doc untouched` PASS in both.

## 5. Out of scope (recorded only, NOT touched)

Per GUIDE36 §3/§4 pending-flip FAILs are by-design historical-census
harness flips: `test-guide33`, `test-guide34`, `test-guide35`,
`test-outcome4`, `test-photoform4`, `test-specx2` (guide33/34/35/
outcome4/photoform4/specx2). Triage later; this lane edited none.

## 6. Cleanup

`tmp/phase-shafix40/` removed; absence verified
(`logs/phase-shafix40-cleanup.log`: SCRATCH_ABSENT_OK; seed runs
self-clean, final check absent). Post-cleanup PASS rc0 both (§4).
Git read-only: `git diff --stat` = only the 2 harness files
(99 insertions / 51 deletions claimed by stat output at lane time).

Deliverables only: `scripts/test-guide22.py`, `scripts/test-guide23.py`,
this audit, `logs/phase-shafix40-*.log`.
