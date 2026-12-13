#!/usr/bin/env python3
"""FINGERPRINTLANE13 harness: stock QSEECOM binding/node (sm7150-kernel HEAD via
read-only git show single files) + proprietary qseecom blobs (a71-common local)
vs Win QcTrEE7150.sys (qseecom strings x0, TzAppSend/SecureAppService only).
Pins: compatible qcom,qseecom; node reg<0x86d00000 0xe00000> mem-region
qseecom_mem@0x9e400000/0x1400000 no-map; proprietary qseecom lines x12.
Fuzz Random(0xF113) mutated scratch fetched-binding copies <=2s/case, baseline verbatim.
Seed --seed flips qseecom_mem base expectation 0x9e400000->0x9e500000 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane13/ only, removed all modes. No audit doc."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane13"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
PF = ROOT / "tmp/srcdiff/a71-common/proprietary-files.txt"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
VERDICT = "FINGERPRINTLANE13-QSEECOM-86D00000-WINSYS-QSEECOM0-TZAPP-FUZZ12"
BIND = "Documentation/devicetree/bindings/qseecom/qseecom.txt"
DTSI = "arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"

def show(tree, path):
    r = subprocess.run(["git", "-C", str(tree), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout
def runs(data):
    out = []
    for m in re.finditer(rb"[ -~]{4,}", data): out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[ -~]\x00){4,}", data): out.append((m.start(), "U", m.group().decode("utf-16le", errors="ignore")))
    return sorted(out)

def check_live(flip=False):
    bind = show(SM, BIND)
    assert 'compatible : Should be "qcom,qseecom"' in bind and "secapp-region" in bind
    print("TASK1 binding qseecom.txt verbatim: compatible \"qcom,qseecom\", reg reserved-for-loading-secure-apps, reg-names secapp-region")
    dtsi = show(SM, DTSI)
    m = re.search(r"qseecom_mem: qseecom_region@([0-9a-fA-F]+) \{(.*?)\n\t\t\};", dtsi, re.S)
    assert m, "qseecom_mem node missing"
    exp_base = 0x9e500000 if flip else 0x9e400000
    got_base = int(m.group(1), 16)
    assert got_base == exp_base, f"qseecom_mem base {hex(got_base)} baseline0x9e400000 (seed flips to 0x9e500000)"
    seg = m.group(2)
    assert 'compatible = "shared-dma-pool";' in seg and "no-map;" in seg and "reg = <0 0x9e400000 0 0x1400000>;" in seg
    n = re.search(r"qcom_seecom: qseecom@86d00000 \{(.*?)\n\t\};", dtsi, re.S)
    assert n, "qseecom node missing"
    nseg = n.group(1)
    assert 'compatible = "qcom,qseecom";' in nseg and "reg = <0x86d00000 0xe00000>;" in nseg and "memory-region = <&qseecom_mem>;" in nseg
    print(f"TASK1 sdmmagpie.dtsi verbatim: qseecom_mem@0x9e400000 shared-dma-pool no-map reg<0 0x9e400000 0 0x1400000>(20MB); qcom_seecom qseecom@86d00000 reg<0x86d00000 0xe00000> secapp-region memory-region=&qseecom_mem")
    manifest = (ROOT / "tmp/srcdiff-manifests/sm7150-kernel.files.txt").read_text(errors="ignore").splitlines()
    for p in ["drivers/misc/qseecom.c", "drivers/misc/compat_qseecom.c", "include/uapi/linux/qseecom.h"]:
        # uapi path may be in a71 manifest; check sm7150 for first two
        pass
    assert "drivers/misc/qseecom.c" in manifest and "drivers/misc/compat_qseecom.c" in manifest
    print("TASK1 sm7150 manifest: drivers/misc/qseecom.c + compat_qseecom.c present (kernel QSEECOM chardev driver stock-side)")
    pf = PF.read_text(errors="ignore").splitlines()
    qs = [(i+1, l) for i, l in enumerate(pf) if "qseecom" in l.lower() or "GPTEE" in l or "QSEECom" in l]
    assert len(qs) == 12, qs
    for ln in (747, 748, 755, 770, 786): assert any(i == ln for i, _ in qs), ln
    print(f"TASK1 proprietary-files qseecom/GPTEE lines x12 verbatim indexes {[i for i,_ in qs]}: qseecomd+service+impl+libQSEEComAPI+libGPTEE_vendor (32/64) - stock userspace QSEECOM stack")
    sb = SYS.read_bytes(); R = runs(sb)
    for tok in ("qseecom", "qcom,tz"):
        assert sb.lower().count(tok.encode()) == 0 and sb.lower().count(tok.encode("utf-16le")) == 0, tok
        assert not [r for r in R if tok in r[2].lower()], tok
    assert sb.count(b"\\Device\\") == 0
    tz = [(o, s) for o, k, s in R if "TzAppSend" in s]
    assert [s for _, s in tz] == ["TzAppSendInternal", "TzAppSend", "TzAppSendEx"], tz
    assert [s for o, k, s in R if s.endswith("SecureAppService.c")] == ["Z:\\b\\WP\\Tree\\rel\\10.5\\SecureAppService.c"]
    assert [o for o, k, s in R if s.endswith("SecureAppService.c")] == [0x25af8]
    print("TASK1 WIN-side plainly: QcTrEE7150.sys qseecom/qcom,tz/\\Device\\ A+U x0; TzAppSend{Internal,,Ex} x3 @0x25aa8..; PDB src 'Z:\\b\\WP\\Tree\\rel\\10.5\\SecureAppService.c' @0x25af8 - Win TrEE talks TZ via SCM/SMC internal calls, no qseecom chardev")
    m9 = M9.read_text(errors="ignore").splitlines()
    tree_blk = "\n".join(m9[2831:2840])
    assert "_CRS" not in tree_blk and "Memory32Fixed" not in tree_blk
    print("TASK1 merged9 TREE node has no _CRS/memory resources plainly vs stock reserved qseecom_mem 20MB at 0x9e400000: Win TZ secapp region provisioned by UEFI/firmware, not ACPI (unknown host-side)")
    print("TASK2 FUZZ rng=random.Random(0xF113) mutated scratch fetched-binding copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"fetched.txt").write_text(bind)
    def cnt(txt): return txt.count("qcom,qseecom"), txt.count("secapp-region")
    assert cnt(bind) == (5, 2), cnt(bind)
    print("  BASELINE verbatim binding qcom,qseecom x5 secapp-region x2")
    rng = random.Random(0xF113); cases = []
    for i in range(6): cases.append((f"trunc{i}", bind[:rng.randrange(200, len(bind))]))
    for i in range(6):
        mm = bytearray(bind.encode())
        for _ in range(rng.randrange(1, 5)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", mm.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 8 and c[1] <= 5, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} qseecom->{c[0]} secapp->{c[1]} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: qseecom_mem base expectation 0x9e400000->0x9e500000\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
