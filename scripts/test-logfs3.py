#!/usr/bin/env python3
"""LOGFS3 harness: stdlib only. Live PIT/GPT/bootlog/tree/ramdisk recount vs LOGFS3-AUDIT.md tokens.
--seed flips LOGFS_DEVICE sdd16->sdd17 in a tmp copy -> FAIL rc1 (self-cleaned)."""
import hashlib, pathlib, re, struct, sys, zlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "LOGFS3-AUDIT.md"
PIT = ROOT / "tmp/phase-flash-pit.txt"
BASELINE = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/docs/hardware-baseline.md")
DPULL = pathlib.Path("/home/signalss/a71/tmp/work/device-pull")
EXTS2 = {".md", ".txt", ".conf", ".cfg", ".rc", ".toml", ".ini", ".sh", ".te", ".fstab"}
EXTS_A71 = {".md", ".py", ".c", ".h", ".toml", ".cfg", ".txt", ".sh"}
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=LOGFS3-LUN-NAMED",
                "LOGFS_DEVICE=/dev/block/sdd16 LOGFS_LUN=3 LOGFS_INDEX=16 LOGFS_SIZE=8388608",
                "LOGFS_PIT_ENTRY=59 LOGFS_PIT_ID=52 LOGFS_PIT_OFFBLK=3817 LOGFS_PIT_CNTBLK=2048",
                "PIT_SIZE=23324 PIT_SHA256=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8",
                "PIT_ENTRIES=74 PIT_LUN_GROUPS=0:36,1:4,2:4,3:30 PIT_CORE_COUNTS=32,2,2,28",
                "GPT_SDA_ENTRIES=36 GPT_SDA_POPULATED=32 GPT_SDA_LOGFS=NOT-IN-TABLE",
                "TABLES_SEARCHED=9 GPT_BIN_FILES=8 PIT_FILES=1",
                "RECOVERY_PARTITION_SIZE=82726912 RECOVERY_GPT_IDX=22",
                "HAKIOS files=1816 fstab_named=0 ueventd_named=0 rc_named=0 scope=171 logfs_lines=8 byname_logfs_lines=0",
                "UNIXNU files=14187 fstab_named=0 ueventd_named=0 rc_named=0 scope=1980 logfs_lines=98 byname_logfs_lines=6",
                "A71SUBTREE scope_files=54 logfs_lines=20",
                "RECOVERY1_RAMDISK_DECOMPRESSED=35787264 RECOVERY1_CPIO_FILES=650",
                "RECOVERY1_FSTAB_BYNAME_LINES=13 RECOVERY1_FSTAB_BOOTDEVICE_LINES=11 RECOVERY1_FSTAB_LOGFS_LINES=0",
                "BOOTLOG_COUNTS=sda32,sdb2,sdc2,sdd28",
                "LOGFS_PULL_BIN_SIZE=8388608 LOGFS_PULL_SHA256_16=7c2e20aa4de58837 LOGFS48_EQ_LOGFS50=YES"):
        chk(tok in text, f"{label} token {tok!r}")

def pit_entries():
    lines = PIT.read_text(errors="ignore").splitlines()
    ents, cur = [], None
    for ln, l in enumerate(lines, 1):
        m = re.match(r"--- Entry #(\d+) ---", l)
        if m:
            cur = {"entry": int(m.group(1)), "line": ln}; ents.append(cur); continue
        if cur is None: continue
        for k in ("Identifier", "File Offset (Obsolete)", "Partition Block Size/Offset",
                  "Partition Block Count", "Partition Name", "Flash Filename"):
            if l.startswith(k + ":"):
                cur[k] = l.split(":", 1)[1].strip()
    return lines, ents

def gpt_rows(data, start, num=36, esz=128):
    out = []
    for i in range(num):
        e = data[start + i * esz:start + (i + 1) * esz]
        if len(e) < esz or e[:16] == b"\x00" * 16: continue
        f, la = struct.unpack_from("<QQ", e, 32)
        nm = e[56:128].decode("utf-16le", errors="ignore").split("\x00")[0]
        out.append((i + 1, nm, (la - f + 1) * 4096))
    return out

def scope_count(base, exts):
    files = []
    for p in base.rglob("*"):
        if p.is_file() and ".git" not in p.parts: files.append(p)
    named = lambda sub: sum(1 for p in files if sub in p.name.lower())
    rc = sum(1 for p in files if p.name.lower().endswith(".rc"))
    scope = [p for p in files if (p.suffix.lower() in exts or "fstab" in p.name.lower())
             and p.stat().st_size <= 2097152]
    nl = nb = 0
    for p in scope:
        for line in p.read_text(errors="ignore").splitlines():
            low = line.lower()
            if "logfs" in low:
                nl += 1
                if "by-name" in low or "by_name" in low: nb += 1
    return (len(files), named("fstab"), named("ueventd"), rc, len(scope), nl, nb)

