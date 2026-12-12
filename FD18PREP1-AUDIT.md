# FD18PREP1-AUDIT — FD18 image flash-table entry 18

Verdict: **FD18PREP-READY**

## HEADLINE discrepancy (Task-1 script-sha check — named, explained, no edit)

- Task 1 expected pre-edit script sha == FLASHGATE1 token
  `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`.
- Live pre-lane script sha256 (backup/original recorded first, per task):
  `8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a` — MISMATCH vs `f94d20ee…b3d` token.
- Cause verified live, not drift/corruption: FD18BUILD1-AUDIT.md G12 already
  added entry 18 (`entries_after=18`, script sha after
  `8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a`, dry rc0,
  flipped-stub rc1). Live script equals that recorded after-sha exactly.
- Proof: removing the single entry-18 line from the live script reconstructs
  sha `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`
  exactly (harness asserts this; verify log `logs/phase-fd18prep1-verify.log`).
  So the only delta from the FLASHGATE1 state is that one BUILD1 line.
- Action taken: **no script edit in this lane** (0 diff hunks, 0 lines changed).
  Adding a second entry-18 line would duplicate the case pattern; refused.
  Entry 17 untouched. Functionally entry 18 is live in the script, which is
  the FD18PREP-READY condition; the literal `f94d…` pre-edit precondition is
  stale because G12 landed first. Read this headline before the verdict.

Integration only. No build, no device, no QEMU, no network, no `--execute`.
Scratch only `tmp/phase-fd18prep1/` (self-cleaned by harness, verified absent).
Logs: `logs/phase-fd18prep1-*.log`. PIT parse lines filtered from harness logs.

## Why (BOOTSEQ / FD17PREP1 substitute rule)

FD17PREP1-AUDIT.md method: re-verify audit img sha/size live and confirm a
known-sha table entry exists in `scripts/flash-a71-boot.sh` before substitution.
This lane re-verifies FD18 and confirms its entry (landed by FD18BUILD1 G12,
re-proved here). Boot priority satisfied by the live entry; no flash here.

## Image live verify (`logs/phase-fd18prep1-verify.log`)

| Field | Live | Expected (FD18BUILD1-AUDIT.md:76) |
|---|---|---|
| Path | `out/Mu-hakios-fd18.img` exists | same |
| Size | 1564672 B | 1564672 B |
| sha256 (full) | `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` |

Match: yes. entries=18 live.

## G5 note (recorded verbatim, not fixed)

FD18BUILD1 gates: G1-G4/G6-G12 PASS, G5 FAIL counts only. Checker patched DSL:
`SUMMARY pass=16 fail=0 warn=255`, rc0 (`16/0/255`); baseline repo DSL same day
16/0/247 rc0. Expected 77/0/42 not reproduced — checker drift, fail=0 preserved.
This lane records that verbatim and does not fix it (per task).

## Table entry (FD17PREP1 format, exactly as entry 17)

Live entry 18 (line 96, added by FD18BUILD1 G12; entry 17 line 95 untouched):

```
  Mu-hakios-fd17.img)        EXPECTED="f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56" ;;
  Mu-hakios-fd18.img)        EXPECTED="981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41" ;;
```

Diff hunks: **this lane 0 hunks / 0 lines changed** (no edit — see headline).
BUILD1 G12 hunk vs FLASHGATE1 state was 1 line:
`+  Mu-hakios-fd18.img)        EXPECTED="981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41" ;;`
before `esac`. Counts: FLASHGATE1 17 → BUILD1 G12 18 → this lane 18 (unchanged).
Script sha256 (unchanged this lane): `8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a`.

## Dry-run proofs (existing PIT read-only, stub heimdall, no `--execute`)

Stub method per FD17PREP1: stub heimdall first in PATH logs `kind=<arg1>` per
call, exits 99 on `flash`; `flash_calls` counts `kind=flash` lines (must be 0).
Evidence: `logs/phase-fd18prep1-harness.log`
(legs below), logs `logs/phase-fd18prep1-*.log`.

| Leg | Image / PIT | rc | Token | Stub flash |
|---|---|---:|---|---:|
| FD18 dry | `out/Mu-hakios-fd18.img` + existing PIT | 0 | `sha_gate=KNOWN MATCH expected=981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41`; `size_gate=PASS (1564672 <= 67108864)`; `dry-run: nothing executed` | 0 |
| Flipped-sha copy | scratch copy, same basename, byte 0 flipped + existing PIT | 1 | `REFUSE rc1: sha mismatch Mu-hakios-fd18.img` | 0 |
| Oversize copy | scratch sparse 100 MiB, same basename + existing PIT | 1 | `REFUSE rc1: oversize img_size=104857600 > BOOT_bytes=67108864` | 0 |
| FD17 regression | `out/Mu-hakios-fd17.img` + existing PIT | 0 | `sha_gate=KNOWN MATCH expected=f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 0 |

## Harness

`scripts/test-fd18prep1.py` (stdlib, `nice -n 10`, ≤45s): recomputes FD18
sha/size live, asserts entries=18 + entry18 token once + entry17 intact +
live script sha == BUILD1 G12 after-sha + minus-entry18 reconstructs
FLASHGATE1 `f94d…` token, runs FD18 dry rc0 + flipped rc1 + oversize rc1 +
FD17 rc0 under stub heimdall with existing PIT (no `--execute`), filters PIT
parse lines, self-cleans `tmp/phase-fd18prep1/`. `--seed`: scratch copy of the
flash script (pit-parse symlinked) with entry18-sha first digit flipped ->
dry-run rc1 `sha mismatch`, harness exits 1 by design, scratch removed.
Post-cleanup normal run PASS rc0 required. Logs:
`logs/phase-fd18prep1-verify.log`, `logs/phase-fd18prep1-harness.log`,
`logs/phase-fd18prep1-seed.log`,
`logs/phase-fd18prep1-harness-postcleanup.log`,
`logs/phase-fd18prep1-cleanup.log`.

## Files delivered

- `FD18PREP1-AUDIT.md` — this file.
- `scripts/test-fd18prep1.py` — harness.
- `logs/phase-fd18prep1-*.log` — verify + harness + seed + postcleanup + cleanup.
- `scripts/flash-a71-boot.sh` — **unchanged this lane** (entry 18 already live
  via FD18BUILD1 G12; see headline). No other repo files changed.

No flash executed; Step3 substitution still needs same-session capture-pit +
user GO at flash time. Scratch `tmp/phase-fd18prep1/` absent after cleanup.
