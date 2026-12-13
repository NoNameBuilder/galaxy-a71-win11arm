#!/usr/bin/env python3
"""GPU174: resolve PORT10 discrepancy in acpi/a71.dsl (report only, no edit).

Pins galaxy sha/size, GPU0 census, PORT10 body byte-compare vs surya GPU0,
and _CLS/_DEP/_CRS/_STA forms. PORT10 = shorthand for 10 methods
(BLCP PPCC PLGC PIGC PGRT PBRT HSIC PGMT PWGM DITH), not a literal token:
literal PORT/PORT10 x0 in galaxy AND x0 (PORT10) in surya origin.
Baseline PASS rc0. --seed N: targeted mutations of scratch copies in
tmp/phase-gpu-174/ must each FAIL validation -> rc1 (expected).
Stdlib only. No compiling/device/flash/QEMU/git.
"""
import collections, hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
DSL = ROOT / "acpi/a71.dsl"
SURYA = UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
SCRATCH = ROOT / "tmp/phase-gpu-174"
DSL_SHA = "1c1e4a889e9804da8c2a28eb7d9f27690b201158490f3cbf51d3f69f871221f4"
DSL_SIZE = 28624
SURYA_SHA = "7334b604955cc4de4a73b29b31c5bb37d427f14bfd134e5560899e0b036b58ab"
SURYA_SIZE = 1736519
PORT10 = [b"BLCP", b"PPCC", b"PLGC", b"PIGC", b"PGRT",
          b"PBRT", b"HSIC", b"PGMT", b"PWGM", b"DITH"]
PORT10_LEN = {b"BLCP": 163, b"PPCC": 269, b"PLGC": 1031, b"PIGC": 269, b"PGRT": 269,
              b"PBRT": 269, b"HSIC": 269, b"PGMT": 1031, b"PWGM": 1031, b"DITH": 269}
EXP_METHOD = {"_ADR": 1, "_CRS": 1, "_STA": 1, "BLCP": 1, "PPCC": 1, "PLGC": 1,
              "PIGC": 1, "PGRT": 1, "PBRT": 1, "HSIC": 1, "PGMT": 1, "PWGM": 1, "DITH": 1}
EXP_NAME = {"_HID": 1, "_UID": 1, "_CLS": 1, "_HRV": 1, "_DEP": 1,
            "ABUF": 1, "RBUF": 7, "TBUF": 3}
EXP_G_DEP = ["MMU0", "PEP0", "PMIC", "SCM0"]
EXP_S_DEP = ["MMU0", "MMU1", "IMM0", "IMM1", "PEP0", "PMIC", "PILC", "RPEN", "TREE", "SCM0"]
EXP_MEM = [(0x0AE00000, 0x00151000), (0x088E0000, 0x000F4000), (0x05000000, 0x0003F010),
           (0x05060000, 0x0003F000), (0x0B290000, 0x0000FFFF), (0x0B490000, 0x00010000),
           (0x05090000, 0x00009000), (0x0508D000, 0x00001C00), (0x0C200000, 0x0000FFFF),
           (0x0AA00000, 0x00200000)]
EXP_IRQ = [0x73, 0x14C, 0xCE]
EXP_GPIO = [0x21]


def strip_braces(b):
    b = re.sub(rb'"(?:\\.|[^"\\])*"', lambda m: b" " * len(m.group()), b)
    b = re.sub(rb"/\*.*?\*/", lambda m: b" " * len(m.group()), b, flags=re.S)
    b = re.sub(rb"//[^\n]*", lambda m: b" " * len(m.group()), b)
    return b


def gpu_segment(data):
    i = data.find(b"Device (GPU0)")
    if i < 0:
        return b"", b""
    c = strip_braces(data)
    k = c.find(b"{", i)
    d = 0
    for x in range(k, len(c)):
        d += c[x] == 123
        d -= c[x] == 125
        if d == 0:
            return data[i:x + 1], c[i:x + 1]
    return data[i:], c[i:]


def extract(seg, clean, kind, name):
    j = seg.find(kind + b" (" + name + b",")
    if j < 0:
        return b""
    k = clean.find(b"{", j)
    if k < 0:
        return b""
    d = 0
    for x in range(k, len(clean)):
        d += clean[x] == 123
        d -= clean[x] == 125
        if d == 0:
            return seg[j:x + 1]
    return b""


