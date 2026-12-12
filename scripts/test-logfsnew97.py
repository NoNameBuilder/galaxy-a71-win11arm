#!/usr/bin/env python3
"""LOGFSNEW97 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew96.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc5 splitlines table
(lane11 hw7316/222), classify_line lane11-96, slice132_163 lane20,
substr_census lane24 'mkdir', scratch mutator (Random seed, <=12, <=2s,
bounded, --seed rc1).
Tasks: block132-163 recount, line223-EOF recheck (lines222, index223),
line222 tokens3/command/state recheck, line210 verbatim + token/adbd
counts, line209 tokens0/blank recheck.
Tasks: ${name} var census rc5 regex \\$\\{([A-Za-z0-9_.]+)\\} occ+distinct+
union, ro.boot.usbcontroller substring vs exact-var occ + bare lines (line
contains substr and no '${'), property triggers stripped-startswith
'on property:' per file (commented '#on property:' qcom52 excluded).
Fuzz Random(0x16D) 12 mutations across rc5 into trigger/var extractors.
Scratch tmp/phase-logfsnew97/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew97"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x16D
VAR_NAME_RE = re.compile(r"\$\{([A-Za-z0-9_.]+)\}")
USB_NEEDLE = "ro.boot.usbcontroller"
USB_VAR_NEEDLE = "${ro.boot.usbcontroller}"
BOOTDEVICE_NEEDLE = "${ro.boot.bootdevice}"
BD_NEEDLE = "bootdevice"
RC_SHORT = {"init.recovery.qcom.rc": "qcom",
            "system/etc/init/android.hardware.health-service.samsung-recovery.rc": "samsung",
            "system/etc/init/hw/init.rc": "hw",
            "system/etc/init/servicemanager.recovery.rc": "servicemanager",
            "system/etc/ueventd.rc": "ueventd"}
TARGET_VERBS = ("mkdir", "write", "mount")
VAR_RE = re.compile(r"\$\{[^}]*\}")
G1_BASE = "/config/usb_gadget/g1"
MODE_RE = re.compile(r"^0[0-9]+$")
HEX_RE = re.compile(r"^0x[0-9a-fA-F]+$")
VAR_F3_RE = re.compile(r"^\$\{[^}]*\}$")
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

def find_img():  # basis: test-logfsnew96.py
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

def subtree_class(target):
    """Prefix after G1_BASE on field2 target: exact base=root; base+'/strings/'
    prefix=strings; base+'/functions/' prefix=functions; else other. Mount32
    field2='configfs' (fs-type token) -> other; its /config is field4, not f2."""
    if target == G1_BASE:
        return "root"
    if target.startswith(G1_BASE + "/strings/"):
        return "strings"
    if target.startswith(G1_BASE + "/functions/"):
        return "functions"
    return "other"

def subtree_census(rows):
    by, counts = {}, Counter()
    for n, _v, t, _tk, _l in rows:
        cls = subtree_class(t)
        by.setdefault(cls, []).append(n)
        counts[cls] += 1
    return by, counts

def mkdir_scan(rows):
    """Mkdir rows: (line, fields, mode_tok_or_None, mode_present, shell_count, text).
    Mode present iff field3 (index2) matches ^0[0-9]+$."""
    out = []
    for n, v, _t, toks, l in rows:
        if v != "mkdir":
            continue
        mode = toks[2] if len(toks) > 2 and MODE_RE.match(toks[2]) else None
        out.append((n, toks, mode, toks.count("shell"), l))
    return out

def write_value_scan(rows):
    """Write rows 3rd token classes priority var>quoted>hex>other (disjoint):
    var ^\\$\\{[^}]*\\}$; quoted len>=2 starts+ends '\"'; hex ^0x[0-9a-fA-F]+$."""
    out = []
    for n, v, _t, toks, _l in rows:
        if v != "write":
            continue
        val = toks[2] if len(toks) > 2 else ""
        if VAR_F3_RE.match(val):
            cls = "var"
        elif len(val) >= 2 and val[0] == '"' and val[-1] == '"':
            cls = "quoted"
        elif HEX_RE.match(val):
            cls = "hex"
        else:
            cls = "other"
        out.append((n, val, cls))
    return out, Counter(cls for _n, _v, cls in out)

def last_component(target):
    """Target rstrip('/').split('/')[-1] ('' if empty)."""
    return target.rstrip("/").split("/")[-1] if target else ""

def comment_field_rows(numbered_lines):
    """Lines31-46 comments: (line, verb, f2_target, f3_or_dash, fields_n, text)."""
    out = []
    for n, l in numbered_lines:
        if 31 <= n <= 46 and classify_line(l) == "comment":
            toks = after_hash(l).split()
            out.append((n, toks[0] if toks else "",
                        toks[1] if len(toks) > 1 else "-",
                        toks[2] if len(toks) > 2 else "-", len(toks), l))
    return out

def strings_scan(field_rows):
    """37-41 rows: (line, verb, target, last_component, f3, text)."""
    return [(n, v, t, last_component(t), f3, l)
            for n, v, t, f3, _fc, l in field_rows if 37 <= n <= 41]

def functions_scan(field_rows, mkdir_rows):
    """42-43: (line, suffix_after_functions_slash, mode_or_None, fields, text)."""
    modes = {n: m for n, _tk, m, _s, _l in mkdir_rows}
    out = []
    for n, _v, t, _f3, fc, l in field_rows:
        if 42 <= n <= 43:
            suf = t.split("/functions/", 1)[1] if "/functions/" in t else ""
            out.append((n, suf, modes.get(n), fc, l))
    return out

def hex_mapping(write_vals):
    """All hex-class write rows: [(line, value)] in file order."""
    return [(n, v) for n, v, cls in write_vals if cls == "hex"]

def command_rows(numbered_lines):
    """Lane11 classify == 'command' (indented non-comment; trigger/comment/
    blank priority first): (line, verb=f1, fields_list, text)."""
    out = []
    for n, l in numbered_lines:
        if classify_line(l) == "command":
            toks = l.split()
            out.append((n, toks[0] if toks else "", toks, l))
    return out

def block_of(n):
    if 29 <= n <= 48:
        return "init29-48"
    if 49 <= n <= 59:
        return "prop49-59"
    if n >= 60:
        return "fs60-62"
    return "other"

def bootdevice_scan(numbered_lines):
    """Substring count of BOOTDEVICE_NEEDLE over ALL lines incl comments:
    total occ + [(line, per-line count, text)]."""
    hits = [(n, l.count(BOOTDEVICE_NEEDLE), l) for n, l in numbered_lines
            if BOOTDEVICE_NEEDLE in l]
    return sum(c for _n, c, _l in hits), hits

def bootdevice_census_one(lines):
    """CS substring occ per line summed: bd='bootdevice', var='${ro.boot.
    bootdevice}' exact, bare=bd-var. Hits (line, class, bd_per_line, text)."""
    bd = sum(l.count(BD_NEEDLE) for l in lines)
    var = sum(l.count(BOOTDEVICE_NEEDLE) for l in lines)
    hits = [(i + 1, classify_line(l), l.count(BD_NEEDLE), l)
            for i, l in enumerate(lines) if BD_NEEDLE in l]
    return bd, var, bd - var, hits

def bootdevice_census_rc5(rc_texts):
    """[(path, bd, var, bare, hits)] in rc_texts insertion (=cpio rc5) order."""
    return [(p, *bootdevice_census_one(rc_texts[p])) for p in rc_texts]

def var_census_one(lines):
    """VAR_NAME_RE findall per line: occ [(line,name)], distinct insertion
    order, per-name Counter."""
    occ = [(i + 1, m) for i, l in enumerate(lines) for m in VAR_NAME_RE.findall(l)]
    distinct = list(dict.fromkeys(n for _ln, n in occ))
    return occ, distinct, Counter(n for _ln, n in occ)

def var_census_rc5(rc_texts):
    """[(path, occ, distinct, counts)] rc5 order + union distinct insertion
    order across files."""
    rows, union = [], []
    for p in rc_texts:
        occ, distinct, counts = var_census_one(rc_texts[p])
        rows.append((p, occ, distinct, counts))
        for d in distinct:
            if d not in union:
                union.append(d)
    return rows, union

def usbcontroller_scan(lines):
    """substr occ=sum count('ro.boot.usbcontroller'); exact var occ=sum count
    ('${ro.boot.usbcontroller}'); bare lines = substr in line and '${' not in
    line: [(line,text)]."""
    substr = sum(l.count(USB_NEEDLE) for l in lines)
    exact = sum(l.count(USB_VAR_NEEDLE) for l in lines)
    usb_lines = [(i + 1, l) for i, l in enumerate(lines) if USB_NEEDLE in l]
    bare = [(n, l) for n, l in usb_lines if "${" not in l]
    return substr, exact, usb_lines, bare

def property_triggers(lines):
    """Stripped startswith 'on property:': [(line,text)] (commented '#on ...'
    excluded by strip-startswith test)."""
    return [(i + 1, l) for i, l in enumerate(lines) if l.strip().startswith("on property:")]

def property_name_segment(text):
    """Between 'on property:' and first '=' or EOL, stripped."""
    rest = text.strip()[len("on property:"):]
    return rest.split("=", 1)[0].strip() if "=" in rest else rest.strip()

def hw_trigger_detail(lines):
    """[(line, pname_segment, text)] for stripped-startswith 'on property:'."""
    return [(n, property_name_segment(l), l) for n, l in property_triggers(lines)]

def qcom_block49(q_lines):
    """Block from trigger@49 to next trigger/EOF (lines49-62 here):
    ([(line,class,text)], Counter) via lane11 classify_line."""
    if len(q_lines) < 49:
        return [], Counter()
    trigs = [t["line"] for t in extract_on_triggers(q_lines) if t["line"] > 49]
    end = (trigs[0] - 1) if trigs else len(q_lines)
    end = max(end, 62) if len(q_lines) >= 62 else end
    rows = [(n, classify_line(q_lines[n - 1]), q_lines[n - 1])
            for n in range(49, end + 1)]
    return rows, Counter(cls for _n, cls, _l in rows)

def usbconfig_triggers(lines):
    """hw_trigger_detail filtered pname=='sys.usb.config'."""
    return [r for r in hw_trigger_detail(lines) if r[1] == "sys.usb.config"]

def slice132_163(lines):
    """Lines132-163 inclusive (to line before property-trigger@164):
    ([(line,class,text)], Counter) lane11 classify_line."""
    rows = [(n, classify_line(lines[n - 1]), lines[n - 1])
            for n in range(132, min(163, len(lines)) + 1)] if len(lines) >= 132 else []
    return rows, Counter(cls for _n, cls, _l in rows)

def usbconfig_var_vs_substr(lines):
    """exact_var=sum count('${sys.usb.config}'); substr=sum count
    ('sys.usb.config') (incl inside '${...}' and 'sys.usb.configfs');
    top1_var_lines=[line] for var 'sys.usb.config' from var_census_one."""
    occ, _d, _ct = var_census_one(lines)
    return (sum(l.count("${sys.usb.config}") for l in lines),
            sum(l.count("sys.usb.config") for l in lines),
            [n for n, nm in occ if nm == "sys.usb.config"])

def on_lines_in_slice(slice_rows):
    """Stripped startswith 'on ': [(line,text)]; subset 'on property:'."""
    on_rows = [(n, l) for n, _cls, l in slice_rows if l.strip().startswith("on ")]
    onprop = [(n, l) for n, l in on_rows if l.strip().startswith("on property:")]
    return on_rows, onprop

def command_verbs(cmd_rows):
    """First whitespace token per command: distinct insertion order + Counter."""
    verbs = [l.split()[0] if l.split() else "" for _n, l in cmd_rows]
    return list(dict.fromkeys(verbs)), Counter(verbs)

def top1_gaps(line_nums):
    """Consecutive diffs + (max_gap, (a,b)) or (0,())."""
    gaps = [b - a for a, b in zip(line_nums, line_nums[1:])]
    if not gaps:
        return gaps, (0, ())
    i = gaps.index(max(gaps))
    return gaps, (gaps[i], (line_nums[i], line_nums[i + 1]))

def raw_usbconfig_decomp(lines):
    """Raw-line = contains 'sys.usb.config': raw_lines [(line,text)];
    notvar = raw lines without exact '${sys.usb.config}'."""
    raw = [(i + 1, l) for i, l in enumerate(lines) if "sys.usb.config" in l]
    notvar = [(n, l) for n, l in raw if "${sys.usb.config}" not in l]
    return raw, notvar

def second_token(text):
    """Whitespace-split token index1 ('' if absent)."""
    toks = text.split()
    return toks[1] if len(toks) > 1 else ""

def cmds_by_verb(cmd_rows, verb):
    """[(line, token2, text)] where first whitespace token == verb."""
    return [(n, second_token(l), l) for n, l in cmd_rows
            if verb and l.split()[:1] == [verb]]

def configfs_census(lines):
    """CS substring 'configfs': ([(line,text) containing], total occ)."""
    hits = [(i + 1, l) for i, l in enumerate(lines) if "configfs" in l]
    return hits, sum(l.count("configfs") for _n, l in hits)

