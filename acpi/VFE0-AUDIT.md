# VFE0 aggregate-window union audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope (proposed fragment only, no base DSL edited):
`acpi/extra-vfe0.dsl` + `scripts/test-vfe0-acpi.py` + this audit.
Host-only, no device. `merged4`, `extra-camp.dsl`, `extra-vfe.dsl` untouched.

## Verdict

| Path | Verdict | One-line reason |
|---|---|---|
| \_SB.VFE0 | **NEGATIVE (zero-scope)** | Aggregate-union hypothesis tested: only **3/11** surya sister windows are subset of the stock DT camera-reg union (+pil); **8/11** cross gaps claimed by no DT reg. No device emitted; no adjusted windows either (driver-contract risk below) |

Proof: `python3 scripts/test-vfe0-acpi.py` → `logs/phase-vfe0-harness.log`
(**PASS**, exit 0; temp merged4+extra-camp+extra-vfe+extra-vfe0 snapshot
iasl 0 errors / 0 warnings / 0 dup, `logs/phase-vfe0-iasl.log`).
Seed `--seed` (surya W9 0xACC4000 size 0x5000+0x10000 in a temp fragment)
→ `logs/phase-vfe0-seed.log` (**FAIL**, exit 1; detector self-checked in
normal mode: W9 is union-covered exactly to 0xACC9000, so +0x10000 exits
the union there — no base-shift fallback needed).
Sister/DT verbatim extracts: `logs/phase-vfe0-sister-probe.log`,
`logs/phase-vfe0-dt-probe.log`, union probe `logs/phase-vfe0-probe.log`.
Clones: Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d (sparse
surya+a52q), LineageOS `android_kernel_samsung_a71`@lineage-24.0
`1ba7a90fd164cd9e1137d72e63949178e73afc51` (sparse `arch/arm64/boot/dts/qcom`)
under `tmp/phase-vfe0/` (removed at lane end; harness falls back to fixture
constants, mode stated in output; post-cleanup rerun:
`logs/phase-vfe0-harness-fixture.log`).

Context read (unchanged): `acpi/VFE-AUDIT.md` + `acpi/CAMP-AUDIT.md`
(VFE0 DEFER under the strict single-node ⊆DT gate, 9/11 fail;
`extra-camp.dsl` now exists so the CAMP leg of the sister `_DEP` is
satisfiable — this lane re-tests only the window gate under the union
hypothesis). This lane **supersedes the gate, not the verdict**: under
the looser union gate the count improves 2/11 → 3/11 and still fails.

## Hypothesis and union definition

There is no `camss@`/`cam-ss@` aggregate node in stock
`sdmmagpie-camera.dtsi` either (1242 lines, fresh sparse clone): stock
organizes per-IP nodes under `&soc` (`cam_csiphy0-3`, `cam_cci0/1`,
`cam_csid0/1/lite0`, `cam_vfe0/1/lite0`, `cam-cpas`, `cpas-cdm0`,
`cam_jpeg_enc/dma`, `cam_a5`, `cam_fd/lrme/bps/ipe0/1`). The union under
test is therefore:

> **U = every `reg =` window in stock `sdmmagpie-camera.dtsi`**
> (28 reg entries, 26 unique — `0xAC42000/0x6000` camnoc is shared by
> cam-cpas/cam_vfe0/cam_vfe1) **∪ `pil_camera_mem`**
> (`sdmmagpie.dtsi:526-529`, `camera_region@8ab00000`
> `reg = <0 0x8ab00000 0 0x500000>`), the stock DRAM reservation the
> sister DRAM window traces to. A claim is union-valid only if the
> window contains **no byte outside U** (merge-and-gap test, harness).

