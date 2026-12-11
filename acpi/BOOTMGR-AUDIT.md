# BOOTMGR audit — Windows boot-manager runtime-services need, local WinPE evidence (host-only)

Lane BOOTMGR. Host-only read-only strings/grep on `out/a71-winpe.img` +
audits. No writes to image, no device ops, no git ops. Scratch only
`tmp/phase-bootmgr/`, removed at lane end. Harness
`scripts/test-bootmgr.py` (stdlib); logs `logs/phase-bootmgr-*.log`.

Sources (read-only): `acpi/EFIRT-AUDIT.md` (RuntimeDxe present idx4/AP5,
SVAM implemented, Windows-loader need UNKNOWN, BDSWIN 0 tokens),
`acpi/BDSWIN-AUDIT.md` (MsBootPolicy→`\EFI\BOOT\BOOTAA64.EFI`,
bootmgfw never a boot option), `WINPEDEPLOY-AUDIT.md` §1 layout +
§4 M6 (builder synthesis of bootmgfw.efi from BOOTAA64.EFI).

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| 1 | EFI binaries in WinPE img? | **Both present, both partitions:** `efi/boot/bootaa64.efi` + `efi/microsoft/boot/bootmgfw.efi`, 1,538,888 B each (§1) | §1, inventory log |
| 2 | Runtime tokens in EFI partition bytes? | **absent-token:** `SetVirtualAddressMap`/`RuntimeServices`/`ConvertPointer`/`GetTime` = **0** (ascii + utf16le) in ESP and in pe ranges (§1) | §1, harness |
| 3 | Windows loader needs runtime services? | **UNKNOWN** — local evidence is absent-token only; producer side PRESENT (EFIRT §1–2: RuntimeDxe AP5, SVAM+ConvertPointer implemented), consumer side unproven. Absent strings ≠ absent use: RT slots are reached via SystemTable offsets, no name strings required | §2–3 |

## 1. WinPE img inventory + EFI-partition token scan

Artifact (WINPEDEPLOY §1, harness-pinned live): `out/a71-winpe.img`
1,677,721,600 B, sha256
`b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`.

Layout per WINPEDEPLOY §1 (GPT first-LBA×512):

| Partition | Byte offset | Bytes | GPT first–last LBA |
|---|---:|---:|---|
| `ESP` (EFI type `C12A7328-…`) | 17408 (`0x4400`) | 838,860,800 | 34–1638433 |
| `pe` | 838878208 (`0x32004400`) | 838,825,984 | 1638434–3276765 |

EFI binaries present — read-only `mdir -s -i out/a71-winpe.img@@<off>`
both partitions (`logs/phase-bootmgr-inventory.log`), verbatim entries:

- `::/efi/boot/bootaa64.efi` — 1,538,888 B (ESP and pe)
- `::/efi/microsoft/boot/bootmgfw.efi` — 1,538,888 B (ESP and pe)

Verbatim EFI paths in audits: `\EFI\BOOT\BOOTAA64.EFI` (MsBootPolicy
expansion, BDSWIN §1.3) and `\EFI\Microsoft\Boot\bootmgfw.efi`
(BDSWIN verdict). **No** `EFI\BOOT\BOOTMGFW.EFI` entry exists in either
partition listing — bootmgfw lives under `Microsoft\Boot`, reached only
because the identical 1,538,888 B binary also sits at
`EFI\BOOT\BOOTAA64.EFI` (builder synthesis, WINPEDEPLOY M6;
BDSWIN verdict). Per-partition contents otherwise match WINPEDEPLOY §1
(pe tree 633,670,311 B; ESP = pe tree + FD + `A71WINPE.txt`).

Token scan (stdlib streaming over each partition byte range only,
8 MiB chunks, ascii + utf16le, boundary-overlap counted;
`logs/phase-bootmgr-probe.log`, harness-pinned):

| Token | ESP off 17408 ascii / utf16le | pe off 838878208 ascii / utf16le |
|---|---|---|
| `SetVirtualAddressMap` | 0 / 0 | 0 / 0 |
| `RuntimeServices` | 0 / 0 | 0 / 0 |
| `ConvertPointer` | 0 / 0 | 0 / 0 |
| `GetTime` | 0 / 0 | 0 / 0 |
| `ExitBootServices` (extra control) | 0 / 0 | 0 / 0 |

Filename byte tokens confirm the binaries are in-range, e.g. ESP
`bootmgfw.efi` ascii 3 / utf16le 1, `BOOTAA64.EFI` ascii 2;
pe `bootmgfw` ascii 2 / utf16le 1, `BOOTAA64` ascii 3 (probe log;
exact filename counts vary with FAT-copy duplicates, mdir above is
the authoritative inventory).

## 2. Repo audit grep (*.md, excl. EFIRT)

Scope: `*.md` in repo root + `acpi/` (harness-pinned), excluding
`EFIRT-AUDIT.md` and this file (self-reference). Substring counts:

