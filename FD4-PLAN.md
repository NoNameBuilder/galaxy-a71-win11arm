# FD4 plan — FD3 stack + merged2 DSDT (build script prep, no FD built yet)

Host-only, no device. Lane AS (FD4prep). Scope in: `scripts/fd-build-windows4.sh`
(v3 script with merged2 DSDT source only), `scripts/test-fd4-stack.py`
(stdlib dry-run harness), this plan, `logs/phase-fd4prep-*.log`.
Scope out: no full EDK2 build, no `out/*windows4.fd` in this lane.
v3 files untouched (`scripts/fd-build-windows3.sh`, `scripts/test-fd3.py`,
`out/SILICIUM_UEFI-windows3.fd` sha256 `e5c80aaf…`, all patch files).

## Result of this lane

| Item | Value |
|---|---|
| Harness (READY, real merged2) | **PASS** exit 0, `mode=READY` (`logs/phase-fd4prep-harness.log`) |
| Harness (simulated absent) | **PASS** exit 0, `mode=PENDING-MERGED2` (`logs/phase-fd4prep-harness-pending.log`, `--merged2-dsl` pointed at a missing file under `tmp/phase-fd4prep/`) |
| merged2 present at snapshot and recheck | **yes**, unchanged (table below) |
| Clean-fail probe | **verified**: `MERGED2_DSDT=<missing>` → exit 1, message names `MERGED2_DSDT`, the missing path, and the merge2 lane; fails before any rsync/build (`tmp/phase-fd4` never created) |
| Stack apply (minimal mirror) | 4 fatal patches rc=0 each; modem comment rc=0; stackfix absent/skipped |
| iasl merged2 | 0 Errors, 0 Warnings, 69 Remarks; `DSDT.aml` 12563 B, sha256 `dcfebbd1222995e19b82e31dce4d2397eb452a3c4ff12c6a50d4c00f65713939` |
| FD3 regression | v3 script sha256 identical before/after harness (`b66ebc0b…`); v4 differs, contains `MERGED2_DSDT` |

## Merged2 snapshot status at runtime

Snapshot taken at lane start (`logs/phase-fd4prep-inventory.log`), rechecked
before the harness and again after it — all identical, no mid-run delivery
or concurrent edit observed in this lane:

| Input | Size / lines | sha256 |
|---|---|---|
| `acpi/merged2/a71-merged2.dsl` | 96885 B, 2193 lines | `b04fa1a1659a5384d662270ed213665c8f6fae85aef4c9dc184b940ba583b43a` |
| `acpi/perfect2/a71-perfect2.dsl` (base) | 44703 B, 1069 lines | `92d797f325de9e8c997fcdd35e3267e7ad061eba280ed1d79ea1d475c219c91c` |
| `MERGE2-REPORT.md` | present | `c7371d456173e576d88ed7bc6d45d62d25fb259e84ebd58a8a5c69a74b6a9fb0` |
| `scripts/fd-build-windows3.sh` | — | `b66ebc0b0fc3a38b15f7b0c158c48332e6c20cb335f8bcf47b1da57c45135899` |
| `scripts/check-acpi.py` at validator time | — | `925f55bd1bc274018e936f939325555250b3f7868b14f677f53ec597aecb1d73` (unchanged during validator run; AP-lane v5-in-progress, has §5e irq-complete, still no ThermalZone token — see Residuals) |
| `scripts/fd-build-windows4.sh` (this lane) | 8425 B | `8c81f2f86b95da1a7ad9fbbfadf08aff1180655f0c2bad68a9c4a629e9ce5cec` |

Merged2 marker scan (harness `MARKER` lines, counts only — the build
script itself assumes none of these):

| Marker | Count | Note |
|---|---|---|
| `Device (PILC)` | 1 | DSL line 1321; `Alias (\_SB.PSUB, _SUB)` inside it at line 1324 |
| `Alias (\_SB.PSUB, _SUB)` pattern | 34 | pattern is global (many subsys devices); PILC's own alias verified by reading the PILC block |
| `Method (THTZ, …)` | 1 | dispatch method inside PEP0 fragment |
| `Name (S2ZN, …)` | 1 | TZ-number table feeding THTZ |
| `ThermalZone (TZ…)` | 7 | TZ1/3/5/9/15/18/40 |
| `Device (BTNS)` | 1 | with `PullUp` GpioInt |
| `PullUp` / `GpioInt (` | 6 / 7 | GPIO-completion + BTNS patches folded in by merge2 lane |
| `SEC07150` | 7 | PSUB value present |

Per `MERGE2-REPORT.md` (present at runtime, sha above): merged2 = perfect2
base + wlan-bt, amss-deps (+ PILC `_SUB` patch), usb-sdc-fix, power
(comment-only), pep0-trimmed (+ `pep0-thtz-table` patch), thermal, abd,
display/tmp/gpu-clean (comment-only); `extra-gpu` omitted (already in
perfect2); GPIO + BTNS DSL patches applied on the temp base;
usb-sdc `_DIS`-drop patch proven N/A. 13 pep0 duplicate elements dropped.