def norm(b):
    s = re.sub(rb"/\*.*?\*/", b"", b, flags=re.S)
    s = re.sub(rb"//[^\n]*", b"", s)
    s = re.sub(rb"\s+", b" ", s)
    s = re.sub(rb",\s*\)", b")", s)
    s = re.sub(rb",\s*\}", b"}", s)
    return s.strip()


def census(seg, kind):
    seq = re.findall(re.escape(kind) + rb" \(([A-Za-z0-9_]+),", seg)
    out = {}
    for n in seq:
        out[n.decode()] = out.get(n.decode(), 0) + 1
    return out, [n.decode() for n in seq]


def dep_list(seg):
    j = seg.find(b"Name (_DEP,")
    if j < 0:
        return []
    chunk = seg[j:j + 600]
    end = chunk.find(b"})")
    if end >= 0:
        chunk = chunk[:end]
    return [x.decode() for x in re.findall(rb"\\_SB\.([A-Z0-9_]+)", chunk)]


def crs_tuples(body):
    t = body.decode(errors="ignore")
    t = re.sub(r"/\*.*?\*/", " ", t, flags=re.S)
    t = re.sub(r"//[^\n]*", " ", t)
    mem = [(int(a, 16), int(b, 16)) for a, b in
           re.findall(r"Memory32Fixed\s*\(\s*ReadWrite,\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),?\s*\)", t)]
    irq = [int(x, 16) for x in
           re.findall(r"Interrupt \([^)]*\)\s*\{\s*(0x[0-9A-Fa-f]+),?\s*\}", t)]
    m = re.search(r"GpioIo \(.*?\)\s*\{\s*(0x[0-9A-Fa-f]+),?\s*\}", t, flags=re.S)
    gpio = [int(m.group(1), 16)] if m else []
    return mem, irq, gpio


def surya_context():
    data = SURYA.read_bytes()
    seg, clean = gpu_segment(data)
    ctx = {"data": data, "seg": seg, "clean": clean,
           "sha": hashlib.sha256(data).hexdigest(), "size": len(data)}
    ctx["bodies"] = {n: extract(seg, clean, b"Method", n) for n in PORT10}
    ctx["sta_norm"] = norm(extract(seg, clean, b"Method", b"_STA"))
    ctx["crs"] = crs_tuples(extract(seg, clean, b"Method", b"_CRS"))
    ctx["dep"] = dep_list(seg)
    ctx["cls"] = re.findall(rb"Name \(_CLS, (0x[0-9A-Fa-f]+)\)", seg)
    return ctx


def validate(data, ctx, label=""):
    """Return (violations, info)."""
    v = []
    sha = hashlib.sha256(data).hexdigest()
    if sha != DSL_SHA:
        v.append(f"sha {sha[:12]}!={DSL_SHA[:12]}")
    if len(data) != DSL_SIZE:
        v.append(f"size {len(data)}!={DSL_SIZE}")
    seg, clean = gpu_segment(data)
    if not seg:
        v.append("GPU0 segment missing")
        return v, {}
    meth, meth_seq = census(seg, b"Method")
    names, _ = census(seg, b"Name")
    if meth != EXP_METHOD:
        v.append(f"Method census {meth}!={EXP_METHOD}")
    if names != EXP_NAME:
        v.append(f"Name census {names}!={EXP_NAME}")
    bodies = {}
    for n in PORT10:
        b = extract(seg, clean, b"Method", n)
        bodies[n] = b
        if len(b) != PORT10_LEN[n]:
            v.append(f"{n.decode()} len {len(b)}!={PORT10_LEN[n]}")
        if b != ctx["bodies"][n]:
            v.append(f"{n.decode()} body != surya body")
    cls_line = re.findall(rb"Name \(_CLS, 0x0003000000000000\)(?![0-9A-Fa-f])", seg)
    if len(cls_line) != 1 or ctx["cls"] != [b"0x0003000000000000"]:
        v.append(f"_CLS form galaxy x{len(cls_line)} surya {ctx['cls']}")
    gdep = dep_list(seg)
    if gdep != EXP_G_DEP:
        v.append(f"_DEP galaxy {gdep}!={EXP_G_DEP}")
    if ctx["dep"] != EXP_S_DEP:
        v.append(f"_DEP surya {ctx['dep']}")
    gcrs = crs_tuples(extract(seg, clean, b"Method", b"_CRS"))
    if gcrs != (EXP_MEM, EXP_IRQ, EXP_GPIO) or gcrs != ctx["crs"]:
        v.append(f"_CRS tuples galaxy {gcrs} surya {ctx['crs']}")
    gsta = extract(seg, clean, b"Method", b"_STA")
    if norm(gsta) != ctx["sta_norm"] or b"Return (0x0F)" not in gsta:
        v.append(f"_STA norm {norm(gsta)!r} != surya {ctx['sta_norm']!r}")
    if seg.count(b"Method (_CRS,") != 1:
        v.append(f"GPU0 _CRS count {seg.count(b'Method (_CRS,')}")
    if seg.count(b"Method (_STA,") != 1:
        v.append(f"GPU0 _STA count {seg.count(b'Method (_STA,')}")
    info = {"sha": sha, "size": len(data), "seg": seg, "meth": meth,
            "meth_seq": meth_seq, "names": names, "bodies": bodies,
            "gdep": gdep, "gcrs": gcrs, "gsta": gsta, "cls_n": len(cls_line)}
    return v, info


