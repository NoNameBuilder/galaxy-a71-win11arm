# FD17DEPEX1 audit — DisplayDxe DEPEX GUID delta FD17 vs FD16

Lane FD17DEPEX1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib only, `nice -n 10`, ≤45s. Scratch only
`tmp/phase-fd17depex1/` (deleted at end; see Cleanup). Logs:
`logs/phase-fd17depex1-*.log`. `out/` and trees read-only; img +
tree-depex sha spot-checked (identical, `logs/phase-fd17depex1-hash.log`).

## Verdict

`FD17DEPEX-DELTA-NAMED` — DEPEX sets differ (expected non-identical).
FD17 (hakios) 7 GUIDs / 126 B; FD16 (feed) 9 GUIDs / 162 B. Only-FD17
set is empty; only-FD16 set is exactly the DEPEX1 publisher-less pair
`A966CC4F-EE6C-424D-A762-8ED3B5A4A501`,
`47861DFF-556F-4269-9B28-062EC3ECB30D`, each `NO-PRODUCER-IN-SCOPE`,
effect `NO-DISPATCH-EFFECT-APRIORI-BYPASS` per DEPEX1 semantics
(quoted below). PE byte-identical both sides (FD17BIN1 proved; sha
re-pinned here). Boot priority: FD17 adds no DEPEX terms over FD16;
in FD16 the 2 extra PUSH terms are never dispatch-gating under the
DEPEX1 APRIORI-bypass class.

## Task 1 — extraction (FD17BIN1 method reused, sizes MATCH)

Method (FD17BIN1-AUDIT.md quoted): Android boot header v1, kernel size
at img+8, kernel at offset 2048, gzip via `zlib.decompressobj(31)`;
plain = 464 B BootShim + 3145728 B FD. Inner FV: LZMA `FORMAT_ALONE`
decompress of the `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` FV_IMAGE
GUID_DEFINED section; FFS walk per `PiFirmwareFile.h` (24 B header,
DXE_DEPEX section type 0x13, PE32 0x10). DisplayDxe FFS
`4138022F-06C7-4F79-9C94-7E33B511A4E7` type 0x07.

