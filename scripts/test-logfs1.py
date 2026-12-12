#!/usr/bin/env python3
"""LOGFS1 harness: stdlib only. Live re-census vs LOGFS1-AUDIT.md tokens.
--seed flips AP entry token in a tmp copy -> FAIL rc1 (self-cleaned)."""
import pathlib, re, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "LOGFS1-AUDIT.md"
TOKENS = ("logfs", "twrp", "recovery", "userdata")
EXPECT_PROJ = {"logfs": 1, "twrp": 2, "recovery": 573, "userdata": 211}
EXPECT_PROJ_FW = {"logfs": 1, "twrp": 2, "recovery": 223, "userdata": 51}
EXPECT_UX = {"logfs": 76, "twrp": 364, "recovery": 3255, "userdata": 2527}
EXPECT_HK = {"logfs": 0, "twrp": 0, "recovery": 5, "userdata": 2}
AP_ZIP = "/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"

def census(files):
    c = {t: 0 for t in TOKENS}; fw = {t: 0 for t in TOKENS}
    for p in files:
        seen = set()
        for line in p.read_text(errors="ignore").splitlines():
            low = line.lower()
            for t in TOKENS:
                if t in low:
                    c[t] += 1
                    if t not in seen: fw[t] += 1; seen.add(t)
    return c, fw

def scoped(base):
    if not base.exists(): return []
    return sorted(p for p in base.rglob("*.md")
                  if len(p.relative_to(base).parts) == 1
                  or p.relative_to(base).parts[0] in ("docs", "Documentation", "doc"))

fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=LOGFS-EVIDENCE-GAP", "LOGFS_A71_LOCATION=UNKNOWN",
                "RECOVERY_PARTITION_SIZE=UNKNOWN", "RECOVERY_KEYS=UNKNOWN-KEYS",
                "FBE_EVIDENCE=ABSENT", "AP_TAR_RECOVERY_ENTRY=recovery.img.lz4:31707720",
                "AP_ZIP_SIZE=5853721210", "OUT_TWRP_RECOVERY_COUNT=0",
                "DL_TWRP_GTA4L_SIZE=100669440", "PROJ_MD_TOKEN_LINES logfs=1 twrp=2 recovery=573 userdata=211"):
        chk(tok in text, f"{label} token {tok!r}")

def run_checks():
    text = AUDIT.read_text(errors="ignore")
    check_audit_text(text, "audit")
    # live re-census, project root *.md excl. this audit
    files = [p for p in sorted(ROOT.glob("*.md")) if p.name != "LOGFS1-AUDIT.md"]
    c, fw = census(files)
    print(f"proj_md_excl={len(files)} lines={c} files_with={fw}")
    chk(c == EXPECT_PROJ, f"proj token lines {c} == {EXPECT_PROJ}")
    chk(fw == EXPECT_PROJ_FW, f"proj files_with {fw} == {EXPECT_PROJ_FW}")
    ux = scoped(pathlib.Path("/home/signalss/a71/UniXNU")); uc, _ = census(ux)
    print(f"unixnu_scoped={len(ux)} lines={uc}")
    chk(len(ux) == 1386 and uc == EXPECT_UX, f"unixnu {len(ux)} {uc}")
    hk = scoped(pathlib.Path("/home/signalss/a71/hakios")); hc, _ = census(hk)
    print(f"hakios_scoped={len(hk)} lines={hc}")
    chk(len(hk) == 33 and hc == EXPECT_HK, f"hakios {len(hk)} {hc}")
    # quoted source lines
    q = [("WINPE-AUDIT.md", 58, "logfs partition"), ("WINPE-AUDIT.md", 58, "simpleinit.static.uefi.cfg"),
         ("WEBHAKIOS-AUDIT.md", 110, "For building TWRP for Samsung Galaxy A71"),
         ("PIT-AUDIT.md", 53, "RECOVERY"), ("PIT-AUDIT.md", 53, "UNKNOWN"),
         ("APENTRIES-AUDIT.md", 28, "recovery.img.lz4"), ("APENTRIES-AUDIT.md", 28, "31707720"),
         ("TEST-GUIDE.md", 190, "custom recovery with `adb`"),
         ("PHONE-READY.md", 20, "Volume Down + Power"), ("STOCKBOOT-AUDIT.md", 64, "nothing ties them")]
    for fn, ln, needle in q:
        ls = (ROOT / fn).read_text(errors="ignore").splitlines()
        chk(ln <= len(ls) and needle in ls[ln - 1], f"{fn}:{ln} contains {needle!r}")
    # disk census: out/ (fd-equivalent), Downloads stats, AP zip central dir
    out_hits = [p.name for p in (ROOT / "out").rglob("*") if p.is_file()
                and ("twrp" in p.name.lower() or "recovery" in p.name.lower())]
    chk(out_hits == [], f"out twrp/recovery count=0 got {out_hits}")
    dl = pathlib.Path("/home/signalss/Downloads")
    for name, size in [("recovery.img", 100663296), ("recovery(1).img", 67108864),
                       ("twrp-3.7.1_12-0-gta4l.img.tar", 100669440)]:
        p = dl / name
        chk(p.exists() and p.stat().st_size == size, f"Downloads {name} size={size}")
    ap = pathlib.Path(AP_ZIP)
    chk(ap.exists() and ap.stat().st_size == 5853721210, "AP zip present size=5853721210")
    if ap.exists():
        with zipfile.ZipFile(ap) as z:
            infos = z.infolist()
            chk(len(infos) == 2 and infos[0].file_size == 7367731322
                and infos[0].filename.endswith("_meta_OS13.tar.md5"),
                f"AP zip members={[(i.filename, i.file_size) for i in infos]}")
    chk(not (ROOT / "tmp/phase-logfs1/seed-LOGFS1-AUDIT.md").exists(), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = ROOT / "tmp/phase-logfs1"; tmp.mkdir(parents=True, exist_ok=True)
        seed = tmp / "seed-LOGFS1-AUDIT.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace(
            "recovery.img.lz4:31707720", "recovery.img.lz4:31707721"))
        before = len(fails)
        check_audit_text(seed.read_text(errors="ignore"), "seed")
        seed.unlink(missing_ok=True)
        print("SEED-RESULT", "FAIL rc1 as required" if len(fails) > before else "UNEXPECTED PASS")
        return 1 if len(fails) > before else 0
    run_checks()
    print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
