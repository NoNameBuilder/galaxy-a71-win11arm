# HANGSYNTH29-AUDIT — hang ruled-out registry v29 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth29/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth29-*.log`.
Base: `acpi/HANGSYNTH28-AUDIT.md` PRESENT (33669 B at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D28-01 SHAFIX49 FIXED —
`scripts/test-hangsynth25.py` LIVE-GUARD pin GUIDE41 L40 verbatim →
GUIDE42 L40 verbatim, 4 insertions / 4 deletions, post-fix PASS rc0,
post-cleanup PASS rc0, file 17860 B sha256
`fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`),
29 rows DEAD 27 LIVE 2, DEVICE-GATE BOOT `67108864` B sourced size-GO
thresholds all size-GO flash STOP pending same-session device
print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged by SHAFIX49/RELEASE24/HEALTH46 then.
This file is a delta vs v28, not a full registry reprint: no v28 verdict
flips on boot-cause; counts carried unchanged.
v29 delta facts: DEVSESS2 LANDED — `SPEC-CURRENT`: 0 stale DEVSESS1
core tokens at current HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (parent
`d70cea05a5043b663fe39578218da6fc434b43ac`); spec-currency words only,
flash STOP unchanged; RELEASE25 PRESENT at snapshot (counts carried
§0, no delta row, no gate flip — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`);
STATUS33 ABSENT at snapshot (carried §0, no delta row); GUIDE42 L40
census carried unchanged (BL/AP file-present, CP/CSC file-ABSENT,
`CP/CSC user-supply-needed`, 2/4 slots); boot-cause effect NONE on
every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V29: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:37:06+02:00 this lane (probe log §7,
`logs/phase-hangsynth29-probe.log`). `DEVSESS2-AUDIT.md` is PRESENT at
snapshot with its tmp scratch ABSENT = lane cleaned at freeze (it
landed mid-lane, between first probe and this snapshot);
`RELEASE25-AUDIT.md` is PRESENT at snapshot with its tmp scratch still
PRESENT in-flight at probe (sibling lane not yet cleaned at freeze);
`STATUS33-AUDIT.md` is ABSENT at snapshot (audit ABSENT, script ABSENT,
tmp PRESENT in-flight, folds nothing). All are carried §0 except
DEVSESS2 folded as delta row D29-01; RELEASE25/STATUS33 add no delta
row and flip no gate. A sibling landing/cleanup/edit after the snapshot
is a successor-lane recheck, not folded here. Sibling audits live at
project root (not `acpi/`), except HANGSYNTH28 itself. Live checks
bounded forms only: `lexists`/names + named stat sizes + named-token
reads, no img hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH28-AUDIT.md` | PRESENT (33669 B) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D28-01 SHAFIX49-FIXED-HANGSYNTH25-LIVE-GUARD-GUIDE42-L40 (`scripts/test-hangsynth25.py` 17860 B sha256 `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`, `STOCK-READY.md:40 GUIDE42 L40 verbatim live`), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `DEVSESS2-AUDIT.md` (sibling, root) | PRESENT (14871 B) at snapshot (`scripts/test-devsess2.py` PRESENT 4050 B, `logs/phase-devsess2-*` count 4, `tmp/phase-devsess2` ABSENT = lane cleaned, snapshot-or-absent): LANDED, folded §1 D29-01 — verdict `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD `b6042383062a6455b8b85cbc05b0f2b918824f1a` (parent `d70cea05a5043b663fe39578218da6fc434b43ac`, the STATUS31 snapshot HEAD); `git diff --name-only d70cea05 HEAD -- <all DEVSESS1 sources>` empty per DEVSESS2; since DEVSESS1 landed (`a44c0df1`) only `STOCK-READY.md` changed (1 line, GUIDE42 L40 fold) and DEVSESS1 is silent on stock/CP/CSC, so that fold stales no DEVSESS1 token; stale tokens quoted if any: none — "No `STALE` verbatim token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`." Two DEVSESS1-only operator glosses over live composite sources are not drift: `adb absent expected` (row 6) and `F = 4096` (row 16), plus row 30 standalone `(A1)` §5 label absence pre-existing class vocabulary, not a HEAD-drift stale token; execution stays gated (spec-ready ≠ executed): photo outstanding, PIT dump absent, CP/CSC files missing |
| `RELEASE25-AUDIT.md` (sibling, root) | PRESENT (32907 B) at snapshot (`scripts/test-release25.py` PRESENT at snapshot, size volatile in-flight, `logs/phase-release25-*` count 2, `tmp/phase-release25` PRESENT in-flight at probe, snapshot-or-absent): carried here, no delta row — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (new refinement there: G5 hangsynth25 sub-blocker cleared via SHAFIX49/HEALTH46, verdict unchanged), header `READINESS-CHAIN: PRESENT-L1-L5` / `CHAIN-STATE-CHANGED: 0`, no gate verdict flip; DEVSESS2 was ABSENT at RELEASE25 inventory snapshot — successor state DEVSESS2 LANDED `SPEC-CURRENT` is folded §1 D29-01 here, not in RELEASE25; RELEASE25 carries the same `67108864` sourced size-GO STOP pending dump verdict |
| `STATUS33-AUDIT.md` (sibling, root) | ABSENT at snapshot (audit ABSENT, `scripts/test-status33.py` ABSENT, `logs/phase-status33-*` count 1, `tmp/phase-status33` PRESENT in-flight at probe, snapshot-or-absent): carried here, no delta row — folds nothing this lane (no STATUS33 claims landed to restate; successor recheck if it lands after the snapshot) |
| `GUIDE42-AUDIT.md` (sibling, root) + `STOCK-READY.md:40` (root) | PRESENT (4313 B; `STOCK-READY.md` 42 lines) at snapshot (`scripts/test-guide42.py` PRESENT, `tmp/phase-guide42` ABSENT = lane cleaned): carried census/guide unchanged from v28 D28-01 — L40 verbatim `On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load.` inside the GUIDE42 L40 sentence (`SLOT-ORDER-PROVEN` map, `HOME_CSC`, `CSC erases the phone, HOME_CSC keeps your data`, `No temporal slot order asserted.`, 42/42 cap); ≤BOOT gates verbatim L10 `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` (flash L11) + L37 `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` (flash L38); rollback readiness restated carried: BL/AP slots file-present, CP/CSC slots file-ABSENT and user-supply-needed (`CP/CSC user-supply-needed`) — a 4-slot load still needs same-package CP+CSC files; DEVSESS2 row 36 confirms this GUIDE42 L40 fold stales no DEVSESS1 token (DEVSESS1 silent on stock) |

## 1. Delta table vs v28

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v28; the v29 delta row adds no v28 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS2 effect is a
spec-currency re-validation only (D29-01); residuals/tree NO-CHANGE on
every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D29-01 | DEVSESS2 landed (DEVSESS1 §§0-6 sequence re-validated at current HEAD, spec-currency verdict only) | — (v28 snapshot: DEVSESS2-AUDIT.md ABSENT in sibling snapshots, DEVSESS1 spec not yet re-validated at current HEAD, no SPEC-CURRENT verdict token landed) | DEVSESS2-SPEC-CURRENT-NO-STALE-TOKENS | `DEVSESS2-AUDIT.md` PRESENT (14871 B at snapshot, `scripts/test-devsess2.py` PRESENT 4050 B, `logs/phase-devsess2-*` count 4, `tmp/phase-devsess2` ABSENT = lane cleaned, snapshot-or-absent): Verdict `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD `b6042383062a6455b8b85cbc05b0f2b918824f1a` (parent `d70cea05a5043b663fe39578218da6fc434b43ac`); stale tokens quoted if any: none — "Stale count: 0 core tokens." / "No `STALE` verbatim token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`."; non-drift glosses quoted not stale: `adb absent expected` (row 6 MATCH gloss), `F = 4096` (row 16 MATCH, operator statement of `APPLICABLE-4096` factor), row 30 standalone `(A1)` absence MATCH (composite); since DEVSESS1 landed only `STOCK-READY.md` changed (GUIDE42 L40 fold, `On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4`, `HOME_CSC`, `SLOT-ORDER-PROVEN`, `CP/CSC user-supply-needed`), DEVSESS1 silent on stock/CP/CSC so no DEVSESS1 token staled; spec-currency words only — DEVSESS2 §§ re-validate parser `parsed_int` only, `BOOT_bytes = parsed_int × F`, `F = 4096` `APPLICABLE-4096`, web `67108864` clears / rejected `8388608` clears, bisect first `1517568`, Measured dump governs, flash STOP pending same-session print-pit+photo unchanged, spec-ready ≠ executed (photo outstanding, PIT dump absent, CP/CSC missing); boot-cause NONE; harness effect: DEVSESS2 harness PASS tokens carried (its §Harness seed flip `67108864`→`67108865` FAIL rc1 expected), no v29 harness edited by this row; device-gate effect: none — spec-currency words only, §3 blockers/thresholds unchanged, flash STOP unchanged; device effect: none |

Notes: v28 carried DEVSESS1 §§0-6 as the governing next-device-test
spec (folded D26-02, carried D27/D28) with no re-validation at then-
current HEAD. v29 folds the DEVSESS2 landing that re-validates every
DEVSESS1 §§0-6 token against live sources at HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` and finds 0 stale —
spec-currency only, no executed dump/photo, no gate movement.
RELEASE25 is PRESENT at snapshot with RELEASE24 gate counts unchanged
(`PASS: 0 BLOCKED: 7`, `CHANGED: 0`), carried §0 and adds no delta row;
STATUS33 is ABSENT at snapshot, carried §0 and adds no delta row.
RELEASE25 recorded DEVSESS2 ABSENT at its inventory snapshot — the
LANDED `SPEC-CURRENT` audit is folded here as D29-01, a successor-lane
recheck for that lane.

A sibling landing after the snapshot is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by DEVSESS2 /
RELEASE25 / STATUS33(ABSENT), none adds or removes an obsolete
harness) — health sweeps must expect FAIL-by-design for these 4
(OBSOLETE-BY-DESIGN, FAIL-by-design, no edit, rc1 by design):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py`.

| harness | disposition |
|---|---|
| `scripts/test-guide36.py` | FIXED — `outcome-o1-decision26` → `outcome-o1-decision27` (`DECISION-ROWS: 27`, GUIDE37 landed R27), PASS rc0 |
| `scripts/test-guide34.py` | FIXED — `bisect-present-preserved` + `outcome-r26-present-preserved`, PASS rc0 |
| `scripts/test-photoform4.py` | FIXED — TOKENS → `present 1564672 B sha256 \`10cd638f…99dd0d\`` + `(87 desc, Heap 2/1, WLAN present)`, PASS rc0 |
| `scripts/test-guide35.py` | OBSOLETE-BY-DESIGN — SNAPSHOT pre-fold-in spec (`live docs still pending-build`), superseded by `test-guide36.py`, no edit, FAIL rc1 by design |
| `scripts/test-outcome4.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS EDIT pending-build (R09FD3 STOP NEGATIVE snapshot), no edit, FAIL rc1 by design |
| `scripts/test-specx2.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS vs ASSETS3 live catalog (r09rev/boot12-fd12 ABSENT then), no edit, FAIL rc1 by design |
| `scripts/test-guide33.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS (`TOTAL-OCC: 50 / TOTAL-LINES: 43` census pin, live 53/45), no edit, FAIL rc1 by design |

Notes: Obsolete-4 set restated verbatim for v29 health sweeps (carried
from v28 §1a, no change — DEVSESS2/RELEASE25/STATUS33 add no obsolete
and remove none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX49 disposition (v28 D28-01) remains FIXED evidence, not an
addition: `scripts/test-hangsynth25.py` FIXED live-guard (GUIDE41 L40
pin → GUIDE42 L40 pin, PASS rc0 in HEALTH46) — that file is not in the
obsolete-4 set, and is not added to the TRIAGE2 fixed-3 set above.
DEVSESS2 row (D29-01) is a §3 gate/spec-currency fact only: §3 blockers
unchanged.

Obsolete set updated exact list (v29): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no DEVSESS2/RELEASE25/STATUS33 file
in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v28 (`READINESS-CHAIN: PASS-L5`, v28 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. RELEASE25
wording `READINESS-CHAIN: PRESENT-L1-L5` / `CHAIN-STATE-CHANGED: 0` is
the release-gate chain token, not a PASS-L5 flip (§0); DEVSESS2
`SPEC-CURRENT` fix (D29-01) folds no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v28), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D29 row is a spec-currency fact).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v28 + committed GUIDE40 fold;
this lane flashes nothing. PASS-L5 (§2) is build readiness only, asset
only, not a fix, no device evidence. Device-gate blockers (both open,
tokens): PIT dump absent on host (`no PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion, `PITGATE1-AUDIT.md` §1.1); GO iff
`BOOT_bytes ≥ img_size`; `F` unstated/unclear → STOP — do not flash on
an unstated conversion. Exit-2 fallback: `BOOT-SIZE-NOT-FOUND` exit 2,
`Exit: 0 found, 2 not found`; eyeball alone does not unlock a flash —
GO needs fresh same-session capture, print-pit rc 0, pit-parse rc 0,
stated `F` next to `parsed_int`.

