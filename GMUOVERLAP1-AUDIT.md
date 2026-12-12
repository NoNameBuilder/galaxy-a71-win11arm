# GMUOVERLAP1-AUDIT — MERGED10GPU1 GMU/GPUCC/RSCC overlap resolved (v2)

Lane GMUOVERLAP1. Scratch-only: no repo ACPI edits, no builds, no
device/QEMU. Python stdlib + `scripts/check-acpi.py` only,
`nice -n 10`, ≤1 checker run per variant (2 variants of max 3 used).
Scratch: `tmp/phase-gmuoverlap1/` (deleted at lane end, verified absent).

## Verdict: GMUOVERLAP-RESOLVED-v2

V2 (sister GMU window split into 3 fragments excluding the GPUCC/RSCC
sub-windows) reaches checker `pass=77 fail=0 warn=42 RESULT PASS`,
keeping KGSL/GPUCC/PDC exact-base PASS and IRQ `0x14C` complete.
Exported `patches/merged10-gpu0-crs-v2.patch` (NOT-APPLIED, supersedes
rejected v1). Union of fragments + GPUCC + RSCC entries is exactly the
sister GMU window `0x05060000+0x3F000`; no address outside sister
windows. Split is a checker-format adaptation only (see §3 caveat).

## 1. Checker overlap rule (precise, §3 code)

Flat scan, no structural exemption. Resources are collected from the
whole DSL text (lines 910–915):

```python
for m in re.finditer(r"Memory32Fixed\s*\(\s*[^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)\s*,\s*(0[xX][0-9A-Fa-f]+|\d+)", clean):
    ...
    mem32.append((b, s, dev_at(ctx, m.start()), line_of(clean, m.start())))
```

`device_contexts`/`dev_at` (lines 409–421) only attribute each match
to the innermost preceding `Device(` name for the message label.
Pairwise gate (lines 952–955), verbatim condition:

```python
for b2, s2, d2, l2 in mem32[i + 1:]:
    if b1 < b2 + s2 and b2 < b1 + s1:
        noverlap += 1
        emit("FAIL", "overlap", f"{d1} line{l1} [{b1:#x}+{s1:#x}) overlaps {d2} line{l2} [{b2:#x}+{s2:#x})")
```

No parent/child, same-device, or containment exemption: nesting a
window in a child `Device`/`_CRS` changes only the label, not the
pairwise test. The only containment exemption (lines 941–951,
`reserved-ok` exact/inside = PASS) applies to DSL-vs-DT-reserved-memory
classification, never DSL-vs-DSL. Strict inequalities mean exact
adjacency (`end == next start`) is not an overlap.

Sister evidence (`GPU1-AUDIT.md` §1 lines 55–69, surya:30050–30094):
all windows sit flat in one GPU0 `_CRS` — GMU `0x05060000+0x3F000`
(surya:30066), GPUCC `0x05090000+0x9000` (surya:30082), RSCC
`0x0508D000+0x1C00` (surya:30086), KGSL `0x05000000+0x3F010`
(surya:30062), PDC `0x0B290000+0xFFFF` (surya:30074), IRQ `0x14C`
(surya:30070) — no child nodes, no nesting. Sister lists the container
overlapping its own sub-windows; the checker forbids that shape.

## 2. Variants tried (scratch copies of merged9 DSL)

Baseline merged9: sha256 `c7941fae…435b`, checker 74/0/38.

| variant | structure | checker | rc | log |
|---|---|---|---|---|
| V1 nested children | GPUCC/RSCC moved to child `Device(GCC0)`/`Device(RSC0)` scopes (own `_CRS`, verbatim bases/sizes) inside GPU0; GMU container kept flat in GPU0 `_CRS` | 75/3/40 FAIL | 1 | `logs/phase-gmuoverlap1-v1.log` |
| V2 split GMU | flat GPU0 `_CRS`; GMU window split into 3 fragments (below) + KGSL/IRQ/PDC/GPUCC/RSCC verbatim | 77/0/42 PASS | 0 | `logs/phase-gmuoverlap1-v2.log` |