| Token | Occurrences | Files | Where |
|---|---:|---:|---|
| `SetVirtualAddressMap` | 1 | 1 | `acpi/APCENSUS-AUDIT.md` only |
| `ConvertPointer` | 1 | 1 | `acpi/APCENSUS-AUDIT.md` only |
| `SVAM` | 0 | 0 | — |
| `RuntimeServices` | 18 | 8 | firmware audits (BINSIZE/ENVDXE/FALSEASSERT/HOBZERO/MUPERFECT/PRTC2/RTCUEFI/SECPHIT) |
| `GetTime` | 19 | 5 | mostly `acpi/RTCUEFI-AUDIT.md` (13) |
| `ExitBootServices` | 4 | 4 | APCENSUS/DXEASSERT/MUPERFECT/RTCUEFI, firmware context |

No `*.md` statement asserts the Windows loader calls SVAM,
ConvertPointer, or any RuntimeServices slot — the only
SVAM/ConvertPointer token hits are the firmware-side
`RuntimeDxe` AP5 census (EFIRT §1–2: `RuntimeDxe` idx4/AP5,
`RuntimeDriverSetVirtualAddressMap`/`RuntimeDriverConvertPointer`
full bodies, slot patch `Runtime.c:421-422`).

`acpi/BDSWIN-AUDIT.md` specifically (harness-asserted zeros):
`RuntimeServices` **0**, `SetVirtualAddressMap` **0**,
`ConvertPointer` **0**, `ExitBootServices` **0**. Its bootmgfw
statements: "`\EFI\Microsoft\Boot\bootmgfw.efi` is never a boot
option" (verdict); MsBootPolicy expands device paths to
`\EFI\BOOT\BOOTAA64.EFI` only (`bootmgfw.efi` nowhere in
MsBootPolicy); the path's sole FD11 use is the SecureBootHandler
SiPolicy probe (§1.4); on `pe`, BOOTAA64 loads → Windows Boot
Manager screen (bootmgfw binary) → BCD → WinPE (§4) — with no
EFI runtime-services mention anywhere in that trace.

## 3. Verdict — what remains UNKNOWN

- Producer side: **PRESENT** (EFIRT §1–2). DxeCore installs the RT
  table; RuntimeDxe (AP5) patches SVAM/ConvertPointer with real
  bodies; Variable/Reset/RTC/monotonic/capsule runtime drivers fill
  their slots. Pre-OS installation is token-proven.
- Consumer side (Windows bootmgfw/winload): **local absent-token
  evidence only** (§1: 0 name strings in both EFI partitions;
  §2: 0 repo statements). This does not prove non-use — a loader
  holding `SystemTable->RuntimeServices` needs no `SetVirtualAddressMap`
  string in its image.
- Therefore whether Windows on A71 requires, preserves, or calls
  EFI runtime services (incl. SVAM after ExitBootServices, GetTime
  survival) stays **UNKNOWN**. It is resolvable only by device
  runtime test = the Windows boot milestone (`fastboot boot` FD11 →
  MsBootPolicy finds `pe` `\EFI\BOOT\BOOTAA64.EFI` → bootmgfw → BCD →
  winload, observing RT calls/success on hardware). No host evidence
  in this lane decides it, and no external claim is made.

## 4. Harness / logs / cleanup

`scripts/test-bootmgr.py` (stdlib only): img size + sha256 vs
WINPEDEPLOY `b4147c3c…`; live GPT ESP/pe first–last asserts;
streaming token scan of both partition ranges (§1 table);
BDSWIN zero-count + bootmgfw/MsBootPolicy statement asserts;
repo-count asserts (§2 table); audit-token asserts on this file.
Seed: tmp copy of this audit under `tmp/phase-bootmgr/` with the
sha256 token flipped one char (`…ff99e7`→`…ff99ed`) must FAIL the
audit-sha assert — default run includes the seed discriminator
(detected → overall PASS); `--seed`/`--seed-only` runs seed only
and exits 1 (FAIL as required, `SEED-DETECTED`). Scratch
self-removed; post-cleanup rerun PASSes.

| Run | Result | Log |
|---|---|---|
| token probe + mdir inventory | recorded | `logs/phase-bootmgr-probe.log`, `logs/phase-bootmgr-inventory.log` |
| `python3 scripts/test-bootmgr.py` | **PASS rc0** | `logs/phase-bootmgr-harness.log` |
| `python3 scripts/test-bootmgr.py --seed` | **FAIL rc1** (seed, expected) | `logs/phase-bootmgr-seed.log` |
| post-cleanup rerun | **PASS rc0** | `logs/phase-bootmgr-harness-postclean.log` |
| cleanup verify | scratch absent | `logs/phase-bootmgr-cleanup.log` |

Deliverables only: this audit, `scripts/test-bootmgr.py`,
`logs/phase-bootmgr-*.log`.
