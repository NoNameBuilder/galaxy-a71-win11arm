# TZCHECK audit — ThermalZone-blind duplicate detection in `scripts/check-acpi.py`

Host-only, no device. Patch: `patches/check-acpi-thermalzone.patch`
(against live checker snapshot sha256
`925f55bd1bc274018e936f939325555250b3f7868b14f677f53ec597aecb1d73`,
see Coordination). Harness: `scripts/test-tzcheck.py` (stdlib,
PASS, `logs/phase-tzcheck-harness.log`). Logs:
`logs/phase-tzcheck-{before,after,harness}.log`. Real checker was not
edited by this lane (sha identical before/after every run); all
patched runs used a copy under `tmp/phase-tzcheck/` (removed at end).

## Diagnosis — exact mechanism

`scan_paths()` tokenizes with (`scripts/check-acpi.py:303-307`, snapshot):

```python
TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|Name|Method|Scope)\s*\(\s*([^,\)]+)"
    r"|([{}])"
)
```

Only `Device` (plus `Method`) pushes a namespace frame
(`check-acpi.py:344-350`): `pending = path` makes the next `{` push
`_SB.<name>` onto the stack, so `cur()` inside the body returns that
path. `ThermalZone` is not a token alternative at all. The seven
zones in merged2 sit directly under `Scope (\_SB)`, so at
`ThermalZone (TZ1)` (merged2:1906) nothing registers `\_SB.TZ1` and
nothing is pending; the following `{` pushes `None`. Every inner
`Name`/`Method` therefore registers against `cur() == "_SB"`.

One example false-positive path, TZ1 vs TZ3 (merged2:1908, 1929):

```
FAIL duplicate _SB._HID defined at lines 1908 and 1929
```

i.e. `\_SB.TZ1._HID` (merged2:1908, inside TZ1) and `\_SB.TZ3._HID`
(merged2:1929, inside TZ3) both collapse to `_SB._HID`. Each zone
carries the same 9 members (`_HID _UID _STA _TZD TPSV _PSV _TMP
_TZP _DEP`). TZ1 registers all 9 at `\_SB.*`; the other six
zones (TZ3/5/9/15/18/40) each re-register the same 9 bad paths:
6 × 9 = **54 false duplicate FAILs**, exactly the merged2 class in
`MERGE2-REPORT.md:109-114`. The ThermalZone names themselves are
never counted (neither as duplicates nor at all). iasl (0 errors)
and the merge2 harness's ThermalZone-aware scan (0 duplicates among
453 objects) already proved the DSL namespace clean; this is purely
a checker tokenizer gap.

## Patch rationale (`patches/check-acpi-thermalzone.patch`, 2 hunks)

1. `TOKEN_RE` (line 305): add `ThermalZone|PowerResource|Processor`
   to the keyword alternation. All three take the namespace name as
   first argument, which the existing `([^,\)]+)` capture already
   isolates (`ThermalZone (TZ1)`, `PowerResource (WRST, 0x05, 0x0000)`).
2. `scan_paths` Device branch (line 344): `if kind == "Device"` →
   `if kind in ("Device", "ThermalZone", "PowerResource", "Processor")`,
   reusing register + `pending = path` verbatim, so the `{`-push and
   inner-object scoping are identical to Device. One guard change:
   `top_devices` (the `INFO dsl devices_top=` list) now requires
   `kind == "Device"`, keeping that report Device-only and unchanged.

No other checker section is touched: `dsl_device_tree()` /
`device_contexts()` stay Device-only. That is safe for these DSLs —
no ThermalZone/PowerResource/Processor body contains `Interrupt()`
or `Memory32Fixed`, so §5c/5d/5e attribution cannot change (harness
proves verdicts unchanged on perfect2/a71; see table).

## Processor / PowerResource (same-mechanism extension)

| Construct | merged2 | perfect2 | a71.dsl | Before patch |
|---|---|---|---|---|
| `ThermalZone (` | 7 (TZ1/3/5/9/15/18/40) | 0 | 0 | 54 false dups (merged2 only) |
| `PowerResource (` | 1 (`WRST`, merged2:1231, inside `\_SB.AMSS.QWLN`) | 0 | 0 | blind: name never registered; its `_ON/_OFF/_RST` registered at parent path — unique here, so no false dup, but a second PowerResource would collide and a duplicate `WRST` would be missed |
| `Processor (` | 0 | 0 | 0 | blind, unexercised by any corpus DSL |

Both trivially extend in the same hunk (first-arg-is-name, same
brace-scope semantics), so both are included. Harness seed3 proves
the PowerResource path (`FAIL duplicate _SB.AMSS.QWLN.WRST defined
at lines 1231 and 1237` on the seeded copy). Processor has no corpus
instance and no seed; it rides the identical code path as Device/
ThermalZone, residual risk noted below.

## Before / after counts