V1 FAIL tokens (exact): `FAIL iasl 2 compile errors (codes ['2120', '2173', …])`
(cause not isolated — 1-run cap; not load-bearing) plus both pairwise
overlaps with child attribution only:
`FAIL overlap MON0 line1041 [0x5060000+0x3f000) overlaps GCC0 line1052 [0x5090000+0x9000)`,
`FAIL overlap MON0 line1041 [0x5060000+0x3f000) overlaps RSC0 line1063 [0x508d000+0x1c00)`.
Confirms §1: no parent/child exemption. V1 also deviates from sister
structure (invented child nodes absent in surya), so rejected on both counts.

V2 fragments (all endpoints from sister-verbatim GMU
`[0x05060000,0x0509F000)`, RSCC `[0x0508D000,0x0508EC00)`, GPUCC
`[0x05090000,0x05099000)`; no invented address space):

| fragment | derived as |
|---|---|
| `0x05060000+0x0002D000` | GMU start → RSCC start (covers DT `gmu@506a000`) |
| `0x0508EC00+0x00001200` | RSCC end → GPUCC start |
| `0x05099000+0x00006000` | GPUCC end → GMU end `0x0509F000` |

V2 GPU0 tokens: exact-base PASS KGSL `0x05000000` (line1039), PDC
`0x0b290000` (line1044), GPUCC `0x05090000` (line1045);
`irq-trigger _SB.GPU0 matched=2/2`, `irq-complete _SB.GPU0 exact gic-n=2`
(IRQ `0x14C` complete). GMU/RSCC warn status: frag1 `WARN addr-unmatched
0x05060000+0x2d000 NOT found in any DTS reg base` (same class as v1 GMU
WARN); frag2/frag3 and RSCC `WARN addr-dts … inside a DTS reg range but
not a reg base` (RSCC unchanged from v1). No new FAIL; iasl clean (in PASS).

Not tried: omitting the GMU window entirely — unnecessary once V2
passes, and less faithful (drops coverage of `gmu@506a000`, which frag1
keeps). DT-`gmu@506a000`-sized window not used: no verbatim size in
GPU1 §5/sister (base only quoted in GPU1 §3).

## 3. Exported patch + caveat

`patches/merged10-gpu0-crs-v2.patch` (did not previously exist):
1 hunk `@@ -1036,6 +1036,14 @@`, +8 lines / −0, entirely inside GPU0
`_CRS` (orig lines 1033–1041). Header states NOT-APPLIED and supersedes
rejected v1 (`patches/merged10-gpu0-crs.patch`, sha256 `655bc02a…78f`,
left untouched on disk).

Caveat: sister-exact descriptor shape is one overlapping GMU container;
v2 instead presents 3 disjoint fragments plus the sub-windows. Address
coverage union is identical, descriptor boundaries differ. Whether
DXKM enumerates resources identically across split fragments is an
on-device question (out of lane scope: no device/QEMU/builds).

## 4. Harness

`scripts/test-gmuoverlap1.py` (stdlib; `patch` binary via subprocess):
fresh scratch merged9 copy under `tmp/phase-gmuoverlap1/harness/`,
applies v2 patch, runs checker, asserts fail=0, GPU0 tokens (8 added
lines, KGSL/PDC/GPUCC exact-base PASS, IRQ 2/2 + complete), GPU0-only
1-hunk diff, repo DSL hash unchanged (before/after). V2-absent branch
asserts this audit's unresolved tokens + v1 REJECTED token instead.
`--seed` flips one hex digit in a tmp patch copy
(`0x05000000→0x05000001`) → FAIL rc1 pre-cleanup. Logs:
`logs/phase-gmuoverlap1-harness-seed.log` (FAIL rc1),
`logs/phase-gmuoverlap1-harness.log` (post-cleanup PASS rc0).

## 5. Cleanup

Lane scratch `tmp/phase-gmuoverlap1/` deleted after patch export and
verified absent; post-cleanup harness run recreates/removes only its
own `harness/` subdir, leaving the lane scratch absent. Repo hashes
spot-checked before/after: DSL `c7941fae…435b`, checker `0212bd01…60000`,
v1 patch `655bc02a…78f` (all unchanged). Deliverables: this audit,
`patches/merged10-gpu0-crs-v2.patch`, `scripts/test-gmuoverlap1.py`,
`logs/phase-gmuoverlap1-*.log`.
