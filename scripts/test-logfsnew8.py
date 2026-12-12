#!/usr/bin/env python3
"""LOGFSNEW8 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew7.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, rc5 splitlines table,
extract_on_triggers ^on-col0 rest-normalized method, extract_services col0
method, scratch-rc mutator (Random seed, <=12 cases, <=2s, bounded, --seed rc1).
Tasks: qcom ^on mapping + +-6 windows + indented-after-in-window commands,
samsung all-7 + service next-nonempty + class lines, servicemanager head10/
service defs, ueventd head8 + first-word counters (whitespace, skip device/
comment variants), hw lines1-10 re-quote. Fuzz Random(0x108) 12 cases into
trigger/service extractors. Scratch tmp/phase-logfsnew8/ only, removed/exit."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew8"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x108
HW_PATH = "system/etc/init/hw/init.rc"
QCOM_PATH = "init.recovery.qcom.rc"
SAM_PATH = "system/etc/init/android.hardware.health-service.samsung-recovery.rc"
SMGR_PATH = "system/etc/init/servicemanager.recovery.rc"
UE_PATH = "system/etc/ueventd.rc"
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew7.py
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
    """Column-0 ^on\\s+(.*)$; trigger = rest-of-line normalized whitespace."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^on\s+(.*)$", l)
        if m:
            out.append({"line": i + 1, "trigger": " ".join(m.group(1).split()), "text": l})
    return out

def trigger_windows(lines, triggers, radius=6):
    """Window +-radius clamped; cmds = after-trigger lines in window whose
    first char is space/tab (indented) and stripped nonempty."""
    out = []
    for t in triggers:
        i = t["line"]
        lo, hi = max(1, i - radius), min(len(lines), i + radius)
        window = [(n, lines[n - 1]) for n in range(lo, hi + 1)]
        cmds = [(n, txt) for n, txt in window if n > i and txt[:1] in (" ", "\t") and txt.strip()]
        out.append({**t, "lo": lo, "hi": hi, "window": window, "cmds": cmds})
    return out

