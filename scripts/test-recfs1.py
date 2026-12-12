#!/usr/bin/env python3
"""RECFS1 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Live re-parse of recovery(1).img vs RECFS1-AUDIT.md tokens.
--seed flips RECFS_IMG_SIZE in a tmp/phase-recfs1/ copy -> FAIL rc1 (self-cleaned)."""
import collections, hashlib, pathlib, re, struct, sys, zlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RECFS1-AUDIT.md"
IMG = pathlib.Path("/home/signalss/Downloads/recovery(1).img")
SHA_FULL = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
SHA_1MIB = "4f4927d12d04c32aeedd571beaf939faa147df08cfe812accb5e3e4a146c7bac"
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=RECFS-RAMDISK-NAMED",
                "RECFS_IMG_SIZE=67108864",
                "RECFS_IMG_SHA256_FULL=" + SHA_FULL,
                "RECFS_SHA_VS_LOGFS2=MATCH",
                "RECFS_HDR_VERSION=2 RECFS_HDR_SIZE=1660 RECFS_PAGE_SIZE=4096",
                "RECFS_KERNEL_SIZE=15187860 RECFS_RAMDISK_SIZE=15535626 RECFS_SECOND_SIZE=0",
                "RECFS_RAMDISK_OFF=15192064 RECFS_RAMDISK_END_EXCL=30727690 RECFS_RAMDISK_MAGIC_HEX16=1f8b0800000000000003c4bd7b97ddb6",
                "RECFS_RAMDISK_DECOMPRESSED=35787264 RECFS_CPIO_ENTRIES_INCL_TRAILER=650 RECFS_CPIO_FILES=649",
                "RECFS_TOP_COUNTS=(root)=53,linkerconfig=1,odm=10,odm_dlkm=1,res=109,system=474,vendor_dlkm=1",
                "RECFS_MARK_TWRP=N RECFS_MARK_FSTAB_STAR=N RECFS_MARK_FSTAB_ANY=Y",
                "RECFS_MARK_INIT_RC=Y RECFS_MARK_UEVENTD=Y RECFS_MARK_SBIN_ADBD=N RECFS_ADBD_ANY=Y",
                "RECFS_FSTAB=system/etc/recovery.fstab RECFS_FSTAB_LINES=38 RECFS_FSTAB_LOGFS=NO-LOGFS-LINE",
                "RECFS_STRINGS8_WHOLEIMG_TOTAL=48941 RECFS_STRINGS8_TWRP=0 RECFS_STRINGS8_A71=41",
                "RECFS_TWRP_NAMES=0 RECFS_TWRP_LITERAL4_RAMDISK=2",
                "TWRP_INSTALLED=UNKNOWN RECOVERY_KEYS=UNKNOWN-KEYS FBE_EVIDENCE=ABSENT"):
        chk(tok in text, f"{label} token {tok!r}")

