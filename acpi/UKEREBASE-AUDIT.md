# UKEREBASE audit — uke-gccbcr-fix rebased onto uke-wiring-fix (host-only)

Lane UKEREBASE. Scratch `tmp/phase-ukerebase/` only (clone deleted at
lane end, verified empty). No device touched. **No Windows build
performed or claimed: no MSVC/WDK on this Linux host.** Deliverables:
`patches/uke-gccbcr-fix2.patch`, `scripts/test-ukerebase.py`, this
file, `logs/phase-ukerebase-*.log`.

## Canonical stack order

Source: `https://github.com/MuxYang/uke-woa-repository` @
`7051f4a6b0376fd01fc9b2f9d90ec65c7d826060` (shallow clone to own tmp).

```
port1 -> port2 -> wiring -> gccbcr-fix2
patches/uke-ufs-sm7150-port.patch
patches/uke-ufs-sm7150-port2.patch
patches/uke-wiring-fix.patch
patches/uke-gccbcr-fix2.patch   (this lane)
```

patches/uke-buildfix.patch excluded from the stack: it is NEGATIVE,
comment-only, no diff ("Do not git-apply this file",
`acpi/UKEBUILD-AUDIT.md` §Buildfix patch), so there is no buildfix
step to place in the canonical order.

**Supersession:** patches/uke-gccbcr-fix2.patch supersedes
patches/uke-gccbcr-fix.patch in the combined stack — integrators
use fix2 after wiring. The old patch is NOT deleted (kept in tree;
push lane territory) and still describes the port1+port2-only branch.

## 1. Conflict reproduction (old gccbcr after wiring rc1)

Pristine clone → port1 (check/apply rc=0) → port2 (rc=0) → wiring
(rc=0) → old gccbcr: `error: patch failed:
drivers/uke-ufs/src/uke_ufs_hw.h:121` / `patch does not apply`,
check and apply both rc=1 (`logs/phase-ukerebase-apply.log`).
Matches UKEWINBUILD-AUDIT §1 (reverse order wiring-after-gccbcr also
rc1 at hw.h:128, proven there).

## 2. Diagnosis — overlapping hw.h comment/define block

Both patches are sibling branches off the same port1+port2 tree:
`index c3da35b..` for `uke_ufs_hw.h` in both. Wiring expands the GCC
comment above the defines and keeps the defines; old gccbcr's hunk
expects the original 2-line comment and deletes the defines.
Full quotes: `logs/phase-ukerebase-diagnose.log`. Key lines:

Wiring (`@@ -128,13 +128,20 @@`, base c3da35b..887eece):
```
 /* GCC registers (mainline gcc-sm7150.c:2672-2678,2914): NOT reachable via
- * the 0x14000 UFS0 mapping (GCC base 0x100000) -- TODO-register only. */
+ * the 0x14000 UFS0 mapping (GCC base 0x100000) -- TODO-register only.
+ * UKEFIX NEGATIVE: no GCC resource/second mapping exists, and
+ * UkeUfsRegWrite(0x77000) would hit MmioBase+0x77000 (0x1DFB000), not
+ * GCC 0x0177000. Wiring needs a GCC _CRS resource + second mapped base
+ * plus sourced BCR/GDSC bit sequences (none in this header today). */
 #define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u /* GCC_UFS_PHY_BCR @0x0177000 */
 #define UFS_SM7150_GCC_UFS_PHY_GDSC_OFF 0x77004u /* ufs_phy_gdsc.gdscr @0x0177004 */
```

Old gccbcr (`@@ -121,16 +123,32 @@`, base c3da35b..7634642):
```
 #define UFS_SM7150_ICE_CLK_MAX_HZ      300000000u /* core_clk_ice 300 MHz; op-freq 300 MHz */
-/* GCC registers (mainline gcc-sm7150.c:2672-2678,2914): NOT reachable via
- * the 0x14000 UFS0 mapping (GCC base 0x100000) -- TODO-register only. */
-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u /* GCC_UFS_PHY_BCR @0x0177000 */
-#define UFS_SM7150_GCC_UFS_PHY_GDSC_OFF 0x77004u /* ufs_phy_gdsc.gdscr @0x0177004 */
+/* GCCBCR verdict B ... REMOVED ... */
```