## Stack diagram (scripts/fd-build-windows4.sh)

Identical to v3 except step 9 (DSDT source) and the output name.
Fresh copy of the Mu source tree in `tmp/phase-fd4/` every run (source
tree read-only; `config/a71.env` sourced in-script, already-exported
vars win; no config values printed).

```
preflight: patches present -> MERGED2_DSDT exists (clean fail naming
           MERGED2_DSDT + path + merge2 hint) -> moorea-fixed AMLs ->
           iasl -> A71_STOCK_XBL / MU_EDK2_DIR / A71_CLANG_BIN / MU src
rsync Mu src -> tmp/phase-fd4/uefi/ (exclude Build, .git, __pycache__)
 1 patch -p1 a71pkg-windows-acpi.patch        (fatal; creates AcpiTables.inf)
 2 patch -p1 a71pkg-moorea-fixed-acpi.patch   (fatal; drops CSRT/MCFG INF lines)
 3 patch -p1 a71pkg-memmap-msa.patch          (fatal; MemoryMapLib.c)
 4 patch -p1 a71pkg-memmap-fwregions.patch    (fatal; MemoryMapLib.c)
 5 patch -p1 a71pkg-memmap-stackfix.patch     (fatal if present; absent now)
 6 patch -p1 a71pkg-memmap-modem.patch        (non-fatal comment-only)
 7 copy acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml over
   Moorea dir in copy; delete CSRT.aml/MCFG.aml
 8 EDK2 conf templates + extract-stock-drivers.py (stock XBL)
 9 iasl $MERGED2_DSDT (default acpi/merged2/a71-merged2.dsl)
   -> tmp/phase-fd4/DSDT.aml -> Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml
10 BootShim make (FD_BASE=0x9FC00000 FD_SIZE=0x300000)
11 build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB
   -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768
12 cp FD -> out/SILICIUM_UEFI-windows4.fd; print sha256 + size
```

Dry-run stack-apply results (`logs/phase-fd4prep-harness.log`, mirror =
only the 4 touched files copied from pristine Mu src: `a71Pkg/a71.dsc`,
`a71Pkg/a71.fdf`, `MemoryMapLib.c`, and `AcpiTables.inf` which is
absent in pristine src and created by patch 1; no `.dec` is touched by
any stack patch):

| Patch | Result |
|---|---|
| windows-acpi | rc=0 (dsc + fdf + AcpiTables.inf created) |
| moorea-fixed-acpi | rc=0 (CSRT/MCFG lines gone; DSDT + 7 Moorea tables referenced) |
| memmap-msa | rc=0 |
| memmap-fwregions | rc=0 |
| memmap-stackfix | absent, skipped (as build script) |
| memmap-modem | rc=0 clean (non-fatal path not needed; no `.rej`/`.orig` leftovers) |
| moorea-fixed AML inputs | 7/7 present, sizes == FD3 (724/348/276/64/156/1921/414 B) |

## Exact commands for the real FD4 build (when merge2 lands / is confirmed)

Merged2 has already landed (snapshot above), so this is runnable now;
run it in the FD lane, not this prep lane:

```bash
cd /home/signalss/galaxy-a71-win11arm
# default merged2 path (acpi/merged2/a71-merged2.dsl):
bash scripts/fd-build-windows4.sh 2>&1 | tee logs/phase-fd4-build.log
# explicit equivalent:
MERGED2_DSDT=$PWD/acpi/merged2/a71-merged2.dsl \
  bash scripts/fd-build-windows4.sh 2>&1 | tee logs/phase-fd4-build.log
sha256sum out/SILICIUM_UEFI-windows4.fd
stat -c 'size %s' out/SILICIUM_UEFI-windows4.fd
python3 scripts/test-fd4-stack.py 2>&1 | tee logs/phase-fd4-stack.log
```

If merged2 were absent, the same command fails cleanly at preflight
(exit 1, `BLOCKED: MERGED2_DSDT missing: … wait for merge2 lane …`) and
builds nothing — verified by the harness probe in both modes above.

## Harness expectations for the FD4 artifact (future scripts/test-fd4.py)

Future work (not in this lane): copy `scripts/test-fd3.py` →
`scripts/test-fd4.py` and change only the FD3-specific defaults/asserts:

1. Defaults: `--fd out/SILICIUM_UEFI-windows4.fd`,
   `--dsdt-aml tmp/phase-fd4/DSDT.aml`, merged-DSL default →
   `acpi/merged2/a71-merged2.dsl` (recompiled on demand, as v3 did).
