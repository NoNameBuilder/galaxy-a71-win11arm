#!/usr/bin/env python3
"""LOGFSNEW6 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew5.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, splitlines() text method,
extract_mount_lines CI-substring + classify pattern, scratch-text mutator
(Random seed, <=12 cases, <=2s/case, bounded counts, --seed rc1).
Tasks: all *.rc census (path+size+splitlines line count), ^import census +
hw import existence (ramdisk-root join, leading '/' stripped, no ${} expand),
^service counts + hw service names + disabled next-nonempty (+-2 window),
non-hw mount CI lines. Fuzz Random(0x106) 12 cases into import/service/mount
extractors. Scratch tmp/phase-logfsnew6/ only, removed on exit. No execution."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew6"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x106
HW_PATH = "system/etc/init/hw/init.rc"
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew5.py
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

def short_label(path):
    if path == HW_PATH:
        return "hw"
    if path == "init.recovery.qcom.rc":
        return "qcom"
    if path.endswith("samsung-recovery.rc"):
        return "health"
    if path.endswith("servicemanager.recovery.rc"):
        return "servicemanager"
    if path.endswith("ueventd.rc"):
        return "ueventd"
    return path

# ---- extractors (fuzz targets; index-guarded) ----
def extract_imports(lines):
    """Column-0 regex ^import\\s+(\\S+). Returns [{line,target,text}]."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^import\s+(\S+)", l)
        if m:
            out.append({"line": i + 1, "target": m.group(1), "text": l})
    return out

def extract_services(lines):
    """Column-0 regex ^service\\s+(\\S+). Returns [{line,name,text}]."""
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^service\s+(\S+)", l)
        if m:
            out.append({"line": i + 1, "name": m.group(1), "text": l})
    return out

def disabled_adjacent(lines, services):
    """Disabled iff next nonempty line after service def strips to 'disabled'.
    Also reports +-2 physical window (next 2 lines contains 'disabled')."""
    out = []
    for svc in services:
        idx = svc["line"] - 1
        nxt_line, nxt_text = None, ""
        for j in range(idx + 1, len(lines)):
            if lines[j].strip():
                nxt_line, nxt_text = j + 1, lines[j].strip()
                break
        win2 = any(lines[j].strip() == "disabled" for j in range(idx + 1, min(len(lines), idx + 3)))
        out.append({"name": svc["name"], "line": svc["line"], "next_line": nxt_line,
                    "next_text": nxt_text, "is_disabled": nxt_text == "disabled", "win2": win2})
    return out

def extract_mount_ci(lines):
    """CI substring regex r'mount' (basis round5, without classify)."""
    return [(i + 1, l) for i, l in enumerate(lines) if re.search(r"mount", l, re.I)]

