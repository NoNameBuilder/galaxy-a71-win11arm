# FD14SCRIPT-AUDIT — executable FD14 builder `scripts/build-fd14.sh` (spec/test only, NO build this lane)

Lane FD14SCRIPT (redirect of FD14SPEC). Host-only. NO EDK2 build/compile this
lane, NO emulation/QEMU ever. Python stdlib only via `nice -n 10` ≤60s/run.
Scratch only `tmp/phase-fd14script/` (plus `tmp/phase-fd14spec/` left from the
prior FD14SPEC turn — both cleaned, verified absent §Cleanup). Live
`scripts/fd-build-windows11.sh` and `/home/signalss/a71/uefi` never edited;
builder works on copies in its own workdir. Deliverables: this audit,
`scripts/build-fd14.sh`, `scripts/test-fd14script.py`,
`logs/phase-fd14script-*.log` (plus prior-lane `patches/fd14-stack.patch`
already on disk, used below).

Inputs: `FD12BUILD-AUDIT.md` chain; `TRACEPATCH1-AUDIT.md` (T01–T07 after
heap-fix/heap2); `CNTFIX1-AUDIT.md` + `patches/el3-cnt-enable.patch`
(sha256 `408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2`);
`patches/sec-dxe-trace.patch` (sha256
`a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7`);
`patches/merged8-fixes.patch` + `MERGED9-AUDIT.md`;
`patches/fd14-stack.patch` — **present** (FD14SPEC partially landed; sha256
`1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c`).

## Prereq states at delivery (snapshot)

| Prereq | State |
|---|---|
| Live script `scripts/fd-build-windows11.sh` | sha256 `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (unchanged history pin) |
| `patches/fd14-stack.patch` | PRESENT (`1a789edc…fe8c` above) → mechanism = patch-file |
| `patches/sec-dxe-trace.patch`, `patches/el3-cnt-enable.patch` | PRESENT (shas above) |
| merged9 DSL `acpi/merged9/a71-merged9.dsl` | PRESENT, sha256 `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`, 161533 B |
| merged9 AML `acpi/merged9/a71-merged9.aml` | PRESENT, sha256 `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc`, 16327 B |
| `acpi/merged8/a71-merged8.dsl`, `config/a71.env`, `scripts/pack-bootimg.py`, heap patches, cmds (`patch`/`python3`/`iasl`/`bash`) | PRESENT |
| Mu source tree (check-only copies) | `/home/signalss/a71/uefi` (no `tmp/reference/mu-silicium`); Sec.c + PlatformHelper.S present |
| Disk | avail ≈47 GB > gate `7441920000` B (exact in logs) |
| Missing list at delivery | **none** — `--dry-run` rc0 (not rc2); rc2/rc3 paths exercised only by code inspection (disk rc3 in build mode, missing-prereq rc2 listing in dry/check modes) |

## Script design (`scripts/build-fd14.sh`)

Header: `set -eu`. Fixed workdir `tmp/phase-fd14script/` (guarded; the only
scratch it writes). Modes: no arg = full build+pack+verify; `--dry-run`;
`--check-only`. Live script + Mu tree are read/copy-only throughout.

1. **Disk gate:** `df -B1` avail vs `7441920000`; build mode below gate →
   `STOP disk gate …` **rc3**. In dry/check modes disk is a prereq (rc2 list).
2. **Copy + stack mechanism (state): PRIMARY = patch file.** Builder copies
   `scripts/fd-build-windows11.sh` into the workdir stage and applies
   `patches/fd14-stack.patch` (`patch --batch -p1`) when present at runtime.
   **FALLBACK = embedded**: if absent, embedded python transforms in the
   builder perform the identical insertions (vars/gates for trace+cnt,
   steps 9d/9e after the heap2 `fi` anchor, windows11→windows14 output
   rename) — tested this lane via `FD14_STACK_PATCH=/nonexistent…`:
   `--check-only` rc0, `ORDER heap2=233 trace=241 cnt=246 xhci=251`
   (`logs/phase-fd14script-checkonly-fallback.log`). Builder never depends
   on the patch file being present.
3. **Merged9 substitution:** embedded transform replaces the single default
   anchor `:-$ROOT/acpi/merged8/a71-merged8.dsl` →
   `:-$ROOT/acpi/merged9/a71-merged9.dsl` in the work copy (env
   `MERGED8_DSDT` etc. are unset at build invocation, so merged9 is the
   compiled DSDT; `acpi/merged9/a71-merged9.aml` presence is a prereq).
4. **FD12BUILD tmp-copy edits** (quoted method, FD12BUILD-AUDIT §Tmp-copy):
   ROOT pin `cd "$(dirname "$0")/.."` → project abs path; `SCRATCH=` →
   `$ROOT/tmp/phase-fd14script/build-scratch` + guard case rewrite; EDK2
   `-n 4` → `# FD14SCRIPT cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)`
   + `-n 2`. FD12BUILD edit 5 (final cp to scratch) deliberately NOT taken:
   `SILICIUM_UEFI-windows14.fd` is a new name; canonical `windows11.fd`
   is never overwritten. Every transform asserts its anchor count == 1,
   so a drifted live script (e.g. FD13 edits) fails loudly, never silently.