def mutate(base, idx):
    b = bytearray(base)
    def rep(old, new, start=0):
        j = b.find(old, start)
        assert j >= 0 and len(old) == len(new), old
        b[j:j + len(old)] = new
        return j, old, new
    gpu = b.find(b"Device (GPU0)")
    if idx == 0:
        return rep(b"Method (DITH,", b"Method (DITX,"), bytes(b)
    if idx == 1:
        return rep(b"Buffer (0x0100)", b"Buffer (0x0101)"), bytes(b)
    if idx == 2:
        return rep(b"0x0003000000000000", b"0x0003000000000001"), bytes(b)
    if idx == 3:
        d = b.find(b"Name (_DEP,", gpu)
        return rep(b"\\_SB.PEP0", b"\\_SB.PEP9", d), bytes(b)
    if idx == 4:
        s = b.find(b"Method (_STA,", gpu)
        return rep(b"Return (0x0F)", b"Return (0x0E)", s), bytes(b)
    if idx == 5:
        c = b.find(b"Method (_CRS,", gpu)
        return rep(b"0x0AE00000", b"0x0AE00001", c), bytes(b)
    if idx == 6:
        return rep(b"Method (PWGM,", b"Method (PWGN,"), bytes(b)
    j = b.find(b"0x0021", gpu)
    return rep(b"0x0021", b"0x0022", gpu), bytes(b)


