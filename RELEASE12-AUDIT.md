# RELEASE12-AUDIT — v0.2.0-alpha gate-state delta since RELEASE11 (report only)

Lane RELEASE12. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release12/` (deleted at end, verified absent). Logs
`logs/phase-release12-*.log`. Harness `scripts/test-release12.py`.
Sources read: `RELEASE11-AUDIT.md` (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` G3, chain
`READINESS-CHAIN: BLOCKED-L5`, L1 PRESENT-SYMLINK, L2 PRESENT 335784B,
L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD on R09FD4 PASS, L5
PRESENT-UNVERIFIED at its inventory snapshot with FD12BUILD PRESENT
only at its final recheck — FD sha `853c87ce…bb9dd7` terminus carried
there for record, not folded),
`FD12BUILD-AUDIT.md` (BUILD PASS rc0: FD sha
`853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`
3145728 B, descriptor count 89 both methods, packed img sha
`5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
1564672 B, `DXE Heap` exact-name count 1 `0x9A917000+0x012E9000`),
sibling `GUIDE37-AUDIT.md` snapshot-or-absent (ABSENT at this lane's
inventory snapshot, PRESENT at final recheck mid-lane flip — FD12 doc
fold state at inventory was living docs already carrying fd12 rows,
§0/§1 G5; final-recheck harness tokens carried there for record,
inventory-snapshot token governs this delta), sibling
`STATUS11-AUDIT.md` snapshot-or-absent (PRESENT at inventory
snapshot: `CHAIN-L5=PASS-BUILD`, FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`,
img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`,
`PASS: 0 BLOCKED: 7` carried, photo outstanding, PIT oversize flag).

Gate delta rule this lane: RELEASE11 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE11-AUDIT.md` §1 / `RELEASE3-AUDIT.md` §1, then
`CHANGED`/`UNCHANGED` on the verdict. A refined blocker under an
unchanged verdict is recorded in its own token column and counted
separately, not as a verdict change. G3 focus: FD12BUILD PASS does
satisfy the build-evidence link for L5 (build log rc0 + FD sha +
packed img sha/sizes + desc 89 + heap tokens, §2). Gate PASS only if
the RELEASE3 evidence form is fully met — it is not fully met:
the RELEASE3 criterion clause `with G2 landed` is unmet (FD12BUILD
is a tmp-copy canonical FD12, `NOT a fix`, canonical hang-fix step
absent), the FD12 FD is embedded-only (no FD12 file at
`out/SILICIUM_UEFI-windows*.fd`), and the PIT oversize gate remains
(img 1564672 B > 1533952 B boot10 token; pit-parse BOOT size ≥ img
required, real BOOT size not found). So G3 stays blocked with exact
remaining tokens `G2-NOT-LANDED` and `PIT-BOOT-OVERSIZE`
(`BOOT-SIZE-NOT-FOUND`); device gates G1/G4 remain overall.

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 2
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 1

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, GenFw production, or sweep was
created or fabricated this lane (FD12 build and guide folds are
sibling lanes' work, observed read-only here by stat/listdir/token
counts only).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release12-inventory.log`, checked
2026-12-12T01:42:53+02:00 this lane. Values are those snapshots, not
a live claim after them; HEAD and sibling state may move again
(GUIDE37 audit landed mid-lane after this snapshot; if it lands,
this audit's §1 G5 token remains the as-found inventory token).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `960ecee87b7b72546361a71f92bdba2f47f404a8` (`git rev-parse HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE11-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`, chain `READINESS-CHAIN: BLOCKED-L5`, L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-UNVERIFIED; R09FD4 PASS tokens img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods |
| `FD12BUILD-AUDIT.md` | PRESENT at inventory snapshot — BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`, raw 2 / Upper 0), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, OVERSIZE FLAG vs 1533952 B boot10 token |
| `GUIDE37-AUDIT.md` sibling | ABSENT at inventory snapshot this lane, PRESENT at final recheck this lane (mid-lane flip, snapshot-or-absent; `logs/phase-release12-recheck.log`) — FD12 doc fold state at inventory: living docs already carry fd12 rows (`TEST-GUIDE.md:645` full FD+img shas, `BISECT-PROTOCOL.md:26` full img sha `3-FD12` row, splitlines TEST-GUIDE 652 / BISECT 543 vs RELEASE11 651 / 542); final-recheck tokens carried for record: GUIDE37 harness `24 pass / 0 fail`, rows T/B/O APPLIED, R27 + `3-FD12` tokens. Inventory-snapshot G5 token below remains the governing token (folded-in-docs with no landed GUIDE37 audit/harness-pass at snapshot; landed-audit folding is a successor-lane recheck, not folded into this inventory delta) |
| `STATUS11-AUDIT.md` sibling | PRESENT at inventory snapshot — `CHAIN-L5=PASS-BUILD`, FD12BUILD BUILD PASS + `VERIFY_PASS=True` + pack tokens, `PASS: 0 BLOCKED: 7` carried counts unchanged by the build PASS, photo outstanding, R09FD4 L4 tokens, PIT oversize flag; `GUIDE36-AUDIT.md` r09rev fold only (no GUIDE37 FD12 fold folded there) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B (FD11 repack, not FD12), `out/Mu-a71-boot-r09rev.img` PRESENT stat 1564672 B (r09rev token, §2), `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B (inventory log stat/listdir only, no hashing this lane) — sha carried by FD12BUILD audit only |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 652, `BISECT-PROTOCOL.md` splitlines 543 at snapshot (inventory log; RELEASE11 snapshot 651 / 542) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE11 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE11; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE11 verdict (quote) | Current evidence check (RELEASE11 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE11 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (FD12BUILD host build only; STATUS11 photo outstanding) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE11 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. No patch/step/diff in the canonical script | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE11 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. `FD12BUILD-AUDIT.md` now PRESENT PASS (build log rc0, FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B at `out/Mu-a71-boot12-fd12.img` stat 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`) vs RELEASE11 ABSENT snapshot — build-evidence link satisfied for L5. Gate PASS only if RELEASE3 evidence form fully met — not fully: criterion clause `with G2 landed` unmet (tmp-copy canonical FD12, NOT a hang-fix, G2 canonical step absent), FD embedded-only with no FD12 file at the `out/SILICIUM_UEFI-windows*.fd` path, and PIT oversize gate (1564672 > 1533952, pit-parse BOOT ≥ img required). Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD (r09rev, §2), L5 PRESENT-PASS next — chain link closed, gate still blocked on the exact remaining tokens | UNCHANGED | REFINED: L5 `PRESENT-UNVERIFIED` (RELEASE11) → `PRESENT-PASS` — FD12BUILD PASS tokens quoted (FD `853c87ce…bb9dd7`, desc 89, heap count 1, img `5b82dc20…db15` 1564672 B); remaining exact tokens `G2-NOT-LANDED` (`with G2 landed` unmet, NOT a fix) + `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952 boot10 token, pit-parse BOOT ≥ img required); L4 `PRESENT-BUILD` unchanged audit-backed by `R09FD4-AUDIT.md` PASS (img `10cd638f…`, FD `36a8fc07…`, desc 87, quoted, not re-hashed); chain now `READINESS-CHAIN: PRESENT-L1-L5` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE11 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE11 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs now carry FD12 fold rows at inventory snapshot vs RELEASE11 FD12+ count 0: `TEST-GUIDE.md:645` full FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` + full img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` + 1564672 B oversize + pit gate, `BISECT-PROTOCOL.md:26` `3-FD12` row full img sha + 1564672 B + pit gate (FD sha placed in TEST-GUIDE only per fold form), splitlines 652 / 543. But `GUIDE37-AUDIT.md` ABSENT at inventory snapshot, so edited-docs + harness-pass form is not landed at the governing snapshot; stale absent-AP wording remains (`stock AP is absent` count 1 each guide). Missing artifact refined, not closed: landed GUIDE37 audit/harness-pass tokens + no stale absent-AP wording | UNCHANGED | REFINED: FD12 tokens now in living docs (TEST-GUIDE full FD+img shas, BISECT full img sha, vs RELEASE11 counts 0) with `GUIDE37-AUDIT.md` ABSENT at inventory snapshot (PRESENT at final recheck, `24 pass / 0 fail` + R27/`3-FD12` tokens §0, not folded); remaining tokens `GUIDE37-AUDIT-ABSENT-AT-SNAPSHOT` harness-pass form + stale `stock AP is absent` count 1 each | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE11 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE11 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory/context logs), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run this lane; sibling builds observed read-only
by stat/listdir only, NO hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path (`bin` listdir), GenFds presence
via expected path, `out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img
listdir. Old state quoted: RELEASE11 chain `READINESS-CHAIN: BLOCKED-L5`
with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK,
L4 PRESENT-BUILD, L5 PRESENT-UNVERIFIED. This lane's live tokens below are the
2026-12-12T01:42:53+02:00 inventory values (inventory log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path, inventory log). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True, inventory log; `bin` listdir 13 names incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected (inventory log). Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B (inventory log). Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (inventory log; 1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE11) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img listdir+stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B (inventory log), and `FD12BUILD-AUDIT.md` PRESENT PASS at inventory snapshot — BUILD PASS rc0 build log, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, embedded FD byte-equal, STOP-v2 S1/S2/S3 absent. L5 PASS rests on landed-audit tokens quoted here, not img presence alone (also `STATUS11-AUDIT.md` `CHAIN-L5=PASS-BUILD`). Token as found this lane: PRESENT-PASS — L5 FD12 build-evidence link closed by FD12BUILD PASS (`CHAIN-L5-FD12=PRESENT-PASS` as found); G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` |

Chain state: was `READINESS-CHAIN: BLOCKED-L5`, now
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label remains in the
chain; the chain state changed since RELEASE11
(`CHAIN-STATE-CHANGED: 1`). G3 verdict unchanged (RELEASE3 form
not fully met: `with G2 landed` unmet + embedded-only FD + PIT
oversize gate, §1); the G3 blocker-token refinement and the G5
doc-fold refinement are counted under `BLOCKER-REFINED: 2`, not
under gate `CHANGED`.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; RELEASE3 form still not fully met —
  `with G2 landed` unmet, FD embedded-only, PIT oversize gate
  `PIT-BOOT-OVERSIZE` / `BOOT-SIZE-NOT-FOUND`)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE11
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 2` — G3 and G5 only. G3: L5 token
  `PRESENT-UNVERIFIED` (RELEASE11) → `PRESENT-PASS`
  (`CHAIN-L5-FD12=PRESENT-PASS` as found): FD12BUILD PASS tokens
  FD `853c87ce…bb9dd7` / desc 89 / heap `0x9A917000+0x012E9000` /
  img `5b82dc20…db15` 1564672 B quoted, img stat only no hashing
  this lane; remaining exact tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`
  (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952). L4 `PRESENT-BUILD`
  token unchanged (r09rev stat 1564672 B). G5: FD12 tokens now in
  living docs (TEST-GUIDE full FD+img shas at :645, BISECT full img
  sha `3-FD12` at :26, splitlines 652/543 vs RELEASE11 651/542)
  with `GUIDE37-AUDIT.md` ABSENT at inventory snapshot (PRESENT at
  final recheck `24 pass / 0 fail`, not folded); remaining tokens
  `GUIDE37-AUDIT-ABSENT-AT-SNAPSHOT` harness-pass form + stale
  absent-AP wording. Verdicts unchanged, hence not counted under
  CHANGED.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (changed since
  RELEASE11 `BLOCKED-L5`, `CHAIN-STATE-CHANGED: 1`).
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8956628992`, margin `+1514708992` vs 7441920000 —
  snapshot only. Not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release12.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 2`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE11 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `960ecee87b7b72546361a71f92bdba2f47f404a8`, FD12BUILD PASS tokens
  quoted (FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`
  with `853c87ce` token, img sha
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  1564672 B, descriptor count 89 both methods, heap
  `0x9A917000+0x012E9000` — quoted, not re-hashed live),
  R09FD4 PASS tokens quoted (img `10cd638f…`, FD `36a8fc07…`, desc 87),
  GUIDE37 snapshot-or-absent wording (ABSENT at inventory, PRESENT at
  final recheck, not folded), STATUS11 `CHAIN-L5=PASS-BUILD` token,
  G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `BOOT-SIZE-NOT-FOUND`, the CHAIN token as found
  (`READINESS-CHAIN: PRESENT-L1-L5` plus the five L1–L5 tokens in
  §2, L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and L5
  token as found `CHAIN-L5-FD12=PRESENT-PASS`), and live rechecks
  (feeds listdir count 2 + symlink `readlink=mu_basecore-89034cbb`, HEAD
  via expected, GenFw bin PRESENT via expected path with `bin` listdir
  + stat size 335784 + exec, wrapper 43 B stat, GenFds
  PRESENT-VIA-SYMLINK via expected path stat sizes, L4 r09rev PRESENT
  in `out/` listdir + stat size 1564672 only no hash, L5 boot12-fd12
  img stat/listdir + size 1564672 asserted, FD12BUILD/GUIDE37 presence
  printed only snapshot-or-absent, guide FD12 token counts printed
  only, canonical fd12 count 0 live, tag list `v0.1.0-alpha` only
  asserted live; DF printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release12/`, flips the
  L5 token as found (`CHAIN-L5-FD12=PRESENT-PASS` →
  `=PRESENT-UNVERIFIED`, all occurrences) in the tmp copy; seeded verify
  must FAIL rc1; production audit untouched (bytes before/after);
  seed copy removed by the harness.
- Cleanup: `tmp/phase-release12/` removed, verified absent. Logs:
  `logs/phase-release12-*.log`.

Deliverables only: this audit, `scripts/test-release12.py`,
`logs/phase-release12-*.log`. No tag created, nothing pushed.
