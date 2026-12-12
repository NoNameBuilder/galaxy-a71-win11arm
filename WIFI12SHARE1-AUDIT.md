# WIFI12SHARE1 audit — qcpil7150.sys share-subsystem full run + deep window (phase-wifi12share1)

Lane WIFI12SHARE1. Python stdlib strings only (ASCII `[\x20-\x7e]{4,}`
primary, UTF-16LE `(?:[\x20-\x7e]\x00){4,}` cross-check, WIFI11SYS1/
WIFI7PIL1/WIFI10SHMTAIL1 method), `nice -n 10`, ≤30s/run. No builds, no
device, no network, no QEMU, no disassemblers. Binary read-only (sha
spot-checked live + harness, identical). Scratch only
`tmp/phase-wifi12share1/` (seed copy, removed, verified absent). Evidence
read first: `WIFI11SYS1-AUDIT.md` (sys path/sha/size below, 5×
`for image %s` run-starts @`0x1ab48`,`0x1abb0`,`0x1ac00`,`0x1ac70`,
`0x1ace8`, `TZ processor ID: %d` ×2 in same cluster, share line quoted
truncated in §2/§3 there), `WIFI7PIL1-AUDIT.md` (sys PIL windows
@`0x25f18` etc, format cluster @`0x1ac00`, subsystem table @`0x1cf98`),
`WIFI10SHMTAIL1-AUDIT.md` (exe-side tail: every `%s` there is the leading
`'%s: '` log prefix, proc = `0x%llx`/`0x%x`, no image-as-`%s`).
Harness: `scripts/test-wifi12share1.py`.
Logs: `logs/phase-wifi12share1-*.log`.

## Verdict (answer first)

**WIFI12SHARE-FULLRUN-NAMED** (verbatim full run §1 + 13-run table §2).
Sys binary live size/sha **MATCH** WIFI11SYS1/WIFI7PIL1 (180496 B,
`5d760a69…50826`, §1). The `Request to share…` string is one complete
82-byte ASCII run `@0x1ace8–0x1ad3a` (exclusive end), verbatim:
`'%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s'`
(two spaces before `for`, sic; `%s` prefix + `0x%X` status + trailing
image `%s`; **no** proc `%d` in this line). Deep window
`[0x1aa48, 0x1aee8]` (13 runs, §2): `for image %s` ×5 (incl. TZ-id ×2),
other ×8, subsystem-name literals ×0 in-window — `%s` image argument has
**no adjacent literal candidate** in the window (§3); binary-wide name
table sits far away @`0x1cf98`+.

Offset convention (load-bearing): WIFI11SYS1's `0x1ace8` is the **run
start**. The substring `for image %s` inside this run sits at `0x1ad2e`
(run-start +`0x46`). Substring offsets binary-wide:
`0x1ab9b`, `0x1abf1`, `0x1ac5b`, `0x1acd7`, `0x1ad2e`.

## 1. Binary + full run containing @0x1ace8 (live, exact)