def run_checks():
    check_audit_text(AUDIT.read_text(errors="ignore"), "audit")
    data = IMG.read_bytes()
    chk(len(data) == 67108864, f"img size={len(data)} == 67108864 (LOGFS2)")
    chk(hashlib.sha256(data).hexdigest() == SHA_FULL, "img sha256_full == LOGFS2 token")
    chk(hashlib.sha256(data[:1048576]).hexdigest() == SHA_1MIB, "img sha256_1mib == LOGFS2 token")
    chk(data[:8] == b"ANDROID!", "boot magic ANDROID!")
    ks, ka, rs, ra, ss, sa, ta, page, hver, osv = struct.unpack_from("<IIIIIIIIII", data, 8)
    chk((ks, rs, ss, page, hver) == (15187860, 15535626, 0, 4096, 2),
        f"header k={ks} r={rs} s={ss} page={page} ver={hver}")
    chk((ka, ra) == (0x8000, 0x1000000), f"addrs k={ka:#x} r={ra:#x}")
    rd_sz, rd_off, hsz = struct.unpack_from("<IQI", data, 1632)
    dtb_sz, dtb_addr = struct.unpack_from("<IQ", data, 1648)
    chk(hsz == 1660 and rd_sz == 2347008 and rd_off == 30728192 and dtb_sz == 336278,
        f"v2 hdr_size={hsz} dtbo={rd_sz}@{rd_off} dtb={dtb_sz}")
    hdr_pad = ((hsz + page - 1) // page) * page
    koff = hdr_pad
    roff = koff + ((ks + page - 1) // page) * page
    chk(koff == 4096 and roff == 15192064 and roff + rs == 30727690,
        f"offsets kernel={koff} ramdisk={roff} end_excl={roff+rs}")
    magic16 = data[roff:roff+16]
    chk(magic16.hex() == "1f8b0800000000000003c4bd7b97ddb6" and magic16[:3] == b"\x1f\x8b\x08",
        f"ramdisk magic16={magic16.hex()} gzip")
    # LOGFS2 strings method: ASCII strings >=8, case-insens. substring counts
    tot = tw = a71 = 0
    for m in re.finditer(rb"[\x20-\x7e]{8,}", data):
        tot += 1; low = m.group().lower()
        if b"twrp" in low: tw += 1
        if b"a71" in low: a71 += 1
    chk((tot, tw, a71) == (48941, 0, 41), f"wholeimg strings8 total={tot} twrp={tw} a71={a71}")
    chk(data.lower().count(b"twrp") == 0, "wholeimg raw lower twrp bytes=0")
    # ramdisk segment only: gzip (zlib wbits=31) + newc cpio walk
    dz = zlib.decompressobj(31)
    out = dz.decompress(data[roff:roff+rs]); out += dz.flush()
    chk(len(out) == 35787264 and dz.eof and out[:6] == b"070701",
        f"gzip out={len(out)} eof={dz.eof} cpio={out[:6]!r}")
    files, pos = [], 0
    while pos + 110 <= len(out) and out[pos:pos+6] == b"070701":
        fh = lambda a, pos=pos: int(out[pos+a:pos+a+8] or b"0", 16)
        nsz, fsz = fh(94), fh(54)
        nm = out[pos+110:pos+110+nsz-1].decode(errors="ignore") if nsz >= 1 else ""
        ds = (pos + 110 + nsz + 3) & ~3
        files.append((nm, out[ds:ds+fsz])); pos = (ds + fsz + 3) & ~3
        if nm == "TRAILER!!!": break
    chk(len(files) == 650, f"cpio entries incl trailer={len(files)} == 650")
    real = [(n[2:] if n.startswith("./") else n, c) for n, c in files if n != "TRAILER!!!"]
    names = [n for n, _ in real]
    chk(len(real) == 649, f"cpio files excl trailer={len(real)} == 649")
    top = collections.Counter((n.split("/", 1)[0] if "/" in n else "(root)") for n in names)
    exp_top = {"(root)": 53, "linkerconfig": 1, "odm": 10, "odm_dlkm": 1,
               "res": 109, "system": 474, "vendor_dlkm": 1}
    chk(dict(top) == exp_top and sum(top.values()) == 649, f"top counts {dict(sorted(top.items()))}")
    top300 = collections.Counter((n.split("/", 1)[0] if "/" in n else "(root)") for n in names[:300])
    chk(dict(top300) == {"(root)": 42, "linkerconfig": 1, "odm": 10, "odm_dlkm": 1, "res": 109, "system": 137},
        f"first300 top {dict(sorted(top300.items()))}")
    base = lambda n: n.rsplit("/", 1)[-1].lower()
    twrp_names = [n for n in names if "twrp" in n.lower()]
    fstab_star = [n for n in names if base(n).startswith("fstab")]
    fstab_any = [n for n in names if "fstab" in base(n)]
    init_rc = [n for n in names if base(n).startswith("init") and base(n).endswith(".rc")]
    uev = [n for n in names if base(n).startswith("ueventd")]
    chk(twrp_names == [], "marker twrp* names=0 (N)")
    chk(fstab_star == [] and fstab_any == ["system/etc/recovery.fstab"],
        f"marker fstab* glob=0 any={fstab_any}")
    chk(init_rc == ["init.recovery.qcom.rc", "system/etc/init/hw/init.rc"], f"marker init*.rc={init_rc} (Y)")
    chk(uev == ["system/bin/ueventd", "system/etc/ueventd.rc"], f"marker ueventd*={uev} (Y)")
    chk("sbin/adbd" not in names and [n for n in names if base(n) == "adbd"] == ["system/bin/adbd"],
        "marker sbin/adbd exact=N, adbd_any=system/bin/adbd (Y)")
    chk(names.index("init.recovery.qcom.rc") == 16 and names.index("system/bin/adbd") == 166
        and names.index("system/etc/recovery.fstab") == 456,
        "marker indices in cpio order: init.rc=16 adbd=166 fstab=456")
    fmap = dict(real)
    fl = fmap["system/etc/recovery.fstab"].decode(errors="ignore").splitlines()
    chk(len(fmap["system/etc/recovery.fstab"]) == 3745 and len(fl) == 38
        and sum("logfs" in l.lower() for l in fl) == 0
        and sum("/dev/block/by-name/logfs" in l for l in fl) == 0
        and sum("by-name" in l for l in fl) == 13,
        "fstab 3745B/38 lines logfs=0 byname-logfs=0 byname=13")
    chk(not any(b"logfs" in c.lower() for _, c in real), "all-ramdisk-files logfs content files=0")
    # TWRP literal census: names + strings>=8 = 0; raw bytes in decompressed = 2 sub-threshold hits
    lit_files = sorted(n for n, c in real if b"twrp" in c.lower())
    chk(twrp_names == [] and out.lower().count(b"twrp") == 2
        and lit_files == ["system/bin/linker64", "system/lib64/libc.so"],
        f"twrp names=0 decompressed raw TWRP literals=2 files={lit_files}")
    chk(sum(1 for m in re.finditer(rb"[\x20-\x7e]{8,}", out) if b"twrp" in m.group().lower()) == 0,
        "decompressed strings8 twrp=0 (literals are 4-char, below >=8 method)")
    chk(b"Copyright (C) 2024 The LineageOS Project" in fmap["system/etc/recovery.fstab"],
        "fstab LineageOS header present")
    chk(not (ROOT / "tmp/phase-recfs1/seed-RECFS1-AUDIT.md").exists(), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = ROOT / "tmp/phase-recfs1"; tmp.mkdir(parents=True, exist_ok=True)
        seed = tmp / "seed-RECFS1-AUDIT.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace(
            "RECFS_IMG_SIZE=67108864", "RECFS_IMG_SIZE=67108865"))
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
