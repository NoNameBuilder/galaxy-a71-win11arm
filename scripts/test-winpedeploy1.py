#!/usr/bin/env python3
"""Live harness for scripts/deploy-winpe-pe.py (tests a-e, scratch only).

Builds synthetic GPTs itself via scripts/make-gpt.py in
tmp/phase-winpedeploy1/, renames the `Windows` entry to `userdata`
(fixing entry+header CRCs in both GPT copies), runs the tool as a
subprocess, and re-parses the GPT independently. Scratch dir is
removed at exit; absent-after-cleanup is itself a check.

--seed: flip a token in a scratch copy (rename `userdata` ->
`userdatX` WITHOUT fixing CRCs, so the tool must refuse); the
expect-success assert then FAILs -> rc 1 (expected). Scratch removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing inputs / escape guard).
Stdlib only.
"""
import argparse
import hashlib
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = (ROOT / "tmp" / "phase-winpedeploy1").resolve()
SECTOR = 512
SHRINK = 1638332
SHRINK_BYTES = SHRINK * SECTOR  # 838825984
HDR_FMT = "<8sIIIIQQQQ16sQIII"
FAILURES = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILURES.append(name)
    return ok


def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    for ln in (r.stdout + r.stderr).splitlines():
        print("  | " + ln)
    return r


def nice_python(args):
    exe = shutil.which("nice")
    py = [sys.executable] + [str(a) for a in args]
    return ([exe, "-n", "10"] if exe else []) + py


def fix_header_crc(raw92):
    h = bytearray(raw92)
    struct.pack_into("<I", h, 16, 0)
    struct.pack_into("<I", h, 16, crc(bytes(h)))
    return bytes(h)


def read_header(f, lba):
    f.seek(lba * SECTOR)
    raw = f.read(SECTOR)
    assert len(raw) >= 92 and raw[:8] == b"EFI PART", raw[:8]
    v = struct.unpack_from(HDR_FMT, raw, 0)
    stored = v[3]
    calc = crc(raw[:16] + b"\0" * 4 + raw[20:v[2]])
    return {"hsize": v[2], "crc_ok": stored == calc, "my": v[5], "alt": v[6],
            "first_usable": v[7], "last_usable": v[8], "ent_lba": v[10],
            "num": v[11], "ent_size": v[12], "ent_crc": v[13], "raw92": raw[:92]}


def parse_gpt(path):
    """Independent re-parse: header CRCs, entry CRC, named partitions."""
    size = path.stat().st_size
    total = size // SECTOR
    with open(path, "rb") as f:
        prim = read_header(f, 1)
        eb = prim["num"] * prim["ent_size"]
        f.seek(prim["ent_lba"] * SECTOR)
        praw = f.read(eb)
        bak = read_header(f, total - 1)
        f.seek(bak["ent_lba"] * SECTOR)
        braw = f.read(eb)
    parts = {}
    for i in range(prim["num"]):
        e = praw[i * prim["ent_size"]:(i + 1) * prim["ent_size"]]
        if e[:16] == b"\0" * 16:
            continue
        _t, _u, first, last, _a = struct.unpack_from("<16s16sQQQ", e, 0)
        name = e[56:].decode("utf-16-le").split("\0")[0]
        parts[name.lower()] = {"idx": i, "first": first, "last": last, "raw": e}
    return {"total": total, "prim": prim, "bak": bak,
            "prim_crc_ok": prim["crc_ok"] and crc(praw) == prim["ent_crc"],
            "bak_crc_ok": bak["crc_ok"] and crc(braw) == bak["ent_crc"],
            "entries_equal": praw == braw, "parts": parts}


def rename_entry(path, old, new, fix_crc=True):
    """Rename a partition entry in primary+backup (+CRC fix unless seed)."""
    with open(path, "r+b") as f:
        prim = read_header(f, 1)
        total = path.stat().st_size // SECTOR
        bak = read_header(f, total - 1)
        eb = prim["num"] * prim["ent_size"]
        for hdr in (prim, bak):
            f.seek(hdr["ent_lba"] * SECTOR)
            raw = bytearray(f.read(eb))
            done = False
            for i in range(hdr["num"]):
                off = i * hdr["ent_size"]
                nm = bytes(raw[off + 56:off + hdr["ent_size"]]).decode("utf-16-le").split("\0")[0]
                if nm.lower() == old.lower():
                    raw[off + 56:off + hdr["ent_size"]] = new.encode("utf-16-le").ljust(hdr["ent_size"] - 56, b"\0")
                    done = True
            assert done, f"{old} not found renaming in {path}"
            f.seek(hdr["ent_lba"] * SECTOR)
            f.write(bytes(raw))
            if fix_crc:
                ec = crc(bytes(raw))
                h = bytearray(hdr["raw92"])
                struct.pack_into("<I", h, 88, ec)
                f.seek(hdr["my"] * SECTOR)
                f.write(fix_header_crc(bytes(h)))


