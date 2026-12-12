#!/usr/bin/env python3
"""LOGFSNEW13 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew12.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc5 splitlines table,
extract_on_triggers ^on-col0 method, classify_line priority trigger>comment>
blank>command>other-top (lane11/12), class_census, after_hash/first-token and
commented-verb extractors (lane12), scratch mutator (Random seed, <=12, <=2s,
bounded <=len+12, --seed rc1).
Tasks: comments41-46 verbatim, sequence reconstruction lines31-46 (verb =
first token after lstrip('#').strip(); target = 2nd field if verb in
mkdir/write/mount else '-'), duplicate-target check (38 vs 39 serialnumber
3rd-field values), ${...} vars in comments31-46 (regex \\$\\{[^}]*\\}).
Fuzz Random(0x113) 12 qcom mutations into comment-sequence extractor.
Scratch tmp/phase-logfsnew13/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew13"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x113
TARGET_VERBS = ("mkdir", "write", "mount")
VAR_RE = re.compile(r"\$\{[^}]*\}")
HW_PATH = "system/etc/init/hw/init.rc"
QCOM_PATH = "init.recovery.qcom.rc"
SAM_PATH = "system/etc/init/android.hardware.health-service.samsung-recovery.rc"
SMGR_PATH = "system/etc/init/servicemanager.recovery.rc"
UE_PATH = "system/etc/ueventd.rc"
HEADER_TOKENS = ("usb", "config", "gadget", "write", "mount", "mkdir")
COMMENT_VERBS = ("mkdir", "write", "mount", "symlink", "setprop", "chmod")
VERB_RE = re.compile(r"^(mkdir|write|mount|symlink|setprop|chmod)\b")
CLASS_ORDER = ("trigger", "comment", "blank", "command", "other")
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew12.py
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
    """Column-0 ^on\\s+(.*)$; trigger = rest normalized whitespace (lane7-11)."""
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
    """numbered_lines [(n,text)] -> {cls: [(n,text)]} + counts Counter."""
    by = {k: [] for k in CLASS_ORDER}
    for n, l in numbered_lines:
        by[classify_line(l)].append((n, l))
    return by, Counter({k: len(v) for k, v in by.items()})

def after_hash(line):
    return line.lstrip("#").strip()

def first_token_after_hash(line):
    """lstrip('#').strip().split()[0] if any token else '' (method stated)."""
    aft = after_hash(line)
    return aft.split()[0] if aft.split() else ""

def commented_verb(line):
    """After-# stripped text regex ^(verbs)\\b -> verb or None."""
    m = VERB_RE.match(after_hash(line))
    return m.group(1) if m else None

def commented_verb_scan(numbered_lines):
    hits, non = [], []
    for n, l in numbered_lines:
        if classify_line(l) != "comment":
            continue
        v = commented_verb(l)
        if v:
            hits.append((n, v, l))
        else:
            non.append((n, l))
    return hits, non

def header_token_counts(header_numbered):
    """Case-sensitive substring occurrence counts in '\\n'.join(lines1-27)."""
    text = "\n".join(l for _, l in header_numbered)
    counts = {tok: text.count(tok) for tok in HEADER_TOKENS}
    on_lines = [(n, l) for n, l in header_numbered if "on " in l]  # CS
    return counts, on_lines

def comments37_46(numbered_lines):
    return [(n, l) for n, l in numbered_lines
            if 37 <= n <= 46 and classify_line(l) == "comment"]

def sequence_rows(numbered_lines):
    """Lines31-46 comments: verb=first token after-hash; target=2nd field if
    verb in TARGET_VERBS else '-'. Rows (line, verb, target, fields, text)."""
    rows = []
    for n, l in numbered_lines:
        if not (31 <= n <= 46) or classify_line(l) != "comment":
            continue
        toks = after_hash(l).split()
        verb = toks[0] if toks else ""
        target = toks[1] if verb in TARGET_VERBS and len(toks) > 1 else "-"
        rows.append((n, verb, target, toks, l))
    return rows

def duplicate_targets(rows):
    """Target (excluding '-') -> [line#s] where count>=2, insertion order."""
    by = {}
    for n, _v, t, _toks, _l in rows:
        if t != "-":
            by.setdefault(t, []).append(n)
    return {t: ns for t, ns in by.items() if len(ns) >= 2}