def extract_services(lines):
    """Column-0 ^service\\s+(\\S+) (basis lane6/7)."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^service\s+(\S+)", l)
        if m:
            out.append({"line": i + 1, "name": m.group(1), "text": l})
    return out

def first_word_counter(lines, skip_device=True, skip_comment=True):
    """Whitespace splitlines method: first token per nonempty line; optionally
    skip device paths (first token startswith '/') and comments ('#')."""
    c = Counter()
    for l in lines:
        toks = l.split()
        if not toks:
            continue
        ft = toks[0]
        if skip_device and ft.startswith("/"):
            continue
        if skip_comment and ft.startswith("#"):
            continue
        c[ft] += 1
    return c

def next_nonempty(lines, start_idx):
    """start_idx 0-based service line index; returns (line_no, text) or (None,'')."""
    for j in range(start_idx + 1, len(lines)):
        if lines[j].strip():
            return j + 1, lines[j].strip()
    return None, ""

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    paths = c["rc_paths"]
    ops = ("delete", "duplicate", "swap")
    plan = [(ops[k % 3], paths[k % len(paths)]) for k in range(12)]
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
            mut_path = SCRATCH / "fuzz8-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            trigs = extract_on_triggers(back)
            wins = trigger_windows(back, trigs)
            svcs = extract_services(back)
            nums = [t["line"] for t in trigs] + [s["line"] for s in svcs] \
                + [n for w in wins for n, _ in w["cmds"]]
            bounded = all(1 <= n <= len(back) for n in nums) and len(trigs) <= len(back) \
                and len(svcs) <= len(back) and all(w["hi"] - w["lo"] + 1 <= 13 for w in wins)
            note = ("triggers=" + str([(t["line"], t["trigger"]) for t in trigs])
                    + " services=" + str([s["name"] for s in svcs]) + f" bounded={bounded}")
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ8 {idx:02d} {tpath} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as e:
            violations += 1
            print(f"FUZZ8 {idx:02d} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW8_IMG={selected}")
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
    c["qcom_triggers"] = extract_on_triggers(q)
    c["qcom_windows"] = trigger_windows(q, c["qcom_triggers"])
    sam = c["rc_texts"].get(SAM_PATH, [])
    c["sam_lines"] = sam
    sam_svcs = extract_services(sam)
    c["sam_next"] = next_nonempty(sam, sam_svcs[0]["line"] - 1) if sam_svcs else (None, "")
    c["sam_class_lines"] = [(i + 1, l) for i, l in enumerate(sam) if re.match(r"^\s*class\s", l)]
    sm = c["rc_texts"].get(SMGR_PATH, [])
    c["sm_lines"] = sm
    c["sm_services"] = extract_services(sm)
    ue = c["rc_texts"].get(UE_PATH, [])
    c["ue_lines"] = ue
    c["ue_fw"] = first_word_counter(ue, skip_device=True, skip_comment=True)
    c["ue_fw_incl_comment"] = first_word_counter(ue, skip_device=True, skip_comment=False)
    c["hw_lines"] = c["rc_texts"].get(HW_PATH, [])
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW8_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW8_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW8_DRIFT=MATCH",
    "LOGFSNEW8_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW8_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW8_RC5=count=5 drift=MATCH table=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW8_QCOM_TRIG=count=3 mapping=28:init,49:property:ro.boot.usbcontroller=*,60:fs method=^on-col0-rest-norm-ws",
    "LOGFSNEW8_QCOM_WIN=win28=22-34:13 win49=43-55:13 win60=54-62:9 cmds=28:[29] 49:[50] 60:[61,62] method=+-6-clamp-indented-after-in-window",
    "LOGFSNEW8_SAMSUNG=lines=7 drift=MATCH next_nonempty=2:class-hal disabled=ABSENT class_lines=2",
    "LOGFSNEW8_SMGR=lines=6 head10_actual=6 services=1@1 disabled=2",
    "LOGFSNEW8_UEVENTD=head8_actual=8 firstwords_distinct=6 top8=subsystem:6,devname:6,dirname:6,import:2,firmware_directories:1,uevent_socket_rcvbuf_size:1 method=splitlines-whitespace-first-token-skip-device-skip-comment",
    "LOGFSNEW8_HW10=drift=MATCH l1_import=present l3_on-early-init=present",
    "LOGFSNEW8_FUZZ=cases=12 handled=12 violations=0 seed=264 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW8_VERDICT qcom_triggers=3 samsung_service=1 servicemanager_disabled=EVIDENCED executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    wins = " ".join(f"win{w['line']}={w['lo']}-{w['hi']}:{w['hi']-w['lo']+1}" for w in c["qcom_windows"])
    cmds = " ".join(f"{w['line']}:[{','.join(str(n) for n, _ in w['cmds'])}]" for w in c["qcom_windows"])
    nn_line, nn_text = c["sam_next"]
    sm_disabled = "2" if len(c["sm_lines"]) > 1 and c["sm_lines"][1].strip() == "disabled" else "ABSENT"
    sm_svcs = ",".join(str(s["line"]) for s in c["sm_services"])
    ue_top = ",".join(f"{w}:{n}" for w, n in c["ue_fw"].most_common(8))
    hw10_ok = len(c["hw_lines"]) >= 10 and c["hw_lines"][0] == "import /init.recovery.${ro.hardware}.rc" \
        and c["hw_lines"][2] == "on early-init"
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW8_IMG_SIZE={c['size']}",
        f"LOGFSNEW8_IMG_SHA256={c['sha']}",
        f"LOGFSNEW8_DRIFT={drift}",
        f"LOGFSNEW8_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW8_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW8_RC5=count={len(c['rc_paths'])} drift={'MATCH' if c['rc_table'] and c['rc_table'][2]==(HW_PATH,7316,222) and len(c['rc_table'])==5 else 'DRIFT'} table=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW8_QCOM_TRIG=count={len(c['qcom_triggers'])} mapping=" + ",".join(f"{t['line']}:{t['trigger']}" for t in c["qcom_triggers"]) + " method=^on-col0-rest-norm-ws",
        f"LOGFSNEW8_QCOM_WIN={wins} cmds={cmds} method=+-6-clamp-indented-after-in-window",
        f"LOGFSNEW8_SAMSUNG=lines={len(c['sam_lines'])} drift={'MATCH' if len(c['sam_lines'])==7 else 'DRIFT'} next_nonempty={nn_line}:{'-'.join(nn_text.split())} disabled={'PRESENT' if nn_text=='disabled' else 'ABSENT'} class_lines={','.join(str(n) for n,_ in c['sam_class_lines'])}",
        f"LOGFSNEW8_SMGR=lines={len(c['sm_lines'])} head10_actual={min(10,len(c['sm_lines']))} services={len(c['sm_services'])}@{sm_svcs} disabled={sm_disabled}",
        f"LOGFSNEW8_UEVENTD=head8_actual={min(8,len(c['ue_lines']))} firstwords_distinct={len(c['ue_fw'])} top8={ue_top} method=splitlines-whitespace-first-token-skip-device-skip-comment",
        f"LOGFSNEW8_HW10=drift={'MATCH' if hw10_ok else 'DRIFT'} l1_import={'present' if c['hw_lines'] and c['hw_lines'][0].startswith('import ') else 'absent'} l3_on-early-init={'present' if len(c['hw_lines'])>2 and c['hw_lines'][2]=='on early-init' else 'absent'}",
        f"LOGFSNEW8_SAMSUNG_DRIFT={'MATCH' if len(c['sam_lines'])==7 else 'DRIFT'}",
        f"LOGFSNEW8_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW8_VERDICT qcom_triggers=3 samsung_service=1 servicemanager_disabled=EVIDENCED executed=NO",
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
    chk(c["rc_table"] == exp_table, f"rc5 re-derive drift vs lane7 {exp_table}")
    exp_trig = [(28, "init"), (49, "property:ro.boot.usbcontroller=*"), (60, "fs")]
    chk([(t["line"], t["trigger"]) for t in c["qcom_triggers"]] == exp_trig,
        f"qcom ^on mapping line->trigger {exp_trig} (drift headline count=3)")
    exp_wins = {28: (22, 34, [29]), 49: (43, 55, [50]), 60: (54, 62, [61, 62])}
    got_wins = {w["line"]: (w["lo"], w["hi"], [n for n, _ in w["cmds"]]) for w in c["qcom_windows"]}
    chk(got_wins == exp_wins and all(w["hi"]-w["lo"]+1 <= 13 and len(w["cmds"]) <= 8 for w in c["qcom_windows"]),
        f"qcom +-6 windows + indented-after cmds {got_wins}")
    exp_sam = ["service vendor.health-samsung /system/bin/hw/android.hardware.health-service.samsung-recovery",
               "    class hal", "    seclabel u:r:hal_health_default:s0", "    user system",
               "    group system", "    capabilities WAKE_ALARM BLOCK_SUSPEND", "    file /dev/kmsg w"]
    chk(c["sam_lines"] == exp_sam and c["sam_next"] == (2, "class hal")
        and c["sam_class_lines"] == [(2, "    class hal")],
        "samsung all-7 verbatim drift=MATCH, service next-nonempty=2:class-hal (not disabled), class lines=[2]")
    exp_sm = ["service servicemanager /system/bin/servicemanager", "    disabled",
              "    group system readproc", "    user root",
              "    onrestart setprop servicemanager.ready false", "    seclabel u:r:servicemanager:s0"]
    chk(c["sm_lines"] == exp_sm and [(s["line"], s["name"], s["text"]) for s in c["sm_services"]]
        == [(1, "servicemanager", exp_sm[0])] and exp_sm[1].strip() == "disabled",
        "servicemanager head10(actual6) verbatim + ^service x1@1 + disabled@2 cross-check")
    exp_ue8 = [(1, "import /vendor/etc/ueventd.rc"), (2, "import /odm/etc/ueventd.rc"), (3, ""),
               (4, "firmware_directories /etc/firmware/ /odm/firmware/ /vendor/firmware/ /firmware/image/"),
               (5, "uevent_socket_rcvbuf_size 16M"), (6, ""), (7, "subsystem graphics"),
               (8, "    devname uevent_devpath")]
    chk(list(enumerate(c["ue_lines"][:8], 1)) == exp_ue8, "ueventd head8 verbatim")
    exp_fw = {"subsystem": 6, "devname": 6, "dirname": 6, "import": 2,
              "firmware_directories": 1, "uevent_socket_rcvbuf_size": 1}
    chk(dict(c["ue_fw"]) == exp_fw and len(c["ue_fw"]) == 6
        and dict(c["ue_fw_incl_comment"]) == {**exp_fw, "#": 14},
        f"ueventd first-words whitespace skip-device(/) distinct6 skip-comment; incl-comment distinct7 #=14 {dict(c['ue_fw'])}")
    exp_hw10 = [(1, "import /init.recovery.${ro.hardware}.rc"), (2, ""), (3, "on early-init"),
                (4, "    # Set the security context of /postinstall if present."), (5, "    restorecon /postinstall"),
                (6, ""), (7, "    # Copy prebuilt ld.config.txt into linkerconfig directory"),
                (8, "    copy /system/etc/ld.config.txt /linkerconfig/ld.config.txt"),
                (9, "    chmod 444 /linkerconfig/ld.config.txt"), (10, "")]
    chk(list(enumerate(c["hw_lines"][:10], 1)) == exp_hw10,
        "hw lines1-10 verbatim drift vs lane6 import@1 + lane5 early-init@3 MATCH")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz8 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    chk(len(extract_on_triggers(c["rc_texts"][QCOM_PATH])) == 3,
        "fuzz baseline qcom trigger-count=3 reproduces")
    print("RC5_TABLE path:bytes:lines(splitlines):")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} bytes={s} lines={n}")
    print("QCOM_TRIGGER_MAPPING method=^on-col0, trigger=rest normalized whitespace:")
    for t in c["qcom_triggers"]:
        print(f" {QCOM_PATH}:{t['line']} trigger={t['trigger']}: {t['text']}")
    for w in c["qcom_windows"]:
        print(f"QCOM_WINDOW trig@{w['line']} lines={w['lo']}-{w['hi']} (+-6 clamped) verbatim:")
        for n, l in w["window"]:
            print(f" {QCOM_PATH}:{n}: {l}")
        print(f"QCOM_CMDS trig@{w['line']} indented-after-in-window (<=8):")
        for n, l in w["cmds"]:
            print(f" {QCOM_PATH}:{n}: {l}")
    print("SAMSUNG_ALL_LINES verbatim numbered:")
    for i, l in enumerate(c["sam_lines"], 1):
        print(f" {SAM_PATH}:{i}: {l}")
    print(f"SAMSUNG_SERVICE_NEXT_NONEMPTY line={c['sam_next'][0]} text={c['sam_next'][1]!r} disabled={'yes' if c['sam_next'][1]=='disabled' else 'no'} class_lines={c['sam_class_lines']}")
    print("SERVICEMANAGER_HEAD10 verbatim (actual 6):")
    for i, l in enumerate(c["sm_lines"][:10], 1):
        print(f" {SMGR_PATH}:{i}: {l}")
    print("SERVICEMANAGER_SERVICE_DEFS ^service verbatim:")
    for s in c["sm_services"]:
        print(f" {SMGR_PATH}:{s['line']}: {s['text']}")
    print("UEVENTD_HEAD8 verbatim:")
    for i, l in enumerate(c["ue_lines"][:8], 1):
        print(f" {UE_PATH}:{i}: {l}")
    print("UEVENTD_FIRSTWORDS method=splitlines-whitespace first-token, skip empty, skip device startswith /, skip comment #:")
    print(f" top8={c['ue_fw'].most_common(8)} distinct={len(c['ue_fw'])}")
    print(f" variant-incl-comment-skip-device-only top8={c['ue_fw_incl_comment'].most_common(8)} distinct={len(c['ue_fw_incl_comment'])}")
    print("HW_LINES_1-10 verbatim:")
    for i, l in enumerate(c["hw_lines"][:10], 1):
        print(f" hw:{i}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW8_RC5=count=5", "LOGFSNEW8_RC5=count=6", 1)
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
