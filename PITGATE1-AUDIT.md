# PITGATE1-AUDIT — pre-flash PIT-size gate + device-session sequence SPEC (static only)

Lane PITGATE1. Static synthesis only: NO heimdall execution, NO device
operations, NO builds, NO emulation/QEMU in this lane. This file specs
the next main-agent + user session; it flashes nothing by itself.

Sources read: `BISECT-PROTOCOL.md` Stages 0–1 (pit-parse wiring,
BOOT-size gate, G1–G3 landed lines), `TEST-GUIDE.md` GUIDE2 pit block
+ Boot image assets table, `PITPARSE5-AUDIT.md` (parser exit contract),
`HEIMBIN-AUDIT.md` (v2.2.2 print-pit format literals), `scripts/pit-parse.py`
(arithmetic source, quoted §1.1), `RELEASE12-AUDIT.md` (`G2-NOT-LANDED`
+ `PIT-BOOT-OVERSIZE` tokens), `PHONE-READY.md` (user steps + agent
command list).

## Verdict in one line

GO requires, in one fresh same session: positive `heimdall detect`,
print-pit rc 0, pit-parse rc 0, AND a stated unit→bytes conversion
next to `parsed_int` proving `img size ≤ BOOT bytes`; every other
state is STOP — do not flash.

## 1. Exact sequence spec

### 1.1 BOOT-size arithmetic — exactly as the parser defines it (no invention)

The parser performs **no multiplication and no unit conversion**.
Verbatim evidence (`scripts/pit-parse.py`):

- `labelled_int` (`scripts/pit-parse.py:57-76`): for a
  `Partition Block Count:` line it returns the first integer token
  after the colon **verbatim**; for
  `Partition Block Size/Count: <bs> / <bc>` it returns the 2nd int;
  a `block size` line alone returns `None` — comment at :69:
  `# block size (e.g. 512) is not partition size`; `(Obsolete)` size
  lines are excluded (:60-61).
- `LARGE = 1000  # ponytail: skips ids/block-size 512; labelled counts bypass`
  (`scripts/pit-parse.py:29`).
- Success output (`scripts/pit-parse.py:170-171`):
  `BOOT raw_token={raw_tok} parsed_int={value}` — the integer token as
  printed, no `×`, no unit ignored, no bytes suffix.

So `parsed_int` is the raw integer from the raw BOOT entry. There is
**no parser-defined `×512`**. `HEIMBIN-AUDIT.md` §2–§3 confirms the
local `/usr/bin/heimdall` v2.2.2 binary contains
`Partition Block Count: %d` before `Partition Name: %s`, and
`Partition Block Size/Offset: %d` elsewhere (offset 92272, isolated;
runtime position unproven, §3 caveat) — presence of a block-size
literal in the binary does not make the parser multiply by it.

Conversion to bytes is the operator's stated step, per landed G3
(`BISECT-PROTOCOL.md:206`, `TEST-GUIDE.md:520`, `PHONE-READY.md:33`):

