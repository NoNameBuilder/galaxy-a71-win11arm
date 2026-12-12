# DEVSESS1-AUDIT — NEXT device-session exact sequence spec (static only)

Lane DEVSESS1. Static consolidation only: NO heimdall execution, NO
device execution, NO flashing, NO builds, NO emulation/QEMU in this
lane. This file specs the next main-agent + user session; it runs
nothing on a device by itself.

Sources read: `PITGATE1-AUDIT.md` (GO/STOP table, parser contract
§1.1/§3), `WEBPIT3-AUDIT.md` (`APPLICABLE-4096`, BOOT `67108864` B
exact-device web), `TEST-GUIDE.md:522-530` gate lines,
`BISECT-PROTOCOL.md` stages + artifact order (bisect first
`1517568` B, pristine class-A `1488896` B), `PHOTO-INTAKE.md` fields
+ discriminators (`MemoryBaseAddress=` line, SEC 1-line vs DXE
47-line per HANGSYNTH audits), `PHONE-READY.md` user steps,
`acpi/HANGSYNTH24-AUDIT.md` DEVICE-GATE §3/§6,
`scripts/pit-parse.py` (arithmetic source).

## Verdict in one line

Next session flashes bisect first, one img per session-stop, and
only on a fresh same-session measured dump: positive
`heimdall detect`, print-pit rc 0, pit-parse rc 0, stated
`F = 4096` (`APPLICABLE-4096`) next to `parsed_int`, and measured
`BOOT_bytes ≥ img size`; every other state is STOP.

## 0. Preconditions (tokens)

- Model SM-A715F only, battery ≥50%, USB data cable (not
  charge-only) directly into the computer, bootloader already
  unlocked (`BISECT-PROTOCOL.md` Safety; `PHONE-READY.md:5,24-25`).
- If the phone still shows the old FD10 assert screen, Stage 0
  photo first, no power-cycle (`PHONE-READY.md:9-13`); do not
  reflash boot10/boot11 to recreate it.
- User action — power off fully: hold Volume Down + Power until
  off; if hung/stuck, ~10 s until power-off/force-reboot
  (`PHONE-READY.md:17-19`).
- User action — Download Mode: hold Volume Down + Power until
  the blue Download Mode screen showing model SM-A715F
  (`PHONE-READY.md:20-22`). Alt entry (agent, from recovery
  only): `adb reboot download`, then continue only on the blue
  SM-A715F Download screen (`PHONE-READY.md:23`). Any other
  screen (fastboot/black screen/other) → STOP, tell the agent.
- User plugs USB, tells agent "ready" (`PHONE-READY.md:24-25`).
- Tool sanity (agent, before detect): `adb --version` and
  `heimdall version` must answer (`PHONE-READY.md:27`).
  `adb absent expected` token: once the phone is in Download
  Mode an absent/empty adb device listing is expected — the adb
  binary answering (`adb --version`) is tool sanity only; an
  adb device absent in Download Mode is neither GO nor STOP.
  The device gate is `heimdall detect` positive (below).
- `heimdall detect` rc token: continue only on a positive
  detect (`PHONE-READY.md:28,45`); rc≠0 / no device → STOP (§6).
- Sha verify (agent): `sha256sum out/Mu-a71-boot-bisect.img`
  must equal
  `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
  (1517568 B) else STOP, do not flash (`PHONE-READY.md:27`).
  General rule: verify the chosen candidate's sha/size against
  the `BISECT-PROTOCOL.md` Artifacts table; stop on mismatch.

## 1. Capture (same session, before any flash)

Fresh file, never reuse an old pit file. Exact literal, from
the project root (`PITGATE1-AUDIT.md` §1.2 step 6;
`BISECT-PROTOCOL.md:191-194`; `PHONE-READY.md:29`):

```bash
heimdall print-pit > tmp/phase-flash-pit.txt
```

Gate G2, verbatim (`BISECT-PROTOCOL.md:197`, `TEST-GUIDE.md:513`,
`PHONE-READY.md:30`):

> Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt`
> containing `--- Entry #` lines before pit-parse. On rc≠0 or
> empty file: stop, report exact heimdall output, do not flash.

## 2. Parse/gate + BOOT_bytes arithmetic

