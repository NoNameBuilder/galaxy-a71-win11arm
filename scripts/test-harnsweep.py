#!/usr/bin/env python3
"""HARNSWEEP harness (stdlib only, host-only).

Embeds the HARNSWEEP-AUDIT.md sweep snapshot: total/run/pass/fail/skip
counts and the PASS/FAIL/SKIP harness name lists from the post-cleanup
sweep (default-mode runs, 120s timeout, no --seed args). Snapshot taken
before this file existed, so test-harnsweep.py itself is not listed and
the live scripts/test-*.py count is NOT asserted (concurrent lanes add
harnesses); instead every listed name must still exist on disk.

Asserts: count arithmetic (PASS+FAIL=RUN, RUN+SKIP=TOTAL, list lengths
== counts), lists disjoint + duplicate-free, FAIL/PASS/SKIP names are a
subset of the embedded inventory, and each listed script exists.
--seed flips one PASS name token (test- -> test-seed-) in the working
list: existence/subset asserts must FAIL -> exit 1 (SEED-DETECTED).
Exit: 0 PASS, 1 FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
TOTAL = 198
RUN = 187
PASS = 117
FAIL = 70
SKIP = 11
PASS_NAMES = [
    "test-apcensus.py",
    "test-assertscan.py",
    "test-audiostk.py",
    "test-bdswin.py",
    "test-binsize.py",
    "test-bisect-pack.py",
    "test-bisectproto.py",
    "test-bisectready.py",
    "test-boot10.py",
    "test-boot12pack.py",
    "test-camp.py",
    "test-cap128.py",
    "test-checkfix.py",
    "test-checkint.py",
    "test-chksum.py",
    "test-cntvct.py",
    "test-cpudxe.py",
    "test-debugcap.py",
    "test-devsweep.py",
    "test-dispdxe.py",
    "test-dwc3vendor.py",
    "test-dxeassert.py",
    "test-dxeseq.py",
    "test-envdxe.py",
    "test-exchandler.py",
    "test-falseassert.py",
    "test-fbserial.py",
    "test-fd10-stack.py",
    "test-fd10fv.py",
    "test-fd11build.py",
    "test-fd11build2.py",
    "test-fd11defint.py",
    "test-fd11vendor.py",
    "test-fd9.py",
    "test-flashready.py",
    "test-fvsize.py",
    "test-gap529.py",
    "test-gccbcr.py",
    "test-gcd.py",
    "test-gcd2357.py",
    "test-gpuwin.py",
    "test-guide2.py",
    "test-guide3.py",
    "test-guide4.py",
    "test-guide5.py",
    "test-hakiosdiff.py",
    "test-hang.py",
    "test-hangsynth.py",
    "test-hobpool.py",
    "test-hobsrc.py",
    "test-hobzero.py",
    "test-inbox12.py",
    "test-iort-sid.py",
    "test-isohunt.py",
    "test-isospec.py",
    "test-manifest.py",
    "test-mcfgint.py",
    "test-mcfgstack.py",
    "test-memprot.py",
    "test-memprot2.py",
    "test-memprot3.py",
    "test-merged7.py",
    "test-mmualoc.py",
    "test-muperfect2.py",
    "test-pack9.py",
    "test-pageassert.py",
    "test-pepwin.py",
    "test-pilfw.py",
    "test-ppc3.py",
    "test-prodimg2.py",
    "test-push10.py",
    "test-push11.py",
    "test-push12.py",
    "test-push13.py",
    "test-push14.py",
    "test-push15.py",
    "test-push16.py",
    "test-push17.py",
    "test-push3.py",
    "test-push9.py",
    "test-q6afe.py",
    "test-r01trace.py",
    "test-r08trace.py",
    "test-r0911trace.py",
    "test-r1214trace.py",
    "test-readback.py",
    "test-readme-status.py",
    "test-readme2.py",
    "test-readme3.py",
    "test-recoveryalt.py",
    "test-repro8.py",
    "test-rowstriage.py",
    "test-rtcflash.py",
    "test-seclog.py",
    "test-secmain.py",
    "test-secphit.py",
    "test-sectouch.py",
    "test-spkamp.py",
    "test-stockboot.py",
    "test-stockhunt.py",
    "test-subsys.py",
    "test-tasadapt.py",
    "test-tasdefaults.py",
    "test-tasstage.py",
    "test-taswin.py",
    "test-touchstage.py",
    "test-touchvendor.py",
    "test-ufswin.py",
    "test-ukebuild.py",
    "test-ukefix.py",
    "test-ukerebase.py",
    "test-ukestage.py",
    "test-ukewinbuild.py",
    "test-valmem.py",
    "test-vendrv.py",
    "test-winhostspec.py",
    "test-wlanwin.py"
]
FAIL_NAMES = [
    "test-amssrecover.py",
    "test-audint.py",
    "test-audio-acpi.py",
    "test-audstack.py",
    "test-audwin.py",
    "test-boot11.py",
    "test-chksum2.py",
    "test-cleanup.py",
    "test-docpush.py",
    "test-dxepost.py",
    "test-espdest.py",
    "test-fd11iasl.py",
    "test-fd11prep.py",
    "test-fdmemmap.py",
    "test-gpu-imm.py",
    "test-heap2int.py",
    "test-image-rehearsal.py",
    "test-mcfg.py",
    "test-merge8.py",
    "test-merged6.py",
    "test-muperfect.py",
    "test-pilextrecover.py",
    "test-pilpgmrecover.py",
    "test-pilwin.py",
    "test-pit.py",
    "test-prodreh.py",
    "test-push18.py",
    "test-push19.py",
    "test-push2.py",
    "test-push20.py",
    "test-push21.py",
    "test-push22.py",
    "test-push23.py",
    "test-push24.py",
    "test-push25.py",
    "test-push26.py",
    "test-push27.py",
    "test-push28.py",
    "test-push29.py",
    "test-push30.py",
    "test-push31.py",
    "test-push32.py",
    "test-push33.py",
    "test-push34.py",
    "test-push35.py",
    "test-push36.py",
    "test-push4.py",
    "test-push5.py",
    "test-push6.py",
    "test-push7.py",
    "test-push8.py",
    "test-scriptdiff.py",
    "test-sdslot-acpi.py",
    "test-sensors-acpi.py",
    "test-taswimfix.py",
    "test-taswimint.py",
    "test-testguide-push.py",
    "test-testguide.py",
    "test-touchhunt.py",
    "test-touchint.py",
    "test-touchwin.py",
    "test-ukeint.py",
    "test-val6035.py",
    "test-vendorpop.py",
    "test-verify2.py",
    "test-verify3.py",
    "test-verifydrv.py",
    "test-winpebuild.py",
    "test-winpechk.py",
    "test-winpeploy.py"
]
SKIP_NAMES = [
    "test-dwc3-hunt.py",
    "test-preinjected-wim.py",
    "test-prodimg.py",
    "test-production-e2e.py",
    "test-production-image.py",
    "test-uke-port2.py",
    "test-wim-stage.py",
    "test-winimg.py",
    "test-winpe-image.py",
    "test-winpeint.py",
    "test-winpesynth.py"
]
ALL_NAMES = PASS_NAMES + FAIL_NAMES + SKIP_NAMES
fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        fails.append(name)
    return ok

def main():
    seed = "--seed" in sys.argv[1:]
    pass_names = list(PASS_NAMES)
    if seed:
        pass_names[0] = pass_names[0].replace("test-", "test-seed-", 1)
        print(f"SEED flipped PASS token: {PASS_NAMES[0]} -> {pass_names[0]}")
    all_names = pass_names + FAIL_NAMES + SKIP_NAMES
    check("count PASS+FAIL == RUN", len(pass_names) + len(FAIL_NAMES) == RUN,
          f"{len(pass_names)}+{len(FAIL_NAMES)} vs RUN={RUN}")
    check("count RUN+SKIP == TOTAL", RUN + SKIP == TOTAL, f"{RUN}+{SKIP} vs TOTAL={TOTAL}")
    check("embedded PASS == len(PASS_NAMES)", PASS == len(PASS_NAMES))
    check("embedded FAIL == len(FAIL_NAMES)", FAIL == len(FAIL_NAMES))
    check("embedded SKIP == len(SKIP_NAMES)", SKIP == len(SKIP_NAMES))
    check("embedded TOTAL == len(all)", TOTAL == len(all_names), f"{TOTAL} vs {len(all_names)}")
    check("lists duplicate-free", len(set(all_names)) == len(all_names))
    check("lists disjoint", set(pass_names).isdisjoint(FAIL_NAMES)
          and set(pass_names).isdisjoint(SKIP_NAMES) and set(FAIL_NAMES).isdisjoint(SKIP_NAMES))
    check("FAIL names subset of embedded inventory",
          set(FAIL_NAMES) <= set(all_names) and len(FAIL_NAMES) == FAIL)
    missing = [n for n in all_names if not (SCRIPTS / n).is_file()]
    check("every listed harness exists on disk", not missing, f"missing={missing[:3]}")
    bad = [n for n in all_names if not (n.startswith("test-") and n.endswith(".py"))]
    check("all names are scripts/test-*.py", not bad, f"bad={bad[:3]}")
    if seed and fails:
        print(f"SEED-DETECTED: seeded token failed {len(fails)} check(s): {fails}")
    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