Supplementary check (clone mode): the gaps are also tested against **all
140 `reg` windows of `sdmmagpie.dtsi`** — no non-camera SoC node claims
any of them either (below). DT regs also overlap each other in places
(cam_vfe0's `0xACAF000/0x5200` tail overlaps cam_csid0 `0xACB3000/0x1000`);
U is a merged interval set, overlaps collapse.

## Window-by-window mapping (surya sister, the A71-relevant form)

Sister source: Silicium-ACPI@d95abf4 surya `Device (VFE0)` :41866,
`QCOM1428`, `_UID 0x16`, `_DEP {MMU0,PEP0,CAMP}` (:41868-41873), `_CRS`
:41880-41923, PERF, **no `_STA`** (default present). All 10 IRQs trace to
stock SPIs+32 (…459/463/465/467/434/462/476/464/466/438) and all 11 bases
trace to a DT reg base — bases/IRQs pass; coverage fails.

| # | Sister window (mode) | pow2? | DT covering node(s) — stock `sdmmagpie-camera.dtsi` unless noted | Single-node ⊆? | ⊆ U? | Verdict / gap outside U |
|---|---|---|---|---|---|---|
| W0 | 0xAC00000/0x20000 (RW) | yes | `cam_a5` :775 regs :778-780 `AC00000/6000 + AC10000/8000 + AC18000/3000` | ✗ | ✗ | **FAIL** gaps `AC06000/A000`, `AC1B000/5000` — holes between cam_a5's own 3 regs |
| W1 | 0xAC48000/0x1000 (RW) | yes | `qcom,cpas-cdm0@ac48000` :527 reg :531 | ✓ exact | ✓ | PASS (exact single-node) |
| W2 | 0xAC5A000/0x4000 (RW) | yes | `cam_fd` :974 regs :978-979 `AC5A000/1000 + AC5B000/400` | ✗ | ✗ | **FAIL** gap `AC5B400/2C00` beyond fd_wrapper |
| W3 | 0xAC6B000/0x1000 (RW) | yes | `cam_lrme` :1010 reg :1014 `AC6B000/A00` | ✗ | ✗ | **FAIL** gap `AC6BA00/600` (length tail) |
| W4 | 0xAC6F000/0x8000 (RO) | yes | `cam_bps` :877 reg :880 `AC6F000/3000` | ✗ | ✗ | **FAIL** gap `AC72000/5000` |
| W5 | 0xAC87000/0xA000 (RO) | no | `cam_ipe0` :807 reg :810 `AC87000/3000` | ✗ | ✗ | **FAIL** gap `AC8A000/7000` |
| W6 | 0xAC91000/0xA000 (RO) | no | `cam_ipe1` :842 reg :845 `AC91000/3000` | ✗ | ✗ | **FAIL** gap `AC94000/7000` |
| W7 | 0xACAF000/0x6200 (RW) | no | `cam_vfe0` :592 regs :596-597 `ACAF000/5200 + AC42000/6000`; `cam_csid0` :554 reg :558 `ACB3000/1000` overlaps vfe tail (partial filler) | ✗ | ✗ | **FAIL** gap `ACB4200/1000` (window tail past merged vfe0∪csid0 end `ACB4200`…next reg `ACB6000`) |
| W8 | 0xACB6000/0x6200 (RW) | no | `cam_vfe1` :665 regs :669-670 `ACB6000/5200 + AC42000/6000`; `cam_csid1` :627 reg :631 `ACBA000/1000` partial filler | ✗ | ✗ | **FAIL** gap `ACBB200/1000` |
| W9 | 0xACC4000/0x5000 (RW) | no | `cam_vfe_lite0` :735 reg :739 `ACC4000/4000` **+ adjacent** `cam_csid_lite0` :700 reg :704 `ACC8000/1000` — contiguous `ACC4000–ACC9000` | ✗ | ✓ | PASS union-only (adjacency rescue; borrows csid-lite0's window — MPCS ownership entanglement, below) |
| W10 | 0x8AB00000/0x500000 (RW) | no | `pil_camera_mem: camera_region@8ab00000` (`sdmmagpie.dtsi`:526-529) | ✓ exact vs stock | ✓ | PASS vs stock; **source conflict** with mainline (below) |

Counts: **3/11 ⊆ U** (W1, W9, W10), **2/11 single-node**, **8/11 FAIL**.
Sizes: W0–W4 are power-of-two roundups (0x20000/0x1000/0x4000/0x1000/
0x8000, the first four of which still overshoot their DT regs); W5–W10
are non-pow2 (0xA000×2, 0x6200×2, 0x5000×2). No size pattern rescues the
failing windows: pow2 and non-pow2 alike cross U boundaries.

### Do the failing windows cross into unrelated SoC space?

**No node claims the gaps — in either file.** Clone-mode harness check:
against all 140 `reg` windows of stock `sdmmagpie.dtsi` plus the camera
dtsi, the same 8 windows keep exactly the same gaps, and no
`sdmmagpie.dtsi` reg overlaps any gap byte. So the sister lengths do not
steal a neighbour IP's registers; they claim **unassigned holes between
camera blocks** (and, for W0, holes between cam_a5's own three regs).
That is still outside U: a Windows driver mapping those holes maps
address space no stock DT node vouches for. The aggregate picture is
"Windows block grants with pow2/non-pow2 slack over the camera SSAO
region", not "exact union of DT child regs" — the slack is simply not
in DT.

## surya vs a52q identity — NOT identical

| Aspect | surya (SM7150, :41866) | a52q (SM7125, :52686) | Same? |
|---|---|---|---|
| HID / UID / `_DEP` / `_STA` | `QCOM1428`, `0x16`, `{MMU0,PEP0,CAMP}`, none | `QCOM0828`, `0x16`, `{MMU0,PEP0,CAMP}`, none | `_DEP/_UID/_STA` only |
| Windows | 11 (incl. FD `0xAC5A000/0x4000`) | **9 — no FD window**; VFE windows `0x5000` not `0x6200`; no ipe1 window | ✗ |
| DRAM window | `0x8AB00000/0x500000` | `0x97A00000/0x500000` (SM7125 reservation) | ✗ platform-specific |
| IRQs | 10 (…`0x1EB/0x1D2/0x1EE…`) | 9 (`0x1F5/0x1F8/0x1F9` SM7125 SPIs, no `0x1D2/0x1EB`) | ✗ |

Against the **A71** stock union, a52q scores 4/9 (idx 1,5,6,7: its
shorter `0x5000` VFE lengths fit inside vfe∪csid merged intervals where
surya's `0x6200` spill 0x1000 past). But a52q's HID matches no Moorea
INF, its DRAM base is another SoC's reservation, and its remaining
windows (A5, LRME, BPS, IPE0) fail U with **identical gaps** to surya's.
The two sisters agree on the failing shape and disagree on the passing
parts — there is no sister window set that is subset of A71's U, and no
identical-set shortcut. Surya is the only candidate form (SM7150,
`QCOM1428` has `qccamisp7150.inf`), and it fails 8/11.

## DRAM window 0x8AB00000 note

W10 `0x8AB00000/0x500000` is **exact vs stock**
(`pil_camera_mem: camera_region@8ab00000`, `sdmmagpie.dtsi:526-529`,
`reg = <0 0x8ab00000 0 0x500000>`) and is one of the 3 union passes.
But mainline `sm7150.dtsi:295` declares the same-size reservation at a
different base: `pil_camera_mem: camera_mem: camera@8cb00000`
(`reg = <0 0x8cb00000 0 0x500000>`) — the pre-existing stock-vs-mainline
conflict from VFE-AUDIT/CAMP-AUDIT, unresolved here. Even a green
window gate would carry this base-choice risk (stock traced, mainline
contradicts); it is moot under the NEGATIVE verdict.

## `_DEP` / `_STA` — not blockers (for the record)

Sister `_DEP {MMU0,PEP0,CAMP}` (surya order): `\_SB.MMU0` + `\_SB.PEP0`
present in merged4, `\_SB.CAMP` supplied by `extra-camp.dsl` — fully
satisfiable in merged4+extra-camp (harness asserts the would-be form).
A positive fragment would use the full triple (task form `{CAMP,MMU0}`
plus sister `PEP0`). Neither sister has `_STA` (default present), so
there is no `_STA` decision to copy or trim. **The `_CRS` union gate is
the sole blocker** — exactly as the single-node gate was, with one
window (W9) rescued by adjacency.

## Driver-contract risk (why no adjusted windows either)

The deliverable rule allows adjusted windows = exact U subranges with
justification, flagged as risk. None are emitted, because:

1. **Splitting is not clamping.** Exact-U coverage of e.g. W0 means
   three disjoint windows (`AC00000/6000`, `AC10000/8000`,
   `AC18000/3000`) instead of the sister's one 0x20000 grant; W2/W4/W5/W6
   similar. That changes the resource list `qccamisp7150.sys` maps
   (count, lengths, contiguity) — a contract change, not a copy.
2. **Lengths are the driver's, presumably.** Sister lengths exceed DT
   regs on identical SM7150 silicon (0x6200 vs 0x5200); whether the SYS
   touches the slack bytes (e.g. cam_a5 sierra/CSR holes, vfe tails) is
   unknowable from BSP text. Shorter grants risk faulting a live ISP
   driver; sister grants risk mapping unvouched holes. Both directions
   are guesses, so the lane emits neither.
3. **W9 already shows the ownership trap:** its union pass depends on
   contiguous `cam_csid_lite0 ACC8000/1000` — a window a future MPCS
   device would also claim. Union coverage by adjacency double-claims
   across ACPI devices; passing ⊆U is necessary, not sufficient.

## merged4 premise

Present: `\_SB.PEP0`, `\_SB.PMIC`, `\_SB.MMU0` (harness-asserted).
Absent: CAMP, JPGE, VFE0, MPCS, CAMS, CAMF — CAMP/JPGE land via
`extra-camp.dsl`/`extra-vfe.dsl` snapshots in the harness temp compile;
VFE0 stays absent by this lane's NEGATIVE verdict. The temp image
merged4+extra-camp+extra-vfe+extra-vfe0 (comment-only) compiles iasl
0/0 with no duplicate/dangling-object errors, proving the negative
fragment is merge-safe at merged5 integration width.

## Consequence — acceptable scope, not a camera claim

**No camera in Windows is expected with or without this fragment**
(same scope statement as VFE-AUDIT/CAMP-AUDIT: capture chain beyond
CAMP/JPGE — MPCS/CSID-CPHY, CAMS, CAMF, AVS0/CHDV — remains absent).
Deferring VFE0 costs nothing beyond the already-absent ISP; binding
`qccamisp7150.sys` to either sister-verbatim windows (8/11 map
unvouched holes) or invented clamped windows (unknown SYS tolerance)
is the worse failure mode. The union test closes one hypothesis —
"sister windows are just DT-reg unions" — **negatively**: they are
Windows block grants with slack over the camera region, and DT cannot
vouch for the slack.

## Exact missing artifacts (to promote VFE0)

1. `qccamisp7150.sys` resource contract evidence: which of the 11
   sister windows/lengths it actually maps, or stock A71/QRD SM7150
   ACPI showing the A71 VFE0 `_CRS`; resolve stock-vs-mainline
   pil_camera_mem 0x8AB00000 vs 0x8CB00000.
2. MPCS ownership decision for CSID/CPHY windows+IRQs (incl.
   `csid_lite0 ACC8000`, whose adjacency is W9's only union pass; and
   csid0 `0xACB3000/0x1F0`, window-claimed by no sister `_CRS` but
   IRQ-claimed by surya VFE0) before any aggregated VFE0 claim.
3. CAMS/AVS0 downstream designs per CAMP-AUDIT §missing-artifacts
   (sensor SCFG/tuned bins, GPU0 `_DOD` camera child, MHC/FrameServer
   evidence). None exists in BSP/DT text traced here.
4. Device test (when 1–3 exist): does `qccamisp7150.sys` start on
   sister-verbatim windows, clamped windows, or neither? Host evidence
   cannot answer this; enumeration ≠ live ISP.

## Harness

`python3 scripts/test-vfe0-acpi.py [--seed]` (stdlib): merged4 premise
(camera devices absent, PEP0/PMIC/MMU0 present); DT ground truth mode 1
tmp-clone parse of stock `sdmmagpie-camera.dtsi` all `reg=` windows +
`sdmmagpie.dtsi` pil/all regs (+ clone==fixture-set assert) → mode 2
fixture constants (mode printed); sister ground truth live surya+a52q
parse (HID/UID/`_DEP`/no-`_STA`/windows/modes/IRQs == embedded
constants) → embedded fallback; union gates: surya covered idx
{1,9,10} = 3/11, single-node {1,10}, per-window gaps == 8/11 expected
table, pow2 flags, bases/IRQs trace, all-sdmmagpie.dtsi gap check
(clone mode); a52q covered {1,5,6,7} vs A71 U + non-identity assert;
DRAM stock-vs-mainline conflict assert when the sibling mainline tree
is present; seed detector self-check (W9 exact → +0x10000 exits U);
fragment zero-scope asserts (no device/HID/`_CRS` in code); `_DEP`
satisfiability for CAMP/JPGE and would-be sister VFE0 in
merged4+camp+vfe+vfe0; temp snapshot compile under
`tmp/phase-vfe0/harness-temp/` (iasl 0/0, log
`logs/phase-vfe0-iasl.log`). `--seed` builds a temp VFE0 fragment with
the +0x10000 W9 window and must FAIL the subset assert (exit 1).
Scratch removed; lane clones under `tmp/phase-vfe0/` removed after
logs captured (post-cleanup rerun in fixture mode:
`logs/phase-vfe0-harness-fixture.log`).
