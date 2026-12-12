#!/usr/bin/env python3
"""RECFSFSTAB1 harness: live re-extract recovery.fstab only, stdlib, <=45s."""
import hashlib, struct, sys, zlib, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = "/home/signalss/Downloads/recovery(1).img"
AUDIT = os.path.join(ROOT, "RECFSFSTAB1-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp/phase-recfsfstab1")
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864

def align(x, a): return (x + a - 1) & ~(a - 1)

def live():
    h = hashlib.sha256(); size = 0
    with open(IMG, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c); size += len(c)
    assert size == EXP_SIZE, f"size {size}!={EXP_SIZE}"
    assert h.hexdigest() == EXP_SHA, f"sha {h.hexdigest()}!={EXP_SHA}"
    with open(IMG, "rb") as f:
        hdr = f.read(1660)
        assert hdr[:8] == b"ANDROID!", hdr[:8]
        v = struct.unpack_from("<IIIIIIIIII", hdr, 8)
        kernel_size, ramdisk_size, second_size, page, version = v[0], v[2], v[4], v[7], v[8]
        assert (kernel_size, ramdisk_size, second_size, page, version) == (15187860, 15535626, 0, 4096, 2), v
        off = 4096 + align(kernel_size, page)
        assert off == 15192064, off
        f.seek(off); comp = f.read(ramdisk_size)
    assert comp[:3] == b"\x1f\x8b\x08", comp[:16].hex()
    d = zlib.decompressobj(31); data = d.decompress(comp) + d.flush()
    assert len(data) == 35787264 and d.eof, (len(data), d.eof)
    pos = idx = 0; files = 0; fstab = None; fstab_idx = None; siblings = []
    while pos + 110 <= len(data):
        c = data[pos:pos+110]
        assert c[:6] == b"070701", c[:6]
        ns = int(c[94:102].decode(), 16); fs = int(c[54:62].decode(), 16)
        name = data[pos+110:pos+110+ns-1].decode()
        if name == "TRAILER!!!": break
        st = align(pos + 110 + ns, 4); en = st + fs
        files += 1
        low = name.lower()
        if "fstab" in low: siblings.append(name)
        if name == "system/etc/recovery.fstab":
            fstab = data[st:en]; fstab_idx = idx
        pos = align(en, 4); idx += 1
    assert files == 649, files
    assert fstab is not None and fstab_idx == 456 and len(fstab) == 3745, (fstab_idx, len(fstab) if fstab else None)
    assert siblings == ["system/etc/recovery.fstab"], siblings
    # no twrp.fstab / fstab.* siblings (basename twrp.fstab or starts fstab.)
    assert not [s for s in siblings if s.rsplit("/",1)[-1].startswith("fstab.") or s.rsplit("/",1)[-1]=="twrp.fstab"]
    text = fstab.decode()
    lines = text.splitlines()
    assert len(lines) == 38, len(lines)
    active = [(i+1, l) for i, l in enumerate(lines) if l.strip() and not l.strip().startswith("#")]
    comments = [l for l in lines if l.strip().startswith("#")]
    blanks = [l for l in lines if not l.strip()]
    assert len(active) == 22 and len(comments) == 12 and len(blanks) == 4, (len(active), len(comments), len(blanks))
    for ln, l in active:
        p = l.split()
        assert len(p) >= 3, (ln, p)
    low = fstab.lower()
    def occ(tok): return low.count(tok.encode())
    def lncount(tok): return sum(1 for l in lines if tok.lower() in l.lower())
    counts = {t: (occ(t), lncount(t)) for t in
              ["logfs", "sdd", "sdd16", "by-name", "mmcblk", "sda",
               "/dev/block/bootdevice/by-name/", "/dev/block/platform/soc/1d84000.ufshc/by-name/",
               "/dev/block/by-name/"]}
    assert counts["logfs"] == (0, 0), counts
    assert counts["sdd"] == (0, 0) and counts["sdd16"] == (0, 0), counts
    assert counts["by-name"] == (13, 13), counts
    assert counts["/dev/block/bootdevice/by-name/"] == (11, 11), counts
    assert counts["/dev/block/platform/soc/1d84000.ufshc/by-name/"] == (2, 2), counts
    assert counts["/dev/block/by-name/"] == (0, 0), counts
    assert counts["mmcblk"] == (0, 0) and counts["sda"] == (0, 0), counts
    # device-path classes over active lines (col1)
    cls = {"byname": 0, "logical": 0, "devices": 0, "zram": 0, "other": 0}
    for _, l in active:
        src = l.split()[0]
        if "by-name" in src: cls["byname"] += 1
        elif src.startswith("/devices/"): cls["devices"] += 1
        elif src == "/dev/block/zram0": cls["zram"] += 1
        elif src.startswith("/dev/"): cls["other"] += 1
        else: cls["logical"] += 1
    assert cls == {"byname": 13, "logical": 6, "devices": 2, "zram": 1, "other": 0}, cls
    return text, active, counts, cls

