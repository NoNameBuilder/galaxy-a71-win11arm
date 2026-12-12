#!/usr/bin/env python3
"""LOGFSNEW1 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Live re-parse of recovery(1).img: header fields, ramdisk census by basename
(dd/toybox/busybox/sh/mksh/ash/adb/adbd/minui/manifest), toybox applet string
scan (weak evidence), fstab + init.rc adb/sideload evidence. No audit doc.
--seed flips one census token in a scratch summary copy -> FAIL rc1 (self-cleaned).
Scratch tmp/phase-logfsnew1/ is created during run and removed before exit."""
import hashlib, os, pathlib, re, shutil, struct, sys, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew1"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():
    hits, skip = [], {".git", "tmp", "vendor", "logs", "scripts", "__pycache__"}
    for dirpath, dirs, files in os.walk(ROOT):
        rel = pathlib.Path(dirpath).relative_to(ROOT)
        if len(rel.parts) >= 3:
            dirs[:] = []
        dirs[:] = [d for d in dirs if d not in skip]
        if IMG_NAME in files:
            hits.append(str(pathlib.Path(dirpath) / IMG_NAME))
    dl = pathlib.Path("/home/signalss/Downloads") / IMG_NAME
    selected = hits[0] if hits else (str(dl) if dl.exists() else None)
    return hits, (str(dl) if dl.exists() else None), selected

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW1_IMG={selected}")
    data = pathlib.Path(selected).read_bytes()
    c = {"path": selected, "size": len(data), "sha": hashlib.sha256(data).hexdigest()}
    ks, ka, rs, ra, ss, sa, tags, page, hver, osv = struct.unpack_from("<IIIIIIIIII", data, 8)
    dtbo_sz, dtbo_off, hsz = struct.unpack_from("<IQI", data, 1632)
    dtb_sz, dtb_addr = struct.unpack_from("<IQ", data, 1648)
    c.update(magic=data[:8], ks=ks, ka=ka, rs=rs, ra=ra, ss=ss, sa=sa, tags=tags,
             page=page, hver=hver, osv=osv, dtbo_sz=dtbo_sz, dtbo_off=dtbo_off,
             hsz=hsz, dtb_sz=dtb_sz, dtb_addr=dtb_addr)
    koff = align(hsz, page)
    roff = koff + align(ks, page) + align(ss, page)
    c.update(koff=koff, roff=roff, rend=roff + rs)
    blob = data[roff:roff + rs]
    c["gzip_magic16"] = blob[:16].hex()
    c["gzip_ok"] = blob[:3] == b"\x1f\x8b\x08"
    c["entries"] = []
    c["cpio_incl"] = c["cpio_files"] = c["decomp_len"] = 0
    c["gzip_eof"] = False
    c["toybox_tokens"] = {}
    c["fstab"] = {}
    c["rc"] = {}
    if not c["gzip_ok"]:
        print(f"SKIP ramdisk subtask: non-gzip magic16={c['gzip_magic16']}")
        return c
    SCRATCH.mkdir(parents=True, exist_ok=True)
    dz = zlib.decompressobj(31)
    out = dz.decompress(blob) + dz.flush()
    (SCRATCH / "ramdisk.cpio").write_bytes(out)
    print(f"SCRATCH_WRITE={SCRATCH}/ramdisk.cpio bytes={len(out)}")
    c["decomp_len"], c["gzip_eof"] = len(out), dz.eof
    pos = 0
    while pos + 110 <= len(out) and out[pos:pos + 6] == b"070701":
        fh = lambda a, pos=pos: int(out[pos + a:pos + a + 8] or b"0", 16)
        mode, fsz, nsz = fh(14), fh(54), fh(94)
        nm = out[pos + 110:pos + 110 + nsz - 1].decode(errors="ignore") if nsz >= 1 else ""
        ds = (pos + 110 + nsz + 3) & ~3
        c["entries"].append({"name": nm[2:] if nm.startswith("./") else nm,
                             "mode": mode, "size": fsz, "data_off": ds,
                             "payload": out[ds:ds + fsz]})
        pos = (ds + fsz + 3) & ~3
        if nm == "TRAILER!!!":
            break
    c["cpio_incl"] = len(c["entries"])
    c["entries"] = [e for e in c["entries"] if e["name"] != "TRAILER!!!"]
    c["cpio_files"] = len(c["entries"])
    fmap = {e["name"]: e for e in c["entries"]}
    # toybox/busybox applet scan: ASCII token-boundary regex on cpio payload region
    for cand in ("system/bin/toybox", "system/bin/busybox"):
        e = fmap.get(cand)
        if e and (e["mode"] & 0o170000) == 0o100000:
            for tok in (b"dd", b"cat", b"ls", b"cp"):
                pat = rb"(?<![A-Za-z0-9_])" + re.escape(tok) + rb"(?![A-Za-z0-9_])"
                c["toybox_tokens"][tok.decode()] = len(re.findall(pat, e["payload"]))
            c["toybox_payload_off"] = e["data_off"]
    fstabs = [e for e in c["entries"] if "fstab" in e["name"].rsplit("/", 1)[-1].lower()]
    c["fstab"]["paths"] = [e["name"] for e in fstabs]
    for e in fstabs:
        lines = e["payload"].decode(errors="ignore").splitlines()
        c["fstab"].setdefault("hits", {})
        for tok in ("logfs", "sdd", "userdata"):
            c["fstab"]["hits"][tok] = [(i + 1, l) for i, l in enumerate(lines) if tok in l.lower()]
    for e in c["entries"]:
        if e["name"].lower().endswith(".rc"):
            lines = e["payload"].decode(errors="ignore").splitlines()
            for tok in ("adb", "sideload"):
                hits = [(i + 1, l) for i, l in enumerate(lines) if tok in l.lower()]
                if hits:
                    c["rc"].setdefault(e["name"], {})[tok] = {
                        "total": len(hits),
                        "active": sum(1 for _, l in hits if not l.strip().startswith("#")),
                        "lines": hits}
    return c

