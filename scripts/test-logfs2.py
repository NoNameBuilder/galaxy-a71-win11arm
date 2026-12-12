#!/usr/bin/env python3
"""LOGFS2 harness: stdlib only. Live re-hash/re-count vs LOGFS2-AUDIT.md tokens.
--seed flips decompressed-size token in a tmp copy -> FAIL rc1 (self-cleaned)."""
import hashlib, pathlib, re, sys, tarfile, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "LOGFS2-AUDIT.md"
DL = pathlib.Path("/home/signalss/Downloads")
AP_ZIP = DL / "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
BASELINE = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/docs/hardware-baseline.md")
VERIFYPY = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/scripts/verify.py")
TOKENS = ("a71", "a715", "gta4l", "qssi", "board")
STRRE = re.compile(rb"[\x20-\x7e]{8,}")
EXPECT_DL = {
 "recovery.img": (100663296, "1838ec4f779a5b43ec3bb5aef0420b70959cd158f0411086d177a1c1dc71205c",
   "f380c3f3e884403c6ec475274a149c9b885a01d8eb4e261ed818c1333c7ace6f", 92175,
   {"a71": 1, "a715": 0, "gta4l": 0, "qssi": 0, "board": 72}),
 "recovery(1).img": (67108864, "4f4927d12d04c32aeedd571beaf939faa147df08cfe812accb5e3e4a146c7bac",
   "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9", 48941,
   {"a71": 41, "a715": 0, "gta4l": 0, "qssi": 0, "board": 26}),
 "twrp-3.7.1_12-0-gta4l.img.tar": (100669440, "28f049b4480fe110baef25200ff67b59531b0e9ca62121016855778018703659",
   "32c464ad9ca3a7955591195eb2a25cbcede2adf10d26289adbc3f22e33dedb91", 92178,
   {"a71": 1, "a715": 0, "gta4l": 0, "qssi": 0, "board": 72}),
}
EXTS2 = {".md", ".txt", ".conf", ".cfg", ".rc", ".toml", ".ini", ".sh", ".te", ".fstab"}
EXTS_A71 = {".md", ".py", ".c", ".h", ".toml", ".cfg", ".txt", ".sh"}

fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=LOGFS2-GAPS-NAMED", "DL_RECOVERY_IMG_VERDICT=NO-TOKENS",
                "DL_RECOVERY1_IMG_VERDICT=EVIDENCED-A71", "DL_TWRP_GTA4L_VERDICT=OTHER-DEVICE",
                "DL_STRINGS recovery.img total=92175 a71=1 a715=0 gta4l=0 qssi=0 board=72",
                "DL_STRINGS recovery(1).img total=48941 a71=41 a715=0 gta4l=0 qssi=0 board=26",
                "TWRP_TAR_INNER=recovery.img:100663296",
                "AP_TAR_RECOVERY_ENTRY=recovery.img.lz4:31707720",
                "AP_RECOVERY_DECOMPRESSED_LZ4T=82726912",
                "RECOVERY_PARTITION_SIZE=82726912 RECOVERY_VS_AP_DECOMPRESSED=EQUAL",
                "LOGFS_A71_HIT=A71-SPECIFIC LOGFS_A71_LOCATION=UNKNOWN-OTHER-LUN",
                "M_CLOSED=1 M_OPEN=5"):
        chk(tok in text, f"{label} token {tok!r}")

def hashes(p):
    h1, hf = hashlib.sha256(), hashlib.sha256()
    with open(p, "rb") as f:
        first = f.read(1048576); h1.update(first); hf.update(first)
        for c in iter(lambda: f.read(1 << 20), b""): hf.update(c)
    return h1.hexdigest(), hf.hexdigest()

def scope_count(base, exts):
    files = [p for p in base.rglob("*") if p.is_file() and ".git" not in p.parts]
    fstab = sum(1 for p in files if "fstab" in p.name.lower())
    scope = [p for p in files if (p.suffix.lower() in exts or "fstab" in p.name.lower())
             and p.stat().st_size <= 2097152]
    nl = nb = 0
    for p in scope:
        for line in p.read_text(errors="ignore").splitlines():
            low = line.lower()
            if "logfs" in low:
                nl += 1
                if "by-name" in low or "by_name" in low: nb += 1
    return len(files), fstab, len(scope), nl, nb

def quoted(path, checks):
    ls = path.read_text(errors="ignore").splitlines()
    for ln, needle in checks:
        chk(ln <= len(ls) and needle in ls[ln - 1], f"{path.name}:{ln} contains {needle!r}")

