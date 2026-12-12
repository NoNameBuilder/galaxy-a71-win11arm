# RELEASE17-AUDIT — v0.2.0-alpha gate-state delta since RELEASE16 (report only)

Lane RELEASE17. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release17/` (deleted at end, verified absent). Logs
`logs/phase-release17-*.log`. Harness `scripts/test-release17.py`.
Sources read: `RELEASE16-AUDIT.md` (`PASS: 0 BLOCKED: 7`, chained
`CHANGED: 0` / `UNCHANGED: 7` / `BLOCKER-REFINED: 1` quoted inline
there, `READINESS-CHAIN: PRESENT-L1-L5`, G2 canonical fd12 count 0,
G3 `PIT-BOOT-OVERSIZE` wording refined G3-only by WEBPIT1 —
`NO-EVIDENCE`, exact-device `16384` blocks, factor unstated — live PIT
dump `tmp/phase-flash-pit.txt` 389 B / 0 BOOT entries, pit-parse rc2
`BOOT-SIZE-NOT-FOUND`),
sibling `WEBPIT2-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot, landed since RELEASE16 snapshot — verdict
`FACTOR-CONFLICT`: stated primary factors 512 B and 4096 B conflict,
no pick; arithmetic `16384`×512 = `8388608` B and `16384`×4096 =
`67108864` B both clear the `1564672` B threshold size-only),
sibling `STATUS20-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot, landed since RELEASE16 snapshot — `CLAIMS: 13`,
`CHANGED: 2` HEAD+disk status claims only, `UNCHANGED: 11`; C8 flash
gate still GATED spec≠dump, C11 `PASS: 0 BLOCKED: 7` unchanged; its own
01:59:12 snapshot still had WEBPIT2 ABSENT, folded here directly),
sibling `PUSH96-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot, landed since RELEASE16 snapshot — commit
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, 16-file bundle 227544 B,
push record only, no gate effect; HEAD has since moved one bundle
commit to `166e9b1681b4465e3e829619feb18c0c58c8a820`, parent `c674b55f`).