def census(c):
    out = {}
    for want in ("dd", "toybox", "busybox", "sh", "mksh", "ash", "adb", "adbd"):
        hits = [e for e in c["entries"] if e["name"].rsplit("/", 1)[-1].lower() == want]
        desc = []
        for e in hits:
            is_link = (e["mode"] & 0o170000) == 0o120000
            is_elf = e["payload"][:4] == b"\x7fELF"
            kind = ("symlink->" + e["payload"].decode(errors="ignore")) if is_link else ("elf" if is_elf else f"mode{e['mode']:#o}")
            desc.append(f"{e['name']}:{e['size']}:{kind}")
        out[want] = (len(hits), ";".join(desc))
    out["minui"] = (sum(1 for e in c["entries"] if "minui" in e["name"].lower()), "")
    man = [e for e in c["entries"] if "manifest" in e["name"].lower()]
    out["manifest"] = (len(man), ";".join(f"{e['name']}:{e['size']}" for e in man))
    return out

EXP_TOKENS = [
    f"LOGFSNEW1_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW1_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW1_DRIFT=MATCH",
    "LOGFSNEW1_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW1_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW1_CENSUS_DD=1:system/bin/dd:6:symlink->toybox",
    "LOGFSNEW1_CENSUS_TOYBOX=1:system/bin/toybox:571280:elf",
    "LOGFSNEW1_CENSUS_BUSYBOX=0",
    "LOGFSNEW1_CENSUS_SH=1:system/bin/sh:297952:elf",
    "LOGFSNEW1_CENSUS_MKSH=0",
    "LOGFSNEW1_CENSUS_ASH=0",
    "LOGFSNEW1_CENSUS_ADB=0",
    "LOGFSNEW1_CENSUS_ADBD=1:system/bin/adbd:2289336:elf",
    "LOGFSNEW1_CENSUS_MINUI=0",
    "LOGFSNEW1_TOYBOX_APPLETS=WEAK-STATIC-STRING dd=4 cat=2 ls=6 cp=3",
    "LOGFSNEW1_FSTAB=system/etc/recovery.fstab logfs=0 sdd=0 userdata=2",
    "LOGFSNEW1_VERDICT dd=EVIDENCED-STATIC shell=EVIDENCED-STATIC adb=EVIDENCED-STATIC route=EVIDENCED-STATIC mount=MISSING-FSTAB-ENTRY executed=NO",
]

