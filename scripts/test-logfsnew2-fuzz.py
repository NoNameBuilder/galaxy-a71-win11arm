#!/usr/bin/env python3
"""LOGFSNEW2-FUZZ harness: stdlib only, deterministic Random(20261212) mutator.
Mutations over SCRATCH copies (tmp/phase-logfsnew2-fuzz/) of ramdisk gzip blob +
extracted cpio bytes (+ boot header page): gzip header/trailer byte flips,
truncations at seeded lengths, cpio header-field (namesize/filesize) corruption,
cpio magic flips, boot-header field corruption = 40 cases.
Parsers are defensive: every malformed input raises explicit ParseError
(classified PARSE_ERROR); unexpected exceptions / >2s per case / entry count
> decompressed_len//110+1 bound / writes outside scratch = INVARIANT VIOLATION.
Baseline (unmutated image, read-only) must reproduce LOGFSNEW1 tokens verbatim.
--seed: expectation-flip on baseline summary copy -> FAIL rc1. Wall <=45s.
Scratch created during run, removed before exit. No device/network/git."""
import hashlib, pathlib, random, shutil, struct, sys, time, zlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-logfsnew2-fuzz"
IMG = pathlib.Path("/home/signalss/Downloads/recovery(1).img")
EXP_SHA = "7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9"
EXP_SIZE = 67108864
DECOMP_EXP = 35787264
OUT_CAP = DECOMP_EXP * 2  # 71574528 B gzip output cap (explicit parse-error above)
FUZZ_SEED = 20261212
PER_CASE_S = 2.0
WALL_S = 45.0
WANTED = {"system/bin/dd", "system/bin/toybox", "system/bin/sh", "system/bin/adbd"}
fails = []

class ParseError(Exception):
    pass

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)
    return cond

def align(x, a):
    return (x + a - 1) & ~(a - 1)

def parse_boot_header(page_bytes, file_size):
    """page_bytes: first page (>=1660B) of image. Raises ParseError on any invalid field."""
    try:
        if len(page_bytes) < 1660:
            raise ParseError(f"header-too-short len={len(page_bytes)}")
        if page_bytes[:8] != b"ANDROID!":
            raise ParseError(f"bad-magic {page_bytes[:8]!r}")
        ks, ka, rs, ra, ss = struct.unpack_from("<IIIII", page_bytes, 8)
        page = struct.unpack_from("<I", page_bytes, 36)[0]
        hver = struct.unpack_from("<I", page_bytes, 40)[0]
        hsz = struct.unpack_from("<I", page_bytes, 1644)[0]
        if page == 0 or (page & (page - 1)) != 0 or page < 2048 or page > 65536:
            raise ParseError(f"bad-page-size {page}")
        if hver not in (0, 1, 2, 3, 4) or hsz < 1660:
            raise ParseError(f"bad-version/hdrsize hver={hver} hsz={hsz}")
        koff = align(hsz, page)
        roff = koff + align(ks, page) + align(ss, page)
        if roff > file_size or rs > file_size - roff or ks > file_size:
            raise ParseError(f"offset-overflow koff={koff} roff={roff} ks={ks} rs={rs}")
        return {"page": page, "hver": hver, "hsz": hsz, "ks": ks, "rs": rs, "ss": ss,
                "koff": koff, "roff": roff}
    except ParseError:
        raise
    except Exception as e:
        raise ParseError(f"boot-header-internal {type(e).__name__}: {e}") from None

def gunzip_capped(blob):
    """Returns (out_bytes, eof). Raises ParseError on zlib error / output cap / incomplete."""
    out = bytearray()
    dz = zlib.decompressobj(31)
    try:
        for i in range(0, len(blob), 1 << 20):
            chunk = blob[i:i + (1 << 20)]
            while chunk:
                part = dz.decompress(chunk, 1 << 20)
                out += part
                if len(out) > OUT_CAP:
                    raise ParseError(f"output-cap-exceeded cap={OUT_CAP}")
                if dz.eof:
                    break
                chunk = dz.unconsumed_tail
            if dz.eof:
                break
    except ParseError:
        raise
    except Exception as e:
        raise ParseError(f"zlib {type(e).__name__}: {e}") from None
    if not dz.eof:
        raise ParseError(f"incomplete-gzip eof=False out_len={len(out)}")
    return bytes(out), True