> Record BOOT size with its unit exactly as printed in the raw
> `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to
> bytes (if any) next to `parsed_int` before the ≤ compare. If unit
> is unclear, eyeball the raw BOOT size line and record both numbers;
> do not flash on an unstated conversion.

PITGATE1 arithmetic, stated once:

```text
BOOT_bytes = parsed_int × F        (F = stated unit→bytes factor)
GO  iff  BOOT_bytes ≥ img_size     (equivalently: img_size ≤ BOOT_bytes)
```

- `F = 1` only if the raw BOOT entry unit is bytes.
- `F = <raw block size in bytes>` only if the raw BOOT entry unit is
  blocks AND states its block size (`×512` is therefore permissible
  only when the raw entry itself states a 512 B block size — it is
  never assumed from the parser).
- Raw unit or block size unstated/unclear → `F` unknown → STOP.

### 1.2 Numbered session sequence

Preconditions (user, before Download Mode): model SM-A715F only,
battery ≥50%, USB data cable (not charge-only) directly into the
computer, bootloader already unlocked (`BISECT-PROTOCOL.md` Safety;
`PHONE-READY.md:5,24-25`). If the phone still shows the old FD10
assert screen, Stage 0 photo-or-skipped first (`BISECT-PROTOCOL.md`
Stage 0; `PHONE-READY.md:9-13`) — do not reflash boot10/boot11 to
recreate it.

1. **User powers off fully:** hold Volume Down + Power until off;
   if hung/stuck, ~10 s until power-off/force-reboot
   (`PHONE-READY.md:17-19`).
2. **User enters Download Mode:** hold Volume Down + Power until
   the blue Download Mode screen showing model SM-A715F
   (`PHONE-READY.md:20-22`). Alt entry (agent, from recovery only):
   `adb reboot download`, then continue only on the blue SM-A715F
   Download screen (`PHONE-READY.md:23`). Any other screen
   (fastboot/black screen/other) → STOP, tell the agent.
3. **User plugs USB, tells agent "ready"** (`PHONE-READY.md:24-25`).
4. **Main agent tool sanity + sha verify (before detect):**
   `adb --version` and `heimdall version` must answer
   (`PHONE-READY.md:27`); then
   `sha256sum out/Mu-a71-boot-bisect.img` must equal
   `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
   (1517568 B) else STOP, do not flash (`PHONE-READY.md:27`).
   General rule: verify the chosen candidate's sha/size against the
   `BISECT-PROTOCOL.md` Artifacts table / `TEST-GUIDE.md` assets
   table; stop on any mismatch.
5. **Main agent detect:** `heimdall detect` — continue only on a
   positive detect (`PHONE-READY.md:28,45`).
6. **Main agent PIT capture (same session, before any flash; fresh
   file, never reuse an old pit file):**
   `heimdall print-pit > tmp/phase-flash-pit.txt`
   (`PHONE-READY.md:29`; `BISECT-PROTOCOL.md:191-194`).
   Landed G2 gate, verbatim (`BISECT-PROTOCOL.md:197`,
   `TEST-GUIDE.md:513`, `PHONE-READY.md:30`):

   > Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt`
   > containing `--- Entry #` lines before pit-parse. On rc≠0 or
   > empty file: stop, report exact heimdall output, do not flash.