def render(c, cen):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    tt = c["toybox_tokens"]
    tt_s = " ".join(f"{k}={tt.get(k, 0)}" for k in ("dd", "cat", "ls", "cp"))
    hits = c["fstab"].get("hits", {})
    fstab_s = ",".join(c["fstab"].get("paths", [])) or "NONE"
    dd_ok = cen["dd"][0] >= 1 and ("symlink->toybox" in cen["dd"][1] or tt.get("dd", 0) > 0)
    sh_ok = cen["sh"][0] >= 1 and "elf" in cen["sh"][1]
    adb_ok = cen["adbd"][0] >= 1 and any(v.get("adb", {}).get("active", 0) > 0 for v in c["rc"].values())
    route = "EVIDENCED-STATIC" if (dd_ok and sh_ok and adb_ok) else "MISSING-ELEMENT"
    lines = [
        f"LOGFSNEW1_IMG_SIZE={c['size']}",
        f"LOGFSNEW1_IMG_SHA256={c['sha']}",
        f"LOGFSNEW1_DRIFT={drift}",
        f"LOGFSNEW1_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW1_HDR_OFFS=magic@0:8 ksize@8 kaddr@12 rsize@16 raddr@20 ssize@24 saddr@28 tags@32 page@36 hver@40 osv@44 dtbo_size@1632 dtbo_off@1636 hdrsize@1644 dtb_size@1648 dtb_addr@1652",
        f"LOGFSNEW1_HDR_V2=ka={c['ka']:#x} ra={c['ra']:#x} sa={c['sa']:#x} tags={c['tags']:#x} osv={c['osv']:#x} dtbo={c['dtbo_sz']}@{c['dtbo_off']} dtb={c['dtb_sz']}@{c['dtb_addr']:#x} gzip_magic16={c['gzip_magic16']}",
        f"LOGFSNEW1_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
    ]
    for want in ("dd", "toybox", "busybox", "sh", "mksh", "ash", "adb", "adbd", "minui", "manifest"):
        n, desc = cen[want]
        lines.append(f"LOGFSNEW1_CENSUS_{want.upper()}={n}" + (f":{desc}" if desc else ""))
    lines.append(f"LOGFSNEW1_TOYBOX_APPLETS=WEAK-STATIC-STRING {tt_s} method=ascii-token-boundary payload_off={c.get('toybox_payload_off')}")
    lines.append(f"LOGFSNEW1_FSTAB={fstab_s} logfs={len(hits.get('logfs', []))} sdd={len(hits.get('sdd', []))} userdata={len(hits.get('userdata', []))}")
    lines.append(f"LOGFSNEW1_VERDICT dd={'EVIDENCED-STATIC' if dd_ok else 'MISSING'} shell={'EVIDENCED-STATIC' if sh_ok else 'MISSING'} adb={'EVIDENCED-STATIC' if adb_ok else 'MISSING'} route={route} mount=MISSING-FSTAB-ENTRY executed=NO")
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c, cen):
    chk(c["size"] == EXP_SIZE, f"img size={c['size']} == {EXP_SIZE}")
    chk(c["sha"] == EXP_SHA, "img sha256 == token (drift MATCH)")
    chk(c["magic"] == b"ANDROID!", f"boot magic={c['magic']!r} at offset 0:8")
    chk((c["ks"], c["rs"], c["ss"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 0, 4096, 2, 1660),
        f"header k={c['ks']} r={c['rs']} s={c['ss']} page={c['page']} ver={c['hver']} hsz={c['hsz']}")
    chk((c["ka"], c["ra"], c["sa"], c["tags"]) == (0x8000, 0x1000000, 0, 0x100),
        f"addrs k={c['ka']:#x} r={c['ra']:#x} s={c['sa']:#x} tags={c['tags']:#x}")
    chk((c["dtbo_sz"], c["dtbo_off"], c["dtb_sz"], c["dtb_addr"]) == (2347008, 30728192, 336278, 0x1f00000),
        f"v2 dtbo={c['dtbo_sz']}@{c['dtbo_off']} dtb={c['dtb_sz']}@{c['dtb_addr']:#x}")
    chk((c["koff"], c["roff"], c["rend"]) == (4096, 15192064, 30727690),
        f"offsets kernel={c['koff']} ramdisk={c['roff']} end_excl={c['rend']}")
    chk(c["gzip_ok"] and c["gzip_magic16"] == "1f8b0800000000000003c4bd7b97ddb6",
        f"ramdisk gzip magic16={c['gzip_magic16']}")
    chk(c["gzip_eof"] and c["decomp_len"] == 35787264, f"gzip out={c['decomp_len']} eof={c['gzip_eof']}")
    chk(c["cpio_incl"] == 650 and c["cpio_files"] == 649,
        f"cpio incl_trailer={c['cpio_incl']} files={c['cpio_files']}")
    exp_cen = {"dd": 1, "toybox": 1, "busybox": 0, "sh": 1, "mksh": 0, "ash": 0, "adb": 0, "adbd": 1, "minui": 0, "manifest": 2}
    for k, v in exp_cen.items():
        chk(cen[k][0] == v, f"census {k} count={cen[k][0]} == {v} ({cen[k][1]})")
    chk("symlink->toybox" in cen["dd"][1], "dd entry is symlink->toybox (toybox multi-call argv0 route)")
    chk(c["toybox_tokens"] == {"dd": 4, "cat": 2, "ls": 6, "cp": 3},
        f"toybox boundary tokens (WEAK-STATIC-STRING) {c['toybox_tokens']}")
    hits = c["fstab"].get("hits", {})
    chk(c["fstab"]["paths"] == ["system/etc/recovery.fstab"], f"fstab paths={c['fstab']['paths']}")
    chk((len(hits.get("logfs", [])), len(hits.get("sdd", [])), len(hits.get("userdata", []))) == (0, 0, 2),
        f"fstab lines logfs=0 sdd=0 userdata=2 got {len(hits.get('logfs', []))}/{len(hits.get('sdd', []))}/{len(hits.get('userdata', []))}")
    rc = c["rc"]
    chk(rc.get("init.recovery.qcom.rc", {}).get("adb", {}).get("total") == 3
        and rc["init.recovery.qcom.rc"]["adb"]["active"] == 0, "rc init.recovery.qcom.rc adb=3 comment-only")
    chk(rc.get("system/etc/init/hw/init.rc", {}).get("adb", {}).get("total") == 26
        and rc["system/etc/init/hw/init.rc"]["adb"]["active"] == 25, "rc hw/init.rc adb=26 active=25 (service/start adbd)")
    chk(rc.get("system/etc/init/hw/init.rc", {}).get("sideload", {}).get("total") == 3, "rc hw/init.rc sideload=3")
    print("FSTAB_USERDATA_LINES:")
    for ln, l in hits.get("userdata", [])[:10]:
        print(f" fstab:{ln}: {l}")
    print("RC_HITS paths<=10:")
    for path in sorted(rc):
        for tok in ("adb", "sideload"):
            if tok in rc[path]:
                print(f" {path} {tok} total={rc[path][tok]['total']} active={rc[path][tok]['active']} lines={[n for n, _ in rc[path][tok]['lines']]}")

def main():
    try:
        if "--seed" in sys.argv:
            c = collect(); cen = census(c); text = render(c, cen)
            tampered = text.replace("LOGFSNEW1_CENSUS_DD=1:system/bin/dd:6:symlink->toybox",
                                    "LOGFSNEW1_CENSUS_DD=1:system/bin/dd:7:symlink->toybox", 1)
            SCRATCH.mkdir(parents=True, exist_ok=True)
            (SCRATCH / "seed-summary.txt").write_text(tampered)
            before = len(fails)
            check_summary(tampered, "seed")
            detected = len(fails) > before
            print("SEED-RESULT", "FAIL rc1 as required" if detected else "UNEXPECTED PASS")
            return 1 if detected else 0
        c = collect(); cen = census(c); text = render(c, cen)
        print(text)
        check_summary(text, "live-summary")
        check_live(c, cen)
        print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
        return 1 if fails else 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH_CLEANED absent={not SCRATCH.exists()}")

if __name__ == "__main__":
    sys.exit(main())