2. DSDT: size/sha must equal the freshly recompiled merged2 AML —
   **not** FD3's 11250 B / `10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b`.
   This lane's iasl gives 12563 B /
   `dcfebbd1222995e19b82e31dce4d2397eb452a3c4ff12c6a50d4c00f65713939`;
   assert dynamically against the recompile, and assert != FD3 values.
   Table count stays **9**: THTZ in merged2 is a PEP0 *method* (+ S2ZN
   table in DSL), not a standalone ACPI table, so `EXPECTED_SIGS` gains
   nothing unless a separate `THTZ.aml` lane appears (FD3-REPORT
   prerequisite 3 anticipated that possibility; merged2 as delivered
   does not need it).
3. Other 8 tables byte-identical to FD3 (carry these asserts over
   unchanged, size + sha256):

   | Table | Size | sha256 (FD2 = FD3, expect FD4 same) |
   |---|---|---|
   | APIC | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` |
   | DBG2 | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` |
   | FACP | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` |
   | FACS | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` |
   | GTDT | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` |
   | IORT | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` |
   | PPTT | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` |
   | SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` |

4. CSRT/MCFG absent; FD size 3145728 B (0x300000) unchanged; FD sha256
   will differ from FD3 `e5c80aaf…` (new DSDT payload) — record it, do
   not hardcode an expectation before the build.
5. Memmap part (b) of test-fd3.py carries over unchanged: 75
   descriptors, DXE-heap 5-segment partition exact, WLAN MSA Reserv
   subrange, modem inside PIL Reserved, FD/display descriptors
   unchanged; `--seed` must still FAIL.
6. FVMAIN free space will shrink vs FD3 (3280 B free) by roughly the
   DSDT growth (+1313 B before compression); report used/free, no
   fixed assert until the real build.

## NOT included / residuals

PILC and THTZ are **not** residuals of this snapshot: merged2 includes
the PILC `_SUB` alias patch and the `pep0-thtz-table` patch (S2ZN +
real THTZ dispatch), plus BTNS/GPIO completion — see marker table and
`MERGE2-REPORT.md`. (If a future merged2 snapshot lacked them, they
would list here; the FD4 script does not assume them either way.)

Residuals that remain open after FD4 (owners elsewhere, per
`MERGE2-REPORT.md` blockers + this lane's validator run):

| Item | State |
|---|---|
| Validator on merged2 | checker `925f55bd…`: exit 1, pass=49 fail=55 warn=21 (`logs/phase-fd4prep-validator.log`). 54 FAILs are the known checker gap: its scope parser has no `ThermalZone` token, so TZ3…TZ40 members (6 zones × 9) misattribute to `\_SB` and collide with TZ1's — iasl 0/0 and the merge2 ThermalZone-aware scan (0 duplicates) prove the namespace clean. 1 FAIL is `irq-complete missing-_SB.URS0.USB0 ACPI=[163] SPI=[131] source-set=mainline` — the documented mainline-vs-stock USB SPI131 source-set artifact (bootability adjudication is the validator/owner lane, not this prep lane). Until the checker learns `ThermalZone`, a validator-exit-0 claim for merged2 must not be made. |
| `_TMP` bodies | still stub `Zero` (extra-tmp negative): OSPM sees 0 K, no thermal protection can fire from temperature; THTZ now dispatches trips for the 7 zones but reads no sensor |
| PEP stub bodies | `INTR`/`STND`/`DPRF`/`DMRF`/`MPRF`/`MMRF` return 0 — unchanged |
| CPU `_LPI` | FFixedHW sister-pattern risk — unchanged |
| Power | no BAT1/charger; UCS0 pin104 stub — unchanged |
| BTNS | single-entry `_DSD`, PullUp semantics unverified on A71 — unchanged |
| PEP0 IRQ 613 | dropped (no SM7150 evidence) — unchanged |
| AMSS `_DEP` | still `{PEP0}` only (expansion is an owner decision) |
| iasl remarks | 69 remarks: blocks a 0-remark `--strict` claim (0 errors / 0 warnings gate passes) |
| Moorea-mode validation | not rerun here (default-mode validator only, as in merge2 lane) |
| `extra-gpu.dsl` / usb-sdc `_DIS` patch | omitted / proven N/A by merge2 lane (already in perfect2 base), not FD4 residuals |

## Files produced by this lane

- `scripts/fd-build-windows4.sh` — v4 build (merged2 DSDT only vs v3)
- `scripts/test-fd4-stack.py` — stdlib dry-run harness (READY + PENDING modes)
- `FD4-PLAN.md` — this file
- `logs/phase-fd4prep-inventory.log`
- `logs/phase-fd4prep-harness.log` (READY PASS, exit 0)
- `logs/phase-fd4prep-harness-pending.log` (simulated PENDING PASS, exit 0)
- `logs/phase-fd4prep-validator.log` (checker `925f55bd…` on merged2, exit 1 recorded)

Scratch `tmp/phase-fd4prep/` removed at end of lane; the harness
recreates and cleans its mirror on every run. No FD built in this lane.
