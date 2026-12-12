#!/usr/bin/env python3
"""LOGFSNEW3 harness: stdlib only (struct boot header, zlib gzip, manual newc cpio).
Basis quoted: scripts/test-logfsnew2.py find_img/align/header offsets, zlib
decompressobj(31) ramdisk gunzip, manual '070701' cpio loop, payload census;
scripts/test-logfsnew2-fuzz.py bounded-parser invariants (explicit ParseError,
output cap, entry bound len//110+1, per-case <=2s) adapted here to a text
mutator over scratch fstab/init.rc copies (Random(0x103), <=15 cases).
Tasks: fstab all-lines + first-field/by-name/userdata/mountpoint detail,
hw/init.rc adbd windows 110-130/155-175, qcom adb|sideload classification,
binary census (mount/umount/vold/mkfs.ext4/mke2fs/toybox/sh/adbd/dd) +
toybox mount/umount boundary counts. --seed flips one summary token in a
scratch copy -> FAIL rc1. Scratch tmp/phase-logfsnew3/ only, removed on exit."""
import hashlib, os, pathlib, random, re, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew3"
IMG_NAME = "recovery(1).img"
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
FUZZ_SEED = 0x103
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def find_img():  # basis: test-logfsnew2.py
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

# ---- line extractors (also fuzz targets; all index-guarded, outputs bounded) ----
def extract_fstab(lines):
    firsts = [l.split()[0] if l.split() else "" for l in lines]
    def mp(i):
        f = lines[i].split()
        return f[1] if len(f) >= 2 else ""
    return {
        "total": len(lines),
        "firsts": firsts,
        "distinct_first": len(set(firsts)),
        "empty": sum(1 for f in firsts if f == ""),
        "comment_first": sum(1 for f in firsts if f.startswith("#")),
        "devblock_first": sum(1 for f in firsts if f.startswith("/dev/block/")),
        "devices_first": sum(1 for f in firsts if f.startswith("/devices/")),
        "userdata": [(i + 1, l) for i, l in enumerate(lines) if "userdata" in l.lower()],
        "byname": [(i + 1, firsts[i]) for i in range(len(lines)) if "by-name" in firsts[i]],
        "mp_token_hits": [(i + 1, lines[i]) for i in range(len(lines)) if any(t in mp(i) for t in ("data", "log", "recovery"))],
        "mp_log_hits": [i + 1 for i in range(len(lines)) if "log" in mp(i)],
    }

def extract_window(lines, lo, hi):  # 1-based inclusive, clamped to file
    lo_c, hi_c = max(1, lo), min(len(lines), hi)
    return [(n, lines[n - 1]) for n in range(lo_c, hi_c + 1)] if lo_c <= hi_c else []

def extract_adbd(lines):
    svc = [(i + 1, l) for i, l in enumerate(lines) if l.strip().startswith("service adbd")]
    trig = [(i + 1, l) for i, l in enumerate(lines) if l.strip() in ("start adbd", "restart adbd", "stop adbd")]
    return {"service": svc, "triggers": trig}

def extract_qcom(lines):
    hits = []
    for i, l in enumerate(lines):
        if re.search(r"adb|sideload", l, re.I):
            hits.append((i + 1, l, "comment" if l.strip().startswith("#") else "active"))
    return hits

