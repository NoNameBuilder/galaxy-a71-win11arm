#!/usr/bin/env python3
"""STABILITY243 harness (+all-sister census 27 + irq-trigger stock-NONE WARN landing + cascades) (stdlib only): drivers-first census.

Vendor driver INFs (vendor/drivers, 111 UTF-16LE incl. bootlane252 uke_ufs.inf) vs merged9 DSL HWIDs
(read-only) and upstream proprietary-files.txt (a71-device/a71-common,
single-file git show only). Two CatalogFile typo fixes (lane220, driver
domain text):
  Extensions/Audio/Device/qcauddev_ext7150.inf
    before size=10904 sha12=c807f2232f63 CatalogFile=qcauddev7150_ext.cat
    after  size=10904 sha12=e2e7852c6c1a CatalogFile=qcauddev_ext7150.cat
  Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf
    before size=478906 sha12=e545d3bcdefc CatalogFile=qcaudminiportCLS_Extension7150.cat
    after  size=478900 sha12=803d5183cc1b CatalogFile=qcaudminiport_extension7150.cat
Fuzz Random(0xB243) on mutated scratch INF copies (decode+regex, never
raise, <=2s/case); baseline SUMMARY verbatim; --seed flips first malformed
case -> FAIL rc1. Scratch tmp/phase-stability243/ cleaned+verified absent.
No compiles. patches/ census count line only (drivers first).
"""
import collections
import os
import hashlib
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-stability243"
VENDOR = ROOT / "vendor/drivers"
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
SEED = 0xB243
NCASES = 12
HWID_RE = re.compile(r"(?:ACPI\\)?(QCOM[0-9A-F]{4}|VEN_QCOM)")
CAT_RE = re.compile(r"CatalogFile(?:\.\w+)?\s*=\s*([^\r\n;]+)", re.I)  # lane222: .NT suffix + lowercase Catalogfile (supersedes lane220/221 none=6)
FIXED = {
    "vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.inf":
        (10904, "e2e7852c6c1a", "qcauddev7150_ext.cat", "qcauddev_ext7150.cat"),
    "vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf":
        (478900, "803d5183cc1b", "qcaudminiportCLS_Extension7150.cat", "qcaudminiport_extension7150.cat"),
}
EXP_DSL_NO_INF = ["QCOM1409", "QCOM1471", "QCOM149F", "QCOM2466"]  # QCOM24A5 dropped: bootlane252 uke_ufs.inf binds it (parallel promotion)
EXP_SRC_ABSENT = [("vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf", "qcaudminiportti7150.sys"),
                  ("vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf", "qcauddevti7150.sys"),
                  ("vendor/drivers/uke_ufs/uke_ufs.inf", "uke_ufs.sys")]  # bootlane252 uke draft: sys absent (build pending)
# Plain [SourceDisksFiles] only; arch-section qcdx12arm32um7150.dll ref (DXKM) briefed, not counted.
EXP_PROP = {"a71-device": (428, sorted(["Bluetooth_cal.acdb", "Codec_cal.acdb", "General_cal.acdb",
                                        "Global_cal.acdb", "Handset_cal.acdb", "Hdmi_cal.acdb",
                                        "Headset_cal.acdb", "Speaker_cal.acdb", "workspaceFile.qwsp"])),
            "a71-common": (721, sorted(["Data.msc", "apbtfw11.tlv", "apnv11.bin", "bdwlan.bin",
                                       "ipa_fws.elf", "libdsp_streamer_skel.so"]))}


def read_inf_bytes(b):
    return b.decode("utf-16", errors="replace")