DEVICE-GATE restated: BOOT `67108864` size-GO all, flash STOP pending
device dump+photo (same-session device print-pit+photo). Thresholds
carried unchanged (one line each):
pristine `BOOT_bytes ≥ 1488896`; bisect `BOOT_bytes ≥ 1517568`
(smallest first-flash candidate, Stage 1); boot10-context
`BOOT_bytes ≥ 1533952`; seclog `BOOT_bytes ≥ 1542144`; 1564672-group
(boot12-fd12/r08rev/r11rev/r09rev) `BOOT_bytes ≥ 1564672` else STOP
(`PIT-BOOT-OVERSIZE`). Order is protocol order, not pure size order.
1564672 B candidates are oversize vs the 1533952 boot10 token by
+30720 B, fit UNKNOWN until same-session pit-parse. Sourced BOOT size
`67108864` B clears every threshold (also rejected 512 B candidate
`8388608` B would clear, noted rejected not applicable) — thresholds
all size-GO, size-GO only, not flash-GO.

GUIDE40@HEAD effect on this gate (carried from v28 §3):
`TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864
(16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512)
noted as rejected, not applicable." / "Flash gate STOP pending
same-session device print-pit: `heimdall print-pit >
tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump." No new thresholds; gate rule unchanged. RELEASE25 carries the same `67108864` sourced size-GO STOP pending dump verdict (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`). Boot-cause NONE; thresholds all size-GO. Flash
STOP pending same-session device print-pit+photo regardless — even a
sourced factor applied to a web PIT (firmware meta, no Samsung
provenance hash) is not a device dump, size-GO only, not flash-GO,
web ≠ on-device dump; GO needs fresh same-session
`heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + pit-parse rc0 +
stated `F`, and if any raw field differs from the web S1 entry the
arithmetic is void. §3 thresholds and blockers unchanged.

GUIDE42 / STOCKZIP1 / DEVSESS1 / DEVSESS2 effect on this gate (carried
D27-01 + D26-02 + D29-01, stock-restore path + sequence-spec words
only): GUIDE42 LANDED folding the STOCKZIP1 census into
`STOCK-READY.md` L40 (`SLOT-ORDER-PROVEN` map, slot readiness 2/4), so
rollback slot readiness is BL/AP file-present + CP/CSC-or-HOME_CSC
map-proven-but-files-ABSENT — `CP/CSC user-supply-needed`: a 4-slot
load still lacks CP/CSC files for the exact `A715FXXSBDXB1` package;
carried docs token `CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4` stands. Heimdall has no AP slot and no
evidenced direct `.lz4` AP route ("You can't send the compressed file to the device" single-line maintainer quote), assignment is not
temporal order, strong-exact-secondary is not Samsung primary.
DEVSESS1 specs the session that could close the gate (carried D26-02
one-line sequence: bisect first, Measured dump governs, `F = 4096`
`APPLICABLE-4096` next to `parsed_int`) but runs nothing: spec ≠
measured dump ≠ flash GO, web `67108864` is never a flash input.
DEVSESS2 (D29-01) re-validates that spec at current HEAD: verdict
`SPEC-CURRENT`, 0 stale DEVSESS1 core tokens, stale tokens quoted if
any: none ("No `STALE` verbatim token to list; verdict is
`SPEC-CURRENT`, not `SPEC-STALE`."); its `adb absent expected` and
`F = 4096` literals are operator glosses over live composite sources,
not drift. Spec-currency words only — it supplies no dump/photo
evidence. Flash STOP pending same-session device print-pit+photo is
unchanged by D29-01; no restore/flash step is instructed here.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D29-01.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v29 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V29: 4 — order CONFIRMED same as v28 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v29
delta row is a spec-currency fact with boot-cause NONE and device
effect none; it supplies no device/photo evidence, so no residual
promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v29 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v29 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: spec-currency re-validation (D29-01) proves spec/live-doc agreement only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v29 row adds margin evidence, no rank change without photo.

## 5. Decision tree v29 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v28 §5 / v27 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH28-AUDIT.md` §5 (= v27 §5):