Exact literal (`BISECT-PROTOCOL.md:200`; `TEST-GUIDE.md:516`):

```bash
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

Parser rc contract (`scripts/pit-parse.py:153-175`;
`PITPARSE5-AUDIT.md` via `PITGATE1-AUDIT.md` §3): rc 0 found —
prints `BOOT raw_token={raw_tok} parsed_int={value}`; rc 2 not
found — `BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int`.

### 2.1 `parsed_int` semantics — parser emits raw int, operator computes bytes

No invention. `PITGATE1-AUDIT.md` §1.1, quoted:

> The parser performs **no multiplication and no unit
> conversion**.

Verbatim evidence (`scripts/pit-parse.py`):

- `labelled_int` (`:57-76`): for a `Partition Block Count:` line
  it returns the first integer token after the colon **verbatim**;
  for `Partition Block Size/Count: <bs> / <bc>` it returns the
  2nd int; a `block size` line alone returns `None` — comment at
  `:69`: `# block size (e.g. 512) is not partition size`;
  `(Obsolete)` size lines are excluded (`:60-61`).
- Success output (`:170-171`):
  `BOOT raw_token={raw_tok} parsed_int={value}` — the integer
  token as printed, no `×`, no unit conversion, no bytes suffix.

So `parsed_int` is the raw BOOT block-count integer exactly as
printed in the dump. It is **not** bytes. The byte value is
computed by the operator and stated next to `parsed_int`
before the ≤ compare (G3, `BISECT-PROTOCOL.md:206`,
`TEST-GUIDE.md:520`, `PHONE-READY.md:33`):

```text
BOOT_bytes = parsed_int × F        (F = stated unit→bytes factor)
GO  iff  BOOT_bytes ≥ img_size     (equivalently: img_size ≤ BOOT_bytes)
```

### 2.2 `F = 4096` — `APPLICABLE-4096` token

`WEBPIT3-AUDIT.md` verdict `APPLICABLE-4096`: samloader-rs
Device Type `8` = UFS, sector size 4096 B (`8 => Self::UFS`,
`DeviceType::UFS => 4096`); SM-A715F storage is UFS 2.1; the
web S1 BOOT entry carries Device Type `8` with block count
`16384`. The 512B S-LK header condition is Exynos-derived
(lk3rd), not established for SM7150. Heimdall libpit prints no
block-size field, so `F` comes from the stated rule, applied
only when the measured dump's BOOT entry shows Device Type `8`
and `parsed_int` is that entry's block count. If the dump
lacks Device Type `8`, or any raw field (`Device Type:`,
`Partition Block Size/Offset:`, `Partition Block Count:`,
`Partition Name: BOOT`) differs from the web S1 entry, the web
arithmetic is void and `F` is unknown → STOP (`WEBPIT3-AUDIT.md`
§5; `PITGATE1-AUDIT.md` §1.1).

Expected web arithmetic (not the gate — measured dump governs,
§3): `16384 × 4096 = 67108864` B. If the device dump prints
`Partition Block Count: 16384`, the parser emits
`parsed_int=16384` and the operator states
`BOOT_bytes = 16384 × 4096 = 67108864` next to it. The parser
itself never emits `67108864`.

