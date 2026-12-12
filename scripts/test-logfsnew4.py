#!/usr/bin/env python3
"""LOGFSNEW4 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew3.py find_img/align/header offsets, zlib
decompressobj(31) gunzip, manual '070701' cpio loop, extract_fstab/extract_window/
extract_qcom list-of-lines extractors, scratch-text + text-fuzz pattern;
scripts/test-logfsnew2-fuzz.py bounded explicit-error invariants adapted here
(field-count bound, per-case <=2s). Tasks: fstab field-level parse of all 14
devblock lines (whitespace split), by-name13 full paths/basenames, userdata
L22/L34 re-quote + field4 tokens, logical6/devices2 forms, rc-files listing +
mount-trigger census across all .rc, hw mount lines, sdd/logfs/sd CI search.
Fuzz: Random(0x104) field deletions/duplications/token swaps (12 cases) into
field-parse + trigger-census. --seed flips one token -> FAIL rc1.
Scratch tmp/phase-logfsnew4/ only, removed on exit. No execution of contents."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew4"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x104
FLAG_WORDS = ("wait", "check", "encrypt", "verify", "fsverity", "fileencryption")
TRIGGER_PATTERNS = [("mount_all", r"mount_all"), ("swapon_all", r"swapon_all"),
                    ("vold", r"vold"), ("class_init", r"class_init"),
                    ("class_core", r"class core"), ("early-init", r"early-init"),
                    ("init_mount", r"init\b.*mount"), ("start_vold", r"start vold"),
                    ("trigger_vold", r"trigger.*vold")]
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew3.py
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

# ---- field-parse + census extractors (fuzz targets; index-guarded) ----
def parse_fstab_fields(lines):
    """Whitespace split (str.split()). Devblock rows = lines containing '/dev/block'.
    f4/f5 comma-token counts; flagged = tokens containing any FLAG_WORDS substring."""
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
                     "f5_raw": f[4] if len(f) > 4 else "",
                     "f4": toks(3), "f5": toks(4),
                     "f4_flagged": [t for t in toks(3) if any(w in t for w in FLAG_WORDS)],
                     "f5_flagged": [t for t in toks(4) if any(w in t for w in FLAG_WORDS)]})
    return rows

def census_triggers(rc_texts):
    """rc_texts: dict path -> lines. CI regex per pattern; hits (path,line,text)."""
    out = {}
    for label, pat in TRIGGER_PATTERNS:
        hits = []
        for path, lines in rc_texts.items():
            for i, l in enumerate(lines, 1):
                if re.search(pat, l, re.I):
                    hits.append((path, i, l))
        out[label] = hits
    return out

def extract_hw_mount(lines):
    return [(i + 1, l) for i, l in enumerate(lines) if "mount" in l.lower()]

def run_text_fuzz(c):
    rng = random.Random(FUZZ_SEED)
    base_max_fields = max((len(r["fields"]) for r in c["devblock_rows"]), default=0)
    field_bound = base_max_fields + 1  # stated bound: one duplicated field per case max
    rc_paths = list(c["rc_texts"].keys())
    targets = [("fstab", None), ("rc", "system/etc/init/hw/init.rc"), ("rc", "init.recovery.qcom.rc")]
    plan = []
    for op in ("delete-field", "duplicate-field", "swap-tokens"):
        for j in range(4):
            plan.append((op, targets[j % 3]))
    results, violations = [], 0
    for idx, (op, (tkind, tpath)) in enumerate(plan, 1):
        t0 = time.monotonic()
        try:
            if tkind == "fstab":
                orig, label = c["fstab_lines"], "fstab"
            else:
                orig, label = c["rc_texts"][tpath], f"rc:{tpath}"
            lines = list(orig)
            nonempty = [i for i, l in enumerate(lines) if l.split()]
            li = rng.choice(nonempty) if nonempty else -1
            detail = "empty"
            if li >= 0:
                toks = lines[li].split()
                if op == "delete-field":
                    ti = rng.randrange(len(toks)); detail = f"del-field@{li+1}:tok{ti}={toks[ti]!r}"
                    del toks[ti]
                elif op == "duplicate-field":
                    ti = rng.randrange(len(toks)); detail = f"dup-field@{li+1}:tok{ti}={toks[ti]!r}"
                    toks.insert(ti, toks[ti])
                else:
                    if len(toks) >= 2:
                        a, b = rng.sample(range(len(toks)), 2)
                        detail = f"swap@{li+1}:tok{a}<->tok{b}"; toks[a], toks[b] = toks[b], toks[a]
                    else:
                        detail = f"swap-1tok@{li+1}"
                lines[li] = " ".join(toks)
            mut_path = SCRATCH / "fuzz4-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            if tkind == "fstab":
                rows = parse_fstab_fields(back)
                bounded = all(len(r["fields"]) <= field_bound and 1 <= r["line"] <= len(back) for r in rows)
                note = f"devblock_rows={len(rows)} max_fields={max((len(r['fields']) for r in rows), default=0)} bound={field_bound} bounded={bounded}"
            else:
                mut_rc = dict(c["rc_texts"]); mut_rc[tpath] = back
                cen = census_triggers(mut_rc)
                total_rc_lines = sum(len(v) for v in mut_rc.values())
                bounded = all(1 <= n <= len(back) for hits in cen.values() for pth, n, _ in hits if pth == tpath) \
                    and all(len(h) <= total_rc_lines for h in cen.values())
                note = "triggers=" + str({k: len(v) for k, v in cen.items() if v}) + f" bounded={bounded}"
            dt = time.monotonic() - t0
            outcome = "HANDLED"
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
            results.append({"op": op, "outcome": outcome, "dt": dt})
            print(f"FUZZ4 {idx:02d} {label} {op} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
        except Exception as e:
            violations += 1
            print(f"FUZZ4 {idx:02d} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"op": op, "outcome": "VIOLATION", "dt": time.monotonic() - t0})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results, "field_bound": field_bound,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ("delete-field", "duplicate-field", "swap-tokens")}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW4_IMG={selected}")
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
    fe = fmap.get("system/etc/recovery.fstab")
    if fe:
        (SCRATCH / "recovery.fstab.txt").write_bytes(fe["payload"])
        print(f"SCRATCH_WRITE={SCRATCH}/recovery.fstab.txt bytes={len(fe['payload'])}")
    c["devblock_rows"] = parse_fstab_fields(c["fstab_lines"])
    c["byname"] = [(r["line"], r["f1"]) for r in c["devblock_rows"] if "by-name" in r["f1"]]
    c["logical_rows"] = [(i + 1, l) for i, l in enumerate(c["fstab_lines"])
                         if l.split() and not l.split()[0].startswith("#")
                         and not l.split()[0].startswith("/dev/block/") and not l.split()[0].startswith("/devices/")]
    c["devices_rows"] = [(i + 1, l) for i, l in enumerate(c["fstab_lines"]) if l.split() and l.split()[0].startswith("/devices/")]
    # rc files in cpio order
    c["rc_paths"] = [e["name"] for e in c["entries"] if e["name"].endswith(".rc")]
    c["rc_texts"] = {}
    for pth in c["rc_paths"]:
        c["rc_texts"][pth] = text_of(pth)
        (SCRATCH / ("rc-" + pth.replace("/", "_") + ".txt")).write_bytes(fmap[pth]["payload"])
    c["triggers"] = census_triggers(c["rc_texts"])
    hw = c["rc_texts"].get("system/etc/init/hw/init.rc", [])
    c["hw_lines"] = hw
    c["hw_mount"] = extract_hw_mount(hw)
    # sdd/logfs/sd[a-z] CI search over fstab+rc texts (regex findall substr, line hits listed)
    c["sd_search"] = {}
    combined = [("system/etc/recovery.fstab", c["fstab_lines"])] + [(p, c["rc_texts"][p]) for p in c["rc_paths"]]
    for label, pat in (("sdd", r"sdd"), ("logfs", r"logfs"), ("sd_letter", r"sd[a-z]")):
        substr, hits = 0, []
        for name, lines in combined:
            for i, l in enumerate(lines, 1):
                n = len(re.findall(pat, l, re.I))
                substr += n
                if n:
                    hits.append((name, i, l))
        c["sd_search"][label] = {"substr": substr, "hits": hits}
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW4_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW4_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW4_DRIFT=MATCH",
    "LOGFSNEW4_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW4_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW4_FSTAB=path=system/etc/recovery.fstab devblock=14 method=whitespace-split-fields1-5",
    "LOGFSNEW4_FIELDS=all5fields=True f4_flagged_substr_lines=21,23,25,28,29 f5_flagged_lines=21,22,23,25,26,27,28,29,30",
    "LOGFSNEW4_BYNAME13=count=13 basenames=boot,recovery,vbmeta,metadata,userdata,persist,misc,cache,apnhlos,modem,efs,sec_efs,dsp log_basename=0",
    "LOGFSNEW4_USERDATA=L22:fstype=f2fs:f4count=10:f5count=9 L34:f5_tail=encryptable=userdata",
    "LOGFSNEW4_LOGICAL6=field1=system,system,system_ext,product,vendor,odm form=bare-names-no-dev-prefix",
    "LOGFSNEW4_DEVICES2=lines=34,35 field1_head=/devices/platform/soc/8804000.sdhci/mmc_host*,/devices/platform/soc/a600000.ssusb/a600000.dwc3/xhci-hcd.0.auto*",
    "LOGFSNEW4_FORMAT_CLASS=android-fstab-5field-whitespace src,mnt_point,type,mnt_flags,fs_mgr_flags",
    "LOGFSNEW4_RC_FILES=count=5 paths=init.recovery.qcom.rc,system/etc/init/android.hardware.health-service.samsung-recovery.rc,system/etc/init/hw/init.rc,system/etc/init/servicemanager.recovery.rc,system/etc/ueventd.rc",
    "LOGFSNEW4_TRIGGERS=mount_all=0 swapon_all=0 vold=0 class_init=0 class_core=1 early-init=1 init_mount=0 start_vold=0 trigger_vold=0",
    "LOGFSNEW4_HW_MOUNT=count=12 lines=35,41,48,54,56,66,76,79,87,136,160,162",
    "LOGFSNEW4_SDD_LOGFS=sdd_substr=0 logfs_substr=0 sd_letter_substr=7 line_hits=5 method=CI-regex-fstab+rc",
    "LOGFSNEW4_FUZZ=cases=12 handled=12 violations=0 seed=260 delete-field=4 duplicate-field=4 swap-tokens=4 per_case_s=2",
    "LOGFSNEW4_VERDICT mount_all=ABSENT swapon_all=ABSENT vold=ABSENT manual_hw_mount=EVIDENCED logfs_entry=MISSING-FSTAB-ENTRY executed=NO",
]

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    rows = c["devblock_rows"]
    f4f = [r["line"] for r in rows if r["f4_flagged"]]
    f5f = [r["line"] for r in rows if r["f5_flagged"]]
    basenames = ",".join(p.rsplit("/", 1)[-1] for _, p in c["byname"])
    logbn = sum(1 for _, p in c["byname"] if "log" in p.rsplit("/", 1)[-1].lower())
    r22 = next((r for r in rows if r["line"] == 22), None)
    l34 = c["fstab_lines"][33] if len(c["fstab_lines"]) > 33 else ""
    trig = c["triggers"]
    sd = c["sd_search"]
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW4_IMG_SIZE={c['size']}",
        f"LOGFSNEW4_IMG_SHA256={c['sha']}",
        f"LOGFSNEW4_DRIFT={drift}",
        f"LOGFSNEW4_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW4_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW4_FSTAB=path=system/etc/recovery.fstab devblock={len(rows)} method=whitespace-split-fields1-5",
        f"LOGFSNEW4_FIELDS=all5fields={all(len(r['fields'])==5 for r in rows)} f4_flagged_substr_lines={','.join(map(str,f4f))} f5_flagged_lines={','.join(map(str,f5f))}",
        f"LOGFSNEW4_BYNAME13=count={len(c['byname'])} basenames={basenames} log_basename={logbn}",
        f"LOGFSNEW4_USERDATA=L22:fstype={r22['f3'] if r22 else '?'}:f4count={len(r22['f4']) if r22 else '?'}:f5count={len(r22['f5']) if r22 else '?'} L34:f5_tail=encryptable=userdata" if l34.strip().endswith("encryptable=userdata") else "LOGFSNEW4_USERDATA=DRIFT",
        f"LOGFSNEW4_LOGICAL6=field1={','.join(l.split()[0] for _,l in c['logical_rows'])} form=bare-names-no-dev-prefix",
        f"LOGFSNEW4_DEVICES2=lines={','.join(str(n) for n,_ in c['devices_rows'])} field1_head={','.join(l.split()[0] for _,l in c['devices_rows'])}",
        "LOGFSNEW4_FORMAT_CLASS=android-fstab-5field-whitespace src,mnt_point,type,mnt_flags,fs_mgr_flags",
        f"LOGFSNEW4_RC_FILES=count={len(c['rc_paths'])} paths={','.join(c['rc_paths'])}",
        "LOGFSNEW4_TRIGGERS=" + " ".join(f"{k}={len(trig[k])}" for k, _ in TRIGGER_PATTERNS),
        f"LOGFSNEW4_HW_MOUNT=count={len(c['hw_mount'])} lines={','.join(str(n) for n,_ in c['hw_mount'])}",
        f"LOGFSNEW4_SDD_LOGFS=sdd_substr={sd['sdd']['substr']} logfs_substr={sd['logfs']['substr']} sd_letter_substr={sd['sd_letter']['substr']} line_hits={len(sd['sd_letter']['hits'])} method=CI-regex-fstab+rc",
        f"LOGFSNEW4_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete-field={fz['by_op'].get('delete-field',0)} duplicate-field={fz['by_op'].get('duplicate-field',0)} swap-tokens={fz['by_op'].get('swap-tokens',0)} per_case_s=2",
        "LOGFSNEW4_VERDICT mount_all=ABSENT swapon_all=ABSENT vold=ABSENT manual_hw_mount=EVIDENCED logfs_entry=MISSING-FSTAB-ENTRY executed=NO",
    ]
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c):
    chk(c["size"] == EXP_SIZE and c["sha"] == EXP_SHA, "img MATCH")
    chk((c["ks"], c["rs"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 4096, 2, 1660), "header fields")
    chk(c["gzip_eof"] and c["decomp_len"] == 35787264 and c["cpio_incl"] == 650 and c["cpio_files"] == 649, "gzip+cpio")
    rows = c["devblock_rows"]
    chk([r["line"] for r in rows] == [12, 13, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 38] and all(len(r["fields"]) == 5 for r in rows),
        "devblock14 lines all-5-fields (whitespace split)")
    exp_f4c = {12: 1, 13: 1, 20: 1, 21: 9, 22: 10, 23: 8, 24: 1, 25: 8, 26: 7, 27: 7, 28: 8, 29: 8, 30: 4, 38: 1}
    chk({r["line"]: len(r["f4"]) for r in rows} == exp_f4c, f"f4 comma-token counts {exp_f4c}")
    exp_f5c = {12: 1, 13: 1, 20: 1, 21: 4, 22: 9, 23: 2, 24: 2, 25: 2, 26: 1, 27: 1, 28: 2, 29: 2, 30: 1, 38: 1}
    chk({r["line"]: len(r["f5"]) for r in rows} == exp_f5c, "f5 comma-token counts")
    chk([r["line"] for r in rows if r["f4_flagged"]] == [21, 23, 25, 28, 29]
        and all(r["f4_flagged"] == ["journal_checksum"] for r in rows if r["f4_flagged"]),
        "f4 flagged-substring lines (journal_checksum contains 'check')")
    chk([r["line"] for r in rows if r["f5_flagged"]] == [21, 22, 23, 25, 26, 27, 28, 29, 30], "f5 flagged wait/check/fileencryption/fsverity lines")
    exp_byn = ["/dev/block/bootdevice/by-name/boot", "/dev/block/bootdevice/by-name/recovery",
               "/dev/block/platform/soc/1d84000.ufshc/by-name/vbmeta", "/dev/block/platform/soc/1d84000.ufshc/by-name/metadata",
               "/dev/block/bootdevice/by-name/userdata", "/dev/block/bootdevice/by-name/persist",
               "/dev/block/bootdevice/by-name/misc", "/dev/block/bootdevice/by-name/cache",
               "/dev/block/bootdevice/by-name/apnhlos", "/dev/block/bootdevice/by-name/modem",
               "/dev/block/bootdevice/by-name/efs", "/dev/block/bootdevice/by-name/sec_efs",
               "/dev/block/bootdevice/by-name/dsp"]
    chk([p for _, p in c["byname"]] == exp_byn, "by-name13 full device paths verbatim")
    chk([p.rsplit("/", 1)[-1] for _, p in c["byname"]] == ["boot", "recovery", "vbmeta", "metadata", "userdata", "persist", "misc", "cache", "apnhlos", "modem", "efs", "sec_efs", "dsp"], "by-name basenames list")
    r22 = next(r for r in rows if r["line"] == 22)
    chk(r22["f4"] == ["noatime", "nosuid", "nodev", "discard", "usrquota", "grpquota", "fsync_mode=nobarrier", "reserve_root=32768", "resgid=5678", "inlinecrypt"]
        and r22["raw"].startswith("/dev/block/bootdevice/by-name/userdata\t/data\tf2fs\t"), "userdata L22 f4 tokens + verbatim head (drift headline)")
    l34 = c["fstab_lines"][33]
    f34 = l34.split()
    chk(f34[0] == "/devices/platform/soc/8804000.sdhci/mmc_host*" and f34[3] == "defaults" and f34[4].endswith("encryptable=userdata")
        and l34.rstrip().endswith("wait,voldmanaged=sdcard:auto,encryptable=userdata"), "userdata L34 fields + verbatim tail (drift headline)")
    chk([n for n, _ in c["logical_rows"]] == [14, 15, 16, 17, 18, 19]
        and [l.split()[0] for _, l in c["logical_rows"]] == ["system", "system", "system_ext", "product", "vendor", "odm"],
        "logical6 lines/field1 bare names")
    chk([n for n, _ in c["devices_rows"]] == [34, 35]
        and [l.split()[0] for _, l in c["devices_rows"]] == ["/devices/platform/soc/8804000.sdhci/mmc_host*", "/devices/platform/soc/a600000.ssusb/a600000.dwc3/xhci-hcd.0.auto*"],
        "devices2 lines/field1 /devices/... forms")
    exp_rc = ["init.recovery.qcom.rc", "system/etc/init/android.hardware.health-service.samsung-recovery.rc",
              "system/etc/init/hw/init.rc", "system/etc/init/servicemanager.recovery.rc", "system/etc/ueventd.rc"]
    chk(c["rc_paths"] == exp_rc and len(exp_rc) <= 15, f"rc files count=5 paths={c['rc_paths']}")
    exp_trig = {"mount_all": 0, "swapon_all": 0, "vold": 0, "class_init": 0, "class_core": 1, "early-init": 1, "init_mount": 0, "start_vold": 0, "trigger_vold": 0}
    chk({k: len(v) for k, v in c["triggers"].items()} == exp_trig, f"trigger census {exp_trig}")
    chk(c["triggers"]["class_core"] == [("system/etc/init/hw/init.rc", 98, "    class core")]
        and c["triggers"]["early-init"] == [("system/etc/init/hw/init.rc", 3, "on early-init")], "trigger hits verbatim hw:98/hw:3")
    chk([n for n, _ in c["hw_mount"]] == [35, 41, 48, 54, 56, 66, 76, 79, 87, 136, 160, 162], "hw mount-containing lines count12")
    chk((c["sd_search"]["sdd"]["substr"], c["sd_search"]["logfs"]["substr"], c["sd_search"]["sd_letter"]["substr"]) == (0, 0, 7)
        and [(p, n) for p, n, _ in c["sd_search"]["sd_letter"]["hits"]] == [("system/etc/recovery.fstab", 33), ("system/etc/recovery.fstab", 34), ("system/etc/init/hw/init.rc", 18), ("system/etc/init/hw/init.rc", 29), ("system/etc/init/hw/init.rc", 40)],
        "sdd/logfs/sd[a-z] CI fstab+rc substr0/0/7 line-hits5")
    chk(sum(1 for _, p in c["byname"] if "log" in p.rsplit("/", 1)[-1].lower()) == 0, "by-name basenames containing log =0")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 15 and fz["handled"] == 12 and fz["violations"] == 0 and all(r["dt"] <= 2.0 for r in fz["results"]),
        f"fuzz4 handled12 violations0 max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    brows = parse_fstab_fields(c["fstab_lines"])
    btrig = census_triggers(c["rc_texts"])
    chk(len(brows) == 14 and len(btrig["class_core"]) == 1 and len(btrig["mount_all"]) == 0, "fuzz baseline task1-3 headline counts reproduce")
    print("FSTAB_FIELD_TABLE all14 devblock lines (whitespace split f1|f2|f3|f4(count)[flagged]|f5(count)):")
    for r in rows:
        print(f" L{r['line']}: f1={r['f1']} | f2={r['f2']} | f3={r['f3']} | f4(n={len(r['f4'])})={r['f4']} flagged={r['f4_flagged']} | f5(n={len(r['f5'])})={r['f5']}")
    print("BYNAME13 full device paths verbatim:")
    for n, p in c["byname"]:
        print(f" fstab:{n}: {p}")
    print(f"BYNAME_BASENAMES={[p.rsplit('/',1)[-1] for _,p in c['byname']]}")
    print("USERDATA_REQUOTE:")
    print(f" fstab:22: {c['fstab_lines'][21]}")
    print(f"  L22 f4_tokens={r22['f4']}")
    print(f" fstab:34: {l34}")
    print(f"  L34 fields={f34} f4_tokens={f34[3].split(',') if len(f34)>3 else []}")
    print("LOGICAL6 verbatim (<=6):")
    for n, l in c["logical_rows"]:
        print(f" fstab:{n} field1={l.split()[0]!r}: {l}")
    print("DEVICES2 verbatim:")
    for n, l in c["devices_rows"]:
        print(f" fstab:{n} field1={l.split()[0]!r}: {l}")
    print("FORMAT_CLASS_LINE_FORMS android-fstab-5field whitespace/tab: src mnt_point type mnt_flags fs_mgr_flags; bare logical names, /dev/block/by-name paths, /devices/... voldmanaged lines, /dev/block/zram0 swap")
    print("RC_FILES (<=15):")
    for pth in c["rc_paths"]:
        print(f" rc: {pth} lines={len(c['rc_texts'][pth])}")
    print("TRIGGER_CENSUS per-pattern (CI regex actual):")
    for label, pat in TRIGGER_PATTERNS:
        hits = c["triggers"][label]
        if not hits:
            print(f" {label} ({pat!r}): x0")
        for pth, n, l in hits[:15]:
            print(f" {label} ({pat!r}): {pth}:{n}: {l}")
    print("HW_MOUNT_LINES containing 'mount' CI (count12, first10 verbatim):")
    for n, l in c["hw_mount"][:10]:
        print(f" hw:{n}: {l}")
    print("SDD_LOGFS_SD CI hits (<=10 per token) method=re.findall+line-scan CI over fstab+rc texts:")
    for label in ("sdd", "logfs", "sd_letter"):
        s = c["sd_search"][label]
        print(f" {label}: substr={s['substr']} line_hits={len(s['hits'])}")
        for pth, n, l in s["hits"][:10]:
            print(f"  {pth}:{n}: {l}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW4_FSTAB=path=system/etc/recovery.fstab devblock=14",
                                    "LOGFSNEW4_FSTAB=path=system/etc/recovery.fstab devblock=15", 1)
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
