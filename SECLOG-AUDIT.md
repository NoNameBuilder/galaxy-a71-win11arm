# SECLOG audit — SecLogSerialPortLib override restore patch (R01)

Host-only tmp apply-test. No Mu live-tree edits, no FD build, no
device ops, no git ops in project. Scratch only
`tmp/phase-seclog/` (clone + tmp copies, deleted at end). Live tree
`/home/signalss/a71/uefi` read-only. Deliverables:
`patches/a71pkg-seclog-restore.patch`, `scripts/test-seclog.py`,
`logs/phase-seclog-*.log`. Inputs: `acpi/R01TRACE-AUDIT.md` (R01),
`HAKIOSDIFF-AUDIT.md` row R01, `patches/` listing + precedent
(`memmap-heap-fix.patch` single-hunk style), patch-step conventions
in `scripts/fd-build-windows11.sh` (spec only, script not edited).

## 1. Pristine line exact (clone-verified)

Clone: `github.com/NoNameBuilder/hakios`, branch `devices`, shallow
fetch + checkout recorded commit
`7f8ded7158576897706146550454d9d08b5d2837` (per `HAKIOSDIFF-AUDIT.md:15`;
`logs/phase-seclog-clone.log`). File in clone:
`a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc` (= path relative to Mu
tree root `Platforms/Samsung/a71Pkg/a71.dsc`, sha256
`ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`,
5712 B — byte-identical to live `/home/signalss/a71/uefi` copy;
`logs/phase-seclog-pristine.log`). Context, lines 130–136:

```
130:   #
131:   # Debug output: append the EDK2 log to Samsung's sec_log (read /proc/last_kmsg).
132:   #
133:   SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf
134:
135:   UefiDecompressLib|MdePkg/Library/BaseUefiDecompressLib/BaseUefiDecompressLib.inf
136:   FdtLib|MdePkg/Library/BaseFdtLib/BaseFdtLib.inf
```

HAKIOSDIFF row R01 verbatim: `a71.dsc:133`
`SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/…` — override
removed by `a71pkg-windows-acpi`; SiliciumPkg default applies.
Dropper: `patches/a71pkg-windows-acpi.patch:7–14` deletes pristine
comment + line 133, inserts 4-line `# Windows variant (phase 3):
SecLogSerialPortLib and DeviceBootManagerLib overrides removed …`
comment. DEBUG default then `FrameBufferSerialPortLib` for all
modules (`SiliciumPkg.dsc.inc` DEBUG branch, R01TRACE §1). R01 is
SEC-linked (linked into SEC/DxeCore pre-GCD) with, per R01TRACE §4,
no modelled write-side path to GCD/Length values — restore is the
discriminator/remove-early-writer step, not a proven Length fix.

## 2. Patch rationale

`patches/a71pkg-seclog-restore.patch` (sha256 `962186cf…5e70`):

```
--- a/Platforms/Samsung/a71Pkg/a71.dsc
+++ b/Platforms/Samsung/a71Pkg/a71.dsc
@@ -134,3 +134,4 @@
+  SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf
 
   UefiDecompressLib|MdePkg/Library/BaseUefiDecompressLib/BaseUefiDecompressLib.inf
   FdtLib|MdePkg/Library/BaseFdtLib/BaseFdtLib.inf
```

- Target path relative to Mu tree root: `Platforms/Samsung/a71Pkg/a71.dsc`;
  applies as fd-build does (`patch --batch -p1 -d "$UEFI" -i …`,
  `fd-build-windows11.sh:166`). Naming/header follow stack precedent
  (`a71pkg-*.patch`, single-hunk as `memmap-heap-fix.patch`).
- One added line, verbatim pristine token, same `[LibraryClasses]`
  section, inserted immediately before blank line 134 — restoring
  pristine adjacency SerialPortLib → blank → UefiDecompressLib.
