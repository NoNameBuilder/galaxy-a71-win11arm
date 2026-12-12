#!/usr/bin/env python3
"""LOGFS4 harness: stdlib only. Live fstype-census/PIT/ramdisk/bin-sniff recount vs LOGFS4-AUDIT.md tokens.
--seed flips LOGFS_DEVICE sdd16->sdd17 in a tmp copy -> FAIL rc1 (self-cleaned)."""
import collections, hashlib, pathlib, re, struct, sys, zlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "LOGFS4-AUDIT.md"
PIT = ROOT / "tmp/phase-flash-pit.txt"
BASELINE = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/docs/hardware-baseline.md")
HOUJI = pathlib.Path("/home/signalss/a71/UniXNU/docs/devices/houji-hannana-26.md")
DPULL = pathlib.Path("/home/signalss/a71/tmp/work/device-pull")
EXTS2 = {".md", ".txt", ".conf", ".cfg", ".rc", ".toml", ".ini", ".sh", ".te", ".fstab"}
EXTS_A71 = {".md", ".py", ".c", ".h", ".toml", ".cfg", ".txt", ".sh"}
FSTRE = re.compile(r"(vfat|fat12|fat16|fat32|ext4|ext2|f2fs|mkfs)", re.I)
A71RE = re.compile(r"\ba71\b|\ba715\b|a715f|samsung galaxy a71|sm-a715", re.I)
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=LOGFS4-PROTOCOL-READY",
                "LOGFS_DEVICE=/dev/block/sdd16 LOGFS_LUN=3 LOGFS_INDEX=16 LOGFS_SIZE=8388608 LOGFS_PIT_ENTRY=59 LOGFS_PIT_CNTBLK=2048 LOGFS_BLOCK=4096 RECOVERY_PARTITION_SIZE=82726912",
                "LOGFS_FSTYPE=UNKNOWN-FSTYPE PROTOCOL_STEPS=9",
                "HAKIOS files=1816 scope=171 logfs_lines=8 sdd16_lines=0 logfs_fstype_lines=0 mkfs_lines=0",
                "UNIXNU files=14187 scope=1980 logfs_lines=98 sdd16_lines=0 logfs_fstype_lines=24 mkfs_lines=6 mkfs_logfs_lines=3 a71_fstype_lines=0",
                "A71SUB scope=54 logfs_lines=20 sdd16_lines=0 logfs_fstype_lines=0 mkfs_lines=0",
                "RECOVERY1_CPIO_FILES=650 RECOVERY1_FSTAB_LINES=38 RECOVERY1_FSTAB_LOGFS_LINES=0 RECOVERY1_FSTAB_SDD16_LINES=0",
                "PIT_LOGFS_LINES=2 PIT_FSTYPE_FIELD=ABSENT",
                "HOUJI_FAT12_LINES=9 HOUJI_FSTYPE_TRANSFERABLE=NO",
                "BIN48_SIZE=8388608 BIN48_SHA256=7c2e20aa4de588376570e7edcffa5412aedd707f2d0460b0919bbd216749477b BIN48_FAT_STRINGS=0 BIN48_EXT_MAGIC_COUNT=0 BIN48_SIG510=3136 BIN48_NONZERO4K=63 BIN48_STRINGS8=3878 BIN48_CLASS=RAW-LOG-TEXT-CURRENT-CONTENT",
                "DD_IF=/dev/block/sdd16 DD_OF=/sdcard/logfs-sdd16.bin DD_BS=4096 DD_COUNT=2048",
                "TWRP_INSTALLED=UNKNOWN RECOVERY_KEYS=UNKNOWN-KEYS FBE_EVIDENCE=ABSENT BYNAME_SDD_GPT=UNVERIFIED"):
        chk(tok in text, f"{label} token {tok!r}")

def census(base, exts, track_a71=False):
    files = [p for p in base.rglob("*") if p.is_file() and ".git" not in p.parts]
    sc = [p for p in files if (p.suffix.lower() in exts or "fstab" in p.name.lower()) and p.stat().st_size <= 2097152]
    c = collections.Counter()
    for p in sc:
        for line in p.read_text(errors="ignore").splitlines():
            low = line.lower()
            if "logfs" in low:
                c["logfs"] += 1
                if FSTRE.search(line):
                    c["logfs_fstype"] += 1
                    if track_a71 and A71RE.search(line): c["a71_fstype"] += 1
                if "mkfs" in low: c["mkfs_logfs"] += 1
            if "sdd16" in low: c["sdd16"] += 1
            if "mkfs" in low: c["mkfs_any"] += 1
    return len(files), len(sc), c