5. **Stack order in work copy** (check-only line numbers):
   `memmap-heap-fix` → heap2 gate (live 228–232) → **9d sec-dxe-trace**
   (TRACEPATCH1: immediately after heap2 `fi`, before xhci; T01/T07 grep
   asserts) → **9e el3-cnt-enable** (CNTFIX1 slot: file-disjoint, order vs
   stack irrelevant, must precede compile; `cnthctl_el2` grep) →
   xhci-input → dwc3-host. ORDER heap2=233 trace=241 cnt=246 xhci=251.
6. **Build:** `export MAKEFLAGS=-j2`, then
   `nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES bash <workcopy>`
   — MODE-A symlink feed untouched (feed supplied by `config/a71.env`
   inside the inner script; builder sets no feed vars itself).
7. **Pack + verify:** `python3 scripts/pack-bootimg.py --fd
   out/SILICIUM_UEFI-windows14.fd --out out/Mu-a71-boot14-fd14.img
   --work-dir tmp/phase-fd14script/work-pack`; prints FD/img sha256+size
   (`sha256sum`/`stat`). Embedded==FD + descriptor/heap parse reuse the
   FD12BUILD python methods verbatim: embedded (kernel_size `<I`@8,
   kern=`img[2048:2048+ksize]`, `zlib.decompressobj(31)`, plain ends with
   FD bytes, `embedded_byte_equal`); descriptors stride `0x48`=72 B from
   `SEC DEBUG/LOG` (Name[32]+Addr/Len u64, stop empty/zero-len) expecting
   **89**; source 8-field regex count on built-tree `MemoryMapLib.c`
   expecting 89; heap exact `DXE Heap` 1× `0x9A917000+0x012E9000`.

Modes detail: `--dry-run` prints STEP 1–8 incl. the exact build/pack
commands + all prereq checks, writes nothing; any missing prereq → rc2
with `MISSING …` listing. `--check-only`: prereqs (rc2 if missing), then
on copies only — prepare work copy (stack+merged9+tmp edits, `bash -n`,
order asserts), apply `sec-dxe-trace.patch` + `el3-cnt-enable.patch` to
scratch copies of the 5 uefi files (T01–T07 + `cnthctl_el2`/`cntfrq_el0`
tokens asserted), apply `merged8-fixes.patch` to a scratch merged8 copy
and `cmp` byte-equal vs `acpi/merged9/a71-merged9.dsl`
(`MERGED9_PATCHED_EQUALS_MERGED9=True`). Success prints `CHECK_ONLY_PASS`.

## Test outputs (this lane, no EDK2 build)

| Test | Result | Log |
|---|---|---|
| `bash -n scripts/build-fd14.sh` | rc0 | harness log |
| `bash scripts/build-fd14.sh --dry-run` | **rc0** `DRY_RUN_OK`, all PREREQ OK, `STACK_MECH=patch-file:…/patches/fd14-stack.patch` | `logs/phase-fd14script-dryrun.log` |
| `bash scripts/build-fd14.sh --check-only` | **rc0** `CHECK_ONLY_PASS`, ORDER heap2=233 trace=241 cnt=246 xhci=251, T01–T07/cnt tokens + merged9 cmp OK | `logs/phase-fd14script-checkonly.log` |
| `--check-only` embedded fallback (`FD14_STACK_PATCH=/nonexistent…`) | rc0, `STACK_MECH=embedded-fallback:…`, same ORDER | `logs/phase-fd14script-checkonly-fallback.log` |

## Exact one-command invocation (FD13 lane / main agent)

From project root `/home/signalss/galaxy-a71-win11arm`:

```
nice -n 10 bash scripts/build-fd14.sh > logs/phase-fd14build-run.log 2>&1
```

(Equivalently `bash scripts/build-fd14.sh`. Pre-flight without building:
`nice -n 10 bash scripts/build-fd14.sh --check-only`, then `--dry-run`.)

## Harness

`scripts/test-fd14script.py` (stdlib): `bash -n`; live `--dry-run`
(rc0, or rc2 only with MISSING listing; STEP/pack tokens asserted) and
`--check-only` rc0 `CHECK_ONLY_PASS` on copies; builder+audit tokens
(`set -eu`, disk gate, `MAKEFLAGS=-j2`, `-n 2`, MODE-A `env -u` feed,
pack/windows14/boot14 names, trace/cnt/merged9, `SEC DEBUG/LOG`/`0x48`
parse tokens); live script sha `f047066b…`, Mu `Sec.c` sha, and
`out/` FD14 artifacts unchanged across dry/check runs. Seed `--seed`:
flips `Mu-a71-boot14-fd14.img` → `…-seedflip.img` in a tmp copy of the
builder under `tmp/phase-fd14script/`; verify must FAIL rc1, production
builder untouched; harness removes `tmp/phase-fd14script/` and
`tmp/phase-fd14spec/`.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd14script.py` | PASS (rc0) | `logs/phase-fd14script-harness.log` |
| `python3 scripts/test-fd14script.py --seed` | FAIL as required (rc1) | `logs/phase-fd14script-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-fd14script-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-fd14script-seed-postclean.log` |

## Cleanup

`tmp/phase-fd14script/` and `tmp/phase-fd14spec/` deleted, verified absent
(`logs/phase-fd14script-cleanup.log`). No build run, no QEMU, no git ops,
no live-script or Mu-tree edits. Builder file is executable (`chmod +x`).
