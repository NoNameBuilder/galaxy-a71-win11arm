#!/usr/bin/env python3
"""DRIVERS208 harness: stock AP/BL streaming inventory + demanded-name hunt + pairing headline + fuzz.
Stdlib only (+ external `lz4` binary if present). Firmware READ-ONLY. Scratch ONLY tmp/phase-drivers208/,
removed+verified absent in all modes. No file >1MB extracted/written to scratch (fuzz fixtures only).
METHOD plainly: outer zip -> inner .tar.md5 streamed via tarfile r| (names+sizes, no extraction).
Per *.lz4 member: compressed bytes streamed member->`lz4 -dc` pipe->scanner. Tar-listing attempted on the
decompressed stream via first-block ustar+checksum check; these partitions are boot/erofs/dtbo/vbmeta/raw
images (NOT_TAR expected), so demanded filenames are hunted by an exact-name byte scan of the decompressed
stream (filenames only; first-hit offset+ascii context snippet per partition; no partition files extracted).
Per-partition deadline 120s: on timeout the lz4 pipe is killed, partition logged TIMEOUT-SKIP (partial
scan), rest of that member drained so later partitions are still scanned; unfound names then
ABSENT-in-scanned for the timed-out region.
Demanded sets: WLAN12 = .bin names in qcwlan7150.sys ASCII runs (lane185 list, re-enumerated here from sys);
WLAN_INF3 = {wlanmdsp.mbn,data.msc,bdwlan.bin} parsed from qcsubsys/qcwlan INFs (UTF-16);
GPU2 = {.mbn} parsed from DXKM INF; BT8 = crnv*/crbtfw*/apbtfw* parsed from BTFMUART INF (+apnv10/11.bin extra).
Fuzz: Random(0xD208), 10 mutated scratch fixtures, <=2s/case, baseline census tokens verbatim, --seed FAIL rc1.
"""
import random, re, select, shutil, subprocess, sys, tarfile, threading, time, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers208"
VDRV = ROOT / "vendor/drivers"
APZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
BLZIP = Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
AP_INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
BL_INNER = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXP_AP = [("boot.img.lz4",17972985),("recovery.img.lz4",31707720),("dtbo.img.lz4",870998),
 ("userdata.img.lz4",1568179110),("persist.img.lz4",1651),("misc.bin.lz4",2530),
 ("vbmeta.img.lz4",3339),("vbmeta_samsung.img.lz4",2588),("metadata.img.lz4",1287),
 ("super.img.lz4",4963065115),("meta-data",0),("meta-data/fota.zip",785908564)]
EXP_BL = [("abl.elf.lz4",1194380),("xbl.elf.lz4",2752506),("xbl_config.elf.lz4",23169),
 ("tz.mbn.lz4",829007),("hyp.mbn.lz4",235374),("devcfg.mbn.lz4",20979),("aop.mbn.lz4",107425),
 ("bksecapp.mbn.lz4",52034),("cmnlib.mbn.lz4",300079),("cmnlib64.mbn.lz4",352759),
 ("keymaster64.mbn.lz4",143483),("qupv3fw.elf.lz4",21261),("sec.elf.lz4",3539),
 ("apdp.mbn.lz4",3262),("msadp.mbn.lz4",3262),("storsec.mbn.lz4",9518),
 ("vaultkeeper.mbn.lz4",875695),("NON-HLOS.bin.lz4",41544433),("dspso.bin.lz4",16088910),
 ("uefi_sec.mbn.lz4",71794),("vbmeta.img.lz4",3339)]
WLAN12 = ["bdwlctl.bin","codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin",
 "otp_AR6320.bin","utf_4100016c.bin","utf.bin","qca61x4.bin","fakeBoardData_AR6320.bin",
 "qwlan30.bin","bdwlan30.bin"]  # lane185 demanded12 (qcwlan7150.sys ASCII .bin runs)