def run_checks():
    check_audit_text(AUDIT.read_text(errors="ignore"), "audit")
    for name, (size, s1, sf, tot, tc) in EXPECT_DL.items():
        p = DL / name
        chk(p.exists() and p.stat().st_size == size, f"DL {name} size={size}")
        a, b = hashes(p)
        chk(a == s1 and b == sf, f"DL {name} sha256_1mib+full match")
        counts = {t: 0 for t in TOKENS}; total = 0
        for m in STRRE.finditer(p.read_bytes()):
            total += 1; low = m.group().lower()
            for t in TOKENS:
                if t.encode() in low: counts[t] += 1
        chk(total == tot and counts == tc, f"DL {name} strings total={total} tokens={counts} == exp {tot} {tc}")
    with tarfile.open(DL / "twrp-3.7.1_12-0-gta4l.img.tar") as tf:
        mem = tf.getmembers()[0]; src = tf.extractfile(mem); h = hashlib.sha256()
        for c in iter(lambda: src.read(1 << 20), b""): h.update(c)
    chk(mem.name == "recovery.img" and mem.size == 100663296
        and h.hexdigest() == EXPECT_DL["recovery.img"][2], "twrp tar inner == loose recovery.img hash")
    chk(AP_ZIP.exists() and AP_ZIP.stat().st_size == 5853721210, "AP zip size=5853721210")
    size = 0; h1, hf = hashlib.sha256(), hashlib.sha256(); got = None
    with zipfile.ZipFile(AP_ZIP) as z:
        infos = z.infolist()
        chk(len(infos) == 2 and infos[0].file_size == 7367731322, "AP zip central dir")
        with z.open(infos[0]) as raw, tarfile.open(fileobj=raw, mode="r|") as tf:
            for mem in tf:
                if mem.name == "recovery.img.lz4":
                    got = mem.size; src = tf.extractfile(mem)
                    for c in iter(lambda: src.read(1 << 20), b""):
                        if size < 1048576: h1.update(c[:1048576 - size])
                        size += len(c); hf.update(c)
                    break
    chk(got == 31707720 and size == 31707720, "AP tar recovery.img.lz4 size=31707720")
    chk(h1.hexdigest() == "31af1ee3edc43b50d6738815c98987a9291a7b692cc2922392daf8423daf9cda"
        and hf.hexdigest() == "05b47e39ce4cb30fe8dda81e72a28870623f9af881abe05e00e2871976e7bae5",
        "AP recovery member sha256_1mib+full match")
    hk = scope_count(pathlib.Path("/home/signalss/a71/hakios"), EXTS2)
    print("hakios", hk)
    chk(hk == (1816, 0, 171, 8, 0), f"hakios scope {hk} == (1816,0,171,8,0)")
    ux = scope_count(pathlib.Path("/home/signalss/a71/UniXNU"), EXTS2)
    print("unixnu", ux)
    chk(ux == (14187, 0, 1980, 98, 6), f"unixnu scope {ux} == (14187,0,1980,98,6)")
    a71 = scope_count(BASELINE.parent.parent, EXTS_A71)
    print("a71subtree", a71)
    chk(a71[2] == 54 and a71[3] == 20, f"a71 subtree scope_files={a71[2]} logfs={a71[3]} == 54/20")
    quoted(BASELINE, [(266, "Measured from the device GPT pull"), (275, "82726912"),
                      (275, "recovery"), (116, 'SpecialLogPartition = "LOGFS:"'),
                      (285, "no physical"), (285, "logfs")])
    quoted(VERIFYPY, [(1191, "logfs partition on the A71"), (1196, "logfs read-only, pulls via dd")])
    quoted(pathlib.Path("/home/signalss/a71/UniXNU/docs/devices/odin-3364789753.md"),
           [(1, "Xiaomi Mi MIX 4"), (270, "/dev/block/by-name/logfs")])
    quoted(ROOT / "PIT-AUDIT.md", [(53, "RECOVERY"), (53, "UNKNOWN")])
    quoted(ROOT / "STOCKBOOT-AUDIT.md", [(64, "nothing ties them")])
    quoted(ROOT / "LOGFS1-AUDIT.md", [(152, "M1"), (157, "M6")])
    chk(not (ROOT / "tmp/phase-logfs2/seed-LOGFS2-AUDIT.md").exists(), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = ROOT / "tmp/phase-logfs2"; tmp.mkdir(parents=True, exist_ok=True)
        seed = tmp / "seed-LOGFS2-AUDIT.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace(
            "AP_RECOVERY_DECOMPRESSED_LZ4T=82726912", "AP_RECOVERY_DECOMPRESSED_LZ4T=82726913"))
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