def quoted(path, checks):
    ls = path.read_text(errors="ignore").splitlines()
    for ln, needle in checks:
        chk(ln <= len(ls) and needle in ls[ln - 1], f"{path.name}:{ln} contains {needle!r}")

def run_checks():
    check_audit_text(AUDIT.read_text(errors="ignore"), "audit")
    # PIT live parse
    chk(PIT.exists() and PIT.stat().st_size == 23324, "PIT size=23324")
    chk(hashlib.sha256(PIT.read_bytes()).hexdigest() ==
        "c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8", "PIT sha256")
    lines, ents = pit_entries()
    chk(len(ents) == 74, f"PIT entries={len(ents)} == 74")
    chk("Logic unit count: 4" in lines and "Entry Count: 74" in lines, "PIT header lines")
    logfs = [e for e in ents if e.get("Partition Name") == "LOGFS"]
    chk(len(logfs) == 1, "PIT LOGFS rows=1")
    e = logfs[0]
    chk(e["entry"] == 59 and e["line"] == 915 and e["Identifier"] == "52" and
        e["File Offset (Obsolete)"] == "3" and e["Partition Block Size/Offset"] == "3817" and
        e["Partition Block Count"] == "2048" and e["Flash Filename"] == "logfs_ufs_8mb.bin",
        f"PIT LOGFS row {e}")
    chk(int(e["Partition Block Count"]) * 4096 == 8388608, "LOGFS bytes=2048*4096=8388608")
    groups = {}
    for x in ents: groups.setdefault(x["File Offset (Obsolete)"], []).append(x)
    chk({k: len(v) for k, v in groups.items()} == {"0": 36, "1": 4, "2": 4, "3": 30},
        f"PIT groups { {k: len(v) for k, v in groups.items()} }")
    core = [x for x in groups["3"] if not re.match(r"(PGPT|SGPT)\d*$", x.get("Partition Name", ""))]
    chk(len(core) == 28 and core[4]["Partition Name"] == "ABL" and core[15]["Partition Name"] == "LOGFS",
        "LUN3 core=28 ABL ordinal5 LOGFS ordinal16")
    rec = [x for x in ents if x.get("Partition Name") == "RECOVERY"][0]
    chk(int(rec["Partition Block Count"]) * 4096 == 82726912, "PIT RECOVERY bytes=82726912")
    # sda GPT primary (artifacts head + after-rename) and backup tails
    for fp, idx32 in [("/home/signalss/a71/artifacts/android/gpt-head.bin", "userdata"),
                      ("/home/signalss/a71/tmp/work/device-pull/gpt-after-rename.bin", "darwin")]:
        d = pathlib.Path(fp).read_bytes(); off = d.find(b"EFI PART")
        num, esz = struct.unpack_from("<II", d, off + 80)
        rows = gpt_rows(d, off + 4096, num, esz)
        chk(num == 36 and len(rows) == 32 and rows[21] == (22, "recovery", 82726912)
            and rows[31][1] == idx32 and not any("log" in r[1].lower() for r in rows),
            f"GPT {pathlib.Path(fp).name} 36/32 idx22 recovery no-logfs idx32={idx32}")
    for fp in ["/home/signalss/a71/tmp/work/device-pull/gpt-sda-tail-before-rename.bin",
               "/home/signalss/a71/tmp/harvest2/out/gpt-tail.bin"]:
        d = pathlib.Path(fp).read_bytes()
        start = d.find("modemst1".encode("utf-16le")) - 56
        rows = gpt_rows(d, start)
        chk(len(rows) == 32 and rows[21] == (22, "recovery", 82726912)
            and not any("log" in r[1].lower() for r in rows),
            f"GPT backup {pathlib.Path(fp).name} 32 rows no-logfs")
    d = pathlib.Path("/home/signalss/a71/artifacts/android/gpt-tail.bin").read_bytes()
    chk(len(d) == 12288 and d.find(b"EFI PART") == 8192 and d.find("modemst1".encode("utf-16le")) < 0,
        "canonical gpt-tail header-only slice, entries absent")
    # boot log partition counts (boot-log priority evidence)
    blog = (DPULL / "last_kmsg.txt").read_text(errors="ignore").splitlines()
    for dev, want, ln in (("sda", 32, 7599), ("sdb", 2, 7594), ("sdc", 2, 7593), ("sdd", 28, 7604)):
        line = blog[ln - 1]
        toks = re.findall(rf"\b{dev}\d+\b", line)
        chk(line.strip().endswith(f"{dev}: " + " ".join(toks)) and len(toks) == want and toks[0] == f"{dev}1" and toks[-1] == f"{dev}{want}",
            f"bootlog last_kmsg.txt:{ln} {dev} count={len(toks)} == {want}")
    chk("/dev/ufs_logfs" in (DPULL / "slack51.txt").read_text(errors="ignore").splitlines()[304],
        "slack51.txt:305 /dev/ufs_logfs")
    # pulled logfs bins
    hs = []
    for name in ("logfs48.bin", "logfs50.bin"):
        p = DPULL / name; h = hashlib.sha256(p.read_bytes()); hs.append(h.hexdigest())
        chk(p.stat().st_size == 8388608, f"{name} size=8388608")
    chk(hs[0] == hs[1] and hs[0].startswith("7c2e20aa4de58837"), "logfs48==logfs50 sha256 prefix 7c2e20aa")
    # tree scope recounts
    hk = scope_count(pathlib.Path("/home/signalss/a71/hakios"), EXTS2); print("hakios", hk)
    chk(hk == (1816, 0, 0, 0, 171, 8, 0), f"hakios scope {hk}")
    ux = scope_count(pathlib.Path("/home/signalss/a71/UniXNU"), EXTS2); print("unixnu", ux)
    chk(ux == (14187, 0, 0, 0, 1980, 98, 6), f"unixnu scope {ux}")
    a71 = scope_count(BASELINE.parent.parent, EXTS_A71); print("a71subtree", a71)
    chk(a71[4] == 54 and a71[5] == 20, f"a71 subtree scope={a71[4]} logfs={a71[5]} == 54/20")
    # recovery(1).img ramdisk: stdlib zlib gzip + newc cpio
    recp = pathlib.Path("/home/signalss/Downloads/recovery(1).img")
    data = recp.read_bytes()
    chk(len(data) == 67108864 and data[:8] == b"ANDROID!", "recovery(1).img size+magic")
    chk(data.lower().count(b"logfs") == 0, "recovery(1).img raw logfs=0 (compressed-payload limit)")
    ks, _, rs, _ = struct.unpack_from("<IIII", data, 8)
    page = struct.unpack_from("<I", data, 36)[0]
    ram_off = 4096 + ((ks + page - 1) // page) * page
    dz = zlib.decompressobj(31); out = dz.decompress(data[ram_off:ram_off + rs + page])
    chk(ram_off == 15192064 and len(out) == 35787264 and dz.eof, f"ramdisk gzip@{ram_off} out={len(out)} eof={dz.eof}")
    files, pos = [], 0
    while pos + 110 <= len(out) and out[pos:pos + 6] == b"070701":
        fh = lambda a: int(out[pos + a:pos + a + 8] or b"0", 16)
        nsz, fsz = fh(94), fh(54)
        name = out[pos + 110:pos + 110 + nsz - 1].decode(errors="ignore")
        ds = (pos + 110 + nsz + 3) & ~3
        files.append((name, out[ds:ds + fsz])); pos = (ds + fsz + 3) & ~3
        if name == "TRAILER!!!": break
    chk(len(files) == 650, f"cpio files={len(files)} == 650")
    fstab = dict(files)["system/etc/recovery.fstab"]
    fl = fstab.decode(errors="ignore").splitlines()
    chk(len(fstab) == 3745 and sum("by-name" in l for l in fl) == 13
        and sum("/dev/block/bootdevice/by-name/" in l for l in fl) == 11
        and sum("logfs" in l.lower() for l in fl) == 0,
        "recovery.fstab byname=13 bootdevice=11 logfs=0")
    chk(not any(b"logfs" in c.lower() for _, c in files), "cpio all-files logfs files=0")
    chk(len(dict(files)["system/etc/ueventd.rc"]) == 3557, "ueventd.rc size=3557")
    # quoted baseline lines
    quoted(BASELINE, [(116, 'SpecialLogPartition = "LOGFS:"'), (266, "Measured from the device GPT pull"),
                      (275, "82726912"), (285, "no physical"), (285, "logfs"), (302, "/dev/block/sdd5")])
    chk(not (ROOT / "tmp/phase-logfs3/seed-LOGFS3-AUDIT.md").exists(), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = ROOT / "tmp/phase-logfs3"; tmp.mkdir(parents=True, exist_ok=True)
        seed = tmp / "seed-LOGFS3-AUDIT.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace(
            "LOGFS_DEVICE=/dev/block/sdd16", "LOGFS_DEVICE=/dev/block/sdd17"))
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