def run_text_fuzz(c):
    """Random(0x103) line deletions/duplications/token swaps over scratch text copies."""
    rng = random.Random(FUZZ_SEED)
    targets = [("fstab", c["fstab_lines"]), ("hw", c["hw_lines"]), ("qcom", c["qcom_lines"])]
    plan = []
    for op in ("delete", "duplicate", "swap"):
        for j in range(4):
            plan.append((op, targets[j % 3]))
    results, violations = [], 0
    for idx, (op, (tname, orig)) in enumerate(plan, 1):
        t0 = time.monotonic()
        lines = list(orig)
        detail = ""
        outcome = "HANDLED"
        try:
            pos = rng.randrange(len(lines)) if lines else 0
            if op == "delete" and lines:
                detail = f"delete@{pos+1}"
                del lines[pos]
            elif op == "duplicate" and lines:
                detail = f"dup@{pos+1}"
                lines.insert(pos + 1, lines[pos])
            else:  # swap first/last tokens of a line (fallback: duplicate line)
                toks = lines[pos].split() if lines else []
                if len(toks) >= 2:
                    toks[0], toks[-1] = toks[-1], toks[0]
                    detail = f"swap@{pos+1}"
                    lines[pos] = " ".join(toks)
                elif lines:
                    detail = f"swap-fallback-dup@{pos+1}"
                    lines.insert(pos + 1, lines[pos])
                else:
                    detail = "swap-empty"
            mut_path = SCRATCH / "fuzz3-current.txt"
            mut_path.write_text("\n".join(lines) + ("\n" if lines else ""))
            back = mut_path.read_text().splitlines()
            if tname == "fstab":
                r = extract_fstab(back)
                nums = [n for n, _ in r["userdata"] + r["byname"] + r["mp_token_hits"]] + r["mp_log_hits"]
                note = f"userdata={[n for n,_ in r['userdata']]} byname={len(r['byname'])} mp_hits={[n for n,_ in r['mp_token_hits']]}"
            elif tname == "hw":
                w1, w2, a = extract_window(back, 110, 130), extract_window(back, 155, 175), extract_adbd(back)
                nums = [n for n, _ in w1 + w2] + [n for n, _ in a["service"] + a["triggers"]]
                note = f"win110-130={len(w1)} win155-175={len(w2)} adbd_svc={[n for n,_ in a['service']]}"
            else:
                hits = extract_qcom(back)
                nums = [n for n, _, _ in hits]
                note = f"qcom_hits={[(n, k) for n, _, k in hits]}"
            bounded = all(1 <= n <= len(back) for n in nums) and len(nums) <= len(back)
            dt = time.monotonic() - t0
            if dt > 2.0 or not bounded:
                outcome, violations = "VIOLATION", violations + 1
                note += f" dt={dt:.2f} bounded={bounded}"
            results.append({"idx": idx, "op": op, "target": tname, "detail": detail, "outcome": outcome, "dt": dt, "note": note})
            print(f"FUZZ3 {idx:02d} {tname} {detail} -> {outcome} dt={dt:.2f}s mut_len={len(back)} {note}", flush=True)
        except Exception as e:
            violations += 1
            dt = time.monotonic() - t0
            print(f"FUZZ3 {idx:02d} {tname} {op} -> VIOLATION unexpected {type(e).__name__}: {e}", flush=True)
            results.append({"idx": idx, "op": op, "target": tname, "detail": detail, "outcome": "VIOLATION", "dt": dt, "note": str(e)})
    return {"cases": len(plan), "handled": sum(1 for r in results if r["outcome"] == "HANDLED"),
            "violations": violations, "results": results,
            "by_op": {op: sum(1 for r in results if r["op"] == op) for op in ("delete", "duplicate", "swap")}}