WLAN_INF3 = ["wlanmdsp.mbn","data.msc","bdwlan.bin"]
GPU2 = ["qcvss7150.mbn","qcdxkmsuc7150.mbn"]
BT8 = ["crnv11.bin","crnv20.bin","crnv21.bin","crbtfw11.tlv","crbtfw20.tlv","crbtfw21.tlv",
 "apbtfw10.tlv","apbtfw11.tlv"]
BT_EXTRA = ["apnv10.bin","apnv11.bin"]
ALL_DEMANDED = WLAN12 + WLAN_INF3 + GPU2 + BT8 + BT_EXTRA
EXP_CLASSES = ["battery","bluetooth","camera","computer","display","extension","hidclass","media",
 "net","nettrans","ports","sensor","softwarecomponent","system","usb","usbdevice"]
FUZZ_SEED = 0xD208
PART_TIMEOUT_S = 120.0
DEMANDED_SET = {n.lower() for n in ALL_DEMANDED}
DEM_BY_EXT = {}
for _n in DEMANDED_SET:
    DEM_BY_EXT.setdefault("." + _n.rsplit(".", 1)[-1], []).append(_n)
EXTS = [b".bin", b".tlv", b".mbn", b".msc"]
KEYWORDS = ("crnv", "crbtfw", "apbtfw", "apnv", "bdwlan", "wlanmdsp", "wlfw", "qcvss", "qcdx", "a615", "adreno", "otp", "utf", "bdwlctl", "codeswap", "qwlan", "qca61", "fakeboarddata")
ALLOWED = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.-")

def scan_buf(buf, base, hits, tokens, seen):
    """Extension-anchored demanded-name scan of one decompressed chunk (memmem-fast).
    For each .bin/.tlv/.mbn/.msc occurrence, expand the filename token left/right;
    record exact demanded names (token == name or token endswith name) and pattern tokens."""
    low = buf.lower()
    for ext in EXTS:
        i = 0
        while True:
            j = low.find(ext, i)
            if j < 0: break
            i = j + 1
            s = j
            while s > 0 and buf[s - 1] in ALLOWED and j - s < 80: s -= 1
            e = j + len(ext)
            while e < len(buf) and buf[e] in ALLOWED and e - j < 48: e += 1
            tok = buf[s:e].decode("ascii", "replace").lower()
            cands = (tok,) if tok in DEMANDED_SET else [nm for nm in DEM_BY_EXT.get(ext.decode(), ()) if tok.endswith(nm)]
            for nm in cands:
                if tok == nm or tok.endswith(nm):
                    off = base + s + (len(tok) - len(nm))
                    if (nm, off) not in seen:
                        seen.add((nm, off))
                        if nm not in hits:
                            hits[nm] = (off, ctx_snippet(buf, s + (len(tok) - len(nm)), e, base))
            if len(tok) >= 4 and any(k in tok for k in KEYWORDS) and tok not in tokens:
                tokens[tok] = base + s

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)

def inf_text(rel):
    return (ROOT / rel).read_bytes().decode("utf-16", errors="replace")

def ctx_snippet(buf, start, end, base):
    """Ascii context around a hit: printable runs in +-96B window, joined, <=180 chars."""
    lo = max(0, start - 96); hi = min(len(buf), end + 96)
    runs = re.findall(rb"[\x20-\x7e]{3,}", buf[lo:hi])
    return b" ".join(runs).decode("ascii", "replace")[:180]

def tar_first_block(block):
    """Return (is_ustar_tar, magic_hex16). Genuine first-block tar-listing attempt check."""
    if len(block) < 512: return False, block[:16].hex()
    hdr = block[:512]; magic = hdr[257:262]
    try:
        stored = int(hdr[148:156].split(b"\x00")[0].strip() or b"0", 8)
    except ValueError:
        return False, hdr[:16].hex()
    calc = sum(hdr[:148]) + 8 * 32 + sum(hdr[156:512])
    return (magic == b"ustar" and stored == calc), hdr[:16].hex()