def build(name, size_mib, esp_mib):
    p = SCRATCH / name
    r = run(nice_python([ROOT / "scripts" / "make-gpt.py", p,
                         "--size-mib", size_mib, "--esp-mib", esp_mib]))
    check(f"build {name} via make-gpt.py", r.returncode == 0, r.stderr[-300:])
    rename_entry(p, "Windows", "userdata", fix_crc=True)
    g = parse_gpt(p)
    check(f"build {name}: renamed userdata present, CRCs ok",
          "userdata" in g["parts"] and g["prim_crc_ok"] and g["bak_crc_ok"] and g["entries_equal"])
    return p


def tool(*args):
    return run(nice_python([ROOT / "scripts" / "deploy-winpe-pe.py", *args]))


def write_at(p, off, data):
    with open(p, "r+b") as f:
        f.seek(off)
        f.write(data)


def read_at(p, off, n):
    with open(p, "rb") as f:
        f.seek(off)
        return f.read(n)


def test_a():
    print("== (a) dry-run on synthetic 2-partition GPT ==")
    p = build("a.img", 1024, 128)
    pre = parse_gpt(p)
    u = pre["parts"]["userdata"]
    sha0 = sha256_file(p)
    r = tool(p)
    check("a: dry-run rc0", r.returncode == 0, f"rc={r.returncode}")
    out = r.stdout + r.stderr
    pe_first, pe_last = u["last"] - SHRINK + 1, u["last"]
    check("a: plan printed with pe LBA/size",
          "PLAN pe" in out and f"[{pe_first},{pe_last}]" in out and str(SHRINK_BYTES) in out)
    check("a: file sha unchanged", sha256_file(p) == sha0)
    check("a: no .bak-gpt written", not Path(str(p) + ".bak-gpt").exists())
    return p


def test_b():
    print("== (b) execute: pe created, userdata shrunk, others untouched ==")
    p = build("b.img", 1024, 128)
    pre = parse_gpt(p)
    u, esp = pre["parts"]["userdata"], pre["parts"]["esp"]
    pe_first, pe_last = u["last"] - SHRINK + 1, u["last"]
    sent = {}
    for lab, off in (("esp", esp["first"] * SECTOR + 4096),
                     ("userdata", u["first"] * SECTOR + 8192),
                     ("pe-tail", pe_first * SECTOR + 8192)):
        sent[lab] = (off, lab.upper().encode() * 8)
        write_at(p, off, sent[lab][1])
    r = tool(p, "--execute")
    check("b: execute rc0", r.returncode == 0, f"rc={r.returncode}")
    bak = Path(str(p) + ".bak-gpt")
    check("b: IMAGE.bak-gpt written", bak.is_file())
    if bak.is_file():
        eb = pre["prim"]["num"] * pre["prim"]["ent_size"]
        exp = (pre["prim"]["ent_lba"] * SECTOR + eb) + (pre["total"] - pre["bak"]["ent_lba"]) * SECTOR
        check("b: .bak-gpt size = primary area + backup area", bak.stat().st_size == exp,
              f"{bak.stat().st_size} != {exp}")
    post = parse_gpt(p)
    check("b: post CRCs ok + primary==backup entries",
          post["prim_crc_ok"] and post["bak_crc_ok"] and post["entries_equal"])
    pe = post["parts"].get("pe")
    check("b: pe exists correct LBA/size",
          pe is not None and pe["first"] == pe_first and pe["last"] == pe_last
          and pe["last"] - pe["first"] + 1 == SHRINK)
    pu = post["parts"].get("userdata")
    check("b: userdata shrunk by SHRINK, first unchanged",
          pu is not None and pu["first"] == u["first"] and pu["last"] == u["last"] - SHRINK)
    check("b: ESP entry bytes untouched",
          post["parts"]["esp"]["raw"] == esp["raw"])
    check("b: userdata entry identical except last_lba",
          pu is not None and pu["raw"][:40] == u["raw"][:40] and pu["raw"][48:] == u["raw"][48:])
    for lab, (off, data) in sent.items():
        check(f"b: partition contents untouched at {lab} sentinel", read_at(p, off, len(data)) == data)
    return p