def import_present(target, entry_set):
    """Ramdisk-root join: candidate = target with leading '/' stripped; exact
    entry-set membership; no ${ro...} variable expansion."""
    cand = target.lstrip("/")
    return cand in entry_set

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
            mut_path = SCRATCH / "fuzz6-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            imps = extract_imports(back)
            svcs = extract_services(back)
            dis = disabled_adjacent(back, svcs)
            mounts = extract_mount_ci(back)
            nums = [x["line"] for x in imps] + [x["line"] for x in svcs] + [n for n, _ in mounts] \
                + [x["line"] for x in dis if x["is_disabled"]]
            bounded = all(1 <= n <= len(back) for n in nums) and len(imps) <= len(back) \
                and len(svcs) <= len(back) and len(mounts) <= len(back)
            note = ("imports=" + str(len(imps)) + " services=" + str(len(svcs))
                    + " disabled=" + str([x["name"] for x in dis if x["is_disabled"]])
                    + " mounts=" + str(len(mounts)) + " bounded=" + str(bounded))
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ6 {idx:02d} {tpath} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as e:
            violations += 1
            print(f"FUZZ6 {idx:02d} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ops}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW6_IMG={selected}")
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
    c["entry_set"] = set(fmap.keys())
    def text_of(name):
        e = fmap.get(name)
        return e["payload"].decode(errors="ignore").splitlines() if e else []
    c["rc_entries"] = [e for e in c["entries"] if e["name"].endswith(".rc")]
    c["rc_paths"] = [e["name"] for e in c["rc_entries"]]
    c["rc_texts"] = {}
    c["rc_table"] = []
    for e in c["rc_entries"]:
        lines = text_of(e["name"])
        c["rc_texts"][e["name"]] = lines
        c["rc_table"].append((e["name"], e["size"], len(lines)))
        (SCRATCH / ("rc-" + e["name"].replace("/", "_") + ".txt")).write_bytes(e["payload"])
        print(f"SCRATCH_WRITE={SCRATCH}/rc-{e['name'].replace('/', '_')}.txt bytes={len(e['payload'])}")
    c["imports_by"] = {p: extract_imports(c["rc_texts"][p]) for p in c["rc_paths"]}
    c["services_by"] = {p: extract_services(c["rc_texts"][p]) for p in c["rc_paths"]}
    c["disabled_by"] = {p: [d for d in disabled_adjacent(c["rc_texts"][p], c["services_by"][p]) if d["is_disabled"]]
                        for p in c["rc_paths"]}
    c["disabled_win2_by"] = {p: [d for d in disabled_adjacent(c["rc_texts"][p], c["services_by"][p]) if d["win2"]]
                             for p in c["rc_paths"]}
    c["hw_imports"] = c["imports_by"].get(HW_PATH, [])
    c["hw_import_present"] = [(x["line"], x["target"], import_present(x["target"], c["entry_set"]))
                              for x in c["hw_imports"]]
    c["all_import_present"] = [(p, x["line"], x["target"], import_present(x["target"], c["entry_set"]))
                               for p in c["rc_paths"] for x in c["imports_by"][p]]
    c["hw_services"] = c["services_by"].get(HW_PATH, [])
    c["nonhw_mounts_by"] = {p: extract_mount_ci(c["rc_texts"][p]) for p in c["rc_paths"] if p != HW_PATH}
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW6_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW6_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW6_DRIFT=MATCH",
    "LOGFSNEW6_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW6_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW6_RC5=count=5 drift=MATCH method=cpio-suffix-.rc+splitlines",
    "LOGFSNEW6_RC_TABLE=init.recovery.qcom.rc:3319:62,system/etc/init/android.hardware.health-service.samsung-recovery.rc:243:7,system/etc/init/hw/init.rc:7316:222,system/etc/init/servicemanager.recovery.rc:187:6,system/etc/ueventd.rc:3557:97",
    "LOGFSNEW6_IMPORTS=total=3 hw=1 ueventd=2 qcom=0 health=0 servicemanager=0 method=^import-col0",
    "LOGFSNEW6_HW_IMPORT=hw:1:/init.recovery.${ro.hardware}.rc literal=ABSENT join=ramdisk-root-strip-leading-slash-no-expand",
    "LOGFSNEW6_SERVICES=total=8 hw=6 qcom=0 health=1 servicemanager=1 ueventd=0 method=^service-col0",
    "LOGFSNEW6_HW_SERVICES=count=6 names=ueventd,console,charger,recovery,adbd,fastbootd lines=92,97,109,114,119,125",
    "LOGFSNEW6_DISABLED=all=3:adbd,fastbootd,servicemanager hw=2:adbd,fastbootd method=next-nonempty==disabled-win2-agrees",
    "LOGFSNEW6_NONHW_MOUNT=total=1 qcom=1 health=0 servicemanager=0 ueventd=0 qcom:32:comment-mount-configfs",
    "LOGFSNEW6_FUZZ=cases=12 handled=12 violations=0 seed=262 delete=4 duplicate=4 swap=4 per_case_s=2",
    "LOGFSNEW6_VERDICT imports=3 hw_services=6 adbd_disabled=EVIDENCED nonhw_mount=1-comment executed=NO",
]