| Leaf | Path / last-line | Next action (leaf) |
|---|---|---|
| DT-01 | FD2=C frozen predecessor: `CoreInitializeMemoryServices:` only / partial glyph, no ASSERT | `FD2S-SECL` spec: seclog restore + sec_log readout bypasses FB writer; proceeds past GCD lines ⇒ §2(ii) confirmed, still frozen ⇒ not R01-internal |
| DT-02 | FD2=C exact Appendix-A ASSERT line (any DEAD-registry text verbatim) | `READBACK-SPEC` only; file line verbatim, no patch spec until readback/live discriminator resolves §2(i)/(iii) |
| DT-03 | FD2=C `Loading driver <GUID>` / `…at … <name>.efi` last | Named-driver lane spec (GUID→driver first); `FD12-NODWC3` only if last line names Xhci GUIDs |
| DT-04 | FD2=C SEC text: `Failed to Locate "DXE Heap"…` / `Failed to Configure MMU!` / `Failed to Decompress FV!` / `Failed to Load DXE Core!` / `[Sec] Hob.c` / `[Sec] MemoryInitPei.c(50)` / `[Sec] FwVol.c` | SEC-lane spec per exact text (lookup/MMU/FV/HOB-cap branches); no DxeCore or memmap patch justified |
| DT-05 | FD2=C `[EnvDxe]` text (Appendix F) | EnvDxe-lane spec owns; no memmap patch (RO2-21) |
| DT-06 | FD2=C exception dump (Appendix G) or no text after SEC banner | Exception lane: transcribe PC/ESR/FAR verbatim, no Length patch; no-text subcase ⇒ silent-window lane, `FD2S-SECL` only with sec_log plan attached |
| DT-07 | FD2=A → pristine A1 (passes, MemoryBaseAddress present) | `FD2S-SECL` spec first (R01/seclog-drop discriminator, ROWSTRIAGE outcome-A order); pristine base/build exonerated |
| DT-08 | FD2=A → pristine A2 (same hang text verbatim) | Outside-stack lane: pristine-base/build spec + `READBACK-SPEC`; photo text is prime evidence; no FD2/memmap/seclog patch justified |
| DT-09 | FD2=A → pristine different text | Appendix-A map: route to DT-01..DT-06 leaf by exact last line; do not force into A1/A2 |
| DT-10 | FD2=B → boot11 D (same Length text, same location as FD10) | Memmap-revert variant sequence (specs): `FD12-MM-R09R18` → `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18` → `FD12-MM-FULLREV`; backups `FD12-MM-R12OFF`, `FD12-MM-R14OFF`; `FD12-MP-FLOOR` only if last line is verbatim `:529` |
| DT-11 | FD2=B → boot11 D-later, last line names XhciDxe/XhciPciEmulation dispatch | `FD12-NODWC3` revert spec (drop Xhci pair from DXE.inc/APRIORI.inc); merged8 ACPI still later, not suspect here |
| DT-12 | FD2=B → boot11 D-later, other `Loading driver` last | Named-driver lane spec for that driver; no memmap/DWC3 patch without the name |
| DT-13 | FD2=B → boot11 D-different (different pre-DxeCore text/no text) | Appendix-A map: treat as C, route to DT-01..DT-06 by exact last line; do not call it D |
| DT-14 | FD2=B → boot11 passes DxeCore and DWC3 dispatch (no D hang) | boot12 = FD11-stack pack spec as-is (no FD12 patch); next-stage photo protocol, post-DxeCore/merged8 lane owns any later hang |