def test_c(executed):
    print("== (c) pe-exists image refused (dry-run and execute) ==")
    sha0 = sha256_file(executed)
    r1 = tool(executed)
    check("c: dry-run on pe-exists rc1", r1.returncode == 1, f"rc={r1.returncode}")
    r2 = tool(executed, "--execute")
    check("c: execute on pe-exists rc1", r2.returncode == 1, f"rc={r2.returncode}")
    check("c: refusals name pe-exists",
          "already exists" in (r1.stdout + r1.stderr) and "already exists" in (r2.stdout + r2.stderr))
    check("c: file sha unchanged after refusals", sha256_file(executed) == sha0)


def test_d():
    print("== (d) undersize image refused ==")
    p = build("d.img", 700, 128)  # userdata ~572 MiB < 800 MiB shrink + 1 MiB
    sha0 = sha256_file(p)
    r = tool(p, "--execute")
    check("d: undersize execute rc1", r.returncode == 1, f"rc={r.returncode}")
    check("d: refusal states shrink+minimum rule",
          "too small" in (r.stdout + r.stderr) and str(SHRINK) in (r.stdout + r.stderr))
    check("d: file sha unchanged", sha256_file(p) == sha0)
    check("d: no .bak-gpt written", not Path(str(p) + ".bak-gpt").exists())


def test_e():
    print("== (e) truncated GPT: clean FAIL rc1, no Traceback ==")
    p = build("e.img", 1024, 128)
    with open(p, "r+b") as f:
        f.truncate(1500)
    r = tool(p)
    out = r.stdout + r.stderr
    check("e: truncated rc1", r.returncode == 1, f"rc={r.returncode}")
    check("e: no Traceback", "Traceback" not in out)
    check("e: clean FAIL line", "FAIL" in out)


def test_whole():
    print("== extra) --whole flag refused rc1 ==")
    p = SCRATCH / "a.img"
    r = tool("--whole", p) if p.is_file() else tool(p, "--whole")
    check("extra: --whole rc1, no Traceback", r.returncode == 1 and "Traceback" not in (r.stdout + r.stderr))


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    return not SCRATCH.exists()


def run_seed():
    print("== seed: flip userdata token in tmp copy (CRC stale), expect FAIL rc1 ==")
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        p = SCRATCH / "seed.img"
        r = run(nice_python([ROOT / "scripts" / "make-gpt.py", p, "--size-mib", 1024, "--esp-mib", 128]))
        if r.returncode != 0:
            print("BLOCKED seed build failed")
            return 2
        rename_entry(p, "Windows", "userdatX", fix_crc=False)  # token flipped, CRCs now stale
        print("seed: renamed Windows -> userdatX in tmp copy WITHOUT CRC fix")
        r = tool(p, "--execute")
        print(f"seed: tool rc={r.returncode} (refusal expected; harness expect-success assert must fire)")
        check("seed: tool succeeds on flipped-token image (must FAIL)", r.returncode == 0)
    finally:
        gone = cleanup()
        print(f"seed: scratch removed, absent={gone}")
    print(f"RESULT {'PASS' if not FAILURES else 'FAIL'} (seed): {len(FAILURES)} failure(s), {CHECKS} checks")
    return 0 if not FAILURES else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip a token in a tmp copy; expect FAIL rc1")
    a = ap.parse_args()
    if ROOT.resolve() not in SCRATCH.parents or SCRATCH.name != "phase-winpedeploy1":
        print(f"BLOCKED: scratch escapes project tmp: {SCRATCH}", file=sys.stderr)
        return 2
    for rel in ("scripts/deploy-winpe-pe.py", "scripts/make-gpt.py"):
        if not (ROOT / rel).is_file():
            print(f"BLOCKED missing {rel}", file=sys.stderr)
            return 2
    check("math: 1638332*512 == 838825984", SHRINK_BYTES == 838825984)
    if a.seed:
        rc = run_seed()
        check("seed: scratch absent after cleanup", not SCRATCH.exists())
        print(f"RESULT {'PASS' if not FAILURES else 'FAIL'} (seed+cleanup): "
              f"{len(FAILURES)} failure(s), {CHECKS} checks -> rc {rc}")
        return rc if FAILURES else 0
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        test_a()
        executed = test_b()
        test_c(executed)
        test_d()
        test_e()
        test_whole()
    finally:
        gone = cleanup()
    check("cleanup: tmp/phase-winpedeploy1 absent", gone)
    print(f"RESULT {'PASS' if not FAILURES else 'FAIL'}: {len(FAILURES)} failure(s), {CHECKS} checks")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