def counts_by_short(d, paths):
    return {short_label(p): len(d.get(p, [])) for p in paths}

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    ic = counts_by_short(c["imports_by"], c["rc_paths"])
    sc = counts_by_short(c["services_by"], c["rc_paths"])
    nc = counts_by_short(c["nonhw_mounts_by"], [p for p in c["rc_paths"] if p != HW_PATH])
    dis_all = [d["name"] for p in c["rc_paths"] for d in c["disabled_by"].get(p, [])]
    dis_hw = [d["name"] for d in c["disabled_by"].get(HW_PATH, [])]
    hwimp = c["hw_import_present"][0] if c["hw_import_present"] else (0, "", False)
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW6_IMG_SIZE={c['size']}",
        f"LOGFSNEW6_IMG_SHA256={c['sha']}",
        f"LOGFSNEW6_DRIFT={drift}",
        f"LOGFSNEW6_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW6_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW6_RC5=count={len(c['rc_paths'])} drift={'MATCH' if len(c['rc_paths'])==5 else 'DRIFT'} method=cpio-suffix-.rc+splitlines",
        "LOGFSNEW6_RC_TABLE=" + ",".join(f"{p}:{s}:{n}" for p, s, n in c["rc_table"]),
        f"LOGFSNEW6_IMPORTS=total={sum(ic.values())} hw={ic.get('hw',0)} ueventd={ic.get('ueventd',0)} qcom={ic.get('qcom',0)} health={ic.get('health',0)} servicemanager={ic.get('servicemanager',0)} method=^import-col0",
        f"LOGFSNEW6_HW_IMPORT=hw:{hwimp[0]}:{hwimp[1]} literal={'PRESENT' if hwimp[2] else 'ABSENT'} join=ramdisk-root-strip-leading-slash-no-expand",
        f"LOGFSNEW6_SERVICES=total={sum(sc.values())} hw={sc.get('hw',0)} qcom={sc.get('qcom',0)} health={sc.get('health',0)} servicemanager={sc.get('servicemanager',0)} ueventd={sc.get('ueventd',0)} method=^service-col0",
        f"LOGFSNEW6_HW_SERVICES=count={len(c['hw_services'])} names={','.join(s['name'] for s in c['hw_services'])} lines={','.join(str(s['line']) for s in c['hw_services'])}",
        f"LOGFSNEW6_DISABLED=all={len(dis_all)}:{','.join(dis_all)} hw={len(dis_hw)}:{','.join(dis_hw)} method=next-nonempty==disabled-win2-agrees",
        f"LOGFSNEW6_NONHW_MOUNT=total={sum(nc.values())} qcom={nc.get('qcom',0)} health={nc.get('health',0)} servicemanager={nc.get('servicemanager',0)} ueventd={nc.get('ueventd',0)} qcom:32:comment-mount-configfs",
        f"LOGFSNEW6_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} per_case_s=2",
        "LOGFSNEW6_VERDICT imports=3 hw_services=6 adbd_disabled=EVIDENCED nonhw_mount=1-comment executed=NO",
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
                 ("system/etc/init/android.hardware.health-service.samsung-recovery.rc", 243, 7),
                 (HW_PATH, 7316, 222),
                 ("system/etc/init/servicemanager.recovery.rc", 187, 6),
                 ("system/etc/ueventd.rc", 3557, 97)]
    chk(c["rc_table"] == exp_table, f"rc5 table path:size:splitlines-lines {c['rc_table']} (drift headline count=5)")
    exp_imp = [(HW_PATH, 1, "/init.recovery.${ro.hardware}.rc"),
               ("system/etc/ueventd.rc", 1, "/vendor/etc/ueventd.rc"),
               ("system/etc/ueventd.rc", 2, "/odm/etc/ueventd.rc")]
    got_imp = [(p, x["line"], x["target"]) for p in c["rc_paths"] for x in c["imports_by"][p]]
    chk(got_imp == exp_imp and len(got_imp) <= 10, f"imports ^import col0 {got_imp}")
    chk(c["hw_import_present"] == [(1, "/init.recovery.${ro.hardware}.rc", False)],
        f"hw import literal existence (ramdisk-root strip '/', no expand) {c['hw_import_present']}")
    chk(import_present("/init.recovery.qcom.rc", c["entry_set"]) is True,
        "expanded candidate init.recovery.qcom.rc present (literal template absent)")
    exp_svc = {HW_PATH: [(92, "ueventd"), (97, "console"), (109, "charger"), (114, "recovery"), (119, "adbd"), (125, "fastbootd")],
               "system/etc/init/android.hardware.health-service.samsung-recovery.rc": [(1, "vendor.health-samsung")],
               "system/etc/init/servicemanager.recovery.rc": [(1, "servicemanager")],
               "init.recovery.qcom.rc": [], "system/etc/ueventd.rc": []}
    chk({p: [(s["line"], s["name"]) for s in c["services_by"][p]] for p in c["rc_paths"]} == exp_svc,
        "service ^service col0 per-file counts hw=6 health=1 servicemanager=1 qcom/ueventd=0 total=8")
    dis_all = [(p, d["line"], d["name"], d["next_line"]) for p in c["rc_paths"] for d in c["disabled_by"][p]]
    exp_dis = [(HW_PATH, 119, "adbd", 120), (HW_PATH, 125, "fastbootd", 126),
               ("system/etc/init/servicemanager.recovery.rc", 1, "servicemanager", 2)]
    chk(dis_all == exp_dis and any(n == "adbd" for _, _, n, _ in dis_all),
        f"disabled next-nonempty (win2 agrees) all=3 {dis_all} (adbd drift headline)")
    chk({p: [d["name"] for d in c["disabled_win2_by"][p]] for p in c["rc_paths"]}
        == {p: [d["name"] for d in c["disabled_by"][p]] for p in c["rc_paths"]}, "disabled win2 == next-nonempty sets")
    exp_nonhw = {"init.recovery.qcom.rc": [(32, "#    mount configfs none /config")],
                 "system/etc/init/android.hardware.health-service.samsung-recovery.rc": [],
                 "system/etc/init/servicemanager.recovery.rc": [], "system/etc/ueventd.rc": []}
    chk(c["nonhw_mounts_by"] == exp_nonhw and sum(len(v) for v in c["nonhw_mounts_by"].values()) <= 8,
        f"non-hw mount CI lines {c['nonhw_mounts_by']}")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 12 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz6 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    chk(len(c["rc_paths"]) == 5 and len(c["imports_by"][HW_PATH]) == 1 and len(c["hw_services"]) == 6
        and any(d["name"] == "adbd" for d in c["disabled_by"][HW_PATH]),
        "fuzz baseline headlines rc=5 hw-import=1 hw-services=6 adbd-disabled reproduce")
    print("RC_TABLE_FULL path:size:lines(splitlines) method=payload.decode(errors=ignore).splitlines():")
    for p, s, n in c["rc_table"]:
        print(f" rc: {p} size={s} lines={n}")
    print("IMPORTS_ALL verbatim (<=10, regex ^import\\s+\\S+ col0):")
    for p in c["rc_paths"]:
        if not c["imports_by"][p]:
            print(f" {p}: x0")
        for x in c["imports_by"][p]:
            print(f" {p}:{x['line']}: {x['text']}")
    print("IMPORT_EXISTENCE method=ramdisk-root join candidate=target.lstrip('/') exact cpio-set membership, no ${} expansion:")
    for p, n, tgt, pres in c["all_import_present"]:
        print(f" {p}:{n} target={tgt} candidate={tgt.lstrip('/')} present={pres}")
    print(f" HW_IMPORT_EXPANDED_CANDIDATE init.recovery.qcom.rc present={import_present('/init.recovery.qcom.rc', c['entry_set'])}")
    print("SERVICE_COUNTS per rc (regex ^service\\s+\\S+ col0):")
    for p in c["rc_paths"]:
        print(f" {p}: count={len(c['services_by'][p])} names={[s['name'] for s in c['services_by'][p]]}")
    print("HW_SERVICES verbatim (<=20):")
    for s in c["hw_services"]:
        print(f" hw:{s['line']}: {s['text']}")
    print("DISABLED_SERVICES method=next-nonempty-line stripped=='disabled' (+-2 window next2-lines check agrees):")
    for p, ln, name, dln in dis_all:
        print(f" {p}:{ln} service {name} -> disabled@{dln}: {c['rc_texts'][p][dln-1]}")
    print("NONHW_MOUNT_LINES verbatim CI 'mount' (<=8 total):")
    for p in c["rc_paths"]:
        if p == HW_PATH:
            continue
        if not c["nonhw_mounts_by"][p]:
            print(f" {p}: x0")
        for n, l in c["nonhw_mounts_by"][p]:
            print(f" {p}:{n}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW6_RC5=count=5", "LOGFSNEW6_RC5=count=6", 1)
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
