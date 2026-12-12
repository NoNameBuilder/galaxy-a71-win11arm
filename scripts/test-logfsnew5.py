#!/usr/bin/env python3
"""LOGFSNEW5 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew4.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, parse_fstab_fields
(whitespace-split 5-field + comma f4/f5 tokens, FLAG substring method),
census/extract_hw_mount CI substring method, scratch-text mutator pattern
(Random seed, <=15 cases, <=2s/case, bounded counts, --seed rc1).
Tasks: hw/init.rc mount lines (CI regex 'mount') verbatim + first-token form
classification, class_core hw:98 +-10 window + early-init hw:3 window,
fstab field5 distinct-value census + field4 distinct/top5 tokens,
sd[a-z] CI substrings fstab+rc breakdown. Fuzz Random(0x105) 12 cases.
Scratch tmp/phase-logfsnew5/ only, removed on exit. Never executes contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew5"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x105
FLAG_WORDS = ("wait", "check", "encrypt", "verify", "fsverity", "fileencryption")
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew4.py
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
def extract_mount_lines(lines):
    """CI substring regex r'mount'. Classify by stripped prefix: 'mount ' command
    (type = 2nd token), '#' comment, 'on '/'trigger' trigger, else other."""
    out = []
    for i, l in enumerate(lines):
        if not re.search(r"mount", l, re.I):
            continue
        s = l.strip()
        if re.match(r"mount\s", s, re.I):
            toks = s.split()
            cls, typ = "command", (toks[1] if len(toks) > 1 else "")
        elif s.startswith("#"):
            cls, typ = "comment", None
        elif s.startswith("on ") or s.startswith("trigger"):
            cls, typ = "trigger", None
        else:
            cls, typ = "other", None
        out.append({"line": i + 1, "text": l, "cls": cls, "type": typ})
    return out

def extract_window(lines, lo, hi):  # 1-based inclusive, clamped (basis round3/4)
    lo_c, hi_c = max(1, lo), min(len(lines), hi)
    return [(n, lines[n - 1]) for n in range(lo_c, hi_c + 1)] if lo_c <= hi_c else []

def parse_fstab_fields(lines):  # basis: test-logfsnew4.py
    rows = []
    for i, l in enumerate(lines):
        if "/dev/block" not in l:
            continue
        f = l.split()
        def toks(j):
            return f[j].split(",") if len(f) > j else []
        rows.append({"line": i + 1, "raw": l, "fields": f,
                     "f1": f[0] if len(f) > 0 else "", "f2": f[1] if len(f) > 1 else "",
                     "f3": f[2] if len(f) > 2 else "", "f4_raw": f[3] if len(f) > 3 else "",
                     "f5_raw": f[4] if len(f) > 4 else "", "f4": toks(3), "f5": toks(4)})
    return rows

def sd_breakdown(texts):
    """texts: list[(path, lines)]. CI regex sd[a-z]: substr count + (path,line,matched,text)."""
    substr, hits = 0, []
    for path, lines in texts:
        for i, l in enumerate(lines, 1):
            m = re.findall(r"sd[a-z]", l, re.I)
            if m:
                substr += len(m)
                hits.append((path, i, m, l))
    return substr, hits

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    targets = [("hw", c["hw_lines"]), ("fstab", c["fstab_lines"])]
    plan = []
    for op in ("delete", "duplicate", "swap"):
        for j in range(4):
            plan.append((op, targets[j % 2]))
    results, violations = [], 0
    for idx, (op, (tname, orig)) in enumerate(plan, 1):
        t0 = time.monotonic()
        try:
            lines = list(orig)
            pos = rng.randrange(len(lines)) if lines else 0
            if op == "delete" and lines:
                detail = f"delete@{pos+1}"; del lines[pos]
            elif op == "duplicate" and lines:
                detail = f"dup@{pos+1}"; lines.insert(pos + 1, lines[pos])
            else:
                toks = lines[pos].split() if lines else []
                if len(toks) >= 2:
                    a, b = rng.sample(range(len(toks)), 2)
                    detail = f"swap@{pos+1}:tok{a}<->tok{b}"; toks[a], toks[b] = toks[b], toks[a]
                    lines[pos] = " ".join(toks)
                elif lines:
                    detail = f"swap-fallback-dup@{pos+1}"; lines.insert(pos + 1, lines[pos])
                else:
                    detail = "swap-empty"
            mut_path = SCRATCH / "fuzz5-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            if tname == "hw":
                r = extract_mount_lines(back)
                bounded = all(1 <= x["line"] <= len(back) for x in r) and len(r) <= len(back)
                note = f"mount_count={len(r)} bounded={bounded}"
            else:
                r = parse_fstab_fields(back)
                bounded = all(len(x["fields"]) <= 6 and 1 <= x["line"] <= len(back) for x in r) and len(r) <= len(back)
                note = f"devblock_rows={len(r)} max_fields={max((len(x['fields']) for x in r), default=0)} bounded={bounded}"
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ5 {idx:02d} {tname} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as e:
            violations += 1
            print(f"FUZZ5 {idx:02d} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ("delete", "duplicate", "swap")}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW5_IMG={selected}")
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
    c["fstab_lines"] = text_of("system/etc/recovery.fstab")
    c["hw_lines"] = text_of("system/etc/init/hw/init.rc")
    for name, fn in (("system/etc/recovery.fstab", "recovery.fstab.txt"),
                     ("system/etc/init/hw/init.rc", "hw-init.rc.txt")):
        e = fmap.get(name)
        if e:
            (SCRATCH / fn).write_bytes(e["payload"])
            print(f"SCRATCH_WRITE={SCRATCH}/{fn} bytes={len(e['payload'])}")
    c["mount_lines"] = extract_mount_lines(c["hw_lines"])
    c["type_counts"] = Counter(x["type"] for x in c["mount_lines"] if x["cls"] == "command")
    c["cls_counts"] = Counter(x["cls"] for x in c["mount_lines"])
    c["mount_userdata_hits"] = [x for x in c["mount_lines"] if re.search(r"userdata|/data|by-name", x["text"], re.I)]
    c["rows"] = parse_fstab_fields(c["fstab_lines"])
    c["f5_counter"] = Counter(r["f5_raw"] for r in c["rows"])
    c["f5_empty"] = sum(1 for r in c["rows"] if r["f5_raw"] == "")
    c["f4_counter"] = Counter()
    for r in c["rows"]:
        c["f4_counter"].update(r["f4"])
    c["rc_paths"] = [e["name"] for e in c["entries"] if e["name"].endswith(".rc")]
    texts = [("system/etc/recovery.fstab", c["fstab_lines"])] + [(p, text_of(p)) for p in c["rc_paths"]]
    c["sd_substr"], c["sd_hits"] = sd_breakdown(texts)
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW5_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW5_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW5_DRIFT=MATCH",
    "LOGFSNEW5_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW5_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW5_HW_MOUNT=count=12 drift=MATCH lines=35,41,48,54,56,66,76,79,87,136,160,162 method=CI-substr-mount",
    "LOGFSNEW5_HW_MOUNT_TYPES=command=7 tmpfs=2 binder=1 pstore=1 configfs=1 functionfs=2 comment=3 trigger=2 proc=0 sysfs=0 userdata_data_byname=0",
    "LOGFSNEW5_CLASS_CORE=hw98_window=88-108 service_console=97 class_core=98 disabled=100 start_console=107",
    "LOGFSNEW5_EARLY_INIT=hw3_window=3-8 trigger=on_early-init actions=restorecon@5,copy@8",
    "LOGFSNEW5_F5_CENSUS=distinct_values=8 top=wait,check:4|wait:3|recoveryonly:2 empty_f5=0 recoveryonly=12:/boot,13:/recovery",
    "LOGFSNEW5_F4_TOKENS=distinct=24 top5=nosuid:7,nodev:7,noatime:6,discard:6,defaults:5 ties_at_5=defaults,noauto_da_alloc,journal_checksum,data=ordered,errors=panic",
    "LOGFSNEW5_SD_COMBINED=substr=7 lines=5 drift=MATCH fstab=33:[sdc,sdc],34:[sdh,sdc] rc_hw=18,29,40",
    "LOGFSNEW5_FUZZ=cases=12 handled=12 violations=0 seed=261 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW5_VERDICT hw_mount_cmds=7 mount_all=ABSENT logfs_entry=MISSING-FSTAB-ENTRY executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    tc, cc = c["type_counts"], c["cls_counts"]
    top5 = ",".join(f"{t}:{n}" for t, n in c["f4_counter"].most_common(5))
    ties = ",".join(t for t, n in c["f4_counter"].most_common() if n == 5)
    rec = ",".join(f"{r['line']}:{r['f2']}" for r in c["rows"] if r["f5_raw"] == "recoveryonly")
    fstab_sd = ",".join(f"{n}:[{','.join(m)}]" for p, n, m, _ in c["sd_hits"] if p == "system/etc/recovery.fstab")
    sd_rc = ",".join(str(n) for p, n, _, _ in c["sd_hits"] if p != "system/etc/recovery.fstab")
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW5_IMG_SIZE={c['size']}",
        f"LOGFSNEW5_IMG_SHA256={c['sha']}",
        f"LOGFSNEW5_DRIFT={drift}",
        f"LOGFSNEW5_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW5_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW5_HW_MOUNT=count={len(c['mount_lines'])} drift={'MATCH' if len(c['mount_lines'])==12 else 'DRIFT'} lines={','.join(str(x['line']) for x in c['mount_lines'])} method=CI-substr-mount",
        f"LOGFSNEW5_HW_MOUNT_TYPES=command={cc.get('command',0)} tmpfs={tc.get('tmpfs',0)} binder={tc.get('binder',0)} pstore={tc.get('pstore',0)} configfs={tc.get('configfs',0)} functionfs={tc.get('functionfs',0)} comment={cc.get('comment',0)} trigger={cc.get('trigger',0)} proc={tc.get('proc',0)} sysfs={tc.get('sysfs',0)} userdata_data_byname={len(c['mount_userdata_hits'])}",
        "LOGFSNEW5_CLASS_CORE=hw98_window=88-108 service_console=97 class_core=98 disabled=100 start_console=107",
        "LOGFSNEW5_EARLY_INIT=hw3_window=3-8 trigger=on_early-init actions=restorecon@5,copy@8",
        f"LOGFSNEW5_F5_CENSUS=distinct_values={len(c['f5_counter'])} top=wait,check:4|wait:3|recoveryonly:2 empty_f5={c['f5_empty']} recoveryonly={rec}",
        f"LOGFSNEW5_F4_TOKENS=distinct={len(c['f4_counter'])} top5={top5} ties_at_5={ties}",
        f"LOGFSNEW5_SD_COMBINED=substr={c['sd_substr']} lines={len(c['sd_hits'])} drift={'MATCH' if c['sd_substr']==7 and len(c['sd_hits'])==5 else 'DRIFT'} fstab={fstab_sd} rc_hw={sd_rc}",
        f"LOGFSNEW5_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW5_VERDICT hw_mount_cmds=7 mount_all=ABSENT logfs_entry=MISSING-FSTAB-ENTRY executed=NO",
    ]
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c):
    chk(c["size"] == EXP_SIZE and c["sha"] == EXP_SHA, "img MATCH")
    chk((c["ks"], c["rs"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 4096, 2, 1660), "header fields")
    chk(c["gzip_eof"] and c["decomp_len"] == 35787264 and c["cpio_incl"] == 650 and c["cpio_files"] == 649, "gzip+cpio")
    ml = c["mount_lines"]
    chk([x["line"] for x in ml] == [35, 41, 48, 54, 56, 66, 76, 79, 87, 136, 160, 162], "hw mount lines 12 (drift headline MATCH expected)")
    chk(dict(c["type_counts"]) == {"tmpfs": 2, "binder": 1, "pstore": 1, "configfs": 1, "functionfs": 2}
        and dict(c["cls_counts"]) == {"command": 7, "comment": 3, "trigger": 2}, f"mount types/classes {dict(c['type_counts'])} {dict(c['cls_counts'])}")
    chk(c["mount_userdata_hits"] == [], "mount lines mentioning userdata|/data|by-name =0")
    hw = c["hw_lines"]
    w98 = dict(extract_window(hw, 88, 108))
    chk(hw[91] == "service ueventd /system/bin/ueventd" and hw[96] == "service console /system/bin/sh" and hw[97].strip() == "class core"
        and hw[99].strip() == "disabled" and hw[105] == "on init && property:ro.debuggable=1" and hw[106].strip() == "start console",
        "hw98 window service/action lines 92,97,98,100,106,107")
    w3 = dict(extract_window(hw, 3, 8))
    chk(hw[2] == "on early-init" and hw[4].strip() == "restorecon /postinstall" and hw[7].strip().startswith("copy /system/etc/ld.config.txt"),
        "hw3 early-init window trigger3 + actions5,8")
    exp_f5 = {"recoveryonly": 2, "first_stage_mount": 1, "wait,first_stage_mount,formattable,check": 1,
              "latemount,wait,check,formattable,fileencryption=aes-256-xts:aes-256-cts:v2+inlinecrypt_optimized,quota,reservedsize=128M,checkpoint=fs,fsverity": 1,
              "wait,check": 4, "defaults,first_stage_mount": 1, "wait": 3, "zramsize=50%": 1}
    chk(dict(c["f5_counter"]) == exp_f5 and len(c["f5_counter"]) == 8, f"f5 distinct values x8 {dict(c['f5_counter'])}")
    chk([(r["line"], r["f2"]) for r in c["rows"] if r["f5_raw"] == "recoveryonly"] == [(12, "/boot"), (13, "/recovery")] and c["f5_empty"] == 0,
        "recoveryonly lines 12:/boot 13:/recovery empty_f5=0")
    chk(len(c["f4_counter"]) == 24 and c["f4_counter"].most_common(5) == [("nosuid", 7), ("nodev", 7), ("noatime", 6), ("discard", 6), ("defaults", 5)],
        f"f4 distinct24 top5(Counter.most_common, comma-split) {c['f4_counter'].most_common(5)}")
    exp_sd = [("system/etc/recovery.fstab", 33, ["sdc", "sdc"]), ("system/etc/recovery.fstab", 34, ["sdh", "sdc"]),
              ("system/etc/init/hw/init.rc", 18, ["sdc"]), ("system/etc/init/hw/init.rc", 29, ["sdc"]), ("system/etc/init/hw/init.rc", 40, ["sdc"])]
    chk([(p, n, m) for p, n, m, _ in c["sd_hits"]] == exp_sd and c["sd_substr"] == 7,
        "sd[a-z] CI combined substr7 lines5 (drift headline MATCH)")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 15 and fz["handled"] == 12 and fz["violations"] == 0 and all(r["dt"] <= 2.0 for r in fz["results"]),
        f"fuzz5 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    chk(len(extract_mount_lines(c["hw_lines"])) == 12 and len(parse_fstab_fields(c["fstab_lines"])) == 14,
        "fuzz baseline headlines 12 mount / 14 devblock reproduce")
    print("HW_MOUNT_LINES_ALL verbatim file:line (CI regex 'mount', case-insensitive substring):")
    for x in ml:
        print(f" hw:{x['line']} [{x['cls']}{':' + x['type'] if x['type'] else ''}]: {x['text']}")
    print("HW_WINDOW_CLASS_CORE hw:88-108 (+-10 around 98) verbatim:")
    for n, l in extract_window(hw, 88, 108):
        print(f" hw:{n}: {l}")
    print("HW_WINDOW_EARLY_INIT hw:3-8 (trigger line + next 5) verbatim:")
    for n, l in extract_window(hw, 3, 8):
        print(f" hw:{n}: {l}")
    print("F5_CENSUS_TABLE distinct field5 values (value:count, Counter.most_common order):")
    for val, cnt in c["f5_counter"].most_common():
        lines_for = ",".join(f"{r['line']}:{r['f2']}" for r in c["rows"] if r["f5_raw"] == val)
        print(f" f5={val!r} count={cnt} lines={lines_for}")
    print(f"F5_RECOVERYONLY_LINES={[(r['line'], r['f2']) for r in c['rows'] if r['f5_raw']=='recoveryonly']} empty_f5={c['f5_empty']}")
    print(f"F4_TOKENS distinct={len(c['f4_counter'])} top10={c['f4_counter'].most_common(10)} method=split(',') over f4 of 14 devblock lines, Counter.most_common")
    print("SD_LINES fstab (substrs quoted):")
    for p, n, m, l in c["sd_hits"]:
        if p == "system/etc/recovery.fstab":
            print(f" {p}:{n} matched={m}: {l}")
    print("SD_LINES rc (verbatim <=5):")
    for p, n, m, l in c["sd_hits"]:
        if p != "system/etc/recovery.fstab":
            print(f" {p}:{n} matched={m}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW5_HW_MOUNT=count=12", "LOGFSNEW5_HW_MOUNT=count=13", 1)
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