MERGE2-REPORT's v4 snapshot checker was sha `34671ce9…` (35/54/19 on
merged2). The live checker at this lane's start is `925f55bd…`:
the AP v5 lane's §5e `irq-complete` (lines 450-459, 962-1028) is
already in the file, adding one FAIL (`missing-_SB.URS0.USB0
SPI 131`, a documented mainline-source-set artifact, checker
lines 968-977) on all three DSLs. **Load-bearing discrepancy:**
the "merged2 expected 36/0/19 exit 0" prediction holds only against
the v4 snapshot; against the live v5 file the patched merged2 run
is 50/1/21 exit 1, the sole remaining FAIL being that v5
irq-complete line — not a duplicate, not ThermalZone-related.

| DSL | v4 (MERGE2-REPORT) | live unpatched (`-before.log`) | live patched (`-after.log`) |
|---|---|---|---|
| merged2 | 35/54/19 exit 1 | 49/55/21 exit 1 (54 = TZ dups, 1 = v5 irq-complete) | 50/1/21 exit 1 (0 dups, "453 objects" = merge2 harness count) |
| perfect2 | 31/0/14 exit 0 | 42/1/16 exit 1 | 42/1/16 exit 1 — verdicts identical |
| a71.dsl | — | 33/3/2 exit 1 | 33/3/2 exit 1 — verdicts identical |

Harness asserts (paired back-to-back runs, DTS line numbers
normalized because the external mainline DTS tree drifted during
this lane — nodes 1919→1929, shifting merged2 counts 47/24→49/21
between the first and later runs, unrelated to this patch):
merged2 patched FAIL set = unpatched FAIL set minus the 54 dup
lines, WARN set identical, PASS set = unpatched PASS + the single
`PASS duplicate` line; perfect2/a71 normalized verdict sets
identical. All PASS (`logs/phase-tzcheck-harness.log`).

## Seeds (patched checker, `test-tzcheck.py`)

- seed1 duplicate `ThermalZone (TZ1)` block inserted in merged2 copy:
  `FAIL duplicate _SB.TZ1 defined at lines 1906 and 1923` — caught.
  Unpatched checker on the same seed: no `_SB.TZ1` dup (blind, as
  diagnosed) — discriminating control PASS.
- seed2 duplicate `Device (PEP0)` inserted under `\_SB`:
  `FAIL duplicate _SB.PEP0 …` — caught (Device regression intact).
- seed3 duplicate `PowerResource (WRST)` block:
  `FAIL duplicate _SB.AMSS.QWLN.WRST defined at lines 1231 and 1237` — caught.

## AP-v5 coordination

Hunks touch only line 305 (`TOKEN_RE`) and lines 344-349 (`scan_paths`
Device branch) of snapshot `925f55bd…`. The v5 additions live at
lines 16-18 (header), 450-459 (`dt_source_tag`), 962-1028 (§5e) —
**disjoint**. Apply order is therefore either way; if AP lands more
v5 first, `patch` applies this patch with line offset only. Conflict
requires AP to edit `TOKEN_RE` or the `Device` branch itself; the
rebase is then the same two-line change by hand. If AP's fix already
includes a ThermalZone token in `TOKEN_RE`, do not apply this patch
on top (it would fail/be redundant) — the harness detects that case
at runtime (`already_fixed_by_AP_lane`) and switches to
negative-report assertions (before == after, 0 dups). At harness
time the live file was **not** already fixed (`already_fixed=False`,
sha `925f55bd…` unchanged start→end).

## Residual parser limits (documented, not fixed)

- `dsl_device_tree()`/`device_contexts()` remain Device-only: an
  `Interrupt()`/`Memory32Fixed` inside a future ThermalZone/
  PowerResource/Processor body would be misattributed to the nearest
  enclosing Device (or `?`). No such body exists in the three DSLs.
- `Processor` token added but unexercised (0 corpus hits, no seed).
- Strings/comments: checker blanks comments but a literal
  `ThermalZone (` inside a quoted string would tokenize — same
  pre-existing exposure as `Device (`.
- Other namespace constructs remain untokenized by design here:
  `Field (` (1-2 in perfect2/merged2 — its members belong to the
  enclosing device namespace, so current scoping is accidentally
  correct), `OpRegion`, `Mutex`, `Event`, `IndexField` (0 hits in
  these DSLs). Duplicate detection for those names stays blind.

## Files produced

- `patches/check-acpi-thermalzone.patch` — 2-hunk patch, snapshot above
- `scripts/test-tzcheck.py` — stdlib harness (PASS)
- `acpi/TZCHECK-AUDIT.md` — this file
- `logs/phase-tzcheck-{before,after,harness}.log`

Scratch `tmp/phase-tzcheck/` removed at end of lane. Real
`scripts/check-acpi.py` untouched (sha `925f55bd…` throughout).
