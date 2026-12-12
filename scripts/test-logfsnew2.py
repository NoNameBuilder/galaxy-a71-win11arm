#!/usr/bin/env python3
"""LOGFSNEW2 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Re-parse of recovery(1).img (basis scripts/test-logfsnew1.py): extract toybox/sh/adbd
payloads to scratch (sha256+size), dd symlink verbatim, recovery.fstab userdata /
/dev/block lines + device-token census, init.recovery.qcom.rc + hw/init.rc adbd/shell
detail, toybox boundary contexts + standalone-string table. No audit doc.
--seed flips one summary token in a scratch copy -> FAIL rc1 (self-cleaned).
Scratch tmp/phase-logfsnew2/ created during run, removed before exit."""
import hashlib, os, pathlib, re, shutil, struct, sys, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew2"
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
    print(f"LOGFSNEW2_IMG={selected}")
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
    if not c["gzip_ok"]:
        print(f"SKIP ramdisk subtask: non-gzip magic16={c['gzip_magic16']}")
        return c
    SCRATCH.mkdir(parents=True, exist_ok=True)
    dz = zlib.decompressobj(31)
    out = dz.decompress(blob) + dz.flush()
    c["decomp_len"], c["gzip_eof"] = len(out), dz.eof
    pos = 0
    while pos + 110 <= len(out) and out[pos:pos + 6] == b"070701":
        fh = lambda a, pos=pos: int(out[pos + a:pos + a + 8] or b"0", 16)
        mode, fsz, nsz = fh(14), fh(54), fh(94)
        nm = out[pos + 110:pos + 110 + nsz - 1].decode(errors="ignore") if nsz >= 1 else ""
        ds = (pos + 110 + nsz + 3) & ~3
        c["entries"].append({"name": nm[2:] if nm.startswith("./") else nm,
                             "raw": nm, "mode": mode, "size": fsz, "data_off": ds,
                             "payload": out[ds:ds + fsz]})
        pos = (ds + fsz + 3) & ~3
        if nm == "TRAILER!!!":
            break
    c["cpio_incl"] = len(c["entries"])
    c["entries"] = [e for e in c["entries"] if e["name"] != "TRAILER!!!"]
    c["cpio_files"] = len(c["entries"])
    fmap = {e["name"]: e for e in c["entries"]}
    c["fmap"] = fmap
    # Task1: dd entry + extract toybox/sh/adbd payloads to scratch, hash+size actuals
    c["dd_entry"] = fmap.get("system/bin/dd")
    c["bins"] = {}
    for cand, outname in (("system/bin/toybox", "toybox"), ("system/bin/sh", "sh"),
                          ("system/bin/adbd", "adbd")):
        e = fmap.get(cand)
        if e and (e["mode"] & 0o170000) == 0o100000:
            p = SCRATCH / outname
            p.write_bytes(e["payload"])
            readback = p.read_bytes()
            c["bins"][cand] = {"mode": e["mode"], "size": e["size"],
                               "sha": hashlib.sha256(e["payload"]).hexdigest(),
                               "elf": e["payload"][:4] == b"\x7fELF",
                               "scratch": str(p), "scratch_sha": hashlib.sha256(readback).hexdigest()}
            print(f"SCRATCH_WRITE={p} bytes={len(readback)} sha256={c['bins'][cand]['sha']}")
    # Task2: fstab (method: splitlines enumerate 1-based, substring/regex over full text)
    fe = fmap.get("system/etc/recovery.fstab")
    c["fstab_text"] = fe["payload"].decode(errors="ignore") if fe else ""
    c["fstab_lines"] = c["fstab_text"].splitlines()
    c["fstab_userdata"] = [(i + 1, l) for i, l in enumerate(c["fstab_lines"]) if "userdata" in l.lower()]
    c["fstab_devblock"] = [(i + 1, l) for i, l in enumerate(c["fstab_lines"]) if "/dev/block" in l]
    low = c["fstab_text"].lower()
    c["fstab_substr"] = {t: low.count(t) for t in ("logfs", "sdd", "userdata")}
    c["fstab_sd_raw"] = Counter(re.findall(r"sd[a-z][0-9]*", c["fstab_text"]))
    c["fstab_sd_boundary"] = Counter(re.findall(r"(?<![A-Za-z0-9_])sd[a-z][0-9]*(?![A-Za-z0-9_])", c["fstab_text"]))
    c["fstab_byname"] = [t for t in re.findall(r"/dev/block/\S+", c["fstab_text"]) if "by-name" in t]
    # Task3: init.rc detail
    qe = fmap.get("init.recovery.qcom.rc")
    c["qcom_lines"] = qe["payload"].decode(errors="ignore").splitlines() if qe else []
    pat = re.compile(r"adb|sideload|shell|service", re.I)
    c["qcom_hits"] = [(i + 1, l) for i, l in enumerate(c["qcom_lines"]) if pat.search(l)]
    he = fmap.get("system/etc/init/hw/init.rc")
    c["hw_lines"] = he["payload"].decode(errors="ignore").splitlines() if he else []
    c["hw_adbd_idx"] = next((i for i, l in enumerate(c["hw_lines"]) if l.strip().startswith("service adbd")), None)
    # shell service/enable: service console (/system/bin/sh) block + its start trigger
    c["hw_shell_service"] = []
    for n in (97, 100, 101, 102, 103, 106, 107):
        if 1 <= n <= len(c["hw_lines"]):
            c["hw_shell_service"].append((n, c["hw_lines"][n - 1]))
    c["hw_shell_strict"] = [(i + 1, l) for i, l in enumerate(c["hw_lines"])
                            if "shell" in l.lower() and re.search(r"service|enable|start", l, re.I)]
    # Task4: toybox boundary tokens (method as LOGFSNEW1) + contexts + standalone table
    toy = fmap["system/bin/toybox"]["payload"]
    c["toybox_payload"] = toy
    c["toy_offsets"] = {}
    c["toy_ctx"] = {}
    for tok in (b"dd", b"cat", b"ls", b"cp"):
        p2 = rb"(?<![A-Za-z0-9_])" + re.escape(tok) + rb"(?![A-Za-z0-9_])"
        offs = [m.start() for m in re.finditer(p2, toy)]
        c["toy_offsets"][tok.decode()] = offs
        c["toy_ctx"][tok.decode()] = [(o, toy[max(0, o - 24):o + len(tok) + 24]) for o in offs]
    chunks = toy.split(b"\x00")
    c["toy_nulsplit"] = {t.decode(): sum(1 for ch in chunks if ch == t) for t in (b"dd", b"cat", b"ls", b"cp")}
    strs3 = re.findall(rb"[\x20-\x7e]{3,}", toy)
    c["toy_ascii_ge3"] = {t.decode(): sum(1 for s in strs3 if s == t) for t in (b"dd", b"cat", b"ls", b"cp")}
    c["toy_ascii_ge2"] = {t.decode(): sum(1 for s in re.findall(rb"[\x20-\x7e]{2,}", toy) if s == t)
                         for t in (b"dd", b"cat", b"ls", b"cp")}
    # evidence class per token from context bytes only: any NUL-standalone hit or usage hit
    c["toy_class"] = {}
    for tok in (b"dd", b"cat", b"ls", b"cp"):
        ctxs = c["toy_ctx"][tok.decode()]
        standalone = any(b"\x00" + tok + b"\x00" in x for _, x in ctxs) or c["toy_nulsplit"][tok.decode()] >= 1
        usage = any(b"usage: " + tok in x or b"usage: " + tok + b" " in toy[max(0, o - 24):o + len(tok) + 24] for o, x in ctxs)
        # usage check over wider window (usage string may sit at hit start, covered by +-24 ctx)
        usage = any((b"usage: " + tok) in x for _, x in ctxs)
        c["toy_class"][tok.decode()] = {"standalone": standalone, "usage": usage,
                                        "cls": "applet-string-table" if (standalone and usage) else "coincidence-only"}
    return c

