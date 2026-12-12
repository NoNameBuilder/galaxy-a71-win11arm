#!/usr/bin/env python3
"""LOGFSNEW9 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew8.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc5 splitlines table,
extract_on_triggers ^on-col0 rest-normalized method, trigger_windows +-6 +
indented-after-in-window method (first char space/tab), scratch-rc mutator
(Random seed, <=12 cases, <=2s, bounded, --seed rc1).
Tasks: qcom on-init block (trigger..next-trigger) verbatim + strict-indented
first-token census + mountish CI subset, qcom fs-block +-6 window + line62
fields + whole-file by-name search, samsung lines2-7 token classification,
ueventd subsystem/devname/dirname lines. Fuzz Random(0x109) 12 cases.
Scratch tmp/phase-logfsnew9/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew9"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x109
HW_PATH = "system/etc/init/hw/init.rc"
QCOM_PATH = "init.recovery.qcom.rc"
SAM_PATH = "system/etc/init/android.hardware.health-service.samsung-recovery.rc"
SMGR_PATH = "system/etc/init/servicemanager.recovery.rc"
UE_PATH = "system/etc/ueventd.rc"
MOUNTISH = ("mount", "mkdir", "symlink", "write", "chmod", "chown")
SAM_FOUR = ("class", "user", "seclabel", "disabled")
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew8.py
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
    """Column-0 ^on\\s+(.*)$; trigger = rest normalized whitespace (lane7/8)."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^on\s+(.*)$", l)
        if m:
            out.append({"line": i + 1, "trigger": " ".join(m.group(1).split()), "text": l})
    return out

def trigger_block(lines, trigger_name):
    """Lines after named trigger until next ^on trigger (or EOF), numbered."""
    trigs = extract_on_triggers(lines)
    for k, t in enumerate(trigs):
        if t["trigger"] == trigger_name:
            start = t["line"] + 1
            end = (trigs[k + 1]["line"] - 1) if k + 1 < len(trigs) else len(lines)
            return start, end, [(n, lines[n - 1]) for n in range(start, end + 1)]
    return None, None, []

def indented_first_tokens(block_lines):
    """Strict indented (first char space/tab, stripped nonempty): first word."""
    out = []
    for n, l in block_lines:
        if l[:1] in (" ", "\t") and l.strip():
            out.append((n, l.split()[0], l))
    return out

def mountish_scan(block_lines):
    """Per-pattern CI line-hit counts + union lines for MOUNTISH patterns."""
    counts, union = {}, {}
    for pat in MOUNTISH:
        hits = [(n, l) for n, l in block_lines if re.search(pat, l, re.I)]
        counts[pat] = len(hits)
        for n, l in hits:
            union[n] = l
    return counts, sorted(union.items())

def byname_search(lines):
    substr = sum(l.lower().count("by-name") for l in lines)
    hits = [(i + 1, l) for i, l in enumerate(lines) if "by-name" in l.lower()]
    return substr, hits

def section_lines(lines, keyword):
    """First whitespace token == keyword: [(line, text, field_count)]."""
    out = []
    for i, l in enumerate(lines):
        toks = l.split()
        if toks and toks[0] == keyword:
            out.append((i + 1, l, len(toks)))
    return out

