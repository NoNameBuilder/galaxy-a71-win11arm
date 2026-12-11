# HANGSYNTH-AUDIT — FD10 hang final adjudication synthesis (host-only docs)

Scope: synthesis from audits ONLY. No new source/binary deep dives, no
device ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth/` (deleted at end). Logs `logs/phase-hangsynth-*.log`.

## 0. Snapshot inventory (snapshot-or-absent, this lane)

| Input | Snapshot state |
|---|---|
| `acpi/GAP529-AUDIT.md` | PRESENT — all 3 Length asserts modelled-unreachable; rank :529 > Gcd2518 > CheckSum118 |
| `acpi/CHKSUM2-AUDIT.md` | PRESENT — CheckSum118 unreachable, 2 FVs HeaderLength 0x48 |
| `acpi/MEMPROT3-AUDIT.md` | PRESENT — all three :529 split sites refuted |
| `acpi/CPUDXE-AUDIT.md` | PRESENT — no unaligned ArmCpuDxe boundary; :529 cannot originate there |
| `acpi/ENVDXE-AUDIT.md` | PRESENT — EnvDxe ruled out as :529 cause; bounded GCD mutator only |
| `acpi/R01TRACE-AUDIT.md` | PRESENT — R01 token identical FD2/FD10; early-capable, mechanism-weak |
| `acpi/R08TRACE-AUDIT.md` | PRESENT — R08 scaffold/+144B, zero direct FD10 PHIT shrink |
| `acpi/R0911TRACE-AUDIT.md` | PRESENT — R09 direct dead in FD10 (R18); R11 increment 0x17000 only |
| `acpi/R1214TRACE-AUDIT.md` | PRESENT — R12 sub-page at GCD calc; R14 timing-exonerated pre-GCD |
| `acpi/ROWSTRIAGE-AUDIT.md` | PRESENT — ≤FD2: only R01 early-capable; R08 sole other RED (FD3) |
| `acpi/SECMAIN-AUDIT.md` | PRESENT — SecMain silent branches 2 latent, 0 reachable FD10 |
| `acpi/EXCHANDLER-AUDIT.md` | PRESENT — exception dump Length-free; weaker than paraphrase |
| `acpi/DXEPOST-AUDIT.md` | PRESENT — APRIORI AP1–AP8; ArmCpuDxe AP6 |
| `acpi/DXEASSERT-AUDIT.md` | PRESENT (landed) — non-Length census; paraphrase probably wrong (§2a) |
| `acpi/APCENSUS-AUDIT.md` | **ABSENT / OPEN** — no file at snapshot; AP-entry census pending, marked open |
| `acpi/VALMEM-AUDIT.md` | PRESENT — ValidateMemoryMap ruled out, in-filter overlaps [] |
| `HAKIOSDIFF-AUDIT.md` (root) | PRESENT — 20-row delta R01–R20 |
| `BISECT-PROTOCOL.md` (root) | PRESENT current snapshot (294 lines; MemoryProfileInit/MemoryBaseAddress discriminators present). No separate GUIDE5 file found at snapshot — GUIDE5 edits **ABSENT-or-folded**; protocol used as-is |
| `READBACK-AUDIT.md` (root, for §2c) | PRESENT — heimdall BOOT readback IMPOSSIBLE; alternatives UNPROVEN |

## 1. Ruled-out registry (10 rows)

Hypothesis → audit → kill-evidence (one line each).

| Row | Hypothesis | Audit | Kill-evidence |
|---|---|---|---|
| RO-01 | Length×3 #1: `Gcd.c(2518) Length >= MinimalMemorySizeNeeded` fired on modelled FD10 | GAP529 §5, GCD (cited) | Modelled Length 0x966000–0x9C5730 vs Minimal 0x1D2000, margin ≥0x794000 — unreachable modelled |
| RO-02 | Length×3 #2: `MemoryProtectionSupport.c(529) (*Length & 0xFFF) == 0` fired on modelled FD10 | GAP529 §1–4, MEMPROT3 | Every gap operand page-aligned by construction/guard — no modelled gap |
| RO-03 | Length×3 #3: `CheckSum.c(118) (Length & 0x1) == 0` fired on modelled FD10 | CHKSUM2 §1–3 | Both FD FV HeaderLength = 0x48 (2/2, %8 GenFv construction 56+8k), sha-pinned verbatim |
| RO-04 | CheckSum118 promoted to rank #1 (ASSERTSCAN round-2, no runtime parity guard) | CHKSUM2 §4 | Fact conceded, inference rejected: GenFv+FD-integrity guard stronger than runtime check; CheckSum stays #3 |
| RO-05 | :529 splits — leading :650 / middle :685 / tail :721 each reachable | MEMPROT3 §1–5, GAP529 §1–3 | All 3 sites refuted: leading GCD[0]=0 structural, tail (1<<bits) structural, middle iter≥2 aligned by callee ALIGN_VALUE |
| RO-06 | ArmCpuDxe attrs introduce unaligned boundary feeding :529 | CPUDXE §2–4, MEMPROT3 §4 | 136 GCD segs + 47 TT runs all 4K-aligned; no ArmCpuDxe boundary is a FillIn input; module lacks :529 literal |
| RO-07 | EnvDxe :529 cause (AP2 binary-only GCD mutator) | ENVDXE §3, GAP529 §4 residual narrowed | No AddMemorySpace call; RUNTIME SetMemorySpaceAttributes rejected unaligned pre-split (Gcd.c:864-869); page-safe only |
| RO-08 | SecMain silent post-heap deadloop presents as [DxeCore] Length assert | SECMAIN §2–4 | 2 latent/0 reachable silent branches; every reachable stop prints ERROR/[Sec] ASSERT first; wrong module token |
| RO-09 | ValidateMemoryMap (`CpuDeadLoop` :80) explains FD10 hang | VALMEM §2–4, SECMAIN S4 | Exact-algorithm recompute: in-filter adjacent overlaps [] (4 stock pairs skipped <0x80000000); runs SEC pre-DxeCore |
| RO-10 | Exception handler is source of "Length" paraphrase | EXCHANDLER §1–4 | `Length` 0 hits in handler source/dump formats; dump is ~50 rows ending `CpuExceptionHandlerLib.c(438): FALSE` |

Ruled-out count: **10** (Length×3 = RO-01..03; CheckSum-as-#1 = RO-04;
:529 splits = RO-05; ArmCpuDxe attrs = RO-06; EnvDxe :529 = RO-07;
SecMain silent = RO-08; ValidateMemoryMap = RO-09;
exception-handler-as-Length-paraphrase = RO-10).

Standing residuals NOT in registry (live, §2): live-state divergence
from modelled HOB/GCD state (GAP529 §4, narrowed by ENVDXE to EnvDxe
InfoBlkPtr/HOB-walk signatures + arbitrary corruption), paraphrase
error (DXEASSERT), joint-shrink unmodelled interaction, R01 FB-write
internal stall. None has positive FD10 evidence at snapshot.

## 2. Live hypotheses ranked (4)

### LH-a (#1) — Paraphrase wrong: non-Length assert / deadloop

DXEASSERT **landed** (supersedes "pending" in GAP529/CHKSUM2): DxeCore
PE has only 3 non-boilerplate Length asserts, all modelled-dead
(RO-01..03). Ranked non-Length screens (DXEASSERT §5): (1)
`((BOOLEAN)(0==1))` = ASSERT(FALSE) (no "Length", no "FALSE" word);
(2) `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` =
ASSERT_EFI_ERROR DxeMain.c(259/265/283/291/298); (3) Page.c(2171)
merge-length expr / sibling :528 `(*PhysicalStart & 0xFFF) == 0`;
(4) `CpuHob != NULL` Gcd.c(2614); (5) blank CpuDeadLoop /
FATAL Raise/RestoreTpl lines. EXCHANDLER adds exception-dump variant
of (1) (`CpuExceptionHandlerLib.c(438): FALSE`, [DxeCore] or
[ArmCpuDxe] copy) — Length-free by construction (RO-10). ENVDXE adds
AP2 deadloop variant with `[EnvDxe]` text (EnvDxe.c(1272)
InfoBlkPtr!=NULL; :635 post-AP6 callback only).
**APCENSUS pending/absent — OPEN**: AP-entry print census (which AP
driver lines actually appear pre-freeze) not yet landed; this lane
cannot close AP-stage attribution beyond DXEPOST order. Verdict:
open, top-ranked because it needs no margin falsification — only a
misremembered screen word.

### LH-b (#2) — Joint memmap shrink R08+R09+R11 interacting outside modelled margins

Suspects by name: **R08, R09, R11** (plus R01 in LH-d; R12/R14 context
in §3/§4). Modelled margins (all inside named segment only):

- FD10 named segment `DXE Heap 0x9A917000+0x12E9000` vs pristine
  `0x97700000+0x4500000`; total shrink 0x3217000 = R09 head conversion
  0x3000000 + R08 WLAN carve 0x180000 + R09 NPU 0x80000 + R11 IPA carves
  0x17000 (R08TRACE §4, exact partition to 0x9BC00000).
- GCD margin: modelled Length 0x966000–0x9C5730 vs Minimal 0x1D2000,
  margin ≥**0x794000** (pristine margin ≈0x39B1000; erosion is
  R09+R11 executed on R08 scaffold — R08 itself contributes zero direct
  PHIT-free/GCD-Length shrink in FD10, WLAN carve below named bottom).
- PHIT free modelled 0x9F5000 (SECPHIT via R08TRACE); R08 standalone
  Length ≈0x2A33000 still ≈0x2831000 above Minimal.
- HOB growth modelled: R08 net **+144B** HOB list (+2 resource, +1 alloc
  HOB); joint stack 71→89 descriptors (+18), R12 +11 desc ≈1104B
  (sub-page vs 0x794000 margin); total HOB list 0x1610B vs heap
  0x12E9000 (SECMAIN). No proven linear "144B×18" — only R08 increment
  measured; joint total is the 0x1610B list figure.
- GCD baseline **136 segs** (90 covered + 46 NonExistent, bits-independent,
  CPUDXE §2); live count >136 after DxeCore bin + AP1–AP5 splits,
  exact live count not statically derivable — fragmentation unmodelled
  in count, all boundaries page-aligned modelled.

Unmodelled interaction that could exist (speculation flagged, no
evidence): (i) symbolic MMU-table term `M_mmu` uncounted in SECPHIT
§4c (CHKSUM2 §4 calls GCD length's residual unknown for exactly this);
(ii) top-down consumers inside the same 0x12E9000 segment compete
(FVMAIN dst 0x8AC000+1pg, DxeCore image, MMU tables, 64KiB LZMA
scratch) — margins computed per-consumer, joint live peak unmodelled;
(iii) GCD fragmentation from many small Reserv carves (IPA GSI 0x5000,
GPU 0x2000) inflating segment count >136 and FillIn iteration surface,
with SortMemorySpaceMap count-as-byte-size window (~count/32) assumed
harmless only under list-order invariant; (iv) R14
LargeAddressLoad=TRUE (FD9+) altering AP1–AP5 image placement before
AP6 notify — timing-exonerated for GCD calc (R1214) but its effect on
live EFI-map splits at :529 time is outside descriptor model (guards
page-align, count unmodelled). A photographed Length <0x1D2000 or
:529 verbatim falsifies margin model, promoting LH-b (class B) /
LH-c; modelled arithmetic alone cannot.

### LH-c (#3) — Live corruption / readback-unverifiable

READBACK: heimdall v2.2.2 has **no** BOOT-content read action
(download-pit/print-pit are PIT-table only) — flashed bytes == packed
image is **unverifiable** with heimdall alone. Ranked alternatives all
UNPROVEN/UNKNOWN on A715F (fastboot fetch #1 unproven; rooted-recovery
dd blocked; Mu shell/TFTP unknown). GAP529 residual pair (EnvDxe
binary-only, arbitrary corruption) collapses here: ENVDXE narrowed
EnvDxe :529 surface to zero, leaving only its distinct
[EnvDxe]/silent-HOB-walk signatures (§LH-a) or generic corruption
(zero-length HOB spin, wild write). No positive evidence; live only
because §LH-a/§LH-b both terminate in "live state diverges from
model" if photo contradicts guards. Discriminator: readback MATCH
(§4 spec in READBACK) disproves truncated/offset write; MISMATCH
proves it; until then LH-c cannot be closed by host audits.

### LH-d (#4) — R01 FB-routing side effects on FB serial port (display-path block?)

R01TRACE: FrameBufferSerialPortLib linked in every FD2+ module
(incl. SEC S2 pre-heap, DxeCore pre-AP1, AP drivers); glyph table
present FD2 (inner 42) and FD10 (inner 43), SecLog absent both —
token identical, cannot discriminate FD10-only hang alone.
Modelled write surface nil for GCD: SerialPortWrite touches only
pixels+cursor in Display Reserved 0x9C000000+0x01800000, ≤10368000B
zeroed on wrap, per-call cache flush + MicroSecondDelay(10000)/
newline. Display-path block hypothesis live **only** as internal
stall: hang inside SerialPortWrite (glyph loop / CNTVCT busy-wait /
flush) freezes mid-line or after last complete predecessor
(pre-ASSERT) — photo class **C**, never a clean Length ASSERT line
(ASSERT text itself goes through same writer). Wild-cursor escape
precluded boot-path (SEC ClearFrameBuffer zeroes region first).
Rank #4: mechanism-weak, class-C-only.

Conditional re-rank: class **B** photo (FD2 passes) promotes LH-b to
#1 patch-stack suspect and exonerates LH-d (R01 present in passing
FD2); class **A** photo demotes LH-b (R08/R09/R11 absent at FD2),
promotes LH-a + pristine-base/build delta (ROWSTRIAGE outcome-A #2)
with LH-d #1 *within patch stack only* as discriminator probe.

## 3. Photo outcome decision matrix (17 rows)

Classes per BISECT-PROTOCOL: Class A (FD2 same Length), Class B (FD2 passes
MemoryBaseAddress), Class C (different text, mapped by last line),
Class D (boot11 same), D-later, D-different. DXEASSERT caveat applied:
`MemoryProfileInit` DEBUG line absent in FD10 DxeCore PE (likely
optimised out) — presence (protocol) proves :2518 passed, **absence
proves nothing**; do not use as discriminator.

| Row | Class / last-line variant | Verdict | Next action (FD12 spec §4) |
|---|---|---|---|
| MX-A1 | A — `Gcd.c(2518)` (protocol 2791) + BaseAddress/Length/Minimal pair above, no AP line | GCD calc fired; Length <0x1D2000 falsifies GCD model; on FD2 fault pre-FD3 base/pristine (LH-a/LH-c) | FX-03 gated spec only; transcribe hex verbatim first |
| MX-A2 | A — `MemoryProtectionSupport.c(529)` + MemoryBaseAddress above, AP6 prints (Loading driver B8D9777E…, InstallProtocolInterface CpuArch) | GCD passed necessarily; :529 contradicts RO-02/05 guards → live-state divergence (LH-b if B-branch context, else LH-c) | FX-04 envelope-floor spec gated on verbatim photo |
| MX-A3 | A-variant — `CheckSum.c(118) (Length & 0x1) == 0` | Falsifies static-FD premise (RO-03/04): corrupt FV header in memory / wrong FV presented, not descriptor patch | No patch; host sha re-verify + READBACK spec (§LH-c) |
| MX-B1 | B — `DxeMain: MemoryBaseAddress=0x… MemoryLength=0x…` present, boot proceeds past DxeCore init | Full GCD passed; fault entered FD3+ window; LH-d exonerated, LH-b #1 patch-stack | Proceed Stage 2 boot11 gate; FX-02 fold-in specs |
| MX-B2 | B/C boundary — `MemoryProfileInit …` last, nothing after | Protocol: :2518 passed, priming/silent D4-D5 hang; DXEASSERT: string absent in PE, absence meaningless — treat only if actually visible | Transcribe; priming lane, no FD12 patch pre-photo |
| MX-C1 | C — `Failed to Locate "DXE Heap" Memory Region!` last, SEC banner only | SEC lookup miss (R09 FD9 mode); dead in FD10 binary — photo contradicts binary if on FD10 | Report verbatim, do not relabel; FX-02 (fold R18 into R09) |
| MX-C2 | C — `MemoryProtectionSupport.c(528)` or Page.c(2171) merge-length expr | Non-:529 STEP1/start align assert; same root class as :529 but earlier screen (DXEASSERT rank 3) | FX-04 family only via its lane; file:line verbal |
| MX-C3 | C — `((BOOLEAN)(0==1))` ASSERT(FALSE) or ASSERT_EFI_ERROR `!(((RETURN_STATUS)…` (+ASSERT_EFI_ERROR Status line) | LH-a top traps (DXEASSERT rank 1–2); paraphrase "Length" invented/misplaced | No FD12 patch until file(line) names owner |
| MX-C4 | C — `[EnvDxe]` assert (1272 InfoBlkPtr / :635 DEP / :430) or AP2 stop (no AP3 Loading line) | EnvDxe entry/callback hang, NOT :529 (RO-07); :635 only post-AP6 | EnvDxe lane owns; no memmap patch justified |
| MX-C5 | C — ArmCpuDxe ERROR #4/#5/#9 Length DEBUG lines (GCD attr fail / not page aligned!) | ArmCpuDxe Sync/guard failure followed by ASSERT_EFI_ERROR in-module (CPUDXE §3); distinct from DxeCore :529 | CPUDXE lane; AP6-local, no DxeCore patch |
| MX-C6 | C — `Loading driver <GUID>` / `Loading driver at … <name>.efi` last (AP entry prints) | Hang in CoreLoadImage for that GUID or its entry; GUID names driver (DXESEQ §3, DXEPOST AP order) | Name driver first (APCENSUS OPEN); FX-08 only if Xhci GUIDs |
| MX-C7 | C — Exception header: `Synchronous Exception at 0x…` + PC/X/ESR/FAR dump + `CpuExceptionHandlerLib.c(438): FALSE`; SEC-era single line; or `Recursive exception occurred…` | CPU exception path (EXCHANDLER); Length-free; header may be scrolled off 100-row FB | Dump PC/ESR/FAR owns; no Length patch (§FX-06) |
| MX-C8 | C — No text after SEC banner (silent window Sec.c:62→Gcd.c:2512) | All-silent success window OR SecMain latent loop; photo cannot narrow (SECMAIN §4) | No new line = no branch named; host lane only |
| MX-C9 | C — SecMain ERRORs: `Failed to Configure MMU!` / `Failed to Decompress FV!` / `Failed to Load DXE Core!` (+[Sec] asserts) | Named SEC branch fired (SECMAIN S3/S8/S9); reachable branches all print first | Branch-named lane; not [DxeCore] Length |
| MX-D1 | D — boot11 same Length assert, same location as FD10 | DWC3 pair + merged8 exonerated pre-DxeCore (both post-DxeCore); back to FD3+/LH-a | FX-02/FX-04 per A1/A2 subcase |
| MX-D2 | D-later — MemoryBaseAddress present, hangs at/after `Loading driver` Xhci GUIDs | DWC3 dispatch now live suspect; merged8 ACPI still later | FX-08 dwc3-host revert spec gated here only |
| MX-D3 | D-different — different pre-DxeCore text / no text on boot11 | Treat as C by last line (protocol); do not call D | Map via MX-C1..C9 rows above |

Frozen-predecessor subcase (any class C): last complete line is a
DEBUG predecessor (`CoreInitializeMemoryServices:` pair and/or
partial glyph row, no ASSERT) → LH-d internal FB-writer stall
candidate (R01TRACE §4); only branch naming R01.

## 4. FD12 candidate fix list (prioritized, specs only, gated on photo)

No builds in this lane. Existing patch
`patches/a71pkg-seclog-restore.patch` is **NOT recommended pre-photo**:
it restores SecLogSerialPortLib (DEBUG dark on screen, sec_log-only),
destroying the bisect photo channel before class is known.

| Pri | Fix spec (patch file) | Branch trigger |
|---|---|---|
| FX-01 | **HOLD — no patch.** Do not apply `a71pkg-seclog-restore.patch`; do not build FD12 fix pre-photo | All branches pre-photo; seclog only as FX-05 discriminator |
| FX-02 | Fold R18 into memmap patches: `a71pkg-memmap-fwregions.patch` emit tail as `{"DXE Heap", 0x9A900000, 0x01300000, …Conv…}`; `a71pkg-memmap-reserved.patch` emit tail `{"DXE Heap", 0x9A917000, 0x012E9000, …Conv…}` in-patch (keep Reserv carves production) | Class B (MX-B1) or C1 (MX-C1); R0911TRACE/R08TRACE fix sketches |
| FX-03 | Enlarge named segment toward pristine length via FX-02 patches (no code patch); if A1 on FD2, **not triggered** — pristine-base lane owns | A1 verbatim with Length <0x1D2000 only |
| FX-04 | NEW spec `patches/a71pkg-memprot-floor.patch` (spec only): floor envelope after MemoryProtectionSupport.c:640-642 (Start align-up, End &= ~EFI_PAGE_MASK, End<Start⇒End=Start), optional middle-endpoint floor :678-679 (MEMPROT3 §5) | MX-A2 :529 verbatim photo contradicting RO-05 only |
| FX-05 | **Discriminator-probe only:** `a71pkg-seclog-restore.patch` (existing) + mandatory sec_log readout plan replacing photo protocol | Class C frozen FB predecessor (no ASSERT, partial/complete pre-line) only; result still-A exonerates R01 |
| FX-06 | No patch spec — exception-dump lane (PC/ESR/FAR verbatim) / DXEASSERT file(line) lane owns fix identity | MX-C7 / MX-C3 |
| FX-07 | Exclusion specs (build FD10 stack minus one): minus `a71pkg-memmap-msa.patch` R08 (re-anchor pristine head, WLAN carve in fwregions); minus `a71pkg-memmap-reserved2.patch` R12; restore `PcdPlatformBootTimeOut\|0`+`PcdImageLargeAddressLoad\|FALSE` vs `a71pkg-mu-sister-sync.patch` R14 | B-branch backups after FX-02 still hangs; R08TRACE/R1214TRACE sketches |
| FX-08 | Revert spec for `a71pkg-dwc3-host.patch` (drop Xhci pair from DXE.inc/APRIORI.inc) | MX-D2 D-later with Xhci Loading-driver last line only |

Excluded as FD12 fixes: `a71pkg-seclog-restore.patch` pre-photo
(FX-01/FX-05), CheckSum descriptor patch on MX-A3 (none exists;
premise falsified instead), any memmap patch on class A (R08/R09/R11
absent at FD2).

## 5. Harness / seed / logs

- `scripts/test-hangsynth.py` (stdlib only): asserts ruled-out count
  (RO-01..10 = 10), suspect names R08/R09/R11/R01, matrix classes
  A/B/C/D (+D-later/D-different, MX rows = 17), live LH-a..d, snapshot
  tokens (DXEASSERT landed, APCENSUS ABSENT), margins
  (0x794000/0x966000/0x1D2000/144/136), seclog NOT-recommended token.
  Logs: `logs/phase-hangsynth-test.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth/`,
  flips class token `| MX-A1 |` → `| MX-Z1 |`, seeded verify must
  FAIL rc1; production audit untouched (sha before/after asserted).
- Cleanup: `tmp/phase-hangsynth/` removed; harness re-run PASS
  post-cleanup.