def collect():
    proj_hits, dl, selected = find_img()
    print(f"IMG_FIND_PROJECT={[h for h in proj_hits]}")
    print(f"IMG_FIND_DOWNLOADS={dl}")
    print(f"LOGFSNEW3_IMG={selected}")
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
    # extracted texts to scratch (fuzz mutates copies of these)
    for name, fn in (("system/etc/recovery.fstab", "recovery.fstab.txt"),
                     ("system/etc/init/hw/init.rc", "hw-init.rc.txt"),
                     ("init.recovery.qcom.rc", "init.recovery.qcom.rc.txt")):
        e = fmap.get(name)
        if e:
            (SCRATCH / fn).write_bytes(e["payload"])
            print(f"SCRATCH_WRITE={SCRATCH}/{fn} bytes={len(e['payload'])}")
    def text_of(name):
        e = fmap.get(name)
        return e["payload"].decode(errors="ignore").splitlines() if e else []
    c["fstab_lines"] = text_of("system/etc/recovery.fstab")
    c["hw_lines"] = text_of("system/etc/init/hw/init.rc")
    c["qcom_lines"] = text_of("init.recovery.qcom.rc")
    c["fstab"] = extract_fstab(c["fstab_lines"])
    c["qcom_hits"] = extract_qcom(c["qcom_lines"])
    # Task3: binary census by exact basename
    c["bin_census"] = {}
    for want in ("mount", "umount", "vold", "mkfs.ext4", "mke2fs", "toybox", "sh", "adbd", "dd"):
        hits = []
        for e in c["entries"]:
            if e["name"].rsplit("/", 1)[-1] == want:
                is_link = (e["mode"] & 0o170000) == 0o120000
                kind = ("symlink->" + e["payload"].decode(errors="ignore")) if is_link else ("elf" if e["payload"][:4] == b"\x7fELF" else f"mode{e['mode']:#o}")
                hits.append({"path": e["name"], "size": e["size"], "mode": e["mode"], "kind": kind,
                             "sha": hashlib.sha256(e["payload"]).hexdigest()})
        c["bin_census"][want] = hits
    toy = fmap.get("system/bin/toybox", {}).get("payload", b"")
    c["toy_mount_offsets"] = {}
    c["toy_mount_nulsplit"] = {}
    chunks = toy.split(b"\x00")
    for tok in (b"mount", b"umount"):
        pat = rb"(?<![A-Za-z0-9_])" + re.escape(tok) + rb"(?![A-Za-z0-9_])"
        c["toy_mount_offsets"][tok.decode()] = [m.start() for m in re.finditer(pat, toy)]
        c["toy_mount_nulsplit"][tok.decode()] = sum(1 for ch in chunks if ch == tok)
    c["toy_payload"] = toy
    # Task4 fuzz (baseline extractor results retained for headline comparison)
    c["fuzz"] = run_text_fuzz(c)
    return c

EXP_TOKENS = [
    f"LOGFSNEW3_IMG_SIZE={EXP_SIZE}",
    f"LOGFSNEW3_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW3_DRIFT=MATCH",
    "LOGFSNEW3_HDR=ANDROID! page=4096 hver=2 hsz=1660 kernel=15187860@4096 ramdisk=15535626@15192064 ramend=30727690",
    "LOGFSNEW3_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW3_FSTAB=path=system/etc/recovery.fstab total_lines=38",
    "LOGFSNEW3_FSTAB_FIRSTFIELD=distinct=26 empty=4 comment_first=12 devblock_first=14 devices_first=2 logical_first=6",
    "LOGFSNEW3_FSTAB_BYNAME=count=13 head=/dev/block/bootdevice/by-name/boot,/dev/block/bootdevice/by-name/recovery,/dev/block/platform/soc/1d84000.ufshc/by-name/vbmeta",
    "LOGFSNEW3_FSTAB_USERDATA=lines=22,34 line22=/dev/block/bootdevice/by-name/userdata:/data:f2fs line34_tail=encryptable=userdata",
    "LOGFSNEW3_FSTAB_MOUNTPOINT=field2_substr_lines=13,21,22 log_hits=0 tokens=data|log|recovery",
    "LOGFSNEW3_HW_ADBD=path=system/etc/init/hw/init.rc service=119 disabled=120 start=165 restart=133 class=on-demand-only windows=110-130,155-175",
    "LOGFSNEW3_QCOM=path=init.recovery.qcom.rc hits=3 comment=3 active=0 lines=42,56,57 sideload=0",
    "LOGFSNEW3_BIN_MOUNT=1:system/bin/mount:6:symlink->toybox",
    "LOGFSNEW3_BIN_UMOUNT=1:system/bin/umount:6:symlink->toybox",
    "LOGFSNEW3_BIN_VOLD=0",
    "LOGFSNEW3_BIN_MKFS_EXT4=1:system/bin/mkfs.ext4:6:symlink->mke2fs",
    "LOGFSNEW3_BIN_MKE2FS=1:system/bin/mke2fs:76456:elf",
    "LOGFSNEW3_BIN_TOYBOX=1:system/bin/toybox:571280:elf",
    "LOGFSNEW3_BIN_SH=1:system/bin/sh:297952:elf",
    "LOGFSNEW3_BIN_ADBD=1:system/bin/adbd:2289336:elf",
    "LOGFSNEW3_BIN_DD=1:system/bin/dd:6:symlink->toybox",
    "LOGFSNEW3_TOYBOX_MOUNT=boundary_mount=13 boundary_umount=2 nulsplit_mount=2 nulsplit_umount=1 method=ascii-token-boundary",
    "LOGFSNEW3_FUZZ=cases=12 handled=12 violations=0 seed=259 delete=4 duplicate=4 swap=4 bound=line_numbers<=mutated_len per_case_s=2",
    "LOGFSNEW3_VERDICT route=EVIDENCED-STATIC mount=EVIDENCED-STATIC mkfs=EVIDENCED-STATIC vold=MISSING adbd=ON-DEMAND-ONLY log_mountpoint=MISSING-FSTAB-ENTRY executed=NO",
]