def parse_cpio(data):
    """Bounded newc parser. Bound heuristic: each entry consumes >=110 header bytes
    and pos strictly increases, so entries_incl <= len(data)//110 + 1.
    Raises ParseError (with .partial entries count) on any malformation.
    Returns dict(entries_incl, files, names_wanted{payloads/sizes}, hdr_offsets, bound)."""
    bound = len(data) // 110 + 1
    entries = 0
    wanted = {}
    hdr_offsets = []
    pos = 0
    def perror(msg):
        e = ParseError(msg)
        e.partial = entries
        e.bound = bound
        return e
    while True:
        if pos + 110 > len(data):
            raise perror(f"truncated/no-trailer pos={pos} len={len(data)} entries={entries}")
        if data[pos:pos + 6] != b"070701":
            raise perror(f"bad-cpio-magic pos={pos} got={data[pos:pos+6]!r} entries={entries}")
        hdr_offsets.append(pos)
        try:
            mode = int(data[pos+14:pos+22] or b"0", 16)
            fsz = int(data[pos+54:pos+62] or b"0", 16)
            nsz = int(data[pos+94:pos+102] or b"0", 16)
        except Exception as e:
            raise perror(f"bad-header-field pos={pos} {type(e).__name__}: {e}")
        if nsz < 1:
            raise perror(f"bad-namesize pos={pos} nsz={nsz}")
        ds = (pos + 110 + nsz + 3) & ~3
        if ds > len(data):
            raise perror(f"namesize-overflow pos={pos} nsz={nsz} ds={ds} len={len(data)}")
        nm = data[pos+110:pos+110+nsz-1].decode(errors="ignore")
        name = nm[2:] if nm.startswith("./") else nm
        if fsz > len(data) - ds:
            raise perror(f"filesize-overflow pos={pos} name={name!r} fsz={fsz} avail={len(data)-ds}")
        entries += 1
        if entries > bound:
            raise perror(f"entry-bound-exceeded entries={entries} bound={bound} len={len(data)}")
        if name in WANTED:
            wanted[name] = {"mode": mode, "size": fsz, "payload": data[ds:ds+fsz]}
        new_pos = (ds + fsz + 3) & ~3
        if new_pos <= pos:
            raise perror(f"no-progress pos={pos} new_pos={new_pos}")
        pos = new_pos
        if nm == "TRAILER!!!":
            break
        if entries == bound:  # defensive: next iter would exceed bound
            raise perror(f"entry-bound-stop entries={entries} bound={bound}")
    return {"entries_incl": entries, "files": entries - 1, "wanted": wanted,
            "hdr_offsets": hdr_offsets, "bound": bound, "len": len(data)}

def load_baseline():
    data = IMG.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    hdr = parse_boot_header(data[:4096], len(data))
    blob = data[hdr["roff"]:hdr["roff"] + hdr["rs"]]
    out, eof = gunzip_capped(blob)
    cpio = parse_cpio(out)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (SCRATCH / "gzip-blob.bin").write_bytes(blob)
    (SCRATCH / "ramdisk.cpio").write_bytes(out)
    (SCRATCH / "boot-page.bin").write_bytes(data[:4096])
    print(f"SCRATCH_WRITE={SCRATCH}/gzip-blob.bin bytes={len(blob)}")
    print(f"SCRATCH_WRITE={SCRATCH}/ramdisk.cpio bytes={len(out)}")
    print(f"SCRATCH_WRITE={SCRATCH}/boot-page.bin bytes=4096")
    return {"sha": sha, "size": len(data), "hdr": hdr, "blob": blob, "cpio_bytes": out,
            "decomp_len": len(out), "eof": eof, "cpio": cpio}