7. **Main agent parse:** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`
   (`BISECT-PROTOCOL.md:200`). Parser is entry-aware: multi-entry
   output, `Partition Block Count:` before `Partition Name:`, BOOT
   one entry among many (`BISECT-PROTOCOL.md:203-205`;
   `HEIMBIN-AUDIT.md` §2–§3). Record the output line verbatim:
   `BOOT raw_token=... parsed_int=...` on success (rc 0).
8. **Main agent BOOT-bytes + GO/STOP compare:** record BOOT size
   with its unit exactly as printed in the raw BOOT entry; state
   `F` and `BOOT_bytes = parsed_int × F` next to `parsed_int`
   before the ≤ compare (G3, §1.1). Then per candidate:

   | Candidate img | Size | Size-GO threshold |
   |---|---:|---|
   | `out/Mu-a71-boot-pristine.img` | 1488896 B | `BOOT_bytes ≥ 1488896` |
   | `out/Mu-a71-boot-bisect.img` (Stage 1, first flash) | 1517568 B | `BOOT_bytes ≥ 1517568` |
   | `out/Mu-a71-boot10.img` (proven-fit class) | 1533952 B | `BOOT_bytes ≥ 1533952` |
   | `out/Mu-a71-boot-seclog.img` | 1542144 B | `BOOT_bytes ≥ 1542144` |
   | `out/Mu-a71-boot12-fd12.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` (also boot12/boot11/memmaprev class) | 1564672 B | `BOOT_bytes ≥ 1564672` |

   Sizes verbatim from `TEST-GUIDE.md` Boot image assets
   (:633-645) / `BISECT-PROTOCOL.md` Artifacts table (:17-27).
   boot10 1533952 B is the proven-fit reference size (flashed rc 0
   historically, `×2` per lane input; assets table marks it
   "proven-fit size class", `TEST-GUIDE.md:639`); every 1564672 B
   image carries `⚠ oversize` vs that class (`TEST-GUIDE.md:642-645,648-650`):
   fit is **not** claimed for 1564672 B until step 8 proves
   `BOOT_bytes ≥ 1564672`. Gate line, verbatim everywhere:
   `Gate: image size must be ≤ BOOT size else STOP — do not flash.`
9. **Flash (only on size-GO AND the candidate's branch/photo gate —
   size-GO alone never unlocks a branch; one flash, then stop and
   report before the next):** exact literal per candidate, from the
   project root — bisect `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`;
   pristine (only if FD2 class A) `heimdall flash --BOOT out/Mu-a71-boot-pristine.img`;
   seclog (only if FD2 class A1) `heimdall flash --BOOT out/Mu-a71-boot-seclog.img`;
   boot12-fd12 `heimdall flash --BOOT out/Mu-a71-boot12-fd12.img`;
   r09rev `heimdall flash --BOOT out/Mu-a71-boot-r09rev.img`;
   r08rev `heimdall flash --BOOT out/Mu-a71-boot-r08rev.img`;
   r11rev `heimdall flash --BOOT out/Mu-a71-boot-r11rev.img`
   (boot10 context literal `heimdall flash --BOOT out/Mu-a71-boot10.img`
   is **not** a Stage-0 recreation step). Require rc 0 /
   `BOOT upload successful`; on any failure stop, photograph,
   report exact host output, do not retry blindly.
10. **Boot + photo (§1.3):** no reboot command; phone reboots
    itself; photograph whole screen at freeze; fill
    `PHOTO-INTAKE.md` (one form per flash + boot) and send photo +
    form + exact host outputs; agent transcribes all visible lines
    (hex verbatim, last line first) and records the outcome class.
    Power off VolDn+Power ~10 s only after the photo. STOP and
    report before any next candidate.
11. **Next candidate = fresh session:** repeat steps 4–10 (new
    detect, new same-session print-pit to
    `tmp/phase-flash-pit.txt`, new parse, new compare) — never
    reuse a prior session's pit file for a later flash.

### 1.3 Boot + photo lines (landed G1, verbatim)

> After `BOOT upload successful`, run no reboot command: the phone
> reboots itself. Wait for freeze or UI; if neither appears within
> <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on
> screen, report 'no freeze/UI within timeout' + exact flash
> output. Do not unplug/replug before the photo unless told.

(`BISECT-PROTOCOL.md:228`, `TEST-GUIDE.md:491`, `PHONE-READY.md:39`.)
Photo rule: whole screen top-to-bottom in focus as soon as it
freezes, no crop, bottom lines matter most
(`BISECT-PROTOCOL.md:97-104`; `PHONE-READY.md:36-40`).

## 2. Decision table — BOOT_bytes band → allowed action per img

`GO*` = size-GO only; the candidate's `BISECT-PROTOCOL.md`
branch/photo gate and steps 4–7 of §1.2 must also pass. STOP =
do not flash that img in this session.

| Candidate img (size) | BOOT_bytes unknown | BOOT_bytes < 1564672 | BOOT_bytes ≥ 1564672 |
|---|---|---|---|
| pristine 1488896 B (FD2 class A only) | STOP | GO* iff `BOOT_bytes ≥ 1488896` | GO* |
| bisect 1517568 B (Stage 1 — first flash, smallest first-flash candidate) | STOP | GO* iff `BOOT_bytes ≥ 1517568` | GO* |
| boot10 1533952 B (proven-fit class, context) | STOP | GO* iff `BOOT_bytes ≥ 1533952` | GO* |
| seclog 1542144 B (FD2 class A1 only) | STOP | GO* iff `BOOT_bytes ≥ 1542144` | GO* |
| boot12-fd12 / r09rev / r08rev / r11rev 1564672 B (⚠ oversize class) | STOP (`PIT-BOOT-OVERSIZE`) | STOP (`PIT-BOOT-OVERSIZE`) | GO* |

Notes:

- Unknown = parser rc2, print-pit rc≠0, no positive detect, or raw
  unit/block-size unstated (`F` unknown, §1.1) → STOP all (§3).
- Order is protocol order, not pure size order: bisect 1517568 B
  flashes first (Stage 1 always first); pristine 1488896 B is
  smaller in the assets table but is conditional on FD2 class A
  only — do not flash it first by size alone. Within the
  `< 1564672` band, flash the smallest candidate that is both
  size-GO and branch-GO first, one flash per session-stop.
- The 1564672 B row is exactly the `RELEASE12-AUDIT.md` blocker
  token `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 >
  1533952 boot10 token, pit-parse BOOT ≥ img required). Closing
  this size gate does **not** close `G2-NOT-LANDED` (no hang-fix
  patch landed in the canonical script, `RELEASE12-AUDIT.md` §1
  G2/G3) — candidates remain assets, not fixes.