Gate line, verbatim everywhere:
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`
(`TEST-GUIDE.md:521`; `PHONE-READY.md:34`.)

## 3. GO/STOP per candidate vs MEASURED `BOOT_bytes`

`GO*` = size-GO only; the candidate's `BISECT-PROTOCOL.md`
branch/photo gate must also pass — size-GO alone never unlocks
a branch (`TEST-GUIDE.md:526`). STOP = do not flash that img
this session. Sizes verbatim from `BISECT-PROTOCOL.md` Artifacts
table / `TEST-GUIDE.md` Boot image assets.

| Candidate img | Size | Size-GO iff (measured) |
|---|---:|---|
| `out/Mu-a71-boot-pristine.img` (class-A only) | 1488896 B | `BOOT_bytes ≥ 1488896` |
| `out/Mu-a71-boot-bisect.img` (Stage 1 — first flash) | 1517568 B | `BOOT_bytes ≥ 1517568` |
| `out/Mu-a71-boot10.img` (proven-fit class, context) | 1533952 B | `BOOT_bytes ≥ 1533952` |
| `out/Mu-a71-boot-seclog.img` (class-A1 only) | 1542144 B | `BOOT_bytes ≥ 1542144` |
| 1564672 group: `boot12-fd12` / `r08rev` / `r11rev` / `r09rev` / boot11 class | 1564672 B | `BOOT_bytes ≥ 1564672` else STOP (`PIT-BOOT-OVERSIZE`) |

- Web expected `BOOT_bytes = 67108864` (16384×4096,
  `APPLICABLE-4096`, `TEST-GUIDE.md:527-530`) clears every
  threshold; rejected 512B candidate
  `16384 × 512 = 8388608` B also clears, noted rejected.
- **Measured dump governs.** `BOOT_bytes` unknown (parser rc2,
  print-pit rc≠0, no positive detect, `F` unstated) → STOP all
  (`TEST-GUIDE.md:523`). The web `67108864` is never a flash
  input; flash needs the fresh same-session dump of §1–§2
  (`TEST-GUIDE.md:530`: flash gate STOP pending same-session
  device print-pit; web PIT is not a device dump).
- 1564672 B images are `⚠ oversize` vs the 1533952 B proven-fit
  boot10 class until measured `BOOT_bytes ≥ 1564672` proves fit
  (`PITGATE1-AUDIT.md` §1.2 step 8, §2).

## 4. Flash order — bisect first, one img per session step

Order is protocol order, not pure size order: bisect
1517568 B flashes first (Stage 1 always first,
`BISECT-PROTOCOL.md` Stage 1); pristine 1488896 B is smaller
but conditional on FD2 class A only — do not flash it first by
size alone (`PITGATE1-AUDIT.md` §2 notes;
`acpi/HANGSYNTH24-AUDIT.md` §3/§6).

First flash, exact literal token, from the project root
(`BISECT-PROTOCOL.md:221`; `PHONE-READY.md:35`):

```bash
heimdall flash --BOOT out/Mu-a71-boot-bisect.img
```

Gate: bisect img 1517568 B must be ≤ measured BOOT size else
STOP — do not flash (same-session print-pit/pit-parse).
Require rc 0 / `BOOT upload successful`; on any failure stop,
photograph, report exact host output, do not retry blindly.

Downstream order (each step = fresh session §§0–3, one flash,
stop + report between stages; never reuse a prior pit file):

1. Stage 1 bisect (above) → outcome class (§5).
2. Outcome A → Stage 1.5 pristine `heimdall flash --BOOT out/Mu-a71-boot-pristine.img` (1488896 B, class A only); outcome A1 → seclog `heimdall flash --BOOT out/Mu-a71-boot-seclog.img` (1542144 B, class A1 only).
3. Outcome B → Stage 2 boot11, then Stage 3 outcome-B memmaprev → B1 splits `R08→R11→R09` (`r08rev`/`r11rev`/`r09rev`, 1564672 group); FD12 canonical `heimdall flash --BOOT out/Mu-a71-boot12-fd12.img` is a separate Stage-3 late candidate, not immediate next flash.

## 5. Boot + photo

No reboot command and no power key press to reboot: after
`BOOT upload successful` run no reboot command — the phone
reboots itself (`BISECT-PROTOCOL.md:228`, G1 verbatim):

> After `BOOT upload successful`, run no reboot command: the
> phone reboots itself. Wait for freeze or UI; if neither
> appears within <TIMEOUT TBD by protocol owner>, stop,
> photograph whatever is on screen, report 'no freeze/UI
> within timeout' + exact flash output. Do not unplug/replug
> before the photo unless told.

Photo rule: photograph ALL text — whole screen top to bottom
in focus as soon as it freezes, no crop; bottom lines matter
most (`BISECT-PROTOCOL.md:97-104`; `PHONE-READY.md:36-40`).
Then fill one `PHOTO-INTAKE.md` form per flash + boot and send
photo + form + exact host outputs.

`PHOTO-INTAKE.md` fields to fill (verbatim set):

- §1 Flash record: date/time; img flashed (name + sha-prefix);
  BOOT size from pit-parse (or `BOOT-SIZE-NOT-FOUND`); heimdall
  rc + `BOOT upload successful` yes/no; img size ≤ BOOT size
  checked yes/no/not-checked.
- §2 Screen transcription: exact first line; exact last line;
  any ASSERT line verbatim; `MemoryBaseAddress=` line no/yes
  verbatim; `Exception at` line no/yes verbatim; screen blank
  or frozen; blank lines before last line.
- §3 Outcome class: exactly one of (A)/(B)/(C)/(D).
- §5 Stage-3 sub-branch verbatim (A1/A2/A1a/A1b/B1/B2 +
  R08/R11/R09 split next-step) after the outcome class.

Discriminators:

- `MemoryBaseAddress` discriminator: `DxeMain:
  MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒ both
  GCD stages passed, earliest full-pass proof
  (`BISECT-PROTOCOL.md:124-126`; `PHOTO-INTAKE.md:18,26`).
  Absent ≠ not reached on seclog (SecLog routing; sec_log
  readout required, `BISECT-PROTOCOL.md` seclog branch).
