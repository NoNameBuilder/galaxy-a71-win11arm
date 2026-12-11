# MEMMAPFD audit — outcome-B variant FD (R08+R09+R11 omitted, FULLREV)

Lane MEMMAPFD. Host-only build in own scratch, NO flash/device ops, no git ops.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (sentinel-verified below).
Scratch only `tmp/phase-memmapfd/` (deleted at end, verified absent).
Variant = HANGSYNTH2 DT-10 leaf `FD12-MM-FULLREV` (R08+R09+R11 all off,
pristine heap restore). **Branch asset only (outcome-B assumes FD2 passes
DxeCore); flash gated on photo; NOT a fix.**

Inputs: `HAKIOSDIFF-AUDIT.md` rows R08/R09/R11/R18/R19 (project root; brief
path `acpi/HAKIOSDIFF-AUDIT.md` does not exist — file is at root),
`acpi/R08TRACE-AUDIT.md`, `acpi/R0911TRACE-AUDIT.md`,
`acpi/HANGSYNTH2-AUDIT.md` DT-10, `scripts/fd-build-windows11.sh`,
`patches/` listing, `acpi/CAP128-AUDIT.md` count method,
`BOOT12PACK-AUDIT.md` pack method. Logs: `logs/phase-memmapfd-*.log`.

## Map gate — PASS (file → step 1:1), with dependency deviation below

| Row | HAKIOSDIFF patch file | fd-build-windows11.sh step (canonical line) | Omittable? |
|---|---|---|---|
| R08 | `a71pkg-memmap-msa.patch` (`PATCH_MSA`, line 74) | `apply_patch memmap-msa "$PATCH_MSA" "$MEMMAP_C_REL" fatal` (line 206) | yes — one step |
| R09 | `a71pkg-memmap-fwregions.patch` (`PATCH_FW`, line 75) | `apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal` (line 207) | yes — one step |
| R11 | `a71pkg-memmap-reserved.patch` (`PATCH_RES`, line 76) | `apply_patch memmap-reserved "$PATCH_RES" "$MEMMAP_C_REL" fatal` (line 208) | yes — one step |

Unambiguous: each row names exactly one patch file, each file feeds exactly
one `apply_patch` step, no row shares a file/step with another row.
(`memmap-*` names in `patches/` are distinct; cf. R12
`a71pkg-memmap-reserved2.patch` line 209, R10 `a71pkg-memmap-modem.patch`
line 217 non-fatal, R18 `memmap-heap-fix.patch` line 221, R19
`memmap-heap2-fix.patch` gated lines 109–111/228.)

### Dependency deviation (proven, heap-fix/heap2 literal keep impossible)

Brief said "heap-fix rename-back KEPT". Literal application is impossible
once R08+R09+R11 are omitted — proven by patch replay on a tmp copy of the
pristine `MemoryMapLib.c` (`logs/phase-memmapfd-depprobe.log`):

- minus-3 sequence: `a71pkg-memmap-reserved2.patch` rc0,
  `a71pkg-memmap-modem.patch` rc0 (fuzz 2, non-fatal step anyway),
  `memmap-heap-fix.patch` **rc1 FAILED** (hunk anchors on R11 output
  `{"PIL IPA …"}` + `{"DXE Heap Upper", 0x9A917000, 0x012E9000…}`),
  `memmap-heap2-fix.patch` **rc1 FAILED** (comment-only; anchors on
  heap-fix comment + `{"DXE Heap", 0x9A917000…}`).
- canonical sequence: all rc0 (control).

Resolution taken (documented deviation from the literal wording, not hidden):
heap-fix + heap2 steps neutralized in the tmp script copy with explanatory
comments; heap-fix **semantic kept** — its purpose (exact `DXE Heap` name
for SEC `LocateMemoryRegionByName`) is satisfied by the untouched pristine
descriptor `{"DXE Heap", 0x97700000, 0x04500000, …Conv…}`, asserted by a
substituted grep in the tmp script, plus a `DXE Heap Upper`-absence assert.
Heap2 is comment-only (zero descriptor bytes; R19 NEGATIVE no-op), so
neutralizing it changes no descriptor. This matches HANGSYNTH2's FULLREV
spec wording ("pristine heap restore"), which does not include applying
R18's patch. Everything else canonical: merged8 DSDT default, DWC3 vendor
on, all other steps/patch order unchanged (`logs/phase-memmapfd-scriptdiff.log`,
84-line diff of tmp copy vs canonical script).

## Safety gate — PASS

- Copy semantics: canonical script lines 153–159 — guard restricts
  `SCRATCH` to `tmp/phase-fd11*`, `rm -rf "$UEFI" "$WORK"` only under
  scratch, then `rsync -a --exclude Build --exclude .git … "$SRC/" "$UEFI/"`.
  Patches apply only under `$UEFI` (scratch copy). Never in-place on SRC.
  Tmp copy re-guards `SCRATCH` to `tmp/phase-memmapfd/…` only.
- SRC: `config/a71.env` `MU_SILICIUM_SRC=/home/signalss/a71/uefi`, size
  **2.0G < 5GB** — tree copy sane, no STOP.
- Sentinel sha256 of original-tree files patched by the stack, BEFORE
  (`logs/phase-memmapfd-sentinel-before.log`) and AFTER
  (`logs/phase-memmapfd-sentinel-after.log`): **identical** — MemoryMapLib.c
  `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
  a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`,
  a71.fdf `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`,
  DXE.inc `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`,
  APRIORI.inc `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`,
  SiliciumPkg.dsc.inc `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`
  (first five == HAKIOSDIFF pristine pins). Original tree never edited.

## Build — PASS rc0