def substr_census(lines, needle):
    """CS substring: ([(line,text) containing], total occ sum per-line count)."""
    hits = [(i + 1, l) for i, l in enumerate(lines) if needle in l]
    return hits, sum(l.count(needle) for _n, l in hits)

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    ops = ("delete", "duplicate", "swap")
    results, violations = [], 0
    for idx in range(12):
        op = ops[idx % 3]
        tpath = c["rc_paths"][idx % len(c["rc_paths"])]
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
            mut_path = SCRATCH / "fuzz97-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            numbered = list(enumerate(back, 1))
            by, counts = class_census(numbered)
            vocc, vdistinct, vcounts = var_census_one(back)
            htrig = hw_trigger_detail(back)
            pnames = list(dict.fromkeys(p for _n, p, _l in htrig))
            uctrig = usbconfig_triggers(back)
            uvar, usub, utop1 = usbconfig_var_vs_substr(back)
            _onr, _onp = on_lines_in_slice(
                [(n, classify_line(l), l) for n, l in enumerate(back, 1)][131:163]) \
                if len(back) >= 132 else ([], [])
            _gaps, _largest = top1_gaps(utop1)
            _raw, _notvar = raw_usbconfig_decomp(back)
            _srows, _scounts = slice132_163(back)
            _scmds = [(n, l) for n, cls, l in _srows if cls == "command"]
            _mounts = cmds_by_verb(_scmds, "mount")
            _writes = cmds_by_verb(_scmds, "write")
            _cf_hits, _cf_occ = configfs_census(back)
            _ug_hits, _ug_occ = substr_census(back, "usb_gadget")
            _iv_hits, _iv_occ = substr_census(back, "idVendor")
            _ip_hits, _ip_occ = substr_census(back, "idProduct")
            _mk_hits, _mk_occ = substr_census(back, "mkdir")
            bounded = sum(counts.values()) == len(back) \
                and all(v <= len(back) + 12 for v in counts.values()) \
                and len(vocc) <= len(back) + 12 and len(vdistinct) <= len(vocc) + 12 \
                and len(htrig) <= len(back) + 12 and len(pnames) <= len(htrig) + 12 \
                and len(uctrig) <= len(htrig) + 12 \
                and uvar <= usub <= 3 * (len(back) + 12) and len(utop1) <= len(back) + 12 \
                and len(_onr) <= 32 and len(_onp) <= len(_onr) \
                and len(_gaps) == max(0, len(utop1) - 1) and len(_raw) <= len(back) + 12 \
                and len(_notvar) <= len(_raw) \
                and len(_mounts) <= len(_scmds) and len(_writes) <= len(_scmds) \
                and len(_cf_hits) <= len(back) + 12 and _cf_occ <= 3 * (len(back) + 12) \
                and len(_ug_hits) <= len(back) + 12 and len(_iv_hits) <= len(_ug_hits) + 12 \
                and len(_ip_hits) <= len(back) + 12 and len(_mk_hits) <= len(back) + 12 \
                and sum(_scounts.values()) == len(_srows) \
                and all(1 <= n <= len(back) for n, _nm in vocc) \
                and all(1 <= n <= len(back) for n, _p, _l in htrig) \
                and all(len(p) <= 80 for p in pnames)
            note = (f"classes={dict(counts)} var_occ={len(vocc)} var_distinct={len(vdistinct)} "
                    f"prop_triggers={len(htrig)} usbconfig_triggers={len(uctrig)} "
                    f"usb_var={uvar} usb_substr={usub} on_block={len(_onr)} onprop_block={len(_onp)} "
                    f"gaps={_gaps} raw_lines={len(_raw)} raw_notvar={len(_notvar)} "
                    f"block_cmds={len(_scmds)} mounts={len(_mounts)} writes={len(_writes)} "
                    f"configfs_lines={len(_cf_hits)} configfs_occ={_cf_occ} "
                    f"usb_gadget_lines={len(_ug_hits)} idVendor_lines={len(_iv_hits)} idProduct_lines={len(_ip_hits)} "
                    f"mkdir_lines={len(_mk_hits)} bounded={bounded}")
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ97 {idx+1:02d} {tpath} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as ex:
            violations += 1
            print(f"FUZZ97 {idx+1:02d} {op} -> VIOLATION unexpected {type(ex).__name__}: {ex}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": 12, "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW97_IMG={selected}")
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
    c["comments43_46"] = [(n, l) for n, l in numbered
                          if 43 <= n <= 46 and classify_line(l) == "comment"]
    c["subtree_by"], c["subtree_counts"] = subtree_census(c["seq_rows"])
    c["mkdir_rows"] = mkdir_scan(c["seq_rows"])
    c["write_vals"], c["write_val_counts"] = write_value_scan(c["seq_rows"])
    c["field_rows"] = comment_field_rows(numbered)
    c["lines44_46"] = [(n, l) for n, l in numbered
                       if 44 <= n <= 46 and classify_line(l) == "comment"]
    wv_by_line = {n: (v, cls) for n, v, cls in c["write_vals"]}
    c["l44_46_detail"] = [(n, next(v for nn, v, _t, _tk, _l in c["seq_rows"] if nn == n),
                          next(t for nn, _v, t, _tk, _l in c["seq_rows"] if nn == n),
                          wv_by_line[n][0], wv_by_line[n][1], l)
                         for n, l in c["lines44_46"]]
    c["strings37_41"] = strings_scan(c["field_rows"])
    c["functions42_43"] = functions_scan(c["field_rows"], c["mkdir_rows"])
    c["hex_map"] = hex_mapping(c["write_vals"])
    c["cmd_rows"] = command_rows(numbered)
    c["cmd_blocks"] = Counter(block_of(n) for n, _v, _tk, _l in c["cmd_rows"])
    c["bd_total"], c["bd_hits"] = bootdevice_scan(numbered)
    c["bd_census"] = bootdevice_census_rc5(c["rc_texts"])
    c["var_rows"], c["var_union"] = var_census_rc5(c["rc_texts"])
    c["usb_rows"] = [(p, *usbcontroller_scan(c["rc_texts"][p])) for p in c["rc_paths"]]
    c["prop_rows"] = [(p, property_triggers(c["rc_texts"][p])) for p in c["rc_paths"]]
    c["hw_lines"] = c["rc_texts"].get(HW_PATH, [])
    c["hw_triggers"] = hw_trigger_detail(c["hw_lines"])
    c["hw_pnames"] = list(dict.fromkeys(p for _n, p, _l in c["hw_triggers"]))
    _hw_var = next((r for r in c["var_rows"] if r[0] == HW_PATH), None)
    c["hw_var_distinct"] = _hw_var[2] if _hw_var else []
    c["hw_var_counts"] = _hw_var[3] if _hw_var else Counter()
    _q_var = next((r for r in c["var_rows"] if r[0] == QCOM_PATH), None)
    _q_set = set(_q_var[2]) if _q_var else set()
    c["var_overlap_qcom"] = [nm for nm in c["hw_var_distinct"] if nm in _q_set]
    c["hw_var_top3"] = [(nm, cnt) for nm, cnt in c["hw_var_counts"].most_common(3)]
    c["qblock49_rows"], c["qblock49_counts"] = qcom_block49(q)
    c["usbconfig_triggers"] = usbconfig_triggers(c["hw_lines"])
    c["slice132_rows"], c["slice132_counts"] = slice132_163(c["hw_lines"])
    c["slice132_cmds"] = [(n, l) for n, cls, l in c["slice132_rows"] if cls == "command"]
    _uv, _us, _ut = usbconfig_var_vs_substr(c["hw_lines"])
    c["usb_var_exact"], c["usb_substr_raw"], c["top1_var_lines"] = _uv, _us, _ut
    c["on_block"], c["onprop_block"] = on_lines_in_slice(c["slice132_rows"])
    c["cmd_verbs_distinct"], c["cmd_verbs_counts"] = command_verbs(c["slice132_cmds"])
    c["top1_texts"] = [(n, c["hw_lines"][n - 1]) for n in c["top1_var_lines"]
                       if 1 <= n <= len(c["hw_lines"])]
    c["top1_gaps"], c["top1_largest"] = top1_gaps(c["top1_var_lines"])
    c["raw_lines"], c["raw_notvar"] = raw_usbconfig_decomp(c["hw_lines"])
    c["on_detail_135_150_157"] = [(n, second_token(l), l) for n, l in c["on_block"]
                                  if n in (135, 150, 157)]
    c["mounts_block"] = cmds_by_verb(c["slice132_cmds"], "mount")
    c["writes_block"] = cmds_by_verb(c["slice132_cmds"], "write")
    c["write138_text"] = c["hw_lines"][137] if len(c["hw_lines"]) > 137 else ""
    c["write138_toks"] = c["write138_text"].split()
    c["configfs_hits"], c["configfs_occ"] = configfs_census(c["hw_lines"])
    c["usb_gadget_hits"], c["usb_gadget_occ"] = substr_census(c["hw_lines"], "usb_gadget")
    c["idvendor_hits"], c["idvendor_occ"] = substr_census(c["hw_lines"], "idVendor")
    c["idproduct_hits"], c["idproduct_occ"] = substr_census(c["hw_lines"], "idProduct")
    c["hw_l139"] = c["hw_lines"][138] if len(c["hw_lines"]) > 138 else ""
    c["hw_l151"] = c["hw_lines"][150] if len(c["hw_lines"]) > 150 else ""
    c["hw_l152"] = c["hw_lines"][151] if len(c["hw_lines"]) > 151 else ""
    c["hw_l138"] = c["hw_lines"][137] if len(c["hw_lines"]) > 137 else ""
    c["hw_l140"] = c["hw_lines"][139] if len(c["hw_lines"]) > 139 else ""
    c["mkdir_hits"], c["mkdir_occ"] = substr_census(c["hw_lines"], "mkdir")
    c["hw_l158"] = c["hw_lines"][157] if len(c["hw_lines"]) > 157 else ""
    c["hw_l159"] = c["hw_lines"][158] if len(c["hw_lines"]) > 158 else ""
    c["mkdir_block_subset"] = [n for n, _l in c["mkdir_hits"] if 132 <= n <= 163]
    c["hw_l160"] = c["hw_lines"][159] if len(c["hw_lines"]) > 159 else ""
    c["hw_l141"] = c["hw_lines"][140] if len(c["hw_lines"]) > 140 else ""
    c["hw_l161"] = c["hw_lines"][160] if len(c["hw_lines"]) > 160 else ""
    c["hw_l142"] = c["hw_lines"][141] if len(c["hw_lines"]) > 141 else ""
    c["hw_l162"] = c["hw_lines"][161] if len(c["hw_lines"]) > 161 else ""
    c["hw_l143"] = c["hw_lines"][142] if len(c["hw_lines"]) > 142 else ""
    c["hw_l163"] = c["hw_lines"][162] if len(c["hw_lines"]) > 162 else ""
    c["hw_l144"] = c["hw_lines"][143] if len(c["hw_lines"]) > 143 else ""
    c["hw_l164"] = c["hw_lines"][163] if len(c["hw_lines"]) > 163 else ""
    c["hw_l145"] = c["hw_lines"][144] if len(c["hw_lines"]) > 144 else ""
    c["hw_l146"] = c["hw_lines"][145] if len(c["hw_lines"]) > 145 else ""
    c["hw_l165"] = c["hw_lines"][164] if len(c["hw_lines"]) > 164 else ""
    c["hw_l166"] = c["hw_lines"][165] if len(c["hw_lines"]) > 165 else ""
    c["hw_l147"] = c["hw_lines"][146] if len(c["hw_lines"]) > 146 else ""
    c["hw_l167"] = c["hw_lines"][166] if len(c["hw_lines"]) > 166 else ""
    c["hw_l148"] = c["hw_lines"][147] if len(c["hw_lines"]) > 147 else ""
    c["hw_l168"] = c["hw_lines"][167] if len(c["hw_lines"]) > 167 else ""
    c["hw_l149"] = c["hw_lines"][148] if len(c["hw_lines"]) > 148 else ""
    c["hw_l169"] = c["hw_lines"][168] if len(c["hw_lines"]) > 168 else ""
    c["hw_l150"] = c["hw_lines"][149] if len(c["hw_lines"]) > 149 else ""
    c["hw_l170"] = c["hw_lines"][169] if len(c["hw_lines"]) > 169 else ""
    c["hw_l151x"] = c["hw_lines"][150] if len(c["hw_lines"]) > 150 else ""
    c["hw_l171"] = c["hw_lines"][170] if len(c["hw_lines"]) > 170 else ""
    c["hw_l172"] = c["hw_lines"][171] if len(c["hw_lines"]) > 171 else ""
    c["hw_l153"] = c["hw_lines"][152] if len(c["hw_lines"]) > 152 else ""
    c["hw_l173"] = c["hw_lines"][172] if len(c["hw_lines"]) > 172 else ""
    c["hw_l154"] = c["hw_lines"][153] if len(c["hw_lines"]) > 153 else ""
    c["hw_l174"] = c["hw_lines"][173] if len(c["hw_lines"]) > 173 else ""
    c["hw_l155"] = c["hw_lines"][154] if len(c["hw_lines"]) > 154 else ""
    c["hw_l175"] = c["hw_lines"][174] if len(c["hw_lines"]) > 174 else ""
    c["hw_l156"] = c["hw_lines"][155] if len(c["hw_lines"]) > 155 else ""
    c["hw_l176"] = c["hw_lines"][175] if len(c["hw_lines"]) > 175 else ""
    c["hw_l177"] = c["hw_lines"][176] if len(c["hw_lines"]) > 176 else ""
    c["hw_l178"] = c["hw_lines"][177] if len(c["hw_lines"]) > 177 else ""
    c["hw_l179"] = c["hw_lines"][178] if len(c["hw_lines"]) > 178 else ""
    c["hw_l180"] = c["hw_lines"][179] if len(c["hw_lines"]) > 179 else ""
    c["hw_l181"] = c["hw_lines"][180] if len(c["hw_lines"]) > 180 else ""
    c["hw_l182"] = c["hw_lines"][181] if len(c["hw_lines"]) > 181 else ""
    c["hw_l183"] = c["hw_lines"][182] if len(c["hw_lines"]) > 182 else ""
    c["hw_l184"] = c["hw_lines"][183] if len(c["hw_lines"]) > 183 else ""
    c["hw_l185"] = c["hw_lines"][184] if len(c["hw_lines"]) > 184 else ""
    c["hw_l186"] = c["hw_lines"][185] if len(c["hw_lines"]) > 185 else ""
    c["hw_l187"] = c["hw_lines"][186] if len(c["hw_lines"]) > 186 else ""
    c["hw_l188"] = c["hw_lines"][187] if len(c["hw_lines"]) > 187 else ""
    c["hw_l189"] = c["hw_lines"][188] if len(c["hw_lines"]) > 188 else ""
    c["hw_l190"] = c["hw_lines"][189] if len(c["hw_lines"]) > 189 else ""
    c["hw_l191"] = c["hw_lines"][190] if len(c["hw_lines"]) > 190 else ""
    c["hw_l192"] = c["hw_lines"][191] if len(c["hw_lines"]) > 191 else ""
    c["hw_l193"] = c["hw_lines"][192] if len(c["hw_lines"]) > 192 else ""
    c["hw_l194"] = c["hw_lines"][193] if len(c["hw_lines"]) > 193 else ""
    c["hw_l195"] = c["hw_lines"][194] if len(c["hw_lines"]) > 194 else ""
    c["hw_l196"] = c["hw_lines"][195] if len(c["hw_lines"]) > 195 else ""
    c["hw_l197"] = c["hw_lines"][196] if len(c["hw_lines"]) > 196 else ""
    c["hw_l198"] = c["hw_lines"][197] if len(c["hw_lines"]) > 197 else ""
    c["hw_l199"] = c["hw_lines"][198] if len(c["hw_lines"]) > 198 else ""
    c["hw_l182"] = c["hw_lines"][181] if len(c["hw_lines"]) > 181 else ""
    c["hw_l200"] = c["hw_lines"][199] if len(c["hw_lines"]) > 199 else ""
    c["hw_l201"] = c["hw_lines"][200] if len(c["hw_lines"]) > 200 else ""
    c["hw_l202"] = c["hw_lines"][201] if len(c["hw_lines"]) > 201 else ""
    c["hw_l203"] = c["hw_lines"][202] if len(c["hw_lines"]) > 202 else ""
    c["hw_l204"] = c["hw_lines"][203] if len(c["hw_lines"]) > 203 else ""
    c["hw_l205"] = c["hw_lines"][204] if len(c["hw_lines"]) > 204 else ""
    c["hw_l206"] = c["hw_lines"][205] if len(c["hw_lines"]) > 205 else ""
    c["hw_l207"] = c["hw_lines"][206] if len(c["hw_lines"]) > 206 else ""
    c["hw_l208"] = c["hw_lines"][207] if len(c["hw_lines"]) > 207 else ""
    c["hw_l209"] = c["hw_lines"][208] if len(c["hw_lines"]) > 208 else ""
    c["hw_l210"] = c["hw_lines"][209] if len(c["hw_lines"]) > 209 else ""
    c["hw_l211"] = c["hw_lines"][210] if len(c["hw_lines"]) > 210 else ""
    c["hw_l212"] = c["hw_lines"][211] if len(c["hw_lines"]) > 211 else ""
    c["hw_l213"] = c["hw_lines"][212] if len(c["hw_lines"]) > 212 else ""
    c["hw_l214"] = c["hw_lines"][213] if len(c["hw_lines"]) > 213 else ""
    c["hw_l215"] = c["hw_lines"][214] if len(c["hw_lines"]) > 214 else ""
    c["hw_l216"] = c["hw_lines"][215] if len(c["hw_lines"]) > 215 else ""
    c["hw_l217"] = c["hw_lines"][216] if len(c["hw_lines"]) > 216 else ""
    c["hw_l218"] = c["hw_lines"][217] if len(c["hw_lines"]) > 217 else ""
    c["hw_l219"] = c["hw_lines"][218] if len(c["hw_lines"]) > 218 else ""
    c["hw_l220"] = c["hw_lines"][219] if len(c["hw_lines"]) > 219 else ""
    c["hw_l221"] = c["hw_lines"][220] if len(c["hw_lines"]) > 220 else ""
    c["hw_l222"] = c["hw_lines"][221] if len(c["hw_lines"]) > 221 else ""
    c["hw_l223"] = c["hw_lines"][222] if len(c["hw_lines"]) > 222 else ""
    c["configfs0_hits"], c["configfs0_occ"] = substr_census(c["hw_lines"], "sys.usb.configfs=0")
    c["hw_l157"] = c["hw_lines"][156] if len(c["hw_lines"]) > 156 else ""
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW97_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW97_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW97_DRIFT=MATCH",
    "LOGFSNEW97_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW97_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW97_RC5=count=5 drift=MATCH table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW97_SEQUENCE31-46=rows=16 drift=MATCH seq=mkdir,mount,mkdir,write,write,write,mkdir,write,write,write,write,mkdir,mkdir,write,write,write method=verb-first-token-after-hash-target-f2",
    "LOGFSNEW97_LINES44-46=count=3 44=write:/config/usb_gadget/g1/os_desc/use=1:other,45=write:/config/usb_gadget/g1/os_desc/b_vendor_code=0x1:hex,46=write:/config/usb_gadget/g1/os_desc/qw_sign=\"MSFT100\":quoted method=verb-f1-target-f2-value-f3-lane14class",
    "LOGFSNEW97_STRINGS37-41=count=5 distinct_targets=4 distinct_last=4 last=0x409,serialnumber,manufacturer,product dup=serialnumber@38,39 method=f2-target-last-slash-component",
    "LOGFSNEW97_FUNCTIONS42-43=suffixes=ffs.adb,ffs.fastboot mode_present=0@none fields=42:2,43:2 drift=MATCH method=after-functions-slash+mkdir-f3-mode",
    "LOGFSNEW97_ROOT_OTHER33-36=fields=33:5,34:3,35:3,36:3 hex_map=34:0x0200,35:0x18d1,36:0xd001,45:0x1 method=split-field-count+write-f3-hex",
    "LOGFSNEW97_SUBTREE31-46=root:1,strings:5,functions:2,other:8 sum=16 root@33 strings@37,38,39,40,41 functions@42,43 other@31,32,34,35,36,44,45,46 mount32f2=configfs:other method=prefix-after-g1-on-f2-target",
    "LOGFSNEW97_MKDIR=count=5 mode_present=2@33:0770,37:0770 mode_absent=3 fields=31:2,33:5,37:5,42:2,43:2 shell_tokens=4 method=split-f3-regex-caret0digits",
    "LOGFSNEW97_WRITE_VALUES=count=10 var:3,quoted:2,hex:4,other:1 hex_values=0x0200,0x18d1,0xd001,0x1 other@44:1 method=f3-var-brace|quoted|hex0x|other",
    "LOGFSNEW97_COMMANDS=count=5 lines=29,47,50,61,62 drift=MATCH blocks=init29-48:2,prop49-59:1,fs60-62:2 method=lane11-indented-noncomment",
    "LOGFSNEW97_FIELDS=29:write/3,47:setprop/3,50:setprop/3,61:wait/2,62:symlink/3 method=whitespace-split-field-count",
    "LOGFSNEW97_WAIT61=fields=2 f2=/dev/block/platform/soc/${ro.boot.bootdevice} method=whitespace-split-token2",
    "LOGFSNEW97_BOOTDEVICE_VAR=occ=2 lines=61:1,62:1 commented=0 method=substring-count-all-lines-incl-comments",
    "LOGFSNEW97_VALUES=write29=200:plain,setprop47=1:plain,setprop50=${ro.boot.usbcontroller}:var method=f3plus-join-space",
    "LOGFSNEW97_BOOTDEVICE_CENSUS=order=qcom,samsung,hw,servicemanager,ueventd bd=3,0,0,0,0 hitlines_total=2 method=CS-substr-count-per-line-sum",
    "LOGFSNEW97_VAR_FORMS=var=2,0,0,0,0 bare=1,0,0,0,0 method=exact-var-count-bare=bd-minus-var",
    "LOGFSNEW97_HW_BOOTDEVICE=bd=0 var=0 bare=0 hitlines=0@none method=CS-substr+lane11-classify",
    "LOGFSNEW97_QCOM_RECHECK=hitlines=61,62 bd_occ=3 var_occ=2 bare=1@62f3=/dev/block/bootdevice drift=MATCH",
    "LOGFSNEW97_VAR_CENSUS=order=qcom,samsung,hw,servicemanager,ueventd occ=7,0,26,0,0 distinct=6,0,9,0,0 union=11 method=regex-dollar-brace-name-capture",
    "LOGFSNEW97_QCOM_VARS=distinct=6 names=ro.serialno,ro.product.manufacturer,ro.product.model,ro.boot.usbcontroller,sys.usb.controller,ro.boot.bootdevice bootdevice_occ=2",
    "LOGFSNEW97_USBCONTROLLER=substr=2,0,0,0,0 exact_var=1,0,0,0,0 bare_lines=1 bare_qcom49=qcom:49=on property:ro.boot.usbcontroller=* method=bare-line-substr-and-no-dollar-brace",
    "LOGFSNEW97_PROPERTY_TRIGGERS=counts=1,0,11,0,0 total=12 qcom49=on property:ro.boot.usbcontroller=* drift=MATCH method=stripped-startswith-on-property-colon",
    "LOGFSNEW97_HW_TRIGGERS=count=11 lines=132,164,167,170,176,182,188,195,203,210,217 drift=MATCH first3=on property:service.adb.root=1|on property:sys.usb.config=adb|on property:sys.usb.config=fastboot method=stripped-startswith-on-property",
    "LOGFSNEW97_HW_PNAMES=distinct=2 names=service.adb.root,sys.usb.config method=between-on-property-and-first-eq-stripped",
    "LOGFSNEW97_HW_VARS=distinct=9 names=ro.hardware,ro.recovery.usb.vid,ro.serialno,ro.product.manufacturer,ro.product.model,sys.usb.config,ro.recovery.usb.adb.pid,ro.recovery.usb.fastboot.pid,sys.usb.controller top3=sys.usb.config:8,ro.recovery.usb.adb.pid:4,sys.usb.controller:3",
    "LOGFSNEW97_VAR_OVERLAP_QCOM=count=4 names=ro.serialno,ro.product.manufacturer,ro.product.model,sys.usb.controller method=hw-distinct-intersect-qcom-distinct6-in-hw-order",
    "LOGFSNEW97_QCOM_BLOCK49-62=lines=49-62 trigger:2,command:3,comment:7,blank:2,other:0 cmd_lines=50,61,62 line50text=    setprop sys.usb.controller ${ro.boot.usbcontroller} recheck=MATCH method=block49-slice-lane11-classify",
    "LOGFSNEW97_USBCONFIG_TRIGGERS=count=10 lines=164,167,170,176,182,188,195,203,210,217 drift=MATCH l164=on property:sys.usb.config=adb l167=on property:sys.usb.config=fastboot method=pname-segment-eq-sys.usb.config",
    "LOGFSNEW97_BLOCK132-163=trigger:4,command:23,comment:1,blank:4,other:0 sum=32 first_cmd=133:    restart adbd cmd_count=23 method=slice132-163-lane11-classify",
    "LOGFSNEW97_HW_VAR_TOP3=top1=sys.usb.config:8,top2=ro.recovery.usb.adb.pid:4,top3=sys.usb.controller:3 top1_lines=174,180,186,192,201,208,215,222 method=lane18-var-regex-occ-per-distinct",
    "LOGFSNEW97_VAR_VS_PROPERTY=var_exact=8 substr_raw=29 trigger_count=10 statement=var8-substr29-incl-configfs-and-var-triggers10-no-inference method=exact-var-count-vs-raw-substr-count",
    "LOGFSNEW97_BLOCK_RECOUNT=trigger:4,command:23,comment:1,blank:4,other:0 sum=32 drift=MATCH-lane20 method=slice132-163-lane11-classify",
    "LOGFSNEW97_ON_LINES_BLOCK=count=4 lines=132,135,150,157 onprop_subset=1@132 reconcile=on4-equals-trigger4-onprop1 method=stripped-startswith-on-space",
    "LOGFSNEW97_BLOCK_VERBS=distinct=4 verbs=restart,mount,mkdir,write counts=restart:1,mount:3,mkdir:9,write:10 first133=    restart adbd last162=    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000 method=first-whitespace-token",
    "LOGFSNEW97_TOP1_DETAIL=count=8 hasvar_yes=8 line222eqLast=yes l174=    setprop sys.usb.state ${sys.usb.config} method=full-text-at-top1-lines",
    "LOGFSNEW97_TOP1_GAPS=gaps=6,6,6,9,7,7,7 largest=9pair192-201 method=consecutive-line-diffs",
    "LOGFSNEW97_RAW_DECOMP=raw_lines=21 raw_occ=29 raw_notvar_lines=13 notvar=13,135,150,164,167,170,176,182,188,195,203,210,217 method=contains-substr-vs-contains-exact-var",
    "LOGFSNEW97_ON_DETAIL=lines135,150,157 token2=fs,fs,fs l135=on fs && property:sys.usb.configfs=1 l150=on fs && property:sys.usb.configfs=0 l157=on fs l132=on property:service.adb.root=1 method=whitespace-split-token2",
    "LOGFSNEW97_MOUNTS3=count=3 lines=136,160,162 token2=configfs,functionfs,functionfs mount2=    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000 method=verb-first-token-eq-mount",
    "LOGFSNEW97_WRITES10=count=10 lines=138,140,141,142,147,151,152,153,154,155 last155=    write /sys/class/android_usb/android0/iSerial ${ro.serialno} method=verb-first-token-eq-write",
    "LOGFSNEW97_RAW_NOTVAR13=count=13 lines=13,135,150,164,167,170,176,182,188,195,203,210,217 first13=    setprop sys.usb.configfs 0 method=contains-substr-not-exact-var",
    "LOGFSNEW97_LINES150_157=l150=on fs && property:sys.usb.configfs=0 l157=on fs token2_150=fs token2_157=fs l135recheck=yes-agree-lane22 method=whitespace-split-token2",
    "LOGFSNEW97_MOUNTS_1_3=mount1=136:    mount configfs none /config mount3line=162 mount3=    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000 method=file-order-mounts",
    "LOGFSNEW97_WRITE138=text=    write /config/usb_gadget/g1/idVendor 0x${ro.recovery.usb.vid} toks=write,/config/usb_gadget/g1/idVendor,0x${ro.recovery.usb.vid} dollarbrace_count=1 method=whitespace-split-plus-substr-count",
    "LOGFSNEW97_CONFIGFS_CENSUS_HW=lines=12 occ=12 first=13 line#s=13,135,136,150,170,176,182,188,195,203,210,217 method=CS-substring-contains-configfs",
    "LOGFSNEW97_LINE157=text=on fs token2=fs configfs0=no configfs1=no neither-present method=substring-presence-token2-recheck",
    "LOGFSNEW97_LINES139_151=l139class=command l139=    mkdir /config/usb_gadget/g1/strings/0x409 0770 l151=    write /sys/class/android_usb/android0/f_ffs/aliases adb,fastboot method=lane11-classify",
    "LOGFSNEW97_USB_GADGET_CENSUS_HW=lines=25 occ=28 first=137 line#s=137,138,139,140,141,142,143,144,145,147,148,196,200,204,205,206,207,211,212,213,214,218,219,220,221 method=CS-substring-contains",
    "LOGFSNEW97_IDVENDOR_IDPRODUCT=idVendor_lines=2 idVendor#s=138,152 idProduct_lines=6 idProduct#s=177,183,189,204,211,218 method=CS-substring-contains",
    "LOGFSNEW97_LINE157_FULL=text=on fs andand_count=0 property_count=0 method=str-count-substrings",
    "LOGFSNEW97_LINE139_FULL=text=    mkdir /config/usb_gadget/g1/strings/0x409 0770 verb=mkdir tokens=3 class=command method=first-token-split-count",
    "LOGFSNEW97_LINE152_FULL=text=    write /sys/class/android_usb/android0/idVendor ${ro.recovery.usb.vid} idVendor_count=1 dollarbrace_count=1 method=str-count-substrings",
    "LOGFSNEW97_IDPRODUCT6=count=6 lines=177,183,189,204,211,218 first177=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid} method=CS-substring-contains",
    "LOGFSNEW97_LINE157_TOKENS=tokens=2 token3=none text=on fs method=whitespace-split-token-count",
    "LOGFSNEW97_LINE139_TOKEN3=tokens=3 token3=0770 recheck3=yes-lane25 method=whitespace-split-token3",
    "LOGFSNEW97_LINES138_140=verb138=write verb140=write agree138=yes-lane23 l138=    write /config/usb_gadget/g1/idVendor 0x${ro.recovery.usb.vid} l140=    write /config/usb_gadget/g1/strings/0x409/serialnumber ${ro.serialno} method=first-token-verbatim-recheck",
    "LOGFSNEW97_MKDIR_CENSUS_HW=lines=20 occ=20 line#s=29,30,31,32,33,34,40,43,46,49,55,137,139,143,144,145,148,158,159,161 method=CS-substring-contains-mkdir",
    "LOGFSNEW97_LINES158_159=l158class=command l159class=command l158=    mkdir /dev/usb-ffs 0775 shell shell l159=    mkdir /dev/usb-ffs/adb 0770 shell shell method=lane11-classify",
    "LOGFSNEW97_LINE140_FULL=text=    write /config/usb_gadget/g1/strings/0x409/serialnumber ${ro.serialno} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR20=count=20 tenth=49 block_subset=9 subset=137,139,143,144,145,148,158,159,161 method=CS-substring-contains-mkdir-index10",
    "LOGFSNEW97_RECHECK139_138_140=verb139=mkdir token3_139=0770 verb138=write verb140=write method=first-token-token3-recheck",
    "LOGFSNEW97_LINE158_FULL=text=    mkdir /dev/usb-ffs 0775 shell shell verb=mkdir tokens=5 method=first-token-split-count",
    "LOGFSNEW97_LINES159_160=l159class=command l160class=command l159=    mkdir /dev/usb-ffs/adb 0770 shell shell method=lane11-classify",
    "LOGFSNEW97_LINE141_FULL=text=    write /config/usb_gadget/g1/strings/0x409/manufacturer ${ro.product.manufacturer} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR11=eleventh=55 count20=20 method=CS-substring-contains-mkdir-index11",
    "LOGFSNEW97_LINE159_FULL=text=    mkdir /dev/usb-ffs/adb 0770 shell shell verb=mkdir tokens=5 method=first-token-split-count",
    "LOGFSNEW97_LINES160_161=l160class=command l161class=command l160=    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000 method=lane11-classify",
    "LOGFSNEW97_LINE142_FULL=text=    write /config/usb_gadget/g1/strings/0x409/product ${ro.product.model} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR12=twelfth=137 count20=20 method=CS-substring-contains-mkdir-index12",
    "LOGFSNEW97_LINE160_FULL=text=    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000 verb=mount tokens=5 method=first-token-split-count",
    "LOGFSNEW97_LINES161_162=l161class=command l162class=command l161=    mkdir /dev/usb-ffs/fastboot 0770 system system method=lane11-classify",
    "LOGFSNEW97_LINE143_FULL=text=    mkdir /config/usb_gadget/g1/functions/ffs.adb tokens=2 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR13=thirteenth=139 count20=20 method=CS-substring-contains-mkdir-index13",
    "LOGFSNEW97_LINE161_FULL=text=    mkdir /dev/usb-ffs/fastboot 0770 system system verb=mkdir tokens=5 method=first-token-split-count",
    "LOGFSNEW97_LINES162_163=l162class=command l163class=blank l162=    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000 method=lane11-classify",
    "LOGFSNEW97_LINE144_FULL=text=    mkdir /config/usb_gadget/g1/functions/ffs.fastboot tokens=2 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR14=fourteenth=143 count20=20 method=CS-substring-contains-mkdir-index14",
    "LOGFSNEW97_LINE162_FULL=text=    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000 verb=mount tokens=5 method=first-token-split-count",
    "LOGFSNEW97_LINES163_164=l163class=blank l164class=trigger l163='' method=lane11-classify",
    "LOGFSNEW97_LINE145_FULL=text=    mkdir /config/usb_gadget/g1/configs/b.1 0777 shell shell tokens=5 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR15=fifteenth=144 count20=20 method=CS-substring-contains-mkdir-index15",
    "LOGFSNEW97_LINE164=class=trigger text=on property:sys.usb.config=adb tokens=2 method=lane11-classify-split-count",
    "LOGFSNEW97_LINE146_FULL=text=    # Set current limit to 900mA (b/277022505) tokens=7 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE163_RECHECK=class=blank rawlen=0 method=lane11-classify-len",
    "LOGFSNEW97_MKDIR16=sixteenth=145 count20=20 method=CS-substring-contains-mkdir-index16",
    "LOGFSNEW97_LINE165=class=command text=    start adbd tokens=2 l166class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE147_FULL=text=    write /config/usb_gadget/g1/configs/b.1/MaxPower 0x384 tokens=3 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE164_RECHECK=tokens=2 config_substr_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR17=seventeenth=148 count20=20 method=CS-substring-contains-mkdir-index17",
    "LOGFSNEW97_LINE166=class=blank text='' tokens=0 l167class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE148_FULL=text=    mkdir /config/usb_gadget/g1/configs/b.1/strings/0x409 0770 shell shell tokens=5 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE165_RECHECK=tokens=2 verb=start adbd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR18=eighteenth=158 count20=20 method=CS-substring-contains-mkdir-index18",
    "LOGFSNEW97_LINE167=class=trigger text=on property:sys.usb.config=fastboot tokens=2 l168class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE149_FULL=text='' tokens=0 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE166_RECHECK=rawlen=0 tokens=0 method=len-split-count",
    "LOGFSNEW97_MKDIR19=nineteenth=159 count20=20 method=CS-substring-contains-mkdir-index19",
    "LOGFSNEW97_LINE168=class=command text=    start fastbootd tokens=2 l169class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE150_FULL=text=on fs && property:sys.usb.configfs=0 tokens=4 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE167_RECHECK=tokens=2 config_substr_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR20=twentieth=161 count20=20 method=CS-substring-contains-mkdir-index20",
    "LOGFSNEW97_LINE169=class=blank text='' tokens=0 l170class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE151_FULL=text=    write /sys/class/android_usb/android0/f_ffs/aliases adb,fastboot tokens=3 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE168_RECHECK=tokens=2 fastbootd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_MKDIR_EXHAUSTED=count20=20 twentieth=161 method=CS-substring-contains-mkdir-recheck",
    "LOGFSNEW97_LINE170=class=trigger text=on property:sys.usb.config=none && property:sys.usb.configfs=0 tokens=4 l171class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE152_FULL=text=    write /sys/class/android_usb/android0/idVendor ${ro.recovery.usb.vid} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE169_RECHECK=rawlen=0 tokens=0 method=len-split-count",
    "LOGFSNEW97_LINE151_RECHECK=aliases_count=1 verb=write method=substr-count-first-token",
    "LOGFSNEW97_LINE171=class=command text=    stop adbd tokens=2 l172class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE153_FULL=text=    write /sys/class/android_usb/android0/iManufacturer ${ro.product.manufacturer} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE170_RECHECK=tokens=4 configfs_count=1 andand_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE152_RECHECK=vid_substr=${ro.recovery.usb.vid} present=yes method=substr-contains",
    "LOGFSNEW97_LINE172=class=command text=    stop fastbootd tokens=2 l173class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE154_FULL=text=    write /sys/class/android_usb/android0/iProduct ${ro.product.model} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE171_RECHECK=tokens=2 verb=stop adbd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE153_RECHECK=iManufacturer_count=1 manufacturer_var_count=1 method=substr-count",
    "LOGFSNEW97_LINE173=class=command text=    write /sys/class/android_usb/android0/enable 0 tokens=3 l174class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE155_FULL=text=    write /sys/class/android_usb/android0/iSerial ${ro.serialno} tokens=3 dollarbrace_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE172_RECHECK=tokens=2 verb=stop fastbootd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE154_RECHECK=iProduct_count=1 model_var_count=1 method=substr-count",
    "LOGFSNEW97_LINE174=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l175class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE156_FULL=text='' tokens=0 dollarbrace_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE173_RECHECK=tokens=3 enable_count=1 trail0=yes method=split-count-substr-endswith",
    "LOGFSNEW97_LINE155_RECHECK=iSerial_count=1 serialno_var_count=1 method=substr-count",
    "LOGFSNEW97_LINE175=class=blank text='' tokens=0 l176class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE157_FULL=text=on fs tokens=2 property_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE174_RECHECK=tokens=3 verb=setprop state_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE156_RECHECK=rawlen=0 class=blank method=len-classify",
    "LOGFSNEW97_LINE176=class=trigger text=on property:sys.usb.config=adb && property:sys.usb.configfs=0 tokens=4 l177class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE158_FULL=text=    mkdir /dev/usb-ffs 0775 shell shell tokens=5 count0775=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE175_RECHECK=tokens=0 class=blank rawlen=0 method=split-classify-len",
    "LOGFSNEW97_LINE157_RECHECK=tokens=2 on_verbatim=on fs fs_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE177=class=command text=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid} tokens=3 idProduct_count=1 l178class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE159_FULL=text=    mkdir /dev/usb-ffs/adb 0770 shell shell tokens=5 usbffsadb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE176_RECHECK=tokens=4 configadb_count=1 andand_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE158_RECHECK=count0775=1 verb=mkdir method=substr-count-first-token",
    "LOGFSNEW97_LINE178=class=command text=    write /sys/class/android_usb/android0/functions adb tokens=3 l179class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE160_FULL=text=    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000 tokens=5 verb=mount method=split-count-first-token",
    "LOGFSNEW97_LINE177_RECHECK=tokens=3 idProduct_count=1 adbpid_var_present=yes method=split-count-substr",
    "LOGFSNEW97_LINE159_RECHECK=tokens=5 count0770=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE179=class=command text=    write /sys/class/android_usb/android0/enable 1 tokens=3 l180class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE161_FULL=text=    mkdir /dev/usb-ffs/fastboot 0770 system system tokens=5 fastboot_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE178_RECHECK=tokens=3 functions_count=1 trailing_adb=yes method=split-count-substr-endswith",
    "LOGFSNEW97_LINE160_RECHECK=verb=mount functionfs_count=1 uid2000_present=yes method=first-token-substr-count",
    "LOGFSNEW97_LINE180=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l181class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE162_FULL=text=    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000 tokens=5 verb=mount method=split-count-first-token",
    "LOGFSNEW97_LINE179_RECHECK=tokens=3 enable_count=1 trail1=yes method=split-count-substr-endswith",
    "LOGFSNEW97_LINE161_RECHECK=tokens=5 systemsystem_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE181=class=blank text='' tokens=0 l182class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE163_FULL=text='' tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE180_RECHECK=tokens=3 verb=setprop state_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE162_RECHECK=verb=mount rmode_present=yes uid1000_count=1 method=first-token-substr-count",
    "LOGFSNEW97_LINE182=class=trigger text=on property:sys.usb.config=sideload && property:sys.usb.configfs=0 tokens=4 l183class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE164_FULL=text=on property:sys.usb.config=adb tokens=2 configadb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE181_RECHECK=class=blank rawlen=0 method=classify-len",
    "LOGFSNEW97_CONFIGFS0_CENSUS=count=5 lines=150,170,176,182,188 method=CS-substring-contains",
    "LOGFSNEW97_LINE183=class=command text=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid} tokens=3 l184class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE165_FULL=text=    start adbd tokens=2 adbd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE182_RECHECK=tokens=4 sideload_count=1 configfs0_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE164_RECHECK=tokens=2 onprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE184=class=command text=    write /sys/class/android_usb/android0/functions adb tokens=3 l185class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE166=class=blank text='' tokens=0 rawlen=0 method=classify-split-len",
    "LOGFSNEW97_LINE183_RECHECK=tokens=3 idProduct_count=1 adbpid_var_present=yes method=split-count-substr",
    "LOGFSNEW97_LINE165_RECHECK=tokens=2 verb=start method=split-count-first-token",
    "LOGFSNEW97_LINE185=class=command text=    write /sys/class/android_usb/android0/enable 1 tokens=3 l186class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE167_FULL=text=on property:sys.usb.config=fastboot tokens=2 fastboot_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE184_RECHECK=tokens=3 functions_count=1 trailing_adb=yes method=split-count-substr-endswith",
    "LOGFSNEW97_LINE166_RECHECK=class=blank rawlen=0 method=classify-len",
    "LOGFSNEW97_LINE186=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l187class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE168_FULL=text=    start fastbootd tokens=2 fastbootd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE185_RECHECK=tokens=3 enable_count=1 trail1=yes method=split-count-substr-endswith",
    "LOGFSNEW97_LINE167_RECHECK=tokens=2 configfastboot_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE187=class=blank text='' tokens=0 l188class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE169=class=blank text='' tokens=0 rawlen=0 method=classify-split-len",
    "LOGFSNEW97_LINE186_RECHECK=tokens=3 state_count=1 verb=setprop method=split-count-substr-count",
    "LOGFSNEW97_LINE168_RECHECK=tokens=2 verb=start method=split-count-first-token",
    "LOGFSNEW97_LINE188=class=trigger text=on property:sys.usb.config=fastboot && property:sys.usb.configfs=0 tokens=4 l189class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE170_FULL=text=on property:sys.usb.config=none && property:sys.usb.configfs=0 tokens=4 configfs0_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE187_RECHECK=class=blank rawlen=0 method=classify-len",
    "LOGFSNEW97_LINE186_RECHECK=setpropstate_count=1 tokens=3 method=substr-count-split-count",
    "LOGFSNEW97_LINE189=class=command text=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.fastboot.pid} tokens=3 l190class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE171_FULL=text=    stop adbd tokens=2 stop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE188_RECHECK=tokens=4 configfs0_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE170_RECHECK=tokens=4 confignone_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE190=class=command text=    write /sys/class/android_usb/android0/functions fastboot tokens=3 l191class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE172_FULL=text=    stop fastbootd tokens=2 fastbootd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE189_RECHECK=tokens=3 fastbootpid_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE171_RECHECK=tokens=2 adbd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE191=class=command text=    write /sys/class/android_usb/android0/enable 1 tokens=3 l192class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE173_FULL=text=    write /sys/class/android_usb/android0/enable 0 tokens=3 enable_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE190_RECHECK=tokens=3 functionsfb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE172_RECHECK=tokens=2 verb=stop method=split-count-first-token",
    "LOGFSNEW97_LINE192=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l193class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE174_FULL=text=    setprop sys.usb.state ${sys.usb.config} tokens=3 state_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE191_RECHECK=tokens=3 trail1=yes enablepath_count=1 method=split-count-endswith-substr",
    "LOGFSNEW97_LINE173_RECHECK=tokens=3 trail0=yes method=split-count-endswith",
    "LOGFSNEW97_LINE193=class=blank text='' tokens=0 l194class=comment method=lane11-classify-split-count",
    "LOGFSNEW97_LINE175=class=blank text='' tokens=0 rawlen=0 method=classify-split-len",
    "LOGFSNEW97_LINE192_RECHECK=tokens=3 state_count=1 verb=setprop method=split-count-substr-count",
    "LOGFSNEW97_LINE174_RECHECK=tokens=3 setpropstate_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE194=class=comment text=# Configfs triggers tokens=3 l195class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE176_FULL=text=on property:sys.usb.config=adb && property:sys.usb.configfs=0 tokens=4 configadb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE174_RECHECK=tokens=3 setpropstate_count=1 method=substr-count-split-count",
    "LOGFSNEW97_LINE192_RECHECK=tokens=3 verb=setprop method=split-count-first-token",
    "LOGFSNEW97_LINE195=class=trigger text=on property:sys.usb.config=none && property:sys.usb.configfs=1 tokens=4 l196class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE177_FULL=text=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid} tokens=3 adbpid_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE176_RECHECK=tokens=4 verb=on method=split-count-first-token",
    "LOGFSNEW97_LINE194_RECHECK=tokens=3 configfstrig_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE196=class=command text=    write /config/usb_gadget/g1/UDC \"none\" tokens=3 l197class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE178_FULL=text=    write /sys/class/android_usb/android0/functions adb tokens=3 functions_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE177_RECHECK=tokens=3 adbpid_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE195_RECHECK=tokens=4 confignone_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE197=class=command text=    stop adbd tokens=2 l198class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE179_FULL=text=    write /sys/class/android_usb/android0/enable 1 tokens=3 enable1_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE178_RECHECK=tokens=3 functionsadb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE196_RECHECK=tokens=3 udc_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE198=class=command text=    stop fastbootd tokens=2 l199class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE180_FULL=text=    setprop sys.usb.state ${sys.usb.config} tokens=3 setprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE179_RECHECK=tokens=3 enable1_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE197_RECHECK=tokens=2 stopadbd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE199=class=command text=    setprop sys.usb.ffs.ready 0 tokens=3 l200class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE181=class=blank text='' tokens=0 l182class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE180_RECHECK=tokens=3 usbstate_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE198_RECHECK=tokens=2 stopfb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE200=class=command text=    rm /config/usb_gadget/g1/configs/b.1/f1 tokens=2 l201class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE182_FULL=text=on property:sys.usb.config=sideload && property:sys.usb.configfs=0 tokens=4 sideload_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE181_RECHECK=tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE199_RECHECK=tokens=3 ffsready_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE201=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l202class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE183_FULL=text=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid} tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE182_RECHECK=tokens=4 configsideload_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE200_RECHECK=tokens=2 f1_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE202=class=blank text='' tokens=0 l203class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE184_FULL=text=    write /sys/class/android_usb/android0/functions adb tokens=3 functions_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE183_RECHECK=tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE201_RECHECK=tokens=3 usbconfig_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE203=class=trigger text=on property:sys.usb.config=sideload && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1 tokens=6 l204class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE185_FULL=text=    write /sys/class/android_usb/android0/enable 1 tokens=3 enable_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE184_RECHECK=tokens=3 functions_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE202_RECHECK=tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE204=class=command text=    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.adb.pid} tokens=3 l205class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE186_FULL=text=    setprop sys.usb.state ${sys.usb.config} tokens=3 state_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE185_RECHECK=tokens=3 enable_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE203_RECHECK=tokens=6 class=trigger method=split-count-classify",
    "LOGFSNEW97_LINE205=class=command text=    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration \"adb\" tokens=3 functions_count=0 l206class=command method=lane11-classify-split-substr-count",
    "LOGFSNEW97_LINE187_FULL=text='' tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE186_RECHECK=tokens=3 state_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE204_RECHECK=tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE206=class=command text=    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1 tokens=3 l207class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE188_FULL=text=on property:sys.usb.config=fastboot && property:sys.usb.configfs=0 tokens=4 class=trigger method=split-count-classify",
    "LOGFSNEW97_LINE187_RECHECK=tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE205_RECHECK=tokens=3 configuration_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE207=class=command text=    write /config/usb_gadget/g1/UDC ${sys.usb.controller} tokens=3 l208class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE189_FULL=text=    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.fastboot.pid} tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE188_RECHECK=tokens=4 class=trigger method=split-count-classify",
    "LOGFSNEW97_LINE206_RECHECK=tokens=3 symlink_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE208=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l209class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE190_FULL=text=    write /sys/class/android_usb/android0/functions fastboot tokens=3 functions_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE189_RECHECK=tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE207_RECHECK=tokens=3 udc_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE209=class=blank text='' tokens=0 l210class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE191_FULL=text=    write /sys/class/android_usb/android0/enable 1 tokens=3 enable_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE190_RECHECK=tokens=3 functions_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE208_RECHECK=tokens=3 state_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE210=class=trigger text=on property:sys.usb.config=adb && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1 tokens=6 l211class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE192_FULL=text=    setprop sys.usb.state ${sys.usb.config} tokens=3 setprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE191_RECHECK=tokens=3 enable_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE209_RECHECK=tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE211=class=command text=    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.adb.pid} tokens=3 l212class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE193_FULL=text='' tokens=0 write_count=0 class=blank method=split-count-substr-count-classify",
    "LOGFSNEW97_LINE192_RECHECK=tokens=3 setprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE210_RECHECK=tokens=6 class=trigger method=split-count-classify",
    "LOGFSNEW97_LINE212=class=command text=    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration \"adb\" tokens=3 l213class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE194_FULL=text=# Configfs triggers tokens=3 configfs_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE193_RECHECK=tokens=0 class=blank write_count=0 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE211_RECHECK=tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE213=class=command text=    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1 tokens=3 l214class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE195_FULL=text=on property:sys.usb.config=none && property:sys.usb.configfs=1 tokens=4 configfs_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE194_RECHECK=tokens=3 configfs_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE212_RECHECK=tokens=3 configuration_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE214=class=command text=    write /config/usb_gadget/g1/UDC ${sys.usb.controller} tokens=3 l215class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE196_FULL=text=    write /config/usb_gadget/g1/UDC \"none\" tokens=3 sysusb_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE195_RECHECK=tokens=4 configfs_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE213_RECHECK=tokens=3 symlink_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE215=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l216class=blank method=lane11-classify-split-count",
    "LOGFSNEW97_LINE197_FULL=text=    stop adbd tokens=2 adbd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE196_RECHECK=tokens=3 none_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE214_RECHECK=tokens=3 controller_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE216=class=blank text='' tokens=0 l217class=trigger method=lane11-classify-split-count",
    "LOGFSNEW97_LINE198_FULL=text=    stop fastbootd tokens=2 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE197_RECHECK=tokens=2 stop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE215_RECHECK=tokens=3 config_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE217=class=trigger text=on property:sys.usb.config=fastboot && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1 tokens=6 l218class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE199_FULL=text=    setprop sys.usb.ffs.ready 0 tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE198_RECHECK=tokens=2 fastbootd_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE216_RECHECK=tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_LINE218=class=command text=    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.fastboot.pid} tokens=3 l219class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE200_FULL=text=    rm /config/usb_gadget/g1/configs/b.1/f1 tokens=2 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE199_RECHECK=tokens=3 setprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE217_RECHECK=tokens=6 ffs_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE219=class=command text=    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration \"fastboot\" tokens=3 l220class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE201_FULL=text=    setprop sys.usb.state ${sys.usb.config} tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE200_RECHECK=tokens=2 gadget_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE218_RECHECK=tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE220=class=command text=    symlink /config/usb_gadget/g1/functions/ffs.fastboot /config/usb_gadget/g1/configs/b.1/f1 tokens=3 l221class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE202_FULL=text='' tokens=0 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE201_RECHECK=tokens=3 setprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE219_RECHECK=tokens=3 configuration_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE221=class=command text=    write /config/usb_gadget/g1/UDC ${sys.usb.controller} tokens=3 l222class=command method=lane11-classify-split-count",
    "LOGFSNEW97_LINE203_FULL=text=on property:sys.usb.config=sideload && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1 tokens=6 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE202_RECHECK=tokens=0 text='' method=split-count-repr",
    "LOGFSNEW97_LINE201_RECHECK=tokens=3 setprop_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE222=class=command text=    setprop sys.usb.state ${sys.usb.config} tokens=3 l223class=blank lines=222 method=lane11-classify-split-count",
    "LOGFSNEW97_LINE204_FULL=text=    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.adb.pid} tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE203_RECHECK=tokens=6 sideload_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE202_RECHECK=tokens=0 text='' method=split-count-repr",
    "LOGFSNEW97_LINE223_EOF_RECHECK=lines=222 index=223 class=blank tokens=0 text='' method=split-count-classify-repr",
    "LOGFSNEW97_LINE222_RECHECK=tokens=3 class=command state_count=1 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE205_FULL=text=    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration \"adb\" tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE204_RECHECK=tokens=3 idProduct_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE223_EOF_RECHECK=lines=222 index=223 class=blank tokens=0 text='' method=split-count-classify-repr",
    "LOGFSNEW97_LINE222_RECHECK=tokens=3 class=command state_count=1 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE206_FULL=text=    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1 tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE205_RECHECK=tokens=3 configuration_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE223_EOF_RECHECK=lines=222 index=223 class=blank tokens=0 text='' method=split-count-classify-repr",
    "LOGFSNEW97_LINE222_RECHECK=tokens=3 class=command state_count=1 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE207_FULL=text=    write /config/usb_gadget/g1/UDC ${sys.usb.controller} tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE206_RECHECK=tokens=3 ffsadb_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE223_EOF_RECHECK=lines=222 index=223 class=blank tokens=0 text='' method=split-count-classify-repr",
    "LOGFSNEW97_LINE222_RECHECK=tokens=3 class=command state_count=1 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE208_FULL=text=    setprop sys.usb.state ${sys.usb.config} tokens=3 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE207_RECHECK=tokens=3 controller_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE223_EOF_RECHECK=lines=222 index=223 class=blank tokens=0 text='' method=split-count-classify-repr",
    "LOGFSNEW97_LINE222_RECHECK=tokens=3 class=command state_count=1 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE209_FULL=text='' tokens=0 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE208_RECHECK=tokens=3 config_count=1 method=split-count-substr-count",
    "LOGFSNEW97_LINE223_EOF_RECHECK=lines=222 index=223 class=blank tokens=0 text='' method=split-count-classify-repr",
    "LOGFSNEW97_LINE222_RECHECK=tokens=3 class=command state_count=1 method=split-count-classify-substr-count",
    "LOGFSNEW97_LINE210_FULL=text=on property:sys.usb.config=adb && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1 tokens=6 adbd_count=0 method=split-count-substr-count",
    "LOGFSNEW97_LINE209_RECHECK=tokens=0 class=blank method=split-count-classify",
    "LOGFSNEW97_FUZZ=cases=12 handled=12 violations=0 seed=365 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW97_VERDICT lines210_222=EVIDENCED-STATIC lines223_209=EVIDENCED executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    fz = c["fuzz"]
    sc = c["subtree_counts"]
    sb = c["subtree_by"]
    def lines_of(cls):
        return ",".join(str(n) for n in sb.get(cls, []))
    mk_mode = ",".join(f"{n}:{m}" for n, _tk, m, _s, _l in c["mkdir_rows"] if m)
    mk_fields = ",".join(f"{n}:{len(tk)}" for n, tk, _m, _s, _l in c["mkdir_rows"])
    mk_shell = sum(s for _n, _tk, _m, s, _l in c["mkdir_rows"])
    wvc = c["write_val_counts"]
    hex_vals = ",".join(v for _n, v, cls in c["write_vals"] if cls == "hex")
    other_str = ",".join(f"{n}:{v}" for n, v, cls in c["write_vals"] if cls == "other")
    seq43 = ",".join(first_token_after_hash(l) for _n, l in c["comments43_46"])
    l4446_str = ",".join(f"{n}={v}:{t}={val}:{cls}" for n, v, t, val, cls, _l in c["l44_46_detail"])
    str_targets = [t for _n, _v, t, _lc, _f3, _l in c["strings37_41"]]
    str_lasts = list(dict.fromkeys(lc for _n, _v, _t, lc, _f3, _l in c["strings37_41"]))
    func_suffixes = ",".join(s for _n, s, _m, _fc, _l in c["functions42_43"])
    func_fields = ",".join(f"{n}:{fc}" for n, _s, _m, fc, _l in c["functions42_43"])
    f33_36 = {n: fc for n, _v, _t, _f3, fc, _l in c["field_rows"] if 33 <= n <= 36}
    hex_map_str = ",".join(f"{n}:{v}" for n, v in c["hex_map"])
    cmd_lines_str = ",".join(str(n) for n, _v, _tk, _l in c["cmd_rows"])
    fields_str = ",".join(f"{n}:{v}/{len(tk)}" for n, v, tk, _l in c["cmd_rows"])
    wait_row = next((r for r in c["cmd_rows"] if r[0] == 61), None)
    wait_f2 = wait_row[2][1] if wait_row and len(wait_row[2]) > 1 else ""
    bd_str = ",".join(f"{n}:{cnt}" for n, cnt, _l in c["bd_hits"])
    def f3plus(line_no):
        r = next((x for x in c["cmd_rows"] if x[0] == line_no), None)
        return " ".join(r[2][2:]) if r and len(r[2]) > 2 else "-"
    cen = c["bd_census"]  # [(path,bd,var,bare,hits)] rc5 cpio order
    bd_row = ",".join(str(bd) for _p, bd, _v, _b, _h in cen)
    var_row = ",".join(str(v) for _p, _bd, v, _b, _h in cen)
    bare_row = ",".join(str(b) for _p, _bd, _v, b, _h in cen)
    hit_total = sum(len(h) for _p, _bd, _v, _b, h in cen)
    hw_cen = next((r for r in cen if r[0] == HW_PATH), None)
    q_cen = next((r for r in cen if r[0] == QCOM_PATH), None)
    var_occ_row = ",".join(str(len(occ)) for _p, occ, _d, _ct in c["var_rows"])
    var_dist_row = ",".join(str(len(d)) for _p, _o, d, _ct in c["var_rows"])
    q_var = next((r for r in c["var_rows"] if r[0] == QCOM_PATH), None)
    usb_sub_row = ",".join(str(s) for _p, s, _e, _ul, _b in c["usb_rows"])
    usb_exact_row = ",".join(str(e) for _p, _s, e, _ul, _b in c["usb_rows"])
    usb_bare_all = [(p, n, l) for p, _s, _e, _ul, bare in c["usb_rows"] for n, l in bare]
    usb_bare_str = ";".join(f"{RC_SHORT.get(p, p)}:{n}={l}" for p, n, l in usb_bare_all) or "none"
    prop_counts_row = ",".join(str(len(pr)) for _p, pr in c["prop_rows"])
    prop_total = sum(len(pr) for _p, pr in c["prop_rows"])
    q_prop49 = next((l for _p, pr in c["prop_rows"] if _p == QCOM_PATH for n, l in pr if n == 49), "")
    hw_trig_lines = ",".join(str(n) for n, _pn, _l in c["hw_triggers"])
    hw_first3 = "|".join(l.strip() for _n, _pn, l in c["hw_triggers"][:3])
    hw_top3 = ",".join(f"{nm}:{cnt}" for nm, cnt in c["hw_var_top3"])
    qb_cmds = [(n, l) for n, cls, l in c["qblock49_rows"] if cls == "command"]
    qb_cmd_lines = ",".join(str(n) for n, _l in qb_cmds)
    qb_line50 = c["qcom_lines"][49] if len(c["qcom_lines"]) > 49 else ""
    uc_lines = ",".join(str(n) for n, _pn, _l in c["usbconfig_triggers"])
    uc_by = {n: l.strip() for n, _pn, l in c["usbconfig_triggers"]}
    s132_first = f"{c['slice132_cmds'][0][0]}:{c['slice132_cmds'][0][1]}" if c["slice132_cmds"] else "none"
    s132_last = f"{c['slice132_cmds'][-1][0]}:{c['slice132_cmds'][-1][1]}" if c["slice132_cmds"] else "none"
    verb_counts_str = ",".join(f"{v}:{c['cmd_verbs_counts'][v]}" for v in c["cmd_verbs_distinct"])
    top1_hasvar_yes = sum(1 for _n, l in c["top1_texts"] if "${sys.usb.config}" in l)
    _lrg_gap, _lrg_pair = c["top1_largest"]
    on_by_line = {n: l for n, l in c["on_block"]}
    on_token2_str = ",".join(t2 for _n, t2, _l in c["on_detail_135_150_157"])
    mount_token2_str = ",".join(t2 for _n, t2, _l in c["mounts_block"])
    mount2_text = c["mounts_block"][1][2] if len(c["mounts_block"]) > 1 else ""
    writes_lines_str = ",".join(str(n) for n, _t2, _l in c["writes_block"])
    last_write = f"{c['writes_block'][-1][0]}={c['writes_block'][-1][2]}" if c["writes_block"] else "none"
    notvar_lines_str = ",".join(str(n) for n, _l in c["raw_notvar"])
    notvar_first = f"{c['raw_notvar'][0][0]}={c['raw_notvar'][0][1]}" if c["raw_notvar"] else "none"
    _on_t2 = {n: t2 for n, t2, _l in c["on_detail_135_150_157"]}
    _m1 = c["mounts_block"][0] if c["mounts_block"] else (0, "", "")
    _m3 = c["mounts_block"][2] if len(c["mounts_block"]) > 2 else (0, "", "")
    _w138_toks = ",".join(c["write138_toks"])
    _w138_db = c["write138_text"].count("${")
    _l157 = c["hw_l157"]
    _cfs_val = "configfs=0" if "configfs=0" in _l157 else ("configfs=1" if "configfs=1" in _l157 else "neither")
    _l139_toks = c["hw_l139"].split()
    _l152 = c["hw_l152"]
    _ip_first = f"{c['idproduct_hits'][0][0]}={c['idproduct_hits'][0][1]}" if c["idproduct_hits"] else "none"
    _l157toks = _l157.split()
    _l157_t3 = _l157toks[2] if len(_l157toks) > 2 else "none"
    _l139_t3 = _l139_toks[2] if len(_l139_toks) > 2 else "none"
    _v138 = c["hw_l138"].split()[0] if c["hw_l138"].split() else ""
    _v140 = c["hw_l140"].split()[0] if c["hw_l140"].split() else ""
    _agree138 = c["hw_l138"] == "    write /config/usb_gadget/g1/idVendor 0x${ro.recovery.usb.vid}"
    _mkdir_tenth = c["mkdir_hits"][9][0] if len(c["mkdir_hits"]) > 9 else 0
    _mkdir_11th = c["mkdir_hits"][10][0] if len(c["mkdir_hits"]) > 10 else 0
    _l158toks = c["hw_l158"].split()
    _mkdir_12th = c["mkdir_hits"][11][0] if len(c["mkdir_hits"]) > 11 else 0
    _l159toks = c["hw_l159"].split()
    _mkdir_13th = c["mkdir_hits"][12][0] if len(c["mkdir_hits"]) > 12 else 0
    _l160toks = c["hw_l160"].split()
    _mkdir_14th = c["mkdir_hits"][13][0] if len(c["mkdir_hits"]) > 13 else 0
    _l161toks = c["hw_l161"].split()
    _mkdir_15th = c["mkdir_hits"][14][0] if len(c["mkdir_hits"]) > 14 else 0
    _l162toks = c["hw_l162"].split()
    _mkdir_16th = c["mkdir_hits"][15][0] if len(c["mkdir_hits"]) > 15 else 0
    _mkdir_17th = c["mkdir_hits"][16][0] if len(c["mkdir_hits"]) > 16 else 0
    _mkdir_18th = c["mkdir_hits"][17][0] if len(c["mkdir_hits"]) > 17 else 0
    _l165toks = c["hw_l165"].split()
    _mkdir_19th = c["mkdir_hits"][18][0] if len(c["mkdir_hits"]) > 18 else 0
    _mkdir_20th = c["mkdir_hits"][19][0] if len(c["mkdir_hits"]) > 19 else 0
    top1_lines_str = ",".join(str(n) for n in c["top1_var_lines"])
    def val_class(v):
        if VAR_F3_RE.match(v):
            return "var"
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            return "quoted"
        if HEX_RE.match(v):
            return "hex"
        return "plain"
    lines = [
        f"LOGFSNEW97_IMG_SIZE={c['size']}",
        f"LOGFSNEW97_IMG_SHA256={c['sha']}",
        f"LOGFSNEW97_DRIFT={drift}",
        f"LOGFSNEW97_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW97_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW97_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_table'])==5 and c['rc_table'][2]==(HW_PATH,7316,222) else 'DRIFT'} table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW97_SEQUENCE31-46=rows={len(c['seq_rows'])} drift={'MATCH' if c['verb_seq']=='mkdir,mount,mkdir,write,write,write,mkdir,write,write,write,write,mkdir,mkdir,write,write,write' else 'DRIFT'} seq={c['verb_seq']} method=verb-first-token-after-hash-target-f2",
        f"LOGFSNEW97_LINES44-46=count={len(c['l44_46_detail'])} {l4446_str} method=verb-f1-target-f2-value-f3-lane14class",
        f"LOGFSNEW97_STRINGS37-41=count={len(c['strings37_41'])} distinct_targets={len(set(str_targets))} distinct_last={len(str_lasts)} last={','.join(str_lasts)} dup=serialnumber@38,39 method=f2-target-last-slash-component",
        f"LOGFSNEW97_FUNCTIONS42-43=suffixes={func_suffixes} mode_present={sum(1 for _n,_s,m,_fc,_l in c['functions42_43'] if m)}@{'none' if not any(m for _n,_s,m,_fc,_l in c['functions42_43']) else ','.join(str(n) for n,_s,m,_fc,_l in c['functions42_43'] if m)} fields={func_fields} drift={'MATCH' if func_suffixes=='ffs.adb,ffs.fastboot' else 'DRIFT'} method=after-functions-slash+mkdir-f3-mode",
        f"LOGFSNEW97_ROOT_OTHER33-36=fields=33:{f33_36.get(33)},34:{f33_36.get(34)},35:{f33_36.get(35)},36:{f33_36.get(36)} hex_map={hex_map_str} method=split-field-count+write-f3-hex",
        f"LOGFSNEW97_SUBTREE31-46=root:{sc.get('root',0)},strings:{sc.get('strings',0)},functions:{sc.get('functions',0)},other:{sc.get('other',0)} sum={sum(sc.values())} root@{lines_of('root')} strings@{lines_of('strings')} functions@{lines_of('functions')} other@{lines_of('other')} mount32f2=configfs:other method=prefix-after-g1-on-f2-target",
        f"LOGFSNEW97_MKDIR=count={len(c['mkdir_rows'])} mode_present={sum(1 for _n,_tk,m,_s,_l in c['mkdir_rows'] if m)}@{mk_mode} mode_absent={sum(1 for _n,_tk,m,_s,_l in c['mkdir_rows'] if not m)} fields={mk_fields} shell_tokens={mk_shell} method=split-f3-regex-caret0digits",
        f"LOGFSNEW97_WRITE_VALUES=count={len(c['write_vals'])} var:{wvc.get('var',0)},quoted:{wvc.get('quoted',0)},hex:{wvc.get('hex',0)},other:{wvc.get('other',0)} hex_values={hex_vals} other@{other_str} method=f3-var-brace|quoted|hex0x|other",
        f"LOGFSNEW97_COMMANDS=count={len(c['cmd_rows'])} lines={cmd_lines_str} drift={'MATCH' if len(c['cmd_rows'])==5 else 'DRIFT'} blocks=init29-48:{c['cmd_blocks'].get('init29-48',0)},prop49-59:{c['cmd_blocks'].get('prop49-59',0)},fs60-62:{c['cmd_blocks'].get('fs60-62',0)} method=lane11-indented-noncomment",
        f"LOGFSNEW97_FIELDS={fields_str} method=whitespace-split-field-count",
        f"LOGFSNEW97_WAIT61=fields={len(wait_row[2]) if wait_row else 0} f2={wait_f2} method=whitespace-split-token2",
        f"LOGFSNEW97_BOOTDEVICE_VAR=occ={c['bd_total']} lines={bd_str} commented={sum(1 for _n,_cnt,l in c['bd_hits'] if classify_line(l)=='comment')} method=substring-count-all-lines-incl-comments",
        f"LOGFSNEW97_VALUES=write29={f3plus(29)}:{val_class(f3plus(29))},setprop47={f3plus(47)}:{val_class(f3plus(47))},setprop50={f3plus(50)}:{val_class(f3plus(50))} method=f3plus-join-space",
        f"LOGFSNEW97_BOOTDEVICE_CENSUS=order=qcom,samsung,hw,servicemanager,ueventd bd={bd_row} hitlines_total={hit_total} method=CS-substr-count-per-line-sum",
        f"LOGFSNEW97_VAR_FORMS=var={var_row} bare={bare_row} method=exact-var-count-bare=bd-minus-var",
        f"LOGFSNEW97_HW_BOOTDEVICE=bd={hw_cen[1] if hw_cen else '?'} var={hw_cen[2] if hw_cen else '?'} bare={hw_cen[3] if hw_cen else '?'} hitlines={len(hw_cen[4]) if hw_cen else '?'}@{','.join(str(n) for n,_cls,_c,_l in hw_cen[4]) if hw_cen and hw_cen[4] else 'none'} method=CS-substr+lane11-classify",
        f"LOGFSNEW97_QCOM_RECHECK=hitlines={','.join(str(n) for n,_cls,_c,_l in q_cen[4]) if q_cen else '?'} bd_occ={q_cen[1] if q_cen else '?'} var_occ={q_cen[2] if q_cen else '?'} bare={q_cen[3] if q_cen else '?'}@62f3=/dev/block/bootdevice drift={'MATCH' if q_cen and q_cen[1]==3 and q_cen[2]==2 and q_cen[3]==1 else 'DRIFT'}",
        f"LOGFSNEW97_VAR_CENSUS=order=qcom,samsung,hw,servicemanager,ueventd occ={var_occ_row} distinct={var_dist_row} union={len(c['var_union'])} method=regex-dollar-brace-name-capture",
        f"LOGFSNEW97_QCOM_VARS=distinct={len(q_var[2]) if q_var else '?'} names={','.join(q_var[2]) if q_var else ''} bootdevice_occ={q_var[3].get('ro.boot.bootdevice', 0) if q_var else '?'}",
        f"LOGFSNEW97_USBCONTROLLER=substr={usb_sub_row} exact_var={usb_exact_row} bare_lines={len(usb_bare_all)} bare_qcom49={usb_bare_str} method=bare-line-substr-and-no-dollar-brace",
        f"LOGFSNEW97_PROPERTY_TRIGGERS=counts={prop_counts_row} total={prop_total} qcom49={q_prop49} drift={'MATCH' if q_prop49=='on property:ro.boot.usbcontroller=*' else 'DRIFT'} method=stripped-startswith-on-property-colon",
        f"LOGFSNEW97_HW_TRIGGERS=count={len(c['hw_triggers'])} lines={hw_trig_lines} drift={'MATCH' if len(c['hw_triggers'])==11 else 'DRIFT'} first3={hw_first3} method=stripped-startswith-on-property",
        f"LOGFSNEW97_HW_PNAMES=distinct={len(c['hw_pnames'])} names={','.join(c['hw_pnames'])} method=between-on-property-and-first-eq-stripped",
        f"LOGFSNEW97_HW_VARS=distinct={len(c['hw_var_distinct'])} names={','.join(c['hw_var_distinct'])} top3={hw_top3}",
        f"LOGFSNEW97_VAR_OVERLAP_QCOM=count={len(c['var_overlap_qcom'])} names={','.join(c['var_overlap_qcom'])} method=hw-distinct-intersect-qcom-distinct6-in-hw-order",
        f"LOGFSNEW97_QCOM_BLOCK49-62=lines=49-62 trigger:{c['qblock49_counts'].get('trigger',0)},command:{c['qblock49_counts'].get('command',0)},comment:{c['qblock49_counts'].get('comment',0)},blank:{c['qblock49_counts'].get('blank',0)},other:{c['qblock49_counts'].get('other',0)} cmd_lines={qb_cmd_lines} line50text={qb_line50} recheck={'MATCH' if qb_line50=='    setprop sys.usb.controller ${ro.boot.usbcontroller}' else 'DRIFT'} method=block49-slice-lane11-classify",
        f"LOGFSNEW97_USBCONFIG_TRIGGERS=count={len(c['usbconfig_triggers'])} lines={uc_lines} drift={'MATCH' if len(c['usbconfig_triggers'])==10 else 'DRIFT'} l164={uc_by.get(164, '')} l167={uc_by.get(167, '')} method=pname-segment-eq-sys.usb.config",
        f"LOGFSNEW97_BLOCK132-163=trigger:{c['slice132_counts'].get('trigger',0)},command:{c['slice132_counts'].get('command',0)},comment:{c['slice132_counts'].get('comment',0)},blank:{c['slice132_counts'].get('blank',0)},other:{c['slice132_counts'].get('other',0)} sum={sum(c['slice132_counts'].values())} first_cmd={s132_first} cmd_count={len(c['slice132_cmds'])} method=slice132-163-lane11-classify",
        f"LOGFSNEW97_HW_VAR_TOP3=top1={c['hw_var_top3'][0][0]}:{c['hw_var_top3'][0][1]},top2={c['hw_var_top3'][1][0]}:{c['hw_var_top3'][1][1]},top3={c['hw_var_top3'][2][0]}:{c['hw_var_top3'][2][1]} top1_lines={top1_lines_str} method=lane18-var-regex-occ-per-distinct",
        f"LOGFSNEW97_VAR_VS_PROPERTY=var_exact={c['usb_var_exact']} substr_raw={c['usb_substr_raw']} trigger_count={len(c['usbconfig_triggers'])} statement=var{c['usb_var_exact']}-substr{c['usb_substr_raw']}-incl-configfs-and-var-triggers{len(c['usbconfig_triggers'])}-no-inference method=exact-var-count-vs-raw-substr-count",
        f"LOGFSNEW97_BLOCK_RECOUNT=trigger:{c['slice132_counts'].get('trigger',0)},command:{c['slice132_counts'].get('command',0)},comment:{c['slice132_counts'].get('comment',0)},blank:{c['slice132_counts'].get('blank',0)},other:{c['slice132_counts'].get('other',0)} sum={sum(c['slice132_counts'].values())} drift={'MATCH-lane20' if dict(c['slice132_counts'])=={'trigger':4,'command':23,'comment':1,'blank':4} else 'DRIFT'} method=slice132-163-lane11-classify",
        f"LOGFSNEW97_ON_LINES_BLOCK=count={len(c['on_block'])} lines={','.join(str(n) for n,_l in c['on_block'])} onprop_subset={len(c['onprop_block'])}@{','.join(str(n) for n,_l in c['onprop_block']) if c['onprop_block'] else 'none'} reconcile=on{len(c['on_block'])}-equals-trigger{c['slice132_counts'].get('trigger',0)}-onprop{len(c['onprop_block'])} method=stripped-startswith-on-space",
        f"LOGFSNEW97_BLOCK_VERBS=distinct={len(c['cmd_verbs_distinct'])} verbs={','.join(c['cmd_verbs_distinct'])} counts={verb_counts_str} first133={c['slice132_cmds'][0][1] if c['slice132_cmds'] and c['slice132_cmds'][0][0]==133 else 'none'} last162={c['slice132_cmds'][-1][1] if c['slice132_cmds'] else ''} method=first-whitespace-token",
        f"LOGFSNEW97_TOP1_DETAIL=count={len(c['top1_texts'])} hasvar_yes={top1_hasvar_yes} line222eqLast={'yes' if len(c['hw_lines'])==222 and c['top1_texts'] and c['top1_texts'][-1][0]==222 and c['top1_texts'][-1][1]==c['hw_lines'][221] else 'no'} l174={c['top1_texts'][0][1] if c['top1_texts'] else ''} method=full-text-at-top1-lines",
        f"LOGFSNEW97_TOP1_GAPS=gaps={','.join(str(g) for g in c['top1_gaps'])} largest={_lrg_gap}pair{_lrg_pair[0]}-{_lrg_pair[1]} method=consecutive-line-diffs",
        f"LOGFSNEW97_RAW_DECOMP=raw_lines={len(c['raw_lines'])} raw_occ={c['usb_substr_raw']} raw_notvar_lines={len(c['raw_notvar'])} notvar={','.join(str(n) for n,_l in c['raw_notvar'])} method=contains-substr-vs-contains-exact-var",
        f"LOGFSNEW97_ON_DETAIL=lines135,150,157 token2={on_token2_str} l135={on_by_line.get(135, '')} l150={on_by_line.get(150, '')} l157={on_by_line.get(157, '')} l132={on_by_line.get(132, '')} method=whitespace-split-token2",
        f"LOGFSNEW97_MOUNTS3=count={len(c['mounts_block'])} lines={','.join(str(n) for n,_t2,_l in c['mounts_block'])} token2={mount_token2_str} mount2={mount2_text} method=verb-first-token-eq-mount",
        f"LOGFSNEW97_WRITES10=count={len(c['writes_block'])} lines={writes_lines_str} last155={c['writes_block'][-1][2] if c['writes_block'] else ''} method=verb-first-token-eq-write",
        f"LOGFSNEW97_RAW_NOTVAR13=count={len(c['raw_notvar'])} lines={notvar_lines_str} first13={c['raw_notvar'][0][1] if c['raw_notvar'] else ''} method=contains-substr-not-exact-var",
        f"LOGFSNEW97_LINES150_157=l150={on_by_line.get(150, '')} l157={on_by_line.get(157, '')} token2_150={_on_t2.get(150, '')} token2_157={_on_t2.get(157, '')} l135recheck={'yes-agree-lane22' if on_by_line.get(135)=='on fs && property:sys.usb.configfs=1' else 'no'} method=whitespace-split-token2",
        f"LOGFSNEW97_MOUNTS_1_3=mount1={_m1[0]}:{_m1[2]} mount3line={_m3[0]} mount3={_m3[2]} method=file-order-mounts",
        f"LOGFSNEW97_WRITE138=text={c['write138_text']} toks={_w138_toks} dollarbrace_count={_w138_db} method=whitespace-split-plus-substr-count",
        f"LOGFSNEW97_CONFIGFS_CENSUS_HW=lines={len(c['configfs_hits'])} occ={c['configfs_occ']} first={c['configfs_hits'][0][0] if c['configfs_hits'] else 'none'} line#s={','.join(str(n) for n,_l in c['configfs_hits'])} method=CS-substring-contains-configfs",
        f"LOGFSNEW97_LINE157=text={_l157} token2={second_token(_l157)} configfs0={'yes' if 'configfs=0' in _l157 else 'no'} configfs1={'yes' if 'configfs=1' in _l157 else 'no'} {_cfs_val}-present method=substring-presence-token2-recheck",
        f"LOGFSNEW97_LINES139_151=l139class={classify_line(c['hw_l139'])} l139={c['hw_l139']} l151={c['hw_l151']} method=lane11-classify",
        f"LOGFSNEW97_USB_GADGET_CENSUS_HW=lines={len(c['usb_gadget_hits'])} occ={c['usb_gadget_occ']} first={c['usb_gadget_hits'][0][0] if c['usb_gadget_hits'] else 'none'} line#s={','.join(str(n) for n,_l in c['usb_gadget_hits'])} method=CS-substring-contains",
        f"LOGFSNEW97_IDVENDOR_IDPRODUCT=idVendor_lines={len(c['idvendor_hits'])} idVendor#s={','.join(str(n) for n,_l in c['idvendor_hits'])} idProduct_lines={len(c['idproduct_hits'])} idProduct#s={','.join(str(n) for n,_l in c['idproduct_hits'])} method=CS-substring-contains",
        f"LOGFSNEW97_LINE157_FULL=text={_l157} andand_count={_l157.count('&&')} property_count={_l157.count('property:')} method=str-count-substrings",
        f"LOGFSNEW97_LINE139_FULL=text={c['hw_l139']} verb={_l139_toks[0] if _l139_toks else ''} tokens={len(_l139_toks)} class={classify_line(c['hw_l139'])} method=first-token-split-count",
        f"LOGFSNEW97_LINE152_FULL=text={_l152} idVendor_count={_l152.count('idVendor')} dollarbrace_count={_l152.count('${')} method=str-count-substrings",
        f"LOGFSNEW97_IDPRODUCT6=count={len(c['idproduct_hits'])} lines={','.join(str(n) for n,_l in c['idproduct_hits'])} first177={c['idproduct_hits'][0][1] if c['idproduct_hits'] else ''} method=CS-substring-contains",
        f"LOGFSNEW97_LINE157_TOKENS=tokens={len(_l157toks)} token3={_l157_t3} text={_l157} method=whitespace-split-token-count",
        f"LOGFSNEW97_LINE139_TOKEN3=tokens={len(_l139_toks)} token3={_l139_t3} recheck3={'yes-lane25' if len(_l139_toks)==3 else 'no'} method=whitespace-split-token3",
        f"LOGFSNEW97_LINES138_140=verb138={_v138} verb140={_v140} agree138={'yes-lane23' if _agree138 else 'differ'} l138={c['hw_l138']} l140={c['hw_l140']} method=first-token-verbatim-recheck",
        f"LOGFSNEW97_MKDIR_CENSUS_HW=lines={len(c['mkdir_hits'])} occ={c['mkdir_occ']} line#s={','.join(str(n) for n,_l in c['mkdir_hits'])} method=CS-substring-contains-mkdir",
        f"LOGFSNEW97_LINES158_159=l158class={classify_line(c['hw_l158'])} l159class={classify_line(c['hw_l159'])} l158={c['hw_l158']} l159={c['hw_l159']} method=lane11-classify",
        f"LOGFSNEW97_LINE140_FULL=text={c['hw_l140']} tokens={len(c['hw_l140'].split())} dollarbrace_count={c['hw_l140'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR20=count={len(c['mkdir_hits'])} tenth={_mkdir_tenth} block_subset={len(c['mkdir_block_subset'])} subset={','.join(str(n) for n in c['mkdir_block_subset'])} method=CS-substring-contains-mkdir-index10",
        f"LOGFSNEW97_RECHECK139_138_140=verb139={_l139_toks[0] if _l139_toks else ''} token3_139={_l139_t3} verb138={_v138} verb140={_v140} method=first-token-token3-recheck",
        f"LOGFSNEW97_LINE158_FULL=text={c['hw_l158']} verb={_l158toks[0] if _l158toks else ''} tokens={len(_l158toks)} method=first-token-split-count",
        f"LOGFSNEW97_LINES159_160=l159class={classify_line(c['hw_l159'])} l160class={classify_line(c['hw_l160'])} l159={c['hw_l159']} method=lane11-classify",
        f"LOGFSNEW97_LINE141_FULL=text={c['hw_l141']} tokens={len(c['hw_l141'].split())} dollarbrace_count={c['hw_l141'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR11=eleventh={_mkdir_11th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index11",
        f"LOGFSNEW97_LINE159_FULL=text={c['hw_l159']} verb={_l159toks[0] if _l159toks else ''} tokens={len(_l159toks)} method=first-token-split-count",
        f"LOGFSNEW97_LINES160_161=l160class={classify_line(c['hw_l160'])} l161class={classify_line(c['hw_l161'])} l160={c['hw_l160']} method=lane11-classify",
        f"LOGFSNEW97_LINE142_FULL=text={c['hw_l142']} tokens={len(c['hw_l142'].split())} dollarbrace_count={c['hw_l142'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR12=twelfth={_mkdir_12th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index12",
        f"LOGFSNEW97_LINE160_FULL=text={c['hw_l160']} verb={_l160toks[0] if _l160toks else ''} tokens={len(_l160toks)} method=first-token-split-count",
        f"LOGFSNEW97_LINES161_162=l161class={classify_line(c['hw_l161'])} l162class={classify_line(c['hw_l162'])} l161={c['hw_l161']} method=lane11-classify",
        f"LOGFSNEW97_LINE143_FULL=text={c['hw_l143']} tokens={len(c['hw_l143'].split())} dollarbrace_count={c['hw_l143'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR13=thirteenth={_mkdir_13th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index13",
        f"LOGFSNEW97_LINE161_FULL=text={c['hw_l161']} verb={_l161toks[0] if _l161toks else ''} tokens={len(_l161toks)} method=first-token-split-count",
        f"LOGFSNEW97_LINES162_163=l162class={classify_line(c['hw_l162'])} l163class={classify_line(c['hw_l163'])} l162={c['hw_l162']} method=lane11-classify",
        f"LOGFSNEW97_LINE144_FULL=text={c['hw_l144']} tokens={len(c['hw_l144'].split())} dollarbrace_count={c['hw_l144'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR14=fourteenth={_mkdir_14th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index14",
        f"LOGFSNEW97_LINE162_FULL=text={c['hw_l162']} verb={_l162toks[0] if _l162toks else ''} tokens={len(_l162toks)} method=first-token-split-count",
        f"LOGFSNEW97_LINES163_164=l163class={classify_line(c['hw_l163'])} l164class={classify_line(c['hw_l164'])} l163={c['hw_l163']!r} method=lane11-classify",
        f"LOGFSNEW97_LINE145_FULL=text={c['hw_l145']} tokens={len(c['hw_l145'].split())} dollarbrace_count={c['hw_l145'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR15=fifteenth={_mkdir_15th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index15",
        f"LOGFSNEW97_LINE164=class={classify_line(c['hw_l164'])} text={c['hw_l164']} tokens={len(c['hw_l164'].split())} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE146_FULL=text={c['hw_l146']} tokens={len(c['hw_l146'].split())} dollarbrace_count={c['hw_l146'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE163_RECHECK=class={classify_line(c['hw_l163'])} rawlen={len(c['hw_l163'])} method=lane11-classify-len",
        f"LOGFSNEW97_MKDIR16=sixteenth={_mkdir_16th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index16",
        f"LOGFSNEW97_LINE165=class={classify_line(c['hw_l165'])} text={c['hw_l165']} tokens={len(c['hw_l165'].split())} l166class={classify_line(c['hw_l166'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE147_FULL=text={c['hw_l147']} tokens={len(c['hw_l147'].split())} dollarbrace_count={c['hw_l147'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE164_RECHECK=tokens={len(c['hw_l164'].split())} config_substr_count={c['hw_l164'].count('sys.usb.config')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR17=seventeenth={_mkdir_17th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index17",
        f"LOGFSNEW97_LINE166=class={classify_line(c['hw_l166'])} text={c['hw_l166']!r} tokens={len(c['hw_l166'].split())} l167class={classify_line(c['hw_l167'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE148_FULL=text={c['hw_l148']} tokens={len(c['hw_l148'].split())} dollarbrace_count={c['hw_l148'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE165_RECHECK=tokens={len(_l165toks)} verb={_l165toks[0] if _l165toks else ''} adbd_count={c['hw_l165'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR18=eighteenth={_mkdir_18th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index18",
        f"LOGFSNEW97_LINE167=class={classify_line(c['hw_l167'])} text={c['hw_l167']} tokens={len(c['hw_l167'].split())} l168class={classify_line(c['hw_l168'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE149_FULL=text={c['hw_l149']!r} tokens={len(c['hw_l149'].split())} dollarbrace_count={c['hw_l149'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE166_RECHECK=rawlen={len(c['hw_l166'])} tokens={len(c['hw_l166'].split())} method=len-split-count",
        f"LOGFSNEW97_MKDIR19=nineteenth={_mkdir_19th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index19",
        f"LOGFSNEW97_LINE168=class={classify_line(c['hw_l168'])} text={c['hw_l168']} tokens={len(c['hw_l168'].split())} l169class={classify_line(c['hw_l169'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE150_FULL=text={c['hw_l150']} tokens={len(c['hw_l150'].split())} dollarbrace_count={c['hw_l150'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE167_RECHECK=tokens={len(c['hw_l167'].split())} config_substr_count={c['hw_l167'].count('sys.usb.config')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR20=twentieth={_mkdir_20th} count20={len(c['mkdir_hits'])} method=CS-substring-contains-mkdir-index20",
        f"LOGFSNEW97_LINE169=class={classify_line(c['hw_l169'])} text={c['hw_l169']!r} tokens={len(c['hw_l169'].split())} l170class={classify_line(c['hw_l170'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE151_FULL=text={c['hw_l151']} tokens={len(c['hw_l151'].split())} dollarbrace_count={c['hw_l151'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE168_RECHECK=tokens={len(c['hw_l168'].split())} fastbootd_count={c['hw_l168'].count('fastbootd')} method=split-count-substr-count",
        f"LOGFSNEW97_MKDIR_EXHAUSTED=count20={len(c['mkdir_hits'])} twentieth={c['mkdir_hits'][19][0] if len(c['mkdir_hits'])>19 else 0} method=CS-substring-contains-mkdir-recheck",
        f"LOGFSNEW97_LINE170=class={classify_line(c['hw_l170'])} text={c['hw_l170']} tokens={len(c['hw_l170'].split())} l171class={classify_line(c['hw_l171'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE152_FULL=text={c['hw_l152']} tokens={len(c['hw_l152'].split())} dollarbrace_count={c['hw_l152'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE169_RECHECK=rawlen={len(c['hw_l169'])} tokens={len(c['hw_l169'].split())} method=len-split-count",
        f"LOGFSNEW97_LINE151_RECHECK=aliases_count={c['hw_l151'].count('aliases')} verb={c['hw_l151'].split()[0] if c['hw_l151'].split() else ''} method=substr-count-first-token",
        f"LOGFSNEW97_LINE171=class={classify_line(c['hw_l171'])} text={c['hw_l171']} tokens={len(c['hw_l171'].split())} l172class={classify_line(c['hw_l172'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE153_FULL=text={c['hw_l153']} tokens={len(c['hw_l153'].split())} dollarbrace_count={c['hw_l153'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE170_RECHECK=tokens={len(c['hw_l170'].split())} configfs_count={c['hw_l170'].count('sys.usb.configfs')} andand_count={c['hw_l170'].count('&&')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE152_RECHECK=vid_substr=${{ro.recovery.usb.vid}} present={'yes' if '${ro.recovery.usb.vid}' in c['hw_l152'] else 'no'} method=substr-contains",
        f"LOGFSNEW97_LINE172=class={classify_line(c['hw_l172'])} text={c['hw_l172']} tokens={len(c['hw_l172'].split())} l173class={classify_line(c['hw_l173'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE154_FULL=text={c['hw_l154']} tokens={len(c['hw_l154'].split())} dollarbrace_count={c['hw_l154'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE171_RECHECK=tokens={len(c['hw_l171'].split())} verb={c['hw_l171'].split()[0] if c['hw_l171'].split() else ''} adbd_count={c['hw_l171'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE153_RECHECK=iManufacturer_count={c['hw_l153'].count('iManufacturer')} manufacturer_var_count={c['hw_l153'].count(chr(36) + '{ro.product.manufacturer}')} method=substr-count",
        f"LOGFSNEW97_LINE173=class={classify_line(c['hw_l173'])} text={c['hw_l173']} tokens={len(c['hw_l173'].split())} l174class={classify_line(c['hw_l174'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE155_FULL=text={c['hw_l155']} tokens={len(c['hw_l155'].split())} dollarbrace_count={c['hw_l155'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE172_RECHECK=tokens={len(c['hw_l172'].split())} verb={c['hw_l172'].split()[0] if c['hw_l172'].split() else ''} fastbootd_count={c['hw_l172'].count('fastbootd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE154_RECHECK=iProduct_count={c['hw_l154'].count('iProduct')} model_var_count={c['hw_l154'].count(chr(36) + '{ro.product.model}')} method=substr-count",
        f"LOGFSNEW97_LINE174=class={classify_line(c['hw_l174'])} text={c['hw_l174']} tokens={len(c['hw_l174'].split())} l175class={classify_line(c['hw_l175'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE156_FULL=text={c['hw_l156']!r} tokens={len(c['hw_l156'].split())} dollarbrace_count={c['hw_l156'].count('${')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE173_RECHECK=tokens={len(c['hw_l173'].split())} enable_count={c['hw_l173'].count('enable')} trail0={'yes' if c['hw_l173'].endswith(' 0') else 'no'} method=split-count-substr-endswith",
        f"LOGFSNEW97_LINE155_RECHECK=iSerial_count={c['hw_l155'].count('iSerial')} serialno_var_count={c['hw_l155'].count(chr(36) + '{ro.serialno}')} method=substr-count",
        f"LOGFSNEW97_LINE175=class={classify_line(c['hw_l175'])} text={c['hw_l175']!r} tokens={len(c['hw_l175'].split())} l176class={classify_line(c['hw_l176'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE157_FULL=text={c['hw_l157']} tokens={len(c['hw_l157'].split())} property_count={c['hw_l157'].count('property:')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE174_RECHECK=tokens={len(c['hw_l174'].split())} verb={c['hw_l174'].split()[0] if c['hw_l174'].split() else ''} state_count={c['hw_l174'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE156_RECHECK=rawlen={len(c['hw_l156'])} class={classify_line(c['hw_l156'])} method=len-classify",
        f"LOGFSNEW97_LINE176=class={classify_line(c['hw_l176'])} text={c['hw_l176']} tokens={len(c['hw_l176'].split())} l177class={classify_line(c['hw_l177'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE158_FULL=text={c['hw_l158']} tokens={len(c['hw_l158'].split())} count0775={c['hw_l158'].count('0775')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE175_RECHECK=tokens={len(c['hw_l175'].split())} class={classify_line(c['hw_l175'])} rawlen={len(c['hw_l175'])} method=split-classify-len",
        f"LOGFSNEW97_LINE157_RECHECK=tokens={len(c['hw_l157'].split())} on_verbatim={c['hw_l157']} fs_count={c['hw_l157'].count('fs')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE177=class={classify_line(c['hw_l177'])} text={c['hw_l177']} tokens={len(c['hw_l177'].split())} idProduct_count={c['hw_l177'].count('idProduct')} l178class={classify_line(c['hw_l178'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE159_FULL=text={c['hw_l159']} tokens={len(c['hw_l159'].split())} usbffsadb_count={c['hw_l159'].count('usb-ffs/adb')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE176_RECHECK=tokens={len(c['hw_l176'].split())} configadb_count={c['hw_l176'].count('sys.usb.config=adb')} andand_count={c['hw_l176'].count('&&')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE158_RECHECK=count0775={c['hw_l158'].count('0775')} verb={c['hw_l158'].split()[0] if c['hw_l158'].split() else ''} method=substr-count-first-token",
        f"LOGFSNEW97_LINE178=class={classify_line(c['hw_l178'])} text={c['hw_l178']} tokens={len(c['hw_l178'].split())} l179class={classify_line(c['hw_l179'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE160_FULL=text={c['hw_l160']} tokens={len(c['hw_l160'].split())} verb={c['hw_l160'].split()[0] if c['hw_l160'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE177_RECHECK=tokens={len(c['hw_l177'].split())} idProduct_count={c['hw_l177'].count('idProduct')} adbpid_var_present={'yes' if (chr(36) + '{ro.recovery.usb.adb.pid}') in c['hw_l177'] else 'no'} method=split-count-substr",
        f"LOGFSNEW97_LINE159_RECHECK=tokens={len(c['hw_l159'].split())} count0770={c['hw_l159'].count('0770')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE179=class={classify_line(c['hw_l179'])} text={c['hw_l179']} tokens={len(c['hw_l179'].split())} l180class={classify_line(c['hw_l180'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE161_FULL=text={c['hw_l161']} tokens={len(c['hw_l161'].split())} fastboot_count={c['hw_l161'].count('fastboot')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE178_RECHECK=tokens={len(c['hw_l178'].split())} functions_count={c['hw_l178'].count('functions')} trailing_adb={'yes' if c['hw_l178'].endswith(' adb') else 'no'} method=split-count-substr-endswith",
        f"LOGFSNEW97_LINE160_RECHECK=verb={c['hw_l160'].split()[0] if c['hw_l160'].split() else ''} functionfs_count={c['hw_l160'].count('functionfs')} uid2000_present={'yes' if 'uid=2000' in c['hw_l160'] else 'no'} method=first-token-substr-count",
        f"LOGFSNEW97_LINE180=class={classify_line(c['hw_l180'])} text={c['hw_l180']} tokens={len(c['hw_l180'].split())} l181class={classify_line(c['hw_l181'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE162_FULL=text={c['hw_l162']} tokens={len(c['hw_l162'].split())} verb={c['hw_l162'].split()[0] if c['hw_l162'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE179_RECHECK=tokens={len(c['hw_l179'].split())} enable_count={c['hw_l179'].count('enable')} trail1={'yes' if c['hw_l179'].endswith(' 1') else 'no'} method=split-count-substr-endswith",
        f"LOGFSNEW97_LINE161_RECHECK=tokens={len(c['hw_l161'].split())} systemsystem_count={c['hw_l161'].count('system system')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE181=class={classify_line(c['hw_l181'])} text={c['hw_l181']!r} tokens={len(c['hw_l181'].split())} l182class={classify_line(c['hw_l182'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE163_FULL=text={c['hw_l163']!r} tokens={len(c['hw_l163'].split())} class={classify_line(c['hw_l163'])} method=split-count-classify",
        f"LOGFSNEW97_LINE180_RECHECK=tokens={len(c['hw_l180'].split())} verb={c['hw_l180'].split()[0] if c['hw_l180'].split() else ''} state_count={c['hw_l180'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE162_RECHECK=verb={c['hw_l162'].split()[0] if c['hw_l162'].split() else ''} rmode_present={'yes' if 'rmode=0770' in c['hw_l162'] else 'no'} uid1000_count={c['hw_l162'].count('uid=1000')} method=first-token-substr-count",
        f"LOGFSNEW97_LINE182=class={classify_line(c['hw_l182'])} text={c['hw_l182']} tokens={len(c['hw_l182'].split())} l183class={classify_line(c['hw_l183'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE164_FULL=text={c['hw_l164']} tokens={len(c['hw_l164'].split())} configadb_count={c['hw_l164'].count('sys.usb.config=adb')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE181_RECHECK=class={classify_line(c['hw_l181'])} rawlen={len(c['hw_l181'])} method=classify-len",
        f"LOGFSNEW97_CONFIGFS0_CENSUS=count={len(c['configfs0_hits'])} lines={','.join(str(n) for n,_l in c['configfs0_hits'])} method=CS-substring-contains",
        f"LOGFSNEW97_LINE183=class={classify_line(c['hw_l183'])} text={c['hw_l183']} tokens={len(c['hw_l183'].split())} l184class={classify_line(c['hw_l184'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE165_FULL=text={c['hw_l165']} tokens={len(c['hw_l165'].split())} adbd_count={c['hw_l165'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE182_RECHECK=tokens={len(c['hw_l182'].split())} sideload_count={c['hw_l182'].count('sideload')} configfs0_count={c['hw_l182'].count('configfs=0')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE164_RECHECK=tokens={len(c['hw_l164'].split())} onprop_count={c['hw_l164'].count('on property:')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE184=class={classify_line(c['hw_l184'])} text={c['hw_l184']} tokens={len(c['hw_l184'].split())} l185class={classify_line(c['hw_l185'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE166=class={classify_line(c['hw_l166'])} text={c['hw_l166']!r} tokens={len(c['hw_l166'].split())} rawlen={len(c['hw_l166'])} method=classify-split-len",
        f"LOGFSNEW97_LINE183_RECHECK=tokens={len(c['hw_l183'].split())} idProduct_count={c['hw_l183'].count('idProduct')} adbpid_var_present={'yes' if (chr(36) + '{ro.recovery.usb.adb.pid}') in c['hw_l183'] else 'no'} method=split-count-substr",
        f"LOGFSNEW97_LINE165_RECHECK=tokens={len(c['hw_l165'].split())} verb={c['hw_l165'].split()[0] if c['hw_l165'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE185=class={classify_line(c['hw_l185'])} text={c['hw_l185']} tokens={len(c['hw_l185'].split())} l186class={classify_line(c['hw_l186'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE167_FULL=text={c['hw_l167']} tokens={len(c['hw_l167'].split())} fastboot_count={c['hw_l167'].count('fastboot')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE184_RECHECK=tokens={len(c['hw_l184'].split())} functions_count={c['hw_l184'].count('functions')} trailing_adb={'yes' if c['hw_l184'].endswith(' adb') else 'no'} method=split-count-substr-endswith",
        f"LOGFSNEW97_LINE166_RECHECK=class={classify_line(c['hw_l166'])} rawlen={len(c['hw_l166'])} method=classify-len",
        f"LOGFSNEW97_LINE186=class={classify_line(c['hw_l186'])} text={c['hw_l186']} tokens={len(c['hw_l186'].split())} l187class={classify_line(c['hw_l187'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE168_FULL=text={c['hw_l168']} tokens={len(c['hw_l168'].split())} fastbootd_count={c['hw_l168'].count('fastbootd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE185_RECHECK=tokens={len(c['hw_l185'].split())} enable_count={c['hw_l185'].count('enable')} trail1={'yes' if c['hw_l185'].endswith(' 1') else 'no'} method=split-count-substr-endswith",
        f"LOGFSNEW97_LINE167_RECHECK=tokens={len(c['hw_l167'].split())} configfastboot_count={c['hw_l167'].count('sys.usb.config=fastboot')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE187=class={classify_line(c['hw_l187'])} text={c['hw_l187']!r} tokens={len(c['hw_l187'].split())} l188class={classify_line(c['hw_l188'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE169=class={classify_line(c['hw_l169'])} text={c['hw_l169']!r} tokens={len(c['hw_l169'].split())} rawlen={len(c['hw_l169'])} method=classify-split-len",
        f"LOGFSNEW97_LINE186_RECHECK=tokens={len(c['hw_l186'].split())} state_count={c['hw_l186'].count('sys.usb.state')} verb={c['hw_l186'].split()[0] if c['hw_l186'].split() else ''} method=split-count-substr-count",
        f"LOGFSNEW97_LINE168_RECHECK=tokens={len(c['hw_l168'].split())} verb={c['hw_l168'].split()[0] if c['hw_l168'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE188=class={classify_line(c['hw_l188'])} text={c['hw_l188']} tokens={len(c['hw_l188'].split())} l189class={classify_line(c['hw_l189'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE170_FULL=text={c['hw_l170']} tokens={len(c['hw_l170'].split())} configfs0_count={c['hw_l170'].count('sys.usb.configfs=0')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE187_RECHECK=class={classify_line(c['hw_l187'])} rawlen={len(c['hw_l187'])} method=classify-len",
        f"LOGFSNEW97_LINE186_RECHECK=setpropstate_count={c['hw_l186'].count('setprop sys.usb.state')} tokens={len(c['hw_l186'].split())} method=substr-count-split-count",
        f"LOGFSNEW97_LINE189=class={classify_line(c['hw_l189'])} text={c['hw_l189']} tokens={len(c['hw_l189'].split())} l190class={classify_line(c['hw_l190'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE171_FULL=text={c['hw_l171']} tokens={len(c['hw_l171'].split())} stop_count={c['hw_l171'].count('stop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE188_RECHECK=tokens={len(c['hw_l188'].split())} configfs0_count={c['hw_l188'].count('sys.usb.configfs=0')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE170_RECHECK=tokens={len(c['hw_l170'].split())} confignone_count={c['hw_l170'].count('config=none')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE190=class={classify_line(c['hw_l190'])} text={c['hw_l190']} tokens={len(c['hw_l190'].split())} l191class={classify_line(c['hw_l191'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE172_FULL=text={c['hw_l172']} tokens={len(c['hw_l172'].split())} fastbootd_count={c['hw_l172'].count('fastbootd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE189_RECHECK=tokens={len(c['hw_l189'].split())} fastbootpid_count={c['hw_l189'].count('ro.recovery.usb.fastboot.pid')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE171_RECHECK=tokens={len(c['hw_l171'].split())} adbd_count={c['hw_l171'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE191=class={classify_line(c['hw_l191'])} text={c['hw_l191']} tokens={len(c['hw_l191'].split())} l192class={classify_line(c['hw_l192'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE173_FULL=text={c['hw_l173']} tokens={len(c['hw_l173'].split())} enable_count={c['hw_l173'].count('enable')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE190_RECHECK=tokens={len(c['hw_l190'].split())} functionsfb_count={c['hw_l190'].count('functions fastboot')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE172_RECHECK=tokens={len(c['hw_l172'].split())} verb={c['hw_l172'].split()[0] if c['hw_l172'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE192=class={classify_line(c['hw_l192'])} text={c['hw_l192']} tokens={len(c['hw_l192'].split())} l193class={classify_line(c['hw_l193'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE174_FULL=text={c['hw_l174']} tokens={len(c['hw_l174'].split())} state_count={c['hw_l174'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE191_RECHECK=tokens={len(c['hw_l191'].split())} trail1={'yes' if c['hw_l191'].endswith(' 1') else 'no'} enablepath_count={c['hw_l191'].count('android0/enable')} method=split-count-endswith-substr",
        f"LOGFSNEW97_LINE173_RECHECK=tokens={len(c['hw_l173'].split())} trail0={'yes' if c['hw_l173'].endswith(' 0') else 'no'} method=split-count-endswith",
        f"LOGFSNEW97_LINE193=class={classify_line(c['hw_l193'])} text={c['hw_l193']!r} tokens={len(c['hw_l193'].split())} l194class={classify_line(c['hw_l194'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE175=class={classify_line(c['hw_l175'])} text={c['hw_l175']!r} tokens={len(c['hw_l175'].split())} rawlen={len(c['hw_l175'])} method=classify-split-len",
        f"LOGFSNEW97_LINE192_RECHECK=tokens={len(c['hw_l192'].split())} state_count={c['hw_l192'].count('sys.usb.state')} verb={c['hw_l192'].split()[0] if c['hw_l192'].split() else ''} method=split-count-substr-count",
        f"LOGFSNEW97_LINE174_RECHECK=tokens={len(c['hw_l174'].split())} setpropstate_count={c['hw_l174'].count('setprop sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE194=class={classify_line(c['hw_l194'])} text={c['hw_l194']} tokens={len(c['hw_l194'].split())} l195class={classify_line(c['hw_l195'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE176_FULL=text={c['hw_l176']} tokens={len(c['hw_l176'].split())} configadb_count={c['hw_l176'].count('sys.usb.config=adb')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE174_RECHECK=tokens={len(c['hw_l174'].split())} setpropstate_count={c['hw_l174'].count('setprop sys.usb.state')} method=substr-count-split-count",
        f"LOGFSNEW97_LINE192_RECHECK=tokens={len(c['hw_l192'].split())} verb={c['hw_l192'].split()[0] if c['hw_l192'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE195=class={classify_line(c['hw_l195'])} text={c['hw_l195']} tokens={len(c['hw_l195'].split())} l196class={classify_line(c['hw_l196'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE177_FULL=text={c['hw_l177']} tokens={len(c['hw_l177'].split())} adbpid_count={c['hw_l177'].count('ro.recovery.usb.adb.pid')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE176_RECHECK=tokens={len(c['hw_l176'].split())} verb={c['hw_l176'].split()[0] if c['hw_l176'].split() else ''} method=split-count-first-token",
        f"LOGFSNEW97_LINE194_RECHECK=tokens={len(c['hw_l194'].split())} configfstrig_count={c['hw_l194'].count('# Configfs triggers')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE196=class={classify_line(c['hw_l196'])} text={c['hw_l196']} tokens={len(c['hw_l196'].split())} l197class={classify_line(c['hw_l197'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE178_FULL=text={c['hw_l178']} tokens={len(c['hw_l178'].split())} functions_count={c['hw_l178'].count('functions')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE177_RECHECK=tokens={len(c['hw_l177'].split())} adbpid_count={c['hw_l177'].count('ro.recovery.usb.adb.pid')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE195_RECHECK=tokens={len(c['hw_l195'].split())} confignone_count={c['hw_l195'].count('config=none')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE197=class={classify_line(c['hw_l197'])} text={c['hw_l197']} tokens={len(c['hw_l197'].split())} l198class={classify_line(c['hw_l198'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE179_FULL=text={c['hw_l179']} tokens={len(c['hw_l179'].split())} enable1_count={c['hw_l179'].count('enable 1')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE178_RECHECK=tokens={len(c['hw_l178'].split())} functionsadb_count={c['hw_l178'].count('functions adb')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE196_RECHECK=tokens={len(c['hw_l196'].split())} udc_count={c['hw_l196'].count('usb_gadget/g1/UDC')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE198=class={classify_line(c['hw_l198'])} text={c['hw_l198']} tokens={len(c['hw_l198'].split())} l199class={classify_line(c['hw_l199'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE180_FULL=text={c['hw_l180']} tokens={len(c['hw_l180'].split())} setprop_count={c['hw_l180'].count('setprop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE179_RECHECK=tokens={len(c['hw_l179'].split())} enable1_count={c['hw_l179'].count('enable 1')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE197_RECHECK=tokens={len(c['hw_l197'].split())} stopadbd_count={c['hw_l197'].count('stop adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE199=class={classify_line(c['hw_l199'])} text={c['hw_l199']} tokens={len(c['hw_l199'].split())} l200class={classify_line(c['hw_l200'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE181=class={classify_line(c['hw_l181'])} text={c['hw_l181']!r} tokens={len(c['hw_l181'].split())} l182class={classify_line(c['hw_l182'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE180_RECHECK=tokens={len(c['hw_l180'].split())} usbstate_count={c['hw_l180'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE198_RECHECK=tokens={len(c['hw_l198'].split())} stopfb_count={c['hw_l198'].count('stop fastbootd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE200=class={classify_line(c['hw_l200'])} text={c['hw_l200']} tokens={len(c['hw_l200'].split())} l201class={classify_line(c['hw_l201'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE182_FULL=text={c['hw_l182']} tokens={len(c['hw_l182'].split())} sideload_count={c['hw_l182'].count('sideload')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE181_RECHECK=tokens={len(c['hw_l181'].split())} class={classify_line(c['hw_l181'])} method=split-count-classify",
        f"LOGFSNEW97_LINE199_RECHECK=tokens={len(c['hw_l199'].split())} ffsready_count={c['hw_l199'].count('sys.usb.ffs.ready')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE201=class={classify_line(c['hw_l201'])} text={c['hw_l201']} tokens={len(c['hw_l201'].split())} l202class={classify_line(c['hw_l202'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE183_FULL=text={c['hw_l183']} tokens={len(c['hw_l183'].split())} idProduct_count={c['hw_l183'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE182_RECHECK=tokens={len(c['hw_l182'].split())} configsideload_count={c['hw_l182'].count('config=sideload')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE200_RECHECK=tokens={len(c['hw_l200'].split())} f1_count={c['hw_l200'].count('configs/b.1/f1')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE202=class={classify_line(c['hw_l202'])} text={c['hw_l202']!r} tokens={len(c['hw_l202'].split())} l203class={classify_line(c['hw_l203'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE184_FULL=text={c['hw_l184']} tokens={len(c['hw_l184'].split())} functions_count={c['hw_l184'].count('functions')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE183_RECHECK=tokens={len(c['hw_l183'].split())} idProduct_count={c['hw_l183'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE201_RECHECK=tokens={len(c['hw_l201'].split())} usbconfig_count={c['hw_l201'].count('sys.usb.config')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE203=class={classify_line(c['hw_l203'])} text={c['hw_l203']} tokens={len(c['hw_l203'].split())} l204class={classify_line(c['hw_l204'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE185_FULL=text={c['hw_l185']} tokens={len(c['hw_l185'].split())} enable_count={c['hw_l185'].count('enable')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE184_RECHECK=tokens={len(c['hw_l184'].split())} functions_count={c['hw_l184'].count('functions')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE202_RECHECK=tokens={len(c['hw_l202'].split())} class={classify_line(c['hw_l202'])} method=split-count-classify",
        f"LOGFSNEW97_LINE204=class={classify_line(c['hw_l204'])} text={c['hw_l204']} tokens={len(c['hw_l204'].split())} l205class={classify_line(c['hw_l205'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE186_FULL=text={c['hw_l186']} tokens={len(c['hw_l186'].split())} state_count={c['hw_l186'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE185_RECHECK=tokens={len(c['hw_l185'].split())} enable_count={c['hw_l185'].count('enable')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE203_RECHECK=tokens={len(c['hw_l203'].split())} class={classify_line(c['hw_l203'])} method=split-count-classify",
        f"LOGFSNEW97_LINE205=class={classify_line(c['hw_l205'])} text={c['hw_l205']} tokens={len(c['hw_l205'].split())} functions_count={c['hw_l205'].count('functions')} l206class={classify_line(c['hw_l206'])} method=lane11-classify-split-substr-count",
        f"LOGFSNEW97_LINE187_FULL=text={c['hw_l187']!r} tokens={len(c['hw_l187'].split())} class={classify_line(c['hw_l187'])} method=split-count-classify",
        f"LOGFSNEW97_LINE186_RECHECK=tokens={len(c['hw_l186'].split())} state_count={c['hw_l186'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE204_RECHECK=tokens={len(c['hw_l204'].split())} idProduct_count={c['hw_l204'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE206=class={classify_line(c['hw_l206'])} text={c['hw_l206']} tokens={len(c['hw_l206'].split())} l207class={classify_line(c['hw_l207'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE188_FULL=text={c['hw_l188']} tokens={len(c['hw_l188'].split())} class={classify_line(c['hw_l188'])} method=split-count-classify",
        f"LOGFSNEW97_LINE187_RECHECK=tokens={len(c['hw_l187'].split())} class={classify_line(c['hw_l187'])} method=split-count-classify",
        f"LOGFSNEW97_LINE205_RECHECK=tokens={len(c['hw_l205'].split())} configuration_count={c['hw_l205'].count('configuration')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE207=class={classify_line(c['hw_l207'])} text={c['hw_l207']} tokens={len(c['hw_l207'].split())} l208class={classify_line(c['hw_l208'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE189_FULL=text={c['hw_l189']} tokens={len(c['hw_l189'].split())} idProduct_count={c['hw_l189'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE188_RECHECK=tokens={len(c['hw_l188'].split())} class={classify_line(c['hw_l188'])} method=split-count-classify",
        f"LOGFSNEW97_LINE206_RECHECK=tokens={len(c['hw_l206'].split())} symlink_count={c['hw_l206'].count('symlink')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE208=class={classify_line(c['hw_l208'])} text={c['hw_l208']} tokens={len(c['hw_l208'].split())} l209class={classify_line(c['hw_l209'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE190_FULL=text={c['hw_l190']} tokens={len(c['hw_l190'].split())} functions_count={c['hw_l190'].count('functions')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE189_RECHECK=tokens={len(c['hw_l189'].split())} idProduct_count={c['hw_l189'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE207_RECHECK=tokens={len(c['hw_l207'].split())} udc_count={c['hw_l207'].count('UDC')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE209=class={classify_line(c['hw_l209'])} text={c['hw_l209']!r} tokens={len(c['hw_l209'].split())} l210class={classify_line(c['hw_l210'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE191_FULL=text={c['hw_l191']} tokens={len(c['hw_l191'].split())} enable_count={c['hw_l191'].count('enable')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE190_RECHECK=tokens={len(c['hw_l190'].split())} functions_count={c['hw_l190'].count('functions')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE208_RECHECK=tokens={len(c['hw_l208'].split())} state_count={c['hw_l208'].count('sys.usb.state')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE210=class={classify_line(c['hw_l210'])} text={c['hw_l210']} tokens={len(c['hw_l210'].split())} l211class={classify_line(c['hw_l211'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE192_FULL=text={c['hw_l192']} tokens={len(c['hw_l192'].split())} setprop_count={c['hw_l192'].count('setprop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE191_RECHECK=tokens={len(c['hw_l191'].split())} enable_count={c['hw_l191'].count('enable')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE209_RECHECK=tokens={len(c['hw_l209'].split())} class={classify_line(c['hw_l209'])} method=split-count-classify",
        f"LOGFSNEW97_LINE211=class={classify_line(c['hw_l211'])} text={c['hw_l211']} tokens={len(c['hw_l211'].split())} l212class={classify_line(c['hw_l212'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE193_FULL=text={c['hw_l193']!r} tokens={len(c['hw_l193'].split())} write_count={c['hw_l193'].count('write')} class={classify_line(c['hw_l193'])} method=split-count-substr-count-classify",
        f"LOGFSNEW97_LINE192_RECHECK=tokens={len(c['hw_l192'].split())} setprop_count={c['hw_l192'].count('setprop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE210_RECHECK=tokens={len(c['hw_l210'].split())} class={classify_line(c['hw_l210'])} method=split-count-classify",
        f"LOGFSNEW97_LINE212=class={classify_line(c['hw_l212'])} text={c['hw_l212']} tokens={len(c['hw_l212'].split())} l213class={classify_line(c['hw_l213'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE194_FULL=text={c['hw_l194']} tokens={len(c['hw_l194'].split())} configfs_count={c['hw_l194'].count('Configfs')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE193_RECHECK=tokens={len(c['hw_l193'].split())} class={classify_line(c['hw_l193'])} write_count={c['hw_l193'].count('write')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE211_RECHECK=tokens={len(c['hw_l211'].split())} idProduct_count={c['hw_l211'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE213=class={classify_line(c['hw_l213'])} text={c['hw_l213']} tokens={len(c['hw_l213'].split())} l214class={classify_line(c['hw_l214'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE195_FULL=text={c['hw_l195']} tokens={len(c['hw_l195'].split())} configfs_count={c['hw_l195'].count('sys.usb.configfs')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE194_RECHECK=tokens={len(c['hw_l194'].split())} configfs_count={c['hw_l194'].count('Configfs')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE212_RECHECK=tokens={len(c['hw_l212'].split())} configuration_count={c['hw_l212'].count('configuration')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE214=class={classify_line(c['hw_l214'])} text={c['hw_l214']} tokens={len(c['hw_l214'].split())} l215class={classify_line(c['hw_l215'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE196_FULL=text={c['hw_l196']} tokens={len(c['hw_l196'].split())} sysusb_count={c['hw_l196'].count('sys.usb')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE195_RECHECK=tokens={len(c['hw_l195'].split())} configfs_count={c['hw_l195'].count('sys.usb.configfs')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE213_RECHECK=tokens={len(c['hw_l213'].split())} symlink_count={c['hw_l213'].count('symlink')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE215=class={classify_line(c['hw_l215'])} text={c['hw_l215']} tokens={len(c['hw_l215'].split())} l216class={classify_line(c['hw_l216'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE197_FULL=text={c['hw_l197']} tokens={len(c['hw_l197'].split())} adbd_count={c['hw_l197'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE196_RECHECK=tokens={len(c['hw_l196'].split())} none_count={c['hw_l196'].count('none')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE214_RECHECK=tokens={len(c['hw_l214'].split())} controller_count={c['hw_l214'].count('sys.usb.controller')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE216=class={classify_line(c['hw_l216'])} text={c['hw_l216']!r} tokens={len(c['hw_l216'].split())} l217class={classify_line(c['hw_l217'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE198_FULL=text={c['hw_l198']} tokens={len(c['hw_l198'].split())} adbd_count={c['hw_l198'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE197_RECHECK=tokens={len(c['hw_l197'].split())} stop_count={c['hw_l197'].count('stop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE215_RECHECK=tokens={len(c['hw_l215'].split())} config_count={c['hw_l215'].count('sys.usb.config')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE217=class={classify_line(c['hw_l217'])} text={c['hw_l217']} tokens={len(c['hw_l217'].split())} l218class={classify_line(c['hw_l218'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE199_FULL=text={c['hw_l199']} tokens={len(c['hw_l199'].split())} adbd_count={c['hw_l199'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE198_RECHECK=tokens={len(c['hw_l198'].split())} fastbootd_count={c['hw_l198'].count('fastbootd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE216_RECHECK=tokens={len(c['hw_l216'].split())} class={classify_line(c['hw_l216'])} method=split-count-classify",
        f"LOGFSNEW97_LINE218=class={classify_line(c['hw_l218'])} text={c['hw_l218']} tokens={len(c['hw_l218'].split())} l219class={classify_line(c['hw_l219'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE200_FULL=text={c['hw_l200']} tokens={len(c['hw_l200'].split())} adbd_count={c['hw_l200'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE199_RECHECK=tokens={len(c['hw_l199'].split())} setprop_count={c['hw_l199'].count('setprop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE217_RECHECK=tokens={len(c['hw_l217'].split())} ffs_count={c['hw_l217'].count('sys.usb.ffs.ready')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE219=class={classify_line(c['hw_l219'])} text={c['hw_l219']} tokens={len(c['hw_l219'].split())} l220class={classify_line(c['hw_l220'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE201_FULL=text={c['hw_l201']} tokens={len(c['hw_l201'].split())} adbd_count={c['hw_l201'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE200_RECHECK=tokens={len(c['hw_l200'].split())} gadget_count={c['hw_l200'].count('usb_gadget')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE218_RECHECK=tokens={len(c['hw_l218'].split())} idProduct_count={c['hw_l218'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE220=class={classify_line(c['hw_l220'])} text={c['hw_l220']} tokens={len(c['hw_l220'].split())} l221class={classify_line(c['hw_l221'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE202_FULL=text={c['hw_l202']!r} tokens={len(c['hw_l202'].split())} adbd_count={c['hw_l202'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE201_RECHECK=tokens={len(c['hw_l201'].split())} setprop_count={c['hw_l201'].count('setprop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE219_RECHECK=tokens={len(c['hw_l219'].split())} configuration_count={c['hw_l219'].count('configuration')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE221=class={classify_line(c['hw_l221'])} text={c['hw_l221']} tokens={len(c['hw_l221'].split())} l222class={classify_line(c['hw_l222'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE203_FULL=text={c['hw_l203']} tokens={len(c['hw_l203'].split())} adbd_count={c['hw_l203'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE202_RECHECK=tokens={len(c['hw_l202'].split())} text={c['hw_l202']!r} method=split-count-repr",
        f"LOGFSNEW97_LINE201_RECHECK=tokens={len(c['hw_l201'].split())} setprop_count={c['hw_l201'].count('setprop')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE222=class={classify_line(c['hw_l222'])} text={c['hw_l222']} tokens={len(c['hw_l222'].split())} l223class={classify_line(c['hw_l223'])} lines={len(c['hw_lines'])} method=lane11-classify-split-count",
        f"LOGFSNEW97_LINE204_FULL=text={c['hw_l204']} tokens={len(c['hw_l204'].split())} adbd_count={c['hw_l204'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE203_RECHECK=tokens={len(c['hw_l203'].split())} sideload_count={c['hw_l203'].count('sideload')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE202_RECHECK=tokens={len(c['hw_l202'].split())} text={c['hw_l202']!r} method=split-count-repr",
        f"LOGFSNEW97_LINE223_EOF_RECHECK=lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r} method=split-count-classify-repr",
        f"LOGFSNEW97_LINE222_RECHECK=tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state_count={c['hw_l222'].count('sys.usb.state')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE205_FULL=text={c['hw_l205']} tokens={len(c['hw_l205'].split())} adbd_count={c['hw_l205'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE204_RECHECK=tokens={len(c['hw_l204'].split())} idProduct_count={c['hw_l204'].count('idProduct')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE223_EOF_RECHECK=lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r} method=split-count-classify-repr",
        f"LOGFSNEW97_LINE222_RECHECK=tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state_count={c['hw_l222'].count('sys.usb.state')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE206_FULL=text={c['hw_l206']} tokens={len(c['hw_l206'].split())} adbd_count={c['hw_l206'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE205_RECHECK=tokens={len(c['hw_l205'].split())} configuration_count={c['hw_l205'].count('configuration')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE223_EOF_RECHECK=lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r} method=split-count-classify-repr",
        f"LOGFSNEW97_LINE222_RECHECK=tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state_count={c['hw_l222'].count('sys.usb.state')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE207_FULL=text={c['hw_l207']} tokens={len(c['hw_l207'].split())} adbd_count={c['hw_l207'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE206_RECHECK=tokens={len(c['hw_l206'].split())} ffsadb_count={c['hw_l206'].count('ffs.adb')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE223_EOF_RECHECK=lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r} method=split-count-classify-repr",
        f"LOGFSNEW97_LINE222_RECHECK=tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state_count={c['hw_l222'].count('sys.usb.state')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE208_FULL=text={c['hw_l208']} tokens={len(c['hw_l208'].split())} adbd_count={c['hw_l208'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE207_RECHECK=tokens={len(c['hw_l207'].split())} controller_count={c['hw_l207'].count('usb.controller')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE223_EOF_RECHECK=lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r} method=split-count-classify-repr",
        f"LOGFSNEW97_LINE222_RECHECK=tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state_count={c['hw_l222'].count('sys.usb.state')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE209_FULL=text={c['hw_l209']!r} tokens={len(c['hw_l209'].split())} adbd_count={c['hw_l209'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE208_RECHECK=tokens={len(c['hw_l208'].split())} config_count={c['hw_l208'].count('sys.usb.config')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE223_EOF_RECHECK=lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r} method=split-count-classify-repr",
        f"LOGFSNEW97_LINE222_RECHECK=tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state_count={c['hw_l222'].count('sys.usb.state')} method=split-count-classify-substr-count",
        f"LOGFSNEW97_LINE210_FULL=text={c['hw_l210']} tokens={len(c['hw_l210'].split())} adbd_count={c['hw_l210'].count('adbd')} method=split-count-substr-count",
        f"LOGFSNEW97_LINE209_RECHECK=tokens={len(c['hw_l209'].split())} class={classify_line(c['hw_l209'])} method=split-count-classify",
        f"LOGFSNEW97_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW97_VERDICT lines210_222=EVIDENCED-STATIC lines223_209=EVIDENCED executed=NO",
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
    exp4346 = ["#    mkdir /config/usb_gadget/g1/functions/ffs.fastboot",
        "#    write /config/usb_gadget/g1/os_desc/use 1",
        "#    write /config/usb_gadget/g1/os_desc/b_vendor_code 0x1",
        "#    write /config/usb_gadget/g1/os_desc/qw_sign \"MSFT100\""]
    chk([l for _, l in c["comments43_46"]] == exp4346 and c["verb_seq"] == EXP_SEQ_STR,
        "comments43-46 verbatim4 + seq drift MATCH vs lane13")
    chk(dict(c["subtree_counts"]) == {"other": 8, "root": 1, "strings": 5, "functions": 2}
        and sum(c["subtree_counts"].values()) == 16
        and c["subtree_by"].get("root") == [33]
        and c["subtree_by"].get("strings") == [37, 38, 39, 40, 41]
        and c["subtree_by"].get("functions") == [42, 43]
        and c["subtree_by"].get("other") == [31, 32, 34, 35, 36, 44, 45, 46]
        and next(t for n, _v, t, _tk, _l in c["seq_rows"] if n == 32) == "configfs",
        f"subtree root1/strings5/functions2/other8 sum16 mount32f2=configfs:other {dict(c['subtree_counts'])}")
    exp_mk = [(31, 2, None, 0), (33, 5, "0770", 2), (37, 5, "0770", 2), (42, 2, None, 0), (43, 2, None, 0)]
    chk([(n, len(tk), m, s) for n, tk, m, s, _l in c["mkdir_rows"]] == exp_mk
        and sum(s for _n, _tk, _m, s, _l in c["mkdir_rows"]) == 4
        and sum(1 for _n, _tk, m, _s, _l in c["mkdir_rows"] if m) == 2,
        f"mkdir x5 mode-present2@33,37:0770 fields 2,5,5,2,2 shell4 {exp_mk}")
    exp_wv = [(34, "0x0200", "hex"), (35, "0x18d1", "hex"), (36, "0xd001", "hex"),
        (38, "${ro.serialno}", "var"), (39, "\"0123456\"", "quoted"),
        (40, "${ro.product.manufacturer}", "var"), (41, "${ro.product.model}", "var"),
        (44, "1", "other"), (45, "0x1", "hex"), (46, "\"MSFT100\"", "quoted")]
    chk(c["write_vals"] == exp_wv
        and dict(c["write_val_counts"]) == {"hex": 4, "var": 3, "quoted": 2, "other": 1},
        f"write-value classes var3/quoted2/hex4/other1 {exp_wv}")
    exp_l4446 = [(44, "write", "/config/usb_gadget/g1/os_desc/use", "1", "other",
                  "#    write /config/usb_gadget/g1/os_desc/use 1"),
        (45, "write", "/config/usb_gadget/g1/os_desc/b_vendor_code", "0x1", "hex",
         "#    write /config/usb_gadget/g1/os_desc/b_vendor_code 0x1"),
        (46, "write", "/config/usb_gadget/g1/os_desc/qw_sign", "\"MSFT100\"", "quoted",
         "#    write /config/usb_gadget/g1/os_desc/qw_sign \"MSFT100\"")]
    chk(c["l44_46_detail"] == exp_l4446, f"lines44-46 verbatim verb/target/value-class {exp_l4446}")
    exp_str = [(37, "mkdir", "/config/usb_gadget/g1/strings/0x409", "0x409", "0770"),
        (38, "write", "/config/usb_gadget/g1/strings/0x409/serialnumber", "serialnumber", "${ro.serialno}"),
        (39, "write", "/config/usb_gadget/g1/strings/0x409/serialnumber", "serialnumber", "\"0123456\""),
        (40, "write", "/config/usb_gadget/g1/strings/0x409/manufacturer", "manufacturer", "${ro.product.manufacturer}"),
        (41, "write", "/config/usb_gadget/g1/strings/0x409/product", "product", "${ro.product.model}")]
    chk([(n, v, t, lc, f3) for n, v, t, lc, f3, _l in c["strings37_41"]] == exp_str
        and len(set(t for _n, _v, t, _lc, _f3, _l in c["strings37_41"])) == 4
        and list(dict.fromkeys(lc for _n, _v, _t, lc, _f3, _l in c["strings37_41"]))
            == ["0x409", "serialnumber", "manufacturer", "product"],
        f"strings37-41 targets x5 distinct4 last4 values {exp_str}")
    chk([(n, s, m, fc) for n, s, m, fc, _l in c["functions42_43"]]
        == [(42, "ffs.adb", None, 2), (43, "ffs.fastboot", None, 2)]
        and [l for _n, _s, _m, _fc, l in c["functions42_43"]]
            == ["#    mkdir /config/usb_gadget/g1/functions/ffs.adb",
                "#    mkdir /config/usb_gadget/g1/functions/ffs.fastboot"],
        "functions42-43 suffixes ffs.adb/ffs.fastboot mode-absent both fields2 drift MATCH lane14")
    f33_36 = {n: fc for n, _v, _t, _f3, fc, _l in c["field_rows"] if 33 <= n <= 36}
    chk(f33_36 == {33: 5, 34: 3, 35: 3, 36: 3}
        and c["hex_map"] == [(34, "0x0200"), (35, "0x18d1"), (36, "0xd001"), (45, "0x1")],
        f"33-36 fields 5,3,3,3 hex_map all4 {c['hex_map']}")
    exp_cmds = [(29, "write", ["write", "/sys/class/backlight/panel0-backlight/brightness", "200"],
                 "    write /sys/class/backlight/panel0-backlight/brightness 200"),
        (47, "setprop", ["setprop", "sys.usb.configfs", "1"], "     setprop sys.usb.configfs 1"),
        (50, "setprop", ["setprop", "sys.usb.controller", "${ro.boot.usbcontroller}"],
         "    setprop sys.usb.controller ${ro.boot.usbcontroller}"),
        (61, "wait", ["wait", "/dev/block/platform/soc/${ro.boot.bootdevice}"],
         "    wait /dev/block/platform/soc/${ro.boot.bootdevice}"),
        (62, "symlink", ["symlink", "/dev/block/platform/soc/${ro.boot.bootdevice}", "/dev/block/bootdevice"],
         "    symlink /dev/block/platform/soc/${ro.boot.bootdevice} /dev/block/bootdevice")]
    chk(c["cmd_rows"] == exp_cmds and dict(c["cmd_blocks"]) == {"init29-48": 2, "prop49-59": 1, "fs60-62": 2}
        and c["whole_counts"]["command"] == 5,
        f"commands x5 verbatim+fields drift MATCH blocks init2/prop1/fs2 {exp_cmds}")
    chk(c["bd_total"] == 2 and [(n, cnt) for n, cnt, _l in c["bd_hits"]] == [(61, 1), (62, 1)]
        and all(classify_line(l) == "command" for _n, _c, l in c["bd_hits"]),
        f"bootdevice-var substr occ2 lines61,62 commented0 {c['bd_hits']}")
    def _f3(no):
        r = next(x for x in c["cmd_rows"] if x[0] == no)
        return " ".join(r[2][2:]) if len(r[2]) > 2 else "-"
    chk(_f3(29) == "200" and _f3(47) == "1" and _f3(50) == "${ro.boot.usbcontroller}",
        f"values write29=200 plain setprop47=1 plain setprop50 var {_f3(29)},{_f3(47)},{_f3(50)}")
    exp_cen = [(QCOM_PATH, 3, 2, 1), (SAM_PATH, 0, 0, 0), (HW_PATH, 0, 0, 0),
               (SMGR_PATH, 0, 0, 0), (UE_PATH, 0, 0, 0)]
    chk([(p, bd, v, b) for p, bd, v, b, _h in c["bd_census"]] == exp_cen
        and sum(len(h) for _p, _bd, _v, _b, h in c["bd_census"]) == 2,
        f"bootdevice census rc5 bd3,0,0,0,0 var2,0,0,0,0 bare1,0,0,0,0 hitlines2 {exp_cen}")
    _qc = next(r for r in c["bd_census"] if r[0] == QCOM_PATH)
    chk([(n, cls, cnt) for n, cls, cnt, _l in _qc[4]] == [(61, "command", 1), (62, "command", 2)]
        and _qc[4][1][3].split()[2] == "/dev/block/bootdevice",
        f"qcom recheck 61/62 classes command bd-per-line1,2 bare@62f3 {_qc[4]}")
    _hw = next(r for r in c["bd_census"] if r[0] == HW_PATH)
    chk(_hw[1:] == (0, 0, 0, []), "hw bootdevice x0 all forms hitlines none")
    exp_var_rows = [(QCOM_PATH, 7, ["ro.serialno", "ro.product.manufacturer", "ro.product.model",
                                     "ro.boot.usbcontroller", "sys.usb.controller", "ro.boot.bootdevice"]),
                    (SAM_PATH, 0, []),
                    (HW_PATH, 26, ["ro.hardware", "ro.recovery.usb.vid", "ro.serialno",
                                    "ro.product.manufacturer", "ro.product.model", "sys.usb.config",
                                    "ro.recovery.usb.adb.pid", "ro.recovery.usb.fastboot.pid",
                                    "sys.usb.controller"]),
                    (SMGR_PATH, 0, []), (UE_PATH, 0, [])]
    chk([(p, len(occ), d) for p, occ, d, _ct in c["var_rows"]] == exp_var_rows
        and c["var_union"] == ["ro.serialno", "ro.product.manufacturer", "ro.product.model",
                                "ro.boot.usbcontroller", "sys.usb.controller", "ro.boot.bootdevice",
                                "ro.hardware", "ro.recovery.usb.vid", "sys.usb.config",
                                "ro.recovery.usb.adb.pid", "ro.recovery.usb.fastboot.pid"]
        and dict(next(ct for p, _o, _d, ct in c["var_rows"] if p == HW_PATH))
            == {"ro.hardware": 1, "ro.recovery.usb.vid": 2, "ro.serialno": 2,
                "ro.product.manufacturer": 2, "ro.product.model": 2, "sys.usb.config": 8,
                "ro.recovery.usb.adb.pid": 4, "ro.recovery.usb.fastboot.pid": 2,
                "sys.usb.controller": 3},
        f"var census rc5 occ7,0,26,0,0 distinct6,0,9,0,0 union11 {exp_var_rows}")
    exp_usb = [(QCOM_PATH, 2, 1, [(49, "on property:ro.boot.usbcontroller=*"),
                                  (50, "    setprop sys.usb.controller ${ro.boot.usbcontroller}")],
                [(49, "on property:ro.boot.usbcontroller=*")]),
               (SAM_PATH, 0, 0, [], []), (HW_PATH, 0, 0, [], []),
               (SMGR_PATH, 0, 0, [], []), (UE_PATH, 0, 0, [], [])]
    chk(c["usb_rows"] == exp_usb,
        f"usbcontroller substr2,0,0,0,0 exact1,0,0,0,0 bare qcom49 only {exp_usb}")
    _props = dict(c["prop_rows"])
    chk([(p, len(_props[p])) for p in c["rc_paths"]]
        == [(QCOM_PATH, 1), (SAM_PATH, 0), (HW_PATH, 11), (SMGR_PATH, 0), (UE_PATH, 0)]
        and _props[QCOM_PATH] == [(49, "on property:ro.boot.usbcontroller=*")]
        and [n for n, _l in _props[HW_PATH]] == [132, 164, 167, 170, 176, 182, 188, 195, 203, 210, 217],
        f"property triggers counts1,0,11,0,0 total12 qcom49 verbatim hw11 lines {[n for n,_l in _props[HW_PATH]]}")
    exp_hw_trig = [(132, "service.adb.root", "on property:service.adb.root=1"),
        (164, "sys.usb.config", "on property:sys.usb.config=adb"),
        (167, "sys.usb.config", "on property:sys.usb.config=fastboot"),
        (170, "sys.usb.config", "on property:sys.usb.config=none && property:sys.usb.configfs=0"),
        (176, "sys.usb.config", "on property:sys.usb.config=adb && property:sys.usb.configfs=0"),
        (182, "sys.usb.config", "on property:sys.usb.config=sideload && property:sys.usb.configfs=0"),
        (188, "sys.usb.config", "on property:sys.usb.config=fastboot && property:sys.usb.configfs=0"),
        (195, "sys.usb.config", "on property:sys.usb.config=none && property:sys.usb.configfs=1"),
        (203, "sys.usb.config", "on property:sys.usb.config=sideload && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"),
        (210, "sys.usb.config", "on property:sys.usb.config=adb && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"),
        (217, "sys.usb.config", "on property:sys.usb.config=fastboot && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1")]
    chk([(n, pn, l.strip()) for n, pn, l in c["hw_triggers"]] == exp_hw_trig
        and len(c["hw_lines"]) == 222 and c["hw_pnames"] == ["service.adb.root", "sys.usb.config"],
        f"hw triggers11 verbatim drift MATCH pnames2 {exp_hw_trig}")
    chk(c["hw_var_distinct"] == ["ro.hardware", "ro.recovery.usb.vid", "ro.serialno",
            "ro.product.manufacturer", "ro.product.model", "sys.usb.config",
            "ro.recovery.usb.adb.pid", "ro.recovery.usb.fastboot.pid", "sys.usb.controller"]
        and c["hw_var_top3"] == [("sys.usb.config", 8), ("ro.recovery.usb.adb.pid", 4), ("sys.usb.controller", 3)]
        and c["var_overlap_qcom"] == ["ro.serialno", "ro.product.manufacturer", "ro.product.model", "sys.usb.controller"],
        f"hw vars distinct9 top3 overlap4 {c['hw_var_top3']} overlap={c['var_overlap_qcom']}")
    chk(dict(c["qblock49_counts"]) == {"trigger": 2, "command": 3, "comment": 7, "blank": 2}
        and [(n, l) for n, cls, l in c["qblock49_rows"] if cls == "command"]
            == [(50, "    setprop sys.usb.controller ${ro.boot.usbcontroller}"),
                (61, "    wait /dev/block/platform/soc/${ro.boot.bootdevice}"),
                (62, "    symlink /dev/block/platform/soc/${ro.boot.bootdevice} /dev/block/bootdevice")]
        and c["qblock49_rows"][0] == (49, "trigger", "on property:ro.boot.usbcontroller=*"),
        f"qcom block49-62 classes trig2/cmd3/comment7/blank2 cmds verbatim {dict(c['qblock49_counts'])}")
    chk([n for n, _pn, _l in c["usbconfig_triggers"]] == [164, 167, 170, 176, 182, 188, 195, 203, 210, 217]
        and [l.strip() for _n, _pn, l in c["usbconfig_triggers"][:2]]
            == ["on property:sys.usb.config=adb", "on property:sys.usb.config=fastboot"]
        and len(c["hw_lines"]) == 222 and len(c["hw_triggers"]) == 11,
        f"usbconfig triggers x10 lines164-217 recheck164/167 {[(n, l) for n, _pn, l in c['usbconfig_triggers'][:2]]}")
    chk(dict(c["slice132_counts"]) == {"trigger": 4, "command": 23, "comment": 1, "blank": 4}
        and sum(c["slice132_counts"].values()) == 32
        and c["slice132_cmds"][0] == (133, "    restart adbd") and len(c["slice132_cmds"]) == 23
        and c["slice132_rows"][0] == (132, "trigger", "on property:service.adb.root=1"),
        f"block132-163 classes trig4/cmd23/comment1/blank4 firstcmd133 {dict(c['slice132_counts'])}")
    chk(c["hw_var_top3"] == [("sys.usb.config", 8), ("ro.recovery.usb.adb.pid", 4), ("sys.usb.controller", 3)]
        and c["top1_var_lines"] == [174, 180, 186, 192, 201, 208, 215, 222]
        and c["usb_var_exact"] == 8 and c["usb_substr_raw"] == 29,
        f"hw var top3 8/4/3 top1lines8 var_exact8 substr_raw29 {c['hw_var_top3']}")
    chk(dict(c["slice132_counts"]) == {"trigger": 4, "command": 23, "comment": 1, "blank": 4}
        and c["on_block"] == [(132, "on property:service.adb.root=1"),
                               (135, "on fs && property:sys.usb.configfs=1"),
                               (150, "on fs && property:sys.usb.configfs=0"),
                               (157, "on fs")]
        and c["onprop_block"] == [(132, "on property:service.adb.root=1")],
        f"block recount MATCH lane20 on-lines4 onprop1@132 reconcile-trigger4 {c['on_block']}")
    chk(c["cmd_verbs_distinct"] == ["restart", "mount", "mkdir", "write"]
        and dict(c["cmd_verbs_counts"]) == {"restart": 1, "mount": 3, "mkdir": 9, "write": 10}
        and c["slice132_cmds"][0] == (133, "    restart adbd")
        and c["slice132_cmds"][-1] == (162, "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000"),
        f"block cmds23 verbs distinct4 counts1/3/9/10 first133 last162 {dict(c['cmd_verbs_counts'])}")
    chk(c["top1_texts"] == [(n, "    setprop sys.usb.state ${sys.usb.config}")
                             for n in [174, 180, 186, 192, 201, 208, 215, 222]]
        and c["top1_texts"][-1][1] == c["hw_lines"][221] and len(c["hw_lines"]) == 222
        and c["top1_gaps"] == [6, 6, 6, 9, 7, 7, 7] and c["top1_largest"] == (9, (192, 201)),
        f"top1 detail8 all-hasvar line222eqLast gaps {c['top1_gaps']} largest {c['top1_largest']}")
    chk(len(c["raw_lines"]) == 21 and c["usb_substr_raw"] == 29
        and [n for n, _l in c["raw_notvar"]] == [13, 135, 150, 164, 167, 170, 176, 182, 188, 195, 203, 210, 217],
        f"raw decomp lines21 occ29 notvar13 {[n for n,_l in c['raw_notvar']]}")
    chk(c["on_detail_135_150_157"] == [(135, "fs", "on fs && property:sys.usb.configfs=1"),
                                       (150, "fs", "on fs && property:sys.usb.configfs=0"),
                                       (157, "fs", "on fs")]
        and dict(c["on_block"]).get(132) == "on property:service.adb.root=1",
        f"on-detail 135/150/157 token2 fs x3 l132 recheck {c['on_detail_135_150_157']}")
    chk(c["mounts_block"] == [(136, "configfs", "    mount configfs none /config"),
                               (160, "functionfs", "    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000"),
                               (162, "functionfs", "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000")],
        f"mounts block x3 token2 configfs,functionfs,functionfs mount2=160 {c['mounts_block']}")
    chk([n for n, _t2, _l in c["writes_block"]] == [138, 140, 141, 142, 147, 151, 152, 153, 154, 155]
        and c["writes_block"][-1] == (155, "/sys/class/android_usb/android0/iSerial",
                                      "    write /sys/class/android_usb/android0/iSerial ${ro.serialno}"),
        f"writes block x10 lines last155 {[(n, l) for n, _t2, l in c['writes_block']]}")
    chk(c["raw_notvar"][0] == (13, "    setprop sys.usb.configfs 0") and len(c["raw_notvar"]) == 13,
        f"raw-notvar first13 verbatim count13 {c['raw_notvar'][0]}")
    chk(dict(c["on_block"])[150] == "on fs && property:sys.usb.configfs=0"
        and dict(c["on_block"])[157] == "on fs"
        and dict(c["on_block"])[135] == "on fs && property:sys.usb.configfs=1"
        and {n: t2 for n, t2, _l in c["on_detail_135_150_157"]} == {135: "fs", 150: "fs", 157: "fs"},
        "lines150/157 verbatim token2 fs/fs 135 recheck agree lane22 yes")
    chk(c["mounts_block"][0] == (136, "configfs", "    mount configfs none /config")
        and c["mounts_block"][2] == (162, "functionfs",
            "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000"),
        f"mount#1@136 mount#3@162 verbatim {c['mounts_block']}")
    chk(c["write138_text"] == "    write /config/usb_gadget/g1/idVendor 0x${ro.recovery.usb.vid}"
        and c["write138_toks"] == ["write", "/config/usb_gadget/g1/idVendor", "0x${ro.recovery.usb.vid}"]
        and c["write138_text"].count("${") == 1 and c["writes_block"][0][0] == 138,
        f"write138 verbatim toks3 dollarbrace1 {c['write138_toks']}")
    chk([n for n, _l in c["configfs_hits"]] == [13, 135, 136, 150, 170, 176, 182, 188, 195, 203, 210, 217]
        and c["configfs_occ"] == 12 and c["configfs_hits"][0][0] == 13,
        f"configfs hw census lines12 occ12 first13 {[n for n,_l in c['configfs_hits']]}")
    chk(c["hw_l157"] == "on fs" and second_token(c["hw_l157"]) == "fs"
        and "configfs=0" not in c["hw_l157"] and "configfs=1" not in c["hw_l157"],
        "line157 on fs token2 fs neither configfs=0 nor =1 present")
    chk(classify_line(c["hw_l139"]) == "command"
        and c["hw_l139"] == "    mkdir /config/usb_gadget/g1/strings/0x409 0770"
        and c["hw_l151"] == "    write /sys/class/android_usb/android0/f_ffs/aliases adb,fastboot",
        f"line139 command verbatim line151 verbatim {c['hw_l151']!r}")
    chk([n for n, _l in c["usb_gadget_hits"]] == [137, 138, 139, 140, 141, 142, 143, 144, 145, 147, 148,
            196, 200, 204, 205, 206, 207, 211, 212, 213, 214, 218, 219, 220, 221]
        and c["usb_gadget_occ"] == 28,
        f"usb_gadget hw lines25 occ28 first137 {[n for n,_l in c['usb_gadget_hits']]}")
    chk([n for n, _l in c["idvendor_hits"]] == [138, 152] and c["idvendor_occ"] == 2
        and [n for n, _l in c["idproduct_hits"]] == [177, 183, 189, 204, 211, 218] and c["idproduct_occ"] == 6,
        f"idVendor lines2 @138,152 idProduct lines6 {c['idproduct_hits']}")
    chk(c["hw_l157"] == "on fs" and c["hw_l157"].count("&&") == 0 and c["hw_l157"].count("property:") == 0,
        "line157 on fs &&0 property0 reconcile lane24 neither")
    chk(c["hw_l139"].split()[0] == "mkdir" and len(c["hw_l139"].split()) == 3
        and 139 not in [n for n, _t2, _l in c["writes_block"]],
        f"line139 verb mkdir tokens3 excluded-from-writes10 {c['hw_l139']!r}")
    chk(c["hw_l152"] == "    write /sys/class/android_usb/android0/idVendor ${ro.recovery.usb.vid}"
        and c["hw_l152"].count("idVendor") == 1 and c["hw_l152"].count("${") == 1,
        f"line152 verbatim idVendor1 dollarbrace1 {c['hw_l152']!r}")
    chk(c["idproduct_hits"][0] == (177, "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid}"),
        f"idProduct first177 verbatim {[n for n,_l in c['idproduct_hits']]}")
    chk(c["hw_l157"].split() == ["on", "fs"],
        f"line157 tokens2 token3-none {c['hw_l157'].split()}")
    chk(c["hw_l139"].split() == ["mkdir", "/config/usb_gadget/g1/strings/0x409", "0770"],
        f"line139 token3=0770 tokens3 recheck lane25 {c['hw_l139'].split()}")
    chk(c["hw_l138"] == "    write /config/usb_gadget/g1/idVendor 0x${ro.recovery.usb.vid}"
        and c["hw_l140"] == "    write /config/usb_gadget/g1/strings/0x409/serialnumber ${ro.serialno}"
        and c["hw_l138"].split()[0] == "write" and c["hw_l140"].split()[0] == "write",
        "lines138/140 verb write/write 138 agree lane23 yes verbatim")
    chk([n for n, _l in c["mkdir_hits"]] == [29, 30, 31, 32, 33, 34, 40, 43, 46, 49, 55,
            137, 139, 143, 144, 145, 148, 158, 159, 161] and c["mkdir_occ"] == 20,
        f"mkdir whole-hw census lines20 occ20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l158"]) == "command" and classify_line(c["hw_l159"]) == "command"
        and c["hw_l158"] == "    mkdir /dev/usb-ffs 0775 shell shell"
        and c["hw_l159"] == "    mkdir /dev/usb-ffs/adb 0770 shell shell",
        f"lines158/159 command verbatim {c['hw_l158']!r} {c['hw_l159']!r}")
    chk(len(c["hw_l140"].split()) == 3 and c["hw_l140"].count("${") == 1
        and c["hw_l140"] == "    write /config/usb_gadget/g1/strings/0x409/serialnumber ${ro.serialno}",
        f"line140 tokens3 dollarbrace1 verbatim {c['hw_l140']!r}")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][9][0] == 49
        and c["mkdir_block_subset"] == [137, 139, 143, 144, 145, 148, 158, 159, 161],
        f"mkdir20 tenth@49 block-subset9 {c['mkdir_block_subset']}")
    chk(c["hw_l139"].split()[0] == "mkdir" and c["hw_l139"].split()[2] == "0770"
        and c["hw_l138"].split()[0] == "write" and c["hw_l140"].split()[0] == "write",
        "recheck line139 mkdir/0770 lines138/140 write/write")
    chk(c["hw_l158"] == "    mkdir /dev/usb-ffs 0775 shell shell"
        and c["hw_l158"].split()[0] == "mkdir" and len(c["hw_l158"].split()) == 5,
        f"line158 verb mkdir tokens5 verbatim {c['hw_l158']!r}")
    chk(classify_line(c["hw_l159"]) == "command" and classify_line(c["hw_l160"]) == "command"
        and c["hw_l159"] == "    mkdir /dev/usb-ffs/adb 0770 shell shell"
        and c["hw_l160"] == "    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000",
        f"line159/160 command verbatim {c['hw_l160']!r}")
    chk(c["hw_l141"] == "    write /config/usb_gadget/g1/strings/0x409/manufacturer ${ro.product.manufacturer}"
        and len(c["hw_l141"].split()) == 3 and c["hw_l141"].count("${") == 1,
        f"line141 tokens3 dollarbrace1 verbatim {c['hw_l141']!r}")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][10][0] == 55,
        f"mkdir 11th@55 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(c["hw_l159"] == "    mkdir /dev/usb-ffs/adb 0770 shell shell"
        and c["hw_l159"].split()[0] == "mkdir" and len(c["hw_l159"].split()) == 5,
        f"line159 verb mkdir tokens5 verbatim {c['hw_l159']!r}")
    chk(classify_line(c["hw_l160"]) == "command" and classify_line(c["hw_l161"]) == "command"
        and c["hw_l160"] == "    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000"
        and c["hw_l161"] == "    mkdir /dev/usb-ffs/fastboot 0770 system system",
        f"line160/161 command verbatim {c['hw_l161']!r}")
    chk(c["hw_l142"] == "    write /config/usb_gadget/g1/strings/0x409/product ${ro.product.model}"
        and len(c["hw_l142"].split()) == 3 and c["hw_l142"].count("${") == 1,
        f"line142 tokens3 dollarbrace1 verbatim {c['hw_l142']!r}")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][11][0] == 137,
        f"mkdir 12th@137 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(c["hw_l160"] == "    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000"
        and c["hw_l160"].split()[0] == "mount" and len(c["hw_l160"].split()) == 5,
        f"line160 verb mount tokens5 verbatim {c['hw_l160']!r}")
    chk(classify_line(c["hw_l161"]) == "command" and classify_line(c["hw_l162"]) == "command"
        and c["hw_l162"] == "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000"
        and c["hw_l161"] == "    mkdir /dev/usb-ffs/fastboot 0770 system system",
        f"line161/162 command verbatim {c['hw_l161']!r}")
    chk(c["hw_l143"] == "    mkdir /config/usb_gadget/g1/functions/ffs.adb"
        and len(c["hw_l143"].split()) == 2 and c["hw_l143"].count("${") == 0,
        f"line143 tokens2 dollarbrace0 verbatim {c['hw_l143']!r}")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][12][0] == 139,
        f"mkdir 13th@139 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(c["hw_l161"] == "    mkdir /dev/usb-ffs/fastboot 0770 system system"
        and c["hw_l161"].split()[0] == "mkdir" and len(c["hw_l161"].split()) == 5,
        f"line161 verb mkdir tokens5 verbatim {c['hw_l161']!r}")
    chk(classify_line(c["hw_l162"]) == "command" and classify_line(c["hw_l163"]) == "blank"
        and c["hw_l162"] == "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000"
        and c["hw_l163"] == "",
        f"line162/163 command/blank verbatim {c['hw_l162']!r}")
    chk(c["hw_l144"] == "    mkdir /config/usb_gadget/g1/functions/ffs.fastboot"
        and len(c["hw_l144"].split()) == 2 and c["hw_l144"].count("${") == 0,
        f"line144 tokens2 dollarbrace0 verbatim {c['hw_l144']!r}")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][13][0] == 143,
        f"mkdir 14th@143 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(c["hw_l162"] == "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000"
        and c["hw_l162"].split()[0] == "mount" and len(c["hw_l162"].split()) == 5,
        f"line162 verb mount tokens5 verbatim {c['hw_l162']!r}")
    chk(classify_line(c["hw_l163"]) == "blank" and classify_line(c["hw_l164"]) == "trigger"
        and c["hw_l163"] == ""
        and c["hw_l164"] == "on property:sys.usb.config=adb",
        f"line163/164 blank/trigger verbatim {c['hw_l164']!r}")
    chk(c["hw_l145"] == "    mkdir /config/usb_gadget/g1/configs/b.1 0777 shell shell"
        and len(c["hw_l145"].split()) == 5 and c["hw_l145"].count("${") == 0,
        f"line145 tokens5 dollarbrace0 verbatim {c['hw_l145']!r}")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][14][0] == 144,
        f"mkdir 15th@144 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l164"]) == "trigger"
        and c["hw_l164"] == "on property:sys.usb.config=adb" and len(c["hw_l164"].split()) == 2,
        f"line164 trigger tokens2 verbatim {c['hw_l164']!r}")
    chk(c["hw_l146"] == "    # Set current limit to 900mA (b/277022505)"
        and len(c["hw_l146"].split()) == 7 and c["hw_l146"].count("${") == 0,
        f"line146 tokens7 dollarbrace0 verbatim {c['hw_l146']!r}")
    chk(classify_line(c["hw_l163"]) == "blank" and len(c["hw_l163"]) == 0,
        "line163 blank recheck rawlen0")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][15][0] == 145,
        f"mkdir 16th@145 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l165"]) == "command" and classify_line(c["hw_l166"]) == "blank"
        and c["hw_l165"] == "    start adbd" and len(c["hw_l165"].split()) == 2,
        f"line165 command tokens2 verbatim {c['hw_l165']!r}")
    chk(c["hw_l147"] == "    write /config/usb_gadget/g1/configs/b.1/MaxPower 0x384"
        and len(c["hw_l147"].split()) == 3 and c["hw_l147"].count("${") == 0,
        f"line147 tokens3 dollarbrace0 verbatim {c['hw_l147']!r}")
    chk(len(c["hw_l164"].split()) == 2 and c["hw_l164"].count("sys.usb.config") == 1,
        "line164 recheck tokens2 config-substr1")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][16][0] == 148,
        f"mkdir 17th@148 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l166"]) == "blank" and classify_line(c["hw_l167"]) == "trigger"
        and c["hw_l166"] == "" and len(c["hw_l166"].split()) == 0,
        f"line166 blank tokens0 verbatim {c['hw_l166']!r}")
    chk(c["hw_l148"] == "    mkdir /config/usb_gadget/g1/configs/b.1/strings/0x409 0770 shell shell"
        and len(c["hw_l148"].split()) == 5 and c["hw_l148"].count("${") == 0,
        f"line148 tokens5 dollarbrace0 verbatim {c['hw_l148']!r}")
    chk(len(c["hw_l165"].split()) == 2 and c["hw_l165"].split()[0] == "start"
        and c["hw_l165"].count("adbd") == 1,
        "line165 recheck tokens2 verb start adbd1")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][17][0] == 158,
        f"mkdir 18th@158 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l167"]) == "trigger" and classify_line(c["hw_l168"]) == "command"
        and c["hw_l167"] == "on property:sys.usb.config=fastboot" and len(c["hw_l167"].split()) == 2,
        f"line167 trigger tokens2 verbatim {c['hw_l167']!r}")
    chk(c["hw_l149"] == "" and len(c["hw_l149"].split()) == 0 and c["hw_l149"].count("${") == 0,
        "line149 blank tokens0 dollarbrace0 verbatim")
    chk(len(c["hw_l166"]) == 0 and len(c["hw_l166"].split()) == 0,
        "line166 recheck rawlen0 tokens0")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][18][0] == 159,
        f"mkdir 19th@159 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l168"]) == "command" and classify_line(c["hw_l169"]) == "blank"
        and c["hw_l168"] == "    start fastbootd" and len(c["hw_l168"].split()) == 2,
        f"line168 command tokens2 verbatim {c['hw_l168']!r}")
    chk(c["hw_l150"] == "on fs && property:sys.usb.configfs=0"
        and len(c["hw_l150"].split()) == 4 and c["hw_l150"].count("${") == 0,
        f"line150 tokens4 dollarbrace0 verbatim {c['hw_l150']!r}")
    chk(len(c["hw_l167"].split()) == 2 and c["hw_l167"].count("sys.usb.config") == 1,
        "line167 recheck tokens2 config-substr1")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][19][0] == 161,
        f"mkdir 20th@161 count20 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l169"]) == "blank" and classify_line(c["hw_l170"]) == "trigger"
        and c["hw_l169"] == "" and len(c["hw_l169"].split()) == 0,
        f"line169 blank tokens0 verbatim {c['hw_l169']!r}")
    chk(c["hw_l151"] == "    write /sys/class/android_usb/android0/f_ffs/aliases adb,fastboot"
        and len(c["hw_l151"].split()) == 3 and c["hw_l151"].count("${") == 0,
        f"line151 tokens3 dollarbrace0 verbatim {c['hw_l151']!r}")
    chk(len(c["hw_l168"].split()) == 2 and c["hw_l168"].count("fastbootd") == 1,
        "line168 recheck tokens2 fastbootd1")
    chk(len(c["mkdir_hits"]) == 20 and c["mkdir_hits"][19][0] == 161,
        f"mkdir exhausted count20 twentieth161 {[n for n,_l in c['mkdir_hits']]}")
    chk(classify_line(c["hw_l170"]) == "trigger" and classify_line(c["hw_l171"]) == "command"
        and c["hw_l170"] == "on property:sys.usb.config=none && property:sys.usb.configfs=0"
        and len(c["hw_l170"].split()) == 4,
        f"line170 trigger tokens4 verbatim {c['hw_l170']!r}")
    chk(c["hw_l152"] == "    write /sys/class/android_usb/android0/idVendor ${ro.recovery.usb.vid}"
        and len(c["hw_l152"].split()) == 3 and c["hw_l152"].count("${") == 1,
        f"line152 tokens3 dollarbrace1 verbatim {c['hw_l152']!r}")
    chk(len(c["hw_l169"]) == 0 and len(c["hw_l169"].split()) == 0,
        "line169 recheck rawlen0 tokens0")
    chk(c["hw_l151"].count("aliases") == 1 and c["hw_l151"].split()[0] == "write",
        "line151 recheck aliases1 verb write")
    chk(classify_line(c["hw_l171"]) == "command" and classify_line(c["hw_l172"]) == "command"
        and c["hw_l171"] == "    stop adbd" and len(c["hw_l171"].split()) == 2,
        f"line171 command tokens2 verbatim {c['hw_l171']!r}")
    chk(c["hw_l153"] == "    write /sys/class/android_usb/android0/iManufacturer ${ro.product.manufacturer}"
        and len(c["hw_l153"].split()) == 3 and c["hw_l153"].count("${") == 1,
        f"line153 tokens3 dollarbrace1 verbatim {c['hw_l153']!r}")
    chk(len(c["hw_l170"].split()) == 4 and c["hw_l170"].count("sys.usb.configfs") == 1
        and c["hw_l170"].count("&&") == 1,
        "line170 recheck tokens4 configfs1 andand1")
    chk("${ro.recovery.usb.vid}" in c["hw_l152"],
        "line152 recheck vid-substr present")
    chk(classify_line(c["hw_l172"]) == "command" and classify_line(c["hw_l173"]) == "command"
        and c["hw_l172"] == "    stop fastbootd" and len(c["hw_l172"].split()) == 2,
        f"line172 command tokens2 verbatim {c['hw_l172']!r}")
    chk(c["hw_l154"] == "    write /sys/class/android_usb/android0/iProduct ${ro.product.model}"
        and len(c["hw_l154"].split()) == 3 and c["hw_l154"].count("${") == 1,
        f"line154 tokens3 dollarbrace1 verbatim {c['hw_l154']!r}")
    chk(len(c["hw_l171"].split()) == 2 and c["hw_l171"].split()[0] == "stop"
        and c["hw_l171"].count("adbd") == 1,
        "line171 recheck tokens2 verb stop adbd1")
    chk(c["hw_l153"].count("iManufacturer") == 1
        and c["hw_l153"].count("${ro.product.manufacturer}") == 1,
        "line153 recheck iManufacturer1 manufacturer-var1")
    chk(classify_line(c["hw_l173"]) == "command" and classify_line(c["hw_l174"]) == "command"
        and c["hw_l173"] == "    write /sys/class/android_usb/android0/enable 0"
        and len(c["hw_l173"].split()) == 3,
        f"line173 command tokens3 verbatim {c['hw_l173']!r}")
    chk(c["hw_l155"] == "    write /sys/class/android_usb/android0/iSerial ${ro.serialno}"
        and len(c["hw_l155"].split()) == 3 and c["hw_l155"].count("${") == 1,
        f"line155 tokens3 dollarbrace1 verbatim {c['hw_l155']!r}")
    chk(len(c["hw_l172"].split()) == 2 and c["hw_l172"].split()[0] == "stop"
        and c["hw_l172"].count("fastbootd") == 1,
        "line172 recheck tokens2 verb stop fastbootd1")
    chk(c["hw_l154"].count("iProduct") == 1
        and c["hw_l154"].count("${ro.product.model}") == 1,
        "line154 recheck iProduct1 model-var1")
    chk(classify_line(c["hw_l174"]) == "command" and classify_line(c["hw_l175"]) == "blank"
        and c["hw_l174"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l174"].split()) == 3,
        f"line174 command tokens3 verbatim {c['hw_l174']!r}")
    chk(c["hw_l156"] == "" and len(c["hw_l156"].split()) == 0 and c["hw_l156"].count("${") == 0,
        "line156 blank tokens0 dollarbrace0 verbatim")
    chk(len(c["hw_l173"].split()) == 3 and c["hw_l173"].count("enable") == 1
        and c["hw_l173"].endswith(" 0"),
        "line173 recheck tokens3 enable1 trail0 yes")
    chk(c["hw_l155"].count("iSerial") == 1
        and c["hw_l155"].count("${ro.serialno}") == 1,
        "line155 recheck iSerial1 serialno-var1")
    chk(classify_line(c["hw_l175"]) == "blank" and classify_line(c["hw_l176"]) == "trigger"
        and c["hw_l175"] == "" and len(c["hw_l175"].split()) == 0,
        f"line175 blank tokens0 verbatim {c['hw_l175']!r}")
    chk(c["hw_l157"] == "on fs" and len(c["hw_l157"].split()) == 2
        and c["hw_l157"].count("property:") == 0,
        f"line157 tokens2 property0 verbatim {c['hw_l157']!r}")
    chk(len(c["hw_l174"].split()) == 3 and c["hw_l174"].split()[0] == "setprop"
        and c["hw_l174"].count("sys.usb.state") == 1,
        "line174 recheck tokens3 verb setprop state1")
    chk(len(c["hw_l156"]) == 0 and classify_line(c["hw_l156"]) == "blank",
        "line156 recheck rawlen0 class blank")
    chk(classify_line(c["hw_l176"]) == "trigger" and classify_line(c["hw_l177"]) == "command"
        and c["hw_l176"] == "on property:sys.usb.config=adb && property:sys.usb.configfs=0"
        and len(c["hw_l176"].split()) == 4,
        f"line176 trigger tokens4 verbatim {c['hw_l176']!r}")
    chk(c["hw_l158"] == "    mkdir /dev/usb-ffs 0775 shell shell"
        and len(c["hw_l158"].split()) == 5 and c["hw_l158"].count("0775") == 1,
        f"line158 tokens5 count0775-1 verbatim {c['hw_l158']!r}")
    chk(len(c["hw_l175"].split()) == 0 and classify_line(c["hw_l175"]) == "blank"
        and len(c["hw_l175"]) == 0,
        "line175 recheck tokens0 class blank rawlen0")
    chk(len(c["hw_l157"].split()) == 2 and c["hw_l157"] == "on fs"
        and c["hw_l157"].count("fs") == 1,
        "line157 recheck tokens2 on-fs fs1")
    chk(classify_line(c["hw_l177"]) == "command" and classify_line(c["hw_l178"]) == "command"
        and c["hw_l177"] == "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid}"
        and len(c["hw_l177"].split()) == 3 and c["hw_l177"].count("idProduct") == 1,
        f"line177 command tokens3 idProduct1 verbatim {c['hw_l177']!r}")
    chk(c["hw_l159"] == "    mkdir /dev/usb-ffs/adb 0770 shell shell"
        and len(c["hw_l159"].split()) == 5 and c["hw_l159"].count("usb-ffs/adb") == 1,
        f"line159 tokens5 usbffsadb1 verbatim {c['hw_l159']!r}")
    chk(len(c["hw_l176"].split()) == 4 and c["hw_l176"].count("sys.usb.config=adb") == 1
        and c["hw_l176"].count("&&") == 1,
        "line176 recheck tokens4 configadb1 andand1")
    chk(c["hw_l158"].count("0775") == 1 and c["hw_l158"].split()[0] == "mkdir",
        "line158 recheck 0775-1 verb mkdir")
    chk(classify_line(c["hw_l178"]) == "command" and classify_line(c["hw_l179"]) == "command"
        and c["hw_l178"] == "    write /sys/class/android_usb/android0/functions adb"
        and len(c["hw_l178"].split()) == 3,
        f"line178 command tokens3 verbatim {c['hw_l178']!r}")
    chk(c["hw_l160"] == "    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000"
        and len(c["hw_l160"].split()) == 5 and c["hw_l160"].split()[0] == "mount",
        f"line160 tokens5 verb mount verbatim {c['hw_l160']!r}")
    chk(len(c["hw_l177"].split()) == 3 and c["hw_l177"].count("idProduct") == 1
        and "${ro.recovery.usb.adb.pid}" in c["hw_l177"],
        "line177 recheck tokens3 idProduct1 adbpid-present")
    chk(len(c["hw_l159"].split()) == 5 and c["hw_l159"].count("0770") == 1,
        "line159 recheck tokens5 0770-1")
    chk(classify_line(c["hw_l179"]) == "command" and classify_line(c["hw_l180"]) == "command"
        and c["hw_l179"] == "    write /sys/class/android_usb/android0/enable 1"
        and len(c["hw_l179"].split()) == 3,
        f"line179 command tokens3 verbatim {c['hw_l179']!r}")
    chk(c["hw_l161"] == "    mkdir /dev/usb-ffs/fastboot 0770 system system"
        and len(c["hw_l161"].split()) == 5 and c["hw_l161"].count("fastboot") == 1,
        f"line161 tokens5 fastboot1 verbatim {c['hw_l161']!r}")
    chk(len(c["hw_l178"].split()) == 3 and c["hw_l178"].count("functions") == 1
        and c["hw_l178"].endswith(" adb"),
        "line178 recheck tokens3 functions1 trailing-adb yes")
    chk(c["hw_l160"].split()[0] == "mount" and c["hw_l160"].count("functionfs") == 1
        and "uid=2000" in c["hw_l160"],
        "line160 recheck verb mount functionfs1 uid2000-present")
    chk(classify_line(c["hw_l180"]) == "command" and classify_line(c["hw_l181"]) == "blank"
        and c["hw_l180"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l180"].split()) == 3,
        f"line180 command tokens3 verbatim {c['hw_l180']!r}")
    chk(c["hw_l162"] == "    mount functionfs fastboot /dev/usb-ffs/fastboot rmode=0770,fmode=0660,uid=1000,gid=1000"
        and len(c["hw_l162"].split()) == 5 and c["hw_l162"].split()[0] == "mount",
        f"line162 tokens5 verb mount verbatim {c['hw_l162']!r}")
    chk(len(c["hw_l179"].split()) == 3 and c["hw_l179"].count("enable") == 1
        and c["hw_l179"].endswith(" 1"),
        "line179 recheck tokens3 enable1 trail1 yes")
    chk(len(c["hw_l161"].split()) == 5 and c["hw_l161"].count("system system") == 1,
        "line161 recheck tokens5 systemsystem1")
    chk(classify_line(c["hw_l181"]) == "blank" and classify_line(c["hw_l182"]) == "trigger"
        and c["hw_l181"] == "" and len(c["hw_l181"].split()) == 0,
        f"line181 blank tokens0 verbatim {c['hw_l181']!r}")
    chk(c["hw_l163"] == "" and len(c["hw_l163"].split()) == 0
        and classify_line(c["hw_l163"]) == "blank",
        f"line163 blank tokens0 verbatim {c['hw_l163']!r}")
    chk(len(c["hw_l180"].split()) == 3 and c["hw_l180"].split()[0] == "setprop"
        and c["hw_l180"].count("sys.usb.state") == 1,
        "line180 recheck tokens3 verb setprop state1")
    chk(c["hw_l162"].split()[0] == "mount" and "rmode=0770" in c["hw_l162"]
        and c["hw_l162"].count("uid=1000") == 1,
        "line162 recheck verb mount rmode-present uid1000-1")
    chk(classify_line(c["hw_l182"]) == "trigger" and classify_line(c["hw_l183"]) == "command"
        and c["hw_l182"] == "on property:sys.usb.config=sideload && property:sys.usb.configfs=0"
        and len(c["hw_l182"].split()) == 4,
        f"line182 trigger tokens4 verbatim {c['hw_l182']!r}")
    chk(c["hw_l164"] == "on property:sys.usb.config=adb"
        and len(c["hw_l164"].split()) == 2 and c["hw_l164"].count("sys.usb.config=adb") == 1,
        f"line164 tokens2 configadb1 verbatim {c['hw_l164']!r}")
    chk(classify_line(c["hw_l181"]) == "blank" and len(c["hw_l181"]) == 0,
        "line181 recheck class blank rawlen0")
    chk(len(c["configfs0_hits"]) == 5
        and [n for n, _l in c["configfs0_hits"]] == [150, 170, 176, 182, 188],
        f"configfs0 census count5 {[n for n,_l in c['configfs0_hits']]}")
    chk(classify_line(c["hw_l183"]) == "command" and classify_line(c["hw_l184"]) == "command"
        and c["hw_l183"] == "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid}"
        and len(c["hw_l183"].split()) == 3,
        f"line183 command tokens3 verbatim {c['hw_l183']!r}")
    chk(c["hw_l165"] == "    start adbd" and len(c["hw_l165"].split()) == 2
        and c["hw_l165"].count("adbd") == 1,
        f"line165 tokens2 adbd1 verbatim {c['hw_l165']!r}")
    chk(len(c["hw_l182"].split()) == 4 and c["hw_l182"].count("sideload") == 1
        and c["hw_l182"].count("configfs=0") == 1,
        "line182 recheck tokens4 sideload1 configfs0-1")
    chk(len(c["hw_l164"].split()) == 2 and c["hw_l164"].count("on property:") == 1,
        "line164 recheck tokens2 onprop1")
    chk(classify_line(c["hw_l184"]) == "command" and classify_line(c["hw_l185"]) == "command"
        and c["hw_l184"] == "    write /sys/class/android_usb/android0/functions adb"
        and len(c["hw_l184"].split()) == 3,
        f"line184 command tokens3 verbatim {c['hw_l184']!r}")
    chk(classify_line(c["hw_l166"]) == "blank" and c["hw_l166"] == ""
        and len(c["hw_l166"].split()) == 0 and len(c["hw_l166"]) == 0,
        f"line166 blank tokens0 rawlen0 verbatim {c['hw_l166']!r}")
    chk(len(c["hw_l183"].split()) == 3 and c["hw_l183"].count("idProduct") == 1
        and "${ro.recovery.usb.adb.pid}" in c["hw_l183"],
        "line183 recheck tokens3 idProduct1 adbpid-present")
    chk(len(c["hw_l165"].split()) == 2 and c["hw_l165"].split()[0] == "start",
        "line165 recheck tokens2 verb start")
    chk(classify_line(c["hw_l185"]) == "command" and classify_line(c["hw_l186"]) == "command"
        and c["hw_l185"] == "    write /sys/class/android_usb/android0/enable 1"
        and len(c["hw_l185"].split()) == 3,
        f"line185 command tokens3 verbatim {c['hw_l185']!r}")
    chk(c["hw_l167"] == "on property:sys.usb.config=fastboot"
        and len(c["hw_l167"].split()) == 2 and c["hw_l167"].count("fastboot") == 1,
        f"line167 tokens2 fastboot1 verbatim {c['hw_l167']!r}")
    chk(len(c["hw_l184"].split()) == 3 and c["hw_l184"].count("functions") == 1
        and c["hw_l184"].endswith(" adb"),
        "line184 recheck tokens3 functions1 trailing-adb yes")
    chk(classify_line(c["hw_l166"]) == "blank" and len(c["hw_l166"]) == 0,
        "line166 recheck class blank rawlen0")
    chk(classify_line(c["hw_l186"]) == "command" and classify_line(c["hw_l187"]) == "blank"
        and c["hw_l186"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l186"].split()) == 3,
        f"line186 command tokens3 verbatim {c['hw_l186']!r}")
    chk(c["hw_l168"] == "    start fastbootd" and len(c["hw_l168"].split()) == 2
        and c["hw_l168"].count("fastbootd") == 1,
        f"line168 tokens2 fastbootd1 verbatim {c['hw_l168']!r}")
    chk(len(c["hw_l185"].split()) == 3 and c["hw_l185"].count("enable") == 1
        and c["hw_l185"].endswith(" 1"),
        "line185 recheck tokens3 enable1 trail1 yes")
    chk(len(c["hw_l167"].split()) == 2 and c["hw_l167"].count("sys.usb.config=fastboot") == 1,
        "line167 recheck tokens2 configfastboot1")
    chk(classify_line(c["hw_l187"]) == "blank" and classify_line(c["hw_l188"]) == "trigger"
        and c["hw_l187"] == "" and len(c["hw_l187"].split()) == 0,
        f"line187 blank tokens0 verbatim {c['hw_l187']!r}")
    chk(classify_line(c["hw_l169"]) == "blank" and c["hw_l169"] == ""
        and len(c["hw_l169"].split()) == 0 and len(c["hw_l169"]) == 0,
        f"line169 blank tokens0 rawlen0 verbatim {c['hw_l169']!r}")
    chk(len(c["hw_l186"].split()) == 3 and c["hw_l186"].count("sys.usb.state") == 1
        and c["hw_l186"].split()[0] == "setprop",
        "line186 recheck tokens3 state1 verb setprop")
    chk(len(c["hw_l168"].split()) == 2 and c["hw_l168"].split()[0] == "start",
        "line168 recheck tokens2 verb start")
    chk(classify_line(c["hw_l188"]) == "trigger" and classify_line(c["hw_l189"]) == "command"
        and c["hw_l188"] == "on property:sys.usb.config=fastboot && property:sys.usb.configfs=0"
        and len(c["hw_l188"].split()) == 4,
        f"line188 trigger tokens4 verbatim {c['hw_l188']!r}")
    chk(c["hw_l170"] == "on property:sys.usb.config=none && property:sys.usb.configfs=0"
        and len(c["hw_l170"].split()) == 4 and c["hw_l170"].count("sys.usb.configfs=0") == 1,
        f"line170 tokens4 configfs0-1 verbatim {c['hw_l170']!r}")
    chk(classify_line(c["hw_l187"]) == "blank" and len(c["hw_l187"]) == 0,
        "line187 recheck class blank rawlen0")
    chk(c["hw_l186"].count("setprop sys.usb.state") == 1 and len(c["hw_l186"].split()) == 3,
        "line186 recheck setpropstate1 tokens3")
    chk(classify_line(c["hw_l189"]) == "command" and classify_line(c["hw_l190"]) == "command"
        and c["hw_l189"] == "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.fastboot.pid}"
        and len(c["hw_l189"].split()) == 3,
        f"line189 command tokens3 verbatim {c['hw_l189']!r}")
    chk(c["hw_l171"] == "    stop adbd" and len(c["hw_l171"].split()) == 2
        and c["hw_l171"].count("stop") == 1,
        f"line171 tokens2 stop1 verbatim {c['hw_l171']!r}")
    chk(len(c["hw_l188"].split()) == 4 and c["hw_l188"].count("sys.usb.configfs=0") == 1,
        "line188 recheck tokens4 configfs0-1")
    chk(len(c["hw_l170"].split()) == 4 and c["hw_l170"].count("config=none") == 1,
        "line170 recheck tokens4 confignone1")
    chk(classify_line(c["hw_l190"]) == "command" and classify_line(c["hw_l191"]) == "command"
        and c["hw_l190"] == "    write /sys/class/android_usb/android0/functions fastboot"
        and len(c["hw_l190"].split()) == 3,
        f"line190 command tokens3 verbatim {c['hw_l190']!r}")
    chk(c["hw_l172"] == "    stop fastbootd" and len(c["hw_l172"].split()) == 2
        and c["hw_l172"].count("fastbootd") == 1,
        f"line172 tokens2 fastbootd1 verbatim {c['hw_l172']!r}")
    chk(len(c["hw_l189"].split()) == 3 and c["hw_l189"].count("ro.recovery.usb.fastboot.pid") == 1,
        "line189 recheck tokens3 fastbootpid1")
    chk(len(c["hw_l171"].split()) == 2 and c["hw_l171"].count("adbd") == 1,
        "line171 recheck tokens2 adbd1")
    chk(classify_line(c["hw_l191"]) == "command" and classify_line(c["hw_l192"]) == "command"
        and c["hw_l191"] == "    write /sys/class/android_usb/android0/enable 1"
        and len(c["hw_l191"].split()) == 3,
        f"line191 command tokens3 verbatim {c['hw_l191']!r}")
    chk(c["hw_l173"] == "    write /sys/class/android_usb/android0/enable 0"
        and len(c["hw_l173"].split()) == 3 and c["hw_l173"].count("enable") == 1,
        f"line173 tokens3 enable1 verbatim {c['hw_l173']!r}")
    chk(len(c["hw_l190"].split()) == 3 and c["hw_l190"].count("functions fastboot") == 1,
        "line190 recheck tokens3 functionsfb1")
    chk(len(c["hw_l172"].split()) == 2 and c["hw_l172"].split()[0] == "stop",
        "line172 recheck tokens2 verb stop")
    chk(classify_line(c["hw_l192"]) == "command" and classify_line(c["hw_l193"]) == "blank"
        and c["hw_l192"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l192"].split()) == 3,
        f"line192 command tokens3 verbatim {c['hw_l192']!r}")
    chk(c["hw_l174"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l174"].split()) == 3 and c["hw_l174"].count("sys.usb.state") == 1,
        f"line174 tokens3 state1 verbatim {c['hw_l174']!r}")
    chk(len(c["hw_l191"].split()) == 3 and c["hw_l191"].endswith(" 1")
        and c["hw_l191"].count("android0/enable") == 1,
        "line191 recheck tokens3 trail1 yes enablepath1")
    chk(len(c["hw_l173"].split()) == 3 and c["hw_l173"].endswith(" 0"),
        "line173 recheck tokens3 trail0 yes")
    chk(classify_line(c["hw_l193"]) == "blank" and classify_line(c["hw_l194"]) == "comment"
        and c["hw_l193"] == "" and len(c["hw_l193"].split()) == 0,
        f"line193 blank tokens0 verbatim {c['hw_l193']!r}")
    chk(classify_line(c["hw_l175"]) == "blank" and c["hw_l175"] == ""
        and len(c["hw_l175"].split()) == 0 and len(c["hw_l175"]) == 0,
        f"line175 blank tokens0 rawlen0 verbatim {c['hw_l175']!r}")
    chk(len(c["hw_l192"].split()) == 3 and c["hw_l192"].count("sys.usb.state") == 1
        and c["hw_l192"].split()[0] == "setprop",
        "line192 recheck tokens3 state1 verb setprop")
    chk(len(c["hw_l174"].split()) == 3 and c["hw_l174"].count("setprop sys.usb.state") == 1,
        "line174 recheck tokens3 setpropstate1")
    chk(classify_line(c["hw_l194"]) == "comment" and classify_line(c["hw_l195"]) == "trigger"
        and c["hw_l194"] == "# Configfs triggers" and len(c["hw_l194"].split()) == 3,
        f"line194 comment tokens3 verbatim {c['hw_l194']!r}")
    chk(c["hw_l176"] == "on property:sys.usb.config=adb && property:sys.usb.configfs=0"
        and len(c["hw_l176"].split()) == 4 and c["hw_l176"].count("sys.usb.config=adb") == 1,
        f"line176 tokens4 configadb1 verbatim {c['hw_l176']!r}")
    chk(len(c["hw_l174"].split()) == 3 and c["hw_l174"].count("setprop sys.usb.state") == 1,
        "line174 recheck2 tokens3 setpropstate1")
    chk(len(c["hw_l192"].split()) == 3 and c["hw_l192"].split()[0] == "setprop",
        "line192 recheck tokens3 verb setprop")
    chk(classify_line(c["hw_l195"]) == "trigger" and classify_line(c["hw_l196"]) == "command"
        and c["hw_l195"] == "on property:sys.usb.config=none && property:sys.usb.configfs=1"
        and len(c["hw_l195"].split()) == 4,
        f"line195 trigger tokens4 verbatim {c['hw_l195']!r}")
    chk(c["hw_l177"] == "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid}"
        and len(c["hw_l177"].split()) == 3 and c["hw_l177"].count("ro.recovery.usb.adb.pid") == 1,
        f"line177 tokens3 adbpid1 verbatim {c['hw_l177']!r}")
    chk(len(c["hw_l176"].split()) == 4 and c["hw_l176"].split()[0] == "on",
        "line176 recheck tokens4 verb on")
    chk(len(c["hw_l194"].split()) == 3 and c["hw_l194"].count("# Configfs triggers") == 1,
        "line194 recheck tokens3 configfstrig1")
    chk(classify_line(c["hw_l196"]) == "command" and classify_line(c["hw_l197"]) == "command"
        and c["hw_l196"] == '    write /config/usb_gadget/g1/UDC "none"'
        and len(c["hw_l196"].split()) == 3,
        f"line196 command tokens3 verbatim {c['hw_l196']!r}")
    chk(c["hw_l178"] == "    write /sys/class/android_usb/android0/functions adb"
        and len(c["hw_l178"].split()) == 3 and c["hw_l178"].count("functions") == 1,
        f"line178 tokens3 functions1 verbatim {c['hw_l178']!r}")
    chk(len(c["hw_l177"].split()) == 3 and c["hw_l177"].count("ro.recovery.usb.adb.pid") == 1,
        "line177 recheck tokens3 adbpid1")
    chk(len(c["hw_l195"].split()) == 4 and c["hw_l195"].count("config=none") == 1,
        "line195 recheck tokens4 confignone1")
    chk(classify_line(c["hw_l197"]) == "command" and classify_line(c["hw_l198"]) == "command"
        and c["hw_l197"] == "    stop adbd" and len(c["hw_l197"].split()) == 2,
        f"line197 command tokens2 verbatim {c['hw_l197']!r}")
    chk(c["hw_l179"] == "    write /sys/class/android_usb/android0/enable 1"
        and len(c["hw_l179"].split()) == 3 and c["hw_l179"].count("enable 1") == 1,
        f"line179 tokens3 enable1 verbatim {c['hw_l179']!r}")
    chk(len(c["hw_l178"].split()) == 3 and c["hw_l178"].count("functions adb") == 1,
        "line178 recheck tokens3 functionsadb1")
    chk(len(c["hw_l196"].split()) == 3 and c["hw_l196"].count("usb_gadget/g1/UDC") == 1,
        "line196 recheck tokens3 udc1")
    chk(classify_line(c["hw_l198"]) == "command" and classify_line(c["hw_l199"]) == "command"
        and c["hw_l198"] == "    stop fastbootd" and len(c["hw_l198"].split()) == 2,
        f"line198 command tokens2 verbatim {c['hw_l198']!r}")
    chk(c["hw_l180"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l180"].split()) == 3 and c["hw_l180"].count("setprop") == 1,
        f"line180 tokens3 setprop1 verbatim {c['hw_l180']!r}")
    chk(len(c["hw_l179"].split()) == 3 and c["hw_l179"].count("enable 1") == 1,
        "line179 recheck tokens3 enable1-1")
    chk(len(c["hw_l197"].split()) == 2 and c["hw_l197"].count("stop adbd") == 1,
        "line197 recheck tokens2 stopadbd1")
    chk(classify_line(c["hw_l199"]) == "command" and classify_line(c["hw_l200"]) == "command"
        and c["hw_l199"] == "    setprop sys.usb.ffs.ready 0" and len(c["hw_l199"].split()) == 3,
        f"line199 command tokens3 verbatim {c['hw_l199']!r}")
    chk(classify_line(c["hw_l181"]) == "blank" and c["hw_l181"] == "" and len(c["hw_l181"].split()) == 0
        and classify_line(c["hw_l182"]) == "trigger",
        f"line181 blank tokens0 {c['hw_l181']!r}")
    chk(len(c["hw_l180"].split()) == 3 and c["hw_l180"].count("sys.usb.state") == 1,
        "line180 recheck tokens3 usbstate1")
    chk(len(c["hw_l198"].split()) == 2 and c["hw_l198"].count("stop fastbootd") == 1,
        "line198 recheck tokens2 stopfb1")
    chk(classify_line(c["hw_l200"]) == "command" and classify_line(c["hw_l201"]) == "command"
        and c["hw_l200"] == "    rm /config/usb_gadget/g1/configs/b.1/f1" and len(c["hw_l200"].split()) == 2,
        f"line200 command tokens2 verbatim {c['hw_l200']!r}")
    chk(c["hw_l182"] == "on property:sys.usb.config=sideload && property:sys.usb.configfs=0"
        and len(c["hw_l182"].split()) == 4 and c["hw_l182"].count("sideload") == 1,
        f"line182 tokens4 sideload1 verbatim {c['hw_l182']!r}")
    chk(len(c["hw_l181"].split()) == 0 and classify_line(c["hw_l181"]) == "blank",
        "line181 recheck tokens0 blank")
    chk(len(c["hw_l199"].split()) == 3 and c["hw_l199"].count("sys.usb.ffs.ready") == 1,
        "line199 recheck tokens3 ffsready1")
    chk(classify_line(c["hw_l201"]) == "command" and classify_line(c["hw_l202"]) == "blank"
        and c["hw_l201"] == "    setprop sys.usb.state ${sys.usb.config}" and len(c["hw_l201"].split()) == 3,
        f"line201 command tokens3 verbatim {c['hw_l201']!r}")
    chk(c["hw_l183"] == "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.adb.pid}"
        and len(c["hw_l183"].split()) == 3 and c["hw_l183"].count("idProduct") == 1,
        f"line183 tokens3 idProduct1 verbatim {c['hw_l183']!r}")
    chk(len(c["hw_l182"].split()) == 4 and c["hw_l182"].count("config=sideload") == 1,
        "line182 recheck tokens4 configsideload1")
    chk(len(c["hw_l200"].split()) == 2 and c["hw_l200"].count("configs/b.1/f1") == 1,
        "line200 recheck tokens2 f1-1")
    chk(classify_line(c["hw_l202"]) == "blank" and c["hw_l202"] == "" and len(c["hw_l202"].split()) == 0
        and classify_line(c["hw_l203"]) == "trigger",
        f"line202 blank tokens0 {c['hw_l202']!r}")
    chk(c["hw_l184"] == "    write /sys/class/android_usb/android0/functions adb"
        and len(c["hw_l184"].split()) == 3 and c["hw_l184"].count("functions") == 1,
        f"line184 tokens3 functions1 verbatim {c['hw_l184']!r}")
    chk(len(c["hw_l183"].split()) == 3 and c["hw_l183"].count("idProduct") == 1,
        "line183 recheck tokens3 idProduct1")
    chk(len(c["hw_l201"].split()) == 3 and c["hw_l201"].count("sys.usb.config") == 1,
        "line201 recheck tokens3 usbconfig1")
    chk(classify_line(c["hw_l203"]) == "trigger" and classify_line(c["hw_l204"]) == "command"
        and c["hw_l203"] == "on property:sys.usb.config=sideload && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"
        and len(c["hw_l203"].split()) == 6,
        f"line203 trigger tokens6 verbatim {c['hw_l203']!r}")
    chk(c["hw_l185"] == "    write /sys/class/android_usb/android0/enable 1"
        and len(c["hw_l185"].split()) == 3 and c["hw_l185"].count("enable") == 1,
        f"line185 tokens3 enable1 verbatim {c['hw_l185']!r}")
    chk(len(c["hw_l184"].split()) == 3 and c["hw_l184"].count("functions") == 1,
        "line184 recheck tokens3 functions1")
    chk(len(c["hw_l202"].split()) == 0 and classify_line(c["hw_l202"]) == "blank",
        "line202 recheck tokens0 blank")
    chk(classify_line(c["hw_l204"]) == "command" and classify_line(c["hw_l205"]) == "command"
        and c["hw_l204"] == "    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.adb.pid}"
        and len(c["hw_l204"].split()) == 3,
        f"line204 command tokens3 verbatim {c['hw_l204']!r}")
    chk(c["hw_l186"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l186"].split()) == 3 and c["hw_l186"].count("sys.usb.state") == 1,
        f"line186 tokens3 state1 verbatim {c['hw_l186']!r}")
    chk(len(c["hw_l185"].split()) == 3 and c["hw_l185"].count("enable") == 1,
        "line185 recheck tokens3 enable1")
    chk(len(c["hw_l203"].split()) == 6 and classify_line(c["hw_l203"]) == "trigger",
        "line203 recheck tokens6 trigger")
    chk(classify_line(c["hw_l205"]) == "command" and classify_line(c["hw_l206"]) == "command"
        and c["hw_l205"] == '    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "adb"'
        and len(c["hw_l205"].split()) == 3 and c["hw_l205"].count("functions") == 0,
        f"line205 command tokens3 functions0 verbatim {c['hw_l205']!r}")
    chk(c["hw_l187"] == "" and len(c["hw_l187"].split()) == 0 and classify_line(c["hw_l187"]) == "blank",
        f"line187 blank tokens0 {c['hw_l187']!r}")
    chk(len(c["hw_l186"].split()) == 3 and c["hw_l186"].count("sys.usb.state") == 1,
        "line186 recheck tokens3 state1")
    chk(len(c["hw_l204"].split()) == 3 and c["hw_l204"].count("idProduct") == 1,
        "line204 recheck tokens3 idProduct1")
    chk(classify_line(c["hw_l206"]) == "command" and classify_line(c["hw_l207"]) == "command"
        and c["hw_l206"] == "    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1"
        and len(c["hw_l206"].split()) == 3,
        f"line206 command tokens3 verbatim {c['hw_l206']!r}")
    chk(c["hw_l188"] == "on property:sys.usb.config=fastboot && property:sys.usb.configfs=0"
        and len(c["hw_l188"].split()) == 4 and classify_line(c["hw_l188"]) == "trigger",
        f"line188 trigger tokens4 verbatim {c['hw_l188']!r}")
    chk(len(c["hw_l187"].split()) == 0 and classify_line(c["hw_l187"]) == "blank",
        "line187 recheck tokens0 blank")
    chk(len(c["hw_l205"].split()) == 3 and c["hw_l205"].count("configuration") == 1,
        "line205 recheck tokens3 configuration1")
    chk(classify_line(c["hw_l207"]) == "command" and classify_line(c["hw_l208"]) == "command"
        and c["hw_l207"] == "    write /config/usb_gadget/g1/UDC ${sys.usb.controller}"
        and len(c["hw_l207"].split()) == 3,
        f"line207 command tokens3 verbatim {c['hw_l207']!r}")
    chk(c["hw_l189"] == "    write /sys/class/android_usb/android0/idProduct ${ro.recovery.usb.fastboot.pid}"
        and len(c["hw_l189"].split()) == 3 and c["hw_l189"].count("idProduct") == 1,
        f"line189 tokens3 idProduct1 verbatim {c['hw_l189']!r}")
    chk(len(c["hw_l188"].split()) == 4 and classify_line(c["hw_l188"]) == "trigger",
        "line188 recheck tokens4 trigger")
    chk(len(c["hw_l206"].split()) == 3 and c["hw_l206"].count("symlink") == 1,
        "line206 recheck tokens3 symlink1")
    chk(classify_line(c["hw_l208"]) == "command" and classify_line(c["hw_l209"]) == "blank"
        and c["hw_l208"] == "    setprop sys.usb.state ${sys.usb.config}" and len(c["hw_l208"].split()) == 3,
        f"line208 command tokens3 verbatim {c['hw_l208']!r}")
    chk(c["hw_l190"] == "    write /sys/class/android_usb/android0/functions fastboot"
        and len(c["hw_l190"].split()) == 3 and c["hw_l190"].count("functions") == 1,
        f"line190 tokens3 functions1 verbatim {c['hw_l190']!r}")
    chk(len(c["hw_l189"].split()) == 3 and c["hw_l189"].count("idProduct") == 1,
        "line189 recheck tokens3 idProduct1")
    chk(len(c["hw_l207"].split()) == 3 and c["hw_l207"].count("UDC") == 1,
        "line207 recheck tokens3 udc1")
    chk(classify_line(c["hw_l209"]) == "blank" and c["hw_l209"] == "" and len(c["hw_l209"].split()) == 0
        and classify_line(c["hw_l210"]) == "trigger",
        f"line209 blank tokens0 {c['hw_l209']!r}")
    chk(c["hw_l191"] == "    write /sys/class/android_usb/android0/enable 1"
        and len(c["hw_l191"].split()) == 3 and c["hw_l191"].count("enable") == 1,
        f"line191 tokens3 enable1 verbatim {c['hw_l191']!r}")
    chk(len(c["hw_l190"].split()) == 3 and c["hw_l190"].count("functions") == 1,
        "line190 recheck tokens3 functions1")
    chk(len(c["hw_l208"].split()) == 3 and c["hw_l208"].count("sys.usb.state") == 1,
        "line208 recheck tokens3 state1")
    chk(classify_line(c["hw_l210"]) == "trigger" and classify_line(c["hw_l211"]) == "command"
        and c["hw_l210"] == "on property:sys.usb.config=adb && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"
        and len(c["hw_l210"].split()) == 6,
        f"line210 trigger tokens6 verbatim {c['hw_l210']!r}")
    chk(c["hw_l192"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l192"].split()) == 3 and c["hw_l192"].count("setprop") == 1,
        f"line192 tokens3 setprop1 verbatim {c['hw_l192']!r}")
    chk(len(c["hw_l191"].split()) == 3 and c["hw_l191"].count("enable") == 1,
        "line191 recheck tokens3 enable1")
    chk(len(c["hw_l209"].split()) == 0 and classify_line(c["hw_l209"]) == "blank",
        "line209 recheck tokens0 blank")
    chk(classify_line(c["hw_l211"]) == "command" and classify_line(c["hw_l212"]) == "command"
        and c["hw_l211"] == "    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.adb.pid}"
        and len(c["hw_l211"].split()) == 3,
        f"line211 command tokens3 verbatim {c['hw_l211']!r}")
    chk(c["hw_l193"] == "" and len(c["hw_l193"].split()) == 0 and c["hw_l193"].count("write") == 0
        and classify_line(c["hw_l193"]) == "blank",
        f"line193 blank tokens0 write0 {c['hw_l193']!r}")
    chk(len(c["hw_l192"].split()) == 3 and c["hw_l192"].count("setprop") == 1,
        "line192 recheck tokens3 setprop1")
    chk(len(c["hw_l210"].split()) == 6 and classify_line(c["hw_l210"]) == "trigger",
        "line210 recheck tokens6 trigger")
    chk(classify_line(c["hw_l212"]) == "command" and classify_line(c["hw_l213"]) == "command"
        and c["hw_l212"] == '    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "adb"'
        and len(c["hw_l212"].split()) == 3,
        f"line212 command tokens3 verbatim {c['hw_l212']!r}")
    chk(c["hw_l194"] == "# Configfs triggers"
        and len(c["hw_l194"].split()) == 3 and c["hw_l194"].count("Configfs") == 1,
        f"line194 tokens3 Configfs1 verbatim {c['hw_l194']!r}")
    chk(len(c["hw_l193"].split()) == 0 and classify_line(c["hw_l193"]) == "blank" and c["hw_l193"].count("write") == 0,
        "line193 recheck tokens0 blank write0")
    chk(len(c["hw_l211"].split()) == 3 and c["hw_l211"].count("idProduct") == 1,
        "line211 recheck tokens3 idProduct1")
    chk(classify_line(c["hw_l213"]) == "command" and classify_line(c["hw_l214"]) == "command"
        and c["hw_l213"] == "    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1"
        and len(c["hw_l213"].split()) == 3,
        f"line213 command tokens3 verbatim {c['hw_l213']!r}")
    chk(c["hw_l195"] == "on property:sys.usb.config=none && property:sys.usb.configfs=1"
        and len(c["hw_l195"].split()) == 4 and c["hw_l195"].count("sys.usb.configfs") == 1,
        f"line195 tokens4 configfs1 verbatim {c['hw_l195']!r}")
    chk(len(c["hw_l194"].split()) == 3 and c["hw_l194"].count("Configfs") == 1,
        "line194 recheck tokens3 Configfs1")
    chk(len(c["hw_l212"].split()) == 3 and c["hw_l212"].count("configuration") == 1,
        "line212 recheck tokens3 configuration1")
    chk(classify_line(c["hw_l214"]) == "command" and classify_line(c["hw_l215"]) == "command"
        and c["hw_l214"] == "    write /config/usb_gadget/g1/UDC ${sys.usb.controller}"
        and len(c["hw_l214"].split()) == 3,
        f"line214 command tokens3 verbatim {c['hw_l214']!r}")
    chk(c["hw_l196"] == '    write /config/usb_gadget/g1/UDC "none"'
        and len(c["hw_l196"].split()) == 3 and c["hw_l196"].count("sys.usb") == 0,
        f"line196 tokens3 sysusb0 verbatim {c['hw_l196']!r}")
    chk(len(c["hw_l195"].split()) == 4 and c["hw_l195"].count("sys.usb.configfs") == 1,
        "line195 recheck tokens4 configfs1")
    chk(len(c["hw_l213"].split()) == 3 and c["hw_l213"].count("symlink") == 1,
        "line213 recheck tokens3 symlink1")
    chk(classify_line(c["hw_l215"]) == "command" and classify_line(c["hw_l216"]) == "blank"
        and c["hw_l215"] == "    setprop sys.usb.state ${sys.usb.config}" and len(c["hw_l215"].split()) == 3,
        f"line215 command tokens3 verbatim {c['hw_l215']!r}")
    chk(c["hw_l197"] == "    stop adbd"
        and len(c["hw_l197"].split()) == 2 and c["hw_l197"].count("adbd") == 1,
        f"line197 tokens2 adbd1 verbatim {c['hw_l197']!r}")
    chk(len(c["hw_l196"].split()) == 3 and c["hw_l196"].count("none") == 1,
        "line196 recheck tokens3 none1")
    chk(len(c["hw_l214"].split()) == 3 and c["hw_l214"].count("sys.usb.controller") == 1,
        "line214 recheck tokens3 controller1")
    chk(classify_line(c["hw_l216"]) == "blank" and c["hw_l216"] == "" and len(c["hw_l216"].split()) == 0
        and classify_line(c["hw_l217"]) == "trigger",
        f"line216 blank tokens0 {c['hw_l216']!r}")
    chk(c["hw_l198"] == "    stop fastbootd"
        and len(c["hw_l198"].split()) == 2 and c["hw_l198"].count("adbd") == 0,
        f"line198 tokens2 adbd0 verbatim {c['hw_l198']!r}")
    chk(len(c["hw_l197"].split()) == 2 and c["hw_l197"].count("stop") == 1,
        "line197 recheck tokens2 stop1")
    chk(len(c["hw_l215"].split()) == 3 and c["hw_l215"].count("sys.usb.config") == 1,
        "line215 recheck tokens3 config1")
    chk(classify_line(c["hw_l217"]) == "trigger" and classify_line(c["hw_l218"]) == "command"
        and c["hw_l217"] == "on property:sys.usb.config=fastboot && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"
        and len(c["hw_l217"].split()) == 6,
        f"line217 trigger tokens6 verbatim {c['hw_l217']!r}")
    chk(c["hw_l199"] == "    setprop sys.usb.ffs.ready 0"
        and len(c["hw_l199"].split()) == 3 and c["hw_l199"].count("adbd") == 0,
        f"line199 tokens3 adbd0 verbatim {c['hw_l199']!r}")
    chk(len(c["hw_l198"].split()) == 2 and c["hw_l198"].count("fastbootd") == 1,
        "line198 recheck tokens2 fastbootd1")
    chk(len(c["hw_l216"].split()) == 0 and classify_line(c["hw_l216"]) == "blank",
        "line216 recheck tokens0 blank")
    chk(classify_line(c["hw_l218"]) == "command" and classify_line(c["hw_l219"]) == "command"
        and c["hw_l218"] == "    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.fastboot.pid}"
        and len(c["hw_l218"].split()) == 3,
        f"line218 command tokens3 verbatim {c['hw_l218']!r}")
    chk(c["hw_l200"] == "    rm /config/usb_gadget/g1/configs/b.1/f1"
        and len(c["hw_l200"].split()) == 2 and c["hw_l200"].count("adbd") == 0,
        f"line200 tokens2 adbd0 verbatim {c['hw_l200']!r}")
    chk(len(c["hw_l199"].split()) == 3 and c["hw_l199"].count("setprop") == 1,
        "line199 recheck tokens3 setprop1")
    chk(len(c["hw_l217"].split()) == 6 and c["hw_l217"].count("sys.usb.ffs.ready") == 1,
        "line217 recheck tokens6 ffs1")
    chk(classify_line(c["hw_l219"]) == "command" and classify_line(c["hw_l220"]) == "command"
        and c["hw_l219"] == '    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "fastboot"'
        and len(c["hw_l219"].split()) == 3,
        f"line219 command tokens3 verbatim {c['hw_l219']!r}")
    chk(c["hw_l201"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l201"].split()) == 3 and c["hw_l201"].count("adbd") == 0,
        f"line201 tokens3 adbd0 verbatim {c['hw_l201']!r}")
    chk(len(c["hw_l200"].split()) == 2 and c["hw_l200"].count("usb_gadget") == 1,
        "line200 recheck tokens2 gadget1")
    chk(len(c["hw_l218"].split()) == 3 and c["hw_l218"].count("idProduct") == 1,
        "line218 recheck tokens3 idProduct1")
    chk(classify_line(c["hw_l220"]) == "command" and classify_line(c["hw_l221"]) == "command"
        and c["hw_l220"] == "    symlink /config/usb_gadget/g1/functions/ffs.fastboot /config/usb_gadget/g1/configs/b.1/f1"
        and len(c["hw_l220"].split()) == 3,
        f"line220 command tokens3 verbatim {c['hw_l220']!r}")
    chk(c["hw_l202"] == "" and len(c["hw_l202"].split()) == 0 and c["hw_l202"].count("adbd") == 0,
        f"line202 tokens0 adbd0 {c['hw_l202']!r}")
    chk(len(c["hw_l201"].split()) == 3 and c["hw_l201"].count("setprop") == 1,
        "line201 recheck tokens3 setprop1")
    chk(len(c["hw_l219"].split()) == 3 and c["hw_l219"].count("configuration") == 1,
        "line219 recheck tokens3 configuration1")
    chk(classify_line(c["hw_l221"]) == "command" and classify_line(c["hw_l222"]) == "command"
        and c["hw_l221"] == "    write /config/usb_gadget/g1/UDC ${sys.usb.controller}"
        and len(c["hw_l221"].split()) == 3,
        f"line221 command tokens3 verbatim {c['hw_l221']!r}")
    chk(c["hw_l203"] == "on property:sys.usb.config=sideload && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"
        and len(c["hw_l203"].split()) == 6 and c["hw_l203"].count("adbd") == 0,
        f"line203 tokens6 adbd0 verbatim {c['hw_l203']!r}")
    chk(len(c["hw_l202"].split()) == 0 and c["hw_l202"] == "",
        "line202 recheck tokens0 empty")
    chk(len(c["hw_l201"].split()) == 3 and c["hw_l201"].count("setprop") == 1,
        "line201 recheck tokens3 setprop1")
    chk(classify_line(c["hw_l222"]) == "command" and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_lines"]) == 222 and c["hw_l223"] == ""
        and c["hw_l222"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l222"].split()) == 3,
        f"line222 command tokens3 verbatim {c['hw_l222']!r}")
    chk(c["hw_l204"] == "    write /config/usb_gadget/g1/idProduct 0x${ro.recovery.usb.adb.pid}"
        and len(c["hw_l204"].split()) == 3 and c["hw_l204"].count("adbd") == 0,
        f"line204 tokens3 adbd0 verbatim {c['hw_l204']!r}")
    chk(len(c["hw_l203"].split()) == 6 and c["hw_l203"].count("sideload") == 1,
        "line203 recheck tokens6 sideload1")
    chk(len(c["hw_l202"].split()) == 0 and c["hw_l202"] == "",
        "line202 recheck tokens0 empty")
    chk(len(c["hw_lines"]) == 222 and len(c["hw_lines"]) < 223
        and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_l223"].split()) == 0 and c["hw_l223"] == "",
        f"line223 EOF lines222 tokens0 {c['hw_l223']!r}")
    chk(classify_line(c["hw_l222"]) == "command" and len(c["hw_l222"].split()) == 3
        and c["hw_l222"].count("sys.usb.state") == 1,
        "line222 recheck tokens3 command state1")
    chk(c["hw_l205"] == '    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "adb"'
        and len(c["hw_l205"].split()) == 3 and c["hw_l205"].count("adbd") == 0,
        f"line205 tokens3 adbd0 verbatim {c['hw_l205']!r}")
    chk(len(c["hw_l204"].split()) == 3 and c["hw_l204"].count("idProduct") == 1,
        "line204 recheck tokens3 idProduct1")
    chk(len(c["hw_lines"]) == 222 and len(c["hw_lines"]) < 223
        and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_l223"].split()) == 0 and c["hw_l223"] == "",
        f"line223 EOF lines222 tokens0 {c['hw_l223']!r}")
    chk(classify_line(c["hw_l222"]) == "command" and len(c["hw_l222"].split()) == 3
        and c["hw_l222"].count("sys.usb.state") == 1,
        "line222 recheck tokens3 command state1")
    chk(c["hw_l206"] == "    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1"
        and len(c["hw_l206"].split()) == 3 and c["hw_l206"].count("adbd") == 0,
        f"line206 tokens3 adbd0 verbatim {c['hw_l206']!r}")
    chk(len(c["hw_l205"].split()) == 3 and c["hw_l205"].count("configuration") == 1,
        "line205 recheck tokens3 configuration1")
    chk(len(c["hw_lines"]) == 222 and len(c["hw_lines"]) < 223
        and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_l223"].split()) == 0 and c["hw_l223"] == "",
        f"line223 EOF lines222 tokens0 {c['hw_l223']!r}")
    chk(classify_line(c["hw_l222"]) == "command" and len(c["hw_l222"].split()) == 3
        and c["hw_l222"].count("sys.usb.state") == 1,
        "line222 recheck tokens3 command state1")
    chk(c["hw_l207"] == "    write /config/usb_gadget/g1/UDC ${sys.usb.controller}"
        and len(c["hw_l207"].split()) == 3 and c["hw_l207"].count("adbd") == 0,
        f"line207 tokens3 adbd0 verbatim {c['hw_l207']!r}")
    chk(len(c["hw_l206"].split()) == 3 and c["hw_l206"].count("ffs.adb") == 1,
        "line206 recheck tokens3 ffsadb1")
    chk(len(c["hw_lines"]) == 222 and len(c["hw_lines"]) < 223
        and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_l223"].split()) == 0 and c["hw_l223"] == "",
        f"line223 EOF lines222 tokens0 {c['hw_l223']!r}")
    chk(classify_line(c["hw_l222"]) == "command" and len(c["hw_l222"].split()) == 3
        and c["hw_l222"].count("sys.usb.state") == 1,
        "line222 recheck tokens3 command state1")
    chk(c["hw_l208"] == "    setprop sys.usb.state ${sys.usb.config}"
        and len(c["hw_l208"].split()) == 3 and c["hw_l208"].count("adbd") == 0,
        f"line208 tokens3 adbd0 verbatim {c['hw_l208']!r}")
    chk(len(c["hw_l207"].split()) == 3 and c["hw_l207"].count("usb.controller") == 1,
        "line207 recheck tokens3 controller1")
    chk(len(c["hw_lines"]) == 222 and len(c["hw_lines"]) < 223
        and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_l223"].split()) == 0 and c["hw_l223"] == "",
        f"line223 EOF lines222 tokens0 {c['hw_l223']!r}")
    chk(classify_line(c["hw_l222"]) == "command" and len(c["hw_l222"].split()) == 3
        and c["hw_l222"].count("sys.usb.state") == 1,
        "line222 recheck tokens3 command state1")
    chk(c["hw_l209"] == "" and len(c["hw_l209"].split()) == 0 and c["hw_l209"].count("adbd") == 0,
        f"line209 tokens0 adbd0 {c['hw_l209']!r}")
    chk(len(c["hw_l208"].split()) == 3 and c["hw_l208"].count("sys.usb.config") == 1,
        "line208 recheck tokens3 config1")
    chk(len(c["hw_lines"]) == 222 and len(c["hw_lines"]) < 223
        and classify_line(c["hw_l223"]) == "blank"
        and len(c["hw_l223"].split()) == 0 and c["hw_l223"] == "",
        f"line223 EOF lines222 tokens0 {c['hw_l223']!r}")
    chk(classify_line(c["hw_l222"]) == "command" and len(c["hw_l222"].split()) == 3
        and c["hw_l222"].count("sys.usb.state") == 1,
        "line222 recheck tokens3 command state1")
    chk(c["hw_l210"] == "on property:sys.usb.config=adb && property:sys.usb.ffs.ready=1 && property:sys.usb.configfs=1"
        and len(c["hw_l210"].split()) == 6 and c["hw_l210"].count("adbd") == 0,
        f"line210 tokens6 adbd0 verbatim {c['hw_l210']!r}")
    chk(len(c["hw_l209"].split()) == 0 and classify_line(c["hw_l209"]) == "blank",
        "line209 recheck tokens0 blank")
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
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz97 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    numbered = list(enumerate(c["qcom_lines"], 1))
    brows = sequence_rows(numbered)
    bt = {}
    for _n, _v, t, _tk, _l in brows:
        if t != "-":
            bt[t] = bt.get(t, 0) + 1
    _bocc, _bdistinct, _bcounts = var_census_one(c["qcom_lines"])
    _bhtrig = hw_trigger_detail(c["hw_lines"])
    chk(len(bt) == 15 and ",".join(v for _n, v, _t, _tk, _l in brows) == EXP_SEQ_STR
        and len(command_rows(numbered)) == 5 and len(_bdistinct) == 6 and len(_bhtrig) == 11
        and c["slice132_counts"].get("command", 0) == 23 and len(c["configfs_hits"]) == 12
        and len(c["usb_gadget_hits"]) == 25,
        "fuzz baseline distinct15+seq+cmd5+qcom var6+hw-trigger11+block132-cmd23+configfs12+usb_gadget-lines25 reproduce verbatim")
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
    print("COMMENTS43-46 verbatim numbered:")
    for n, l in c["comments43_46"]:
        print(f" {QCOM_PATH}:{n}: {l}")
    print("SUBTREE31-46 method=prefix-after-/config/usb_gadget/g1-on-f2-target root=exact-base strings=base/strings/ functions=base/functions/ other=else incl mount32 f2=configfs(fs-type,field4=/config not f2):")
    for n, v, t, _tk, l in c["seq_rows"]:
        print(f" {QCOM_PATH}:{n} verb={v} target={t} subtree={subtree_class(t)}: {l}")
    print(f"SUBTREE_COUNTS {dict(c['subtree_counts'])} sum={sum(c['subtree_counts'].values())} by={c['subtree_by']}")
    print("MKDIR_FIELDS31-46 method=split-fields mode=f3-regex-caret0digits shell-owner-token-count:")
    for n, tk, m, s, l in c["mkdir_rows"]:
        print(f" {QCOM_PATH}:{n} fields={len(tk)} mode={m!r} shell={s} toks={tk}: {l}")
    print(f"MKDIR_SHELL_TOKENS_TOTAL={sum(s for _n,_tk,_m,s,_l in c['mkdir_rows'])}")
    print("WRITE_VALUES31-46 method=f3 classes var-brace|quoted-dquotes|hex-0x|other:")
    for n, val, cls in c["write_vals"]:
        print(f" {QCOM_PATH}:{n} class={cls} val={val}")
    print(f"WRITE_VALUE_COUNTS {dict(c['write_val_counts'])} hex_values={[v for _n,v,cls in c['write_vals'] if cls=='hex']}")
    print("LINES44-46 verbatim + verb/target(f2)/value(f3) lane14-class:")
    for n, v, t, val, cls, l in c["l44_46_detail"]:
        print(f" {QCOM_PATH}:{n} verb={v} target={t} value={val} class={cls}: {l}")
    print("STRINGS37-41 targets(f2) + last-component + value-fields(f3; mkdir37 f3=mode 0770):")
    for n, v, t, lc, f3, l in c["strings37_41"]:
        print(f" {QCOM_PATH}:{n} verb={v} target={t} last={lc} f3={f3}: {l}")
    print(f"STRINGS_DISTINCT targets={len(set(t for _n,_v,t,_lc,_f3,_l in c['strings37_41']))} last={list(dict.fromkeys(lc for _n,_v,_t,lc,_f3,_l in c['strings37_41']))} dup_serialnumber@38,39")
    print("FUNCTIONS42-43 verbatim + suffix-after-functions/ + mkdir-mode(f3 ^0[0-9]+$):")
    for n, s, m, fc, l in c["functions42_43"]:
        print(f" {QCOM_PATH}:{n} suffix={s} mode={m!r} fields={fc}: {l}")
    print("ROOT33_OTHER34-36 verbatim + field counts:")
    for n, v, t, f3, fc, l in c["field_rows"]:
        if 33 <= n <= 36:
            print(f" {QCOM_PATH}:{n} verb={v} target={t} f3={f3} fields={fc}: {l}")
    print(f"HEX_MAP line->value all-hex-lines31-46={c['hex_map']}")
    print("COMMANDS_WHOLE_FILE verbatim method=lane11-classify-command(indented-noncomment) + whitespace-split fields:")
    for n, v, tk, l in c["cmd_rows"]:
        print(f" {QCOM_PATH}:{n} block={block_of(n)} verb={v} fields={len(tk)} f1={tk[0] if tk else ''!r} f2={tk[1] if len(tk)>1 else '-'!r} f3plus={' '.join(tk[2:]) if len(tk)>2 else '-'} toks={tk}: {l}")
    print(f"COMMAND_BLOCK_COUNTS init29-48={c['cmd_blocks'].get('init29-48',0)} prop49-59={c['cmd_blocks'].get('prop49-59',0)} fs60-62={c['cmd_blocks'].get('fs60-62',0)}")
    _w = next(r for r in c["cmd_rows"] if r[0] == 61)
    print(f"WAIT61_DETAIL text={_w[3]!r} fields={len(_w[2])} f2={_w[2][1]!r}")
    print(f"BOOTDEVICE_VAR substr-count-all-lines-incl-comments needle={BOOTDEVICE_NEEDLE!r} total={c['bd_total']}:")
    for n, cnt, l in c["bd_hits"]:
        print(f" {QCOM_PATH}:{n} occ={cnt} class={classify_line(l)}: {l}")
    print("VALUES f3+ join-space verbatim:")
    for no, lab in ((29, "write29"), (47, "setprop47"), (50, "setprop50")):
        _r = next(x for x in c["cmd_rows"] if x[0] == no)
        print(f" {lab} key={_r[2][1] if len(_r[2])>1 else '-'!r} value={' '.join(_r[2][2:])}: {_r[3]}")
    print("BOOTDEVICE_CENSUS_RC5 method=CS-substr-count-per-line-sum bare=bd-var(each var occ contains exactly one bootdevice):")
    for pth, bd, var, bare, hits in c["bd_census"]:
        print(f" {pth} short={RC_SHORT.get(pth, '?')} bd={bd} var={var} bare={bare} hitlines={len(hits)}")
        for n, cls, cnt, l in hits:
            print(f"  hit {pth}:{n} class={cls} bd_per_line={cnt}: {l}")
    print(f"HW_BOOTDEVICE_DETAIL hits={_hw[4] if '_hw' in dir() else next(r for r in c['bd_census'] if r[0]==HW_PATH)[4]}")
    print("VAR_CENSUS_RC5 method=regex-dollar-brace-([A-Za-z0-9_.]+)-findall-per-line occ/distinct/counts:")
    for pth, occ, distinct, counts in c["var_rows"]:
        print(f" {pth} short={RC_SHORT.get(pth, '?')} occ={len(occ)} distinct={distinct} counts={dict(counts)}")
        for n, nm in occ:
            print(f"  var {pth}:{n} ${{{nm}}}")
    print(f"VAR_UNION distinct={len(c['var_union'])} {c['var_union']}")
    print("USBCONTROLLER_FORMS method=substr-count exact-var-count bare=line-has-substr-and-no-dollar-brace:")
    for pth, substr, exact, ulines, bare in c["usb_rows"]:
        print(f" {pth} short={RC_SHORT.get(pth, '?')} substr={substr} exact_var={exact} bare={bare}")
        for n, l in ulines:
            print(f"  usb-line {pth}:{n}: {l}")
    print("PROPERTY_TRIGGERS method=stripped-startswith-'on property:' counts per file + texts:")
    for pth, pr in c["prop_rows"]:
        print(f" {pth} short={RC_SHORT.get(pth, '?')} count={len(pr)}")
        for n, l in pr:
            print(f"  prop {pth}:{n}: {l}")
    print(f"HW_LINES total={len(c['hw_lines'])}")
    print("HW_PROPERTY_TRIGGERS11 verbatim method=stripped-startswith-on-property pname=between-on-property-and-first-eq-stripped:")
    for n, pn, l in c["hw_triggers"]:
        print(f" {HW_PATH}:{n} pname={pn}: {l}")
    print(f"HW_PNAMES distinct={len(c['hw_pnames'])} {c['hw_pnames']}")
    print(f"HW_VARS distinct={len(c['hw_var_distinct'])} {c['hw_var_distinct']} counts={dict(c['hw_var_counts'])} top3={c['hw_var_top3']}")
    print(f"VAR_OVERLAP_QCOM count={len(c['var_overlap_qcom'])} {c['var_overlap_qcom']}")
    print("QCOM_BLOCK49-62 method=trigger@49-slice-to62 lane11-classify per-line + commands verbatim:")
    for n, cls, l in c["qblock49_rows"]:
        print(f" {QCOM_PATH}:{n} class={cls}: {l}")
    print(f"QCOM_BLOCK49_COUNTS {dict(c['qblock49_counts'])} commands={[(n, l) for n, cls, l in c['qblock49_rows'] if cls == 'command']}")
    print("HW_USBCONFIG_TRIGGERS10 verbatim method=pname-segment-eq-sys.usb.config:")
    for n, pn, l in c["usbconfig_triggers"]:
        print(f" {HW_PATH}:{n} pname={pn}: {l}")
    print(f"BLOCK132-163 method=slice132-to-before164 lane11-classify counts={dict(c['slice132_counts'])} sum={sum(c['slice132_counts'].values())} (inner col0 triggers inside slice, actuals plainly):")
    for n, cls, l in c["slice132_rows"]:
        print(f" {HW_PATH}:{n} class={cls}: {l}")
    print(f"BLOCK132_COMMANDS_ALL count={len(c['slice132_cmds'])} actual23-over12cap-state-plainly:")
    for n, l in c["slice132_cmds"]:
        print(f" {HW_PATH}:{n} command: {l}")
    print(f"HW_VAR_TOP3 {c['hw_var_top3']} top1_lines_count={len(c['top1_var_lines'])} top1_lines={c['top1_var_lines']}")
    print(f"VAR_VS_PROPERTY exact_var=${{sys.usb.config}} occ={c['usb_var_exact']} substr_raw='sys.usb.config' occ={c['usb_substr_raw']} (incl inside var + inside sys.usb.configfs) usbconfig_trigger_count={len(c['usbconfig_triggers'])}")
    print("ON_LINES_BLOCK132-163 method=stripped-startswith-on-space (+on-property-subset):")
    for n, l in c["on_block"]:
        print(f" {HW_PATH}:{n} onprop={'yes' if l.strip().startswith('on property:') else 'no'}: {l}")
    print(f"ONPROP_SUBSET_BLOCK count={len(c['onprop_block'])} {c['onprop_block']}")
    print(f"BLOCK_VERBS distinct={c['cmd_verbs_distinct']} counts={dict(c['cmd_verbs_counts'])}")
    print("TOP1_LINES_DETAIL method=full-text-at-top1-lines each-has-exact-var:")
    for n, l in c["top1_texts"]:
        print(f" {HW_PATH}:{n} hasvar={'${sys.usb.config}' in l}: {l}")
    print(f"TOP1_GAPS {c['top1_gaps']} largest={c['top1_largest']} line222eqHwLast={c['top1_texts'][-1][1] == c['hw_lines'][221] if c['top1_texts'] and len(c['hw_lines']) == 222 else 'no'}")
    print(f"RAW_DECOMP raw_contains_lines={len(c['raw_lines'])} raw_occ={c['usb_substr_raw']} raw_notvar_count={len(c['raw_notvar'])}:")
    for n, l in c["raw_notvar"]:
        print(f" {HW_PATH}:{n} raw-not-var: {l}")
    print("ON_DETAIL_135_150_157 verbatim + token2 method=whitespace-split-token2:")
    for n, t2, l in c["on_detail_135_150_157"]:
        print(f" {HW_PATH}:{n} token2={t2}: {l}")
    print("MOUNTS_BLOCK3 verbatim method=verb-first-token-eq-mount token2=target:")
    for n, t2, l in c["mounts_block"]:
        print(f" {HW_PATH}:{n} token2={t2}: {l}")
    print("WRITES_BLOCK10 verbatim method=verb-first-token-eq-write:")
    for n, t2, l in c["writes_block"]:
        print(f" {HW_PATH}:{n} token2={t2}: {l}")
    print("LINES150_157_DETAIL verbatim + token2 method=whitespace-split-token2 (135 recheck vs lane22):")
    for n, t2, l in c["on_detail_135_150_157"]:
        print(f" {HW_PATH}:{n} token2={t2}: {l}")
    print(f"MOUNT1 {c['mounts_block'][0] if c['mounts_block'] else 'none'}")
    print(f"MOUNT3 {c['mounts_block'][2] if len(c['mounts_block']) > 2 else 'none'}")
    print(f"WRITE138 verbatim toks={c['write138_toks']} dollarbrace_count={c['write138_text'].count('${')}: {c['write138_text']}")
    print(f"CONFIGFS_CENSUS_HW method=CS-substring-contains-configfs lines={len(c['configfs_hits'])} occ={c['configfs_occ']}:")
    for n, l in c["configfs_hits"]:
        print(f" {HW_PATH}:{n} configfs_occ={l.count('configfs')}: {l}")
    print(f"LINE157_DETAIL text={c['hw_l157']!r} token2={second_token(c['hw_l157'])} configfs=0present={'configfs=0' in c['hw_l157']} configfs=1present={'configfs=1' in c['hw_l157']}")
    print(f"LINE139 class={classify_line(c['hw_l139'])}: {c['hw_l139']}")
    print(f"LINE151 verbatim: {c['hw_l151']}")
    print(f"USB_GADGET_CENSUS_HW method=CS-substring lines={len(c['usb_gadget_hits'])} occ={c['usb_gadget_occ']} first={c['usb_gadget_hits'][0][0] if c['usb_gadget_hits'] else 'none'} actual25-over22cap:")
    for n, l in c["usb_gadget_hits"]:
        print(f" {HW_PATH}:{n} occ={l.count('usb_gadget')}: {l}")
    print("IDVENDOR_CENSUS_HW:")
    for n, l in c["idvendor_hits"]:
        print(f" {HW_PATH}:{n}: {l}")
    print("IDPRODUCT_CENSUS_HW:")
    for n, l in c["idproduct_hits"]:
        print(f" {HW_PATH}:{n}: {l}")
    print(f"LINE157_FULL andand={c['hw_l157'].count('&&')} property={c['hw_l157'].count('property:')}: {c['hw_l157']}")
    _t139 = c["hw_l139"].split()
    print(f"LINE139_FULL verb={_t139[0] if _t139 else ''} tokens={len(_t139)} class={classify_line(c['hw_l139'])}: {c['hw_l139']}")
    print(f"LINE152_FULL idVendor={c['hw_l152'].count('idVendor')} dollarbrace={c['hw_l152'].count('${')}: {c['hw_l152']}")
    print(f"LINE157_TOKENS toks={c['hw_l157'].split()} count={len(c['hw_l157'].split())} token3={c['hw_l157'].split()[2] if len(c['hw_l157'].split())>2 else 'none'}: {c['hw_l157']}")
    print(f"LINE139_TOKENS toks={c['hw_l139'].split()} count={len(c['hw_l139'].split())} token3={c['hw_l139'].split()[2] if len(c['hw_l139'].split())>2 else 'none'}: {c['hw_l139']}")
    print(f"LINE138 verb={c['hw_l138'].split()[0] if c['hw_l138'].split() else ''} agree_lane23={c['hw_l138'] == '    write /config/usb_gadget/g1/idVendor 0x' + chr(36) + '{ro.recovery.usb.vid}'}: {c['hw_l138']}")
    print(f"LINE140 verb={c['hw_l140'].split()[0] if c['hw_l140'].split() else ''}: {c['hw_l140']}")
    print(f"MKDIR_CENSUS_HW method=CS-substring-contains-mkdir lines={len(c['mkdir_hits'])} occ={c['mkdir_occ']}:")
    for n, l in c["mkdir_hits"]:
        print(f" {HW_PATH}:{n}: {l}")
    print(f"LINE158 class={classify_line(c['hw_l158'])}: {c['hw_l158']}")
    print(f"LINE159 class={classify_line(c['hw_l159'])}: {c['hw_l159']}")
    print(f"LINE140 tokens={len(c['hw_l140'].split())} dollarbrace={c['hw_l140'].count('${')}: {c['hw_l140']}")
    print(f"MKDIR20 tenth={c['mkdir_hits'][9][0] if len(c['mkdir_hits'])>9 else 'none'} block_subset={c['mkdir_block_subset']}")
    _t158 = c["hw_l158"].split()
    print(f"LINE158_FULL verb={_t158[0] if _t158 else ''} tokens={len(_t158)}: {c['hw_l158']}")
    print(f"LINE159 class={classify_line(c['hw_l159'])}: {c['hw_l159']}")
    print(f"LINE160 class={classify_line(c['hw_l160'])}: {c['hw_l160']}")
    print(f"LINE141 tokens={len(c['hw_l141'].split())} dollarbrace={c['hw_l141'].count('${')}: {c['hw_l141']}")
    print(f"MKDIR11 eleventh={c['mkdir_hits'][10][0] if len(c['mkdir_hits'])>10 else 'none'} count={len(c['mkdir_hits'])}")
    _t159 = c["hw_l159"].split()
    print(f"LINE159_FULL verb={_t159[0] if _t159 else ''} tokens={len(_t159)}: {c['hw_l159']}")
    print(f"LINE160 class={classify_line(c['hw_l160'])}: {c['hw_l160']}")
    print(f"LINE161 class={classify_line(c['hw_l161'])}: {c['hw_l161']}")
    print(f"LINE142 tokens={len(c['hw_l142'].split())} dollarbrace={c['hw_l142'].count('${')}: {c['hw_l142']}")
    print(f"MKDIR12 twelfth={c['mkdir_hits'][11][0] if len(c['mkdir_hits'])>11 else 'none'} count={len(c['mkdir_hits'])}")
    _t160 = c["hw_l160"].split()
    print(f"LINE160_FULL verb={_t160[0] if _t160 else ''} tokens={len(_t160)}: {c['hw_l160']}")
    print(f"LINE161 class={classify_line(c['hw_l161'])}: {c['hw_l161']}")
    print(f"LINE162 class={classify_line(c['hw_l162'])}: {c['hw_l162']}")
    print(f"LINE143 tokens={len(c['hw_l143'].split())} dollarbrace={c['hw_l143'].count('${')}: {c['hw_l143']}")
    print(f"MKDIR13 thirteenth={c['mkdir_hits'][12][0] if len(c['mkdir_hits'])>12 else 'none'} count={len(c['mkdir_hits'])}")
    _t161 = c["hw_l161"].split()
    print(f"LINE161_FULL verb={_t161[0] if _t161 else ''} tokens={len(_t161)}: {c['hw_l161']}")
    print(f"LINE162 class={classify_line(c['hw_l162'])}: {c['hw_l162']}")
    print(f"LINE163 class={classify_line(c['hw_l163'])}: {c['hw_l163']!r}")
    print(f"LINE144 tokens={len(c['hw_l144'].split())} dollarbrace={c['hw_l144'].count('${')}: {c['hw_l144']}")
    print(f"MKDIR14 fourteenth={c['mkdir_hits'][13][0] if len(c['mkdir_hits'])>13 else 'none'} count={len(c['mkdir_hits'])}")
    _t162 = c["hw_l162"].split()
    print(f"LINE162_FULL verb={_t162[0] if _t162 else ''} tokens={len(_t162)}: {c['hw_l162']}")
    print(f"LINE163 class={classify_line(c['hw_l163'])}: {c['hw_l163']!r}")
    print(f"LINE164 class={classify_line(c['hw_l164'])}: {c['hw_l164']}")
    print(f"LINE145 tokens={len(c['hw_l145'].split())} dollarbrace={c['hw_l145'].count('${')}: {c['hw_l145']}")
    print(f"MKDIR15 fifteenth={c['mkdir_hits'][14][0] if len(c['mkdir_hits'])>14 else 'none'} count={len(c['mkdir_hits'])}")
    print(f"LINE164 class={classify_line(c['hw_l164'])} tokens={len(c['hw_l164'].split())}: {c['hw_l164']}")
    print(f"LINE146 tokens={len(c['hw_l146'].split())} dollarbrace={c['hw_l146'].count('${')}: {c['hw_l146']}")
    print(f"LINE163_RECHECK class={classify_line(c['hw_l163'])} rawlen={len(c['hw_l163'])}: {c['hw_l163']!r}")
    print(f"MKDIR16 sixteenth={c['mkdir_hits'][15][0] if len(c['mkdir_hits'])>15 else 'none'} count={len(c['mkdir_hits'])}")
    print(f"LINE165 class={classify_line(c['hw_l165'])} tokens={len(c['hw_l165'].split())}: {c['hw_l165']}")
    print(f"LINE166 class={classify_line(c['hw_l166'])}: {c['hw_l166']!r}")
    print(f"LINE147 tokens={len(c['hw_l147'].split())} dollarbrace={c['hw_l147'].count('${')}: {c['hw_l147']}")
    print(f"LINE164_RECHECK tokens={len(c['hw_l164'].split())} config_substr={c['hw_l164'].count('sys.usb.config')}: {c['hw_l164']}")
    print(f"MKDIR17 seventeenth={c['mkdir_hits'][16][0] if len(c['mkdir_hits'])>16 else 'none'} count={len(c['mkdir_hits'])}")
    print(f"LINE166 class={classify_line(c['hw_l166'])} tokens={len(c['hw_l166'].split())}: {c['hw_l166']!r}")
    print(f"LINE167 class={classify_line(c['hw_l167'])}: {c['hw_l167']}")
    print(f"LINE148 tokens={len(c['hw_l148'].split())} dollarbrace={c['hw_l148'].count('${')}: {c['hw_l148']}")
    print(f"LINE165_RECHECK tokens={len(c['hw_l165'].split())} verb={c['hw_l165'].split()[0] if c['hw_l165'].split() else ''} adbd={c['hw_l165'].count('adbd')}: {c['hw_l165']}")
    print(f"MKDIR18 eighteenth={c['mkdir_hits'][17][0] if len(c['mkdir_hits'])>17 else 'none'} count={len(c['mkdir_hits'])}")
    print(f"LINE167 class={classify_line(c['hw_l167'])} tokens={len(c['hw_l167'].split())}: {c['hw_l167']}")
    print(f"LINE168 class={classify_line(c['hw_l168'])}: {c['hw_l168']}")
    print(f"LINE149 tokens={len(c['hw_l149'].split())} dollarbrace={c['hw_l149'].count('${')}: {c['hw_l149']!r}")
    print(f"LINE166_RECHECK rawlen={len(c['hw_l166'])} tokens={len(c['hw_l166'].split())}")
    print(f"MKDIR19 nineteenth={c['mkdir_hits'][18][0] if len(c['mkdir_hits'])>18 else 'none'} count={len(c['mkdir_hits'])}")
    print(f"LINE168 class={classify_line(c['hw_l168'])} tokens={len(c['hw_l168'].split())}: {c['hw_l168']}")
    print(f"LINE169 class={classify_line(c['hw_l169'])}: {c['hw_l169']!r}")
    print(f"LINE150 tokens={len(c['hw_l150'].split())} dollarbrace={c['hw_l150'].count('${')}: {c['hw_l150']}")
    print(f"LINE167_RECHECK tokens={len(c['hw_l167'].split())} config_substr={c['hw_l167'].count('sys.usb.config')}: {c['hw_l167']}")
    print(f"MKDIR20 twentieth={c['mkdir_hits'][19][0] if len(c['mkdir_hits'])>19 else 'none'} count={len(c['mkdir_hits'])}")
    print(f"LINE169 class={classify_line(c['hw_l169'])} tokens={len(c['hw_l169'].split())}: {c['hw_l169']!r}")
    print(f"LINE170 class={classify_line(c['hw_l170'])}: {c['hw_l170']}")
    print(f"LINE151_DETAIL tokens={len(c['hw_l151'].split())} dollarbrace={c['hw_l151'].count('${')}: {c['hw_l151']}")
    print(f"LINE168_RECHECK tokens={len(c['hw_l168'].split())} fastbootd={c['hw_l168'].count('fastbootd')}: {c['hw_l168']}")
    print(f"MKDIR_EXHAUSTED count={len(c['mkdir_hits'])} twentieth={c['mkdir_hits'][19][0] if len(c['mkdir_hits'])>19 else 'none'}")
    print(f"LINE170 class={classify_line(c['hw_l170'])} tokens={len(c['hw_l170'].split())}: {c['hw_l170']}")
    print(f"LINE171 class={classify_line(c['hw_l171'])}: {c['hw_l171']}")
    print(f"LINE152_DETAIL tokens={len(c['hw_l152'].split())} dollarbrace={c['hw_l152'].count('${')}: {c['hw_l152']}")
    print(f"LINE169_RECHECK rawlen={len(c['hw_l169'])} tokens={len(c['hw_l169'].split())}")
    print(f"LINE151_RECHECK aliases={c['hw_l151'].count('aliases')} verb={c['hw_l151'].split()[0] if c['hw_l151'].split() else ''}: {c['hw_l151']}")
    print(f"LINE171 class={classify_line(c['hw_l171'])} tokens={len(c['hw_l171'].split())}: {c['hw_l171']}")
    print(f"LINE172 class={classify_line(c['hw_l172'])}: {c['hw_l172']}")
    print(f"LINE153 tokens={len(c['hw_l153'].split())} dollarbrace={c['hw_l153'].count('${')}: {c['hw_l153']}")
    print(f"LINE170_RECHECK tokens={len(c['hw_l170'].split())} configfs={c['hw_l170'].count('sys.usb.configfs')} andand={c['hw_l170'].count('&&')}: {c['hw_l170']}")
    _vid = chr(36) + '{ro.recovery.usb.vid}'
    print(f"LINE152_RECHECK vid_substr={_vid} present={_vid in c['hw_l152']}: {c['hw_l152']}")
    print(f"LINE172 class={classify_line(c['hw_l172'])} tokens={len(c['hw_l172'].split())}: {c['hw_l172']}")
    print(f"LINE173 class={classify_line(c['hw_l173'])}: {c['hw_l173']}")
    print(f"LINE154 tokens={len(c['hw_l154'].split())} dollarbrace={c['hw_l154'].count('${')}: {c['hw_l154']}")
    _mv = chr(36) + '{ro.product.manufacturer}'
    print(f"LINE171_RECHECK tokens={len(c['hw_l171'].split())} verb={c['hw_l171'].split()[0] if c['hw_l171'].split() else ''} adbd={c['hw_l171'].count('adbd')}: {c['hw_l171']}")
    print(f"LINE153_RECHECK iManufacturer={c['hw_l153'].count('iManufacturer')} manuf_var={c['hw_l153'].count(_mv)}")
    print(f"LINE173 class={classify_line(c['hw_l173'])} tokens={len(c['hw_l173'].split())}: {c['hw_l173']}")
    print(f"LINE174 class={classify_line(c['hw_l174'])}: {c['hw_l174']}")
    print(f"LINE155 tokens={len(c['hw_l155'].split())} dollarbrace={c['hw_l155'].count('${')}: {c['hw_l155']}")
    _modelv = chr(36) + '{ro.product.model}'
    print(f"LINE172_RECHECK tokens={len(c['hw_l172'].split())} verb={c['hw_l172'].split()[0] if c['hw_l172'].split() else ''} fastbootd={c['hw_l172'].count('fastbootd')}: {c['hw_l172']}")
    print(f"LINE154_RECHECK iProduct={c['hw_l154'].count('iProduct')} model_var={c['hw_l154'].count(_modelv)}")
    print(f"LINE174 class={classify_line(c['hw_l174'])} tokens={len(c['hw_l174'].split())}: {c['hw_l174']}")
    print(f"LINE175 class={classify_line(c['hw_l175'])}: {c['hw_l175']!r}")
    print(f"LINE156 tokens={len(c['hw_l156'].split())} dollarbrace={c['hw_l156'].count('${')}: {c['hw_l156']!r}")
    _ser = chr(36) + '{ro.serialno}'
    print(f"LINE173_RECHECK tokens={len(c['hw_l173'].split())} enable={c['hw_l173'].count('enable')} trail0={c['hw_l173'].endswith(' 0')}: {c['hw_l173']}")
    print(f"LINE155_RECHECK iSerial={c['hw_l155'].count('iSerial')} serialno_var={c['hw_l155'].count(_ser)}")
    print(f"LINE175 class={classify_line(c['hw_l175'])} tokens={len(c['hw_l175'].split())}: {c['hw_l175']!r}")
    print(f"LINE176 class={classify_line(c['hw_l176'])}: {c['hw_l176']}")
    print(f"LINE157_XX tokens={len(c['hw_l157'].split())} property={c['hw_l157'].count('property:')}: {c['hw_l157']}")
    print(f"LINE174_RECHECK tokens={len(c['hw_l174'].split())} verb={c['hw_l174'].split()[0] if c['hw_l174'].split() else ''} state={c['hw_l174'].count('sys.usb.state')}: {c['hw_l174']}")
    print(f"LINE156_RECHECK rawlen={len(c['hw_l156'])} class={classify_line(c['hw_l156'])}")
    print(f"LINE176 class={classify_line(c['hw_l176'])} tokens={len(c['hw_l176'].split())}: {c['hw_l176']}")
    print(f"LINE177 class={classify_line(c['hw_l177'])}: {c['hw_l177']}")
    print(f"LINE158_DETAIL tokens={len(c['hw_l158'].split())} count0775={c['hw_l158'].count('0775')}: {c['hw_l158']}")
    print(f"LINE175_RECHECK tokens={len(c['hw_l175'].split())} class={classify_line(c['hw_l175'])} rawlen={len(c['hw_l175'])}")
    print(f"LINE157_RECHECK2 tokens={len(c['hw_l157'].split())} fs={c['hw_l157'].count('fs')}: {c['hw_l157']}")
    print(f"LINE177 class={classify_line(c['hw_l177'])} tokens={len(c['hw_l177'].split())} idProduct={c['hw_l177'].count('idProduct')}: {c['hw_l177']}")
    print(f"LINE178 class={classify_line(c['hw_l178'])}: {c['hw_l178']}")
    print(f"LINE159_DETAIL tokens={len(c['hw_l159'].split())} usbffsadb={c['hw_l159'].count('usb-ffs/adb')}: {c['hw_l159']}")
    print(f"LINE176_RECHECK tokens={len(c['hw_l176'].split())} configadb={c['hw_l176'].count('sys.usb.config=adb')} andand={c['hw_l176'].count('&&')}: {c['hw_l176']}")
    print(f"LINE158_RECHECK count0775={c['hw_l158'].count('0775')} verb={c['hw_l158'].split()[0] if c['hw_l158'].split() else ''}")
    print(f"LINE178 class={classify_line(c['hw_l178'])} tokens={len(c['hw_l178'].split())}: {c['hw_l178']}")
    print(f"LINE179 class={classify_line(c['hw_l179'])}: {c['hw_l179']}")
    print(f"LINE160_DETAIL tokens={len(c['hw_l160'].split())} verb={c['hw_l160'].split()[0] if c['hw_l160'].split() else ''}: {c['hw_l160']}")
    _adbpid = chr(36) + '{ro.recovery.usb.adb.pid}'
    print(f"LINE177_RECHECK tokens={len(c['hw_l177'].split())} idProduct={c['hw_l177'].count('idProduct')} adbpid_present={_adbpid in c['hw_l177']}")
    print(f"LINE159_RECHECK tokens={len(c['hw_l159'].split())} count0770={c['hw_l159'].count('0770')}")
    print(f"LINE179 class={classify_line(c['hw_l179'])} tokens={len(c['hw_l179'].split())}: {c['hw_l179']}")
    print(f"LINE180 class={classify_line(c['hw_l180'])}: {c['hw_l180']}")
    print(f"LINE161_DETAIL tokens={len(c['hw_l161'].split())} fastboot={c['hw_l161'].count('fastboot')}: {c['hw_l161']}")
    print(f"LINE178_RECHECK tokens={len(c['hw_l178'].split())} functions={c['hw_l178'].count('functions')} trailing_adb={c['hw_l178'].endswith(' adb')}")
    print(f"LINE160_RECHECK verb={c['hw_l160'].split()[0] if c['hw_l160'].split() else ''} functionfs={c['hw_l160'].count('functionfs')} uid2000={'uid=2000' in c['hw_l160']}")
    print(f"LINE180 class={classify_line(c['hw_l180'])} tokens={len(c['hw_l180'].split())}: {c['hw_l180']}")
    print(f"LINE181 class={classify_line(c['hw_l181'])}: {c['hw_l181']!r}")
    print(f"LINE162_DETAIL tokens={len(c['hw_l162'].split())} verb={c['hw_l162'].split()[0] if c['hw_l162'].split() else ''}: {c['hw_l162']}")
    print(f"LINE179_RECHECK tokens={len(c['hw_l179'].split())} enable={c['hw_l179'].count('enable')} trail1={c['hw_l179'].endswith(' 1')}")
    print(f"LINE161_RECHECK tokens={len(c['hw_l161'].split())} systemsystem={c['hw_l161'].count('system system')}")
    print(f"LINE181 class={classify_line(c['hw_l181'])} tokens={len(c['hw_l181'].split())}: {c['hw_l181']!r}")
    print(f"LINE182 class={classify_line(c['hw_l182'])}: {c['hw_l182']}")
    print(f"LINE163_DETAIL tokens={len(c['hw_l163'].split())} class={classify_line(c['hw_l163'])}: {c['hw_l163']!r}")
    print(f"LINE180_RECHECK tokens={len(c['hw_l180'].split())} verb={c['hw_l180'].split()[0] if c['hw_l180'].split() else ''} state={c['hw_l180'].count('sys.usb.state')}: {c['hw_l180']}")
    print(f"LINE162_RECHECK verb={c['hw_l162'].split()[0] if c['hw_l162'].split() else ''} rmode={'rmode=0770' in c['hw_l162']} uid1000={c['hw_l162'].count('uid=1000')}")
    print(f"LINE182 class={classify_line(c['hw_l182'])} tokens={len(c['hw_l182'].split())}: {c['hw_l182']}")
    print(f"LINE183 class={classify_line(c['hw_l183'])}: {c['hw_l183']}")
    print(f"LINE164_FULL tokens={len(c['hw_l164'].split())} configadb={c['hw_l164'].count('sys.usb.config=adb')}: {c['hw_l164']}")
    print(f"LINE181_RECHECK class={classify_line(c['hw_l181'])} rawlen={len(c['hw_l181'])}")
    print(f"CONFIGFS0_CENSUS count={len(c['configfs0_hits'])} lines={[n for n,_l in c['configfs0_hits']]}")
    print(f"LINE183 class={classify_line(c['hw_l183'])} tokens={len(c['hw_l183'].split())}: {c['hw_l183']}")
    print(f"LINE184 class={classify_line(c['hw_l184'])}: {c['hw_l184']}")
    print(f"LINE165_FULL tokens={len(c['hw_l165'].split())} adbd={c['hw_l165'].count('adbd')}: {c['hw_l165']}")
    print(f"LINE182_RECHECK tokens={len(c['hw_l182'].split())} sideload={c['hw_l182'].count('sideload')} configfs0={c['hw_l182'].count('configfs=0')}")
    print(f"LINE164_RECHECK tokens={len(c['hw_l164'].split())} onprop={c['hw_l164'].count('on property:')}")
    print(f"LINE184 class={classify_line(c['hw_l184'])} tokens={len(c['hw_l184'].split())}: {c['hw_l184']}")
    print(f"LINE185 class={classify_line(c['hw_l185'])}: {c['hw_l185']}")
    print(f"LINE166 class={classify_line(c['hw_l166'])} tokens={len(c['hw_l166'].split())} rawlen={len(c['hw_l166'])}: {c['hw_l166']!r}")
    _adbpid2 = chr(36) + '{ro.recovery.usb.adb.pid}'
    print(f"LINE183_RECHECK tokens={len(c['hw_l183'].split())} idProduct={c['hw_l183'].count('idProduct')} adbpid_present={_adbpid2 in c['hw_l183']}")
    print(f"LINE165_RECHECK tokens={len(c['hw_l165'].split())} verb={c['hw_l165'].split()[0] if c['hw_l165'].split() else ''}")
    print(f"LINE185 class={classify_line(c['hw_l185'])} tokens={len(c['hw_l185'].split())}: {c['hw_l185']}")
    print(f"LINE186 class={classify_line(c['hw_l186'])}: {c['hw_l186']}")
    print(f"LINE167_FULL tokens={len(c['hw_l167'].split())} fastboot={c['hw_l167'].count('fastboot')}: {c['hw_l167']}")
    print(f"LINE184_RECHECK tokens={len(c['hw_l184'].split())} functions={c['hw_l184'].count('functions')} trailing_adb={c['hw_l184'].endswith(' adb')}")
    print(f"LINE166_RECHECK class={classify_line(c['hw_l166'])} rawlen={len(c['hw_l166'])}")
    print(f"LINE186 class={classify_line(c['hw_l186'])} tokens={len(c['hw_l186'].split())}: {c['hw_l186']}")
    print(f"LINE187 class={classify_line(c['hw_l187'])}: {c['hw_l187']!r}")
    print(f"LINE168_FULL tokens={len(c['hw_l168'].split())} fastbootd={c['hw_l168'].count('fastbootd')}: {c['hw_l168']}")
    print(f"LINE185_RECHECK tokens={len(c['hw_l185'].split())} enable={c['hw_l185'].count('enable')} trail1={c['hw_l185'].endswith(' 1')}")
    print(f"LINE167_RECHECK tokens={len(c['hw_l167'].split())} configfastboot={c['hw_l167'].count('sys.usb.config=fastboot')}")
    print(f"LINE187 class={classify_line(c['hw_l187'])} tokens={len(c['hw_l187'].split())}: {c['hw_l187']!r}")
    print(f"LINE188 class={classify_line(c['hw_l188'])}: {c['hw_l188']}")
    print(f"LINE169 class={classify_line(c['hw_l169'])} tokens={len(c['hw_l169'].split())} rawlen={len(c['hw_l169'])}: {c['hw_l169']!r}")
    print(f"LINE186_RECHECK tokens={len(c['hw_l186'].split())} state={c['hw_l186'].count('sys.usb.state')} verb={c['hw_l186'].split()[0] if c['hw_l186'].split() else ''}")
    print(f"LINE168_RECHECK tokens={len(c['hw_l168'].split())} verb={c['hw_l168'].split()[0] if c['hw_l168'].split() else ''}")
    print(f"LINE188 class={classify_line(c['hw_l188'])} tokens={len(c['hw_l188'].split())}: {c['hw_l188']}")
    print(f"LINE189 class={classify_line(c['hw_l189'])}: {c['hw_l189']}")
    print(f"LINE170_FULL tokens={len(c['hw_l170'].split())} configfs0={c['hw_l170'].count('sys.usb.configfs=0')}: {c['hw_l170']}")
    print(f"LINE187_RECHECK class={classify_line(c['hw_l187'])} rawlen={len(c['hw_l187'])}")
    print(f"LINE186_RECHECK setpropstate={c['hw_l186'].count('setprop sys.usb.state')} tokens={len(c['hw_l186'].split())}")
    print(f"LINE189 class={classify_line(c['hw_l189'])} tokens={len(c['hw_l189'].split())}: {c['hw_l189']}")
    print(f"LINE190 class={classify_line(c['hw_l190'])}: {c['hw_l190']}")
    print(f"LINE171_FULL tokens={len(c['hw_l171'].split())} stop={c['hw_l171'].count('stop')}: {c['hw_l171']}")
    print(f"LINE188_RECHECK tokens={len(c['hw_l188'].split())} configfs0={c['hw_l188'].count('sys.usb.configfs=0')}")
    print(f"LINE170_RECHECK tokens={len(c['hw_l170'].split())} confignone={c['hw_l170'].count('config=none')}")
    print(f"LINE190 class={classify_line(c['hw_l190'])} tokens={len(c['hw_l190'].split())}: {c['hw_l190']}")
    print(f"LINE191 class={classify_line(c['hw_l191'])}: {c['hw_l191']}")
    print(f"LINE172_FULL tokens={len(c['hw_l172'].split())} fastbootd={c['hw_l172'].count('fastbootd')}: {c['hw_l172']}")
    print(f"LINE189_RECHECK tokens={len(c['hw_l189'].split())} fastbootpid={c['hw_l189'].count('ro.recovery.usb.fastboot.pid')}")
    print(f"LINE171_RECHECK tokens={len(c['hw_l171'].split())} adbd={c['hw_l171'].count('adbd')}")
    print(f"LINE191 class={classify_line(c['hw_l191'])} tokens={len(c['hw_l191'].split())}: {c['hw_l191']}")
    print(f"LINE192 class={classify_line(c['hw_l192'])}: {c['hw_l192']}")
    print(f"LINE173_FULL tokens={len(c['hw_l173'].split())} enable={c['hw_l173'].count('enable')}: {c['hw_l173']}")
    print(f"LINE190_RECHECK tokens={len(c['hw_l190'].split())} functionsfb={c['hw_l190'].count('functions fastboot')}")
    print(f"LINE172_RECHECK tokens={len(c['hw_l172'].split())} verb={c['hw_l172'].split()[0] if c['hw_l172'].split() else ''}")
    print(f"LINE192 class={classify_line(c['hw_l192'])} tokens={len(c['hw_l192'].split())}: {c['hw_l192']}")
    print(f"LINE193 class={classify_line(c['hw_l193'])}: {c['hw_l193']!r}")
    print(f"LINE174_FULL tokens={len(c['hw_l174'].split())} state={c['hw_l174'].count('sys.usb.state')}: {c['hw_l174']}")
    print(f"LINE191_RECHECK tokens={len(c['hw_l191'].split())} trail1={c['hw_l191'].endswith(' 1')} enablepath={c['hw_l191'].count('android0/enable')}")
    print(f"LINE173_RECHECK tokens={len(c['hw_l173'].split())} trail0={c['hw_l173'].endswith(' 0')}")
    print(f"LINE193 class={classify_line(c['hw_l193'])} tokens={len(c['hw_l193'].split())}: {c['hw_l193']!r}")
    print(f"LINE194 class={classify_line(c['hw_l194'])}: {c['hw_l194']}")
    print(f"LINE175 class={classify_line(c['hw_l175'])} tokens={len(c['hw_l175'].split())} rawlen={len(c['hw_l175'])}: {c['hw_l175']!r}")
    print(f"LINE192_RECHECK tokens={len(c['hw_l192'].split())} state={c['hw_l192'].count('sys.usb.state')} verb={c['hw_l192'].split()[0] if c['hw_l192'].split() else ''}")
    print(f"LINE174_RECHECK tokens={len(c['hw_l174'].split())} setpropstate={c['hw_l174'].count('setprop sys.usb.state')}")
    print(f"LINE194 class={classify_line(c['hw_l194'])} tokens={len(c['hw_l194'].split())}: {c['hw_l194']}")
    print(f"LINE195 class={classify_line(c['hw_l195'])}: {c['hw_l195']}")
    print(f"LINE176_FULL tokens={len(c['hw_l176'].split())} configadb={c['hw_l176'].count('sys.usb.config=adb')}: {c['hw_l176']}")
    print(f"LINE174_RECHECK2 tokens={len(c['hw_l174'].split())} setpropstate={c['hw_l174'].count('setprop sys.usb.state')}")
    print(f"LINE192_RECHECK2 tokens={len(c['hw_l192'].split())} verb={c['hw_l192'].split()[0] if c['hw_l192'].split() else ''}")
    print(f"LINE195 class={classify_line(c['hw_l195'])} tokens={len(c['hw_l195'].split())}: {c['hw_l195']}")
    print(f"LINE196 class={classify_line(c['hw_l196'])}: {c['hw_l196']}")
    print(f"LINE177_FULL tokens={len(c['hw_l177'].split())} adbpid={c['hw_l177'].count('ro.recovery.usb.adb.pid')}: {c['hw_l177']}")
    print(f"LINE176_RECHECK2 tokens={len(c['hw_l176'].split())} verb={c['hw_l176'].split()[0] if c['hw_l176'].split() else ''}")
    print(f"LINE194_RECHECK tokens={len(c['hw_l194'].split())} configfstrig={c['hw_l194'].count('# Configfs triggers')}")
    print(f"LINE196 class={classify_line(c['hw_l196'])} tokens={len(c['hw_l196'].split())}: {c['hw_l196']}")
    print(f"LINE197 class={classify_line(c['hw_l197'])}: {c['hw_l197']}")
    print(f"LINE178_FULL tokens={len(c['hw_l178'].split())} functions={c['hw_l178'].count('functions')}: {c['hw_l178']}")
    print(f"LINE177_RECHECK2 tokens={len(c['hw_l177'].split())} adbpid={c['hw_l177'].count('ro.recovery.usb.adb.pid')}")
    print(f"LINE195_RECHECK tokens={len(c['hw_l195'].split())} confignone={c['hw_l195'].count('config=none')}")
    print(f"LINE197 class={classify_line(c['hw_l197'])} tokens={len(c['hw_l197'].split())}: {c['hw_l197']}")
    print(f"LINE198 class={classify_line(c['hw_l198'])}: {c['hw_l198']}")
    print(f"LINE179_FULL tokens={len(c['hw_l179'].split())} enable1={c['hw_l179'].count('enable 1')}: {c['hw_l179']}")
    print(f"LINE178_RECHECK2 tokens={len(c['hw_l178'].split())} functionsadb={c['hw_l178'].count('functions adb')}")
    print(f"LINE196_RECHECK tokens={len(c['hw_l196'].split())} udc={c['hw_l196'].count('usb_gadget/g1/UDC')}")
    print(f"LINE198 class={classify_line(c['hw_l198'])} tokens={len(c['hw_l198'].split())}: {c['hw_l198']}")
    print(f"LINE199 class={classify_line(c['hw_l199'])}: {c['hw_l199']}")
    print(f"LINE180_FULL tokens={len(c['hw_l180'].split())} setprop={c['hw_l180'].count('setprop')}: {c['hw_l180']}")
    print(f"LINE179_RECHECK2 tokens={len(c['hw_l179'].split())} enable1={c['hw_l179'].count('enable 1')}")
    print(f"LINE197_RECHECK tokens={len(c['hw_l197'].split())} stopadbd={c['hw_l197'].count('stop adbd')}")
    print(f"LINE199 class={classify_line(c['hw_l199'])} tokens={len(c['hw_l199'].split())}: {c['hw_l199']}")
    print(f"LINE200 class={classify_line(c['hw_l200'])}: {c['hw_l200']}")
    print(f"LINE181 class={classify_line(c['hw_l181'])} tokens={len(c['hw_l181'].split())} text={c['hw_l181']!r}")
    print(f"LINE182 class={classify_line(c['hw_l182'])}: {c['hw_l182']}")
    print(f"LINE180_RECHECK2 tokens={len(c['hw_l180'].split())} usbstate={c['hw_l180'].count('sys.usb.state')}")
    print(f"LINE198_RECHECK tokens={len(c['hw_l198'].split())} stopfb={c['hw_l198'].count('stop fastbootd')}")
    print(f"LINE200 class={classify_line(c['hw_l200'])} tokens={len(c['hw_l200'].split())}: {c['hw_l200']}")
    print(f"LINE201 class={classify_line(c['hw_l201'])}: {c['hw_l201']}")
    print(f"LINE182_FULL tokens={len(c['hw_l182'].split())} sideload={c['hw_l182'].count('sideload')}: {c['hw_l182']}")
    print(f"LINE181_RECHECK tokens={len(c['hw_l181'].split())} class={classify_line(c['hw_l181'])}")
    print(f"LINE199_RECHECK tokens={len(c['hw_l199'].split())} ffsready={c['hw_l199'].count('sys.usb.ffs.ready')}")
    print(f"LINE201 class={classify_line(c['hw_l201'])} tokens={len(c['hw_l201'].split())}: {c['hw_l201']}")
    print(f"LINE202 class={classify_line(c['hw_l202'])}: {c['hw_l202']!r}")
    print(f"LINE183_FULL tokens={len(c['hw_l183'].split())} idProduct={c['hw_l183'].count('idProduct')}: {c['hw_l183']}")
    print(f"LINE182_RECHECK tokens={len(c['hw_l182'].split())} configsideload={c['hw_l182'].count('config=sideload')}")
    print(f"LINE200_RECHECK tokens={len(c['hw_l200'].split())} f1={c['hw_l200'].count('configs/b.1/f1')}")
    print(f"LINE202 class={classify_line(c['hw_l202'])} tokens={len(c['hw_l202'].split())} text={c['hw_l202']!r}")
    print(f"LINE203 class={classify_line(c['hw_l203'])}: {c['hw_l203']}")
    print(f"LINE184_FULL tokens={len(c['hw_l184'].split())} functions={c['hw_l184'].count('functions')}: {c['hw_l184']}")
    print(f"LINE183_RECHECK tokens={len(c['hw_l183'].split())} idProduct={c['hw_l183'].count('idProduct')}")
    print(f"LINE201_RECHECK tokens={len(c['hw_l201'].split())} usbconfig={c['hw_l201'].count('sys.usb.config')}")
    print(f"LINE203 class={classify_line(c['hw_l203'])} tokens={len(c['hw_l203'].split())}: {c['hw_l203']}")
    print(f"LINE204 class={classify_line(c['hw_l204'])}: {c['hw_l204']}")
    print(f"LINE185_FULL tokens={len(c['hw_l185'].split())} enable={c['hw_l185'].count('enable')}: {c['hw_l185']}")
    print(f"LINE184_RECHECK tokens={len(c['hw_l184'].split())} functions={c['hw_l184'].count('functions')}")
    print(f"LINE202_RECHECK tokens={len(c['hw_l202'].split())} class={classify_line(c['hw_l202'])}")
    print(f"LINE204 class={classify_line(c['hw_l204'])} tokens={len(c['hw_l204'].split())}: {c['hw_l204']}")
    print(f"LINE205 class={classify_line(c['hw_l205'])}: {c['hw_l205']}")
    print(f"LINE186_FULL tokens={len(c['hw_l186'].split())} state={c['hw_l186'].count('sys.usb.state')}: {c['hw_l186']}")
    print(f"LINE185_RECHECK tokens={len(c['hw_l185'].split())} enable={c['hw_l185'].count('enable')}")
    print(f"LINE203_RECHECK tokens={len(c['hw_l203'].split())} class={classify_line(c['hw_l203'])}")
    print(f"LINE205 class={classify_line(c['hw_l205'])} tokens={len(c['hw_l205'].split())} functions={c['hw_l205'].count('functions')}: {c['hw_l205']}")
    print(f"LINE206 class={classify_line(c['hw_l206'])}: {c['hw_l206']}")
    print(f"LINE187_FULL tokens={len(c['hw_l187'].split())} class={classify_line(c['hw_l187'])} text={c['hw_l187']!r}")
    print(f"LINE186_RECHECK tokens={len(c['hw_l186'].split())} state={c['hw_l186'].count('sys.usb.state')}")
    print(f"LINE204_RECHECK tokens={len(c['hw_l204'].split())} idProduct={c['hw_l204'].count('idProduct')}")
    print(f"LINE206 class={classify_line(c['hw_l206'])} tokens={len(c['hw_l206'].split())}: {c['hw_l206']}")
    print(f"LINE207 class={classify_line(c['hw_l207'])}: {c['hw_l207']}")
    print(f"LINE188_FULL tokens={len(c['hw_l188'].split())} class={classify_line(c['hw_l188'])}: {c['hw_l188']}")
    print(f"LINE187_RECHECK tokens={len(c['hw_l187'].split())} class={classify_line(c['hw_l187'])}")
    print(f"LINE205_RECHECK tokens={len(c['hw_l205'].split())} configuration={c['hw_l205'].count('configuration')}")
    print(f"LINE207 class={classify_line(c['hw_l207'])} tokens={len(c['hw_l207'].split())}: {c['hw_l207']}")
    print(f"LINE208 class={classify_line(c['hw_l208'])}: {c['hw_l208']}")
    print(f"LINE189_FULL tokens={len(c['hw_l189'].split())} idProduct={c['hw_l189'].count('idProduct')}: {c['hw_l189']}")
    print(f"LINE188_RECHECK tokens={len(c['hw_l188'].split())} class={classify_line(c['hw_l188'])}")
    print(f"LINE206_RECHECK tokens={len(c['hw_l206'].split())} symlink={c['hw_l206'].count('symlink')}")
    print(f"LINE208 class={classify_line(c['hw_l208'])} tokens={len(c['hw_l208'].split())}: {c['hw_l208']}")
    print(f"LINE209 class={classify_line(c['hw_l209'])}: {c['hw_l209']!r}")
    print(f"LINE190_FULL tokens={len(c['hw_l190'].split())} functions={c['hw_l190'].count('functions')}: {c['hw_l190']}")
    print(f"LINE189_RECHECK tokens={len(c['hw_l189'].split())} idProduct={c['hw_l189'].count('idProduct')}")
    print(f"LINE207_RECHECK tokens={len(c['hw_l207'].split())} udc={c['hw_l207'].count('UDC')}")
    print(f"LINE209 class={classify_line(c['hw_l209'])} tokens={len(c['hw_l209'].split())} text={c['hw_l209']!r}")
    print(f"LINE210 class={classify_line(c['hw_l210'])}: {c['hw_l210']}")
    print(f"LINE191_FULL tokens={len(c['hw_l191'].split())} enable={c['hw_l191'].count('enable')}: {c['hw_l191']}")
    print(f"LINE190_RECHECK tokens={len(c['hw_l190'].split())} functions={c['hw_l190'].count('functions')}")
    print(f"LINE208_RECHECK tokens={len(c['hw_l208'].split())} state={c['hw_l208'].count('sys.usb.state')}")
    print(f"LINE210 class={classify_line(c['hw_l210'])} tokens={len(c['hw_l210'].split())}: {c['hw_l210']}")
    print(f"LINE211 class={classify_line(c['hw_l211'])}: {c['hw_l211']}")
    print(f"LINE192_FULL tokens={len(c['hw_l192'].split())} setprop={c['hw_l192'].count('setprop')}: {c['hw_l192']}")
    print(f"LINE191_RECHECK tokens={len(c['hw_l191'].split())} enable={c['hw_l191'].count('enable')}")
    print(f"LINE209_RECHECK tokens={len(c['hw_l209'].split())} class={classify_line(c['hw_l209'])}")
    print(f"LINE211 class={classify_line(c['hw_l211'])} tokens={len(c['hw_l211'].split())}: {c['hw_l211']}")
    print(f"LINE212 class={classify_line(c['hw_l212'])}: {c['hw_l212']}")
    print(f"LINE193_FULL tokens={len(c['hw_l193'].split())} write={c['hw_l193'].count('write')} class={classify_line(c['hw_l193'])} text={c['hw_l193']!r}")
    print(f"LINE192_RECHECK tokens={len(c['hw_l192'].split())} setprop={c['hw_l192'].count('setprop')}")
    print(f"LINE210_RECHECK tokens={len(c['hw_l210'].split())} class={classify_line(c['hw_l210'])}")
    print(f"LINE212 class={classify_line(c['hw_l212'])} tokens={len(c['hw_l212'].split())}: {c['hw_l212']}")
    print(f"LINE213 class={classify_line(c['hw_l213'])}: {c['hw_l213']}")
    print(f"LINE194_FULL tokens={len(c['hw_l194'].split())} Configfs={c['hw_l194'].count('Configfs')}: {c['hw_l194']}")
    print(f"LINE193_RECHECK tokens={len(c['hw_l193'].split())} class={classify_line(c['hw_l193'])} write={c['hw_l193'].count('write')}")
    print(f"LINE211_RECHECK tokens={len(c['hw_l211'].split())} idProduct={c['hw_l211'].count('idProduct')}")
    print(f"LINE213 class={classify_line(c['hw_l213'])} tokens={len(c['hw_l213'].split())}: {c['hw_l213']}")
    print(f"LINE214 class={classify_line(c['hw_l214'])}: {c['hw_l214']}")
    print(f"LINE195_FULL tokens={len(c['hw_l195'].split())} configfs={c['hw_l195'].count('sys.usb.configfs')}: {c['hw_l195']}")
    print(f"LINE194_RECHECK tokens={len(c['hw_l194'].split())} Configfs={c['hw_l194'].count('Configfs')}")
    print(f"LINE212_RECHECK tokens={len(c['hw_l212'].split())} configuration={c['hw_l212'].count('configuration')}")
    print(f"LINE214 class={classify_line(c['hw_l214'])} tokens={len(c['hw_l214'].split())}: {c['hw_l214']}")
    print(f"LINE215 class={classify_line(c['hw_l215'])}: {c['hw_l215']}")
    print(f"LINE196_FULL tokens={len(c['hw_l196'].split())} sysusb={c['hw_l196'].count('sys.usb')}: {c['hw_l196']}")
    print(f"LINE195_RECHECK tokens={len(c['hw_l195'].split())} configfs={c['hw_l195'].count('sys.usb.configfs')}")
    print(f"LINE213_RECHECK tokens={len(c['hw_l213'].split())} symlink={c['hw_l213'].count('symlink')}")
    print(f"LINE215 class={classify_line(c['hw_l215'])} tokens={len(c['hw_l215'].split())}: {c['hw_l215']}")
    print(f"LINE216 class={classify_line(c['hw_l216'])}: {c['hw_l216']!r}")
    print(f"LINE197_FULL tokens={len(c['hw_l197'].split())} adbd={c['hw_l197'].count('adbd')}: {c['hw_l197']}")
    print(f"LINE196_RECHECK tokens={len(c['hw_l196'].split())} none={c['hw_l196'].count('none')}")
    print(f"LINE214_RECHECK tokens={len(c['hw_l214'].split())} controller={c['hw_l214'].count('sys.usb.controller')}")
    print(f"LINE216 class={classify_line(c['hw_l216'])} tokens={len(c['hw_l216'].split())} text={c['hw_l216']!r}")
    print(f"LINE217 class={classify_line(c['hw_l217'])}: {c['hw_l217']}")
    print(f"LINE198_FULL tokens={len(c['hw_l198'].split())} adbd={c['hw_l198'].count('adbd')}: {c['hw_l198']}")
    print(f"LINE197_RECHECK tokens={len(c['hw_l197'].split())} stop={c['hw_l197'].count('stop')}")
    print(f"LINE215_RECHECK tokens={len(c['hw_l215'].split())} config={c['hw_l215'].count('sys.usb.config')}")
    print(f"LINE217 class={classify_line(c['hw_l217'])} tokens={len(c['hw_l217'].split())}: {c['hw_l217']}")
    print(f"LINE218 class={classify_line(c['hw_l218'])}: {c['hw_l218']}")
    print(f"LINE199_FULL tokens={len(c['hw_l199'].split())} adbd={c['hw_l199'].count('adbd')}: {c['hw_l199']}")
    print(f"LINE198_RECHECK tokens={len(c['hw_l198'].split())} fastbootd={c['hw_l198'].count('fastbootd')}")
    print(f"LINE216_RECHECK tokens={len(c['hw_l216'].split())} class={classify_line(c['hw_l216'])}")
    print(f"LINE218 class={classify_line(c['hw_l218'])} tokens={len(c['hw_l218'].split())}: {c['hw_l218']}")
    print(f"LINE219 class={classify_line(c['hw_l219'])}: {c['hw_l219']}")
    print(f"LINE200_FULL tokens={len(c['hw_l200'].split())} adbd={c['hw_l200'].count('adbd')}: {c['hw_l200']}")
    print(f"LINE199_RECHECK tokens={len(c['hw_l199'].split())} setprop={c['hw_l199'].count('setprop')}")
    print(f"LINE217_RECHECK tokens={len(c['hw_l217'].split())} ffs={c['hw_l217'].count('sys.usb.ffs.ready')}")
    print(f"LINE219 class={classify_line(c['hw_l219'])} tokens={len(c['hw_l219'].split())}: {c['hw_l219']}")
    print(f"LINE220 class={classify_line(c['hw_l220'])}: {c['hw_l220']}")
    print(f"LINE201_FULL tokens={len(c['hw_l201'].split())} adbd={c['hw_l201'].count('adbd')}: {c['hw_l201']}")
    print(f"LINE200_RECHECK tokens={len(c['hw_l200'].split())} gadget={c['hw_l200'].count('usb_gadget')}")
    print(f"LINE218_RECHECK tokens={len(c['hw_l218'].split())} idProduct={c['hw_l218'].count('idProduct')}")
    print(f"LINE220 class={classify_line(c['hw_l220'])} tokens={len(c['hw_l220'].split())}: {c['hw_l220']}")
    print(f"LINE221 class={classify_line(c['hw_l221'])}: {c['hw_l221']}")
    print(f"LINE202_FULL tokens={len(c['hw_l202'].split())} adbd={c['hw_l202'].count('adbd')} text={c['hw_l202']!r}")
    print(f"LINE201_RECHECK tokens={len(c['hw_l201'].split())} setprop={c['hw_l201'].count('setprop')}")
    print(f"LINE219_RECHECK tokens={len(c['hw_l219'].split())} configuration={c['hw_l219'].count('configuration')}")
    print(f"LINE221 class={classify_line(c['hw_l221'])} tokens={len(c['hw_l221'].split())}: {c['hw_l221']}")
    print(f"LINE222 class={classify_line(c['hw_l222'])}: {c['hw_l222']}")
    print(f"LINE203_FULL tokens={len(c['hw_l203'].split())} adbd={c['hw_l203'].count('adbd')}: {c['hw_l203']}")
    print(f"LINE202_RECHECK tokens={len(c['hw_l202'].split())} text={c['hw_l202']!r}")
    print(f"LINE201_RECHECK tokens={len(c['hw_l201'].split())} setprop={c['hw_l201'].count('setprop')}")
    print(f"LINE222 class={classify_line(c['hw_l222'])} tokens={len(c['hw_l222'].split())}: {c['hw_l222']}")
    print(f"LINE223 class={classify_line(c['hw_l223'])} lines={len(c['hw_lines'])} text={c['hw_l223']!r}")
    print(f"LINE204_FULL tokens={len(c['hw_l204'].split())} adbd={c['hw_l204'].count('adbd')}: {c['hw_l204']}")
    print(f"LINE203_RECHECK tokens={len(c['hw_l203'].split())} sideload={c['hw_l203'].count('sideload')}")
    print(f"LINE202_RECHECK tokens={len(c['hw_l202'].split())} text={c['hw_l202']!r}")
    print(f"LINE223_EOF_RECHECK lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r}")
    print(f"LINE222_RECHECK tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state={c['hw_l222'].count('sys.usb.state')}")
    print(f"LINE205_FULL tokens={len(c['hw_l205'].split())} adbd={c['hw_l205'].count('adbd')}: {c['hw_l205']}")
    print(f"LINE204_RECHECK tokens={len(c['hw_l204'].split())} idProduct={c['hw_l204'].count('idProduct')}")
    print(f"LINE223_EOF_RECHECK lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r}")
    print(f"LINE222_RECHECK tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state={c['hw_l222'].count('sys.usb.state')}")
    print(f"LINE206_FULL tokens={len(c['hw_l206'].split())} adbd={c['hw_l206'].count('adbd')}: {c['hw_l206']}")
    print(f"LINE205_RECHECK tokens={len(c['hw_l205'].split())} configuration={c['hw_l205'].count('configuration')}")
    print(f"LINE223_EOF_RECHECK lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r}")
    print(f"LINE222_RECHECK tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state={c['hw_l222'].count('sys.usb.state')}")
    print(f"LINE207_FULL tokens={len(c['hw_l207'].split())} adbd={c['hw_l207'].count('adbd')}: {c['hw_l207']}")
    print(f"LINE206_RECHECK tokens={len(c['hw_l206'].split())} ffsadb={c['hw_l206'].count('ffs.adb')}")
    print(f"LINE223_EOF_RECHECK lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r}")
    print(f"LINE222_RECHECK tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state={c['hw_l222'].count('sys.usb.state')}")
    print(f"LINE208_FULL tokens={len(c['hw_l208'].split())} adbd={c['hw_l208'].count('adbd')}: {c['hw_l208']}")
    print(f"LINE207_RECHECK tokens={len(c['hw_l207'].split())} controller={c['hw_l207'].count('usb.controller')}")
    print(f"LINE223_EOF_RECHECK lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r}")
    print(f"LINE222_RECHECK tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state={c['hw_l222'].count('sys.usb.state')}")
    print(f"LINE209_FULL tokens={len(c['hw_l209'].split())} adbd={c['hw_l209'].count('adbd')} text={c['hw_l209']!r}")
    print(f"LINE208_RECHECK tokens={len(c['hw_l208'].split())} config={c['hw_l208'].count('sys.usb.config')}")
    print(f"LINE223_EOF_RECHECK lines={len(c['hw_lines'])} index=223 class={classify_line(c['hw_l223'])} tokens={len(c['hw_l223'].split())} text={c['hw_l223']!r}")
    print(f"LINE222_RECHECK tokens={len(c['hw_l222'].split())} class={classify_line(c['hw_l222'])} state={c['hw_l222'].count('sys.usb.state')}")
    print(f"LINE210_FULL tokens={len(c['hw_l210'].split())} adbd={c['hw_l210'].count('adbd')}: {c['hw_l210']}")
    print(f"LINE209_RECHECK tokens={len(c['hw_l209'].split())} class={classify_line(c['hw_l209'])}")
    print(f"RECONCILE whole={c['whole_counts']['comment']} header1-27={c['sec_header']} init31-46={c['sec_init']} prop49-59={c['sec_prop']} fs60-62={c['sec_fs']} sum={c['sec_header']+c['sec_init']+c['sec_prop']+c['sec_fs']} leftover_outside_named_sections={c['sec_leftover']}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW97_RC5=count=5", "LOGFSNEW97_RC5=count=6", 1)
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
