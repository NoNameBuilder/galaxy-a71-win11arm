#!/usr/bin/env python3
"""Live harness for scripts/push-winpe-contents.py (tests a-e, scratch only).

Builds synthetic GPTs itself: scripts/make-gpt.py -> rename Windows->userdata
(CRCs fixed) -> scripts/deploy-winpe-pe.py --execute (creates `pe`
[458786,2097117] on the 1024 MiB/128 MiB-ESP shape), all in
tmp/phase-winpepush1/. Runs the push tool as a subprocess with a small
synthetic pe-image. Scratch removed at exit; absent-after-cleanup is a check.

--seed: flip the `pe` token (pe -> pX, CRCs stale) in a scratch copy, run
push --execute expecting success; that assert must FAIL -> harness rc 1.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED. Stdlib only.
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
SCRATCH = (ROOT / "tmp" / "phase-winpepush1").resolve()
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


def sha256_range(p, off, n):
    h = hashlib.sha256()
    left = n
    with open(p, "rb") as f:
        f.seek(off)
        while left > 0:
            chunk = f.read(min(1 << 20, left))
            if not chunk:
                break
            h.update(chunk)
            left -= len(chunk)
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
    calc = crc(raw[:16] + b"\0" * 4 + raw[20:v[2]])
    return {"hsize": v[2], "crc_ok": v[3] == calc, "my": v[5], "alt": v[6],
            "first_usable": v[7], "last_usable": v[8], "ent_lba": v[10],
            "num": v[11], "ent_size": v[12], "ent_crc": v[13], "raw92": raw[:92]}


def parse_gpt(path):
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
            "entries_equal": praw == braw, "parts": parts, "entries_raw": praw}


def rename_entry(path, old, new, fix_crc=True):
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


def push_tool(*args):
    return run(nice_python([ROOT / "scripts" / "push-winpe-contents.py", *args]))


def deploy_tool(*args):
    return run(nice_python([ROOT / "scripts" / "deploy-winpe-pe.py", *args]))


def build_deployed(name, deploy=True):
    """make-gpt (1024 MiB, ESP 128 MiB) -> rename to userdata -> deploy pe."""
    p = SCRATCH / name
    r = run(nice_python([ROOT / "scripts" / "make-gpt.py", p, "--size-mib", 1024, "--esp-mib", 128]))
    check(f"build {name} via make-gpt.py", r.returncode == 0, r.stderr[-300:])
    rename_entry(p, "Windows", "userdata", fix_crc=True)
    if deploy:
        r = deploy_tool(p, "--execute")
        check(f"build {name}: deploy-winpe-pe --execute rc0", r.returncode == 0, f"rc={r.returncode}")
        g = parse_gpt(p)
        pe = g["parts"].get("pe")
        check(f"build {name}: pe [458786,2097117] present after deploy",
              pe is not None and pe["first"] == 458786 and pe["last"] == 2097117)
    return p


def make_pe_image(name="pe-small.bin", n=12345):
    p = SCRATCH / name
    pat = b"WINPE-PUSH1-SYNTHETIC\x00"
    data = (pat * ((n // len(pat)) + 1))[:n]
    p.write_bytes(data)
    return p, data


def write_at(p, off, data):
    with open(p, "r+b") as f:
        f.seek(off)
        f.write(data)


def read_at(p, off, n):
    with open(p, "rb") as f:
        f.seek(off)
        return f.read(n)


def test_a():
    print("== (a) dry-run: plan printed, IMAGE sha unchanged ==")
    p = build_deployed("a.img")
    pe_img, data = make_pe_image("pe-a.bin")
    g = parse_gpt(p)
    pe = g["parts"]["pe"]
    off = pe["first"] * SECTOR
    sha0 = sha256_file(p)
    r = push_tool(p, "--pe-image", pe_img)
    out = r.stdout + r.stderr
    check("a: dry-run rc0", r.returncode == 0, f"rc={r.returncode}")
    check("a: plan has LBA range, byte offset, bytes to write, remainder",
          f"[{pe['first']},{pe['last']}]" in out and f"byte_offset={off}" in out
          and f"bytes_to_write={len(data)}" in out and "remainder_untouched_bytes=" in out)
    check("a: IMAGE sha unchanged", sha256_file(p) == sha0)
    check("a: slice still not pe-image", read_at(p, off, len(data)) != data)


def test_b():
    print("== (b) execute: slice == pe-image, outside-slice + ESP/userdata untouched ==")
    p = build_deployed("b.img")
    pe_img, data = make_pe_image("pe-b.bin")
    pre = parse_gpt(p)
    pe, esp, userdata = pre["parts"]["pe"], pre["parts"]["esp"], pre["parts"]["userdata"]
    off = pe["first"] * SECTOR
    sent = {}
    for lab, o in (("esp", esp["first"] * SECTOR + 4096),
                   ("userdata", userdata["first"] * SECTOR + 8192),
                   ("just-before-slice", off - 128),
                   ("just-after-written", off + len(data)),
                   ("pe-tail", pe["last"] * SECTOR - 4096)):
        sent[lab] = (o, (lab.upper().replace("-", "_") + "!").encode() * 4)
        write_at(p, o, sent[lab][1])
    pre_prefix_sha = sha256_range(p, 0, off)
    pre_suffix_sha = sha256_range(p, off + len(data), p.stat().st_size - (off + len(data)))
    r = push_tool(p, "--pe-image", pe_img, "--execute")
    out = r.stdout + r.stderr
    check("b: execute rc0", r.returncode == 0, f"rc={r.returncode}")
    check("b: slice bytes == pe-image", read_at(p, off, len(data)) == data)
    check("b: prefix [0,pe_offset) sha unchanged", sha256_range(p, 0, off) == pre_prefix_sha)
    check("b: suffix [pe_offset+len,EOF) sha unchanged",
          sha256_range(p, off + len(data), p.stat().st_size - (off + len(data))) == pre_suffix_sha)
    for lab, (o, d) in sent.items():
        check(f"b: sentinel unchanged at {lab}", read_at(p, o, len(d)) == d)
    post = parse_gpt(p)
    check("b: GPT entries byte-identical (ESP/userdata/pe untouched)",
          post["entries_raw"] == pre["entries_raw"]
          and post["prim_crc_ok"] and post["bak_crc_ok"])
    check("b: verify line reports slice sha == pe-image sha",
          sha256_file(pe_img) in out and "verify slice sha256 == pe-image sha256" in out)


def test_c():
    print("== (c) oversize pe-image refused rc1, IMAGE unchanged ==")
    p = build_deployed("c.img")
    pre = parse_gpt(p)
    pe_bytes = (pre["parts"]["pe"]["last"] - pre["parts"]["pe"]["first"] + 1) * SECTOR
    big = SCRATCH / "pe-big.bin"
    with open(big, "wb") as f:
        f.truncate(pe_bytes + SECTOR)
    sha0 = sha256_file(p)
    r = push_tool(p, "--pe-image", big, "--execute")
    out = r.stdout + r.stderr
    check("c: oversize rc1", r.returncode == 1, f"rc={r.returncode}")
    check("c: no Traceback", "Traceback" not in out)
    check("c: refusal states both sizes",
          str(pe_bytes + SECTOR) in out and str(pe_bytes) in out and "exceeds" in out)
    check("c: IMAGE sha unchanged", sha256_file(p) == sha0)


def test_d():
    print("== (d) no-pe image refused rc1 ==")
    p = build_deployed("d.img", deploy=False)
    check("d: image indeed has no pe", "pe" not in parse_gpt(p)["parts"])
    pe_img, _ = make_pe_image("pe-d.bin", 4096)
    sha0 = sha256_file(p)
    r = push_tool(p, "--pe-image", pe_img, "--execute")
    out = r.stdout + r.stderr
    check("d: no-pe rc1", r.returncode == 1, f"rc={r.returncode}")
    check("d: no Traceback, names missing pe", "Traceback" not in out and "no partition named `pe`" in out)
    check("d: IMAGE sha unchanged", sha256_file(p) == sha0)


def test_e():
    print("== (e) truncated GPT: clean rc1, no Traceback ==")
    p = build_deployed("e.img")
    pe_img, _ = make_pe_image("pe-e.bin", 4096)
    with open(p, "r+b") as f:
        f.truncate(1500)
    r = push_tool(p, "--pe-image", pe_img, "--execute")
    out = r.stdout + r.stderr
    check("e: truncated rc1", r.returncode == 1, f"rc={r.returncode}")
    check("e: no Traceback", "Traceback" not in out)
    check("e: clean FAIL line", "FAIL" in out)


def test_extra():
    print("== extra) zero-size pe-image, IMAGE==pe-image, --whole refused ==")
    p = build_deployed("x.img")
    empty = SCRATCH / "pe-empty.bin"
    empty.write_bytes(b"")
    sha0 = sha256_file(p)
    r = push_tool(p, "--pe-image", empty, "--execute")
    check("extra: zero-size rc1 clean", r.returncode == 1 and "Traceback" not in (r.stdout + r.stderr)
          and "size is 0" in (r.stdout + r.stderr))
    r = push_tool(p, "--pe-image", p, "--execute")
    check("extra: IMAGE==pe-image rc1 clean", r.returncode == 1 and "Traceback" not in (r.stdout + r.stderr)
          and "same path" in (r.stdout + r.stderr))
    r = push_tool(p, "--pe-image", empty, "--whole")
    check("extra: --whole rc1 clean", r.returncode == 1 and "Traceback" not in (r.stdout + r.stderr))
    check("extra: IMAGE sha unchanged after refusals", sha256_file(p) == sha0)


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    return not SCRATCH.exists()


def run_seed():
    print("== seed: flip pe token (pe->pX, CRC stale) in tmp copy, expect FAIL rc1 ==")
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        p = build_deployed("seed.img")
        pe_img, _ = make_pe_image("pe-seed.bin", 4096)
        rename_entry(p, "pe", "pX", fix_crc=False)  # token flipped, CRCs now stale
        print("seed: renamed pe -> pX in tmp copy WITHOUT CRC fix")
        r = push_tool(p, "--pe-image", pe_img, "--execute")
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
    if ROOT.resolve() not in SCRATCH.parents or SCRATCH.name != "phase-winpepush1":
        print(f"BLOCKED: scratch escapes project tmp: {SCRATCH}", file=sys.stderr)
        return 2
    for rel in ("scripts/push-winpe-contents.py", "scripts/deploy-winpe-pe.py", "scripts/make-gpt.py"):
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
        test_b()
        test_c()
        test_d()
        test_e()
        test_extra()
    finally:
        gone = cleanup()
    check("cleanup: tmp/phase-winpepush1 absent", gone)
    print(f"RESULT {'PASS' if not FAILURES else 'FAIL'}: {len(FAILURES)} failure(s), {CHECKS} checks")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
