# RELEASE13-AUDIT — v0.2.0-alpha gate-state delta since RELEASE12 (report only)

Lane RELEASE13. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release13/` (deleted at end, verified absent). Logs
`logs/phase-release13-*.log`. Harness `scripts/test-release13.py`.
Sources read: `RELEASE12-AUDIT.md` (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2` G3/G5, chain
`READINESS-CHAIN: PRESENT-L1-L5`, L1 PRESENT-SYMLINK, L2 PRESENT 335784B,
L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS on FD12BUILD
PASS (FD `853c87ce…bb9dd7`, img `5b82dc20…db15` 1564672 B, desc 89),
remaining G3 tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`
(`BOOT-SIZE-NOT-FOUND`)),
`PITGATE1-AUDIT.md` (pre-flash PIT-size gate SPEC: GO/STOP table §2,
`BOOT_bytes = parsed_int × F` arithmetic §1.1, smallest Stage-1 bisect
1517568 B, pristine 1488896 B class-A only, boot10 1533952 B proven-fit
class, 1564672 B oversize class STOP unless `BOOT_bytes ≥ 1564672`),
sibling `GUIDE38-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot, landed mid-lane before the snapshot — PITGATE1
GO/STOP decision table folded into `TEST-GUIDE.md:522-526`, harness
`18 checks` PASS per its audit, protocol copy absent; safety1 census
stale rc1 noted there for SHAFIX follow-up), sibling
`STATUS15-AUDIT.md` snapshot-or-absent (ABSENT at inventory snapshot;
`STATUS14-AUDIT.md` PRESENT at snapshot carrying PITGATE1 PRESENT
spec-only token).