## 3. Failure branches (all: STOP — do not flash)

| Branch | Trigger token / evidence | Action |
|---|---|---|
| Parser rc2 | stdout+stderr `BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int` (contract: `PITPARSE5-AUDIT.md:13-14`; real-junk rc2 fixture `:27`) | **No flash this session.** Record raw `tmp/phase-flash-pit.txt` + exact parser output for the report (source fallback eyeballs the raw file, no abort — `BISECT-PROTOCOL.md:209-212`, `PHONE-READY.md:32` — but eyeball alone does not unlock a PITGATE1 flash; GO needs a fresh same-session capture with parser rc 0 + stated `F`) |
| print-pit rc≠0 / empty / no `--- Entry #` | G2 line §1.2 step 6 | Stop, report exact heimdall output, do not flash, do not run pit-parse as a gate pass |
| Device absent | `adb --version` / `heimdall version` does not answer (`PHONE-READY.md:27`), or no positive `heimdall detect` (`PHONE-READY.md:28,45`) | Stop. Check: blue SM-A715F Download screen actually showing, USB data cable directly into computer, battery ≥50%. Do not retry blindly. (`adb reboot download` alt entry only from recovery, `PHONE-READY.md:23`) |
| Unit unstated | raw BOOT unit/block size unclear, no `F` stated (G3) | Stop — do not flash on an unstated conversion; record both raw numbers for the report |
| sha/size mismatch | step 4 verify vs Artifacts/assets table | Stop and report — do not flash |
| Flash failure | heimdall rc≠0 or no `BOOT upload successful` | Stop, photograph whatever the phone shows, report exact host output; do not retry blindly |
| No freeze/UI | neither within <TIMEOUT TBD by protocol owner> (G1) | Stop, photograph screen as-is, report 'no freeze/UI within timeout' + exact flash output; do not unplug/replug before the photo unless told |

## 4. Harness

- `scripts/test-pitgate1.py` (stdlib only, `nice -n 10` ≤60 s):
  asserts audit tokens — `1564672`, `1533952`, `1517568`,
  `BOOT-SIZE-NOT-FOUND` (exit 2), `PIT-BOOT-OVERSIZE`,
  `G2-NOT-LANDED`, `parsed_int`, both command literals
  (`heimdall print-pit > tmp/phase-flash-pit.txt`,
  `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`), and the
  unconditional `BOOT_bytes = parsed_int × F` arithmetic line.
  Scratch only `tmp/phase-pitgate1/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-pitgate1/`,
  flips token `1564672` → `1564673` in the copy, runs the same
  asserts against the copy → FAIL rc1 expected; production audit
  untouched.
- Logs: `logs/phase-pitgate1-harness.log` (PASS rc0),
  `logs/phase-pitgate1-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns (`logs/phase-pitgate1-harness-postclean.log`,
  `logs/phase-pitgate1-seed-postclean.log`) and
  `logs/phase-pitgate1-cleanup.log` (scratch absent).

Deliverables only: this audit (`PITGATE1-AUDIT.md`),
`scripts/test-pitgate1.py`, `logs/phase-pitgate1-*.log`.
No heimdall execution, no device ops, no git ops in this lane.