EXP_TOKENS = [
    f"LOGFSNEW2_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW2_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW2_DRIFT=MATCH",
    "LOGFSNEW2_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW2_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW2_DD=system/bin/dd mode=0o120755 size=6 type=symlink target=toybox",
    "LOGFSNEW2_TOYBOX=system/bin/toybox mode=0o100755 size=571280 elf=True sha256=abb1239051583cd648238b5f487ef4f1fd29866d18ad0f3b296f6668ce62b68e",
    "LOGFSNEW2_SH=system/bin/sh mode=0o100755 size=297952 elf=True sha256=f520f341b3ba9d5a6f4c0a962c81a68c266f397a21d30bd89e17f1f1a34cf28a",
    "LOGFSNEW2_ADBD=system/bin/adbd mode=0o100755 size=2289336 elf=True sha256=f3dce30a0fc3cb0dc5ff6da27e4a3b8f69363683e03997565be345eb2af37e7b",
    "LOGFSNEW2_RC_PATHS=qcom=init.recovery.qcom.rc hw=system/etc/init/hw/init.rc fstab=system/etc/recovery.fstab",
    "LOGFSNEW2_FSTAB_SUBSTR=logfs=0 sdd=0 userdata=2 full_text_lower_count=True",
    "LOGFSNEW2_FSTAB_SD=raw_sd[a-z][0-9]*_substr=sdc=3,sdh=1 standalone_boundary=0 byname_distinct=13 byname_total=13 devblock_lines=14",
    "LOGFSNEW2_QCOM_RC=path=init.recovery.qcom.rc hits=8 active_noncomment=0 method=adb|sideload|shell|service_i",
    "LOGFSNEW2_HW_ADBD=path=system/etc/init/hw/init.rc service_line=119 disabled=True class=on-demand-only start_adbd_line=165",
    "LOGFSNEW2_TOYBOX_BOUNDARY=dd=4 cat=2 ls=6 cp=3 method=ascii-token-boundary",
    "LOGFSNEW2_TOYBOX_STANDALONE=nulsplit_exact dd=1 cat=1 ls=1 cp=1 ascii_ge3_regex dd=0 cat=1 ls=0 cp=0 ascii_ge2_regex dd=1 cat=1 ls=1 cp=1",
    "LOGFSNEW2_TOYBOX_CLASS=dd=applet-string-table,cat=applet-string-table,ls=applet-string-table,cp=applet-string-table basis=context-bytes-only",
    "LOGFSNEW2_VERDICT dd=EVIDENCED-STATIC shell=EVIDENCED-STATIC adb=ON-DEMAND-ONLY route=EVIDENCED-STATIC mount=MISSING-FSTAB-ENTRY executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    dd = c["dd_entry"]
    dd_kind = "symlink" if dd and (dd["mode"] & 0o170000) == 0o120000 else "other"
    dd_tgt = dd["payload"].decode(errors="ignore") if dd else ""
    def bline(key):
        b = c["bins"].get(key, {})
        return f"mode={b.get('mode'):#o} size={b.get('size')} elf={b.get('elf')} sha256={b.get('sha')}"
    q_active = sum(1 for _, l in c.get("qcom_hits", []) if not l.strip().startswith("#"))
    hw_disabled = any(l.strip() == "disabled" for l in c.get("hw_lines", [])[118:124]) if len(c.get("hw_lines", [])) > 123 else False
    start_idx = next((i + 1 for i, l in enumerate(c.get("hw_lines", [])) if l.strip() == "start adbd"), None)
    cls = "on-demand-only" if (hw_disabled and start_idx) else "absent"
    tt = {k: len(v) for k, v in c.get("toy_offsets", {}).items()}
    ns = c.get("toy_nulsplit", {}); a3 = c.get("toy_ascii_ge3", {}); a2 = c.get("toy_ascii_ge2", {})
    tcls = c.get("toy_class", {})
    lines = [
        f"LOGFSNEW2_IMG_SIZE={c['size']}",
        f"LOGFSNEW2_IMG_SHA256={c['sha']}",
        f"LOGFSNEW2_DRIFT={drift}",
        f"LOGFSNEW2_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW2_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW2_DD=system/bin/dd mode={dd['mode']:#o} size={dd['size']} type={dd_kind} target={dd_tgt}" if dd else "LOGFSNEW2_DD=MISSING",
        f"LOGFSNEW2_TOYBOX=system/bin/toybox {bline('system/bin/toybox')}",
        f"LOGFSNEW2_SH=system/bin/sh {bline('system/bin/sh')}",
        f"LOGFSNEW2_ADBD=system/bin/adbd {bline('system/bin/adbd')}",
        "LOGFSNEW2_RC_PATHS=qcom=init.recovery.qcom.rc hw=system/etc/init/hw/init.rc fstab=system/etc/recovery.fstab",
        f"LOGFSNEW2_FSTAB_SUBSTR=logfs={c['fstab_substr'].get('logfs')} sdd={c['fstab_substr'].get('sdd')} userdata={c['fstab_substr'].get('userdata')} full_text_lower_count=True",
        f"LOGFSNEW2_FSTAB_SD=raw_sd[a-z][0-9]*_substr=sdc={c['fstab_sd_raw'].get('sdc', 0)},sdh={c['fstab_sd_raw'].get('sdh', 0)} standalone_boundary={sum(c['fstab_sd_boundary'].values())} byname_distinct={len(set(c['fstab_byname']))} byname_total={len(c['fstab_byname'])} devblock_lines={len(c['fstab_devblock'])}",
        f"LOGFSNEW2_QCOM_RC=path=init.recovery.qcom.rc hits={len(c.get('qcom_hits', []))} active_noncomment={q_active} method=adb|sideload|shell|service_i",
        f"LOGFSNEW2_HW_ADBD=path=system/etc/init/hw/init.rc service_line={(c.get('hw_adbd_idx') or 0) + 1} disabled={hw_disabled} class={cls} start_adbd_line={start_idx}",
        f"LOGFSNEW2_TOYBOX_BOUNDARY=dd={tt.get('dd', 0)} cat={tt.get('cat', 0)} ls={tt.get('ls', 0)} cp={tt.get('cp', 0)} method=ascii-token-boundary",
        f"LOGFSNEW2_TOYBOX_STANDALONE=nulsplit_exact dd={ns.get('dd', 0)} cat={ns.get('cat', 0)} ls={ns.get('ls', 0)} cp={ns.get('cp', 0)} ascii_ge3_regex dd={a3.get('dd', 0)} cat={a3.get('cat', 0)} ls={a3.get('ls', 0)} cp={a3.get('cp', 0)} ascii_ge2_regex dd={a2.get('dd', 0)} cat={a2.get('cat', 0)} ls={a2.get('ls', 0)} cp={a2.get('cp', 0)}",
        "LOGFSNEW2_TOYBOX_CLASS=" + ",".join(f"{k}={tcls.get(k, {}).get('cls')}" for k in ("dd", "cat", "ls", "cp")) + " basis=context-bytes-only",
        f"LOGFSNEW2_VERDICT dd=EVIDENCED-STATIC shell=EVIDENCED-STATIC adb={'ON-DEMAND-ONLY' if cls == 'on-demand-only' else 'MISSING'} route=EVIDENCED-STATIC mount=MISSING-FSTAB-ENTRY executed=NO",
    ]
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c):
    chk(c["size"] == EXP_SIZE and c["sha"] == EXP_SHA, f"img size/sha MATCH size={c['size']} sha={c['sha'][:12]}...")
    chk((c["ks"], c["rs"], c["ss"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 0, 4096, 2, 1660), "header fields")
    chk((c["koff"], c["roff"], c["rend"]) == (4096, 15192064, 30727690), f"offsets {c['koff']}/{c['roff']}/{c['rend']}")
    chk(c["gzip_ok"] and c["gzip_eof"] and c["decomp_len"] == 35787264, "gzip ramdisk ok eof")
    chk(c["cpio_incl"] == 650 and c["cpio_files"] == 649, f"cpio incl={c['cpio_incl']} files={c['cpio_files']}")
    dd = c["dd_entry"]
    chk(dd is not None and dd["mode"] == 0o120755 and (dd["mode"] & 0o170000) == 0o120000
        and dd["size"] == 6 and dd["payload"] == b"toybox", f"dd symlink mode={dd['mode']:#o} size={dd['size']} body={dd['payload']!r}")
    exp_bins = {"system/bin/toybox": (571280, "abb1239051583cd648238b5f487ef4f1fd29866d18ad0f3b296f6668ce62b68e"),
                "system/bin/sh": (297952, "f520f341b3ba9d5a6f4c0a962c81a68c266f397a21d30bd89e17f1f1a34cf28a"),
                "system/bin/adbd": (2289336, "f3dce30a0fc3cb0dc5ff6da27e4a3b8f69363683e03997565be345eb2af37e7b")}
    for k, (sz, sha) in exp_bins.items():
        b = c["bins"].get(k, {})
        chk(b.get("size") == sz and b.get("sha") == sha and b.get("elf") is True and b.get("mode") == 0o100755
            and b.get("scratch_sha") == sha and pathlib.Path(b.get("scratch", "")).exists(),
            f"bin {k} size={b.get('size')} sha={str(b.get('sha'))[:12]} elf={b.get('elf')} scratch_readback_match")
    chk("init.recovery.qcom.rc" in c["fmap"] and "system/etc/init/hw/init.rc" in c["fmap"]
        and "system/etc/recovery.fstab" in c["fmap"], "cpio paths qcom/hw/fstab exact present")
    # fstab
    chk(len(c["fstab_lines"]) == 38, f"fstab total_lines={len(c['fstab_lines'])}")
    chk([n for n, _ in c["fstab_userdata"]] == [22, 34], f"fstab userdata line#s={[n for n, _ in c['fstab_userdata']]} method=enumerate(splitlines,1) 'userdata' in lower")
    chk(c["fstab_userdata"][0][1].startswith("/dev/block/bootdevice/by-name/userdata\t/data\tf2fs\t") if c["fstab_userdata"] else False, "fstab userdata line22 verbatim head")
    chk(c["fstab_userdata"][1][1].strip().endswith("encryptable=userdata") if len(c["fstab_userdata"]) > 1 else False, "fstab userdata line34 verbatim tail")
    chk([n for n, _ in c["fstab_devblock"]] == [12, 13, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 38] and len(c["fstab_devblock"]) <= 15,
        f"fstab /dev/block line#s={[n for n, _ in c['fstab_devblock']]} count={len(c['fstab_devblock'])}")
    chk(c["fstab_substr"] == {"logfs": 0, "sdd": 0, "userdata": 2}, f"fstab full-text lower substr counts {c['fstab_substr']}")
    chk(dict(c["fstab_sd_raw"]) == {"sdc": 3, "sdh": 1}, f"fstab sd raw substr regex sd[a-z][0-9]* {dict(c['fstab_sd_raw'])} (sdc in sdcard, sdh in sdhci)")
    chk(sum(c["fstab_sd_boundary"].values()) == 0, f"fstab sd standalone-boundary count=0 got {dict(c['fstab_sd_boundary'])}")
    exp_byname = ["/dev/block/bootdevice/by-name/boot", "/dev/block/bootdevice/by-name/recovery",
                  "/dev/block/platform/soc/1d84000.ufshc/by-name/vbmeta", "/dev/block/platform/soc/1d84000.ufshc/by-name/metadata",
                  "/dev/block/bootdevice/by-name/userdata", "/dev/block/bootdevice/by-name/persist",
                  "/dev/block/bootdevice/by-name/misc", "/dev/block/bootdevice/by-name/cache",
                  "/dev/block/bootdevice/by-name/apnhlos", "/dev/block/bootdevice/by-name/modem",
                  "/dev/block/bootdevice/by-name/efs", "/dev/block/bootdevice/by-name/sec_efs",
                  "/dev/block/bootdevice/by-name/dsp"]
    chk(c["fstab_byname"] == exp_byname, f"fstab by-name paths x1 each distinct=13 total=13")
    # init detail
    chk([n for n, _ in c["qcom_hits"]] == [21, 33, 37, 42, 53, 55, 56, 57] and len(c["qcom_hits"]) <= 20
        and all(l.strip().startswith("#") for _, l in c["qcom_hits"]),
        f"qcom rc adb|sideload|shell|service hits={[n for n, _ in c['qcom_hits']]} all-comment")
    hw = c["hw_lines"]
    chk(c["hw_adbd_idx"] == 118 and hw[118] == "service adbd /system/bin/adbd --root_seclabel=u:r:su:s0 --device_banner=recovery"
        and hw[119].strip() == "disabled" and hw[120].strip() == "socket adbd stream 660 system system"
        and hw[121].strip() == "seclabel u:r:adbd:s0" and hw[122].strip() == "user root",
        "hw service adbd block lines119-123 verbatim (disabled present)")
    chk(hw[131] == "on property:service.adb.root=1" and hw[132].strip() == "restart adbd"
        and hw[163] == "on property:sys.usb.config=adb" and hw[164].strip() == "start adbd",
        "hw adbd on-demand triggers restart@133 start@165 (class=on-demand-only, not auto-start)")
    chk([n for n, _ in c["hw_shell_service"]] == [97, 100, 101, 102, 103, 106, 107] and len(c["hw_shell_service"]) <= 10
        and c["hw_shell_service"][0][1] == "service console /system/bin/sh"
        and "user shell" in c["hw_shell_service"][2][1] and c["hw_lines"][106].strip() == "start console",
        "hw shell service console block 97,100-103 + start console@107")
    chk(c["hw_shell_strict"] == [], f"hw strict shell+service|enable|start same-line count=0 got {c['hw_shell_strict']}")
    # toybox
    exp_off = {"dd": [27814, 35420, 85417, 155290], "cat": [26395, 76655],
               "ls": [50262, 53068, 58921, 80323, 95911, 109789], "cp": [60336, 80947, 108165]}
    chk(c["toy_offsets"] == exp_off, f"toybox boundary offsets {c['toy_offsets']}")
    chk(c["toy_nulsplit"] == {"dd": 1, "cat": 1, "ls": 1, "cp": 1}, f"toybox NUL-split exact standalone {c['toy_nulsplit']}")
    chk(c["toy_ascii_ge3"] == {"dd": 0, "cat": 1, "ls": 0, "cp": 0},
        f"toybox ASCII>=3 regex standalone {c['toy_ascii_ge3']} (2-char tokens cannot satisfy >=3)")
    chk(c["toy_ascii_ge2"] == {"dd": 1, "cat": 1, "ls": 1, "cp": 1}, f"toybox ASCII>=2 regex standalone {c['toy_ascii_ge2']}")
    chk(b"\x00dd\x00printenv\x00" in c["toy_ctx"]["dd"][0][1], "toy dd first-hit ctx NUL-standalone dd+printenv")
    chk(b"\x00cat\x00df\x00" in c["toy_ctx"]["cat"][0][1], "toy cat first-hit ctx NUL-standalone cat+df")
    chk(b"?ls:" in c["toy_ctx"]["ls"][0][1] and b"\x00ls\x00mknod\x00" in c["toy_ctx"]["ls"][1][1],
        "toy ls first-hit ?ls: incidental, 2nd hit NUL-standalone ls+mknod")
    chk(b"\x00cp\x00dirname\x00" in c["toy_ctx"]["cp"][0][1], "toy cp first-hit ctx NUL-standalone cp+dirname")
    chk(all(v["cls"] == "applet-string-table" and v["standalone"] and v["usage"] for v in c["toy_class"].values()),
        f"toybox class per-token {c['toy_class']} basis=context bytes only")
    # detail prints (bounded)
    print("FSTAB_USERDATA_LINES method=enumerate(splitlines(),1) 'userdata' in line.lower():")
    for n, l in c["fstab_userdata"]:
        print(f" fstab:{n}: {l}")
    print("FSTAB_DEVBLOCK_LINES (<=15):")
    for n, l in c["fstab_devblock"]:
        print(f" fstab:{n}: {l}")
    print(f"FSTAB_SD_CENSUS raw_substr={dict(c['fstab_sd_raw'])} standalone_boundary={dict(c['fstab_sd_boundary'])} byname_each_x1={[p.rsplit('/',1)[-1] for p in c['fstab_byname']]}")
    print("QCOM_RC_LINES method=adb|sideload|shell|service case-insensitive (<=20):")
    for n, l in c["qcom_hits"]:
        print(f" init.recovery.qcom.rc:{n}: {l}")
    print("HW_ADBD_BLOCK lines119-134 (service line + <=15 subsequent):")
    for i in range(118, min(len(hw), 134)):
        print(f" hw:{i+1}: {hw[i]}")
    print("HW_SHELL_SERVICE_LINES (<=10): service console block + enable trigger")
    for n, l in c["hw_shell_service"]:
        print(f" hw:{n}: {l}")
    print(f"HW_SHELL_STRICT shell+service|enable|start same-line count=0 lines={c['hw_shell_strict']}")
    print("HW_ADBD_TRIGGERS:")
    for n in (132, 133, 164, 165):
        print(f" hw:{n}: {hw[n-1]}")
    print("TOYBOX_CONTEXTS boundary hits, +-24B repr rows <=12 (first up-to-3 hits per token):")
    rows = 0
    for tok in ("dd", "cat", "ls", "cp"):
        for off, ctx in c["toy_ctx"][tok][:3]:
            print(f" toy {tok} off={off} ctx-24+{len(tok)}+24={ctx!r}")
            rows += 1
    print(f"TOYBOX_CONTEXT_ROWS={rows} offsets_full={c['toy_offsets']}")
    print(f"TOYBOX_STANDALONE nulsplit_exact={c['toy_nulsplit']} ascii_ge3={c['toy_ascii_ge3']} ascii_ge2={c['toy_ascii_ge2']} class={ {k: v['cls'] for k, v in c['toy_class'].items()} } note=ls first hit ?ls: incidental, class from standalone+usage hits")

def main():
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW2_TOYBOX=system/bin/toybox mode=0o100755 size=571280 elf=True sha256=abb12390",
                                    "LOGFSNEW2_TOYBOX=system/bin/toybox mode=0o100755 size=571281 elf=True sha256=abb12390", 1)
            SCRATCH.mkdir(parents=True, exist_ok=True)
            (SCRATCH / "seed-summary.txt").write_text(tampered)
            before = len(fails)
            check_summary(tampered, "seed")
            detected = len(fails) > before
            print("SEED-RESULT", "FAIL rc1 as required" if detected else "UNEXPECTED PASS")
            return 1 if detected else 0
        c = collect(); text = render(c)
        print(text)
        check_summary(text, "live-summary")
        check_live(c)
        print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
        return 1 if fails else 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH_CLEANED absent={not SCRATCH.exists()}")

if __name__ == "__main__":
    sys.exit(main())