Gate delta rule this lane: RELEASE16 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE16-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict. A
refined blocker under an unchanged verdict is recorded in its own token
column and counted separately, not as a verdict change. G3 focus this
lane: WEBPIT2 proven factor would refine `PIT-BOOT-OVERSIZE` wording
further; verdict PASS still needs on-device PIT dump (web/spec ≠ dump).
At this snapshot WEBPIT2 has landed with verdict `FACTOR-CONFLICT` —
two stated primary factors (512 B, 4096 B), both arithmetic products
clear `1564672` size-only, no pick made — so G3 wording is refined
further this lane (vs RELEASE16/WEBPIT1 `NO-EVIDENCE` no-factor
UNKNOWN) while the verdict stays unchanged and PASS is not met (no
landed device PIT dump with a stated `F`, live dump still 389 B junk
rc2; size-GO on web arithmetic ≠ flash-GO). G2 stays unchanged
(canonical fd12 count 0 live, `G2-NOT-LANDED`). G3 stays unchanged
(spec words ≠ dump evidence: the live dump is still the 389 B junk
capture, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`).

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
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (WEBPIT2/STATUS20/PUSH96 are sibling lanes' landed
work, observed read-only here by stat/token counts only; `pit-parse`
run read-only on the existing junk dump, rc2).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release17-inventory.log`, checked
2026-12-12T02:01:29+02:00 this lane. Values are those snapshots, not a
live claim after them; HEAD and sibling state may move again (siblings
were landing mid-lane; WEBPIT2/STATUS20 were ABSENT at this lane's first
probe 02:00:05 and PRESENT at the 02:01:29 snapshot — recorded
PRESENT-at-snapshot below; a landing after 02:01:29 is a successor-lane
recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `166e9b1681b4465e3e829619feb18c0c58c8a820` (`git rev-parse HEAD` + `log -1`, inventory log; bundle commit parent `c674b55fb20da3011b0b362d5526584d2ff22cdb` = PUSH96 commit, grandparent `05e684c9c88101872cb9221e7a3dfe5c769779d7` = RELEASE16 snapshot HEAD); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE16-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (inline quote there), chain `READINESS-CHAIN: PRESENT-L1-L5`, G2 fd12 count 0, G3 `PIT-BOOT-OVERSIZE` wording refined by WEBPIT1 (`NO-EVIDENCE`, `16384` blocks, factor unstated), PIT dump 389 B / 0 BOOT rc2 |
| `WEBPIT2-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; ABSENT at lane's first probe, landed before the snapshot; landed since RELEASE16 snapshot) — verdict `FACTOR-CONFLICT`: primary sources disagree on bytes-per-block for the printed Block Count field (512 B vs 4096 B), both presented with no pick; arithmetic on WEBPIT1 `16384` blocks: ×512 = `8388608` B, ×4096 = `67108864` B, both ≥ `1564672` size-only GO (margins 6823936 / 65544192 at that threshold), every listed threshold clears under both. Size-GO is not flash-GO: flash gate stays STOP until same-session on-device print-pit. Effect stated for the record: WEBPIT2 proven candidate factors refine `PIT-BOOT-OVERSIZE` wording further (web/spec ≠ dump; PASS still needs on-device PIT dump + photo gates G1/G4) — counted as the single `BLOCKER-REFINED: 1` G3-only token, not a verdict change |
| `STATUS20-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; ABSENT at lane's first probe, landed before the snapshot) — `CLAIMS: 13`, `CHANGED: 2` (C1 HEAD + C7 disk status claims only), `UNCHANGED: 11`; C8 flash gate still GATED spec≠dump (`tmp/phase-flash-pit.txt` 389 B, 0 `Entry #` blocks); C11 `PASS: 0 BLOCKED: 7` unchanged; C13 chain `READINESS-CHAIN: PASS-L5` / release form `READINESS-CHAIN: PRESENT-L1-L5` unchanged. Its own snapshot had WEBPIT2 ABSENT — WEBPIT2 is folded here directly, not via STATUS20 |
| `PUSH96-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; landed since RELEASE16 snapshot where HEAD was still `05e684c9`) — commit `c674b55fb20da3011b0b362d5526584d2ff22cdb` `work: release14 gates unchanged, health26 clean, push95 record`, 16-file bundle 227544 B / 3812 insertions, pushed `05e684c..c674b55 main -> main` rc0; snapshot HEAD is its one-commit successor `166e9b1681b4465e3e829619feb18c0c58c8a820`. Push record only: bundle folds no guide edit and no gate PASS — counted as no gate effect (`PUSH96-PRESENT-NO-GATE-EFFECT`) |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (inventory log re-run) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 657 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; RELEASE16 snapshot 657 / 543) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE16 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE16; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE16 verdict (quote) | Current evidence check (RELEASE16 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE16 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS20 C4 photo outstanding carried; WEBPIT2/PUSH96 landed fold no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE16 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. TEST-GUIDE wording ≠ landed patch: no patch/step/diff in the canonical script, so G2 itself is NOT refined by any spec fold (spec words ≠ dump/patch evidence) | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE16 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE16 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2); WEBPIT2/STATUS20/PUSH96 landed since RELEASE16 snapshot fold no gate PASS (WEBPIT2 `FACTOR-CONFLICT` spec/web, STATUS20 status snapshot, PUSH96 push record); STATUS20 C8/C11/C13 confirm GATED spec≠dump + `PASS: 0 BLOCKED: 7` + chain unchanged (STATUS20's own snapshot had WEBPIT2 ABSENT — WEBPIT2 folded here directly). GUIDE38 fold live at `TEST-GUIDE.md:522-526`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`), `≥ 1564672` → size-GO only (GO*) (bisect 1517568 B smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B proven-fit) — wording only, no new dump. WEBPIT2 focus: `WEBPIT2-AUDIT.md` PRESENT landed this lane — verdict `FACTOR-CONFLICT`, primary factors 512 B vs 4096 B for the printed Block Count field, no pick made, arithmetic `16384`×512 = `8388608` B (margin 6823936) and `16384`×4096 = `67108864` B (margin 65544192), both ≥ `1564672` size-only GO, every listed threshold clears under both candidate factors. WEBPIT2 proven candidate factors refine `PIT-BOOT-OVERSIZE` wording further (spec/web ≠ landed dump; PASS needs device PIT dump + photo gates G1/G4): vs RELEASE16 (WEBPIT1 `NO-EVIDENCE`, no stated factor, `≥1564672` / `<1564672` not provable) the blocker wording now names two stated candidate factors whose products both clear the threshold size-only, with the conflict unresolved and no pick — refined wording, unchanged verdict. Size-GO here is not flash-GO. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE16 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | `PIT-BOOT-OVERSIZE` wording refined G3-only (WEBPIT2 landed since RELEASE16 snapshot: `FACTOR-CONFLICT`, `16384`×512=`8388608` B and `16384`×4096=`67108864` B both ≥1564672 size-only, no pick; spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4); remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2, 0 BOOT entries, spec ≠ dump) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE16 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS20 C4 photo outstanding carried; WEBPIT2/PUSH96 landed fold no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE16 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs unchanged since RELEASE16 snapshot: `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` + STOP-all/oversize/GO* decision band, 657 lines; `GUIDE38-AUDIT.md` PRESENT. RELEASE14's G5 refinement (safety1 census rc1 cleared, HEALTH25 PASS rc0 `43 checks`, SHAFIX45 census 202) was already counted in RELEASE14 and is not re-counted here; PUSH96/HEAD bundle folds no guide edit closing the stale wording; no new G5 artifact since RELEASE16. Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log) | UNCHANGED | none new (RELEASE14 G5 safety1 refinement already counted there; remaining token stale `stock AP is absent` count 1 each guide) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE16 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read (STATUS20 is a 13-claim status snapshot, not the full harnsweep gate form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE16 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
specs/folds observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE16 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:01:29+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE16) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; WEBPIT2 landed `FACTOR-CONFLICT`, spec/web ≠ landed dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE16 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE16 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
one blocker newly refined this lane, hence `BLOCKER-REFINED: 1`
G3-only under unchanged verdicts. G3's PIT-spec refinement was
counted in RELEASE13, WEBPIT1 source existence in RELEASE16, and
G5's safety1 refinement in RELEASE14; none is re-counted here.
WEBPIT2 effect this lane: wording refined further — `WEBPIT2-AUDIT.md`
PRESENT landed folds `FACTOR-CONFLICT` with both candidate products
`8388608` B (×512) and `67108864` B (×4096) ≥ `1564672` size-only and
no pick made, so `PIT-BOOT-OVERSIZE` wording now names two stated
candidate factors clearing the threshold size-only instead of
WEBPIT1's no-factor UNKNOWN; even so gate PASS still needs landed
device PIT dump evidence with a stated `F` plus photo gates G1/G4
(web/spec ≠ dump, on-device PIT dump required; size-GO ≠ flash-GO).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38 TEST-GUIDE
  wording + WEBPIT1 landed `NO-EVIDENCE` + WEBPIT2 landed
  `FACTOR-CONFLICT` refine the PIT form; RELEASE16 form still not
  fully met — `with G2 landed` unmet, FD embedded-only, PIT gate
  pending actual dump `PIT-BOOT-OVERSIZE` / `BOOT-SIZE-NOT-FOUND`,
  live dump 389 B junk rc2 0 BOOT entries; WEBPIT2 candidate factors
  refine wording only, both size-only clear, conflict unresolved no
  pick, spec/web ≠ landed dump, PASS needs on-device PIT dump +
  photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE16
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — one blocker newly refined since RELEASE16,
  G3-only. G3: refined wording further (WEBPIT2 landed since
  RELEASE16 snapshot: verdict `FACTOR-CONFLICT`, stated 512 B and
  4096 B primary factors conflict with no pick, arithmetic
  `16384`×512 = `8388608` B and `16384`×4096 = `67108864` B both
  ≥ `1564672` size-only GO, every listed threshold clears under
  both; vs WEBPIT1 `NO-EVIDENCE` no stated factor / not provable in
  RELEASE16). A WEBPIT2 proven factor would refine
  `PIT-BOOT-OVERSIZE` wording further — it did, to the conflict
  form above; verdict PASS still needs on-device PIT dump with
  stated `F` + photo gates G1/G4 (web/spec ≠ dump, size-GO ≠
  flash-GO; live dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND` 0 BOOT
  entries, `BOOT_bytes` unknown → STOP all). G5: not newly refined
  (safety1 census rc1 cleared was counted in RELEASE14 — HEALTH25
  PASS rc0 `43 checks`, SHAFIX45 census 202; remaining token stale
  `stock AP is absent` count 1 each guide). G2: not refined
  (canonical fd12 count 0 live, `G2-NOT-LANDED` unchanged). PUSH96
  landed folds no gate effect (16-file push record, its commit is
  snapshot HEAD's parent). STATUS20 `CHANGED: 2` are its C1 HEAD +
  C7 disk status claims, not release gates (its C11 carries
  `PASS: 0 BLOCKED: 7` unchanged), so it folds no gate `CHANGED`.
  Verdicts unchanged, hence the refinement is not counted under
  `CHANGED`.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE16, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (inventory log) — no
  `BOOT_bytes` derivable, no size-GO claim for the device this lane.
  WEBPIT2 `16384` blocks ×512 / ×4096 arithmetic (`8388608` /
  `67108864` B) is web-PIT size-only with unresolved conflict, not a
  device `BOOT_bytes` derivation.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8906743808`, margin `+1464823808` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release17.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE16 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `166e9b1681b4465e3e829619feb18c0c58c8a820`,
  GUIDE38 gate-table token live (`TEST-GUIDE.md:522-526`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump), WEBPIT2 snapshot-or-absent
  wording (PRESENT at snapshot, `FACTOR-CONFLICT`, `16384` token,
  both products `8388608` / `67108864` size-only GO, no pick,
  wording-refine + on-device-dump-for-PASS rule, web/spec ≠ dump),
  STATUS20 snapshot-or-absent wording (PRESENT at snapshot,
  `CLAIMS: 13`, C8/C11/C13 tokens), PUSH96 snapshot-or-absent wording
  (PRESENT at snapshot, commit `c674b55f…`, 16-file push record, no
  gate effect),
  G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `BOOT-SIZE-NOT-FOUND`, the CHAIN token as found
  (`READINESS-CHAIN: PRESENT-L1-L5` plus the five L1–L5 tokens in §2,
  L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and
  L5 token as found `CHAIN-L5-FD12=PRESENT-PASS`), FD12BUILD/R09FD4
  PASS tokens quoted (not re-hashed live), and live rechecks (feeds
  listdir count 2 + symlink `readlink=mu_basecore-89034cbb`, HEAD via
  expected, GenFw bin PRESENT via expected path stat size 335784 +
  exec, wrapper 43 B stat, GenFds PRESENT-VIA-SYMLINK via expected
  path stat sizes, L4 r09rev PRESENT in `out/` listdir + stat size
  1564672 only no hash, L5 boot12-fd12 img stat + size 1564672
  asserted, bisect 1517568 + pristine 1488896 img stat asserted, PIT
  dump stat 389 asserted, TEST-GUIDE 522 gate-table token asserted
  live, WEBPIT2/STATUS20/PUSH96 presence printed only
  snapshot-or-absent, canonical fd12 count 0 live, tag list
  `v0.1.0-alpha` only asserted live; DF and HEAD printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release17/`, flips the
  chain token as found (`READINESS-CHAIN: PRESENT-L1-L5` →
  `READINESS-CHAIN: BLOCKED-L5`, all occurrences) in the tmp copy;
  seeded verify must FAIL rc1; production audit untouched (bytes
  before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release17/` removed, verified absent. Logs:
  `logs/phase-release17-*.log`.

Deliverables only: this audit, `scripts/test-release17.py`,
`logs/phase-release17-*.log`. No tag created, nothing pushed.