- Context minimal and common to both states (pristine and
  post-windows): blank/`UefiDecompressLib`/`FdtLib` lines 134–136 are
  identical in both (windows patch replaced 4 lines with 4), so the
  hunk anchors without the differing comment lines above. The
  windows-variant comment block therefore remains above the restored
  token (its "overrides removed" prose is stale; the token line is
  the operative DSC entry) — deliberate minimal-context trade-off.
- Direct-on-pristine yields token count 2 (pristine line + inserted
  duplicate): test-only artifact. Spec'd use is stack-after-windows
  only, where count is exactly 1. DEBUG `BaseDebugLibSerialPort`
  default is untouched (R01TRACE fix sketch).

## 3. Apply results (tmp copies of live a71.dsc/a71.fdf)

| Scenario | rc | Token count after |
|---|---|---|
| seclog-restore direct on pristine live copy | 0 | 2 (duplicate artifact, §2) |
| windows-acpi alone | 0 | 0 |
| windows-acpi → seclog-restore | 0, 0 | 1, adjacent before blank/UefiDecompressLib |
| windows-acpi → seclog-restore → mu-sister-sync | 0, 0, 0 | 1 |
| windows-acpi → mu-sister-sync → seclog-restore | 0, 0, 0 (hunk offset −1 @133) | 1 |
| seclog-restore → windows-acpi (reverse) | 0, **1** (windows hunk FAIL @127) | 2 |

Reverse order failing is expected and mandated against: order spec
is seclog-restore **after** windows-acpi. Logs:
`logs/phase-seclog-applytest.log`,
`logs/phase-seclog-stackorder.log`, `logs/phase-seclog-windowsctx.log`.

### Stack insertion spec (spec only — script NOT edited)

Insert as sub-step **1b** in `scripts/fd-build-windows11.sh`, right
after current step 1 (`apply_patch windows-acpi …`, line 179) and
before step 2 (`mu-sister-sync`, line 187) — sub-step precedent
8b/9b/9c. Exact line numbers kept (mu-first also applies, offset −1,
verified above, but 1b pairs restore with its dropper):

```
PATCH_SECLOG="$ROOT/patches/a71pkg-seclog-restore.patch"   # after line 67 PATCH=…
# 1b. SecLogSerialPortLib override restore … (SECLOG-AUDIT.md)
apply_patch seclog-restore "$PATCH_SECLOG" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
grep -q "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "seclog-restore: SecLogSerialPortLib token missing in a71.dsc"
```

## 4. Effect / photo-interpretation warning

With restore, DEBUG reroutes FrameBufferSerialPortLib → SecLogSerialPortLib for all modules (SecLog writes sec_log 0xA1600000 only if LOGM magic present, else silent).
Screen then shows only non-DEBUG ASSERT/console output; GCD DEBUG lines no longer appear on photo.
With restore, absence of GCD lines on screen ≠ GCD not reached — photo interpretation changes, sec_log readout required instead.

## 5. Harness

`scripts/test-seclog.py` (stdlib): pristine sha/line/comment,
dropper + restore patch tokens, tmp direct apply (rc0, token
present), windows→seclog (rc0/rc0, absent→count-1, adjacency),
windows→seclog→mu (all rc0, count 1); `--seed` flips
`SecLogSerialPortLib`→`SecLogSerialPortLiX` in a tmp patch copy →
present-exactly-once verify FAILs, production patch untouched, tmp
removed. Normal mode self-cleans its tmp workdirs.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-seclog.py` | PASS rc0 | `logs/phase-seclog-harness.log` |
| `python3 scripts/test-seclog.py --seed` | FAIL rc1 as required | `logs/phase-seclog-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-seclog-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-seclog/`; deleted before finish (clone
gone), verified absent (`logs/phase-seclog-cleanup.log`), harness
re-run PASS post-cleanup. No other paths written besides this
audit, the patch, the harness, and `logs/phase-seclog-*.log`.