def sam_token_class(lines):
    """Lines2-7 (idx1..6): tokens of SAM_FOUR present as CI substring per line."""
    out = {}
    for i in range(1, min(7, len(lines))):
        out[i + 1] = [tok for tok in SAM_FOUR if re.search(tok, lines[i], re.I)]
    return out

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    targets = [QCOM_PATH, UE_PATH, SAM_PATH]
    ops = ("delete", "duplicate", "swap")
    plan = [(ops[k % 3], targets[k % 3]) for k in range(12)]
    results, violations = [], 0
    for idx, (op, tpath) in enumerate(plan, 1):
        t0 = time.monotonic()
        try:
            lines = list(c["rc_texts"][tpath])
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
            mut_path = SCRATCH / "fuzz9-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            if tpath == QCOM_PATH:
                s, e, blk = trigger_block(back, "init")
                ind = indented_first_tokens(blk)
                counts, union = mountish_scan(blk)
                bsub, bhits = byname_search(back)
                bounded = (s is None or 1 <= s <= e <= len(back)) and len(ind) <= len(back) \
                    and len(union) <= len(back) and all(1 <= n <= len(back) for n, _ in union + bhits)
                note = f"initblock={s}-{e} indented={len(ind)} distinct={len(set(x[1] for x in ind))} mountish={len(union)} byname_substr={bsub} bounded={bounded}"
            elif tpath == UE_PATH:
                sub = section_lines(back, "subsystem"); dev = section_lines(back, "devname"); dirn = section_lines(back, "dirname")
                bounded = all(1 <= n <= len(back) for n, _, _ in sub + dev + dirn) \
                    and len(sub) + len(dev) + len(dirn) <= len(back)
                note = f"subsystem={len(sub)} devname={len(dev)} dirname={len(dirn)} bounded={bounded}"
            else:
                cls = sam_token_class(back)
                bounded = all(1 <= n <= len(back) for n in cls) and len(cls) <= 6
                note = "sam_opts=" + str(cls) + f" bounded={bounded}"
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ9 {idx:02d} {tpath} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as e:
            violations += 1
            print(f"FUZZ9 {idx:02d} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW9_IMG={selected}")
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
    c["qcom_triggers"] = extract_on_triggers(q)
    s, e, blk = trigger_block(q, "init")
    c["init_start"], c["init_end"], c["init_block"] = s, e, blk
    c["init_indented"] = indented_first_tokens(blk)
    c["init_counter"] = Counter(tok for _, tok, _ in c["init_indented"])
    c["mountish_counts"], c["mountish_union"] = mountish_scan(blk)
    fs_trig = next((t for t in c["qcom_triggers"] if t["trigger"] == "fs"), None)
    if fs_trig:
        lo, hi = max(1, fs_trig["line"] - 6), min(len(q), fs_trig["line"] + 6)
    else:
        lo, hi = None, None
    c["fs_lo"], c["fs_hi"] = lo, hi
    c["fs_block"] = [(n, q[n - 1]) for n in range(lo, hi + 1)] if lo else []
    c["qcom_byname_substr"], c["qcom_byname_hits"] = byname_search(q)
    sam = c["rc_texts"].get(SAM_PATH, [])
    c["sam_lines"] = sam
    c["sam_opts"] = sam_token_class(sam)
    ue = c["rc_texts"].get(UE_PATH, [])
    c["ue_lines"] = ue
    c["ue_sub"] = section_lines(ue, "subsystem")
    c["ue_dev"] = section_lines(ue, "devname")
    c["ue_dir"] = section_lines(ue, "dirname")
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW9_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW9_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW9_DRIFT=MATCH",
    "LOGFSNEW9_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW9_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW9_RC5=count=5 drift=MATCH table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW9_QCOM_INITBLOCK=range=29-48:20 trig28_next49 strict_indented=2 distinct=2 top8=write:1,setprop:1 mountish=17 method=firstchar-ws-first-token+CI-regex",
    "LOGFSNEW9_MOUNTISH=total=17 subset_first10=29,31,32,33,34,35,36,37,38,39 per_kw=mount:1,mkdir:5,symlink:0,write:11,chmod:0,chown:0",
    "LOGFSNEW9_QCOM_FS=range=54-62:9 line62=symlink|/dev/block/platform/soc/${ro.boot.bootdevice}|/dev/block/bootdevice byname_qcom_substr=0",
    "LOGFSNEW9_SAMSUNG=size=243 drift=MATCH lines=7 opts=L2:class,L3:seclabel,L4:user,L5:none,L6:none,L7:none disabled=ABSENT",
    "LOGFSNEW9_UEVENTD_SUB=subsystem=6@7,11,15,19,23,27 names=graphics,drm,input,sound,dma_heap,vfio fields=2x6 devname=6 dirname=6 method=whitespace-split-first-token",
    "LOGFSNEW9_FUZZ=cases=12 handled=12 violations=0 seed=265 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW9_VERDICT init_block=EVIDENCED-STATIC byname_qcom=ABSENT samsung_opts=EVIDENCED executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    top8 = ",".join(f"{t}:{n}" for t, n in c["init_counter"].most_common(8))
    sub10 = ",".join(str(n) for n, _ in c["mountish_union"][:10])
    per_kw = ",".join(f"{p}:{c['mountish_counts'].get(p, 0)}" for p in MOUNTISH)
    l62 = c["qcom_lines"][61].split() if len(c["qcom_lines"]) > 61 else []
    sam_size = next((s for p, s, _ in c["rc_table"] if p == SAM_PATH), None)
    opts = ",".join(f"L{n}:{'+'.join(c['sam_opts'].get(n, [])) if c['sam_opts'].get(n) else 'none'}"
                    for n in range(2, 8))
    sub_names = ",".join(l.split()[1] for _, l, _ in c["ue_sub"] if len(l.split()) > 1)
    sub_lines = ",".join(str(n) for n, _, _ in c["ue_sub"])
    sub_fields = "x".join(str(f) for f in sorted(set(f for _, _, f in c["ue_sub"]))) + "x" + str(len(c["ue_sub"]))
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW9_IMG_SIZE={c['size']}",
        f"LOGFSNEW9_IMG_SHA256={c['sha']}",
        f"LOGFSNEW9_DRIFT={drift}",
        f"LOGFSNEW9_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW9_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW9_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_table'])==5 and c['rc_table'][2]==(HW_PATH,7316,222) else 'DRIFT'} table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW9_QCOM_INITBLOCK=range={c['init_start']}-{c['init_end']}:{c['init_end']-c['init_start']+1} trig28_next49 strict_indented={len(c['init_indented'])} distinct={len(c['init_counter'])} top8={top8} mountish={len(c['mountish_union'])} method=firstchar-ws-first-token+CI-regex",
        f"LOGFSNEW9_MOUNTISH=total={len(c['mountish_union'])} subset_first10={sub10} per_kw={per_kw}",
        f"LOGFSNEW9_QCOM_FS=range={c['fs_lo']}-{c['fs_hi']}:{c['fs_hi']-c['fs_lo']+1} line62={'|'.join(l62)} byname_qcom_substr={c['qcom_byname_substr']}",
        f"LOGFSNEW9_SAMSUNG=size={sam_size} drift={'MATCH' if sam_size==243 else 'DRIFT'} lines={len(c['sam_lines'])} opts={opts} disabled=ABSENT",
        f"LOGFSNEW9_UEVENTD_SUB=subsystem={len(c['ue_sub'])}@{sub_lines} names={sub_names} fields={sub_fields} devname={len(c['ue_dev'])} dirname={len(c['ue_dir'])} method=whitespace-split-first-token",
        f"LOGFSNEW9_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW9_VERDICT init_block=EVIDENCED-STATIC byname_qcom=ABSENT samsung_opts=EVIDENCED executed=NO",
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
    chk(c["rc_table"] == exp_table, f"rc5 re-derive drift vs lane7/8 {exp_table}")
    chk((c["init_start"], c["init_end"]) == (29, 48) and len(c["init_block"]) == 20
        and [t["line"] for t in c["qcom_triggers"]] == [28, 49, 60],
        "qcom on-init block boundaries derived trig28..next49 => lines29-48")
    exp_ind = [(29, "write", "    write /sys/class/backlight/panel0-backlight/brightness 200"),
               (47, "setprop", "     setprop sys.usb.configfs 1")]
    chk(c["init_indented"] == exp_ind and dict(c["init_counter"]) == {"write": 1, "setprop": 1}
        and c["init_counter"].most_common(8) == [("write", 1), ("setprop", 1)],
        f"strict-indented first-token census distinct2 top8 {exp_ind}")
    exp_counts = {"mount": 1, "mkdir": 5, "symlink": 0, "write": 11, "chmod": 0, "chown": 0}
    chk(c["mountish_counts"] == exp_counts and len(c["mountish_union"]) == 17
        and [n for n, _ in c["mountish_union"][:10]] == [29, 31, 32, 33, 34, 35, 36, 37, 38, 39],
        f"mountish CI regex total17 subset-first10 {exp_counts}")
    exp62 = ["symlink", "/dev/block/platform/soc/${ro.boot.bootdevice}", "/dev/block/bootdevice"]
    chk((c["fs_lo"], c["fs_hi"]) == (54, 62) and c["qcom_lines"][61].split() == exp62
        and c["qcom_byname_substr"] == 0 and c["qcom_byname_hits"] == [],
        f"fs-block 54-62 line62 fields {exp62} by-name whole-qcom substr0 hits0")
    exp_sam = ["service vendor.health-samsung /system/bin/hw/android.hardware.health-service.samsung-recovery",
               "    class hal", "    seclabel u:r:hal_health_default:s0", "    user system",
               "    group system", "    capabilities WAKE_ALARM BLOCK_SUSPEND", "    file /dev/kmsg w"]
    exp_opts = {2: ["class"], 3: ["seclabel"], 4: ["user"], 5: [], 6: [], 7: []}
    sam_size = next(s for p, s, _ in c["rc_table"] if p == SAM_PATH)
    chk(c["sam_lines"] == exp_sam and sam_size == 243 and c["sam_opts"] == exp_opts
        and not any("disabled" in l.lower() for l in c["sam_lines"]),
        "samsung all-7 verbatim size243 drift + L2-7 opts class/seclabel/user/none/none/none disabled ABSENT")
    exp_sub = [(7, "subsystem graphics", 2), (11, "subsystem drm", 2), (15, "subsystem input", 2),
               (19, "subsystem sound", 2), (23, "subsystem dma_heap", 2), (27, "subsystem vfio", 2)]
    chk(c["ue_sub"] == exp_sub and len(c["ue_dev"]) == 6 and len(c["ue_dir"]) == 6
        and [n for n, _, _ in c["ue_dev"][:3]] == [8, 12, 16] and [n for n, _, _ in c["ue_dir"][:3]] == [9, 13, 17],
        f"ueventd subsystem x6 fields2 {exp_sub} devname/dirname x6 drift vs lane8")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz9 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    _, _, bblk = trigger_block(c["qcom_lines"], "init")
    bcnt = Counter(tok for _, tok, _ in indented_first_tokens(bblk))
    chk(bcnt.most_common(1) == [("write", 1)] and dict(bcnt) == {"write": 1, "setprop": 1},
        "fuzz baseline task1 first-token top count write:1 reproduces")
    print("RC5_TABLE path:bytes:lines(splitlines):")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} bytes={s} lines={n}")
    print(f"QCOM_INIT_BLOCK trig28..next49 lines={c['init_start']}-{c['init_end']} verbatim numbered:")
    for n, l in c["init_block"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print(f"QCOM_INIT_CENSUS strict-indented method=first-char-space/tab: distinct={len(c['init_counter'])} top8={c['init_counter'].most_common(8)}")
    for n, tok, l in c["init_indented"]:
        print(f" indented {QCOM_PATH}:{n} first={tok}: {l}")
    print(f"QCOM_MOUNTISH_HIGHLIGHT subset-first10-of-{len(c['mountish_union'])} method=CI-regex mount|mkdir|symlink|write|chmod|chown per_kw={c['mountish_counts']}:")
    for n, l in c["mountish_union"][:10]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print(f"QCOM_FS_BLOCK lines={c['fs_lo']}-{c['fs_hi']} verbatim:")
    for n, l in c["fs_block"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    f62 = c["qcom_lines"][61].split()
    print(f"QCOM_LINE62_FIELDS count={len(f62)} f1={f62[0]!r} target={f62[1]!r} link={f62[2]!r}")
    print(f"QCOM_BYNAME whole-file substr={c['qcom_byname_substr']} hits={c['qcom_byname_hits']}")
    print("SAMSUNG_ALL_LINES verbatim numbered (7):")
    for i, l in enumerate(c["sam_lines"], 1):
        print(f" {SAM_PATH}:{i}: {l}")
    print("SAMSUNG_LINES2-7 classification method=CI-substr tokens class|user|seclabel|disabled per line:")
    for n in range(2, 8):
        print(f" {SAM_PATH}:{n} opts={c['sam_opts'].get(n, [])}: {c['sam_lines'][n-1]}")
    print(f"SAMSUNG_SIZE bytes={sam_size} drift={'MATCH' if sam_size==243 else 'DRIFT'}")
    print("UEVENTD_SUBSYSTEM_LINES verbatim method=first-token==subsystem, fields=whitespace-split-count:")
    for n, l, fc in c["ue_sub"]:
        print(f" {UE_PATH}:{n} fields={fc}: {l}")
    print("UEVENTD_DEVNAME_LINES first3 verbatim:")
    for n, l, fc in c["ue_dev"][:3]:
        print(f" {UE_PATH}:{n} fields={fc}: {l}")
    print("UEVENTD_DIRNAME_LINES first3 verbatim:")
    for n, l, fc in c["ue_dir"][:3]:
        print(f" {UE_PATH}:{n} fields={fc}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW9_RC5=count=5", "LOGFSNEW9_RC5=count=6", 1)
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