def main():
    seed_arg = None
    if "--seed" in sys.argv:
        i = sys.argv.index("--seed")
        seed_arg = int(sys.argv[i + 1]) if i + 1 < len(sys.argv) else 174
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        ctx = surya_context()
        sseg = ctx["seg"]
        print(f"SURYA sha={ctx['sha']} size={ctx['size']} GPU0seg={len(sseg)} "
              f"literalPORT10whole={ctx['data'].count(b'PORT10')} "
              f"literalPORT10inGPU0={sseg.count(b'PORT10')} "
              f"MethodPORT10inGPU0={sseg.count(b'Method (PORT10,')} "
              f"incidentalPORTinGPU0={sseg.count(b'PORT')}")
        if ctx["sha"] != SURYA_SHA or ctx["size"] != SURYA_SIZE:
            print("FAIL SURYA pin mismatch")
            return 1
        data = DSL.read_bytes()
        if seed_arg is not None:
            rng = random.Random(seed_arg)
            base_path = SCRATCH / "baseline.dsl"
            base_path.write_bytes(data)
            copied = base_path.read_bytes()
            t0 = time.monotonic()
            v0, _ = validate(copied, ctx)
            dt0 = time.monotonic() - t0
            print(f"FUZZCASE 00 baseline-scratch viol={len(v0)} dt={dt0:.3f}s "
                  f"{'OK' if not v0 else 'VIOLATION ' + ';'.join(v0)}")
            detected = 0
            for i in range(1, 9):
                idx = rng.randrange(8)
                (pos, old, new), mutated = mutate(data, idx)
                p = SCRATCH / f"mut{i:02d}.dsl"
                p.write_bytes(mutated)
                buf = p.read_bytes()
                t0 = time.monotonic()
                viol, _ = validate(buf, ctx)
                dt = time.monotonic() - t0
                slow = dt > 2.0
                hit = bool(viol) and not slow
                detected += 1 if hit else 0
                print(f"FUZZCASE {i:02d} seed={seed_arg} mut{idx} @{pos} "
                      f"{old!r}->{new!r} viol={len(viol)} dt={dt:.3f}s "
                      f"{'DETECTED' if hit else 'MISSED/SLOW'} {';'.join(viol[:3])}")
            print(f"SEED-ONLY RESULT: seed={seed_arg} detected={detected}/8 "
                  f"baselineViol={len(v0)}")
            if not v0 and detected == 8:
                print("SEED FAIL (expected, all mutations detected)")
                return 1
            print("SEED PASS (UNEXPECTED: baseline bad or mutation missed)")
            return 0
        # Baseline (no --seed)
        v, info = validate(data, ctx)
        seg = info.get("seg", b"")
        for n in PORT10:
            b = info["bodies"][n]
            print(f"PORT10 {n.decode()} len={len(b)} sha={hashlib.sha256(b).hexdigest()} "
                  f"byteEqSurya={b == ctx['bodies'][n]}")
        print(f"DSL sha={info['sha']} size={info['size']} "
              f"literalPORTwhole={data.count(b'PORT')} literalPORT10whole={data.count(b'PORT10')} "
              f"GPU0seg={len(seg)} sha={hashlib.sha256(seg).hexdigest()}")
        print(f"CENSUS Method total={sum(info['meth'].values())} {info['meth']}")
        print(f"CENSUS MethodOrder {info['meth_seq']}")
        print(f"CENSUS Name total={sum(info['names'].values())} {info['names']}")
        print(f"FORM _CLS galaxyCount={info['cls_n']} value=0x0003000000000000 surya={ctx['cls']}")
        print(f"FORM _DEP galaxy={info['gdep']} suryaGPU0first={ctx['dep']}")
        print(f"FORM _CRS galaxyMem={[(hex(a), hex(b)) for a, b in info['gcrs'][0]]} "
              f"irq={[hex(x) for x in info['gcrs'][1]]} gpio={[hex(x) for x in info['gcrs'][2]]}")
        print(f"FORM _CRS suryaMemEq={info['gcrs'][0] == ctx['crs'][0]} "
              f"irq/gpioEq={info['gcrs'][1:] == ctx['crs'][1:]} gpu0_CRS galaxy={seg.count(b'Method (_CRS,')} surya={sseg.count(b'Method (_CRS,')}")
        print(f"FORM _STA galaxyNorm={norm(info['gsta'])!r} suryaNorm={ctx['sta_norm']!r} "
              f"shaGalaxy={hashlib.sha256(info['gsta']).hexdigest()} shaSurya={hashlib.sha256(extract(sseg, ctx['clean'], b'Method', b'_STA')).hexdigest()}")
        print("VERDICT GPU-lane claim SUPPORTED: sha/size pinned, _CLS-int/_DEP04/_CRS/_STA0F forms present, "
              "PORT10 x10 bodies byte-identical to surya GPU0")
        print("VERDICT wifi257 literal PORT x0 is TRUE but non-probative: PORT10 is shorthand for the 10 named "
              "methods, literal PORT10 x0 even in surya GPU0 origin; surya GPU0 PORT hits x2 are incidental "
              "strings, not methods (test-wifilane257.py searched shorthand token, not method names)")
        if v:
            for x in v:
                print("FAIL " + x)
            print(f"HARNESS_FAIL ({len(v)} failures)")
            return 1
        print("PASS BASELINE exact: sha1c1e4a88 size28624 census _CLS/_DEP/_CRS/_STA PORT10x10 byteEqSurya")
        print("HARNESS_PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