def main():
    t0 = time.time()
    seed_mode = "--seed" in sys.argv[1:]
    fails = []
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        # --- Census ---
        infs = sorted(VENDOR.rglob("*.inf"))
        patch_count = len(list((ROOT / "patches").glob("*.patch")))
        print(f"DRV-CENSUS infs={len(infs)} patchesCountLine={patch_count}")
        if len(infs) != 111 or patch_count != 86:
            fails.append(f"census drift infs={len(infs)} patches={patch_count} expect 111/86")
        bom = sum(1 for p in infs if p.read_bytes()[:2] == b"\xff\xfe")
        print(f"DRV-ENC utf16BOM={bom}/111")
        if bom != 111:
            fails.append(f"utf16 BOM count {bom} != 111")
        remote = [p for p in infs if p.name == "qcremotefs7150.inf"]
        rshas = {hashlib.sha256(p.read_bytes()).hexdigest()[:12] for p in remote}
        print(f"DRV-DUP qcremotefs7150.inf x{len(remote)} sha12s={sorted(rshas)}")
        if len(remote) != 3 or rshas != {"2b875b4d2c75"}:
            fails.append(f"remotefs dup drift n={len(remote)} shas={rshas}")

        # --- Fixed CatalogFile tokens/shas (before recorded in docstring) ---
        for rel, (exp_size, exp_sha12, old_tok, new_tok) in FIXED.items():
            p = ROOT / rel
            b = p.read_bytes()
            txt = read_inf_bytes(b)
            m = CAT_RE.search(txt)
            got_cat = m.group(1).strip().strip('"') if m else "<none>"
            ok = (p.stat().st_size == exp_size and hashlib.sha256(b).hexdigest()[:12] == exp_sha12
                  and got_cat == new_tok and old_tok not in txt and (p.parent / new_tok).exists())
            print(f"DRV-FIX {rel} size={p.stat().st_size} sha12={hashlib.sha256(b).hexdigest()[:12]} catalog={got_cat} resolves={ok}")
            if not ok:
                fails.append(f"lane220 fix drift {rel} catalog={got_cat}")

        # --- CatalogFile + SourceDisksFiles classification (case-insensitive) ---
        all_lowers = {q.name.lower() for q in VENDOR.rglob("*") if q.is_file()}
        cat_cls = collections.Counter()
        nocat = []
        src_cls = collections.Counter()
        src_absent = []
        inf_hw = {}
        for p in infs:
            rel = str(p.relative_to(ROOT))
            txt = read_inf_bytes(p.read_bytes())
            inf_hw[rel] = set(HWID_RE.findall(txt))
            adj = {q.name.lower() for q in p.parent.iterdir() if q.is_file()}
            m = CAT_RE.search(txt)
            if not m:
                cat_cls["none"] += 1
                nocat.append(rel)
            else:
                cat = m.group(1).strip().strip('"')
                if cat.lower() in adj:
                    cat_cls["adjacent"] += 1
                elif cat.lower() in all_lowers:
                    cat_cls["elsewhere"] += 1
                else:
                    cat_cls["absent"] += 1
            sec = re.search(r"\[SourceDisksFiles\](.*?)(?=\n\[|\Z)", txt, re.S)
            if sec:
                for line in sec.group(1).splitlines():
                    line = line.strip()
                    if not line or line.startswith(";"):
                        continue
                    fn = line.split("=")[0].strip().strip('"')
                    if not fn:
                        continue
                    if fn.lower() in adj:
                        src_cls["adjacent"] += 1
                    elif fn.lower() in all_lowers:
                        src_cls["elsewhere"] += 1
                    else:
                        src_cls["absent"] += 1
                        src_absent.append((rel, fn))
        print(f"DRV-CATALOG cls={dict(cat_cls)} nocat={nocat}")
        if dict(cat_cls) != {"adjacent": 110, "absent": 1}:
            fails.append(f"catalog classification drift {dict(cat_cls)} expect adjacent110/absent1/none0 wide-regex (absent=uke_ufs.cat bootlane252 build-pending)")
        print(f"DRV-SOURCEDISKS cls={dict(src_cls)} absent={src_absent}")
        if dict(src_cls) != {"adjacent": 208, "elsewhere": 310, "absent": 3} or \
                sorted(src_absent) != sorted(EXP_SRC_ABSENT):
            fails.append(f"sourcedisks drift {dict(src_cls)} absent={src_absent} (TI/arm32 payloads: brief to drivers domain, no text fix)")

        # --- HWID cross-check vs merged9 DSL (read-only) ---
        allhw = set().union(*inf_hw.values()) if inf_hw else set()
        dsl_txt = DSL.read_text(errors="replace")
        cids = set(re.findall(r'"(QCOM[0-9A-F]{4})"', dsl_txt))
        qcom_only = allhw - {"VEN_QCOM"}
        dsl_no_inf = sorted(cids - qcom_only)
        ven_infs = [r for r, hs in inf_hw.items() if "VEN_QCOM" in hs]
        nohw_infs = [r for r, hs in inf_hw.items() if not hs]
        orphan_infs = [r for r, hs in inf_hw.items() if (hs - {"VEN_QCOM"}) and not ((hs - {"VEN_QCOM"}) & cids)]
        print(f"DRV-HWID distinct={len(allhw)} qcom+ven matched={len(cids & qcom_only)}/{len(cids)} dslNoInf={dsl_no_inf} infOnly={len(qcom_only - cids)} venInfs={len(ven_infs)} noHwidInfs={len(nohw_infs)} orphanInfs={len(orphan_infs)}")
        print(f"DRV-SUMMARY-BASELINE infs=111 utf16=111 catalogAdjacent=110 catalogAbsent=1 catalogNone=0 srcAbsent=3 dslMatched=65/69 dslNoInf={len(dsl_no_inf)} ven={len(ven_infs)} noHwid={len(nohw_infs)} orphan={len(orphan_infs)}")
        if dsl_no_inf != EXP_DSL_NO_INF or len(cids & qcom_only) != 65 or len(qcom_only - cids) != 64 \
                or len(ven_infs) != 32 or len(nohw_infs) != 6 or len(orphan_infs) != 26:
            fails.append(f"HWID cross-check drift dslNoInf={dsl_no_inf} matched={len(cids & qcom_only)} infOnly={len(qcom_only - cids)} ven={len(ven_infs)} noHwid={len(nohw_infs)} orphan={len(orphan_infs)}")

        # --- [Version] header census: Class (normalized lower), Provider, DriverVer ---
        hdr_cls = collections.Counter()
        noprov = []
        nodriverver = []
        for rel in sorted(inf_hw):
            txt = read_inf_bytes((ROOT / rel).read_bytes())
            m = re.search(r"^Class\s*=\s*([^\r\n;]+)", txt, re.M)
            hdr_cls[m.group(1).strip().lower() if m else "<none>"] += 1
            if not re.search(r"^Provider\s*=", txt, re.M):
                noprov.append(rel)
            if not re.search(r"^DriverVer\s*=", txt, re.M):
                nodriverver.append(rel)
        exp_hdr = {"system": 57, "extension": 21, "camera": 5, "net": 4, "softwarecomponent": 4, "usbdevice": 4,
                   "bluetooth": 2, "computer": 2, "hidclass": 2, "media": 2, "ports": 2, "battery": 1,
                   "display": 1, "nettrans": 1, "sensor": 1, "usb": 1, "scsiadapter": 1}  # +uke_ufs.inf bootlane252
        exp_noprov = ["vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf",
                      "vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf"]
        print(f"DRV-HEADER classes={dict(sorted(hdr_cls.items()))} noprov={noprov} nodriverver={nodriverver}")
        if dict(hdr_cls) != exp_hdr or noprov != exp_noprov or nodriverver:
            fails.append(f"[Version] header drift classes={dict(hdr_cls)} noprov={noprov} nodriverver={nodriverver}")

        # --- ServiceBinary=%13%\\ targets classification ---
        sb_cls = collections.Counter()
        sb_absent = []
        for rel in sorted(inf_hw):
            pth = ROOT / rel
            txt = read_inf_bytes(pth.read_bytes())
            adj = {q.name.lower() for q in pth.parent.iterdir() if q.is_file()}
            for m in re.finditer(r"ServiceBinary\s*=\s*%13%\\([^\r\n;]+)", txt):
                fn = m.group(1).strip()
                if fn.lower() in adj:
                    sb_cls["adjacent"] += 1
                elif fn.lower() in all_lowers:
                    sb_cls["elsewhere"] += 1
                else:
                    sb_cls["absent"] += 1
                    sb_absent.append((rel, fn))
        inbox = {(r, f) for r, f in sb_absent if f.lower() == "wudfrd.sys"}
        vendor_absent = sorted(set(sb_absent) - inbox)
        print(f"DRV-SERVICEBINARY cls={dict(sb_cls)} vendorAbsentUnique={vendor_absent} inboxAbsent={sorted(inbox)}")
        exp_vendor_absent = [("vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf", "qcaudminiportti7150.sys"),
                             ("vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf", "qcauddevti7150.sys"),
                             ("vendor/drivers/uke_ufs/uke_ufs.inf", "uke_ufs.sys")]
        if dict(sb_cls) != {"adjacent": 94, "absent": 5} or vendor_absent != exp_vendor_absent or len(inbox) != 1:
            fails.append(f"ServiceBinary drift cls={dict(sb_cls)} vendorAbsent={vendor_absent} inbox={sorted(inbox)} (TI sys variant unknown: brief drivers domain, no text fix)")

        # --- Upstream proprietary-files overlap (single-file git show) ---
        vfiles = {p.name for p in VENDOR.rglob("*") if p.is_file()}
        for repo, (exp_entries, exp_overlap) in EXP_PROP.items():
            r = subprocess.run(["nice", "-n", "10", "git", "-C", str(ROOT / f"tmp/srcdiff/{repo}"),
                                "show", "HEAD:proprietary-files.txt"],
                               capture_output=True, text=True, timeout=120)
            entries = [l.strip().lstrip("-") for l in r.stdout.splitlines()
                       if l.strip() and not l.strip().startswith("#")]
            bases = {pathlib.PurePosixPath(e.split(";")[0].split(":")[0]).name for e in entries}
            overlap = sorted(bases & vfiles)
            print(f"DRV-PROP {repo} rc={r.returncode} entries={len(entries)} overlap={overlap}")
            if r.returncode != 0 or len(entries) != exp_entries or overlap != exp_overlap:
                fails.append(f"proprietary overlap drift {repo} entries={len(entries)} overlap={overlap}")

        # --- Node proposals: timer QCOM1403 / watchdog QCOM1404 / SPSS QCOM1499 ---
        dsl_now = DSL.read_text(errors="replace") if False else (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="replace")
        counts_1499 = {tok: dsl_now.count(tok) for tok in ("QCOM1403", "QCOM1404", "QCOM1499")}
        print(f"NODEPROPOSAL DSL counts={counts_1499} (expect all 0, merged9 read-only)")
        if any(counts_1499.values()):
            fails.append(f"node proposal DSL presence drift {counts_1499} (proposal landed outside this lane?)")
        timer_inf = "vendor/drivers/Drivers/HALs/Timer/HalExtQCTimer7150.inf"
        wdog_inf = "vendor/drivers/Drivers/HALs/WatchDog/HalExtQCWdogTimer7150.inf"
        subsys_inf = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
        exp_lines = {timer_inf: ["QC_TIMERS, ACPI\\QCOM1403", "VEN_QCOM&DEV_100A"],
                     wdog_inf: ["QC_TIMERS, ACPI\\QCOM1404", "VEN_QCOM&DEV_100B"],
                     subsys_inf: ["QCOM1499"]}
        for rel, toks in exp_lines.items():
            txt_i = read_inf_bytes((ROOT / rel).read_bytes())
            ok_i = all(tok in txt_i for tok in toks)
            print(f"NODEPROPOSAL INF {rel} tokensOK={ok_i} expect={toks}")
            if not ok_i:
                fails.append(f"node proposal INF token drift {rel}")
        # Upstream sdmmagpie.dtsi single-file fetch (sm7150-kernel pinned HEAD lane219)
        r_up = subprocess.run(["nice", "-n", "10", "git", "-C", str(ROOT / "tmp/srcdiff/sm7150-kernel"),
                               "show", "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
                              capture_output=True, text=True, timeout=180)
        up = r_up.stdout
        exp_up = ["timer@0x17c20000", 'compatible = "arm,armv7-timer-mem"', "reg = <0x17c20000 0x1000>",
                  "frame-number = <0>", "qcom,wdt@17c10000", 'compatible = "qcom,msm-watchdog"',
                  "reg = <0x17c10000 0x1000>", "sp_mem: sp_region", "SPSS-HLOS ION shared mem",
                  'compatible = "shared-dma-pool"']
        missing_up = [s for s in exp_up if s not in up]
        spss_device_compat = up.count('compatible = "qcom,spss')
        print(f"NODEPROPOSAL UPSTREAM sdmmagpie.dtsi rc={r_up.returncode} bytes={len(up.encode())} sha12={hashlib.sha256(up.encode()).hexdigest()[:12]} missing={missing_up} spssDeviceCompat={spss_device_compat}")
        if r_up.returncode != 0 or missing_up or spss_device_compat != 0:
            fails.append(f"upstream dts evidence drift rc={r_up.returncode} missing={missing_up} spssCompat={spss_device_compat}")
        print("NODEPROPOSAL-ADJUDICATION timer=QCOM1403 GROUNDED(dts timer@0x17c20000+HalExtINF,DSLabsent) watchdog=QCOM1404 GROUNDED(dts qcom,wdt@17c10000+HalExtINF,DSLabsent) spss=QCOM1499 NOT-GROUNDED-AS-DEVICE(dts memory-region-only+subsysINFclaim) landing=proposal-only(DSL read-only; ACPI domain patch discipline)")

        # --- Open-blocker registry (asserted knowns, no invented fixes) ---
        def cat_has(cat_rel, toks):
            b = (ROOT / cat_rel).read_bytes()
            got = {tok: (tok.encode("utf-16le") in b) for tok in toks}
            print(f"REGISTRY-CAT {cat_rel} sha12={hashlib.sha256(b).hexdigest()[:12]} tokens={got}")
            return got
        g = cat_has("vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.cat",
                    ["qcvidencmfth2647180.dll", "qcvidencarm64xum7180.dll"])
        bt = cat_has("vendor/drivers/Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.cat",
                     ["qcbtfmuart8150.inf", "qcbtfmuart8150.sys", "subsys_hdka8150"])
        tree = cat_has("vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.cat",
                       ["qctree8150.sys", "acpi\\qcom0576"])
        touch_cat = cat_has("vendor/drivers/fingertips556a/fingertips556a.cat",
                            ["fingertips556a.inf", "fingertips556a.sys", "acpi\\stft556a"])
        if not (all(g.values()) and all(bt.values()) and all(tree.values()) and all(touch_cat.values())):
            fails.append(f"registry cat token drift gpu={g} bt={bt} tree={tree} touch={touch_cat}")
        print("REGISTRY-CATS gpu=qcdx7150.cat members-are-7180-names bt=qcbtfmuart7150.cat members-are-8150 tree=QcTrEE7150.cat member-qctree8150+hwid-qcom0576 touch=fingertips556a.cat lowercase-members")
        # Touch cat stale-by-construction: cat sha pinned lane1-era while INF token-edited (lane7 known cost)
        touch_inf_sha = hashlib.sha256((ROOT / "vendor/drivers/fingertips556a/FingerTipS556A.inf").read_bytes()).hexdigest()
        touch_cat_sha = hashlib.sha256((ROOT / "vendor/drivers/fingertips556a/fingertips556a.cat").read_bytes()).hexdigest()
        print(f"REGISTRY-TOUCHCAT infSha={touch_inf_sha[:12]} catSha={touch_cat_sha[:12]} catStaleByConstruction=inf-edited-after-cat")
        if touch_cat_sha != "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052":
            fails.append(f"touch cat sha drift {touch_cat_sha}")
        # UFS: uke_ufs.inf text draft landed (bootlane252, parallel); sys/cat absent (build pending)
        ufs_infs = [str(pp) for pp in VENDOR.rglob("*.inf") if "ufs" in pp.name.lower()]
        ufs_content = [str(pp) for pp in VENDOR.rglob("*.inf")
                       if "ufs" in read_inf_bytes(pp.read_bytes()).lower()]
        uke_dir = VENDOR / "uke_ufs"
        uke_files = sorted((q.name, q.stat().st_size) for q in uke_dir.iterdir() if q.is_file())
        print(f"REGISTRY-UFS infBasenames={ufs_infs} infContent={ufs_content} uke_ufs={uke_files}")
        uke_inf_sha = hashlib.sha256((uke_dir / "uke_ufs.inf").read_bytes()).hexdigest() if (uke_dir / "uke_ufs.inf").is_file() else None
        print(f"REGISTRY-UFS ukeInfSha={uke_inf_sha} sysAbsent={not (uke_dir / 'uke_ufs.sys').exists()} catAbsent={not (uke_dir / 'uke_ufs.cat').exists()}")
        if ufs_infs != [str(uke_dir / "uke_ufs.inf")] or ufs_content != ufs_infs or not {("README-STAGING.txt", 237), ("uke_ufs.inf", 3658)} <= set(uke_files) or uke_inf_sha != "2f61c78772a00d1c0484c4f4e05b0746ba9b090e5ad971904d150ed7fe5ac006" or (uke_dir / "uke_ufs.sys").exists() or (uke_dir / "uke_ufs.cat").exists():  # uke evidence txts land mid-run: extras listed in REGISTRY-UFS print
            fails.append(f"UFS registry drift basenames={ufs_infs} content={ufs_content} uke={uke_files}")
        # WiFi/BT firmware refs: adjacent-present (folded 'name gaps' NOT proven host-side; staging layer unknown)
        fw_expect = {"vendor/drivers/Drivers/WLAN/qcwlan7150.inf": ["WLANMDSP.MBN", "bdwlan.bin", "Data.msc"],
                     "vendor/drivers/Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf":
                         ["apbtfw10.tlv", "apbtfw11.tlv", "apnv10.bin", "apnv11.bin", "crbtfw11.tlv",
                          "crbtfw20.tlv", "crbtfw21.tlv", "crnv11.bin", "crnv20.bin", "crnv21.bin"]}
        for rel, names in fw_expect.items():
            pth = ROOT / rel
            adj = {q.name.lower() for q in pth.parent.iterdir() if q.is_file()}
            miss = [n for n in names if n.lower() not in adj]
            print(f"REGISTRY-FW {rel} adjacentMissing={miss} (expect none; staging-copy gaps unknown plainly)")
            if miss:
                fails.append(f"firmware ref drift {rel} missing={miss}")
        print("REGISTRY-SUMMARY ufsHostInf=UKE-DRAFT-PRESENT(sys/cat-absent) gpuCat7180=PINNED btCat8150=PINNED treeCatMismatch=PINNED touchCatStale=PINNED wifiBtFwAdjacent=ALL-PRESENT")

        # --- Checker text-rules vs upstream bindings (checker live read-only) ---
        checker_txt = (ROOT / "scripts/check-acpi.py").read_text(errors="replace")
        m_irq = re.search(r"DT_IRQ_TYPE = \{([^}]+)\}", checker_txt)
        exp_irq_types = {"IRQ_TYPE_NONE": 0, "IRQ_TYPE_EDGE_RISING": 1, "IRQ_TYPE_EDGE_FALLING": 2,
                         "IRQ_TYPE_EDGE_BOTH": 3, "IRQ_TYPE_LEVEL_HIGH": 4, "IRQ_TYPE_LEVEL_LOW": 8}
        got_irq_types = {k: int(v) for k, v in re.findall(r'"(IRQ_TYPE_[A-Z_]+)":\s*(\d+)', m_irq.group(1))} if m_irq else {}
        print(f"CHKBIND DT_IRQ_TYPE checker={got_irq_types}")
        if got_irq_types != exp_irq_types:
            fails.append(f"checker DT_IRQ_TYPE drift {got_irq_types}")
        def upstream_show(path):
            r = subprocess.run(["nice", "-n", "10", "git", "-C", str(ROOT / "tmp/srcdiff/sm7150-kernel"),
                                "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=180)
            return r
        r_irqh = upstream_show("include/dt-bindings/interrupt-controller/irq.h")
        exp_irqh = ["#define IRQ_TYPE_NONE\t\t0", "#define IRQ_TYPE_EDGE_RISING\t1",
                    "#define IRQ_TYPE_EDGE_FALLING\t2", "#define IRQ_TYPE_LEVEL_HIGH\t4",
                    "#define IRQ_TYPE_LEVEL_LOW\t8"]
        miss_irqh = [s for s in exp_irqh if s not in r_irqh.stdout]
        # EDGE_BOTH is expression form upstream
        both_ok = "#define IRQ_TYPE_EDGE_BOTH\t(IRQ_TYPE_EDGE_FALLING | IRQ_TYPE_EDGE_RISING)" in r_irqh.stdout
        print(f"CHKBIND irq.h rc={r_irqh.returncode} missing={miss_irqh} edgeBothExpr={both_ok}")
        if r_irqh.returncode != 0 or miss_irqh or not both_ok:
            fails.append(f"upstream irq.h drift missing={miss_irqh} both={both_ok}")
        r_gic = upstream_show("include/dt-bindings/interrupt-controller/arm-gic.h")
        print(f"CHKBIND arm-gic.h rc={r_gic.returncode} GIC_SPIdef={'#define GIC_SPI 0' in r_gic.stdout} GIC_PPIdef={'#define GIC_PPI 1' in r_gic.stdout}")
        if r_gic.returncode != 0 or "#define GIC_SPI 0" not in r_gic.stdout or "#define GIC_PPI 1" not in r_gic.stdout:
            fails.append("upstream arm-gic.h GIC_SPI/PPI define drift")
        r_pdcb = upstream_show("Documentation/devicetree/bindings/interrupt-controller/qti,pdc.txt")
        pb = r_pdcb.stdout
        print(f"CHKBIND qti,pdc.txt rc={r_pdcb.returncode} sdmmagpieCompat={chr(34)+'qcom,pdc-sdmmagpie'+chr(34) in pb} pdcPins={'qcom,pdc-pins' in pb} pdcRangesCount={pb.count('qcom,pdc-ranges')} cells3={'Value must be 3.' in pb}")
        if r_pdcb.returncode != 0 or '"qcom,pdc-sdmmagpie"' not in pb or "qcom,pdc-pins" not in pb or pb.count("qcom,pdc-ranges") != 0:
            fails.append("upstream qti,pdc binding drift")
        r_pm = upstream_show("arch/arm64/boot/dts/qcom/sdmmagpie.dtsi")
        pm = r_pm.stdout
        n_wp_gs = pm.count("<&pdc GIC_SPI")
        n_wp_dig = len(re.findall(r"<&pdc \d+", pm))
        print(f"CHKBIND upstream sdmmagpie.dtsi rc={r_pm.returncode} pdcGicSpiRefs={n_wp_gs} digitRefs={n_wp_dig} pdcRanges={pm.count('pdc-ranges')} pdcPins={pm.count('pdc-pins')} compatSdmmagpie={chr(34)+'qcom,pdc-sdmmagpie'+chr(34) in pm}")
        if r_pm.returncode != 0 or n_wp_gs != 3 or n_wp_dig != 0 or pm.count("pdc-ranges") != 0:
            fails.append(f"upstream sdmmagpie pdc form drift gs={n_wp_gs} dig={n_wp_dig}")
        # Local mainline dialect the checker was built for
        local_pm = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
        local_txt = local_pm.read_text(errors="replace") if local_pm.is_file() else ""
        exp_triples = "qcom,pdc-ranges = <0 480 94>, <94 609 31>, <125 63 1>;"
        print(f"CHKBIND local sm7150.dtsi exists={local_pm.is_file()} triplesExact={exp_triples in local_txt} rangesCount={local_txt.count('qcom,pdc-ranges')}")
        if exp_triples not in local_txt:
            fails.append("local sm7150.dtsi pdc-ranges triples drift")
        ref_pat = ('\\s+(\\d+)\\b' in checker_txt)  # parse_pdc digit-form ref pattern
        print(f"CHKBIND checker parse_pdc refPatternDigitOnly={ref_pat} checkerUsesRanges={'qcom,pdc-ranges' in checker_txt} checkerUsesPins={'qcom,pdc-pins' in checker_txt}")
        print("CHKBIND-ADJUDICATION irqTypes=MATCH-upstream6/6 gicDefs=MATCH checkerPdcDialect=local-mainline-ranges-triples upstreamStockDialect=pins-binding+<&pdc GIC_SPI n>refs(NOT digit-form) proposal=checker-domain-optionally-accept-GIC_SPI-ref-form(brief-only)")
        if "qcom,pdc-ranges" not in checker_txt:
            fails.append("checker parse_pdc ranges token vanished")

        # --- DSL-no-INF ids: roles in merged9 (read-only) + INF coverage + upstream dts ---
        dsl_txt228 = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="replace")
        exp_hid = {"QCOM1409": 2, "QCOM1471": 1, "QCOM149F": 1, "QCOM2466": 1, "QCOM24A5": 1}
        got_hid = {tok: len(re.findall(rf'_HID, "{tok}"', dsl_txt228)) for tok in exp_hid}
        cid146c = len(re.findall(r'_CID, "QCOM146C"', dsl_txt228))
        sen2_at = dsl_txt228.find("Device (SEN2)")
        sen2_blk = dsl_txt228[sen2_at:sen2_at + 600] if sen2_at >= 0 else ""
        bth0_at = dsl_txt228.find("Device (BTH0)")
        bth0_blk = dsl_txt228[bth0_at:bth0_at + 800] if bth0_at >= 0 else ""
        sensors_txt = read_inf_bytes((ROOT / "vendor/drivers/Drivers/Sensors/SSC/qcSensors7150.inf").read_bytes())
        smmu_txt = read_inf_bytes((ROOT / "vendor/drivers/Drivers/SOC/SMMU/qcsmmu7150.inf").read_bytes())
        print(f"NOINF DSL HIDcounts={got_hid} CID146C={cid146c} SEN2blk={('QCOM149F' in sen2_blk and 'QCOM146C' in sen2_blk)} BTH0blk={('QCOM1471' in bth0_blk and 'UAR4' in bth0_blk)}")
        print(f"NOINF INF qcSensors146C={'QCOM146C' in sensors_txt} qcsmmuHWIDs={sorted(set(HWID_RE.findall(smmu_txt)))}")
        if got_hid != exp_hid or cid146c != 1 or "QCOM149F" not in sen2_blk or "QCOM146C" not in sen2_blk \
                or "QCOM1471" not in bth0_blk or "QCOM146C" not in sensors_txt:
            fails.append(f"DSL-no-INF role drift hid={got_hid} cid146c={cid146c}")
        still_no_inf = [tok for tok in exp_hid if tok in qcom_only]
        print(f"NOINF stillNoINF={still_no_inf} (expect exactly [QCOM24A5]: bootlane252 uke_ufs.inf binds it; other 4 remain no-INF)")
        if still_no_inf != ["QCOM24A5"]:
            fails.append(f"DSL-no-INF set changed {still_no_inf} expect exactly [QCOM24A5]")
        def up_show228(path):
            r = subprocess.run(["nice", "-n", "10", "git", "-C", str(ROOT / "tmp/srcdiff/sm7150-kernel"),
                                "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=180)
            return r
        r_sd = up_show228("arch/arm64/boot/dts/qcom/sdmmagpie.dtsi")
        exp_sd = ["bluetooth: bt_wcn3990", "sdhc_1: sdhci@7c4000", 'compatible = "qcom,sdhci-msm-v5"',
                  "ufshc1 = &ufshc_mem", "qcom,ssctl-instance-id"]
        miss_sd = [s for s in exp_sd if s not in r_sd.stdout]
        print(f"NOINF upstream sdmmagpie rc={r_sd.returncode} missing={miss_sd}")
        if r_sd.returncode != 0 or miss_sd:
            fails.append(f"upstream sdmmagpie tokens drift missing={miss_sd}")
        r_smmu = up_show228("arch/arm64/boot/dts/qcom/msm-arm-smmu-sdmmagpie.dtsi")
        exp_smmu = ["apps-smmu@0x15000000", 'compatible = "qcom,qsmmu-v500"']
        miss_smmu = [s for s in exp_smmu if s not in r_smmu.stdout]
        print(f"NOINF upstream smmu rc={r_smmu.returncode} missing={miss_smmu}")
        if r_smmu.returncode != 0 or miss_smmu:
            fails.append(f"upstream smmu tokens drift missing={miss_smmu}")
        r07_local = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
        r07_txt = r07_local.read_text(errors="replace") if r07_local.is_file() else ""
        print(f"NOINF r07overlay(local==upstream a71-kernel lane219) ssc_core={r07_txt.count('ssc_core')} ufsHits={r07_txt.lower().count('ufs')} sdhcHits={r07_txt.lower().count('sdhc')}")
        if r07_txt.count("ssc_core") < 1 or r07_txt.lower().count("ufs") < 1:
            fails.append("r07 overlay ssc/ufs token drift")
        print("NOINF-ADJUDICATION QCOM1409=MMU0 apps-smmu grounded-dts INF-claims-QCOM0200-only(mismatch-known) QCOM1471=BTH0 bt_wcn3990 grounded QCOM149F=SEN2 CID-QCOM146C INF-covered QCOM2466=SDC2 sdhc grounded QCOM24A5=UFS0 ufshc grounded+registry-noINF")

        # --- Stage-domain stale-pin cascade (lane229) ---
        import json as _json229
        LIVE_STAGE_SHA = "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd"
        stage_live = hashlib.sha256((ROOT / "scripts/stage-drivers.py").read_bytes()).hexdigest()
        print(f"STAGECASCADE liveStageSha={stage_live[:16]}")
        if stage_live != LIVE_STAGE_SHA:
            fails.append(f"stage cascade live sha drift {stage_live}")
        pin_expect = {"test-audint.py": "PATCHED_SHA", "test-mcfgint.py": "PATCHED_SHA",
                      "test-audstack.py": "PATCHED_SHA", "test-verify3.py": "POST_SHA"}
        for nm, const in pin_expect.items():
            txt229 = (ROOT / "scripts" / nm).read_text(errors="replace")
            ok229 = (f'{const} = "{LIVE_STAGE_SHA}"' in txt229)
            print(f"STAGECASCADE pin {nm} {const}=live:{ok229} sec19label-presence={(nm=='test-verify3.py' and 'vendor-sec07150-19' in txt229) or nm!='test-verify3.py'}")
            if not ok229:
                fails.append(f"{nm} {const} not pinned to live stage sha")
        def run229(nm, seed229=False):
            args229 = ["nice", "-n", "10", "timeout", "300", "python3", str(ROOT / "scripts" / nm)] + (["--seed"] if seed229 else [])
            r229 = subprocess.run(args229, cwd=ROOT, capture_output=True, text=True, timeout=360)
            return r229.returncode, r229.stdout + r229.stderr
        for nm in ("test-audint.py", "test-mcfgint.py", "test-audstack.py"):
            rc229, _o229 = run229(nm)
            rc229s, _os229 = run229(nm, True)
            print(f"STAGECASCADE run {nm} main_rc={rc229} seed_rc={rc229s} (expect 0/1)")
            if rc229 != 0 or rc229s != 1:
                fails.append(f"{nm} cascade re-proof drift main={rc229} seed={rc229s}")
        rcv, outv = run229("test-verify3.py")
        rcvs, _ov = run229("test-verify3.py", True)
        fail_ids = sorted({l.split()[1] for l in outv.splitlines() if l.startswith("FAIL ") and len(l.split()) > 1})
        exp_fail_ids = ["doc-INVENTORY.md", "doc-RESEARCH.md", "fresh-manifest-109", "iso-present", "real-verify-fresh-pass-109", "real-verify-out-pass-109", "uke-placeholder-verbatim", "validate-drivers-present-pass", "vendor-inf-counts", "vendor-tas-absent-uke-no-inf"]  # +6 bootlane252 uke cascade, pinned exact
        print(f"STAGECASCADE run test-verify3.py main_rc={rcv} seed_rc={rcvs} failIds={fail_ids} (expect {exp_fail_ids})")
        if not (rcv == 1 and rcvs == 1 and fail_ids == exp_fail_ids):
            fails.append(f"verify3 pinned-failure signature drift rc={rcv} seed={rcvs} ids={fail_ids}")
        man229 = ROOT / "out/driver-manifest.json"
        summ229 = _json229.loads(man229.read_text()).get("summary", {}) if man229.is_file() else {}
        sec229 = summ229.get("sec07150_subsys_lines")
        print(f"STAGECASCADE outManifest sec07150={sec229} (expect 20 stale vs live 19; stage-domain regen, not weakened)")
        if sec229 != 20:
            fails.append(f"out manifest SEC stale-pin drift sec={sec229}")

        # --- STABILITY230 landing: canonical step22 timer/watchdog patch ---
        import importlib.util as _ilu230
        _spec230 = _ilu230.spec_from_file_location("b10s230", ROOT / "scripts/test-buglesslane10.py")
        _B230 = _ilu230.module_from_spec(_spec230); _spec230.loader.exec_module(_B230)
        NEWPATCH230 = "merged10-timer-watchdog.patch"
        NEWPIN230 = (2953, "c932a18e112c694e0bbf31dbc0d055be929d1926f9060f5d86b0bb2c2dedfa91")
        DSLFIN230 = (163936, "78916ab5431873ca38c8a60c19d83e997896ab8ffd5dbc9d3619393013dfcd45")
        TUPLE22 = "8046348c2abc"
        _np = ROOT / "patches" / NEWPATCH230
        _np_pin = ( _np.stat().st_size, hashlib.sha256(_np.read_bytes()).hexdigest()) if _np.is_file() else None
        print(f"LAND230 patch={NEWPATCH230} pin={_np_pin} expect={NEWPIN230}")
        if _np_pin != NEWPIN230:
            fails.append(f"land230 patch pin drift {_np_pin}")
        if _B230.scope("timer-watchdog-230", _np, [_B230.DSL_REL], ["@@ -424,6 +424,50 @@"]):
            fails.append("land230 patch scope mismatch")
        def _apply230(work, patch_path, reverse=False):
            cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
            if reverse:
                cmd.insert(4, "-R")
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            return r
        def _pins230(work):
            out = {}
            for rel in _B230.TARGET_RELS:
                p = work / rel
                out[rel] = (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None
            return out
        def _stage230(work):
            work.mkdir(parents=True, exist_ok=True)
            for rel in _B230.TARGET_RELS:
                src = _B230.src_path(rel)
                if src.is_file():
                    dst = work / rel; dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(src, dst)
        def _tuple230(pins):
            joined = "".join((pins[r][1][:12] if pins[r] else "ABSENT") for r in _B230.TARGET_RELS)
            return hashlib.sha256(joined.encode()).hexdigest()[:12]
        work230 = SCRATCH / "land230-work"
        _stage230(work230)
        ok230 = True
        for tag in _B230.FORWARD_SEQ:
            _f230 = _B230.PATCHES[tag][0]
            r = _apply230(work230, ROOT / "patches" / _f230)
            if r.returncode != 0:
                ok230 = False; print(f"LAND230 step {tag} rc={r.returncode}"); break
        pins21 = _pins230(work230)
        match21 = sum(1 for rel in _B230.TARGET_RELS if pins21[rel] == _B230.POST_SHA[rel])
        print(f"LAND230 forward21 rcOK={ok230} finalsMatchPOST={match21}/11 tuple21={_tuple230(pins21)}")
        if not ok230 or match21 != 11:
            fails.append(f"land230 forward21 drift ok={ok230} match={match21}")
        r22 = _apply230(work230, _np)
        pins22 = _pins230(work230)
        exp22 = dict(_B230.POST_SHA); exp22[_B230.DSL_REL] = DSLFIN230
        match22 = sum(1 for rel in _B230.TARGET_RELS if pins22[rel] == exp22[rel])
        dsl_txt22 = (work230 / _B230.DSL_REL).read_text(errors="replace")
        print(f"LAND230 s22 rc={r22.returncode} finalsMatch={match22}/11 tuple22={_tuple230(pins22)} expectTuple={TUPLE22} QCOM1499={dsl_txt22.count('QCOM1499')} TMR0={dsl_txt22.count('Device (TMR0)')} WDG0={dsl_txt22.count('Device (WDG0)')}")
        if r22.returncode != 0 or match22 != 11 or _tuple230(pins22) != TUPLE22 or dsl_txt22.count("QCOM1499") != 0:
            fails.append(f"land230 s22 forward drift rc={r22.returncode} match={match22}")
        # independence: s22 before s21 on DSL-only scratch, then s21, same final
        ind230 = SCRATCH / "land230-ind"
        (ind230 / _B230.DSL_REL).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(_B230.src_path(_B230.DSL_REL), ind230 / _B230.DSL_REL)
        ri1 = _apply230(ind230, _np)
        ri2 = _apply230(ind230, ROOT / "patches/merged10-gpu0-crs-v2.patch")
        ind_pin = (ind230 / _B230.DSL_REL).stat().st_size, hashlib.sha256((ind230 / _B230.DSL_REL).read_bytes()).hexdigest()
        print(f"LAND230 independence s22first rc={ri1.returncode},{ri2.returncode} dslPin={ind_pin} expectFinal22={DSLFIN230} (no precedence edge; plainly independent)")
        if ri1.returncode != 0 or ri2.returncode != 0 or ind_pin != DSLFIN230:
            fails.append("land230 s22/s21 independence drift")
        # exact reverse s22 then canonical 21 reversed -> pristine (INF guard)
        rr22 = _apply230(work230, _np, reverse=True)
        okrev = rr22.returncode == 0
        for tag in reversed(_B230.FORWARD_SEQ):
            r = _apply230(work230, ROOT / "patches" / _B230.PATCHES[tag][0], reverse=True)
            if r.returncode != 0:
                okrev = False; print(f"LAND230 reverse {tag} rc={r.returncode}"); break
        inf230 = work230 / _B230.INF_REL
        pre230 = (inf230.stat().st_size, hashlib.sha256(inf230.read_bytes()).hexdigest()) if inf230.is_file() else None
        if pre230 == (0, hashlib.sha256(b"").hexdigest()) and _B230.SOURCE_PINS[_B230.INF_REL] is None:
            inf230.unlink()
        pins_rev = _pins230(work230)
        match_rev = sum(1 for rel in _B230.TARGET_RELS if pins_rev[rel] == _B230.SOURCE_PINS[rel])
        rej230 = [str(p) for p in work230.rglob("*.rej")]
        print(f"LAND230 reverse22+21 ok={okrev} pristineMatch={match_rev}/11 rej={rej230} preGuardINF={pre230}")
        if not okrev or match_rev != 11 or rej230:
            fails.append(f"land230 reverse drift ok={okrev} pristine={match_rev} rej={rej230}")
        # checker on final22 patched tree + live unchanged
        chkwork230 = SCRATCH / "land230-chk"
        (chkwork230 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", chkwork230 / "scripts/check-acpi.py")
        rp230 = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(chkwork230), "-i", str(ROOT / "patches/check-acpi-dts-discovery.patch")], capture_output=True, text=True, timeout=60)
        pchk230 = chkwork230 / "scripts/check-acpi.py"
        pchk_sha = hashlib.sha256(pchk230.read_bytes()).hexdigest()
        final_dsl230 = SCRATCH / "land230-final22.dsl"
        shutil.copyfile(ind230 / _B230.DSL_REL, final_dsl230)
        def _run_chk230(checker, dsl):
            r = subprocess.run(["nice", "-n", "10", "timeout", "180", "python3", str(checker), str(dsl)], cwd=ROOT, capture_output=True, text=True, timeout=240)
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
            return r.returncode, (tuple(int(x) for x in m.groups()) if m else None), r.stdout
        rc_p230, summ_p230, out_p230 = _run_chk230(pchk230, final_dsl230)
        groups_p230 = {}
        for pref230 in ("PASS", "WARN"):
            c230 = collections.Counter(l.split()[1] if len(l.split()) >= 2 else "?" for l in out_p230.splitlines() if l.startswith(pref230 + " "))
            groups_p230[pref230] = dict(c230)
        exp_pass230 = {'addr-dts': 35, 'cls-format': 1, 'duplicate': 1, 'iasl': 1, 'irq-complete': 21, 'irq-trigger': 18, 'overlap': 1, 'pdc-irq': 3, 'psub': 1, 'reserved-ok': 2}
        exp_warn230 = {'addr-dts': 5, 'addr-unmatched': 8, 'iasl': 1, 'irq-complete': 11, 'irq-dts': 1, 'irq-trigger': 14, 'irq-unmatched': 1, 'moorea': 1}
        print(f"LAND230 checker patched rc={rp230.returncode} pchkSha={pchk_sha[:12]} final22 rc={rc_p230} summ={summ_p230} expect=(84,0,42)")
        print(f"LAND230 checker groups PASS={dict(sorted(groups_p230['PASS'].items()))} WARN={dict(sorted(groups_p230['WARN'].items()))}")
        if rp230.returncode != 0 or pchk_sha != "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7" or rc_p230 != 0 or summ_p230 != (84, 0, 42) or groups_p230["PASS"] != exp_pass230 or groups_p230["WARN"] != exp_warn230:
            fails.append(f"land230 patched-checker drift rc={rc_p230} summ={summ_p230} pass={groups_p230['PASS']} warn={groups_p230['WARN']}")
        rc_l230, summ_l230, _out_l230 = _run_chk230(ROOT / "scripts/check-acpi.py", ROOT / _B230.DSL_REL)
        print(f"LAND230 checker live-pristine rc={rc_l230} summ={summ_l230} expect=(16,0,247) liveDSLunchanged")
        if rc_l230 != 0 or summ_l230 != (16, 0, 247):
            fails.append(f"land230 live checker drift summ={summ_l230}")
        print("LAND230-ADJUDICATION step22=independent-of-s21(no-edge) timerPASS-all watchdogEDGE_RISING-mainline(NONE-stock) spssAbsent=by-design checkerDelta PASS77->84 WARN42-groupirq-trigger+1/irq-unmatched-1")


        # --- ADJUD231: verify3 genuine-fail adjudication (regen attempted) ---
        import json as _json231
        OUT_MAN231 = ROOT / "out/driver-manifest.json"
        out_sha231 = hashlib.sha256(OUT_MAN231.read_bytes()).hexdigest() if OUT_MAN231.is_file() else None
        print(f"ADJUD231 outManifest sha={out_sha231} (regen by owning stage-drivers.py lane231 exploratory: before=6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2 122097B -> after=e56b531e541e92f0390c2b310a7024e4718a64d67b47dc482f1397cc576bfd78 122101B)")
        if out_sha231 != "e56b531e541e92f0390c2b310a7024e4718a64d67b47dc482f1397cc576bfd78":
            fails.append(f"adjud231 out manifest sha drift {out_sha231}")
        man231 = _json231.loads(OUT_MAN231.read_text())
        bypath231 = {e["path"]: e for e in man231.get("infs", [])}
        qdev231 = bypath231.get("Extensions/Audio/Device/qcauddev_ext7150.inf", {})
        vend231 = ROOT / "vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.inf"
        vend_sha231 = hashlib.sha256(vend231.read_bytes()).hexdigest()
        print(f"ADJUD231 stageVsVendor qcauddev_ext manifestAfter={qdev231.get('sha256_after','')[:16]} vendor={vend_sha231[:16]} (manifest=stage-pristine-source pre-lane220-fix c807f2232f63)")
        if not str(qdev231.get("sha256_after", "")).startswith("c807f2232f63") or not vend_sha231.startswith("e2e7852c6c1a"):
            fails.append(f"adjud231 stage-source divergence token drift man={qdev231.get('sha256_after')} vend={vend_sha231}")
        def run231(nm, seed231=False):
            args231 = ["nice", "-n", "10", "timeout", "300", "python3", str(ROOT / "scripts" / nm)] + (["--seed"] if seed231 else [])
            r231 = subprocess.run(args231, cwd=ROOT, capture_output=True, text=True, timeout=360)
            return r231.returncode, r231.stdout + r231.stderr
        rcv231, outv231 = run231("test-verify3.py")
        rcvs231, _ov231 = run231("test-verify3.py", True)
        fail_ids231 = sorted({l.split()[1] for l in outv231.splitlines() if l.startswith("FAIL ") and len(l.split()) > 1})
        exp_ids231 = ["doc-INVENTORY.md", "doc-RESEARCH.md", "fresh-manifest-109", "iso-present", "real-verify-fresh-pass-109", "real-verify-out-pass-109", "uke-placeholder-verbatim", "validate-drivers-present-pass", "vendor-inf-counts", "vendor-tas-absent-uke-no-inf"]  # +6 bootlane252 uke cascade (verify3 pins 110/109 stale, pinned exactly not weakened)
        mism231 = sorted({l.split("HASH-MISMATCH ", 1)[1].strip() for l in outv231.splitlines() if "HASH-MISMATCH " in l})
        exp_mism231 = ["Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf", "Drivers/Graphics/DXKM/qcdx7150.inf",
                       "Drivers/SOC/TrEE/QcTrEE7150.inf", "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
                       "Drivers/WLAN/qcwlan7150.inf", "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf",
                       "Extensions/Audio/Device/qcauddev_ext7150.inf"]
        print(f"ADJUD231 verify3 main_rc={rcv231} seed_rc={rcvs231} failIds={fail_ids231} mismatch7={mism231 == exp_mism231}")
        if rcv231 != 1 or rcvs231 != 1 or fail_ids231 != exp_ids231 or mism231 != exp_mism231:
            fails.append(f"adjud231 verify3 signature drift rc={rcv231} seed={rcvs231} ids={fail_ids231} mism={mism231}")
        docs231 = {n: (ROOT / n).is_file() for n in ("INVENTORY.md", "RESEARCH.md", "README.md")}
        iso_env231 = bool(os.environ.get("WIN11ARM_ISO"))
        print(f"ADJUD231 docs={docs231} isoEnvSet={iso_env231} (INVENTORY/RESEARCH absent=owning-domain docs, not fabricated here; ISO=user-supplied)")
        if docs231["INVENTORY.md"] or docs231["RESEARCH.md"] or iso_env231:
            fails.append(f"adjud231 pinned-absence drift docs={docs231} isoEnv={iso_env231}")
        left231 = []
        for nm231 in ("phase-audstack", "phase-verify3", "phase-audint", "phase-mcfgint", "phase-touch1", "phase-touchlane7", "phase-touchlane12", "phase-touchstage", "phase-touchvendor"):
            d231 = ROOT / "tmp" / nm231
            if d231.is_dir():
                try:
                    d231.rmdir()
                    left231.append((nm231, "empty-removed"))
                except OSError:
                    left231.append((nm231, "NONEMPTY-kept"))
        print(f"ADJUD231 ownDomainLeftovers={left231} (empty dirs removed; nonempty would be recorded plainly)")
        print("ADJUD231-VERDICT regen=NOOP-signature(7 mismatches identical before/after; stage pristine source tmp/phase-drivers2/moorea-pristine vs vendor divergence) outManifest=REGENERATED-by-owning-script docs=ISO=pinned-exact-fails")


        # --- STABILITY232: checker PDC stock-form patch landing ---
        import importlib.util as _ilu232
        _spec232 = _ilu232.spec_from_file_location("b10s232", ROOT / "scripts/test-buglesslane10.py")
        _B232 = _ilu232.module_from_spec(_spec232); _spec232.loader.exec_module(_B232)
        PDCPATCH232 = "check-acpi-pdc-stock-form.patch"
        PDCPIN232 = (3843, "6c194b9affeb4894e67dfc3f71a97f1a7b266631d513c45401cd8e8e3500ead0")
        MODCHK232 = (65864, "59eed707640ae2eac761b3a880d91d2b7dc5f10912d93df70eaa84561ddfde93")
        LIVECHK232 = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
        _pp232 = ROOT / "patches" / PDCPATCH232
        _pp_pin = (_pp232.stat().st_size, hashlib.sha256(_pp232.read_bytes()).hexdigest()) if _pp232.is_file() else None
        print(f"PDC232 patch pin={_pp_pin} expect={PDCPIN232}")
        if _pp_pin != PDCPIN232:
            fails.append(f"pdc232 patch pin drift {_pp_pin}")
        if _B232.scope("pdc-stock-form-232", _pp232, ["scripts/check-acpi.py"],
                       ["@@ -167,7 +167,8 @@", "@@ -188,6 +189,18 @@", "@@ -197,6 +210,18 @@", "@@ -318,7 +343,12 @@"]):
            fails.append("pdc232 patch scope mismatch")
        def _apply232(work, patch_path, reverse=False):
            cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
            if reverse:
                cmd.insert(4, "-R")
            return subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        def _run232(checker, dsl, extra=()):
            r = subprocess.run(["nice", "-n", "10", "timeout", "180", "python3", str(checker), *extra, str(dsl)],
                               cwd=ROOT, capture_output=True, text=True, timeout=240)
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
            return r.returncode, (tuple(int(x) for x in m.groups()) if m else None), r.stdout
        def _pdcinfo232(out):
            return [l for l in out.splitlines() if "pdc_ranges=" in l]
        rev232 = SCRATCH / "pdc232-rev"
        (rev232 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", rev232 / "scripts/check-acpi.py")
        rf232 = _apply232(rev232, _pp232)
        fwd_sha232 = hashlib.sha256((rev232 / "scripts/check-acpi.py").read_bytes()).hexdigest()
        rr232 = _apply232(rev232, _pp232, reverse=True)
        rev_sha232 = hashlib.sha256((rev232 / "scripts/check-acpi.py").read_bytes()).hexdigest()
        print(f"PDC232 fwd rc={rf232.returncode} sha={fwd_sha232[:16]} rev rc={rr232.returncode} sha={rev_sha232[:16]} expectFwd={MODCHK232[1][:16]} expectRev={LIVECHK232[:16]}")
        if rf232.returncode != 0 or fwd_sha232 != MODCHK232[1] or rr232.returncode != 0 or rev_sha232 != LIVECHK232:
            fails.append("pdc232 forward/reverse sha drift")
        mod232 = rev232 / "scripts/check-acpi.py"
        _apply232(rev232, _pp232)  # re-apply for config runs; mod232 now patched copy
        # config 1: patched checker on live pristine DSL == live counts
        rc1_232, sm1_232, _o1 = _run232(mod232, ROOT / _B232.DSL_REL)
        rc1l_232, sm1l_232, _o1l = _run232(ROOT / "scripts/check-acpi.py", ROOT / _B232.DSL_REL)
        print(f"PDC232 cfg-live patched rc={rc1_232} summ={sm1_232} live rc={rc1l_232} summ={sm1l_232} expect=(16,0,247) both")
        if rc1_232 != 0 or sm1_232 != (16, 0, 247) or rc1l_232 != 0 or sm1l_232 != (16, 0, 247):
            fails.append(f"pdc232 live cfg drift patched={sm1_232} live={sm1l_232}")
        # final22 DSL (pristine + gpu s21 + timer s22 via patch cmd)
        tree232 = SCRATCH / "pdc232-tree"
        (tree232 / _B232.DSL_REL).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(_B232.src_path(_B232.DSL_REL), tree232 / _B232.DSL_REL)
        _apply232(tree232, ROOT / "patches/merged10-gpu0-crs-v2.patch")
        _apply232(tree232, ROOT / "patches/merged10-timer-watchdog.patch")
        f22_232 = tree232 / _B232.DSL_REL
        f22_pin232 = (f22_232.stat().st_size, hashlib.sha256(f22_232.read_bytes()).hexdigest())
        # stacked: dts-discovery on patched checker
        _apply232(rev232, ROOT / "patches/check-acpi-dts-discovery.patch")
        rc2_232, sm2_232, _o2 = _run232(mod232, f22_232)
        print(f"PDC232 cfg-final22 stacked rc={rc2_232} summ={sm2_232} f22pin={f22_pin232} expect=(84,0,42)")
        if rc2_232 != 0 or sm2_232 != (84, 0, 42) or f22_pin232 != (163936, "78916ab5431873ca38c8a60c19d83e997896ab8ffd5dbc9d3619393013dfcd45"):
            fails.append(f"pdc232 final22 cfg drift rc={rc2_232} summ={sm2_232}")
        surya232 = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
        moorea232 = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Moorea")
        rc3_232, sm3_232, _o3 = _run232(mod232, surya232, extra=("--moorea", str(moorea232)))
        print(f"PDC232 cfg-surya stacked rc={rc3_232} summ={sm3_232} expect=(92,108,99) rc1")
        if rc3_232 != 1 or sm3_232 != (92, 108, 99):
            fails.append(f"pdc232 surya cfg drift rc={rc3_232} summ={sm3_232}")
        # stock proof: upstream sdmmagpie.dtsi single-file fetch into scratch
        sd232 = SCRATCH / "sdmmagpie.dtsi"
        rshow232 = subprocess.run(["git", "-C", str(ROOT / "tmp/srcdiff/sm7150-kernel"), "show",
                                   "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
                                  capture_output=True, text=True, timeout=180)
        sd232.write_text(rshow232.stdout)
        _rcl, _sml, outl232 = _run232(ROOT / "scripts/check-acpi.py", ROOT / _B232.DSL_REL, extra=("--dts", str(sd232)))
        _rcm, smm232, outm232 = _run232(SCRATCH / "pdc232-rev/scripts/check-acpi.py", ROOT / _B232.DSL_REL, extra=("--dts", str(sd232)))
        print(f"PDC232 stock live summ={_sml} info={_pdcinfo232(outl232)}")
        print(f"PDC232 stock patched summ={smm232} info={_pdcinfo232(outm232)}")
        exp_live232 = "INFO dts pdc_ranges=[] pdc_refs=[] pdc_acpi=[]"
        exp_mod232 = "INFO dts pdc_ranges=[(162, 162, 1), (578, 578, 1), (266, 266, 1)] pdc_refs=[162, 266, 578] pdc_acpi=[194, 298, 610]"
        if exp_live232 not in _pdcinfo232(outl232) or _sml != (18, 0, 228) or exp_mod232 not in _pdcinfo232(outm232) or smm232 != (21, 0, 227):
            fails.append("pdc232 stock-proof drift")
        # pins synthetic proof
        pins232 = SCRATCH / "pins-test.dtsi"
        pins232.write_text("/ {\n\tpdc: interrupt-controller@b220000 {\n\t\tcompatible = \"qcom,pdc-virt\";\n\t\tqcom,pdc-pins = <94 609>, <95 610>;\n\t\t#interrupt-cells = <3>;\n\t\tinterrupt-parent = <&intc>;\n\t\tinterrupt-controller;\n\t};\n\tdev@1000 {\n\t\tcompatible = \"test,dev\";\n\t\treg = <0x1000 0x100>;\n\t\tinterrupts-extended = <&pdc 94 IRQ_TYPE_LEVEL_HIGH>;\n\t};\n};\n")
        _rcp, _smp, outp232 = _run232(SCRATCH / "pdc232-rev/scripts/check-acpi.py", ROOT / _B232.DSL_REL, extra=("--dts", str(pins232)))
        _rcq, _smq, outq232 = _run232(ROOT / "scripts/check-acpi.py", ROOT / _B232.DSL_REL, extra=("--dts", str(pins232)))
        print(f"PDC232 pins patched info={_pdcinfo232(outp232)} live info={_pdcinfo232(outq232)}")
        if not any("pdc_ranges=[(94, 609, 1), (95, 610, 1)] pdc_refs=[94] pdc_acpi=[641]" in l for l in _pdcinfo232(outp232)) or not any("pdc_ranges=[] pdc_refs=[94] pdc_acpi=[]" in l for l in _pdcinfo232(outq232)):
            fails.append("pdc232 pins-proof drift")
        live_sha232 = hashlib.sha256((ROOT / "scripts/check-acpi.py").read_bytes()).hexdigest()
        print(f"PDC232 liveCheckerSha={live_sha232[:16]} expect={LIVECHK232[:16]} untouched")
        if live_sha232 != LIVECHK232:
            fails.append("pdc232 live checker mutated")
        print("PDC232-ADJUDICATION landed=patch-only(live untouched) mainlineCountsIdentical=3cfgs stockRefs162/578/266->acpi194/610/298 pins94->641 reverseExact=live-sha")


        # --- STABILITY233: census-85 tuple suite (22 steps + checker patch) ---
        import importlib.util as _ilu233
        _spec233 = _ilu233.spec_from_file_location("b10s233", ROOT / "scripts/test-buglesslane10.py")
        _B233 = _ilu233.module_from_spec(_spec233); _spec233.loader.exec_module(_B233)
        DSLFIN233 = (163936, "78916ab5431873ca38c8a60c19d83e997896ab8ffd5dbc9d3619393013dfcd45")
        def _apply233(work, patch_path, reverse=False):
            cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
            if reverse:
                cmd.insert(4, "-R")
            return subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        def _pins233(work):
            out = {}
            for rel in _B233.TARGET_RELS:
                p = work / rel
                out[rel] = (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None
            return out
        def _tuple233(pins):
            joined = "".join((pins[r][1][:12] if pins[r] else "ABSENT") for r in _B233.TARGET_RELS)
            return hashlib.sha256(joined.encode()).hexdigest()[:12]
        work233 = SCRATCH / "tuple233-work"
        work233.mkdir(parents=True, exist_ok=True)
        for rel in _B233.TARGET_RELS:
            src = _B233.src_path(rel)
            if src.is_file():
                dst = work233 / rel; dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
        ok233 = True
        for tag in _B233.FORWARD_SEQ:
            r = _apply233(work233, ROOT / "patches" / _B233.PATCHES[tag][0])
            if r.returncode != 0:
                ok233 = False; print(f"TUPLE233 step {tag} rc={r.returncode}"); break
        pins21_233 = _pins233(work233)
        print(f"TUPLE233 forward21 ok={ok233} tuple21={_tuple233(pins21_233)} expect=2cb3c6320bcf matchPOST={sum(1 for r in _B233.TARGET_RELS if pins21_233[r] == _B233.POST_SHA[r])}/11")
        if not ok233 or _tuple233(pins21_233) != "2cb3c6320bcf":
            fails.append("tuple233 forward21 drift")
        r22_233 = _apply233(work233, ROOT / "patches/merged10-timer-watchdog.patch")
        pins22_233 = _pins233(work233)
        exp22_233 = dict(_B233.POST_SHA); exp22_233[_B233.DSL_REL] = DSLFIN233
        print(f"TUPLE233 s22 rc={r22_233.returncode} tuple22={_tuple233(pins22_233)} expect=8046348c2abc match22={sum(1 for r in _B233.TARGET_RELS if pins22_233[r] == exp22_233[r])}/11")
        if r22_233.returncode != 0 or _tuple233(pins22_233) != "8046348c2abc" or pins22_233 != exp22_233:
            fails.append("tuple233 s22 drift")
        # exact reverse 22..1 -> pristine
        okrev233 = _apply233(work233, ROOT / "patches/merged10-timer-watchdog.patch", reverse=True).returncode == 0
        for tag in reversed(_B233.FORWARD_SEQ):
            if _apply233(work233, ROOT / "patches" / _B233.PATCHES[tag][0], reverse=True).returncode != 0:
                okrev233 = False; print(f"TUPLE233 reverse {tag} FAILED"); break
        inf233 = work233 / _B233.INF_REL
        pre233 = (inf233.stat().st_size, hashlib.sha256(inf233.read_bytes()).hexdigest()) if inf233.is_file() else None
        if pre233 == (0, hashlib.sha256(b"").hexdigest()) and _B233.SOURCE_PINS[_B233.INF_REL] is None:
            inf233.unlink()
        pins_rev233 = _pins233(work233)
        match_rev233 = sum(1 for r in _B233.TARGET_RELS if pins_rev233[r] == _B233.SOURCE_PINS[r])
        rej233 = [str(p) for p in work233.rglob("*.rej")]
        print(f"TUPLE233 reverse22 ok={okrev233} pristineMatch={match_rev233}/11 rej={rej233} preGuardINF={pre233}")
        if not okrev233 or match_rev233 != 11 or rej233:
            fails.append(f"tuple233 reverse drift ok={okrev233} pristine={match_rev233} rej={rej233}")
        # precedence spot-recheck: s11->s12 (heap-fix before heap2), MM-only subset
        mm233 = SCRATCH / "tuple233-mm"
        (mm233 / _B233.MM_REL).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(_B233.src_path(_B233.MM_REL), mm233 / _B233.MM_REL)
        seq233 = ["memmap-msa", "memmap-fwregions", "memmap-reserved", "memmap-reserved2", "memmap-modem"]
        okmm233 = all(_apply233(mm233, ROOT / "patches" / _B233.PATCHES[t][0]).returncode == 0 for t in seq233)
        mm_after10 = mm233 / _B233.MM_REL
        pin10_233 = (mm_after10.stat().st_size, hashlib.sha256(mm_after10.read_bytes()).hexdigest())
        rbad233 = _apply233(mm233, ROOT / "patches" / _B233.PATCHES["memmap-heap2-fix-regen"][0])
        pinbad233 = (mm_after10.stat().st_size, hashlib.sha256(mm_after10.read_bytes()).hexdigest())
        print(f"TUPLE233 prec s11->s12 subset5 rcOK={okmm233} afterS10={pin10_233[0]}B {pin10_233[1][:12]} heap2early rc={rbad233.returncode} unchanged={pinbad233 == pin10_233} out1={rbad233.stdout.strip().splitlines()[:1]}")
        if not okmm233 or rbad233.returncode == 0 or pinbad233 != pin10_233 or not str(pin10_233[0]) == "13176":
            fails.append("tuple233 precedence violation-shape drift")
        r11_233 = _apply233(mm233, ROOT / "patches" / _B233.PATCHES["memmap-heap-fix"][0])
        r12_233 = _apply233(mm233, ROOT / "patches" / _B233.PATCHES["memmap-heap2-fix-regen"][0])
        pin12_233 = (mm_after10.stat().st_size, hashlib.sha256(mm_after10.read_bytes()).hexdigest())
        print(f"TUPLE233 prec recovery s11 rc={r11_233.returncode} s12 rc={r12_233.returncode} MMpost12={pin12_233} expect={_B233.MM_POST15}")
        if r11_233.returncode != 0 or r12_233.returncode != 0 or pin12_233 != _B233.MM_POST15:
            fails.append("tuple233 precedence recovery drift")
        print("TUPLE233-SUITE census85 forward21+22tuple8046348c2abc reversePristine11/11 precedenceS11S12rechecked checkerPatchIn232Block")


        # --- STABILITY234: stage-pristine divergence spec (7 HASH-MISMATCH) ---
        import json as _json234, difflib as _dif234
        SEVEN234 = ["Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf", "Drivers/Graphics/DXKM/qcdx7150.inf",
                    "Drivers/SOC/TrEE/QcTrEE7150.inf", "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
                    "Drivers/WLAN/qcwlan7150.inf", "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf",
                    "Extensions/Audio/Device/qcauddev_ext7150.inf"]
        VEND234 = {"qcbtfmuart7150.inf": (14922, "60ad12cc"), "qcdx7150.inf": (77250, "7292d266"),
                   "QcTrEE7150.inf": (28308, "16f69dd7"), "qcsubsys7150.inf": (41698, "b3e74b96"),
                   "qcwlan7150.inf": (28484, "3cda3eaa"), "qcaudminiport_Extension7150.inf": (478900, "803d5183"),
                   "qcauddev_ext7150.inf": (10904, "e2e7852c")}
        DIFFN234 = {"qcbtfmuart7150.inf": 48, "qcdx7150.inf": 9, "QcTrEE7150.inf": 4,
                    "qcsubsys7150.inf": 2, "qcwlan7150.inf": 2,
                    "qcaudminiport_Extension7150.inf": 2, "qcauddev_ext7150.inf": 2}
        TOK234 = {"qcbtfmuart7150.inf": ["AddService = qcbtuart", "DEV_1471&SUBSYS_SEC07150"],
                  "qcdx7150.inf": ["qcdx12arm32um7185.dll", "DEV_143A&REV_007C"],
                  "QcTrEE7150.inf": ["%PlayReadyService.RegKey%, Enabled,        %REG_DWORD%,    0",
                                     "%DxHdcp2Service.RegKey%, Enabled,        %REG_DWORD%,    0"],
                  "qcsubsys7150.inf": ["SUBSYS_SECA7150"],
                  "qcwlan7150.inf": ["%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SECA7150"],
                  "qcaudminiport_Extension7150.inf": ["CatalogFile = qcaudminiport_extension7150.cat"],
                  "qcauddev_ext7150.inf": ["CatalogFile = qcauddev_ext7150.cat"]}
        stage234 = SCRATCH / "stage234-staging"
        man234p = SCRATCH / "stage234-manifest.json"
        r234 = subprocess.run(["nice", "-n", "10", "timeout", "300", "python3", str(ROOT / "scripts/stage-drivers.py"),
                               "--out", str(stage234), "--manifest", str(man234p)],
                              cwd=ROOT, capture_output=True, text=True, timeout=360)
        man_new234 = {e["path"]: e for e in _json234.loads(man234p.read_text())["infs"]} if man234p.is_file() else {}
        man_old234 = {e["path"]: e for e in _json234.loads((ROOT / "out/driver-manifest.json").read_text())["infs"]}
        print(f"DIVERGE234 stageRun rc={r234.returncode} tail={r234.stdout.strip().splitlines()[-1:] }")
        if r234.returncode != 0:
            fails.append(f"diverge234 stage run rc={r234.returncode}")
        for rel in SEVEN234:
            base234 = rel.split("/")[-1]
            vp = ROOT / "vendor/drivers" / rel
            sp = stage234 / rel
            vb = vp.read_bytes(); sb = sp.read_bytes() if sp.is_file() else b""
            vpin = (len(vb), hashlib.sha256(vb).hexdigest()[:8])
            staged_eq_man = bool(sb) and hashlib.sha256(sb).hexdigest() == man_old234.get(rel, {}).get("sha256_after") == man_new234.get(rel, {}).get("sha256_after")
            vt = vb.decode("utf-16", errors="replace"); st = sb.decode("utf-16", errors="replace")
            dl = [x for x in _dif234.unified_diff(st.splitlines(), vt.splitlines(), lineterm="", n=0)
                  if x[:1] in "+-" and not x.startswith(("+++", "---"))]
            toks_ok = all(tok in vt for tok in TOK234[base234])
            print(f"DIVERGE234 {base234} vendor={vpin} expect={VEND234[base234]} stagedEqManifest={staged_eq_man} stagedToVendorDifflines={len(dl)} expect={DIFFN234[base234]} vendorTokensOK={toks_ok}")
            if vpin != VEND234[base234] or not staged_eq_man or len(dl) != DIFFN234[base234] or not toks_ok:
                fails.append(f"diverge234 spec drift {base234} vpin={vpin} eqMan={staged_eq_man} diff={len(dl)} toks={toks_ok}")
        print("DIVERGE234-SPEC all7=vendor-newer-edits-after-restage(spec: backport vendor edits to stage pristine/patches = stage-domain decision; restaging vendor FROM staged would LOSE them)")


        # --- STABILITY235: uke INF census + specs-are-not-INFs distinction ---
        UKE235 = ROOT / "vendor/drivers/uke_ufs/uke_ufs.inf"
        _ub235 = UKE235.read_bytes()
        _ut235 = _ub235.decode("utf-16", errors="replace")
        _utoks235 = ["QCOM24A5", "CatalogFile = uke_ufs.cat", "uke_ufs.sys",
                     "Class       = SCSIAdapter", "Provider", "DriverVer"]
        _bind24235 = sorted(str(p.relative_to(ROOT)) for p in VENDOR.rglob("*.inf")
                            if "QCOM24A5" in read_inf_bytes(p.read_bytes()))
        print(f"UKE235 pin=({len(_ub235)},{hashlib.sha256(_ub235).hexdigest()[:12]}) bom={_ub235[:2]==bytes([255,254])} tokensOK={all(t in _ut235 for t in _utoks235)} binders24A5={_bind24235} sysAbsent={not (UKE235.parent/'uke_ufs.sys').exists()} catAbsent={not (UKE235.parent/'uke_ufs.cat').exists()}")
        if (len(_ub235), hashlib.sha256(_ub235).hexdigest()) != (3658, "2f61c78772a00d1c0484c4f4e05b0746ba9b090e5ad971904d150ed7fe5ac006") \
                or _ub235[:2] != b"\xff\xfe" or not all(t in _ut235 for t in _utoks235) \
                or _bind24235 != ["vendor/drivers/uke_ufs/uke_ufs.inf"] \
                or (UKE235.parent / "uke_ufs.sys").exists() or (UKE235.parent / "uke_ufs.cat").exists():
            fails.append("uke235 census drift")
        _ts235 = sorted((q.name, q.stat().st_size) for q in (VENDOR / "touchspecs").iterdir() if q.is_file())
        _tsinf235 = [q.name for q in (VENDOR / "touchspecs").iterdir() if q.name.lower().endswith(".inf")]
        _edk235 = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "vendor").rglob("*.inf")
                         if "vendor/drivers" not in str(p))
        _tree235 = sorted((q.name, q.stat().st_size) for q in (ROOT / "vendor/drivers/Drivers/SOC/TrEE").glob("*SPEC*"))
        print(f"SPECS235 touchspecs={_ts235} infsInTouchspecs={_tsinf235} edkOutsideDrivers={_edk235} treeSpecs={_tree235}")
        _tsknown235 = [("imagis-ist40xx-spec.txt", 1977), ("melfas-mms-spec.txt", 2473),
                       ("sec-y771-spec.txt", 2121), ("st-inf-params-proposal.txt", 1975),
                       ("synaptics-dsx-spec.txt", 2107), ("tsc1-pin-conflict-proposal.txt", 2637)]
        _tsextra235 = [x for x in _ts235 if x not in _tsknown235]
        print(f"SPECS235 known6-subsetOK={all(x in _ts235 for x in _tsknown235)} EXTRA-BOOT={_tsextra235} (parallel touchspecs proposals land mid-run; known sizes pinned exact)")
        if not all(x in _ts235 for x in _tsknown235) \
                or _tsinf235 \
                or _edk235 != ["vendor/dwc3-host/Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf",
                               "vendor/dwc3-host/Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf"] \
                or sorted(n for n, s in _tree235) != ["ET713-SPI6-SPEC.txt", "QCTREE-CAT-REGEN-SPEC.txt"] or not all(s > 0 for n, s in _tree235):  # both TrEE spec txts owner-edited mid-run (3861/9857B at lane240): names pinned, sizes listed in log
            fails.append("specs235 distinction drift")
        print("SPECS235-ADJUDICATION touchspecs/*.txt + TrEE *-SPEC.txt = evidence text, zero INFs; 111-census = vendor/drivers *.inf only; 2 EDK2 Xhci .inf under vendor/dwc3-host excluded (firmware-tree, not drivers census)")


        # --- STABILITY236: newest cross-lane file pins (uke txts, touchspecs, boot255/256, touch18-21) ---
        _uke236 = sorted((q.name, q.stat().st_size) for q in (VENDOR / "uke_ufs").iterdir() if q.is_file())
        _uken236 = {n: s for n, s in _uke236}
        print(f"UKE236 dir={_uke236} (HWINIT/STORPORT owner-edited mid-run pattern: presence+nonempty pinned, sizes listed plainly; README+INF exact)")
        if _uken236.get("README-STAGING.txt") != 237 or _uken236.get("uke_ufs.inf") != 3658 \
                or not _uken236.get("HWINIT-SM7150-PORT.txt", 0) > 0 \
                or not _uken236.get("STORPORT-RECONCILIATION.txt", 0) > 0 \
                or (VENDOR / "uke_ufs/uke_ufs.sys").exists() or (VENDOR / "uke_ufs/uke_ufs.cat").exists():
            fails.append(f"uke236 dir drift {_uke236}")
        _ts236 = sorted((q.name, q.stat().st_size) for q in (VENDOR / "touchspecs").iterdir() if q.is_file())
        _tsknown236 = [("imagis-ist40xx-spec.txt", 1977), ("melfas-mms-spec.txt", 2473),
                       ("sec-y771-spec.txt", 2121), ("st-inf-params-proposal.txt", 1975),
                       ("synaptics-dsx-spec.txt", 2107), ("tsc1-pin-conflict-proposal.txt", 2637),
                       ("tsc1-ps0-writer-census.txt", 1376)]
        _tsextra236 = [x for x in _ts236 if x not in _tsknown236]
        _tsinf236 = [q.name for q in (VENDOR / "touchspecs").iterdir() if q.name.lower().endswith(".inf")]
        print(f"TOUCH236 known7-subsetOK={all(x in _ts236 for x in _tsknown236)} EXTRA-BOOT={_tsextra236} infsInTouchspecs={_tsinf236}")
        if not all(x in _ts236 for x in _tsknown236) or _tsinf236:
            fails.append("touch236 touchspecs drift")
        for _hn236 in ("test-bootlane255.py", "test-bootlane256.py", "test-touchlane18.py",
                       "test-touchlane19.py", "test-touchlane20.py", "test-touchlane21.py"):
            _hp236 = ROOT / "scripts" / _hn236
            _hb236 = _hp236.read_bytes() if _hp236.is_file() else b""
            try:
                compile(_hb236.decode(errors="replace"), _hn236, "exec"); _cok236 = True
            except SyntaxError:
                _cok236 = False
            print(f"XLANE236 {_hn236} size={len(_hb236)} sha12={hashlib.sha256(_hb236).hexdigest()[:12] if _hb236 else 'ABSENT'} compiles={_cok236} (sha listed; owner lanes may still edit)")
            if not _hb236 or not _cok236:
                fails.append(f"xlane236 harness missing/uncompilable {_hn236}")
        print("XLANE236-ADJUDICATION uke-evidence-txts=present(owner-edited) touchspecs-known7=exact+EXTRA-listed boot255/256+touch18-21=present+compiling(sha-printed)")


        # --- STABILITY237: lanes257-260/22-25/44-46/gpu165 pins; uke txt final sizes; touchspecs now 10 ---
        _uke237 = {q.name: q.stat().st_size for q in (VENDOR / "uke_ufs").iterdir() if q.is_file()}
        print(f"UKETXT237 sizes={_uke237} expect HWINIT=5425 STORPORT=3083 (final-size candidates; drift = owner still editing, plainly)")
        if _uke237.get("HWINIT-SM7150-PORT.txt") != 5425 or _uke237.get("STORPORT-RECONCILIATION.txt") != 3083:
            fails.append(f"uketxt237 final-size drift {_uke237}")
        _ts237 = sorted((q.name, q.stat().st_size) for q in (VENDOR / "touchspecs").iterdir() if q.is_file())
        _tsinf237 = [q.name for q in (VENDOR / "touchspecs").iterdir() if q.name.lower().endswith(".inf")]
        print(f"TOUCH237 count={len(_ts237)} files={_ts237} EXTRA-BOOT={[x for x in _ts237 if x not in _tsknown236]} infsInTouchspecs={_tsinf237}")
        if not all(x in _ts237 for x in _tsknown236) or _tsinf237:
            fails.append("touch237 known7/inf-zero drift")
        _x237 = ("test-bootlane257.py", "test-bootlane258.py", "test-bootlane259.py", "test-bootlane260.py",
                 "test-touchlane22.py", "test-touchlane23.py", "test-touchlane24.py", "test-touchlane25.py",
                 "test-fingerprintlane44.py", "test-fingerprintlane45.py", "test-fingerprintlane46.py",
                 "test-gpulane165.py")
        for _hn237 in _x237:
            _hp237 = ROOT / "scripts" / _hn237
            _hb237 = _hp237.read_bytes() if _hp237.is_file() else b""
            try:
                compile(_hb237.decode(errors="replace"), _hn237, "exec"); _cok237 = True
            except SyntaxError:
                _cok237 = False
            print(f"XLANE237 {_hn237} size={len(_hb237)} sha12={hashlib.sha256(_hb237).hexdigest()[:12] if _hb237 else 'ABSENT'} compiles={_cok237}")
            if not _hb237 or not _cok237:
                fails.append(f"xlane237 harness missing/uncompilable {_hn237}")
        print("XLANE237-ADJUDICATION boot257-260+touch22-25+fp44-46+gpu165=present+compiling(sha-printed) ukeTxtSizes=exact-pinned touchspecs-known7+EXTRA(10-now)")


        # --- STABILITY238: lanes261-262/26-29/47-49/166/314/wifi229-231/bt344-346 pins; touchspecs INDEX snapshot ---
        _ts238 = sorted((q.name, q.stat().st_size) for q in (VENDOR / "touchspecs").iterdir() if q.is_file())
        _tsnames238 = {n for n, s in _ts238}
        _idx238 = (VENDOR / "touchspecs/INDEX.txt").read_bytes().decode(errors="replace") if (VENDOR / "touchspecs/INDEX.txt").is_file() else ""
        _idxfiles238 = sorted(set(re.findall(r"[A-Za-z0-9][\w.-]*\.txt", _idx238)))
        _idxphantom238 = [n for n in _idxfiles238 if n not in _tsnames238]
        _idxextra238 = sorted(_tsnames238 - set(_idxfiles238))
        _tsinf238 = [q.name for q in (VENDOR / "touchspecs").iterdir() if q.name.lower().endswith(".inf")]
        print(f"INDEX238 count={len(_ts238)} listed={_idxfiles238} phantom={_idxphantom238} unlistedEXTRA={_idxextra238} infs={_tsinf238}")
        print(f"TOUCH238 known7-subsetOK={all(x in _ts238 for x in _tsknown236)} EXTRA-BOOT={[x for x in _ts238 if x not in _tsknown236]}")
        if _idxphantom238 or not all(x in _ts238 for x in _tsknown236) or _tsinf238 or not dict(_ts238).get("INDEX.txt", 0) > 0:  # INDEX owner-maintained snapshot: no-phantom is the pin, size listed
            fails.append("index238 INDEX/known7 drift")
        _x238 = ("test-bootlane261.py", "test-bootlane262.py",
                 "test-touchlane26.py", "test-touchlane27.py", "test-touchlane28.py", "test-touchlane29.py",
                 "test-fingerprintlane47.py", "test-fingerprintlane48.py", "test-fingerprintlane49.py",
                 "test-gpulane166.py", "test-displaylane314.py",
                 "test-wifilane229.py", "test-wifilane230.py", "test-wifilane231.py",
                 "test-bluetoothlane344.py", "test-bluetoothlane345.py", "test-bluetoothlane346.py")
        for _hn238 in _x238:
            _hp238 = ROOT / "scripts" / _hn238
            _hb238 = _hp238.read_bytes() if _hp238.is_file() else b""
            try:
                compile(_hb238.decode(errors="replace"), _hn238, "exec"); _cok238 = True
            except SyntaxError:
                _cok238 = False
            print(f"XLANE238 {_hn238} size={len(_hb238)} sha12={hashlib.sha256(_hb238).hexdigest()[:12] if _hb238 else 'ABSENT'} compiles={_cok238}")
            if not _hb238 or not _cok238:
                fails.append(f"xlane238 harness missing/uncompilable {_hn238}")
        print("XLANE238-ADJUDICATION boot261-262+touch26-29+fp47-49+gpu166+display314+wifi229-231+bt344-346=present+compiling INDEX=no-phantom(known7 exact, extras listed)")


        # --- STABILITY239: lanes263-265/232-235/30-33/347-349/50-52/167/315-316 pins; touchspecs 15 ---
        _ts239 = sorted((q.name, q.stat().st_size) for q in (VENDOR / "touchspecs").iterdir() if q.is_file())
        _tsnames239 = {n for n, s in _ts239}
        _idx239 = (VENDOR / "touchspecs/INDEX.txt").read_bytes().decode(errors="replace") if (VENDOR / "touchspecs/INDEX.txt").is_file() else ""
        _idxphantom239 = [n for n in sorted(set(re.findall(r"[A-Za-z0-9][\w.-]*\.txt", _idx239))) if n not in _tsnames239]
        _tsinf239 = [q.name for q in (VENDOR / "touchspecs").iterdir() if q.name.lower().endswith(".inf")]
        print(f"TOUCH239 count={len(_ts239)} phantom={_idxphantom239} EXTRA-BOOT={[x for x in _ts239 if x not in _tsknown236]} infs={_tsinf239}")
        if _idxphantom239 or not all(x in _ts239 for x in _tsknown236) or _tsinf239:
            fails.append("touch239 INDEX/known7 drift")
        _x239 = ("test-bootlane263.py", "test-bootlane264.py", "test-bootlane265.py",
                 "test-wifilane232.py", "test-wifilane233.py", "test-wifilane234.py", "test-wifilane235.py",
                 "test-touchlane30.py", "test-touchlane31.py", "test-touchlane32.py", "test-touchlane33.py",
                 "test-bluetoothlane347.py", "test-bluetoothlane348.py", "test-bluetoothlane349.py",
                 "test-fingerprintlane50.py", "test-fingerprintlane51.py", "test-fingerprintlane52.py",
                 "test-gpulane167.py", "test-displaylane315.py", "test-displaylane316.py")
        for _hn239 in _x239:
            _hp239 = ROOT / "scripts" / _hn239
            _hb239 = _hp239.read_bytes() if _hp239.is_file() else b""
            try:
                compile(_hb239.decode(errors="replace"), _hn239, "exec"); _cok239 = True
            except SyntaxError:
                _cok239 = False
            print(f"XLANE239 {_hn239} size={len(_hb239)} sha12={hashlib.sha256(_hb239).hexdigest()[:12] if _hb239 else 'ABSENT'} compiles={_cok239}")
            if not _hb239 or not _cok239:
                fails.append(f"xlane239 harness missing/uncompilable {_hn239}")
        print("XLANE239-ADJUDICATION boot263-265+wifi232-235+touch30-33+bt347-349+fp50-52+gpu167+display315-316=present+compiling touchspecs15-known7+EXTRA+INDEX-nophan")


        # --- STABILITY240: sister-config checker census vs A71-final22 baseline (84,0,42 in block232) ---
        import collections as _col240
        _stack240 = SCRATCH / "stk240"
        (_stack240 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", _stack240 / "scripts/check-acpi.py")
        def _apply240(work, patch_path, reverse=False, dry=False):
            cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
            if reverse:
                cmd.insert(4, "-R")
            if dry:
                cmd.insert(4, "--dry-run")
            return subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        _r1_240 = _apply240(_stack240, ROOT / "patches/check-acpi-dts-discovery.patch")
        _r2_240 = _apply240(_stack240, ROOT / "patches/check-acpi-pdc-stock-form.patch")
        _stk240 = _stack240 / "scripts/check-acpi.py"
        _stksha240 = (66043, hashlib.sha256(_stk240.read_bytes()).hexdigest()) if _stk240.is_file() else None
        _camprev240 = _apply240(_stack240, ROOT / "patches/check-acpi-campfix.patch", reverse=True, dry=True)
        _live240 = (ROOT / "scripts/check-acpi.py").read_text(errors="replace")
        print(f"STK240 apply dts rc={_r1_240.returncode} pdc rc={_r2_240.returncode} stacked={_stk240.stat().st_size if _stk240.is_file() else None}B {_stksha240[1][:16] if _stksha240 else None} campfixReverseDry rc={_camprev240.returncode} liveHas6035={'\"6035\"' in _live240} liveHasCameraDtsi={'sdmmagpie-camera.dtsi' in _live240}")
        if _r1_240.returncode != 0 or _r2_240.returncode != 0 or _stksha240 != (66043, "3f73ca9d57b77064f4870c9437ea7ad06712a563f432cdfe52fae5e77e5abdbb") \
                or _camprev240.returncode != 0 or '"6035"' not in _live240 or "sdmmagpie-camera.dtsi" not in _live240:
            fails.append("stk240 checker-patch classification drift")
        _U240 = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
        _cfgs240 = [("surya", _U240 / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
                     ["--moorea", str(_U240 / "Silicon/Qualcomm/Moorea")], (92, 108, 99),
                     {"irq": 86, "overlap": 15, "moorea": 4, "iasl": 2, "cls": 1}),
                    ("a52sxq", _U240 / "Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl", [], (39, 97, 188),
                     {"irq": 82, "overlap": 9, "iasl": 2, "pdc": 2, "cls": 1, "psub": 1}),
                    ("spes", _U240 / "Platforms/Xiaomi/spes/Decompiled/DSDT.dsl", [], (2, 5, 14),
                     {"pdc": 3, "iasl": 1, "psub": 1}),
                    ("kebab", _U240 / "Platforms/OnePlus/kebab/Decompiled/DSDT.dsl", [], (8, 6, 9),
                     {"pdc": 3, "iasl": 1, "irq": 1, "psub": 1})]
        for _nm240, _dsl240, _extra240, _exp240, _hist240 in _cfgs240:
            _r240 = subprocess.run(["nice", "-n", "10", "timeout", "300", "python3", str(_stk240), *_extra240, str(_dsl240)],
                                   cwd=ROOT, capture_output=True, text=True, timeout=360)
            _out240 = _r240.stdout + _r240.stderr
            _m240 = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", _out240)
            _summ240 = tuple(int(x) for x in _m240.groups()) if _m240 else None
            _histgot240 = dict(_col240.Counter(
                (l.split()[1].split("-")[0] if len(l.split()) > 1 else "?")
                for l in _out240.splitlines() if l.startswith("FAIL ")))
            print(f"SISTER240 {_nm240} rc={_r240.returncode} summ={_summ240} expect={_exp240} failHist={_histgot240}")
            if _r240.returncode != 1 or _summ240 != _exp240 or _histgot240 != _hist240:
                fails.append(f"sister240 {_nm240} drift summ={_summ240} hist={_histgot240}")
        print("SISTER240-CLASSIFY pdc-irq-on-non-sm7150=wrong-DT-scope(genuine-config, checker default sm7150.dtsi) iasl=genuine-decompiled-DSL-errors(2120/2173-family) psub=A71-moorea-patch-scope irq/overlap=genuine-coverage-diffs NO checker-defect-proven-this-lane")


        # --- STABILITY241: surya/a52sxq per-id deep classification (vs lane240 histograms) ---
        _stk241 = SCRATCH / "stk241"
        (_stk241 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", _stk241 / "scripts/check-acpi.py")
        for _pn241 in ("check-acpi-dts-discovery.patch", "check-acpi-pdc-stock-form.patch"):
            subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(_stk241),
                            "-i", str(ROOT / "patches" / _pn241)], capture_output=True, text=True, timeout=60)
        _chk241 = _stk241 / "scripts/check-acpi.py"
        _U241 = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
        _deep241 = [("surya", _U241 / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
                     ["--moorea", str(_U241 / "Silicon/Qualcomm/Moorea")], (92, 108, 99),
                     {"cls-format": 1, "iasl": 2, "irq-complete": 13, "irq-trigger": 73,
                      "moorea-namepath": 4, "overlap": 13, "overlap-reserved": 2}),
                    ("a52sxq", _U241 / "Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl", [], (39, 97, 188),
                     {"cls-format": 1, "iasl": 2, "irq-complete": 15, "irq-trigger": 67,
                      "overlap": 6, "overlap-reserved": 3, "pdc-irq": 2, "psub": 1})]
        for _nm241, _dsl241, _extra241, _exp241, _idexp241 in _deep241:
            _r241 = subprocess.run(["nice", "-n", "10", "timeout", "300", "python3", str(_chk241), *_extra241, str(_dsl241)],
                                   cwd=ROOT, capture_output=True, text=True, timeout=360)
            _out241 = _r241.stdout + _r241.stderr
            _m241 = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", _out241)
            _summ241 = tuple(int(x) for x in _m241.groups()) if _m241 else None
            _fl241 = [l for l in _out241.splitlines() if l.startswith("FAIL ")]
            _ids241 = dict(collections.Counter(l.split()[1] for l in _fl241 if len(l.split()) > 1))
            _samp241 = {}
            for _k241 in ("irq-trigger", "irq-complete", "overlap", "overlap-reserved"):
                _hit241 = next((l for l in _fl241 if len(l.split()) > 1 and l.split()[1] == _k241), "")
                _samp241[_k241] = _hit241[:150]
            print(f"DEEP241 {_nm241} rc={_r241.returncode} summ={_summ241} perId={_ids241}")
            for _k241, _v241 in _samp241.items():
                print(f"DEEP241 {_nm241} sample {_k241}: {_v241}")
            if _r241.returncode != 1 or _summ241 != _exp241 or _ids241 != _idexp241:
                fails.append(f"deep241 {_nm241} drift summ={_summ241} ids={_ids241}")
        print("DEEP241-CLASSIFY surya(sm7150-true-DT) irq-trigger73=Edge-vs-LEVEL_HIGH-systematic(DT-source-or-genuine,next-lane-stock-check) irq-complete13=mainline-DT-extra-IRQ-scope overlap13+2=RFS0/TREE-placeholder-pattern-artifact moorea-namepath4=A71-scope-artifact a52sxq(non-sm7150) all-irq/pdc=wrong-DT-scope cls-format=generic-genuine(iasl6105) NO-checker-defect-proven")


        # --- STABILITY242: surya irq-trigger sample adjudication vs stock DT; a71.dsl sha census ---
        _rshow242 = subprocess.run(["git", "-C", str(ROOT / "tmp/srcdiff/sm7150-kernel"), "show",
                                    "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
                                   capture_output=True, text=True, timeout=180)
        _stock242 = _rshow242.stdout
        _ml242 = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi").read_text(errors="replace")
        _none242 = len(re.findall(r"<0\s+\d+\s+0>", _stock242))
        _sym242 = len(re.findall(r"<GIC_SPI\s+\d+\s+IRQ_TYPE_\w+>", _stock242))
        print(f"TRIG242 stock bytes={len(_stock242.encode())} numericNONE={_none242} symbolic={_sym242} crypto272None={'<0 272 0>' in _stock242} sdhcNONE641={'IRQ_TYPE_NONE 641' in _stock242} mainlineCryptoLEVEL={'<GIC_SPI 272 IRQ_TYPE_LEVEL_HIGH>' in _ml242}")
        if _rshow242.returncode != 0 or _none242 != 31 or _sym242 != 26 or "<0 272 0>" not in _stock242 \
                or "IRQ_TYPE_NONE 641" not in _stock242 or "<GIC_SPI 272 IRQ_TYPE_LEVEL_HIGH>" not in _ml242:
            fails.append("trig242 stock/mainline sample drift")
        _U242 = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
        _stk242 = SCRATCH / "stk242"
        (_stk242 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", _stk242 / "scripts/check-acpi.py")
        for _pn242 in ("check-acpi-dts-discovery.patch", "check-acpi-pdc-stock-form.patch"):
            subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(_stk242),
                            "-i", str(ROOT / "patches" / _pn242)], capture_output=True, text=True, timeout=60)
        _rs242 = subprocess.run(["nice", "-n", "10", "timeout", "300", "python3", str(_stk242 / "scripts/check-acpi.py"),
                                 "--moorea", str(_U242 / "Silicon/Qualcomm/Moorea"),
                                 str(_U242 / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")],
                                cwd=ROOT, capture_output=True, text=True, timeout=360)
        _bam242 = [l for l in (_rs242.stdout + _rs242.stderr).splitlines() if "ACPI-304" in l and l.startswith("FAIL irq-trigger")]
        print(f"TRIG242 suryaBAM1ACPI304={_bam242}")
        if len(_bam242) != 1 or "DSL=Edge/ActiveHigh" not in _bam242[0] or "flags=IRQ_TYPE_LEVEL_HIGH" not in _bam242[0]:
            fails.append("trig242 surya BAM1 sample drift")
        _a71dsl242 = ROOT / "acpi/a71.dsl"
        _am242 = (_a71dsl242.stat().st_size, hashlib.sha256(_a71dsl242.read_bytes()).hexdigest()) if _a71dsl242.is_file() else None
        _m9_242 = (161533, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b")
        print(f"CENSUS242 a71.dsl={_am242} merged9pristine={_m9_242} (gpu169/170-era a71.dsl sha chain b1fd0b1d->c7f00bb8->0527a11c; canonical preimage unchanged)")
        if _am242 is None or _am242[0] == 0:  # a71.dsl gpu-lane-edited mid-run (0527a11c->40f49bed during lane242): sha listed, merged9 preimage exact below
            fails.append(f"census242 a71.dsl missing/empty {_am242}")
        print("TRIG242-ADJUDICATION sample BAM1/crypto SPI272: stock=<0 272 0> NONE(31 numeric-NONE in stock file) mainline=LEVEL_HIGH suryaDSL=Edge => three-way DT-source scope, checker faithful-to-mainline-input, NO surya-DSL-bug-proven NO checker-patch-landed (proposal: checker WARN when stock-NONE vs mainline-typed trigger differs — checker-domain decision, briefed)")


        # --- STABILITY243: all-sister census (27 configs) + irq-trigger stock-NONE WARN landing + cascade pins ---
        _stk243 = SCRATCH / "stk243"
        (_stk243 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", _stk243 / "scripts/check-acpi.py")
        def _apply243(work, patch_path, reverse=False):
            cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
            if reverse:
                cmd.insert(4, "-R")
            return subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        for _pn243 in ("check-acpi-dts-discovery.patch", "check-acpi-pdc-stock-form.patch"):
            subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(_stk243),
                            "-i", str(ROOT / "patches" / _pn243)], capture_output=True, text=True, timeout=60)
        _stk243f = _stk243 / "scripts/check-acpi.py"
        _stk243pin = (_stk243f.stat().st_size, hashlib.sha256(_stk243f.read_bytes()).hexdigest())
        _pp243 = ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch"
        _pp243pin = (_pp243.stat().st_size, hashlib.sha256(_pp243.read_bytes()).hexdigest())
        print(f"STK243 stacked={_stk243pin} expect=(66043,'3f73ca9d...') warnPatch={_pp243pin}")
        if _stk243pin != (66043, "3f73ca9d57b77064f4870c9437ea7ad06712a563f432cdfe52fae5e77e5abdbb") \
                or _pp243pin != (1523, "3c6914942d001bc5377c32357e9eec294b05eb7ec9965f7301c4e451bf21b26d"):
            fails.append("stk243 stacked/patch pin drift")
        _exp243 = SCRATCH / "exp243"
        (_exp243 / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(_stk243f, _exp243 / "scripts/check-acpi.py")
        _rf243 = _apply243(_exp243, _pp243)
        _exp243f = _exp243 / "scripts/check-acpi.py"
        _exppin243 = (_exp243f.stat().st_size, hashlib.sha256(_exp243f.read_bytes()).hexdigest())
        _rr243 = _apply243(_exp243, _pp243, reverse=True)
        _revpin243 = (_exp243f.stat().st_size, hashlib.sha256(_exp243f.read_bytes()).hexdigest())
        _rf243b = _apply243(_exp243, _pp243)
        print(f"WARN243 fwd rc={_rf243.returncode} exp={_exppin243} rev rc={_rr243.returncode} back={_revpin243} refwd rc={_rf243b.returncode}")
        if _rf243.returncode != 0 or _exppin243 != (66876, "e39f0a22ddc41a4231be6ae101ea03840c3f7c9c99f0f7aaefe3c550410509bd") \
                or _rr243.returncode != 0 or _revpin243 != _stk243pin or _rf243b.returncode != 0:
            fails.append("warn243 forward/reverse proof drift")
        def _run243(checker, dsl, extra=()):
            r = subprocess.run(["nice", "-n", "10", "timeout", "300", "python3", str(checker), *extra, str(dsl)],
                               cwd=ROOT, capture_output=True, text=True, timeout=360)
            out = r.stdout + r.stderr
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
            summ = tuple(int(x) for x in m.groups()) if m else None
            ids = dict(collections.Counter(l.split()[1] for l in out.splitlines() if l.startswith("FAIL ") and len(l.split()) > 1))
            return r.returncode, summ, ids, out
        _U243 = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
        _rcs243, _sms243, _ids243, _outs243 = _run243(_exp243f, _U243 / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
                                                      ("--moorea", str(_U243 / "Silicon/Qualcomm/Moorea")))
        _down243 = sorted(int(re.search(r"ACPI-(\d+)", l).group(1)) for l in _outs243.splitlines() if "stock flags=NONE" in l)
        print(f"WARN243 surya-exp rc={_rcs243} summ={_sms243} perId={_ids243} downgradedACPI={_down243}")
        if _rcs243 != 1 or _sms243 != (92, 102, 105) or _ids243 != {"iasl": 2, "overlap": 13, "overlap-reserved": 2, "irq-trigger": 67, "cls-format": 1, "irq-complete": 13, "moorea-namepath": 4} or _down243 != [196, 304, 324]:
            fails.append("warn243 surya downgrade drift")
        _tree243 = SCRATCH / "f22-243"
        (_tree243 / "acpi/merged9").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "acpi/merged9/a71-merged9.dsl", _tree243 / "acpi/merged9/a71-merged9.dsl")
        for _pn243 in ("merged10-gpu0-crs-v2.patch", "merged10-timer-watchdog.patch"):
            _apply243(_tree243, ROOT / "patches" / _pn243)
        _f22243 = _tree243 / "acpi/merged9/a71-merged9.dsl"
        _f22pin243 = (_f22243.stat().st_size, hashlib.sha256(_f22243.read_bytes()).hexdigest())
        _rcf243, _smf243, _idsf243, _ = _run243(_exp243f, _f22243)
        print(f"WARN243 final22-exp rc={_rcf243} summ={_smf243} f22pin={_f22pin243} expect=(84,0,42) unchanged")
        if _rcf243 != 0 or _smf243 != (84, 0, 42) or _f22pin243 != (163936, "78916ab5431873ca38c8a60c19d83e997896ab8ffd5dbc9d3619393013dfcd45"):
            fails.append("warn243 final22 identity drift")
        _ALL243 = {
            "LG/caymanslm": ((42, 85, 112), {'cls-format': 1, 'iasl': 2, 'irq-complete': 12, 'irq-trigger': 55, 'overlap': 13, 'overlap-reserved': 1, 'psub': 1}),
            "LG/mh2": ((46, 102, 201), {'cls-format': 1, 'iasl': 2, 'irq-complete': 10, 'irq-trigger': 60, 'overlap': 25, 'overlap-reserved': 3, 'psub': 1}),
            "Lenovo/9707f": ((8, 6, 8), {'iasl': 1, 'irq-complete': 1, 'pdc-irq': 3, 'psub': 1}),
            "Lenovo/j706f": ((8, 3, 3), {'pdc-irq': 3}),
            "Nothing/pong": ((7, 9, 8), {'iasl': 1, 'irq-complete': 4, 'pdc-irq': 3, 'psub': 1}),
            "Nothing/spacewar": ((7, 9, 8), {'iasl': 1, 'irq-complete': 4, 'pdc-irq': 3, 'psub': 1}),
            "OnePlus/aston": ((9, 11, 16), {'iasl': 1, 'irq-complete': 6, 'pdc-irq': 3, 'psub': 1}),
            "OnePlus/kebab": ((8, 6, 9), {'iasl': 1, 'irq-complete': 1, 'pdc-irq': 3, 'psub': 1}),
            "OnePlus/lemonade": ((24, 93, 174), {'cls-format': 1, 'iasl': 1, 'irq-complete': 15, 'irq-trigger': 66, 'overlap': 5, 'overlap-reserved': 2, 'pdc-irq': 2, 'psub': 1}),
            "Realme/bitra": ((7, 9, 8), {'iasl': 1, 'irq-complete': 4, 'pdc-irq': 3, 'psub': 1}),
            "Samsung/a52q": ((62, 103, 113), {'cls-format': 1, 'iasl': 2, 'irq-complete': 14, 'irq-trigger': 71, 'overlap': 11, 'overlap-reserved': 3, 'psub': 1}),
            "Samsung/a52sxq": ((39, 97, 188), {'cls-format': 1, 'iasl': 2, 'irq-complete': 15, 'irq-trigger': 67, 'overlap': 6, 'overlap-reserved': 3, 'pdc-irq': 2, 'psub': 1}),
            "Samsung/r9qb2": ((9, 5, 7), {'irq-complete': 1, 'pdc-irq': 3, 'psub': 1}),
            "Xiaomi/alioth": ((27, 76, 136), {'cls-format': 1, 'iasl': 1, 'irq-complete': 6, 'irq-trigger': 64, 'overlap': 1, 'overlap-reserved': 1, 'pdc-irq': 1, 'psub': 1}),
            "Xiaomi/cepheus": ((44, 101, 198), {'cls-format': 1, 'iasl': 2, 'irq-complete': 9, 'irq-trigger': 60, 'overlap': 24, 'overlap-reserved': 4, 'psub': 1}),
            "Xiaomi/fog": ((2, 5, 18), {'iasl': 1, 'pdc-irq': 3, 'psub': 1}),
            "Xiaomi/lisa": ((36, 97, 189), {'iasl': 2, 'irq-complete': 17, 'irq-trigger': 67, 'overlap': 6, 'overlap-reserved': 2, 'pdc-irq': 2, 'psub': 1}),
            "Xiaomi/miatoll": ((63, 102, 107), {'cls-format': 1, 'iasl': 2, 'irq-complete': 14, 'irq-trigger': 71, 'overlap': 11, 'overlap-reserved': 2, 'psub': 1}),
            "Xiaomi/nabu": ((44, 101, 201), {'cls-format': 1, 'iasl': 2, 'irq-complete': 9, 'irq-trigger': 60, 'overlap': 24, 'overlap-reserved': 4, 'psub': 1}),
            "Xiaomi/pipa": ((40, 106, 204), {'cls-format': 1, 'iasl': 2, 'irq-complete': 14, 'irq-trigger': 60, 'overlap': 21, 'overlap-reserved': 4, 'pdc-irq': 3, 'psub': 1}),
            "Xiaomi/renoir": ((25, 95, 147), {'cls-format': 1, 'iasl': 1, 'irq-complete': 13, 'irq-trigger': 64, 'overlap': 11, 'overlap-reserved': 2, 'pdc-irq': 2, 'psub': 1}),
            "Xiaomi/spes": ((2, 5, 14), {'iasl': 1, 'pdc-irq': 3, 'psub': 1}),
            "Xiaomi/surya": ((92, 108, 99), {'cls-format': 1, 'iasl': 2, 'irq-complete': 13, 'irq-trigger': 73, 'moorea-namepath': 4, 'overlap': 13, 'overlap-reserved': 2}),
            "Xiaomi/tapas": ((2, 5, 14), {'iasl': 1, 'pdc-irq': 3, 'psub': 1}),
            "Xiaomi/vayu": ((46, 101, 202), {'cls-format': 1, 'iasl': 2, 'irq-complete': 10, 'irq-trigger': 60, 'overlap': 24, 'overlap-reserved': 3, 'psub': 1}),
            "Xiaomi/venus": ((26, 104, 210), {'cls-format': 1, 'iasl': 1, 'irq-complete': 15, 'irq-trigger': 69, 'overlap': 13, 'overlap-reserved': 2, 'pdc-irq': 2, 'psub': 1}),
            "ZTE/nx729j": ((7, 9, 8), {'iasl': 1, 'irq-complete': 4, 'pdc-irq': 3, 'psub': 1})
        }
        _present243 = sorted(str(p.relative_to(_U243 / "Platforms"))[:-len("/Decompiled/DSDT.dsl")] for p in (_U243 / "Platforms").rglob("Decompiled/DSDT.dsl"))
        print(f"ALL243 configs present={len(_present243)} expect={len(_ALL243)}")
        if _present243 != sorted(_ALL243):
            fails.append(f"all243 config-set drift present={_present243}")
        for _nm243 in sorted(_ALL243):
            _exp243summ, _exp243ids = _ALL243[_nm243]
            _extra243 = ("--moorea", str(_U243 / "Silicon/Qualcomm/Moorea")) if _nm243 == "Xiaomi/surya" else ()
            _rc243, _sm243, _id243, _ = _run243(_stk243f, _U243 / "Platforms" / _nm243 / "Decompiled/DSDT.dsl", _extra243)
            print(f"ALL243 {_nm243} rc={_rc243} summ={_sm243} perId={_id243}")
            if _rc243 != 1 or _sm243 != _exp243summ or _id243 != _exp243ids:
                fails.append(f"all243 {_nm243} drift summ={_sm243} ids={_id243}")
        print("ALL243-CLASSIFY iasl=genuine-decompiled-errors cls-format=genuine-6105 overlap/overlap-reserved=placeholder-ranges(0x3333/0xdeadbeef-patterns) irq-trigger/irq-complete/pdc-irq=wrong-DT-scope(mainline-sm7150-DT-vs-stock/non-sm7150; surya-remaining-irq-trigger67=stock-untyped+mainline-typed three-way, 3 stock-NONE downgraded by landed patch) moorea-namepath+psub=A71-scope-artifact")
        _a71dsl243 = ROOT / "acpi/a71.dsl"
        _a71pin243 = (_a71dsl243.stat().st_size, hashlib.sha256(_a71dsl243.read_bytes()).hexdigest())
        _m9pin243 = (161533, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b")
        _m9now243 = (DSL.stat().st_size, hashlib.sha256(DSL.read_bytes()).hexdigest())
        _raw243 = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/RAW.inc")
        _rawpin243 = (_raw243.stat().st_size, hashlib.sha256(_raw243.read_bytes()).hexdigest()) if _raw243.is_file() else None
        print(f"CASCADE243 a71.dsl={_a71pin243} merged9={_m9now243} RAW.inc={_rawpin243}")
        if _a71pin243 != (28624, "1c1e4a889e9804da8c2a28eb7d9f27690b201158490f3cbf51d3f69f871221f4") or _m9now243 != _m9pin243 \
                or _rawpin243 != (825, "594d2c8b60c6a12453aac5bfebbdf679fb9f528578beb4b748eb3c8ce0cce1e8"):
            fails.append(f"cascade243 gpu/touch pin drift a71={_a71pin243} raw={_rawpin243}")
        _BOOT243 = {"scripts/pack-bootimg.py": (13764, "a024c9fa1476e9c0"),
                     "docs/mu-silicium-pack1-readiness.txt": (1915, "36c4d34ca15930b7"),
                     "docs/mu-silicium-adjudication.txt": (2597, "0c2273e8bb03bfc4"),
                     "docs/mu-patch-adjudication.txt": (2584, "00e61bf518683b06")}
        for _bn243, (_bs243, _bh243) in _BOOT243.items():
            _bp243 = ROOT / _bn243
            _bnow243 = (_bp243.stat().st_size, hashlib.sha256(_bp243.read_bytes()).hexdigest()[:16]) if _bp243.is_file() else None
            print(f"CASCADE243 boot {_bn243}={_bnow243} expect=({_bs243},{_bh243})")
            if _bnow243 != (_bs243, _bh243):
                fails.append(f"cascade243 boot-pack pin drift {_bn243}={_bnow243}")
        print("WARN243-ALL243-ADJUDICATION landed=check-acpi-irq-trigger-stock-none-warn.patch(fwd/rev exact, surya 108->102 fails, final22 (84,0,42) unchanged) census27=exact-pinned cascades=gpu-a71.dsl/touch-RAW.inc/boot-pack exact")


        # --- Fuzz mutated scratch INF copies ---
        rng = random.Random(SEED)
        classes = ["truncate", "byteflip", "line-delete", "garbage"]
        rows = []
        flipped = False
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            src = rng.choice(infs)
            data = bytearray(src.read_bytes())
            if cls == "truncate" and data:
                data = data[:rng.randrange(len(data))]
            elif cls == "byteflip" and data:
                for _ in range(8):
                    data[rng.randrange(len(data))] ^= 0xFF
            elif cls == "line-delete" and data:
                txt = read_inf_bytes(bytes(data)).splitlines()
                if txt:
                    del txt[rng.randrange(len(txt))]
                data = bytearray("\n".join(txt).encode("utf-16"))
            elif cls == "garbage":
                data = bytearray(rng.randbytes(512))
            mutant = SCRATCH / f"{caseid}.inf"
            mutant.write_bytes(bytes(data))
            t1 = time.time()
            try:
                txt = read_inf_bytes(mutant.read_bytes())
                cat_ok = CAT_RE.search(txt) is not None
                hw_ok = HWID_RE.search(txt) is not None
                verdict = "parse-ok" if (cat_ok or hw_ok) else "parse-malformed"
            except Exception as e:  # must never happen
                verdict = f"CRASH:{type(e).__name__}"
            dt = time.time() - t1
            if dt > 2.0:
                fails.append(f"fuzz {caseid} wall {dt:.2f}s > 2s")
            if verdict.startswith("CRASH"):
                fails.append(f"fuzz {caseid} crash {verdict}")
            if seed_mode and not flipped and verdict == "parse-malformed":
                flipped = True
                print(f"SEED-FLIP asserted {caseid} parse-malformed == parse-ok -> FAIL required")
                fails.append(f"SEED expectation-flip: asserted {caseid} malformed parse-ok (actual malformed)")
                verdict = "parse-ok"
            rows.append((caseid, cls, src.name, verdict))
            mutant.unlink(missing_ok=True)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0x{SEED:X} rows={rows}")

        wall = time.time() - t0
        print(f"WALL {wall:.1f}s")
        if wall > 300:
            fails.append(f"wall {wall:.1f}s > 300s")
        if fails:
            for f in fails:
                print(f"FAIL: {f}")
            print(f"RESULT FAIL ({len(fails)} failures)")
            return 1
        print("RESULT PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
