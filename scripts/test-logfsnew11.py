#!/usr/bin/env python3
"""LOGFSNEW11 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew10.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc5 splitlines table,
extract_on_triggers ^on-col0 method, trigger_block boundaries, classify split
(strip-# comment / indented command / other lane10 extended whole-file with
trigger+blank classes), scratch mutator (Random seed, <=12, <=2s, bounded, --seed rc1).
Tasks: comment block31-46 verbatim + CI-substring token classify, property
block49-59 + fs block60-EOF verbatim/classes, whole-file 5-class census,
header1-27 classes + import/service whole-file. Fuzz Random(0x111) 12 qcom.
Scratch tmp/phase-logfsnew11/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew11"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x111
HW_PATH = "system/etc/init/hw/init.rc"
QCOM_PATH = "init.recovery.qcom.rc"
SAM_PATH = "system/etc/init/android.hardware.health-service.samsung-recovery.rc"
SMGR_PATH = "system/etc/init/servicemanager.recovery.rc"
UE_PATH = "system/etc/ueventd.rc"
COMMENT_TOKENS = ("mkdir", "mount", "config", "usb")
CLASS_ORDER = ("trigger", "comment", "blank", "command", "other")
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew10.py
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

# ---- extractors (fuzz targets; index-guarded) ----
def extract_on_triggers(lines):
    """Column-0 ^on\\s+(.*)$; trigger = rest normalized whitespace (lane7-10)."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^on\s+(.*)$", l)
        if m:
            out.append({"line": i + 1, "trigger": " ".join(m.group(1).split()), "text": l})
    return out

def classify_line(l):
    """Priority: trigger (^on\\s col0) > comment (stripped startswith '#') >
    blank (stripped empty) > command (first char space/tab) > other-top-level."""
    if re.match(r"^on\s", l):
        return "trigger"
    if l.strip().startswith("#"):
        return "comment"
    if not l.strip():
        return "blank"
    if l[:1] in (" ", "\t"):
        return "command"
    return "other"

def class_census(numbered_lines):
    """numbered_lines [(n,text)] -> {cls: [(n,text)]} + Counter counts."""
    by = {k: [] for k in CLASS_ORDER}
    for n, l in numbered_lines:
        by[classify_line(l)].append((n, l))
    return by, Counter({k: len(v) for k, v in by.items()})