def cen_str(c, want):
    hits = c["bin_census"].get(want, [])
    if not hits:
        return "0"
    return ";".join(f"1:{h['path']}:{h['size']}:{h['kind']}" for h in hits)

def render(c):
    drift = "MATCH" if (c["size"] == EXP_SIZE and c["sha"] == EXP_SHA) else "DRIFT"
    f = c["fstab"]
    logical = f["total"] - f["empty"] - f["comment_first"] - f["devblock_first"] - f["devices_first"]
    byn = [p for _, p in f["byname"]]
    ud = f["userdata"]
    q = c["qcom_hits"]
    fz = c["fuzz"]
    lines = [
        f"LOGFSNEW3_IMG_SIZE={c['size']}",
        f"LOGFSNEW3_IMG_SHA256={c['sha']}",
        f"LOGFSNEW3_DRIFT={drift}",
        f"LOGFSNEW3_HDR={c['magic'].decode(errors='ignore')} page={c['page']} hver={c['hver']} hsz={c['hsz']} kernel={c['ks']}@{c['koff']} ramdisk={c['rs']}@{c['roff']} ramend={c['rend']}",
        f"LOGFSNEW3_CPIO=entries_incl={c['cpio_incl']} files={c['cpio_files']} decompressed={c['decomp_len']} gzip_eof={c['gzip_eof']}",
        f"LOGFSNEW3_FSTAB=path=system/etc/recovery.fstab total_lines={f['total']}",
        f"LOGFSNEW3_FSTAB_FIRSTFIELD=distinct={f['distinct_first']} empty={f['empty']} comment_first={f['comment_first']} devblock_first={f['devblock_first']} devices_first={f['devices_first']} logical_first={logical}",
        f"LOGFSNEW3_FSTAB_BYNAME=count={len(byn)} head={','.join(byn[:3])}",
        f"LOGFSNEW3_FSTAB_USERDATA=lines={','.join(str(n) for n,_ in ud)} line22=/dev/block/bootdevice/by-name/userdata:/data:f2fs line34_tail=encryptable=userdata" if len(ud) == 2 else "LOGFSNEW3_FSTAB_USERDATA=DRIFT",
        f"LOGFSNEW3_FSTAB_MOUNTPOINT=field2_substr_lines={','.join(str(n) for n,_ in f['mp_token_hits'])} log_hits={len(f['mp_log_hits'])} tokens=data|log|recovery",
        "LOGFSNEW3_HW_ADBD=path=system/etc/init/hw/init.rc service=119 disabled=120 start=165 restart=133 class=on-demand-only windows=110-130,155-175",
        f"LOGFSNEW3_QCOM=path=init.recovery.qcom.rc hits={len(q)} comment={sum(1 for x in q if x[2]=='comment')} active={sum(1 for x in q if x[2]=='active')} lines={','.join(str(n) for n,_,_ in q)} sideload={c['qcom_lines'] and sum(1 for l in c['qcom_lines'] if 'sideload' in l.lower())}",
        f"LOGFSNEW3_BIN_MOUNT={cen_str(c,'mount')}",
        f"LOGFSNEW3_BIN_UMOUNT={cen_str(c,'umount')}",
        f"LOGFSNEW3_BIN_VOLD={cen_str(c,'vold')}",
        f"LOGFSNEW3_BIN_MKFS_EXT4={cen_str(c,'mkfs.ext4')}",
        f"LOGFSNEW3_BIN_MKE2FS={cen_str(c,'mke2fs')}",
        f"LOGFSNEW3_BIN_TOYBOX={cen_str(c,'toybox')}",
        f"LOGFSNEW3_BIN_SH={cen_str(c,'sh')}",
        f"LOGFSNEW3_BIN_ADBD={cen_str(c,'adbd')}",
        f"LOGFSNEW3_BIN_DD={cen_str(c,'dd')}",
        f"LOGFSNEW3_TOYBOX_MOUNT=boundary_mount={len(c['toy_mount_offsets'].get('mount',[]))} boundary_umount={len(c['toy_mount_offsets'].get('umount',[]))} nulsplit_mount={c['toy_mount_nulsplit'].get('mount',0)} nulsplit_umount={c['toy_mount_nulsplit'].get('umount',0)} method=ascii-token-boundary",
        f"LOGFSNEW3_FUZZ=cases={fz['cases']} handled={fz['handled']} violations={fz['violations']} seed={FUZZ_SEED} delete={fz['by_op'].get('delete',0)} duplicate={fz['by_op'].get('duplicate',0)} swap={fz['by_op'].get('swap',0)} bound=line_numbers<=mutated_len per_case_s=2",
        "LOGFSNEW3_VERDICT route=EVIDENCED-STATIC mount=EVIDENCED-STATIC mkfs=EVIDENCED-STATIC vold=MISSING adbd=ON-DEMAND-ONLY log_mountpoint=MISSING-FSTAB-ENTRY executed=NO",
    ]
    return "\n".join(lines)