- SEC-vs-DXE discriminator (`PHOTO-INTAKE.md:21`): 1-line
  `Exception at` only = SEC era; ~47-line dump ending ASSERT
  = DXE era. Transcribe `Exception at` verbatim either way.
- Hang recovery (only after the photo): hold Volume Down +
  Power ~10 s (VolDn+Power for 10 seconds) until power-off
  (`PHONE-READY.md:46-47`; `BISECT-PROTOCOL.md` Stage 1 step 8).
  STOP and report before any next candidate.

## 6. Abort branches (all: STOP — do not flash)

| Branch | Trigger | Action |
|---|---|---|
| Parser rc2 | `BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int` | **No flash this session.** Record raw `tmp/phase-flash-pit.txt` + exact parser output (eyeball for the report only; eyeball alone does not unlock a flash — GO needs fresh same-session capture, parser rc 0 + stated `F`, `PITGATE1-AUDIT.md` §3) |
| heimdall rc≠0 | `heimdall detect` no positive detect; print-pit rc≠0 / empty / no `--- Entry #`; flash rc≠0 or no `BOOT upload successful` | Stop, report exact heimdall output, do not flash / do not run pit-parse as a gate pass; on flash failure photograph whatever the phone shows; do not retry blindly |
| Oversize STOP | measured `BOOT_bytes < img size` (1564672 group: `PIT-BOOT-OVERSIZE`) | Do not flash that img this session; smaller branch-GO candidate only if it independently clears its §3 threshold |
| `F` unknown | raw BOOT unit/Device Type unstated or differing from web S1 entry | Stop — do not flash on an unstated conversion; record both raw numbers |
| Sha/size mismatch | §0 verify vs Artifacts table | Stop and report — do not flash |
| No Download screen / no freeze-UI | other screen shown; neither freeze nor UI within timeout | Stop; photograph screen as-is where applicable; report exact outputs; do not unplug/replug before the photo unless told |

## 7. Harness

- `scripts/test-devsess1.py` (stdlib only, `nice -n 10` ≤60 s):
  asserts tokens in this audit — `67108864`, `1517568`,
  `1488896`, `1533952`, `1542144`, `1564672`, `16384`,
  `APPLICABLE-4096`, `BOOT_bytes = parsed_int × F`,
  `parsed_int`, `BOOT-SIZE-NOT-FOUND`, `exit 2`,
  `PIT-BOOT-OVERSIZE`, all three command literals
  (`heimdall print-pit > tmp/phase-flash-pit.txt`,
  `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`,
  `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`),
  `heimdall detect`, `adb absent expected`, `MemoryBaseAddress=`,
  `Exception at`, `SEC era`, `DXE era`, `VolDn+Power`, `~10 s`,
  `BOOT upload successful`, `no reboot command`,
  `do not flash on an unstated conversion`. Scratch only
  `tmp/phase-devsess1/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into
  `tmp/phase-devsess1/`, flips token `67108864` → `67108865`
  in the copy, runs the same asserts against the copy → FAIL
  rc1 expected; production audit untouched.
- Logs: `logs/phase-devsess1-harness.log` (PASS rc0),
  `logs/phase-devsess1-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns and `logs/phase-devsess1-cleanup.log`
  (scratch absent).

Deliverables only: this audit (`DEVSESS1-AUDIT.md`),
`scripts/test-devsess1.py`, `logs/phase-devsess1-*.log`.
No heimdall execution, no device ops, no git ops in this lane.