Same context lines, incompatible edits → hw.h:121 reject. Cause is
textual only; the hwinit.c hunks of the two patches are disjoint.

## 3. Rebased patch (fix2)

`patches/uke-gccbcr-fix2.patch` (`index 887eece..10dcea6`, wiring
blob as base): single file `drivers/uke-ufs/src/uke_ufs_hw.h`,
hunk `@@ -127,14 +127,20 @@`. It deletes both wrong-address defines
(`UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u`, `_GDSC_OFF 0x77004u` —
GCC-relative offsets, PA 0x177000/0x177004, not 0x14000 BAR offsets;
semantics per GCCBCR-AUDIT verdict B: firmware-owned, defines unused)
and replaces wiring's expanded GCC comment block (8 lines: 6 comment
+ 2 defines) with the 14-line GCCBCR verdict-B comment. No other
change: old gccbcr's hw.h top/ICE comment hunks and hwinit.c comment
hunks are deliberately not carried (lane spec: no other change vs
wiring tree); no code path changes (defines had zero references).

## 4. Final-tree proof

Fresh clone, all four patches `git apply --check` + `git apply`
rc=0 each (`logs/phase-ukerebase-apply-fix2.log`). Combined
`git diff --stat` vs pristine: 7 files, +510/−40.

Greps on final tree (`logs/phase-ukerebase-greps.log`):
- BCR/GDSC defines: **absent** (`#define ..._BCR_OFF`/`_GDSC_OFF`,
  `0x77000u`, `0x77004u` → NONE).
- INF `ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150` **present**
  (`uke_ufs.inf:34`, plus plain `ACPI\QCOM24A5` `:33` and
  `&REV_0001` `:35`).
- Verdict-B comment present (`hw.h:131`); wiring TLMM119 NEGATIVE
  comment + pin define retained, stub still `return FALSE`,
  PhyCal entries 63.

Diff proof vs wiring-only tree: `diff -rq` of wiring snapshot vs
final `drivers/uke-ufs` lists **only** `src/uke_ufs_hw.h` differing
(`logs/phase-ukerebase-apply-fix2.log`, `...-greps.log`). The only
change vs the wiring tree is the §3 block: the two define lines
deleted, their comment replaced — no other file, no INF/TLMM change.

## Harness

`python3 scripts/test-ukerebase.py` (stdlib only):
- Clone mode (patched tree present): defines absent, INF
  SUBSYS/REV/plain, wiring TLMM retained, stub FALSE, PhyCal 63,
  fix2 targets/index-base, old patch intact.
- Static mode (post-cleanup): same classes vs patch files + this
  audit; prints mode. Must PASS after scratch deletion.
- Seed (clone mode): restores the deleted BCR define
  `0x77000u` in a tmp copy of the patched hw.h → `defines-absent`
  FAIL, exit 1; seed copy removed by the harness.

Recreate scratch (deleted at lane end, verified empty):
```sh
mkdir -p tmp/phase-ukerebase
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-ukerebase/uke
git -C tmp/phase-ukerebase/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
git -C tmp/phase-ukerebase/uke apply $PWD/patches/uke-ufs-sm7150-port.patch
git -C tmp/phase-ukerebase/uke apply $PWD/patches/uke-ufs-sm7150-port2.patch
git -C tmp/phase-ukerebase/uke apply $PWD/patches/uke-wiring-fix.patch
git -C tmp/phase-ukerebase/uke apply $PWD/patches/uke-gccbcr-fix2.patch
python3 scripts/test-ukerebase.py
```