TOKENS = [
    "VERDICT=RECFSFSTAB-LINES-NAMED",
    "RECFSFSTAB_IMG_SIZE=67108864",
    "RECFSFSTAB_IMG_SHA256=7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9",
    "RECFSFSTAB_IMG_SHA_VS_RECFS1=MATCH",
    "RECFSFSTAB_HDR_VERSION=2 RECFSFSTAB_PAGE=4096 RECFSFSTAB_RAMDISK_OFF=15192064 RECFSFSTAB_RAMDISK_SIZE=15535626 RECFSFSTAB_RAMDISK_DECOMPRESSED=35787264 RECFSFSTAB_CPIO_FILES=649",
    "RECFSFSTAB_PATH=system/etc/recovery.fstab RECFSFSTAB_INDEX=456 RECFSFSTAB_SIZE=3745",
    "RECFSFSTAB_LINES_TOTAL=38 RECFSFSTAB_LINES_ACTIVE=22 RECFSFSTAB_LINES_COMMENT=12 RECFSFSTAB_LINES_BLANK=4",
    "RECFSFSTAB_SIBLINGS_ANY_FSTAB=1 RECFSFSTAB_SIBLINGS_TWRP_FSTAB=0 RECFSFSTAB_SIBLINGS_FSTAB_STAR=0",
    "RECFSFSTAB_TOKENS_LOGFS_OCC=0 RECFSFSTAB_TOKENS_LOGFS_LINES=0 RECFSFSTAB_TOKENS_SDD_OCC=0 RECFSFSTAB_TOKENS_SDD_LINES=0 RECFSFSTAB_TOKENS_SDD16_OCC=0 RECFSFSTAB_TOKENS_BYNAME_OCC=13 RECFSFSTAB_TOKENS_BYNAME_LINES=13",
    "RECFSFSTAB_TOKENS_BOOTDEVICE_BYNAME=11 RECFSFSTAB_TOKENS_UFSHC_BYNAME=2 RECFSFSTAB_TOKENS_PLAIN_BYNAME=0 RECFSFSTAB_TOKENS_MMCBLK_OCC=0 RECFSFSTAB_TOKENS_SDA_OCC=0",
    "RECFSFSTAB_CLASSES_BYNAME=13 RECFSFSTAB_CLASSES_LOGICAL=6 RECFSFSTAB_CLASSES_DEVICES=2 RECFSFSTAB_CLASSES_ZRAM=1 RECFSFSTAB_CLASSES_OTHER=0",
]

def check_audit(path):
    txt = open(path).read()
    for t in TOKENS:
        assert t in txt, f"token missing: {t}"
    return txt

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        txt = open(AUDIT).read().replace("RECFSFSTAB_LINES_ACTIVE=22", "RECFSFSTAB_LINES_ACTIVE=23", 1)
        open(seed, "w").write(txt)
        try:
            check_audit(seed)
            print("SEED-FAIL: expected rc1, got pass"); return 1
        except AssertionError as e:
            print(f"SEED-OK expected FAIL rc1: {e}")
            # production untouched
            assert "RECFSFSTAB_LINES_ACTIVE=22" in open(AUDIT).read()
            print("SEED production audit untouched")
            return 1
        finally:
            if os.path.exists(seed): os.remove(seed)
    text, active, counts, cls = live()
    check_audit(AUDIT)
    # verbatim active lines present in audit
    audit = open(AUDIT).read()
    for ln, l in active:
        assert l in audit, f"verbatim line {ln} missing in audit"
    print("PASS RECFSFSTAB1 live size/sha MATCH header=gzip/cpio649 fstab3745/38 active22 comment12 blank4 logfs0 sdd0 by-name13 classes", cls)
    return 0

if __name__ == "__main__":
    sys.exit(main())