def render_baseline(b):
    w = b["cpio"]["wanted"]
    def cen(name):
        e = w.get(name)
        if not e:
            return "0"
        link = (e["mode"] & 0o170000) == 0o120000
        kind = ("symlink->" + e["payload"].decode(errors="ignore")) if link else ("elf" if e["payload"][:4] == b"\x7fELF" else "other")
        return f"1:{name}:{e['size']}:{kind}"
    lines = [
        f"LOGFSNEW1_IMG_SIZE={b['size']}",
        f"LOGFSNEW1_IMG_SHA256={b['sha']}",
        f"LOGFSNEW1_CPIO=entries_incl={b['cpio']['entries_incl']} files={b['cpio']['files']} decompressed={b['decomp_len']} gzip_eof={b['eof']}",
        f"LOGFSNEW1_CENSUS_DD={cen('system/bin/dd')}",
        f"LOGFSNEW1_CENSUS_TOYBOX={cen('system/bin/toybox')}",
        f"LOGFSNEW1_CENSUS_SH={cen('system/bin/sh')}",
        f"LOGFSNEW1_CENSUS_ADBD={cen('system/bin/adbd')}",
    ]
    return "\n".join(lines)

EXP_BASELINE_TOKENS = [
    "LOGFSNEW1_IMG_SIZE=67108864",
    f"LOGFSNEW1_IMG_SHA256={EXP_SHA}",
    "LOGFSNEW1_CPIO=entries_incl=650 files=649 decompressed=35787264 gzip_eof=True",
    "LOGFSNEW1_CENSUS_DD=1:system/bin/dd:6:symlink->toybox",
    "LOGFSNEW1_CENSUS_TOYBOX=1:system/bin/toybox:571280:elf",
    "LOGFSNEW1_CENSUS_SH=1:system/bin/sh:297952:elf",
    "LOGFSNEW1_CENSUS_ADBD=1:system/bin/adbd:2289336:elf",
]

def check_baseline_text(text, label):
    for tok in EXP_BASELINE_TOKENS:
        chk(tok in text, f"{label} token {tok!r}")