| Binary (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys` | 180496 | `5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826` |

Full printable run (ASCII `[\x20-\x7e]{4,}`, expanded until non-printable
in both directions — not a ±128B window slice):

```
start  0x1ace8   (byte before: 0x00)
end    0x1ad3a   (exclusive; last char @0x1ad39, byte after: 0x0a)
length 82 B      (512B cap NOT hit — run terminated, quoted complete)
'%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s'
```

Formats in run, in order: `%s` (leading log prefix), `0x%X` (status),
`%s` (trailing image name). `%d` ×0, `%llx` ×0 in this run. Contrast
exe-side (WIFI10SHMTAIL1 §4): there `%s` is prefix-only and proc is
`0x%llx`; here the second `%s` is the image parameter and there is no
proc token at all in the share line.

## 2. Deep window `[0x1ab48-256, 0x1ace8+512]` = `[0x1aa48, 0x1aee8]` — 13 runs

Window rule (WIFI11SYS1 method): ASCII runs whose **start** offset lies
in the inclusive range. 13 runs (≤40), all ASCII; UTF-16LE runs in range
×0. Classes: `for-image` = contains exact `for image %s`; `TZ-id` =
contains `TZ processor ID: %d` (subset of for-image, labelled TZ-id);
`subsystem-name` = bare name literal (`MODEM`/`ADSP`/`WCNSS`/…);
`other` = everything else (incl. `for image with GUID` lines with no
`%s`).

```
0x1aa70-0x1aad2 len98  other        'status: 0x%x, Results[0]: 0x%I64X, Results[1]: 0x%I64X, Results[2]: 0x%I64X, Results[3]: 0x%I64X, '
0x1aad8-0x1ab3a len98  other        'Successfully intiated call to unlock XPU protected memory for image with GUID (partial): %X failed'
0x1ab48-0x1aba7 len95  for-image    '%s: Error: Tree initialization for ELF file authentication failed with status 0x%X for image %s'
0x1abb0-0x1abfd len77  for-image    '%s: Error: Tree ELF image authentication failed with status 0x%X for image %s'
0x1ac00-0x1ac67 len103 TZ-id        '%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'
0x1ac70-0x1ace3 len115 TZ-id        '%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'
0x1ace8-0x1ad3a len82  for-image    '%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s'
0x1ad40-0x1ad5c len28  other        'Entered SetMemoryProtection.'
0x1ad60-0x1adc1 len97  other        'Warning: Enabling memory protection is not supported for memory region associated with the image.'
0x1adc8-0x1adf8 len48  other        'GetImageInfo returned NULL for image info struct'
0x1ae00-0x1ae5e len94  other        'Warning: Unable to unlock the memory region associated with the image with GUID (partial): %X.'
0x1ae60-0x1aea6 len70  other        'Successfully unlocked memory region for image with GUID (partial): %X.'
0x1aea8-0x1aefa len82  other        'Warning: Memory protection has not been enabled for image with GUID (partial): %X.'
```

Note trailing space in `0x1aa70` run and `intiated` sic @`0x1aad8` —
both verbatim. Class counts (primary label): for-image-only ×3
(`0x1ab48`, `0x1abb0`, `0x1ace8`), TZ-id ×2 (`0x1ac00`, `0x1ac70`),
subsystem-name literals ×0, other ×8. Inclusive `for image %s` runs ×5.

Window edges exact: preceding run `0x1aa20 'Call to unlock XPU protected memory for image with GUID (partial): %X failed'`
starts `0x28` before window start (extends into range, excluded by
start rule); next run `0x1af00 'Warning: Unable to locate the image info for image with GUID (partial): %X.'`
starts `0x18` past window end.

## 3. Name-param origin evidence in window

- **Trailing image `%s`** (param candidate): in all 5 for-image runs the
  image name is the final format parameter after `for image ` — the run
  ends at `%s`, no literal filename follows (`.mbn` ×0 binary-wide,
  WIFI11SYS1 §1). Leading `%s:` is the log prefix (same shape as exe
  WIFI10 tail). So sys strings show *where* the name enters (caller-
  supplied `%s` arg), never its value.
- **Adjacent candidate strings: ×0.** No run in `[0x1aa48, 0x1aee8]` is a
  bare subsystem/image name — all 13 are sentences/format lines
  containing spaces. Subsystem-name literals binary-wide live only in
  the table @`0x1cf98` (`MODEM`, `0x1cfa8 ADSP`, `0x1cfb8 WCNSS`,
  `0x1cfc8 VENUS`, `0x1cfd8 SLPI`, `0x1cfe8 GFXSUC`, `0x1d008 CDSP`,
  `0x1d018 SPSS`), i.e. `0x22b0` past the share run start — outside this
  window (WIFI7PIL1 §2a). Word `subsystem` in-window ×3 is generic
  (`subsystem memory`, §2 lines `0x1ac00`/`0x1ac70`/`0x1ace8`), not a name.
- **Proc-id `%d` neighbours** (exact, adjacent siblings of target):
  `0x1ac00 '%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'`
  and `0x1ac70 '%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'`
  — the two immediate predecessor runs. Target share line itself carries
  no `%d` (§1): proc is absent from its format, image `%s` is its only
  name parameter besides status.

Reading (strings only): five sibling `Error:` formats share the
trailing-image-`%s` shape; only unlock/define carry `TZ processor ID: %d`.
Nothing in-window supplies the `%s` value — origin is runtime/caller,
not a neighbouring literal. Cross-ref far cluster unchanged:
`PIL-TZ Interface published` @`0x25f18` (WIFI7PIL1 §2a), not evidence
about this call's argument.

## 4. Harness

`scripts/test-wifi12share1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
sys size+sha pin (MATCH, 180496 B /
`5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826`);
full-run asserts (start `0x1ace8`, exclusive end `0x1ad3a`, len 82 <512
cap, bytes before `0x00`/after `0x0a`, verbatim text, formats
`[%s,%X,%s]`, `%d`×0, substring @`0x1ad2e`); `for image %s` substring
×5 + run-start ×5 relocation; deep-window exact 13-run equality
`[0x1aa48,0x1aee8]` with per-run class counts (for-image-only 3 /
TZ-id 2 / subsystem-name 0 / other 8), UTF-16LE ×0 in window, edge
neighbours @`0x1aa20`/`0x1af00`; §3 asserts (no bare name run in window,
binary-wide name table @`0x1cf98`–`0x1d018`, both TZ `%d` lines verbatim);
this audit's tokens (verdict **WIFI12SHARE-FULLRUN-NAMED**, sha, full run).
`--seed` copies this audit into `tmp/phase-wifi12share1/`, flips
`for image %s` → `for image %z` in the copy → token check must FAIL rc1
(expected). Scratch removed on exit in all modes; normal mode asserts
scratch absent. Logs: `logs/phase-wifi12share1-census.log` (pre-parse
sha + full run/window, read-only), `logs/phase-wifi12share1-harness.log`
(PASS rc0), `logs/phase-wifi12share1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi12share1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