def run_checks():
    check_audit_text(AUDIT.read_text(errors="ignore"), "audit")
    hk_n, hk_s, hk = census(pathlib.Path("/home/signalss/a71/hakios"), EXTS2); print("hakios", hk_n, hk_s, dict(hk))
    chk((hk_n, hk_s, hk["logfs"], hk["sdd16"], hk["logfs_fstype"], hk["mkfs_any"]) == (1816, 171, 8, 0, 0, 0), "hakios fstype census")
    ux_n, ux_s, ux = census(pathlib.Path("/home/signalss/a71/UniXNU"), EXTS2, track_a71=True); print("unixnu", ux_n, ux_s, dict(ux))
    chk((ux_n, ux_s, ux["logfs"], ux["sdd16"], ux["logfs_fstype"], ux["mkfs_any"], ux["mkfs_logfs"], ux["a71_fstype"]) == (14187, 1980, 98, 0, 24, 6, 3, 0), "unixnu fstype census a71=0")
    a_n, a_s, a71 = census(BASELINE.parent.parent, EXTS_A71); print("a71sub", a_n, a_s, dict(a71))
    chk((a_s, a71["logfs"], a71["sdd16"], a71["logfs_fstype"], a71["mkfs_any"]) == (54, 20, 0, 0, 0), "a71sub fstype census")
    # houji FAT12 (non-transferable evidence)
    hl = HOUJI.read_text(errors="ignore").splitlines()
    chk(sum("fat12" in l.lower() for l in hl) == 9, "houji fat12_lines=9")
    chk("FAT12" in hl[570] and "sda13" in hl[570], "houji:571 FAT12 sda13 (not a71 sdd16)")
    bl = BASELINE.read_text(errors="ignore").splitlines()
    chk('SpecialLogPartition = "LOGFS:"' in bl[115] and "/dev/block/sdd5" in bl[301], "baseline :116 LOGFS: :302 sdd5")
    chk(not any("sdd16" in l.lower() for l in bl) and not any("mkfs" in l.lower() or "vfat" in l.lower() for l in bl), "baseline sdd16=0 mkfs=0 vfat=0")
    # PIT logfs lines, no fstype field
    pl = PIT.read_text(errors="ignore").splitlines()
    chk(sum("logfs" in l.lower() for l in pl) == 2 and "Partition Name: LOGFS" in pl[924] and "logfs_ufs_8mb.bin" in pl[925], "PIT logfs lines=2 (#925-926)")
    # recovery(1).img ramdisk fstab recount
    data = pathlib.Path("/home/signalss/Downloads/recovery(1).img").read_bytes()
    ks, _, rs, _ = struct.unpack_from("<IIII", data, 8); page = struct.unpack_from("<I", data, 36)[0]
    ram_off = 4096 + ((ks + page - 1) // page) * page
    dz = zlib.decompressobj(31); out = dz.decompress(data[ram_off:ram_off + rs + page])
    files, pos = [], 0
    while pos + 110 <= len(out) and out[pos:pos + 6] == b"070701":
        fh = lambda a: int(out[pos + a:pos + a + 8] or b"0", 16)
        nsz, fsz = fh(94), fh(54); name = out[pos + 110:pos + 110 + nsz - 1].decode(errors="ignore")
        ds = (pos + 110 + nsz + 3) & ~3; files.append((name, out[ds:ds + fsz])); pos = (ds + fsz + 3) & ~3
        if name == "TRAILER!!!": break
    fstab = dict(files)["system/etc/recovery.fstab"].decode(errors="ignore").splitlines()
    chk(len(files) == 650 and len(fstab) == 38 and sum("logfs" in l.lower() for l in fstab) == 0 and sum("sdd16" in l.lower() for l in fstab) == 0, "recovery1 cpio=650 fstab=38 logfs=0 sdd16=0")
    # logfs48/50 sniff: current content raw text, not FAT/ext
    hs = []
    for name in ("logfs48.bin", "logfs50.bin"):
        d = (DPULL / name).read_bytes(); hs.append(hashlib.sha256(d).hexdigest())
        chk(len(d) == 8388608, f"{name} size=8388608")
    d = (DPULL / "logfs48.bin").read_bytes()
    chk(hs[0] == hs[1] and hs[0] == "7c2e20aa4de588376570e7edcffa5412aedd707f2d0460b0919bbd216749477b", "logfs48==50 sha256")
    chk(d.count(b"FAT12") + d.count(b"FAT16") + d.count(b"FAT32") == 0 and d.count(bytes([0x53, 0xEF])) == 0 and d[510:512].hex() == "3136", "bin48 FAT/ext magic absent sig510=3136")
    chk(sum(1 for i in range(2048) if any(d[i * 4096:(i + 1) * 4096])) == 63, "bin48 nonzero4k=63")
    chk(len(re.findall(rb"[\x20-\x7e]{8,}", d)) == 3878, "bin48 strings>=8=3878")
    chk(2048 * 4096 == 8388608, "dd 2048x4096=8388608")
    chk(not (ROOT / "tmp/phase-logfs4/seed-LOGFS4-AUDIT.md").exists(), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = ROOT / "tmp/phase-logfs4"; tmp.mkdir(parents=True, exist_ok=True)
        seed = tmp / "seed-LOGFS4-AUDIT.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace("LOGFS_DEVICE=/dev/block/sdd16", "LOGFS_DEVICE=/dev/block/sdd17"))
        before = len(fails); check_audit_text(seed.read_text(errors="ignore"), "seed"); seed.unlink(missing_ok=True)
        print("SEED-RESULT", "FAIL rc1 as required" if len(fails) > before else "UNEXPECTED PASS")
        return 1 if len(fails) > before else 0
    run_checks(); print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