| side | img sha256 | FD sha256 | DisplayDxe FFS | PE32 len/sha | DEPEX len/sha |
|---|---|---|---|---|---|
| FD17 `out/Mu-hakios-fd17.img` | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 323770 B | 323584 B `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` | **126 B** `c0ddd232d91c06b28271166b6bb19cf313a94d89e9d3c74718abfbe73c342672` |
| FD16 `out/Mu-a71-boot16-fd16.img` | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` | 323806 B | 323584 B `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` | **162 B** `1160a8a2f29f1ca18fa4b8384384536925bac48301e59f7235e43b0aff451b62` |

DEPEX sizes/shas MATCH FD17BIN1 (126->162 B FD17->FD16) and DEPEX1
pins: FD17 126 B == DEPEX1 fixed/hakios-rewritten sha
`c0ddd232…2672`; FD16 162 B == DEPEX1 stock pre-fix sha `1160a8a2…1b62`.
No mismatch headline. PE len/sha identical both (323584 B,
`d4c6d9b0…dde6`) — dispatch-list delta only, as FD17BIN1 proved.

## Task 2 — GUID sets (full, ordered as encoded)

DEPEX grammar (FD17BIN1 harness): opcode 0x02 = PUSH GUID (17 B),
0x03 = AND, 0x08 = END. FD17: 7 PUSH + 6 AND + END. FD16: 9 PUSH +
8 AND + END (pair inserted at positions 4–5).

FD17 (7 GUIDs):
`157A5C45-21B2-43C5-BA7C-822FEE5FE599`,
`B0760469-970C-487A-A4B5-28DB7B45CEF1`,
`5BEF7C41-A560-435B-835B-3C3EBF2BD151`,
`C1BFF82D-6C92-48FB-8355-C7FB4218A4EA`,
`AD9AEC18-7BF0-4809-9E96-3012309F3DF7`,
`B27AE8B1-3E10-4D07-AB5C-EB9A6DC6FA8F`,
`241AFAE6-885F-4F6C-A7EA-C28EAB79C3E5`.

FD16 (9 GUIDs): same 7 in same relative order, plus at [4],[5]:
`A966CC4F-EE6C-424D-A762-8ED3B5A4A501`,
`47861DFF-556F-4269-9B28-062EC3ECB30D`.

| set | count | GUIDs |
|---|---|---|
| only-FD17 | 0 | — (none) |
| only-FD16 | 2 | `A966CC4F-EE6C-424D-A762-8ED3B5A4A501`, `47861DFF-556F-4269-9B28-062EC3ECB30D` |
| common | 7 | `157A5C45-21B2-43C5-BA7C-822FEE5FE599`, `241AFAE6-885F-4F6C-A7EA-C28EAB79C3E5`, `5BEF7C41-A560-435B-835B-3C3EBF2BD151`, `AD9AEC18-7BF0-4809-9E96-3012309F3DF7`, `B0760469-970C-487A-A4B5-28DB7B45CEF1`, `B27AE8B1-3E10-4D07-AB5C-EB9A6DC6FA8F`, `C1BFF82D-6C92-48FB-8355-C7FB4218A4EA` |

Producer mapping for differing GUIDs only (common-7 producer-check
optional, count only — not mapped this lane). DEPEX1 search method
re-run live: text grep (extensions `.inf .dec .fdf .dsc .inc .c .h
.cpp .hpp .depex`, skips `.git`/`Build`, variants full/braced/
first-field fragment/`bytes_le`) + `bytes_le` binary scan over
`Binaries/` `.efi`+`.depex`:

| GUID | hakios-tree text (102 files) | Mu-feed text (11282 files) | Binaries bytes_le (80+80 files) | producer |
|---|---|---|---|---|
| `A966CC4F-EE6C-424D-A762-8ED3B5A4A501` | 0 hits | 0 hits | 0 / 0 hits | `NO-PRODUCER-IN-SCOPE` |
| `47861DFF-556F-4269-9B28-062EC3ECB30D` | 0 hits | 0 hits | 0 / 0 hits | `NO-PRODUCER-IN-SCOPE` |

Counts identical to DEPEX1 pins (102 / 11282 / 80 each). Live tree
`DisplayDxe.depex` both trees = 126 B fixed sha `c0ddd232…2672`
(harness-pinned), matching FD17's embedded form.

## Task 3 — effect class (DEPEX1 semantics quoted; APRIORI1 scratch not read)

APRIORI presence/effect derived from DEPEX1-AUDIT.md only (per lane
constraint; parallel APRIORI1 scratch not read). DEPEX1 quoted:

> live parse … of inner FV in both `out/` images: APRIORI file
> `FC510EE7-FFDC-11D4-BD41-0080C73C8881` present orig and FD2 alike,
> DisplayDxe GUID `4138022F-…` in the list both sides.
> `MdePkg/Include/Guid/Apriori.h`: "list of FV filenames that the DXE
> dispatcher will schedule regardless of the dependency grammar".
> `Dispatcher.c:1434-1441`: APRIORI entry sets
> `DriverEntry->Dependent = FALSE;` `DriverEntry->Scheduled = TRUE;`,
> `RESULT = TRUE (Apriori)` — DEPEX never evaluated.

DEPEX1 effect verdict (quoted): both GUIDs
`NO-DISPATCH-EFFECT-APRIORI-BYPASS` — "no stall, no dispatch
difference orig-vs-FD2 from this delta". If evaluated, DEPEX1 cites
`Dependency.c` PUSH→`CoreLocateProtocol` FALSE-on-error semantics.

Per-GUID effect this lane:

| GUID | side | producer | effect |
|---|---|---|---|
| (only-FD17 set empty) | FD17-only | — | no only-FD17 GUID exists; FD17 adds zero DEPEX terms — vacuously `NO-DISPATCH-EFFECT` |
| `A966CC4F-EE6C-424D-A762-8ED3B5A4A501` | only-FD16 | `NO-PRODUCER-IN-SCOPE` | `NO-DISPATCH-EFFECT-APRIORI-BYPASS` (DEPEX1 pair verdict, same GUIDs, PE identical) |
| `47861DFF-556F-4269-9B28-062EC3ECB30D` | only-FD16 | `NO-PRODUCER-IN-SCOPE` | `NO-DISPATCH-EFFECT-APRIORI-BYPASS` (DEPEX1 pair verdict, same GUIDs, PE identical) |

No exception named: no only-FD17 GUID escapes the APRIORI-bypass
class because the set is empty, and the only-FD16 pair carries the
DEPEX1 class verbatim. Boot-priority consequence: none from this
delta — FD17 (7-GUID rewritten form) vs FD16 (9-GUID stock form)
dispatch DisplayDxe identically under APRIORI scheduling; absent
APRIORI the FD16 pair would gate (publisher-less PUSH = FALSE),
which is precisely the DEPEX1-noted counterfactual, not the shipped
path class.

## Harness

`scripts/test-fd17depex1.py` (stdlib, ≤30s): live re-extract/re-hash
both FDs read-only from `out/`; asserts img/FD shas, DisplayDxe FFS
323770/323806, PE 323584 sha `d4c6d9b0…` identical, DEPEX 126 B
`c0ddd232…` (FD17) / 162 B `1160a8a2…` (FD16), GUID counts 7/9 with
exact ordered sets, only-FD17 empty / only-FD16 pair / common 7,
producer re-grep of the pair (102/11282 files 0 hits, Binaries
80+80 0 hits), live tree depex 126 B pins, DEPEX1 quoted-semantics
tokens (`Dispatcher.c:1434`, `NO-PRODUCER-IN-SCOPE`,
`NO-DISPATCH-EFFECT-APRIORI-BYPASS`), this audit's tokens.
`--seed`: flips one GUID char in a tmp copy of this audit
(`tmp/phase-fd17depex1/seed-AUDIT.md`, removed by harness) → FAIL
rc1, production audit/img untouched. Exit 0/1/2. Runs:
`logs/phase-fd17depex1-harness.log` (PASS rc0),
`logs/phase-fd17depex1-seed.log` (FAIL rc1), post-cleanup
`logs/phase-fd17depex1-harness-postcleanup.log` (PASS rc0),
`logs/phase-fd17depex1-seed-postcleanup.log` (FAIL rc1).

## Cleanup

Scratch `tmp/phase-fd17depex1/` deleted after runs and verified
absent (`logs/phase-fd17depex1-cleanup.log`); harness post-cleanup
PASS and seed FAIL rc1 as tabled above; `out/` img shas unchanged
throughout (`logs/phase-fd17depex1-hash.log`). Deliverables ONLY
this audit, `scripts/test-fd17depex1.py`, `logs/phase-fd17depex1-*.log`.