def comment_token_class(comment_lines):
    """Per comment: COMMENT_TOKENS present as CI substring; [] means other."""
    pres, counts, other = {}, Counter(), []
    for n, l in comment_lines:
        p = [t for t in COMMENT_TOKENS if t in l.lower()]
        pres[n] = p
        if p:
            counts.update(p)
        else:
            other.append(n)
    return pres, counts, other

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    ops = ("delete", "duplicate", "swap")
    results, violations = [], 0
    for idx in range(12):
        op = ops[idx % 3]
        t0 = time.monotonic()
        try:
            lines = list(c["qcom_lines"])
            detail = "empty"
            if lines:
                pos = rng.randrange(len(lines))
                if op == "delete":
                    detail = f"delete@{pos+1}"; del lines[pos]
                elif op == "duplicate":
                    detail = f"dup@{pos+1}"; lines.insert(pos + 1, lines[pos])
                else:
                    toks = lines[pos].split()
                    if len(toks) >= 2:
                        a, b = rng.sample(range(len(toks)), 2)
                        detail = f"swap@{pos+1}:tok{a}<->tok{b}"; toks[a], toks[b] = toks[b], toks[a]
                        lines[pos] = " ".join(toks)
                    else:
                        detail = f"swap-fallback-dup@{pos+1}"; lines.insert(pos + 1, lines[pos])
            mut_path = SCRATCH / "fuzz11-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            numbered = list(enumerate(back, 1))
            by, counts = class_census(numbered)
            cblk = [(n, l) for n, l in numbered if 31 <= n <= 46 and classify_line(l) == "comment"]
            _, _cc, _oth = comment_token_class(cblk)
            bounded = sum(counts.values()) == len(back) \
                and all(v <= len(back) + 12 for v in counts.values()) \
                and all(1 <= n <= len(back) for n, _ in cblk)
            note = f"classes={dict(counts)} comment31-46={len(cblk)} bounded_le_len+12={bounded}"
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ11 {idx+1:02d} {QCOM_PATH} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as ex:
            violations += 1
            print(f"FUZZ11 {idx+1:02d} {op} -> VIOLATION unexpected {type(ex).__name__}: {ex}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": 12, "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW11_IMG={selected}")
    data = pathlib.Path(selected).read_bytes()
    c = {"path": selected, "size": len(data), "sha": hashlib.sha256(data).hexdigest()}
    ks, ka, rs, ra, ss, sa, tags, page, hver, osv = struct.unpack_from("<IIIIIIIIII", data, 8)
    dtbo_sz, dtbo_off, hsz = struct.unpack_from("<IQI", data, 1632)
    c.update(magic=data[:8], ks=ks, ka=ka, rs=rs, ra=ra, ss=ss, sa=sa, tags=tags,
             page=page, hver=hver, osv=osv, dtbo_sz=dtbo_sz, dtbo_off=dtbo_off, hsz=hsz)
    koff = align(hsz, page)
    roff = koff + align(ks, page) + align(ss, page)
    c.update(koff=koff, roff=roff, rend=roff + rs)
    blob = data[roff:roff + rs]
    c["gzip_ok"] = blob[:3] == b"\x1f\x8b\x08"
    c["entries"] = []
    c["cpio_incl"] = c["cpio_files"] = c["decomp_len"] = 0
    c["gzip_eof"] = False
    if not c["gzip_ok"]:
        print("SKIP ramdisk subtask: non-gzip")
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
                             "mode": mode, "size": fsz, "payload": out[ds:ds + fsz]})
        pos = (ds + fsz + 3) & ~3
        if nm == "TRAILER!!!":
            break
    c["cpio_incl"] = len(c["entries"])
    c["entries"] = [e for e in c["entries"] if e["name"] != "TRAILER!!!"]
    c["cpio_files"] = len(c["entries"])
    fmap = {e["name"]: e for e in c["entries"]}
    c["fmap"] = fmap
    def text_of(name):
        e = fmap.get(name)
        return e["payload"].decode(errors="ignore").splitlines() if e else []
    c["rc_entries"] = [e for e in c["entries"] if e["name"].endswith(".rc")]
    c["rc_paths"] = [e["name"] for e in c["rc_entries"]]
    c["rc_texts"], c["rc_table"] = {}, []
    for e in c["rc_entries"]:
        lines = text_of(e["name"])
        c["rc_texts"][e["name"]] = lines
        c["rc_table"].append((e["name"], e["size"], len(lines)))
        (SCRATCH / ("rc-" + e["name"].replace("/", "_") + ".txt")).write_bytes(e["payload"])
        print(f"SCRATCH_WRITE={SCRATCH}/rc-{e['name'].replace('/', '_')}.txt bytes={len(e['payload'])}")
    q = c["rc_texts"].get(QCOM_PATH, [])
    c["qcom_lines"] = q
    numbered = list(enumerate(q, 1))
    c["qcom_triggers"] = extract_on_triggers(q)
    c["init_block"] = [(n, l) for n, l in numbered if 29 <= n <= 48]
    c["comment_block"] = [(n, l) for n, l in numbered if 31 <= n <= 46]
    c["comment_pres"], c["comment_counts"], c["comment_other"] = comment_token_class(c["comment_block"])
    c["prop_block"] = [(n, l) for n, l in numbered if 49 <= n <= 59]
    c["prop_by"], c["prop_counts"] = class_census(c["prop_block"])
    c["fs_block"] = [(n, l) for n, l in numbered if n >= 60]
    c["whole_by"], c["whole_counts"] = class_census(numbered)
    c["header_block"] = numbered[:27]
    _, c["header_counts"] = class_census(c["header_block"])
    c["import_lines"] = [(n, l) for n, l in numbered if "import" in l.lower()]
    c["service_lines"] = [(n, l) for n, l in numbered if re.match(r"^service\s", l)]
    c["init_by"], c["init_counts"] = class_census(c["init_block"])
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW11_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW11_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW11_DRIFT=MATCH",
    "LOGFSNEW11_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW11_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW11_RC5=count=5 drift=MATCH table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW11_COMMENTS31-46=count=16 tokens=mount:1,mkdir:5,config:16,usb:14,other:0 method=CI-substr-per-comment",
    "LOGFSNEW11_PROP_BLOCK=range=49-59:11 trigger=1 command=1 blank=2 comment=7 other=0 cmds_beyond50=none",
    "LOGFSNEW11_FS=range=60-62:3 last_line=62 drift=MATCH line62=symlink-match",
    "LOGFSNEW11_LINE_CLASS=total=62 trigger=3 comment=49 blank=5 command=5 other=0 sum=62 method=trigger-gt-comment-gt-blank-gt-indented-gt-other",
    "LOGFSNEW11_HEADER_IMPORT_SERVICE=header1-27=comment26,blank1 import_lines=0 service_defs=0",
    "LOGFSNEW11_FUZZ=cases=12 handled=12 violations=0 seed=273 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW11_VERDICT comment_block=EVIDENCED-STATIC line_classes=EVIDENCED qcom_imports_services=ABSENT executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    wc, pc = c["whole_counts"], c["prop_counts"]
    cc = c["comment_counts"]
    fs_ok = len(c["qcom_lines"]) == 62 and len(c["qcom_lines"]) > 61 \
        and c["qcom_lines"][61] == "    symlink /dev/block/platform/soc/${ro.boot.bootdevice} /dev/block/bootdevice"
    beyond = [n for n, _ in c["prop_by"]["command"] if n != 50]
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW11_IMG_SIZE={c['size']}",
        f"LOGFSNEW11_IMG_SHA256={c['sha']}",
        f"LOGFSNEW11_DRIFT={drift}",
        f"LOGFSNEW11_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW11_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW11_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_table'])==5 and c['rc_table'][2]==(HW_PATH,7316,222) else 'DRIFT'} table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW11_COMMENTS31-46=count={len(c['comment_block'])} tokens=mount:{cc.get('mount',0)},mkdir:{cc.get('mkdir',0)},config:{cc.get('config',0)},usb:{cc.get('usb',0)},other:{len(c['comment_other'])} method=CI-substr-per-comment",
        f"LOGFSNEW11_PROP_BLOCK=range=49-59:11 trigger={pc.get('trigger',0)} command={pc.get('command',0)} blank={pc.get('blank',0)} comment={pc.get('comment',0)} other={pc.get('other',0)} cmds_beyond50={'none' if not beyond else ','.join(map(str,beyond))}",
        f"LOGFSNEW11_FS=range=60-{len(c['qcom_lines'])}:{len(c['fs_block'])} last_line={len(c['qcom_lines'])} drift={'MATCH' if fs_ok else 'DRIFT'} line62={'symlink-match' if fs_ok else 'mismatch'}",
        f"LOGFSNEW11_LINE_CLASS=total={len(c['qcom_lines'])} trigger={wc.get('trigger',0)} comment={wc.get('comment',0)} blank={wc.get('blank',0)} command={wc.get('command',0)} other={wc.get('other',0)} sum={sum(wc.values())} method=trigger-gt-comment-gt-blank-gt-indented-gt-other",
        f"LOGFSNEW11_HEADER_IMPORT_SERVICE=header1-27=comment{c['header_counts'].get('comment',0)},blank{c['header_counts'].get('blank',0)} import_lines={len(c['import_lines'])} service_defs={len(c['service_lines'])}",
        f"LOGFSNEW11_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW11_VERDICT comment_block=EVIDENCED-STATIC line_classes=EVIDENCED qcom_imports_services=ABSENT executed=NO",
    ]
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c):
    chk(c["size"] == EXP_SIZE and c["sha"] == EXP_SHA, "img MATCH")
    chk((c["ks"], c["rs"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 4096, 2, 1660), "header fields")
    chk(c["gzip_eof"] and c["decomp_len"] == 35787264 and c["cpio_incl"] == 650 and c["cpio_files"] == 649, "gzip+cpio")
    exp_table = [(QCOM_PATH, 3319, 62), (SAM_PATH, 243, 7), (HW_PATH, 7316, 222),
                 (SMGR_PATH, 187, 6), (UE_PATH, 3557, 97)]
    chk(c["rc_table"] == exp_table, f"rc5 re-derive drift vs lane7-10 {exp_table}")
    chk(dict(c["init_counts"]) == {"trigger": 0, "comment": 16, "blank": 2, "command": 2, "other": 0}
        and [t["line"] for t in c["qcom_triggers"]] == [28, 49, 60],
        f"init-block29-48 split drift vs lane10 comment16/command2/other2(blank) {dict(c['init_counts'])}")
    exp_comments = ["#    mkdir /config", "#    mount configfs none /config",
        "#    mkdir /config/usb_gadget/g1 0770 shell shell", "#    write /config/usb_gadget/g1/bcdUSB 0x0200",
        "#    write /config/usb_gadget/g1/idVendor 0x18d1", "#    write /config/usb_gadget/g1/idProduct 0xd001",
        "#    mkdir /config/usb_gadget/g1/strings/0x409 0770 shell shell",
        "#    write /config/usb_gadget/g1/strings/0x409/serialnumber ${ro.serialno}",
        "#    write /config/usb_gadget/g1/strings/0x409/serialnumber \"0123456\"",
        "#    write /config/usb_gadget/g1/strings/0x409/manufacturer ${ro.product.manufacturer}",
        "#    write /config/usb_gadget/g1/strings/0x409/product ${ro.product.model}",
        "#    mkdir /config/usb_gadget/g1/functions/ffs.adb", "#    mkdir /config/usb_gadget/g1/functions/ffs.fastboot",
        "#    write /config/usb_gadget/g1/os_desc/use 1", "#    write /config/usb_gadget/g1/os_desc/b_vendor_code 0x1",
        "#    write /config/usb_gadget/g1/os_desc/qw_sign \"MSFT100\""]
    chk([l for _, l in c["comment_block"]] == exp_comments
        and dict(c["comment_counts"]) == {"mkdir": 5, "mount": 1, "config": 16, "usb": 14}
        and c["comment_other"] == [] and c["comment_pres"][31] == ["mkdir", "config"]
        and c["comment_pres"][32] == ["mount", "config"] and c["comment_pres"][33] == ["mkdir", "config", "usb"],
        "comment31-46 verbatim16 + CI-substr tokens mkdir5/mount1/config16/usb14/other0")
    exp_prop = ["on property:ro.boot.usbcontroller=*", "    setprop sys.usb.controller ${ro.boot.usbcontroller}", "",
        "#on property:sys.usb.ffs.ready=1", "#    mkdir /config/usb_gadget/g1/configs/b.1 0777 shell shell",
        "#    symlink /config/usb_gadget/g1/configs/b.1 /config/usb_gadget/g1/os_desc/b.1",
        "#    mkdir /config/usb_gadget/g1/configs/b.1/strings/0x409 0770 shell shell",
        "#    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration \"adb\"",
        "#    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1",
        "#    write /config/usb_gadget/g1/UDC ${sys.usb.controller}", ""]
    chk([l for _, l in c["prop_block"]] == exp_prop
        and dict(c["prop_counts"]) == {"trigger": 1, "comment": 7, "blank": 2, "command": 1, "other": 0}
        and [n for n, _ in c["prop_by"]["command"]] == [50],
        "property49-59 verbatim classes trigger1/command1@50-only/blank2/comment7/other0")
    exp_fs = [(60, "on fs"), (61, "    wait /dev/block/platform/soc/${ro.boot.bootdevice}"),
              (62, "    symlink /dev/block/platform/soc/${ro.boot.bootdevice} /dev/block/bootdevice")]
    chk(c["fs_block"] == exp_fs and len(c["qcom_lines"]) == 62,
        f"fs60-EOF re-derive last=62 verbatim drift vs lane9 MATCH {exp_fs}")
    chk(dict(c["whole_counts"]) == {"trigger": 3, "comment": 49, "blank": 5, "command": 5, "other": 0}
        and sum(c["whole_counts"].values()) == len(c["qcom_lines"]) == 62 and c["whole_by"]["other"] == [],
        f"whole-file line-class census sum62 {dict(c['whole_counts'])} other-top-level x0")
    chk(dict(c["header_counts"]) == {"trigger": 0, "comment": 26, "blank": 1, "command": 0, "other": 0}
        and c["import_lines"] == [] and c["service_lines"] == [],
        "header1-27 comment26/blank1 + whole-file import-lines x0 + ^service defs x0")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz11 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    _, bc = class_census(list(enumerate(c["qcom_lines"], 1)))
    chk(dict(bc) == {"trigger": 3, "comment": 49, "blank": 5, "command": 5, "other": 0},
        "fuzz baseline task3 class counts reproduce verbatim")
    print("RC5_TABLE path:bytes:lines(splitlines):")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} bytes={s} lines={n}")
    print("COMMENT_BLOCK_31-46 verbatim numbered + CI-substr tokens [mkdir,mount,config,usb] (empty=other):")
    for n, l in c["comment_block"]:
        print(f" {QCOM_PATH}:{n} tokens={c['comment_pres'].get(n, [])}: {l}")
    print(f"COMMENT_TOKEN_COUNTS {dict(c['comment_counts'])} other={c['comment_other']}")
    print("PROP_BLOCK_49-59 verbatim + class:")
    for n, l in c["prop_block"]:
        print(f" {QCOM_PATH}:{n} [{classify_line(l)}]: {l}")
    print(f"PROP_COMMANDS_BEYOND_50={[n for n,_ in c['prop_by']['command'] if n != 50]}")
    print("FS_BLOCK_60-EOF verbatim:")
    for n, l in c["fs_block"]:
        print(f" {QCOM_PATH}:{n} [{classify_line(l)}]: {l}")
    print(f"LINE_CLASS_CENSUS whole-file method=trigger(^on-col0)>comment(strip#)>blank>command(indented)>other-top counts={dict(c['whole_counts'])} sum={sum(c['whole_counts'].values())} total={len(c['qcom_lines'])}")
    print(f"OTHER_TOP_LEVEL_LINES={c['whole_by']['other']}")
    print(f"HEADER_1-27 classes={dict(c['header_counts'])}")
    print(f"IMPORT_LINES whole-file substr-CI 'import': count={len(c['import_lines'])} {c['import_lines']}")
    print(f"SERVICE_DEFS whole-file ^service: count={len(c['service_lines'])} {c['service_lines']}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW11_RC5=count=5", "LOGFSNEW11_RC5=count=6", 1)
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
        wall = time.monotonic() - t0
        chk(wall <= 45.0, f"wall {wall:.2f}s <=45s")
        print(f"WALL={wall:.2f}s")
        print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
        return 1 if fails else 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH_CLEANED absent={not SCRATCH.exists()}")

if __name__ == "__main__":
    sys.exit(main())