Tmp script copy `tmp/phase-memmapfd/fd-build-memmapfd.sh` (deleted at
cleanup; diff preserved in `logs/phase-memmapfd-scriptdiff.log`): ROOT
hardcoded to project (script lives in tmp), SCRATCH guard → phase-memmapfd,
three steps commented out each with R-number (`OMIT R08`/`R09`/`R11`),
heap-fix/heap2 neutralized per deviation above, final FD copied to scratch
`out-fd/SILICIUM_UEFI-memmaprev.fd` instead of canonical
`out/SILICIUM_UEFI-windows11.fd` (canonical FD untouched, sha still
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`).
Timeout 1500s; actual build 59s. Log `logs/phase-memmapfd-build.log`:
all applied steps rc0 (`windows-acpi`, `mu-sister-sync`, `fv-trim-fix`,
`moorea-fixed-acpi`, `memmap-reserved2`, `gic-timer-fix`, `memmap-modem`,
`xhci-input`, `dwc3-host`); no `memmap-msa`/`memmap-fwregions`/`memmap-reserved`
PATCH lines (omitted).

| FD | Value |
|---|---|
| sha256 | `266fd7480b6fa9230ed2dc47a2c5edb9e2ca768d11c7acf3cb6e5d32af9f3702` |
| size | **3145728 B** |
| built-tree MemoryMapLib.c sha256 | `fc112fd7db6b7cfbe8570e69ff4c60a40d12004fb0d87b85060c410a805b8c62` |

### Descriptor count — 82 (toward pristine 71)

Two methods, agreeing (counted in built tree / FD before delete):

- Source regex (CAP128 method: 8-field `{"Name", Addr, Len, AddMem|AddDev|NoHob…}`
  tokens over built-tree `MemoryMapLib.c`): **82** = pristine 71 + R12
  `memmap-reserved2` net +11 (kept, canonical). R08 (+2) / R09 (+2) / R11 (+3)
  all absent.
- FD parse (stride `0x48`=72 B from `SEC DEBUG/LOG` name at `0xc070`, Name[32]
  + Addr/Len u64, stop at empty/zero-len): **82** entries; method validated
  on known FDs this lane (windows2.fd → 71, windows11.fd → 89).

Tokens in built FD: raw `DXE Heap\0` **2** (SEC lookup literal + pristine
descriptor parsed @`0xc658` `0x97700000+0x4500000` Conv) / `DXE Heap Upper`
**0** / `WLAN MSA` **0 (absent — R08 omitted, as required)** /
`PIL CDSP Heap Tail` 0 / `PIL ADSP` 0 / `PIL IPA` 0 (R09/R11 tokens absent).

## Pack — PASS rc0

BOOT12PACK method verbatim (`scripts/pack-bootimg.py`, header v1, gzip
mtime=0), only `--fd`/`--out`/`--work-dir` names changed
(`logs/phase-memmapfd-pack.log`):

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-memmapfd/out-fd/SILICIUM_UEFI-memmaprev.fd \
  --out out/Mu-a71-boot-memmaprev.img \
  --work-dir tmp/phase-memmapfd/work-pack
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot-memmaprev.img` | **1564672 B** | **`731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4`** |

Embedded byte-equal verify (`logs/phase-memmapfd-verify.log`): header
`ANDROID!`, kernel_size 1558722; gzip decompresses to EOF (mtime 0),
plain 3146192 B = BootShim 464 (byte-equal to live `BootShim.bin`) + FD
**byte-equal** to built FD (sha `266fd748…3702`); DTB trailer 388050 B
unused-by-gzip as in BOOT12PACK geometry. Heap/WLAN tokens inside embedded
FD: 2 / 0 / 0.

## State

Outcome-B branch asset only: assumes FD2 bisect passes DxeCore
(`DxeMain: MemoryBaseAddress=…`). Flash gated on device photo per
BISECT-PROTOCOL / HANGSYNTH2 DT-10 sequence (FULLREV is the last memmap
leaf; R09R18 → R11OFF → R08OFF+R09R18 precede it in spec order).
**NOT a fix** — no device evidence this lane; R08/R09/R11 modelled
non-firing singly (RO2-24..26 DEAD), joint residual RO2-§2(iv) open.

## Harness

`scripts/test-memmapfd.py` (stdlib): pinned FD/img sha+size, Android header,
gzip/plain split, BootShim prefix byte-equal, embedded FD byte-equal to
pinned sha, FD descriptor parse ==82 with pristine heap @addr/len,
raw tokens DXE Heap 2 / Upper 0 / WLAN 0 / PIL tokens 0, mapping-table
tokens in this audit + tmp-script omission comments concept (audit tokens),
patch-file existence, live sentinel shas == pristine pins.
Seed `--seed`: copies embedded plain FD to `tmp/phase-memmapfd/seed-plain.fd`,
flips descriptor name byte `DXE Heap`→`DXE Heaq` (@0xc658), seeded verify
must FAIL rc1; production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-memmapfd.py` | PASS (rc0), pre-cleanup | `logs/phase-memmapfd-harness.log` |
| `python3 scripts/test-memmapfd.py --seed` | FAIL as required (rc1) | `logs/phase-memmapfd-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-memmapfd-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-memmapfd/` (build tree ~2G copy, pack work dir,
dep-probe dirs, seed copies, tmp script); deleted entirely, verified
absent (`logs/phase-memmapfd-cleanup.log`), harness re-run PASS
post-cleanup, sentinel re-verified after. No other paths written besides
this audit, `scripts/test-memmapfd.py`, `out/Mu-a71-boot-memmaprev.img`,
and `logs/phase-memmapfd-*.log`. Canonical `out/SILICIUM_UEFI-windows11.fd`
and original Mu tree untouched.