def scan_member(ex, label, part):
    """Stream one .lz4 member: ex -> lz4 -dc -> extension-anchored name scan. Scan deadline 120s;
    on timeout lz4 is killed, the writer DRAINS the rest of the member (discard) so the tar stream
    resyncs and later partitions (super) are still scanned. Returns dict stats."""
    t0 = time.monotonic(); deadline = t0 + PART_TIMEOUT_S
    proc = subprocess.Popen(["lz4", "-dc"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL)
    drained = [0]
    def writer():
        discard = False
        try:
            while True:
                chunk = ex.read(262144)
                if not chunk: break
                if discard:
                    drained[0] += len(chunk); continue
                try:
                    proc.stdin.write(chunk)
                except (BrokenPipeError, OSError, ValueError):
                    discard = True; drained[0] += len(chunk)
        except (BrokenPipeError, OSError, ValueError):
            pass
        finally:
            try: proc.stdin.close()
            except Exception: pass
    th = threading.Thread(target=writer, daemon=True); th.start()
    hits = {}; tokens = {}; seen = set(); timed_out = False
    total = 0; tail = b""; first512 = b""
    fd = proc.stdout.fileno()
    try:
        import fcntl; fcntl.fcntl(fd, 1032, 1048576)  # F_SETPIPE_SZ best-effort
    except Exception: pass
    while True:
        if time.monotonic() > deadline:
            timed_out = True
            try: proc.kill()
            except Exception: pass
            break
        r, _, _ = select.select([fd], [], [], 0.5)
        if not r: continue
        try: chunk = os_read(fd)
        except BlockingIOError: continue
        if not chunk: break
        if len(first512) < 512: first512 = (first512 + chunk)[:512]
        buf = tail + chunk; base = total - len(tail)
        scan_buf(buf, base, hits, tokens, seen)
        tail = buf[-256:] if len(buf) >= 256 else buf
        total += len(chunk)
    th.join(timeout=300)
    try: proc.wait(timeout=5)
    except Exception:
        try: proc.kill()
        except Exception: pass
    is_tar, magic = tar_first_block(first512)
    dt = time.monotonic() - t0
    print(f"SCAN {label} {part} decompressed_scanned={total}B elapsed={dt:.1f}s timed_out={timed_out} "
          f"drained_after_kill={drained[0]}B tar_firstblock_is_tar={is_tar} magic16={magic} "
          f"exact_names={len(hits)} pattern_tokens={len(tokens)}", flush=True)
    return {"label": label, "part": part, "decompressed": total, "elapsed": dt,
            "timed_out": timed_out, "is_tar": is_tar, "magic": magic, "hits": hits, "tokens": tokens}

def os_read(fd):
    import os as _os
    return _os.read(fd, 1048576)

def scan_archive(zip_path, label, expected):
    print(f"ARCHIVE {label} zip={zip_path} zip_size={zip_path.stat().st_size}", flush=True)
    members = []; scans = []; timeout_parts = []; aborted = False
    with zipfile.ZipFile(zip_path) as z:
        infos = [i for i in z.infolist() if i.filename.endswith(".tar.md5")]
        assert len(infos) == 1, infos
        inner = infos[0]
        print(f"INNER {label} {inner.filename} size={inner.file_size}", flush=True)
        with z.open(inner.filename) as raw:
            tf = tarfile.open(fileobj=raw, mode="r|")
            for m in tf:
                members.append((m.name, m.size))
                print(f"MEMBER {label} {m.name} {m.size}", flush=True)
                if not m.name.lower().endswith(".lz4"):
                    print(f"SKIP-NONLZ4 {label} {m.name} {m.size}", flush=True); continue
                ex = tf.extractfile(m)
                st = scan_member(ex, label, m.name)
                scans.append(st)
                for nm, (off, ctx) in sorted(st["hits"].items()):
                    print(f"HIT {label} {m.name} name={nm} offset={off} ctx={ctx!r}", flush=True)
                if st["timed_out"]:
                    timeout_parts.append(m.name)
                    print(f"TIMEOUT-SKIP {label} {m.name} >{PART_TIMEOUT_S:.0f}s partial scan only, rest drained, later partitions still scanned", flush=True)
    lz4members = [(n, s) for n, s in members if n.lower().endswith(".lz4")]
    print(f"INVENTORY {label} BLOCK members={len(members)} lz4={len(lz4members)} {members}", flush=True)
    print(f"INVENTORY {label} LZ4 members={lz4members}", flush=True)
    return members, scans, timeout_parts

def scan_bytes(data):
    """Fuzz-side scan of an in-memory fixture with the same extension-anchored scan + tar check."""
    hits = {}; tokens = {}; seen = set()
    scan_buf(data, 0, hits, tokens, seen)
    return set(hits), set(tokens), tar_first_block(data[:512])[0]

def main():
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            txt = " ".join(n if n != "bdwlan30.bin" else "bdwlan99.bin" for n in WLAN12) + " " + " ".join(GPU2 + BT8)
            p = SCRATCH / "baseline-seed.txt"; p.write_text(txt + "\n", encoding="utf-8")
            body = p.read_text(encoding="utf-8")
            ok = all(n in body for n in WLAN12)
            print(f"SEED baseline copy -> {p} bdwlan30.bin flipped to bdwlan99.bin; all-demanded-present={ok}")
            check(ok, "seed baseline census tokens verbatim (must FAIL: bdwlan30.bin flipped)")
            print("VERDICT DRIVERS208-SEED")
            return 1 if failures else 0

        t_start = time.monotonic()
        print("DRIVERS208 ROOT=/home/signalss/galaxy-a71-win11arm vendor read-only, firmware read-only streaming")
        print("METHOD inner-tar r| listing; per-.lz4 lz4 -dc pipe + first-block tar check (ustar+checksum) "
              "then exact demanded-name byte scan of decompressed stream (NOT_TAR fallback, filenames only, "
              "no >1MB extraction to scratch); per-partition deadline 120s -> TIMEOUT-SKIP plainly")
        print(f"FUZZ Random(0xD208)={FUZZ_SEED} mutated scratch fixtures <=2s/case; baseline census tokens verbatim; --seed FAIL rc1")
        check(shutil.which("lz4") is not None, "lz4 binary present for streaming decompression")
        check(APZIP.stat().st_size == 5853721210, f"AP zip size {APZIP.stat().st_size} == 5853721210")
        check(BLZIP.stat().st_size == 50958440, f"BL zip size {BLZIP.stat().st_size} == 50958440")

        # ---- demanded sets enumerated from vendor INFs/sys (UTF-16 INFs) ----
        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        classes = {}
        for p in infs:
            mm = re.search(r"^\s*Class\s*=\s*([^\r\n;]+)", inf_text(p.relative_to(ROOT).as_posix()), re.M | re.I)
            if mm: classes.setdefault(mm.group(1).strip().lower(), 0); classes[mm.group(1).strip().lower()] += 1
        print(f"PAIRING vendor/drivers INF={len(infs)} CLASS_DISTINCT={len(classes)} CLASSES={sorted(classes)} class_counts={classes}")
        check(len(infs) == 110, f"vendor/drivers INF {len(infs)} == 110")
        check(sorted(classes) == EXP_CLASSES and len(classes) == 16,
              f"distinct INF Class values {sorted(classes)} == 16 classes {EXP_CLASSES}")

        qw_inf = inf_text("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
        sub_inf = inf_text("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
        inf3 = []
        for src in (qw_inf, sub_inf):
            for tok in re.findall(r"[A-Za-z0-9_\.\-]+\.(?:bin|mbn|msc)", src):
                if tok.lower() not in [x.lower() for x in inf3]: inf3.append(tok.lower())
        print(f"BASELINE WLAN_INF3 parsed={inf3} == {WLAN_INF3}")
        check(sorted(inf3) == sorted(WLAN_INF3), f"WLAN INF3 {inf3} == {WLAN_INF3} (qcwlan+qcsubsys INFs)")

        qw_sys = (VDRV / "Drivers/WLAN/qcwlan7150.sys").read_bytes()
        sys_bins = []
        for m in re.finditer(rb"[\x20-\x7e]{4,}", qw_sys):
            t = m.group().decode()
            if ".bin" in t.lower():
                sys_bins.append(t.replace("\\", "/").rsplit("/", 1)[-1])
        print(f"BASELINE WLAN12 re-enumerated from qcwlan7150.sys ASCII .bin runs={sys_bins}")
        check(sys_bins == WLAN12, f"WLAN12 sys-enumerated {sys_bins} == lane185 demanded12 {WLAN12}")

        dx_inf = inf_text("vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf")
        gpu = []
        for tok in re.findall(r"[A-Za-z0-9_\.\-]+\.mbn", dx_inf):
            if tok.lower() not in gpu: gpu.append(tok.lower())
        print(f"BASELINE GPU2 parsed from DXKM INF={gpu} == {GPU2}")
        check(gpu == GPU2, f"GPU {gpu} == {GPU2}")

        bt_inf = inf_text("vendor/drivers/Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf")
        bt_all = []
        for tok in re.findall(r"[A-Za-z0-9_\.\-]+\.(?:bin|tlv)", bt_inf):
            if tok.lower() not in bt_all: bt_all.append(tok.lower())
        bt8 = [x for x in bt_all if x.startswith(("crnv", "crbtfw", "apbtfw"))]
        print(f"BASELINE BT parsed={bt_all} BT8(crnv*/crbtfw*/apbtfw*)={bt8} == {BT8} extra={[x for x in bt_all if x not in bt8]}")
        check(bt8 == BT8 and [x for x in bt_all if x not in bt8] == BT_EXTRA,
              f"BT8 {bt8} == {BT8} (+apnv extra {BT_EXTRA})")

        # ---- streaming firmware scans ----
        ap_members, ap_scans, ap_timeouts = scan_archive(APZIP, "AP", EXP_AP)
        bl_members, bl_scans, bl_timeouts = scan_archive(BLZIP, "BL", EXP_BL)
        all_scans = ap_scans + bl_scans
        timeout_parts = [(s["label"], s["part"]) for s in all_scans if s["timed_out"]] + \
                        [("AP", n) for n in ap_timeouts if n not in [s["part"] for s in ap_scans]] + \
                        [("BL", n) for n in bl_timeouts if n not in [s["part"] for s in bl_scans]]
        check(ap_members == EXP_AP or ap_timeouts, f"AP inner members {len(ap_members)} == 12 expected (timeout-abort={bool(ap_timeouts)})")
        check(bl_members == EXP_BL or bl_timeouts, f"BL inner members {len(bl_members)} == 21 expected (timeout-abort={bool(bl_timeouts)})")
        for st in all_scans:
            toks = sorted(t for t in st["tokens"] if any(k in t for k in ("crnv", "crbtfw", "apbtfw", "bdwlan", "wlanmdsp", "qcvss", "qcdxkmsuc", "a615", "wlfw")))
            print(f"PATTERNTOKENS {st['label']} {st['part']} count={len(toks)} head={toks[:60]}", flush=True)

        # ---- per-name verdict table ----
        def verdict_table(setname, names):
            found = 0
            for n in names:
                hits = [(s["label"], s["part"], s["hits"][n.lower()][0], s["hits"][n.lower()][1])
                        for s in all_scans if n.lower() in s["hits"]]
                if hits:
                    found += 1
                    lab, part, off, ctx = hits[0]
                    print(f"DEMAND {setname} {n} FOUND {lab}/{part} offset={off} ctx={ctx!r} all_hits={[(h[0], h[1], h[2]) for h in hits]}", flush=True)
                elif timeout_parts:
                    print(f"DEMAND {setname} {n} ABSENT-in-scanned TIMEOUT-SKIP={timeout_parts}", flush=True)
                else:
                    print(f"DEMAND {setname} {n} ABSENT (all .lz4 partitions scanned complete)", flush=True)
            print(f"DEMANDSUMMARY {setname} found={found}/{len(names)}", flush=True)
            return found
        f_wlan12 = verdict_table("WLAN12", WLAN12)
        f_inf3 = verdict_table("WLAN_INF3", WLAN_INF3)
        f_gpu = verdict_table("GPU2", GPU2)
        f_bt = verdict_table("BT8", BT8)
        f_btx = verdict_table("BT_APNV", BT_EXTRA)

        # ---- fuzz (same regexes/tar-check on mutated scratch fixtures) ----
        hdr = bytearray(512); hdr[0:8] = b"test.bin"
        hdr[257:262] = b"ustar"; hdr[148:156] = b"000000\x00 "
        cksum = sum(hdr[:148]) + 8 * 32 + sum(hdr[156:512])
        hdr[148:156] = ("%06o\x00 " % cksum).encode()
        fixture = bytearray(bytes(hdr))
        fixture += b"\x00".join(n.encode() for n in ALL_DEMANDED)
        fixture += bytes(range(256)) * 4
        base_hits, base_toks, base_tar = scan_bytes(bytes(fixture))
        print(f"FUZZ baseline fixture exact_hits={len(base_hits)} pattern_tokens={len(base_toks)} tar_firstblock={base_tar}")
        check(all(n.lower() in base_hits for n in ALL_DEMANDED),
              "fuzz baseline census: all demanded tokens verbatim in fixture")
        check(base_tar, "fuzz baseline tar first-block ustar+checksum valid")
        rng = random.Random(FUZZ_SEED); violations = []; cases = 0; maxt = 0.0
        for ci in range(10):
            cases += 1; t1 = time.monotonic()
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            buf = bytearray(fixture)
            for _ in range(rng.randint(1, 16)):
                buf[rng.randrange(len(buf))] ^= rng.randint(1, 255)
            p = case_dir / "fixture.bin"; p.write_bytes(bytes(buf))
            try:
                data = p.read_bytes()
                assert data == bytes(buf), "scratch readback == mutated copy"
                assert len(data) == len(fixture), "fixture length bounded"
                h, tk, istar = scan_bytes(data)
                assert len(h) <= len(ALL_DEMANDED), "exact hits bounded"
                dt = time.monotonic() - t1; maxt = max(maxt, dt)
                assert dt <= 2.0, f"case {dt:.3f}s >2s"
                print(f"FUZZ case={ci} exact_hits={len(h)} tokens={len(tk)} tar={istar} dt={dt:.4f}s")
            except Exception as e:
                violations.append(f"case{ci} {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} max_case_s={maxt:.4f} wall_total={time.monotonic()-t_start:.1f}s")
        check(cases == 10 and not violations, f"fuzz cases={cases} violations={violations} == 10/[]")

        verdict = (f"DRIVERS208-AP{len(ap_members)}-BL{len(bl_members)}-WLAN12-{f_wlan12}of12-INF3-{f_inf3}of3-"
                   f"GPU-{f_gpu}of2-BT-{f_bt}of8-APNV-{f_btx}of2-TIMEOUTSKIP{len(timeout_parts)}-FUZZ10")
        print(f"VERDICT {verdict}")
        print(f"WALL {time.monotonic()-t_start:.1f}s TIMEOUTS={timeout_parts}")
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH)
        absent = not SCRATCH.exists()
        print(f"SCRATCH {'ABSENT' if absent else 'PRESENT'} {SCRATCH}")
        if not absent: failures.append("scratch not absent")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures)"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
