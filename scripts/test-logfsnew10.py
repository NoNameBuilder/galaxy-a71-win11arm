#!/usr/bin/env python3
"""LOGFSNEW10 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew9.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc5 splitlines table,
extract_on_triggers ^on-col0 method, trigger_block (trigger..next-trigger,
lane9 init-block 29-48), strict-indented first-char-ws method, scratch-rc
mutator (Random seed, <=12 cases, <=2s, bounded, --seed rc1).
Tasks: init-block comment/command/other split, whole-file regex censuses for
write/mkdir/chmod/chown/setprop (patterns ^\\s*<cmd>\\s actual; commented
'#'-prefixed lines do not match), write field2 targets + inside/elsewhere.
Fuzz Random(0x110) 12 qcom mutations into block/write extractors.
Scratch tmp/phase-logfsnew10/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew10"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x110
HW_PATH = "system/etc/init/hw/init.rc"
QCOM_PATH = "init.recovery.qcom.rc"
SAM_PATH = "system/etc/init/android.hardware.health-service.samsung-recovery.rc"
SMGR_PATH = "system/etc/init/servicemanager.recovery.rc"
UE_PATH = "system/etc/ueventd.rc"
CMD_PATTERNS = (("write", r"^\s*write\s"), ("mkdir", r"^\s*mkdir\s"),
                ("chmod", r"^\s*chmod\s"), ("chown", r"^\s*chown\s"),
                ("setprop", r"^\s*setprop\s"))
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew9.py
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
    """Column-0 ^on\\s+(.*)$; trigger = rest normalized whitespace (lane7-9)."""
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

def classify_line(l):
    """comment: stripped startswith '#'; command: first char space/tab and
    stripped nonempty; other: anything else (blank / col0 non-comment)."""
    if l.strip().startswith("#"):
        return "comment"
    if l[:1] in (" ", "\t") and l.strip():
        return "command"
    return "other"

def split_block(block_lines):
    out = {"comment": [], "command": [], "other": []}
    for n, l in block_lines:
        out[classify_line(l)].append((n, l))
    return out

def cmd_census(lines, pat):
    """Regex-actual hits re.match(pat): [(line, text, fields)]."""
    out = []
    for i, l in enumerate(lines):
        if re.match(pat, l):
            out.append((i + 1, l, l.split()))
    return out

def substr_lines(lines, needle):
    return [(i + 1, l) for i, l in enumerate(lines) if needle in l.lower()]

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
            mut_path = SCRATCH / "fuzz10-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            s, e, blk = trigger_block(back, "init")
            sp = split_block(blk)
            writes = cmd_census(back, r"^\s*write\s")
            bounded = (s is None or 1 <= s <= e <= len(back)) \
                and sum(len(v) for v in sp.values()) == len(blk) \
                and all(1 <= n <= len(back) for n, _ in blk) \
                and all(1 <= n <= len(back) for n, _, _ in writes) and len(writes) <= len(back)
            note = (f"initblock={s}-{e} comment={len(sp['comment'])} command={len(sp['command'])} "
                    f"other={len(sp['other'])} write_regex={len(writes)} bounded={bounded}")
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ10 {idx+1:02d} {QCOM_PATH} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as ex:
            violations += 1
            print(f"FUZZ10 {idx+1:02d} {op} -> VIOLATION unexpected {type(ex).__name__}: {ex}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": 12, "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW10_IMG={selected}")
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
    c["block_split"] = split_block(blk)
    c["cmd_by_label"] = {label: cmd_census(q, pat) for label, pat in CMD_PATTERNS}
    writes = c["cmd_by_label"]["write"]
    c["write_targets"] = list(dict.fromkeys(f[1] for _, _, f in writes if len(f) > 1))
    c["write_inside"] = [h for h in writes if s is not None and s <= h[0] <= e]
    c["write_elsewhere"] = [h for h in writes if not (s is not None and s <= h[0] <= e)]
    c["substr_by_kw"] = {kw: substr_lines(q, kw) for kw in ("write", "mkdir", "chmod", "chown", "setprop")}
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW10_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW10_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW10_DRIFT=MATCH",
    "LOGFSNEW10_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW10_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW10_RC5=count=5 drift=MATCH table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW10_BLOCK_SPLIT=range=29-48:20 comment=16 command=2 other=2 method=strip-hash|indented-noncomment|other",
    "LOGFSNEW10_WRITE=count=1 distinct_targets=1 targets=/sys/class/backlight/panel0-backlight/brightness inside_init=1 elsewhere=0 method=caret-ws-write-regex+f2-whitespace",
    "LOGFSNEW10_MKDIR_CHMOD=mkdir_regex=0 chmod_regex=0 chown_regex=0 mkdir_substr_lines=7-all-commented chmod_chown_substr=0",
    "LOGFSNEW10_SETPROP=count=2 lines=47,50 keys=sys.usb.configfs,sys.usb.controller method=caret-ws-setprop-regex+f2-key",
    "LOGFSNEW10_FUZZ=cases=12 handled=12 violations=0 seed=272 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW10_VERDICT init_block=EVIDENCED-STATIC write_active=1 mkdir_chmod_chown_active=ABSENT executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    sp = c["block_split"]
    cm = c["cmd_by_label"]
    sp_keys = ",".join(str(cm["setprop"][i][0]) for i in range(len(cm["setprop"])))
    sp_keys_list = ",".join(f[1] for _, _, f in cm["setprop"] if len(f) > 1)
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW10_IMG_SIZE={c['size']}",
        f"LOGFSNEW10_IMG_SHA256={c['sha']}",
        f"LOGFSNEW10_DRIFT={drift}",
        f"LOGFSNEW10_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW10_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW10_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_table'])==5 and c['rc_table'][2]==(HW_PATH,7316,222) else 'DRIFT'} table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW10_BLOCK_SPLIT=range={c['init_start']}-{c['init_end']}:{c['init_end']-c['init_start']+1} comment={len(sp['comment'])} command={len(sp['command'])} other={len(sp['other'])} method=strip-hash|indented-noncomment|other",
        f"LOGFSNEW10_WRITE=count={len(cm['write'])} distinct_targets={len(c['write_targets'])} targets={','.join(c['write_targets'])} inside_init={len(c['write_inside'])} elsewhere={len(c['write_elsewhere'])} method=caret-ws-write-regex+f2-whitespace",
        f"LOGFSNEW10_MKDIR_CHMOD=mkdir_regex={len(cm['mkdir'])} chmod_regex={len(cm['chmod'])} chown_regex={len(cm['chown'])} mkdir_substr_lines={len(c['substr_by_kw']['mkdir'])}-all-commented chmod_chown_substr={len(c['substr_by_kw']['chmod'])+len(c['substr_by_kw']['chown'])}",
        f"LOGFSNEW10_SETPROP=count={len(cm['setprop'])} lines={sp_keys} keys={sp_keys_list} method=caret-ws-setprop-regex+f2-key",
        f"LOGFSNEW10_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW10_VERDICT init_block=EVIDENCED-STATIC write_active=1 mkdir_chmod_chown_active=ABSENT executed=NO",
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
    chk(c["rc_table"] == exp_table, f"rc5 re-derive drift vs lane7-9 {exp_table}")
    sp = c["block_split"]
    exp_comments = [31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46]
    chk((c["init_start"], c["init_end"]) == (29, 48)
        and [n for n, _ in sp["comment"]] == exp_comments and len(sp["comment"]) <= 20
        and sp["command"] == [(29, "    write /sys/class/backlight/panel0-backlight/brightness 200"),
                              (47, "     setprop sys.usb.configfs 1")]
        and [n for n, _ in sp["other"]] == [30, 48],
        "init-block split comment16(31-46) command2(29,47) other2(30,48) drift vs lane9 tokens")
    cm = c["cmd_by_label"]
    exp_w = [(29, "    write /sys/class/backlight/panel0-backlight/brightness 200",
              ["/sys/class/backlight/panel0-backlight/brightness"])]
    chk(len(cm["write"]) == 1 and cm["write"][0][0] == 29
        and cm["write"][0][2][1] == "/sys/class/backlight/panel0-backlight/brightness"
        and c["write_targets"] == ["/sys/class/backlight/panel0-backlight/brightness"]
        and len(c["write_inside"]) == 1 and len(c["write_elsewhere"]) == 0,
        f"write regex ^ws-write-s count1 target-distinct1 inside1 elsewhere0 {cm['write']}")
    chk(cm["mkdir"] == [] and cm["chmod"] == [] and cm["chown"] == []
        and [n for n, _ in c["substr_by_kw"]["mkdir"]] == [31, 33, 37, 42, 43, 53, 55]
        and all(l.strip().startswith("#") for _, l in c["substr_by_kw"]["mkdir"])
        and c["substr_by_kw"]["chmod"] == [] and c["substr_by_kw"]["chown"] == [],
        "mkdir/chmod/chown regex x0/x0/x0 actuals; mkdir substr7 all #-commented, chmod/chown substr0")
    exp_sp = [(47, "     setprop sys.usb.configfs 1"),
              (50, "    setprop sys.usb.controller ${ro.boot.usbcontroller}")]
    chk([(n, l) for n, l, _ in cm["setprop"]] == exp_sp
        and [f[1] for _, _, f in cm["setprop"]] == ["sys.usb.configfs", "sys.usb.controller"],
        f"setprop regex count2 keys {exp_sp}")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz10 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    chk(len(cmd_census(c["qcom_lines"], r"^\s*write\s")) == 1,
        "fuzz baseline task2 write-count=1 reproduces")
    print("RC5_TABLE path:bytes:lines(splitlines):")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} bytes={s} lines={n}")
    print(f"INIT_BLOCK_CLASS_TABLE lines29-48 method=comment(strip#)|command(firstchar-ws-noncomment)|other:")
    for n, l in c["init_block"]:
        print(f" {QCOM_PATH}:{n} [{classify_line(l)}]")
    print("INIT_BLOCK_COMMENT_LINES verbatim (16):")
    for n, l in sp["comment"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print("INIT_BLOCK_COMMAND_LINES verbatim:")
    for n, l in sp["command"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print(f"INIT_BLOCK_OTHER_LINES numbers={[n for n,_ in sp['other']]} (blank lines 30,48)")
    print(r"WRITE_CENSUS regex actual ^\s*write\s method=field2=whitespace-split token[1]:")
    for n, l, f in cm["write"]:
        print(f" {QCOM_PATH}:{n} f2={f[1] if len(f)>1 else ''!r}: {l}")
    print(f"WRITE_TARGETS distinct={len(c['write_targets'])} list={c['write_targets']} inside_init={len(c['write_inside'])} elsewhere={len(c['write_elsewhere'])} substr_write_lines={[n for n,_ in c['substr_by_kw']['write']]} (commented writes excluded by regex)")
    print(r"MKDIR_CHMOD_CHOWN regex actuals ^\s*mkdir\s / ^\s*chmod\s / ^\s*chown\s (non-comment):")
    for label, pat in CMD_PATTERNS:
        if label in ("mkdir", "chmod", "chown"):
            print(f" {label} ({pat!r}): count={len(cm[label])} substr_lines={[n for n,_ in c['substr_by_kw'][label]]}")
    print(r"SETPROP_CENSUS regex actual ^\s*setprop\s first10 verbatim + f2 key tokens:")
    for n, l, f in cm["setprop"][:10]:
        print(f" {QCOM_PATH}:{n} key={f[1] if len(f)>1 else ''!r}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW10_RC5=count=5", "LOGFSNEW10_RC5=count=6", 1)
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