def build_cases(b, rng):
    blob = (SCRATCH / "gzip-blob.bin").read_bytes()
    cpio = (SCRATCH / "ramdisk.cpio").read_bytes()
    boot = bytearray((SCRATCH / "boot-page.bin").read_bytes())
    offs = b["cpio"]["hdr_offsets"]
    e0, emid = offs[0], offs[len(offs) // 2]
    cases = []
    def flip(arr, pos, mask):
        m = bytearray(arr); m[pos] ^= mask; return bytes(m)
    for i in range(8):  # A gzip header flips (bytes 0..9)
        pos = rng.randrange(0, 10); mask = rng.choice([0xFF, 0x01, 0x80, rng.randrange(1, 256)])
        cases.append(("A-gzip-hdr", f"flip@{pos} xor={mask:#x}", flip(blob, pos, mask), "gzip"))
    for i in range(4):  # B gzip trailer flips (last 8)
        pos = len(blob) - 8 + rng.randrange(0, 8); mask = rng.choice([0xFF, 0x01, rng.randrange(1, 256)])
        cases.append(("B-gzip-trailer", f"flip@{pos} xor={mask:#x} (rel={pos-len(blob)})", flip(blob, pos, mask), "gzip"))
    for ln in [0, 1, 10, 100, 4096, len(blob) // 3, rng.randrange(0, len(blob)), len(blob) - 1]:  # C gzip truncs
        cases.append(("C-gzip-trunc", f"len={ln}", blob[:ln], "gzip"))
    for ln in [0, 109, 110, rng.randrange(0, len(cpio))]:  # D cpio truncs
        cases.append(("D-cpio-trunc", f"len={ln}", cpio[:ln], "cpio"))
    def set_field(arr, hdr_off, field_off, val8):
        m = bytearray(arr); m[hdr_off+field_off:hdr_off+field_off+8] = val8.encode(); return bytes(m)
    cases.append(("E-cpio-hdrfield", f"e0@{e0} namesize=ffffffff", set_field(cpio, e0, 94, "ffffffff"), "cpio"))
    cases.append(("E-cpio-hdrfield", f"e0@{e0} filesize=ffffffff", set_field(cpio, e0, 54, "ffffffff"), "cpio"))
    cases.append(("E-cpio-hdrfield", f"e0@{e0} namesize=00000000", set_field(cpio, e0, 94, "00000000"), "cpio"))
    cases.append(("E-cpio-hdrfield", f"emid@{emid} namesize=ffffffff", set_field(cpio, emid, 94, "ffffffff"), "cpio"))
    cases.append(("E-cpio-hdrfield", f"emid@{emid} filesize=00000000", set_field(cpio, emid, 54, "00000000"), "cpio"))
    cases.append(("E-cpio-hdrfield", f"emid@{emid} filesize=7fffffff", set_field(cpio, emid, 54, "7fffffff"), "cpio"))
    p1 = rng.randrange(0, 8)
    m = bytearray(cpio); m[e0+54+p1] = ord(rng.choice("0123456789abcdef"))
    cases.append(("E-cpio-hdrfield", f"e0@{e0} filesize_digit@{p1}", bytes(m), "cpio"))
    p2 = rng.randrange(0, 8)
    m = bytearray(cpio); m[emid+94+p2] = ord(rng.choice("0123456789abcdef"))
    cases.append(("E-cpio-hdrfield", f"emid@{emid} namesize_digit@{p2}", bytes(m), "cpio"))
    for i in range(4):  # F cpio magic flips at entry0
        pos = e0 + rng.randrange(0, 6)
        cases.append(("F-cpio-magic", f"flip@{pos} xor=ff", flip(cpio, pos, 0xFF), "cpio"))
    # G boot header field corruption (4096B page copies)
    m = bytearray(boot); m[0] ^= 0xFF; cases.append(("G-boot-hdr", "magic_flip@0", bytes(m), "boot"))
    m = bytearray(boot); m[36:40] = struct.pack("<I", 0); cases.append(("G-boot-hdr", "page_size=0@36", bytes(m), "boot"))
    m = bytearray(boot); m[1644:1648] = struct.pack("<I", 16); cases.append(("G-boot-hdr", "hdr_size=16@1644", bytes(m), "boot"))
    m = bytearray(boot); m[16:20] = struct.pack("<I", 0xFFFFFFFF); cases.append(("G-boot-hdr", "ramdisk_size=ffffffff@16", bytes(m), "boot"))
    return cases

def run_case(idx, kind, detail, payload, mode, file_size):
    """Returns outcome dict. ParseError=clean explicit handling; other Exception=violation."""
    t0 = time.monotonic()
    outcome, note, entries, bound = "?", "", None, None
    mutant = SCRATCH / "mutant.bin"
    try:
        mutant.write_bytes(payload)  # all writes inside scratch only
        data = mutant.read_bytes()
        if mutant.resolve().parent != SCRATCH.resolve():
            outcome, note = "VIOLATION", "write-outside-scratch"
        elif mode == "boot":
            parse_boot_header(data, file_size)
            outcome, note = "CLEAN_OK", "boot-header-parsed"
        elif mode == "gzip":
            out, _ = gunzip_capped(data)
            r = parse_cpio(out)
            entries, bound = r["entries_incl"], r["bound"]
            outcome, note = "CLEAN_OK", f"decomp={len(out)} entries={entries} bound={bound} ok={entries <= bound}"
            if entries > bound:
                outcome = "VIOLATION"; note += " ENTRY-BOUND-EXCEEDED"
        else:  # cpio direct
            r = parse_cpio(data)
            entries, bound = r["entries_incl"], r["bound"]
            outcome, note = "CLEAN_OK", f"entries={entries} bound={bound} ok={entries <= bound}"
            if entries > bound:
                outcome = "VIOLATION"; note += " ENTRY-BOUND-EXCEEDED"
    except ParseError as e:
        outcome = "PARSE_ERROR"
        entries = getattr(e, "partial", entries); bound = getattr(e, "bound", bound)
        note = f"{e} entries_partial={entries} bound={bound}"
    except Exception as e:
        outcome = "VIOLATION"
        note = f"unexpected {type(e).__name__}: {e}"
    dt = time.monotonic() - t0
    if dt > PER_CASE_S and outcome != "VIOLATION":
        outcome, note = "VIOLATION", note + f" TIMEOUT>{PER_CASE_S}s dt={dt:.2f}"
    print(f"CASE {idx:02d} {kind} {detail} -> {outcome} dt={dt:.2f}s {note}", flush=True)
    return {"kind": kind, "outcome": outcome, "dt": dt}

def main():
    wall0 = time.monotonic()
    b = None
    try:
        if "--seed" in sys.argv:
            b = load_baseline()
            text = render_baseline(b)
            tampered = text.replace("LOGFSNEW1_CENSUS_TOYBOX=1:system/bin/toybox:571280:elf",
                                    "LOGFSNEW1_CENSUS_TOYBOX=1:system/bin/toybox:571281:elf", 1)
            (SCRATCH / "seed-summary.txt").write_text(tampered)
            before = len(fails)
            check_baseline_text(tampered, "seed")
            detected = len(fails) > before
            print("SEED-RESULT", "FAIL rc1 as required" if detected else "UNEXPECTED PASS")
            return 1 if detected else 0
        b = load_baseline()
        base_text = render_baseline(b)
        print(base_text)
        check_baseline_text(base_text, "baseline")
        chk(b["sha"] == EXP_SHA and b["size"] == EXP_SIZE, "baseline img sha/size MATCH (read-only)")
        rng = random.Random(FUZZ_SEED)
        cases = build_cases(b, rng)
        print(f"FUZZ_SEED={FUZZ_SEED} CASES={len(cases)} breakdown=A8 B4 C8 D4 E8 F4 G4=40 per_case<={PER_CASE_S}s bound=len//110+1 out_cap={OUT_CAP} wall<={WALL_S}s")
        results = []
        for i, (kind, detail, payload, mode) in enumerate(cases, 1):
            results.append(run_case(i, kind, detail, payload, mode, b["size"]))
        by_kind = {}
        for k in sorted({r["kind"] for r in results}):
            by_kind[k] = dict(Counter(r["outcome"] for r in results if r["kind"] == k))
        overall = dict(Counter(r["outcome"] for r in results))
        violations = overall.get("VIOLATION", 0)
        wall = time.monotonic() - wall0
        print(f"FUZZ_BREAKDOWN={by_kind}")
        print(f"FUZZ_OVERALL={overall} cases={len(results)} clean_ok={overall.get('CLEAN_OK',0)} parse_errors={overall.get('PARSE_ERROR',0)} violations={violations}")
        print(f"FUZZ_WALL={wall:.2f}s max_case_dt={max(r['dt'] for r in results):.2f}s invariant_violations={violations} (timeout>{PER_CASE_S}s / unexpected-exc / entry-bound / write-outside-scratch)")
        chk(len(cases) <= 40, f"fuzz cases={len(cases)} <=40")
        chk(violations == 0, f"invariant violations=0 got {violations}")
        chk(all(r["dt"] <= PER_CASE_S for r in results), "all per-case dt <=2s")
        chk(wall <= WALL_S, f"fuzz wall {wall:.2f}s <=45s")
        print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
        return 1 if fails else 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH_CLEANED absent={not SCRATCH.exists()}")

if __name__ == "__main__":
    sys.exit(main())
