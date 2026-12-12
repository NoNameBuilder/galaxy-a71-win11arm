#!/usr/bin/env python3
"""LOGFSNEW7 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew6.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc suffix census with
splitlines() line counts, extract_services col0 ^service method, scratch-rc
mutator pattern (Random seed, <=12 cases, <=2s/case, bounded, --seed rc1).
Tasks: rc5 table re-derive, hw service blocks (service-line .. line before
next ^(service|on) ) verbatim x4 + option-token presence (CI substring),
console/ueventd block counts only, qcom ^on trigger census (rest normalized
whitespace), samsung-recovery first20 + per-pattern hits. Fuzz Random(0x107).
Scratch tmp/phase-logfsnew7/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew7"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x107
HW_PATH = "system/etc/init/hw/init.rc"
QCOM_PATH = "init.recovery.qcom.rc"
SAM_PATH = "system/etc/init/android.hardware.health-service.samsung-recovery.rc"
OPT_TOKENS = ("disabled", "oneshot", "class", "user", "group", "seclabel", "capabilities")
BLOCK_ORDER = ("adbd", "fastbootd", "charger", "recovery")
SAM_PATTERNS = (("mount", r"mount"), ("mkdir", r"mkdir"), ("service", r"service"),
                ("on_space", r"on "), ("exec", r"exec"), ("start", r"start"))
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew6.py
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
def service_blocks(lines):
    """Block = service-line .. line before next ^(service|on)\\s (or EOF)."""
    starts = []
    for i, l in enumerate(lines):
        m = re.match(r"^service\s+(\S+)", l)
        if m:
            starts.append((i, m.group(1)))
    out = []
    for i, name in starts:
        end = len(lines)
        for j in range(i + 1, len(lines)):
            if re.match(r"^(service|on)\s", lines[j]):
                end = j
                break
        out.append({"name": name, "start": i + 1, "end": end,
                    "lines": [(n, lines[n - 1]) for n in range(i + 1, end + 1)]})
    return out

def option_presence(block):
    """CI substring tokens OPT_TOKENS over block lines, first-hit order.
    Returns {token: [line_numbers]} in order of first appearance."""
    pres = {}
    for n, l in block["lines"]:
        for tok in OPT_TOKENS:
            if re.search(tok, l, re.I):
                pres.setdefault(tok, []).append(n)
    return pres

def extract_on_triggers(lines):
    """Column-0 ^on\\s+(.*)$; trigger = rest-of-line normalized whitespace."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^on\s+(.*)$", l)
        if m:
            out.append({"line": i + 1, "trigger": " ".join(m.group(1).split()), "text": l})
    return out

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    targets = [(HW_PATH, c["rc_texts"][HW_PATH]), (QCOM_PATH, c["rc_texts"][QCOM_PATH])]
    ops = ("delete", "duplicate", "swap")
    plan = [(ops[k % 3], targets[k % 2]) for k in range(12)]
    results, violations = [], 0
    for idx, (op, (tpath, orig)) in enumerate(plan, 1):
        t0 = time.monotonic()
        try:
            lines = list(orig)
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
            mut_path = SCRATCH / "fuzz7-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            if tpath == HW_PATH:
                blks = service_blocks(back)
                bounded = all(1 <= b["start"] <= b["end"] <= len(back) for b in blks) \
                    and all(1 <= n <= len(back) for b in blks for n, _ in b["lines"]) \
                    and len(blks) <= len(back)
                note = "blocks=" + str([(b["name"], b["start"], b["end"]) for b in blks]) + f" bounded={bounded}"
            else:
                trigs = extract_on_triggers(back)
                bounded = all(1 <= t["line"] <= len(back) for t in trigs) and len(trigs) <= len(back)
                note = "triggers=" + str([(t["line"], t["trigger"]) for t in trigs]) + f" bounded={bounded}"
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ7 {idx:02d} {tpath} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as e:
            violations += 1
            print(f"FUZZ7 {idx:02d} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW7_IMG={selected}")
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
    c["hw_lines"] = c["rc_texts"].get(HW_PATH, [])
    c["blocks"] = service_blocks(c["hw_lines"])
    c["blocks_by_name"] = {b["name"]: b for b in c["blocks"]}
    c["opts_by_name"] = {name: option_presence(c["blocks_by_name"][name])
                         for name in BLOCK_ORDER if name in c["blocks_by_name"]}
    c["qcom_lines"] = c["rc_texts"].get(QCOM_PATH, [])
    c["qcom_triggers"] = extract_on_triggers(c["qcom_lines"])
    c["qcom_counter"] = Counter(t["trigger"] for t in c["qcom_triggers"])
    c["qcom_on_property"] = sum(1 for t in c["qcom_triggers"] if t["text"].startswith("on property:"))
    c["sam_lines"] = c["rc_texts"].get(SAM_PATH, [])
    c["sam_pat_counts"], c["sam_pat_hits"] = {}, {}
    for label, pat in SAM_PATTERNS:
        hits = [(i + 1, l) for i, l in enumerate(c["sam_lines"]) if re.search(pat, l, re.I)]
        c["sam_pat_counts"][label] = len(hits)
        c["sam_pat_hits"][label] = hits
    union = {}
    for label, pat in SAM_PATTERNS:
        for n, l in c["sam_pat_hits"][label]:
            union.setdefault(n, (l, []))[1].append(label)
    c["sam_union"] = sorted((n, l, labs) for n, (l, labs) in union.items())
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW7_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW7_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW7_DRIFT=MATCH",
    "LOGFSNEW7_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW7_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW7_RC5=count=5 drift=MATCH method=splitlines table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW7_BLOCKS=method=service-to-next-^service|^on adbd=119-124:6 fastbootd=125-131:7 charger=109-113:5 recovery=114-118:5 console=97-105:9 ueventd=92-96:5",
    "LOGFSNEW7_BLOCK_OPTS=method=CI-substr-first-hit-order adbd:seclabel,disabled,user fastbootd:disabled,group,seclabel,user charger:seclabel,user recovery:seclabel,user oneshot/class/capabilities=absent-in-4",
    "LOGFSNEW7_QCOM_TRIG=count=3 distinct=3 on_property=1 method=^on-col0-rest-normalized-ws top=init:1,property:ro.boot.usbcontroller=*:1,fs:1 lines=28,49,60",
    "LOGFSNEW7_SAMSUNG=total_lines=7 first20_actual=7 method=CI-patterns mount:0,mkdir:0,service:1,on_space:0,exec:0,start:0 union=1@1",
    "LOGFSNEW7_FUZZ=cases=12 handled=12 violations=0 seed=263 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW7_VERDICT blocks=EVIDENCED-STATIC qcom_triggers=3 samsung_service=1 executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    def rng(name):
        b = c["blocks_by_name"].get(name)
        return f"{name}={b['start']}-{b['end']}:{b['end']-b['start']+1}" if b else f"{name}=MISSING"
    opts = " ".join(f"{name}:{','.join(c['opts_by_name'].get(name, {}).keys())}" for name in BLOCK_ORDER)
    top = ",".join(f"{t}:{n}" for t, n in c["qcom_counter"].most_common(10))
    sam_counts = ",".join(f"{label}:{c['sam_pat_counts'].get(label, 0)}" for label, _ in SAM_PATTERNS)
    union_s = ",".join(str(n) for n, _, _ in c["sam_union"])
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW7_IMG_SIZE={c['size']}",
        f"LOGFSNEW7_IMG_SHA256={c['sha']}",
        f"LOGFSNEW7_DRIFT={drift}",
        f"LOGFSNEW7_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW7_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW7_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_table'])==5 and c['rc_table'][2]==(HW_PATH,7316,222) else 'DRIFT'} method=splitlines table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        "LOGFSNEW7_BLOCKS=method=service-to-next-^service|^on " + " ".join(rng(n) for n in BLOCK_ORDER + ("console", "ueventd")),
        f"LOGFSNEW7_BLOCK_OPTS=method=CI-substr-first-hit-order {opts} oneshot/class/capabilities=absent-in-4",
        f"LOGFSNEW7_QCOM_TRIG=count={len(c['qcom_triggers'])} distinct={len(c['qcom_counter'])} on_property={c['qcom_on_property']} method=^on-col0-rest-normalized-ws top={top} lines={','.join(str(t['line']) for t in c['qcom_triggers'])}",
        f"LOGFSNEW7_SAMSUNG=total_lines={len(c['sam_lines'])} first20_actual={min(20, len(c['sam_lines']))} method=CI-patterns {sam_counts} union={len(c['sam_union'])}@{union_s}",
        f"LOGFSNEW7_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW7_VERDICT blocks=EVIDENCED-STATIC qcom_triggers=3 samsung_service=1 executed=NO",
    ]
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c):
    chk(c["size"] == EXP_SIZE and c["sha"] == EXP_SHA, "img MATCH")
    chk((c["ks"], c["rs"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 4096, 2, 1660), "header fields")
    chk(c["gzip_eof"] and c["decomp_len"] == 35787264 and c["cpio_incl"] == 650 and c["cpio_files"] == 649, "gzip+cpio")
    exp_table = [("init.recovery.qcom.rc", 3319, 62),
                 (SAM_PATH, 243, 7), (HW_PATH, 7316, 222),
                 ("system/etc/init/servicemanager.recovery.rc", 187, 6),
                 ("system/etc/ueventd.rc", 3557, 97)]
    chk(c["rc_table"] == exp_table, f"rc5 table re-derive path:bytes:splitlines-lines drift=MATCH {c['rc_table']}")
    exp_ranges = {"adbd": (119, 124), "fastbootd": (125, 131), "charger": (109, 113),
                  "recovery": (114, 118), "console": (97, 105), "ueventd": (92, 96)}
    chk({n: (c["blocks_by_name"][n]["start"], c["blocks_by_name"][n]["end"]) for n in exp_ranges} == exp_ranges
        and all(len(c["blocks_by_name"][n]["lines"]) <= 15 for n in BLOCK_ORDER),
        f"hw block ranges method=service..before-next-^service|^on {exp_ranges}")
    exp_opts = {"adbd": {"seclabel": [119, 122], "disabled": [120], "user": [123]},
                "fastbootd": {"disabled": [126], "group": [127], "seclabel": [128], "user": [129]},
                "charger": {"seclabel": [111], "user": [112]},
                "recovery": {"seclabel": [116], "user": [117]}}
    chk(c["opts_by_name"] == exp_opts, f"option-token presence CI-substr {exp_opts}")
    exp_trig = [(28, "init"), (49, "property:ro.boot.usbcontroller=*"), (60, "fs")]
    chk([(t["line"], t["trigger"]) for t in c["qcom_triggers"]] == exp_trig
        and len(c["qcom_counter"]) == 3 and c["qcom_on_property"] == 1,
        f"qcom ^on triggers count3 distinct3 on_property1 {exp_trig}")
    exp_sam = ["service vendor.health-samsung /system/bin/hw/android.hardware.health-service.samsung-recovery",
               "    class hal", "    seclabel u:r:hal_health_default:s0", "    user system",
               "    group system", "    capabilities WAKE_ALARM BLOCK_SUSPEND", "    file /dev/kmsg w"]
    chk(c["sam_lines"] == exp_sam and c["sam_pat_counts"] == {"mount": 0, "mkdir": 0, "service": 1, "on_space": 0, "exec": 0, "start": 0}
        and [(n, l) for n, l, _ in c["sam_union"]] == [(1, exp_sam[0])],
        "samsung 7 lines verbatim + per-pattern mount/mkdir/service/on /exec/start counts + union@1")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz7 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    bbl = {b["name"]: (b["start"], b["end"]) for b in service_blocks(c["hw_lines"])}
    chk(all(bbl.get(n) == exp_ranges[n] for n in BLOCK_ORDER)
        and len(extract_on_triggers(c["qcom_lines"])) == 3,
        "fuzz baseline block ranges (4) + qcom trigger count=3 reproduce")
    print("RC5_TABLE path:bytes:lines(splitlines) method=payload.decode(errors=ignore).splitlines():")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} bytes={s} lines={n}")
    for name in BLOCK_ORDER:
        b = c["blocks_by_name"][name]
        print(f"HW_BLOCK {name} lines={b['start']}-{b['end']} count={b['end']-b['start']+1} verbatim:")
        for n, l in b["lines"]:
            print(f" hw:{n}: {l}")
    print("OPTION_TOKEN_TABLE method=CI-substring tokens disabled|oneshot|class|user|group|seclabel|capabilities per block, first-hit order:")
    for name in BLOCK_ORDER:
        pres = c["opts_by_name"][name]
        print(f" {name}: " + ", ".join(f"{tok}@{','.join(map(str, lns))}" for tok, lns in pres.items()))
    for name in ("console", "ueventd"):
        b = c["blocks_by_name"][name]
        print(f" hw block {name}: lines={b['start']}-{b['end']} count={b['end']-b['start']+1} (count only)")
    print("QCOM_TRIGGERS verbatim method=^on\\s+(.*)$ col0, trigger=rest normalized whitespace:")
    for t in c["qcom_triggers"]:
        print(f" {QCOM_PATH}:{t['line']} trigger={t['trigger']!r}: {t['text']}")
    print(f"QCOM_TRIGGER_COUNTS distinct={len(c['qcom_counter'])} top10={c['qcom_counter'].most_common(10)} on_property_subcount={c['qcom_on_property']}")
    print("SAMSUNG_FIRST20 verbatim (actual 7 lines):")
    for i, l in enumerate(c["sam_lines"][:20], 1):
        print(f" {SAM_PATH}:{i}: {l}")
    print("SAMSUNG_PATTERN_TABLE method=CI regex search per pattern:")
    for label, pat in SAM_PATTERNS:
        hits = c["sam_pat_hits"][label]
        if not hits:
            print(f" pattern {label} ({pat!r}): x0")
        for n, l in hits[:10]:
            print(f" pattern {label} ({pat!r}): {SAM_PATH}:{n}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW7_RC5=count=5", "LOGFSNEW7_RC5=count=6", 1)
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