Gate delta rule this lane: RELEASE12 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE12-AUDIT.md` §1 / `RELEASE3-AUDIT.md` §1, then
`CHANGED`/`UNCHANGED` on the verdict. A refined blocker under an
unchanged verdict is recorded in its own token column and counted
separately, not as a verdict change. PITGATE1 focus: the spec is
evidence-form progress on the PIT capture form (PITGATE1 landed-G2
print-pit rc0 gate + G3 unit-conversion + GO/STOP arithmetic now
documented and GUIDE38-folded), recorded below as a G3 blocker
refinement — gate PASS only on actual PIT dump evidence, and the live
dump is still the 389 B junk capture (`pit-parse` rc2
`BOOT-SIZE-NOT-FOUND`, 0 BOOT entries parsed): spec ≠ dump. The
RELEASE12 G2 gate itself (hang-fix patch landed in canonical script)
is NOT refined by PITGATE1 — PITGATE1 §2 states closing the size gate
does not close `G2-NOT-LANDED`; canonical fd12 count still 0 live.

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
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (PITGATE1 spec, GUIDE38 fold and STATUS14 are
sibling lanes' work, observed read-only here by stat/token counts only;
`pit-parse` run read-only on the existing junk dump, rc2).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release13-inventory.log`, checked
2026-12-12T01:50:55+02:00 this lane. Values are those snapshots, not
a live claim after them; HEAD and sibling state may move again
(siblings were landing mid-lane; if STATUS15 lands, this audit's §1
tokens remain the as-found inventory tokens).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (`git rev-parse HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE12-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, chain `READINESS-CHAIN: PRESENT-L1-L5`, L1–L5 PRESENT tokens, G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` |
| `PITGATE1-AUDIT.md` | PRESENT at inventory snapshot — SPEC only: `BOOT_bytes = parsed_int × F` (parser no multiplication/conversion), GO/STOP table (unknown→STOP all; `< 1564672`→STOP oversize class; `≥ 1564672`→GO*), bisect 1517568 B smallest Stage-1 candidate, pristine 1488896 B class-A only, boot10 1533952 B proven-fit class; explicit: closing size gate does not close `G2-NOT-LANDED` |
| `GUIDE38-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (landed mid-lane before snapshot, snapshot-or-absent) — PITGATE1 decision table folded into `TEST-GUIDE.md:522-526` (`BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* band lines, bisect 1517568 smallest, pristine 1488896 class-A), `scripts/test-guide38.py` rc0 `18 checks` PASS per its audit, BISECT-PROTOCOL copy absent; safety1 stale-census rc1 noted there (SHAFIX follow-up). TEST-GUIDE fold state at snapshot: fold PRESENT in living doc (657 lines vs RELEASE12 snapshot 652) |
| `STATUS15-AUDIT.md` sibling | ABSENT at inventory snapshot this lane (snapshot-or-absent; no `logs/phase-status15-*.log`); `STATUS14-AUDIT.md` PRESENT at snapshot (`PITGATE1-AUDIT.md` PRESENT at snapshot, spec only — no PIT gate passed; photo outstanding; `1517568` GATED token carried) |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (inventory log re-run) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 657 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; RELEASE12 snapshot 652 / 543) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE12 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE12; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE12 verdict (quote) | Current evidence check (RELEASE12 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE12 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (PITGATE1 spec + GUIDE38 fold + STATUS14 photo outstanding only) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE12 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. PITGATE1 spec ≠ landed patch: PITGATE1 §2 explicitly does not close `G2-NOT-LANDED`; no patch/step/diff in the canonical script, so G2 itself is NOT refined by the PITGATE1 spec | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE12 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE12 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2). PITGATE1 spec now PRESENT: `BOOT_bytes = parsed_int × F` arithmetic (parser does no multiplication/conversion, `F` stated-unit factor only), GO/STOP table per candidate (bisect 1517568 B smallest Stage-1 first, pristine 1488896 B FD2 class-A only, boot10 1533952 B proven-fit class, 1564672 B oversize class STOP unless `BOOT_bytes ≥ 1564672`), folded into `TEST-GUIDE.md:522-526` by GUIDE38. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE3 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | REFINED: `PIT-BOOT-OVERSIZE` → `PIT-BOOT-OVERSIZE-REFINED-BY-PITGATE1-SPEC` — exact arithmetic + GO/STOP thresholds now spec'd and GUIDE38-folded (1517568 / 1488896 class-A / 1533952 / 1564672 tokens); remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2, 0 BOOT entries, spec ≠ dump) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE12 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE12 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs now carry the GUIDE38 PITGATE1 fold vs RELEASE12 FD12-only fold state: `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` + STOP-all/oversize/GO* decision band (bisect 1517568 B smallest Stage-1 candidate, pristine 1488896 B class-A only, boot10 1533952 B proven-fit class), 657 lines vs RELEASE12 652; `GUIDE37-AUDIT.md` now PRESENT (RELEASE12 inventory token `GUIDE37-AUDIT-ABSENT-AT-SNAPSHOT` cleared history) and `GUIDE38-AUDIT.md` PRESENT at this snapshot with `18 checks` PASS per its audit. Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log), and GUIDE38 records safety1 stale-census rc1 pending SHAFIX refresh. Missing artifact refined, not closed: no stale absent-AP wording + census refresh | UNCHANGED | REFINED: GUIDE37 landed + GUIDE38 PITGATE1 fold in TEST-GUIDE (`BOOT_bytes` band :522-526, harness 18 PASS) vs RELEASE12 `GUIDE37-AUDIT-ABSENT-AT-SNAPSHOT` token; remaining tokens stale `stock AP is absent` count 1 each + GUIDE38 safety1 census rc1 (SHAFIX follow-up) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE12 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE12 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
specs/folds observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE12 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T01:50:55+02:00
inventory values (inventory log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE12) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; PITGATE1 spec present, spec ≠ dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE12 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE3 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1); the G3
PIT-spec refinement and the G5 GUIDE38-fold refinement are counted
under `BLOCKER-REFINED: 2`, not under gate `CHANGED`.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec refines the PIT form;
  RELEASE3 form still not fully met — `with G2 landed` unmet, FD
  embedded-only, PIT gate pending actual dump `PIT-BOOT-OVERSIZE` /
  `BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2 0 BOOT entries)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE12
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 2` — G3 and G5 only. G3: `PIT-BOOT-OVERSIZE`
  refined by PITGATE1 spec (evidence-form progress on the PIT capture
  form: `BOOT_bytes = parsed_int × F`, GO/STOP table, bisect 1517568 B
  smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B
  proven-fit, 1564672 B STOP unless `BOOT_bytes ≥ 1564672`; GUIDE38
  fold `TEST-GUIDE.md:522-526`) — but gate PASS only on actual PIT
  dump evidence, spec ≠ dump: live `tmp/phase-flash-pit.txt` 389 B
  junk, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries, so
  `BOOT_bytes` unknown → STOP all; `G2-NOT-LANDED` unchanged (PITGATE1
  does not close it; canonical fd12 count 0 live). G5: GUIDE37 landed
  (RELEASE12 `GUIDE37-AUDIT-ABSENT-AT-SNAPSHOT` cleared) + GUIDE38
  PITGATE1 fold in TEST-GUIDE (5-line delta 652→657, harness
  `18 checks` PASS per GUIDE38 audit) with `GUIDE38-AUDIT.md` PRESENT
  at this snapshot; remaining tokens stale `stock AP is absent` count
  1 each + GUIDE38 safety1 census rc1 (SHAFIX follow-up noted there).
  Verdicts unchanged, hence not counted under `CHANGED`.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE12, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (inventory log) — no
  `BOOT_bytes` derivable, no size-GO claim this lane.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8928968704`, margin `+1487048704` vs 7441920000 —
  snapshot only. Not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release13.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 2`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE12 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, PITGATE1 spec tokens
  (`BOOT_bytes = parsed_int × F`, `1517568`, `1488896`, `1533952`,
  `1564672`, GO/STOP wording, smallest-bisect + pristine-class-A
  tokens), PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump), GUIDE38 snapshot-or-absent
  wording (PRESENT at snapshot, TEST-GUIDE fold state), STATUS15
  ABSENT-at-snapshot + STATUS14 PRESENT tokens, G3 remaining tokens
  `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `PIT-BOOT-OVERSIZE-REFINED-BY-PITGATE1-SPEC` + `BOOT-SIZE-NOT-FOUND`,
  the CHAIN token as found (`READINESS-CHAIN: PRESENT-L1-L5` plus the
  five L1–L5 tokens in §2, L2 token `CHAIN-L2-GENFW-BINARY=PRESENT`
  335784B, L4 token `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672
  r09rev token, and L5 token as found `CHAIN-L5-FD12=PRESENT-PASS`),
  FD12BUILD/R09FD4 PASS tokens quoted (not re-hashed live), and live
  rechecks (feeds listdir count 2 + symlink `readlink=mu_basecore-89034cbb`,
  HEAD via expected, GenFw bin PRESENT via expected path stat size
  335784 + exec, wrapper 43 B stat, GenFds PRESENT-VIA-SYMLINK via
  expected path stat sizes, L4 r09rev PRESENT in `out/` listdir + stat
  size 1564672 only no hash, L5 boot12-fd12 img stat + size 1564672
  asserted, bisect 1517568 + pristine 1488896 img stat asserted, PIT
  dump stat 389 asserted, GUIDE38/STATUS15 presence printed only
  snapshot-or-absent, guide `BOOT_bytes` token counts printed only,
  canonical fd12 count 0 live, tag list `v0.1.0-alpha` only asserted
  live; DF printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release13/`, flips the
  chain token as found (`READINESS-CHAIN: PRESENT-L1-L5` →
  `BLOCKED-L5`, all occurrences) in the tmp copy; seeded verify must
  FAIL rc1; production audit untouched (bytes before/after); seed copy
  removed by the harness.
- Cleanup: `tmp/phase-release13/` removed, verified absent. Logs:
  `logs/phase-release13-*.log`.

Deliverables only: this audit, `scripts/test-release13.py`,
`logs/phase-release13-*.log`. No tag created, nothing pushed.