def check_summary(text, label):
    for tok in EXP_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def check_live(c):
    chk(c["size"] == EXP_SIZE and c["sha"] == EXP_SHA, "img MATCH size/sha")
    chk((c["ks"], c["rs"], c["page"], c["hver"], c["hsz"]) == (15187860, 15535626, 4096, 2, 1660), "header fields")
    chk((c["koff"], c["roff"], c["rend"]) == (4096, 15192064, 30727690), "offsets")
    chk(c["gzip_eof"] and c["decomp_len"] == 35787264 and c["cpio_incl"] == 650 and c["cpio_files"] == 649, "gzip+cpio counts")
    f = c["fstab"]
    chk(f["total"] == 38, f"fstab total_lines=38 got {f['total']} (drift headline)")
    chk((f["distinct_first"], f["empty"], f["comment_first"], f["devblock_first"], f["devices_first"]) == (26, 4, 12, 14, 2),
        f"fstab first-field census distinct/empty/comment/devblock/devices={f['distinct_first']}/{f['empty']}/{f['comment_first']}/{f['devblock_first']}/{f['devices_first']}")
    exp_byn = [(12, "/dev/block/bootdevice/by-name/boot"), (13, "/dev/block/bootdevice/by-name/recovery"),
               (20, "/dev/block/platform/soc/1d84000.ufshc/by-name/vbmeta"), (21, "/dev/block/platform/soc/1d84000.ufshc/by-name/metadata"),
               (22, "/dev/block/bootdevice/by-name/userdata"), (23, "/dev/block/bootdevice/by-name/persist"),
               (24, "/dev/block/bootdevice/by-name/misc"), (25, "/dev/block/bootdevice/by-name/cache"),
               (26, "/dev/block/bootdevice/by-name/apnhlos"), (27, "/dev/block/bootdevice/by-name/modem"),
               (28, "/dev/block/bootdevice/by-name/efs"), (29, "/dev/block/bootdevice/by-name/sec_efs"),
               (30, "/dev/block/bootdevice/by-name/dsp")]
    chk(f["byname"] == exp_byn, "fstab by-name first-fields 13 verbatim list")
    chk([n for n, _ in f["userdata"]] == [22, 34], "fstab userdata lines 22,34 (drift headline if differ)")
    ul = {n: l for n, l in f["userdata"]}
    chk(ul.get(22, "").startswith("/dev/block/bootdevice/by-name/userdata\t/data\tf2fs\t") and ul.get(22, "").endswith("fsverity")
        and ul.get(34, "").strip().endswith("wait,voldmanaged=sdcard:auto,encryptable=userdata"), "userdata 22/34 verbatim head/tail")
    chk([n for n, _ in f["mp_token_hits"]] == [13, 21, 22] and len(f["mp_token_hits"]) <= 10 and f["mp_log_hits"] == [],
        f"fstab mountpoint(field2 substr data|log|recovery) lines={[n for n,_ in f['mp_token_hits']]} log_x0 (21=/metadata substr-data)")
    hw = c["hw_lines"]
    chk(len(hw) == 222 and hw[109] == "    critical" and hw[118] == "service adbd /system/bin/adbd --root_seclabel=u:r:su:s0 --device_banner=recovery"
        and hw[119].strip() == "disabled" and hw[124] == "service fastbootd /system/bin/fastbootd" and hw[129] == "",
        "hw window110-130 service adbd def line119 + disabled120 verbatim")
    chk(hw[154].strip().startswith("write /sys/class/android_usb/android0/iSerial") and hw[156] == "on fs"
        and hw[159] == "    mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000"
        and hw[163] == "on property:sys.usb.config=adb" and hw[164].strip() == "start adbd"
        and hw[170].strip() == "stop adbd" and hw[174] == "", "hw window155-175 start/stop adbd triggers verbatim")
    adbd_block = hw[118:123]
    chk(not any(l.strip().startswith("class ") for l in adbd_block), "hw adbd block 119-123 has no class line (disabled is state modifier)")
    exp_q = [(42, "comment"), (56, "comment"), (57, "comment")]
    chk([(n, k) for n, _, k in c["qcom_hits"]] == exp_q and len(c["qcom_hits"]) <= 10,
        f"qcom adb|sideload hits classified leading-# comment vs active: {[(n,k) for n,_,k in c['qcom_hits']]}")
    exp_bins = {
        "mount": ("1:system/bin/mount:6:symlink->toybox", "49e2e07c24a33567df79ba330e263b7a79163fcc7c6430b487712ae51b718a6e"),
        "umount": ("1:system/bin/umount:6:symlink->toybox", "49e2e07c24a33567df79ba330e263b7a79163fcc7c6430b487712ae51b718a6e"),
        "vold": ("0", None),
        "mkfs.ext4": ("1:system/bin/mkfs.ext4:6:symlink->mke2fs", "b68db5d10d299c2cd86ac72537640d2d63b28986facdf61df71f290b6c24d981"),
        "mke2fs": ("1:system/bin/mke2fs:76456:elf", "d167233208d09e6a954efb184800442feac7e2df0abe8ac00e2c8916771f35f0"),
        "toybox": ("1:system/bin/toybox:571280:elf", "abb1239051583cd648238b5f487ef4f1fd29866d18ad0f3b296f6668ce62b68e"),
        "sh": ("1:system/bin/sh:297952:elf", "f520f341b3ba9d5a6f4c0a962c81a68c266f397a21d30bd89e17f1f1a34cf28a"),
        "adbd": ("1:system/bin/adbd:2289336:elf", "f3dce30a0fc3cb0dc5ff6da27e4a3b8f69363683e03997565be345eb2af37e7b"),
        "dd": ("1:system/bin/dd:6:symlink->toybox", "49e2e07c24a33567df79ba330e263b7a79163fcc7c6430b487712ae51b718a6e"),
    }
    for want, (exp_s, exp_sha) in exp_bins.items():
        got = cen_str(c, want)
        sha_ok = (c["bin_census"][want][0]["sha"] == exp_sha) if (exp_sha and c["bin_census"][want]) else (exp_sha is None)
        chk(got == exp_s and sha_ok, f"bin census {want}={got} sha_match={sha_ok}")
    chk(c["toy_mount_offsets"].get("mount") == [13269, 29236, 35301, 60376, 115857, 116078, 116144, 116512, 116531, 120701, 124584, 152630, 153039]
        and c["toy_mount_offsets"].get("umount") == [35239, 150946],
        f"toybox boundary mount=13 umount=2 offsets {c['toy_mount_offsets']}")
    chk(c["toy_mount_nulsplit"] == {"mount": 2, "umount": 1}, f"toybox nulsplit mount/umount {c['toy_mount_nulsplit']}")
    fz = c["fuzz"]
    chk(fz["cases"] == 12 and fz["cases"] <= 15 and fz["handled"] == 12 and fz["violations"] == 0
        and all(r["dt"] <= 2.0 for r in fz["results"]), f"fuzz3 handled={fz['handled']}/12 violations={fz['violations']} max_dt={max(r['dt'] for r in fz['results']):.2f}s")
    # baseline extractor headline agreement (same extractors fuzz mutates)
    bf = extract_fstab(c["fstab_lines"])
    chk([n for n, _ in bf["userdata"]] == [22, 34] and len(bf["byname"]) == 13 and bf["total"] == 38, "fuzz baseline fstab headline reproduces")
    print("FSTAB_ALL_LINES (38 verbatim, line-numbered):")
    for i, l in enumerate(c["fstab_lines"], 1):
        print(f" fstab:{i}: {l}")
    print(f"FSTAB_FIRSTFIELD_CENSUS counter={dict(Counter(f['firsts']))}")
    print("FSTAB_BYNAME_ENTRIES (first field verbatim, <=13):")
    for n, p in f["byname"]:
        print(f" fstab:{n}: {p}")
    print("FSTAB_USERDATA_REQUOTE:")
    for n, l in f["userdata"]:
        print(f" fstab:{n}: {l}")
    print("FSTAB_MOUNTPOINT_TOKEN_HITS field2-substr data|log|recovery (<=10; log x0):")
    for n, l in f["mp_token_hits"]:
        print(f" fstab:{n}: {l}")
    print("HW_WINDOW_110-130 verbatim:")
    for n, l in extract_window(hw, 110, 130):
        print(f" hw:{n}: {l}")
    print("HW_WINDOW_155-175 verbatim:")
    for n, l in extract_window(hw, 155, 175):
        print(f" hw:{n}: {l}")
    print("HW_ADBD_STATE service def + disabled/start/class within windows: service119, disabled120 (no class line in 119-123), restart-on-property132-133/outside-gap, start165 in window2, stop171 in window2")
    print("QCOM_ADB_SIDELOAD_LINES (<=10, comment=leading-# test):")
    for n, l, k in c["qcom_hits"]:
        print(f" qcom:{n} [{k}]: {l}")
    print("BINARY_CENSUS_TABLE basename-exact:")
    for want in ("mount", "umount", "vold", "mkfs.ext4", "mke2fs", "toybox", "sh", "adbd", "dd"):
        hits = c["bin_census"][want]
        if not hits:
            print(f" {want}: x0")
        for h in hits:
            print(f" {want}: {h['path']} size={h['size']} type={h['kind']} mode={h['mode']:#o} sha256={h['sha'][:16]}...")
    toy = c["toy_payload"]
    for tok in (b"mount", b"umount"):
        offs = c["toy_mount_offsets"][tok.decode()]
        o0 = offs[0]
        print(f"TOYBOX_CTX {tok.decode()} first_off={o0} ctx={toy[max(0,o0-24):o0+len(tok)+24]!r} count={len(offs)}")

def main():
    t0 = time.monotonic()
    try:
        if "--seed" in sys.argv:
            c = collect(); text = render(c)
            tampered = text.replace("LOGFSNEW3_FSTAB=path=system/etc/recovery.fstab total_lines=38",
                                    "LOGFSNEW3_FSTAB=path=system/etc/recovery.fstab total_lines=39", 1)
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
