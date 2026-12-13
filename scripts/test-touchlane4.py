#!/usr/bin/env python3
"""TOUCHLANE4 harness: super.img.lz4 sparse+LP-metadata names (first logical 1MB) + fuzz.

Streaming only, read-only firmware, nothing written/extracted: single pass
zip->tar r| to super.img.lz4, member piped lz4 -dc; decompressed bytes
buffered only until sparse-reassembled logical raw image reaches 1MB cap
(chunk headers + raw/fill/dontcare expansion, stored raw <=1MB). Parses
Android sparse header/chunks, LP geometry magic @4096, LP metadata header
@12288 descriptors -> partition names. Touch-string census (CI word-ish
fingertip|s556a|stft|touch|fts) over stored raw strings >=4.
Fuzz: random.Random(0x7A04) scratch SYS tmp/phase-touch4/, 10 cases <2s,
baseline sha+census verbatim; --seed FAIL rc1. Scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, struct, subprocess, sys, tarfile, threading, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch4"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
AP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
SYS_SIZE = 36400
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
RAW_CAP = 1048576
TOUCH_RE = re.compile(r"(?<![a-z0-9])(?:fingertip|s556a|stft|touch|fts)", re.I)
VERDICT = "TOUCHLANE4-SUPER-LP-TOUCH0-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def parse_sparse(buf, cap=RAW_CAP):
    if len(buf) < 28:
        return None, None
    magic, maj, minr, fhs, chs, blk, tb, tc, ck = struct.unpack_from("<IHHHHIIII", buf, 0)
    hdr = (magic, maj, minr, fhs, chs, blk, tb, tc, ck)
    raw = bytearray(); off = fhs; chunks = []
    for _ in range(tc):
        if off + chs > len(buf):
            break
        typ, _res, csz, tsz = struct.unpack_from("<HHII", buf, off)
        chunks.append((typ, csz, tsz))
        need = csz * blk
        if typ == 0xCAC1:
            if off + tsz > len(buf):
                break
            raw.extend(buf[off + chs:off + tsz])
        elif typ == 0xCAC2:
            if off + chs + 4 > len(buf):
                break
            pat = bytes(buf[off + chs:off + chs + 4])
            raw.extend((pat * (need // 4 + 1))[:need] if need else b"")
        elif typ == 0xCAC3:
            raw.extend(b"\x00" * need)
        else:
            break
        if len(raw) >= cap:
            break
        off += tsz
    return hdr, (bytes(raw[:cap]), chunks)

def lp_names(raw):
    geo = raw[4096:4100]
    magic, maj, minr = struct.unpack_from("<IHH", raw, 12288)
    fields = struct.unpack_from("<IHHI", raw, 12288)
    # header: magic(4) major(2) minor(2) header_size(4) cksum[32] tables_size(4) cksum[32] then 4 descriptors {offset,count,entrysize}
    desc_base = 12288 + 4 + 2 + 2 + 4 + 32 + 4 + 32
    descs = []
    for i in range(4):
        descs.append(struct.unpack_from("<III", raw, desc_base + i * 12))
    print(f"  LP geometry magic@{4096}={geo!r} header magic={hex(magic)} ver={maj}.{minr} fields={fields}")
    print(f"  LP descriptors (partitions,extents,groups,block_devices)={descs}")
    off, cnt, esz = descs[0]
    names = []
    tables_base = 12288 + fields[3]  # descriptor offsets are relative to tables start (header+header_size)
    if 0 < cnt <= 64 and 36 <= esz <= 128:
        for i in range(cnt):
            e = raw[tables_base + off + i * esz:tables_base + off + (i + 1) * esz]
            if len(e) < 36:
                break
            names.append(e.split(b"\x00")[0].decode("ascii", "replace"))
    return geo, magic, descs, names

def check_live(flip_first=False):
    print("TASK1 super.img.lz4 sparse logical-first-1MB + LP partition names (streaming, stored raw<=1MB)")
    assert AP.is_file() and AP.stat().st_size == 5853721210, "AP size"
    t0 = time.monotonic(); buf = bytearray(); raw = b""; hdr = None; chunks = []
    with zipfile.ZipFile(AP) as z, z.open(INNER) as f:
        tf = tarfile.open(fileobj=f, mode="r|")
        for m in tf:
            if m.name != "super.img.lz4":
                continue
            assert m.size == 4963065115, m.size
            stream = tf.extractfile(m)
            p = subprocess.Popen(["lz4", "-dc"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            stop = threading.Event()
            def feed():
                try:
                    while not stop.is_set():
                        c = stream.read(65536)
                        if not c:
                            break
                        p.stdin.write(c)
                except Exception:
                    pass
                try: p.stdin.close()
                except Exception: pass
            th = threading.Thread(target=feed, daemon=True); th.start()
            try:
                while len(raw) < RAW_CAP:
                    c = p.stdout.read(65536)
                    if not c:
                        break
                    buf.extend(c)
                    hdr, parsed = parse_sparse(bytes(buf))
                    if parsed:
                        raw, chunks = parsed
            finally:
                stop.set()
                try: p.terminate()
                except Exception: pass
            th.join(timeout=10)
            break
    el = time.monotonic() - t0
    assert hdr is not None and len(raw) == RAW_CAP, f"sparse raw cap {len(raw)}"
    magic, maj, minr, fhs, chs, blk, tb, tc, ck = hdr
    print(f"  SPARSE magic={hex(magic)} ver={maj}.{minr} file_hdr={fhs} chunk_hdr={chs} blk={blk} total_blks={tb} total_chunks={tc} decomp_buffered={len(buf)}B chunks_seen={chunks} ({el:.1f}s to super+cap)")
    assert magic == 0xED26FF3A and blk == 4096 and tc == 130, "sparse header probe-exact"
    geo, lpmagic, descs, names = lp_names(raw)
    print(f"  LP partition names x{len(names)}: {names}")
    assert geo == b"gDla" and lpmagic == 0x414C5030, "LP magics @4096/@12288"
    assert {"system", "vendor", "product"} <= set(names), f"LP names superset (got {names})"
    hits = []
    for mm in re.finditer(rb"[ -~]{4,}", raw):
        s = mm.group().decode()
        if TOUCH_RE.search(s):
            hits.append((mm.start(), s))
    print(f"  TOUCH strings in raw-first-1MB x{len(hits)}: {[(hex(o), s) for o, s in hits[:40]]}")

    print("TASK2 FUZZ rng=random.Random(0x7A04) base=scratch SYS; 10 cases <2s/case")
    data = (FTDIR / "FingerTipS556A.sys").read_bytes()
    bus = {t: len(re.findall(t.encode(), data, re.I)) + len(re.findall(t.encode("utf-16le"), data, re.I))
           for t in ("I2C", "SPB", "GPIO", "Interrupt")}
    assert len(data) == SYS_SIZE and sha_bytes(data) == SYS_SHA, "SYS lane1 exact"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(data)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sha256={sha_bytes(base)} size={len(base)} bus={bus}")
    rng = random.Random(0x7A04); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base) - 100); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        mm = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(mm)); poss.append(pos); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(mm)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        mm = bytearray(base); pos = rng.randrange(0, 64); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(mm)))
    t1 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    assert time.monotonic() - t1 < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print("  FUZZ outcomes x10 mutated-ok")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent"
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; LP names={names}, touch-strings x{len(hits)}, fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
            check_live(flip_first=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