def var_scan(numbered_lines):
    """${...} via VAR_RE over lines31-46 comment texts: occ list, distinct
    insertion-order list, per-distinct Counter."""
    occ = []
    for n, l in numbered_lines:
        if 31 <= n <= 46 and classify_line(l) == "comment":
            occ.extend((n, v) for v in VAR_RE.findall(l))
    distinct = list(dict.fromkeys(v for _, v in occ))
    counts = Counter(v for _, v in occ)
    return occ, distinct, counts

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
            mut_path = SCRATCH / "fuzz13-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            numbered = list(enumerate(back, 1))
            by, counts = class_census(numbered)
            rows = sequence_rows(numbered)
            dups = duplicate_targets(rows)
            occ, distinct, vcounts = var_scan(numbered)
            bounded = sum(counts.values()) == len(back) \
                and all(v <= len(back) + 12 for v in counts.values()) \
                and len(rows) <= 16 and len(occ) <= 16 and len(distinct) <= 16 \
                and all(1 <= n <= len(back) for n, _v, _t, _tk, _l in rows)
            note = (f"classes={dict(counts)} seq_rows31-46={len(rows)} "
                    f"seq={','.join(v for _n, v, _t, _tk, _l in rows)} dups={len(dups)} "
                    f"vars_distinct={len(distinct)} bounded={bounded}")
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ13 {idx+1:02d} {QCOM_PATH} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as ex:
            violations += 1
            print(f"FUZZ13 {idx+1:02d} {op} -> VIOLATION unexpected {type(ex).__name__}: {ex}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": 12, "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW13_IMG={selected}")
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
    c["whole_by"], c["whole_counts"] = class_census(numbered)
    c["comments37_46"] = comments37_46(numbered)
    c["first37_46"] = {n: first_token_after_hash(l) for n, l in c["comments37_46"]}
    c["header_block"] = numbered[:27]
    _, c["header_counts"] = class_census(c["header_block"])
    c["header_tok_counts"], c["header_on_lines"] = header_token_counts(c["header_block"])
    c["header1_5"] = numbered[:5]
    c["verb_hits"], c["verb_non"] = commented_verb_scan(
        [(n, l) for n, l in numbered if 31 <= n <= 46])
    c["verb_counts"] = Counter(v for _, v, _ in c["verb_hits"])
    def sec_comments(lo, hi):
        return sum(1 for n, l in numbered if lo <= n <= hi and classify_line(l) == "comment")
    c["sec_header"] = sec_comments(1, 27)
    c["sec_init"] = sec_comments(31, 46)
    c["sec_prop"] = sec_comments(49, 59)
    c["sec_fs"] = sec_comments(60, len(q))
    in_named = set(range(1, 28)) | set(range(31, 47)) | set(range(49, 60)) | set(range(60, len(q) + 1))
    c["sec_leftover"] = sum(1 for n, l in numbered
                            if n not in in_named and classify_line(l) == "comment")
    c["comments41_46"] = [(n, l) for n, l in numbered
                          if 41 <= n <= 46 and classify_line(l) == "comment"]
    c["seq_rows"] = sequence_rows(numbered)
    c["verb_seq"] = ",".join(v for _n, v, _t, _tk, _l in c["seq_rows"])
    c["dup_targets"] = duplicate_targets(c["seq_rows"])
    c["target_lines"] = {}
    for n, _v, t, _tk, _l in c["seq_rows"]:
        if t != "-":
            c["target_lines"].setdefault(t, []).append(n)
    c["var_occ"], c["var_distinct"], c["var_counts"] = var_scan(numbered)
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW13_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW13_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW13_DRIFT=MATCH",
    "LOGFSNEW13_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW13_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW13_RC5=count=5 drift=MATCH table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW13_COMMENTS41-46=count=6 tokens=41:write,42:mkdir,43:mkdir,44:write,45:write,46:write method=lstrip-hash-strip-split-token1",
    "LOGFSNEW13_SEQUENCE31-46=rows=16 seq=mkdir,mount,mkdir,write,write,write,mkdir,write,write,write,write,mkdir,mkdir,write,write,write method=verb-first-token-after-hash-target-f2-if-mkdir-write-mount-else-dash",
    "LOGFSNEW13_DUP_TARGETS=distinct_targets=15 dup_rows=1 /config/usb_gadget/g1/strings/0x409/serialnumber@38,39 val38=${ro.serialno} val39=\"0123456\" method=target-f2-exact-dup-count>=2",
    "LOGFSNEW13_VARS31-46=distinct=3 occ=3 vars=${ro.serialno}:1,${ro.product.manufacturer}:1,${ro.product.model}:1 method=regex-dollar-brace-foundall",
    "LOGFSNEW13_FUZZ=cases=12 handled=12 violations=0 seed=275 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW13_VERDICT sequence=EVIDENCED-STATIC dup_serialnumber=EVIDENCED vars=EVIDENCED executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    fz = c["fuzz"]
    tok41 = ",".join(f"{n}:{first_token_after_hash(l)}" for n, l in c["comments41_46"])
    dup_strs = []
    val38 = val39 = ""
    for t, ns in c["dup_targets"].items():
        dup_strs.append(f"{t}@"+",".join(str(n) for n in ns))
        for n, _v, _t, toks, _l in c["seq_rows"]:
            if n == 38 and len(toks) > 2:
                val38 = toks[2]
            if n == 39 and len(toks) > 2:
                val39 = toks[2]
    var_str = ",".join(f"{v}:{c['var_counts'][v]}" for v in c["var_distinct"])
    lines = [
        f"LOGFSNEW13_IMG_SIZE={c['size']}",
        f"LOGFSNEW13_IMG_SHA256={c['sha']}",
        f"LOGFSNEW13_DRIFT={drift}",
        f"LOGFSNEW13_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW13_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW13_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_table'])==5 and c['rc_table'][2]==(HW_PATH,7316,222) else 'DRIFT'} table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW13_COMMENTS41-46=count={len(c['comments41_46'])} tokens={tok41} method=lstrip-hash-strip-split-token1",
        f"LOGFSNEW13_SEQUENCE31-46=rows={len(c['seq_rows'])} seq={c['verb_seq']} method=verb-first-token-after-hash-target-f2-if-mkdir-write-mount-else-dash",
        f"LOGFSNEW13_DUP_TARGETS=distinct_targets={len(c['target_lines'])} dup_rows={len(c['dup_targets'])} {' '.join(dup_strs)} val38={val38} val39={val39} method=target-f2-exact-dup-count>=2",
        f"LOGFSNEW13_VARS31-46=distinct={len(c['var_distinct'])} occ={len(c['var_occ'])} vars={var_str} method=regex-dollar-brace-foundall",
        f"LOGFSNEW13_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW13_VERDICT sequence=EVIDENCED-STATIC dup_serialnumber=EVIDENCED vars=EVIDENCED executed=NO",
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
    chk(c["rc_table"] == exp_table, f"rc5 re-derive drift vs lane7-12 {exp_table}")
    chk(dict(c["whole_counts"]) == {"trigger": 3, "comment": 49, "blank": 5, "command": 5, "other": 0}
        and dict(c["header_counts"]) == {"trigger": 0, "comment": 26, "blank": 1, "command": 0, "other": 0}
        and [t["line"] for t in c["qcom_triggers"]] == [28, 49, 60],
        f"drift vs lane11/12 whole/header classes {dict(c['whole_counts'])} header={dict(c['header_counts'])}")
    exp3746 = ["#    mkdir /config/usb_gadget/g1/strings/0x409 0770 shell shell",
        "#    write /config/usb_gadget/g1/strings/0x409/serialnumber ${ro.serialno}",
        "#    write /config/usb_gadget/g1/strings/0x409/serialnumber \"0123456\"",
        "#    write /config/usb_gadget/g1/strings/0x409/manufacturer ${ro.product.manufacturer}",
        "#    write /config/usb_gadget/g1/strings/0x409/product ${ro.product.model}",
        "#    mkdir /config/usb_gadget/g1/functions/ffs.adb",
        "#    mkdir /config/usb_gadget/g1/functions/ffs.fastboot",
        "#    write /config/usb_gadget/g1/os_desc/use 1",
        "#    write /config/usb_gadget/g1/os_desc/b_vendor_code 0x1",
        "#    write /config/usb_gadget/g1/os_desc/qw_sign \"MSFT100\""]
    exp_first = {37: "mkdir", 38: "write", 39: "write", 40: "write", 41: "write",
                 42: "mkdir", 43: "mkdir", 44: "write", 45: "write", 46: "write"}
    chk([l for _, l in c["comments37_46"]] == exp3746 and c["first37_46"] == exp_first
        and dict(Counter(exp_first.values())) == {"mkdir": 3, "write": 7},
        "comments37-46 verbatim10 + first-token-after-hash mkdir3/write7 (lane12 drift)")
    exp4146 = exp3746[4:]
    exp_seq = [(31, "mkdir", "/config"), (32, "mount", "configfs"),
        (33, "mkdir", "/config/usb_gadget/g1"),
        (34, "write", "/config/usb_gadget/g1/bcdUSB"),
        (35, "write", "/config/usb_gadget/g1/idVendor"),
        (36, "write", "/config/usb_gadget/g1/idProduct"),
        (37, "mkdir", "/config/usb_gadget/g1/strings/0x409"),
        (38, "write", "/config/usb_gadget/g1/strings/0x409/serialnumber"),
        (39, "write", "/config/usb_gadget/g1/strings/0x409/serialnumber"),
        (40, "write", "/config/usb_gadget/g1/strings/0x409/manufacturer"),
        (41, "write", "/config/usb_gadget/g1/strings/0x409/product"),
        (42, "mkdir", "/config/usb_gadget/g1/functions/ffs.adb"),
        (43, "mkdir", "/config/usb_gadget/g1/functions/ffs.fastboot"),
        (44, "write", "/config/usb_gadget/g1/os_desc/use"),
        (45, "write", "/config/usb_gadget/g1/os_desc/b_vendor_code"),
        (46, "write", "/config/usb_gadget/g1/os_desc/qw_sign")]
    EXP_SEQ_STR = "mkdir,mount,mkdir,write,write,write,mkdir,write,write,write,write,mkdir,mkdir,write,write,write"
    chk([l for _, l in c["comments41_46"]] == exp4146 and len(c["comments41_46"]) == 6,
        "comments41-46 verbatim6 drift vs lane11/12")
    chk([(n, v, t) for n, v, t, _tk, _l in c["seq_rows"]] == exp_seq and c["verb_seq"] == EXP_SEQ_STR,
        f"sequence31-46 rows16 verb/target(f2 mkdir/write/mount else -) seq={EXP_SEQ_STR}")
    row38 = next(r for r in c["seq_rows"] if r[0] == 38)
    row39 = next(r for r in c["seq_rows"] if r[0] == 39)
    chk(c["dup_targets"] == {"/config/usb_gadget/g1/strings/0x409/serialnumber": [38, 39]}
        and len(c["target_lines"]) == 15
        and row38[3][2] == "${ro.serialno}" and row39[3][2] == "\"0123456\"",
        f"dup-targets x1 serialnumber@38,39 val38={row38[3][2]} val39={row39[3][2]} distinct15")
    chk(c["var_distinct"] == ["${ro.serialno}", "${ro.product.manufacturer}", "${ro.product.model}"]
        and dict(c["var_counts"]) == {"${ro.serialno}": 1, "${ro.product.manufacturer}": 1, "${ro.product.model}": 1}
        and c["var_occ"] == [(38, "${ro.serialno}"), (40, "${ro.product.manufacturer}"), (41, "${ro.product.model}")],
        f"${{...}} vars31-46 distinct3 occ3 {c['var_occ']}")
    chk(all(c["header_tok_counts"][t] == 0 for t in HEADER_TOKENS)
        and [n for n, _ in c["header_on_lines"]] == [3, 9, 10],
        f"header1-27 CS tokens all0 {c['header_tok_counts']} on-space CS lines [3,9,10] {c['header_on_lines']}")
    exp15 = ["# Copyright (c) 2017-2018, The Linux Foundation. All rights reserved.", "#",
        "# Redistribution and use in source and binary forms, with or without",
        "# modification, are permitted provided that the following conditions are met:",
        "#     * Redistributions of source code must retain the above copyright"]
    chk([l for _, l in c["header1_5"]] == exp15, "header lines1-5 verbatim")
    exp_verbs = [(31, "mkdir"), (32, "mount"), (33, "mkdir"), (34, "write"), (35, "write"),
                 (36, "write"), (37, "mkdir"), (38, "write"), (39, "write"), (40, "write"),
                 (41, "write"), (42, "mkdir"), (43, "mkdir"), (44, "write"), (45, "write"), (46, "write")]
    chk([(n, v) for n, v, _ in c["verb_hits"]] == exp_verbs and c["verb_non"] == []
        and dict(c["verb_counts"]) == {"mkdir": 5, "mount": 1, "write": 10},
        "commented31-46 verbs x16 write10/mkdir5/mount1 symlink/setprop/chmod0 noncommand0")
    chk(c["sec_header"] == 26 and c["sec_init"] == 16 and c["sec_prop"] == 7 and c["sec_fs"] == 0
        and c["sec_header"] + c["sec_init"] + c["sec_prop"] + c["sec_fs"] == 49
        and c["whole_counts"]["comment"] == 49 and c["sec_leftover"] == 0,
        "reconcile header26+init16+prop7+fs0=49 whole leftover0")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz13 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    numbered = list(enumerate(c["qcom_lines"], 1))
    brows = sequence_rows(numbered)
    chk(",".join(v for _n, v, _t, _tk, _l in brows) == EXP_SEQ_STR,
        "fuzz baseline task2 verb-sequence reproduces verbatim")
    print("RC5_TABLE path:bytes:lines(splitlines):")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} bytes={s} lines={n}")
    print("COMMENTS37-46 verbatim + first-token-after-hash (lstrip-#-strip-split-token1):")
    for n, l in c["comments37_46"]:
        print(f" {QCOM_PATH}:{n} first={c['first37_46'][n]}: {l}")
    print("HEADER_LINES1-5 verbatim:")
    for n, l in c["header1_5"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print(f"HEADER_TOKEN_CENSUS lines1-27 case-sensitive substr counts in joined text: {c['header_tok_counts']}")
    print(f"HEADER_ON_SPACE_CS lines containing 'on ' (CS): count={len(c['header_on_lines'])} {c['header_on_lines']}")
    print("COMMENTED_VERBS31-46 after-hash-strip regex-caret-verb-boundary (evidence only, no execution claim):")
    for n, v, l in c["verb_hits"]:
        print(f" {QCOM_PATH}:{n} verb={v}: {l}")
    print(f"COMMENTED_NONCOMMAND_LINES31-46 count={len(c['verb_non'])} {c['verb_non']}")
    print("COMMENTS41-46 verbatim numbered:")
    for n, l in c["comments41_46"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print("SEQUENCE31-46 table method=verb-first-token-after-hash(lstrip-#-strip-split0) target=f2-if-verb-in-mkdir/write/mount-else-dash (evidence only, no execution claim):")
    for n, v, t, toks, l in c["seq_rows"]:
        print(f" {QCOM_PATH}:{n} verb={v} target={t} fields={len(toks)}: {l}")
    print(f"VERB_SEQUENCE31-46={c['verb_seq']}")
    print(f"DUP_TARGETS distinct={len(c['target_lines'])} dup_rows={c['dup_targets']}")
    for t, ns in c["dup_targets"].items():
        for n in ns:
            _n, v, _t, toks, l = next(r for r in c["seq_rows"] if r[0] == n)
            print(f" dup {t} @{n} verb={v} f3={toks[2] if len(toks)>2 else ''!r}: {l}")
    print("VARS31-46 regex-dollar-brace-foundall occurrences:")
    for n, v in c["var_occ"]:
        print(f" {QCOM_PATH}:{n} var={v}")
    print(f"VAR_DISTINCT count={len(c['var_distinct'])} {c['var_distinct']} counts={dict(c['var_counts'])}")
    print(f"RECONCILE whole={c['whole_counts']['comment']} header1-27={c['sec_header']} init31-46={c['sec_init']} prop49-59={c['sec_prop']} fs60-62={c['sec_fs']} sum={c['sec_header']+c['sec_init']+c['sec_prop']+c['sec_fs']} leftover_outside_named_sections={c['sec_leftover']}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW13_RC5=count=5", "LOGFSNEW13_RC5=count=6", 1)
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