Tree-leaf count statement: TREE-LEAVES: 14 (DT-01..DT-14 above, count 14,
14 leaves unchanged). D29 row stocks no new asset and rewords no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2-revalidated, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02, carried), re-validated `SPEC-CURRENT` by DEVSESS2 at HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (D29-01), per
`BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md`:

1. **Preconditions + Download mode (§0).** SM-A715F only, battery ≥50%,
   USB data cable (not charge-only), bootloader already unlocked; if old
   FD10 assert screen still shows, Stage 0 photo first, no power-cycle.
   Phone off → hold Volume Down + Power → blue SM-A715F Download Mode
   screen (alt from recovery only: `adb reboot download`); any other
   screen → STOP. User plugs USB, tells agent "ready". Tool sanity:
   `adb --version` + `heimdall version` must answer (`adb absent expected` gloss, DEVSESS2 row 6 MATCH gloss: absent adb listing in Download Mode is neither GO nor STOP).
   Sha verify: `sha256sum out/Mu-a71-boot-bisect.img` =
   `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
   (1517568 B) else STOP.
2. **detect + print-pit (same session, before any flash).**
   `heimdall detect` positive only, else STOP; then fresh
   `heimdall print-pit > tmp/phase-flash-pit.txt` (§1, `TEST-GUIDE.md:530`);
   require rc 0, non-empty file with `--- Entry #` lines — else stop,
   report exact output, do not flash, never reuse an old pit file.
