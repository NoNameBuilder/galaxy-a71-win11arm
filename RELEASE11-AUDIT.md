# RELEASE11-AUDIT — v0.2.0-alpha gate-state delta since RELEASE10 (report only)

Lane RELEASE11. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release11/` (deleted at end, verified absent). Logs
`logs/phase-release11-*.log`. Harness `scripts/test-release11.py`.
Sources read: `RELEASE10-AUDIT.md` (BLOCKED-L5, `PASS: 0 BLOCKED: 7`,
G1–G7 UNCHANGED since RELEASE9, `BLOCKER-REFINED: 1` G3, chain
`READINESS-CHAIN: BLOCKED-L5`, L1 PRESENT-SYMLINK, L2 PRESENT 335784B,
L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD on R09FD4 PASS, L5
ABSENT-PASS pending FD12BUILD, `boot12-fd12-absent`),
`ASSETS7-AUDIT.md` (`Mu-a71-boot12-fd12.img` ABSENT at start and end
snapshots, `boot12-fd12-absent` both, harness tolerates a later
landing live set == snapshot-14 or snapshot-14+boot12-fd12, fd12build
scratch `tmp/phase-fd12build` 934130335B one-du snapshot,
`FD12BUILD-AUDIT.md` ABSENT at its start+end snapshots), sibling
`FD12BUILD-AUDIT.md` snapshot-or-absent (ABSENT at this lane's
inventory snapshot and at inventory end, PRESENT at final recheck
this lane mid-lane flip, §0/§2 — FD sha/desc/heap tokens carried
there for record; inventory-snapshot L5 token governs this delta).

Gate delta rule this lane: RELEASE10 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE10-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict.
A refined blocker under an unchanged verdict is recorded in its own
token column and counted separately, not as a verdict change. G3
expected refinement confirmed: L5 `ABSENT-PASS` in RELEASE10 is now
`PRESENT-UNVERIFIED` — `out/Mu-a71-boot12-fd12.img` PRESENT stat
1564672 B (inventory log, img stat only, no hashing this lane), but
`FD12BUILD-AUDIT.md` ABSENT snapshot, so no FD sha / descriptor /
heap / build-log tokens are carried by any FD12BUILD audit. L5 PASS
requires audit tokens; img-alone = PRESENT-UNVERIFIED state. G3 gate
PASS only if the RELEASE evidence form (build log + sha256sum of FD12
FD and packed img) is met by an `FD12BUILD` audit; it is not met (no
such audit), so G3 stays blocked with exact token
`EVIDENCE-FORM-UNPRODUCIBLE-HERE`.

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 1
READINESS-CHAIN: BLOCKED-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, GenFw production, or sweep was
created or fabricated this lane (the FD12 img landing is a sibling
lane's work, observed read-only here by stat/listdir only).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release11-inventory.log`, checked
2026-12-12T01:39:59+02:00 this lane. Values are those snapshots, not
a live claim after them; HEAD and sibling state may move again
(FD12BUILD audit may land mid-lane after this snapshot; if it lands,
this audit's §1/§2 L5 token remains the as-found inventory token).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `e0712727e63d37a92d0b02495f60bb5413ca32ac` (`git rev-parse HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE10-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE9, `BLOCKER-REFINED: 1`, chain `READINESS-CHAIN: BLOCKED-L5`, L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 ABSENT-PASS pending FD12BUILD; R09FD4 PASS tokens img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods |
| `ASSETS7-AUDIT.md` | PRESENT — boot12-fd12 absent start+end (`boot12-fd12-absent` at start snapshot and at end snapshot), landed by harness rerun tolerated (live set == snapshot-14 or snapshot-14+boot12-fd12), fd12build scratch 934130335B (`tmp/phase-fd12build` PRESENT, ONE du, ACTIVE-HEAVY), `FD12BUILD-AUDIT.md` ABSENT at its snapshots; r09rev 1564672 token there |
| `FD12BUILD-AUDIT.md` sibling | ABSENT at inventory snapshot and at inventory end this lane, PRESENT at final recheck this lane (mid-lane flip, snapshot-or-absent; `logs/phase-release11-recheck.log`) — final-recheck tokens carried for record: BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`, raw 2 / Upper 0), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B. Inventory-snapshot L5 token below remains PRESENT-UNVERIFIED (img-alone at snapshot; L5 PASS requires audit tokens — landed-audit folding is a successor-lane recheck, not folded into this inventory delta) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B (FD11 repack, not FD12), `out/Mu-a71-boot-r09rev.img` PRESENT stat 1564672 B (r09rev token, §2), `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B (inventory log stat/listdir only, no hashing this lane) — the post-ASSETS7 landing ASSETS7 harness tolerated |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE10 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE10; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE10 verdict (quote) | Current evidence check (RELEASE10 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE10 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE10 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. No patch/step/diff in the canonical script | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE10 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. `out/Mu-a71-boot12-fd12.img` now PRESENT stat 1564672 B (inventory log) vs RELEASE10 `boot12-fd12-absent`; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix. `FD12BUILD-AUDIT.md` ABSENT snapshot-or-absent, so no FD sha/desc/heap/build-log audit tokens — L5 PASS requires audit tokens, img-alone = PRESENT-UNVERIFIED. This gate PASS only if RELEASE evidence form met by FD12BUILD audit — not met, still blocked with exact token `EVIDENCE-FORM-UNPRODUCIBLE-HERE`. Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD (r09rev, §2), L5 PRESENT-UNVERIFIED next — G3 stays blocked until FD12BUILD audit PASS evidence; form still needs an FD12 canonical build execution/audit, forbidden by this lane caps (NO builds) | UNCHANGED | REFINED: L5 `ABSENT-PASS` (RELEASE10) → `PRESENT-UNVERIFIED` — boot12-fd12 img PRESENT stat 1564672 B (img-alone, no hashing this lane) with `FD12BUILD-AUDIT.md` ABSENT, no FD sha/desc/heap tokens carried; L4 `PRESENT-BUILD` unchanged audit-backed by `R09FD4-AUDIT.md` PASS (img `10cd638f…`, FD `36a8fc07…`, desc 87, quoted, not re-hashed); chain stays `BLOCKED-L5` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE10 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE10 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token, no FD12BUILD audit tokens. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE10 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE10 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run this lane; sibling builds observed read-only
by stat/listdir only, NO hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path (`bin` listdir), GenFds presence
via expected path, `out/Mu-a71-boot-r09rev.img` stat, boot12/fd12 img
listdir. Old state quoted: RELEASE10 chain `READINESS-CHAIN: BLOCKED-L5`
with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK,
L4 PRESENT-BUILD, L5 ABSENT-PASS. This lane's live tokens below are the
2026-12-12T01:39:59+02:00 inventory values (inventory log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path, inventory log). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True, inventory log; `bin` listdir 13 names incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected (inventory log). Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B (inventory log). Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (inventory log; 1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE10) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-UNVERIFIED` | Live boot12-fd12 img listdir+stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B (inventory log; ASSETS7 start+end `boot12-fd12-absent`, landed since, harness-tolerated), but `FD12BUILD-AUDIT.md` ABSENT snapshot-or-absent at inventory and at inventory end — no FD sha/desc/heap/build-log audit tokens carried. L5 PASS requires audit tokens; img-alone = PRESENT-UNVERIFIED state. Token as found this lane: PRESENT-UNVERIFIED — L5 FD12 pending FD12BUILD audit (`CHAIN-L5-FD12=PRESENT-UNVERIFIED` as found). Final-recheck flip recorded (§0): `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 tokens FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` / desc 89 / heap `DXE Heap` exact-name count 1 / img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`; inventory-snapshot token governs this delta, successor lane folds PASS only on landed-audit form recheck |

Chain state: was `READINESS-CHAIN: BLOCKED-L5`, still
`READINESS-CHAIN: BLOCKED-L5` — L1 name resolves by symlink, L2 GenFw
binary PRESENT 335784B, L3 content reachable at the expected path
through that symlink; L4 R09 retry PRESENT-BUILD (r09rev img present
stat 1564672 B, audit-backed by quoted `R09FD4-AUDIT.md` PASS tokens
img `10cd638f…` / FD `36a8fc07…` / desc 87); L5 FD12 build
PRESENT-UNVERIFIED is still the next blocker, pending FD12BUILD audit
tokens. G3 verdict unchanged (FD12 build-log/sha audit form still
missing, builds forbidden this lane); the G3 blocker-token refinement
is the single refinement since RELEASE10 — counted under
`BLOCKER-REFINED: 1`, not under gate `CHANGED`, and the chain state
itself is unchanged since RELEASE10 (`CHAIN-STATE-CHANGED: 0`).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12 build-log/sha256sum
  form needs an FD12BUILD audit with FD sha/desc/heap tokens; caps
  forbid builds this lane, L5 PRESENT-UNVERIFIED)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE10
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — G3 only: L5 token `ABSENT-PASS` (RELEASE10)
  → `PRESENT-UNVERIFIED` (`CHAIN-L5-FD12=PRESENT-UNVERIFIED` as
  found): `Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B landed
  since ASSETS7 `boot12-fd12-absent` start+end snapshots (harness
  rerun live tolerated, fd12build scratch was 934130335B in ASSETS7),
  but `FD12BUILD-AUDIT.md` ABSENT at inventory snapshot (PRESENT at
  final recheck, FD `853c87ce…bb9dd7` / desc 89 / heap 1 tokens §0,
  not folded); L5 PASS requires audit tokens,
  img-alone = PRESENT-UNVERIFIED. L4 `PRESENT-BUILD` token unchanged
  (r09rev stat 1564672 B). Verdict unchanged, hence not counted under
  CHANGED.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-UNVERIFIED`;
  chain state `READINESS-CHAIN: BLOCKED-L5` (unchanged since RELEASE10).
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 7946612736`, margin `+504692736` vs 7441920000 — snapshot
  only. Not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release11.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE10 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `e0712727e63d37a92d0b02495f60bb5413ca32ac`, R09FD4 PASS tokens quoted
  (img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`,
  FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`,
  descriptor count 87 both methods — quoted, not re-hashed live),
  ASSETS7 tokens (`boot12-fd12-absent` start+end, 934130335B fd12build
  scratch), FD12BUILD snapshot-or-absent wording, the CHAIN token as
  found (`READINESS-CHAIN: BLOCKED-L5` plus the five L1–L5 tokens in
  §2, L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and L5
  token as found `CHAIN-L5-FD12=PRESENT-UNVERIFIED`), and live rechecks
  (feeds listdir count 2 + symlink `readlink=mu_basecore-89034cbb`, HEAD
  via expected, GenFw bin PRESENT via expected path with `bin` listdir
  + stat size 335784 + exec, wrapper 43 B stat, GenFds
  PRESENT-VIA-SYMLINK via expected path stat sizes, L4 r09rev PRESENT
  in `out/` listdir + stat size 1564672 only no hash, L5 boot12-fd12
  img stat/listdir printed snapshot-or-absent — PRESENT state as found
  tolerated if FD12BUILD audit lands mid-lane, FD12BUILD presence
  printed only, tag list `v0.1.0-alpha` only asserted live; DF printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release11/`, flips the
  L5 token as found (`CHAIN-L5-FD12=PRESENT-UNVERIFIED` →
  `=PRESENT-PASS`, all occurrences) in the tmp copy; seeded verify
  must FAIL rc1; production audit untouched (bytes before/after);
  seed copy removed by the harness.
- Cleanup: `tmp/phase-release11/` removed, verified absent. Logs:
  `logs/phase-release11-*.log`.

Deliverables only: this audit, `scripts/test-release11.py`,
`logs/phase-release11-*.log`. No tag created, nothing pushed.