3. **pit-parse gate (§2).** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`; parser rc0 prints `parsed_int` (rc2 =
   `BOOT-SIZE-NOT-FOUND` exit 2 → STOP, §6). State `F = 4096`
   (`APPLICABLE-4096`, Device Type 8 UFS) + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, compare per §3 threshold
   (`≥ 1488896` pristine / `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` 1564672-group) else STOP.
   Measured dump governs: web BOOT `67108864` B (`16384×4096`) is
   expected arithmetic only, never a flash input; rejected 512 B
   candidate 8388608 B also size-GO, noted rejected. Gate still STOP
   pending same-session device print-pit+photo, web ≠ on-device dump.
4. **Flash candidate order (§4, one flash at a time, stop + report
   between stages; protocol order, not pure size — §3).** Stage 1
   bisect first: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
   require rc 0 / `BOOT upload successful`, no blind retry, no reboot command
   (phone reboots itself). Outcome A → pristine, then seclog
   (A1 only); outcome B → boot11 → memmaprev → B1 sequence
   `R08→R11→R09`; FD12 canonical is a separate Stage-3 late candidate,
   not immediate next flash. Each downstream step = fresh session
   §§0-3. Disk reclaim (§3 token) is coordinator-approved words only.
   Stock-restore/rollback words only (carried D27-01): Odin slot assignment
   BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC is proven as a map, not a
   flash instruction in this sequence; BL/AP file-present (GUIDE42/
   STOCKZIP1 census: `BL-PRESENT: YES`, `AP-PRESENT: YES` in
   `STOCK-READY.md` L40), CP/CSC exact-package files verified ABSENT
   (`CP-PRESENT: NO`, `HOME_CSC-PRESENT: NO`) — `CP/CSC user-supply-needed`:
   4-slot load still needs those files; Heimdall `.lz4` AP direct send
   unsupported.
5. **Photo intake (§5).** Whole screen top-to-bottom as soon as it
   freezes, transcribe hex-verbatim last-first, one `PHOTO-INTAKE.md`
   form per flash+boot: §1 record (img+sha-prefix, BOOT size or
   `BOOT-SIZE-NOT-FOUND`, heimdall rc/`BOOT upload successful`), §2
   transcription (`MemoryBaseAddress=` yes/no, `Exception at` 1-line
   SEC era vs ~47-line DXE era), §3 exactly one outcome class (A)/(B)/
   (C)/(D), §5 Stage-3 sub-branch verbatim; hang recovery only after
   photo: VolDn+Power ~10 s power-off, stop and report before any
   next stage. Abort branches §6 (parser rc2, heimdall rc≠0, oversize
   `PIT-BOOT-OVERSIZE`, `F` unknown, sha mismatch, no Download screen)
   are all STOP — do not flash. DEVSESS2 effect on this whole sequence:
   spec-currency words only (`SPEC-CURRENT`, 0 stale); flash STOP
   unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth29.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D29 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (DEVSESS2-SPEC-CURRENT-NO-STALE-TOKENS +
  `SPEC-CURRENT` / not `SPEC-STALE` quoted + 0 stale + HEAD
  `b6042383…824f1a` + parent `d70cea05…` + `adb absent expected` /
  `F = 4096` gloss tokens + GUIDE42 L40 CP/CSC absent 2/4 carried,
  snapshot-or-absent),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and the rule PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12 FD sha
  `853c87ce…` full + desc 89, DEVICE-GATE quotes (pit-parse
  `BOOT-SIZE-NOT-FOUND`, exit 2, `BOOT_bytes = parsed_int × F`, oversize
  1564672 / +30720 / fit UNKNOWN, `no PIT dump on host`,
  `no device photo evidence`, `MemoryBaseAddress=`), thresholds
  `≥ 1488896` / `≥ 1517568` / `≥ 1533952` / `≥ 1542144` / `≥ 1564672`
  in §3, BOOT `67108864` size-GO all + flash STOP pending device
  print-pit+photo tokens, obsolete-4 harness set restated
  (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact
  fixed 3 `test-guide36.py` / `test-guide34.py` /
  `test-photoform4.py`), residual count + rank order (confirm/no-reorder
  vs v28), tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  == 14, DT lines verbatim vs `acpi/HANGSYNTH28-AUDIT.md` §5), §6
  DEVSESS1/DEVSESS2 sequence tokens (Download mode, detect, print-pit,
  pit-parse, bisect-first flash, photo intake, `SPEC-CURRENT`),
  reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks
  (TEST-GUIDE :527-530 exact lines working file only, no git ops,
  GUIDE42 + STOCK-READY L40 + 42-line cap, WEBSTOCK1/RELEASE22/FD12BUILD
  key tokens if checked, DEVSESS1 tokens, DEVSESS2 `SPEC-CURRENT`
  tokens, RELEASE25 + STATUS33 snapshot-or-absent prints with
  HOME_CSC-or-CP / successor token as found where present). No builds,
  no img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth29/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth29/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth29-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth29.py`,
`logs/phase-hangsynth29-*.log`. No git ops, no builds, no QEMU.
