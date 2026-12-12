#!/usr/bin/env python3
"""FUZZFIX21 harness. Stdlib only.

default                 validate FUZZ21-AUDIT.md + FUZZFIX21-AUDIT.md + logs +
                        script shas; live spots in tmp/phase-fuzzfix21/
                        (valid write + independent reparse CRCs; esp=0
                        overlap-input refuse rc1 clean; entry() name-oversize
                        guard; WINPEREAL1 geometry 1024MiB sparse renamed
                        Windows->userdata + deploy dry-run plan ranges);
                        then remove scratch and assert absent. PASS.
<path>                  validate that audit file instead (tmp seed flip FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix21/,
                        validate must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import hashlib, importlib.util, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix21"
LIVE = SCRATCH / "live"
SEED = 20261233

FUZZ_NEEDLES = [
    "seed=20261233",
    "cases_executed=159 cases_math_skipped=14 cases_generated=173 api_probes=13",
    "violations_cli=7 write_bug=7 api_violations=6 violations_total=13",
    "consumer_checked=21 consumer_parse_failures=6",
    "rc=0x50 rc=1x93 rc=2x16",
    "fuzz_wall_s=27.6",
    "VERDICT VIOLATIONS-FOUND",
    "name_oversize=NOT-REACHABLE-VIA-CLI",
    "703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0",
    "scripts/make-gpt.py sha256 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff",
    "ESP=[34,262177] Windows=[262178,2097117]",
    "entry0-inverted:[34,33]",
]
FIX_NEEDLES = [
    "VERDICT FIXED",
    "VERDICT NONE-FOUND",
    "cases_executed=159 cases_math_skipped=14",
    "violations_total=0",
    "rc=0x43 rc=1x100 rc=2x16",
    "fuzz_wall_s=20.8",
    "api_probes=13 api_violations=0",
    "consumer_parse_failures=0",
    "esp-mib must be >= 1",
    "scripts/make-gpt.py sha256 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff",
    "name_oversize=GUARDED-REJECT-VALUEERROR",
    "overlap_input=REFUSED-RC1-CLEAN",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix21-run-pre.log": ["cases_executed=159", "violations_total=13", "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzzfix21-run-post.log": ["violations_total=0", "VERDICT NONE-FOUND", "fuzz_wall_s=20.8"],
}
SCRIPT_SHAS = {
    "scripts/make-gpt.py": "8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff",
    "scripts/deploy-winpe-pe.py": "20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9",
}

def validate(text, needles):
    return [f"missing token: {n[:80]}" for n in needles if n not in text]

def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None

def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF

def runc(cmd):
    return subprocess.run(["nice", "-n", "10"] + cmd, capture_output=True, text=True, timeout=20, cwd=str(ROOT))

def rel(p):
    return str(p.relative_to(ROOT))

def reparse(path, expect_names):
    """Independent GPT validator. Returns error list."""
    errs = []
    size = path.stat().st_size
    if size % 512:
        return [f"size-not-sector-multiple:{size}"]
    total = size // 512
    with open(path, "rb") as f:
        def at(off, n):
            f.seek(off); d = f.read(n)
            if len(d) != n: errs.append(f"short-read@{off}")
            return d
        pmbr = at(446, 66)
        if pmbr[64:66] != b"\x55\xaa" or pmbr[4] != 0xEE:
            errs.append("PMBR")
        def hdr(raw, what):
            if raw[:8] != b"EFI PART":
                errs.append(f"{what}-sig"); return {}
            (_s, rev, hsize, hcrc, _r, my, alt, fu, lu, guid, elba, num, esz, ecrc) = struct.unpack_from("<8sIIIIQQQQ16sQIII", raw, 0)
            if rev != 0x00010000 or hsize != 92: errs.append(f"{what}-rev/hsize")
            if crc(raw[:16] + b"\0"*4 + raw[20:92]) != hcrc: errs.append(f"{what}-header-crc")
            return dict(my=my, alt=alt, fu=fu, lu=lu, guid=guid, elba=elba, num=num, esz=esz, ecrc=ecrc)
        prim = hdr(at(512, 512), "prim"); bak = hdr(at((total-1)*512, 512), "bak")
        if prim.get("my") != 1 or prim.get("alt") != total-1 or prim.get("fu") != 34 or prim.get("lu") != total-34 or prim.get("elba") != 2 or prim.get("num") != 32 or prim.get("esz") != 128:
            errs.append(f"prim-fields:{prim}")
        if bak.get("my") != total-1 or bak.get("alt") != 1 or bak.get("elba") != total-33:
            errs.append(f"bak-fields:{bak}")
        if prim and bak and (prim["guid"] != bak["guid"] or prim["ecrc"] != bak["ecrc"]):
            errs.append("bak-vs-prim")
        ent_n = prim.get("num", 32) * prim.get("esz", 128) if prim else 4096
        pe = at(1024, ent_n); be = at((total-33)*512, ent_n)
        if pe != be: errs.append("entries-prim!=bak")
        if prim and crc(pe) != prim["ecrc"]: errs.append("entries-crc")
        parts = []
        for i in range(prim.get("num", 32) if prim else 32):
            e = pe[i*128:(i+1)*128]
            if e[:16] == b"\0"*16: continue
            _t, _u, first, last, _a = struct.unpack_from("<16s16sQQQ", e, 0)
            name = e[56:].decode("utf-16-le").split("\0")[0]
            if first > last: errs.append(f"entry{i}-inverted:[{first},{last}]")
            if prim and (first < prim["fu"] or last > prim["lu"]): errs.append(f"entry{i}-out-of-usable")
            parts.append((name, first, last))
        if [(n, a, b) for n, a, b in parts] != expect_names:
            errs.append(f"parts:{parts} != {expect_names}")
        srt = sorted(parts, key=lambda x: x[1])
        for a, b in zip(srt, srt[1:]):
            if b[1] <= a[2]: errs.append(f"overlap:{a} vs {b}")
    return errs

def rename_windows_to_userdata(path):
    total = path.stat().st_size // 512
    with open(path, "r+b") as f:
        f.seek(1024); ent = bytearray(f.read(4096))
        ent[128+56:128+128] = "userdata".encode("utf-16-le").ljust(72, b"\0")
        ecrc = crc(bytes(ent))
        for ent_off, hdr_off in [(1024, 512), ((total-33)*512, (total-1)*512)]:
            f.seek(ent_off); f.write(bytes(ent))
            f.seek(hdr_off); h = bytearray(f.read(92))
            struct.pack_into("<I", h, 88, ecrc); struct.pack_into("<I", h, 16, 0)
            struct.pack_into("<I", h, 16, crc(bytes(h)))
            f.seek(hdr_off); f.write(bytes(h))

def run_live():
    fails = []
    LIVE.mkdir(parents=True, exist_ok=True)
    writer = [sys.executable, "scripts/make-gpt.py"]
    # spot 1: valid write + independent reparse (CRCs ok)
    out = LIVE / "valid8.img"
    r = runc(writer + [rel(out), "--size-mib", "8", "--esp-mib", "1"])
    errs = reparse(out, [("ESP", 34, 2081), ("Windows", 2082, 16349)]) if out.is_file() and r.returncode == 0 else ["not-rc0"]
    alloc = out.stat().st_blocks * 512 if out.exists() else -1
    if r.returncode == 0 and not errs and "ESP=[34,2081]" in r.stdout and "Traceback" not in r.stderr and alloc <= 67108864:
        print(f"ok   live valid8 rc=0 reparse CRCs/ranges ok alloc={alloc}")
    else:
        print(f"FAIL live valid8 rc={r.returncode} errs={errs} stdout={r.stdout!r} stderr={r.stderr[:200]!r}")
        fails.append("live-valid8")
    # spot 2: overlap/inverted input (esp=0) refuse rc1 clean, no file
    out0 = LIVE / "esp0.img"
    r = runc(writer + [rel(out0), "--size-mib", "8", "--esp-mib", "0"])
    if r.returncode == 1 and "esp-mib must be >= 1" in r.stderr and "Traceback" not in r.stderr and not out0.exists():
        print("ok   live overlap-input esp=0 rc=1 clean refuse, no file (overlap_input=REFUSED-RC1-CLEAN)")
    else:
        print(f"FAIL live esp0 rc={r.returncode} exists={out0.exists()} stderr={r.stderr[:200]!r}")
        fails.append("live-esp0")
    # spot 3: name-oversize verdict (entry() API; CLI names are fixed)
    spec = importlib.util.spec_from_file_location("make_gpt_harness", ROOT / "scripts/make-gpt.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    name_ok = len(mod.entry(mod.ESP_TYPE, uuid.uuid4(), 34, 35, "A"*36)) == 128
    try:
        mod.entry(mod.ESP_TYPE, uuid.uuid4(), 34, 35, "A"*37); name_rej = False
    except ValueError:
        name_rej = True
    if name_ok and name_rej:
        print("ok   live name-oversize 36 OK / 37 rejected (name_oversize=GUARDED-REJECT-VALUEERROR)")
    else:
        print(f"FAIL live name-oversize ok36={name_ok} rej37={name_rej}")
        fails.append("live-name")
    # spot 4: WINPEREAL1 geometry (1024MiB sparse) + rename + deploy dry-run
    big = LIVE / "winpereal1024.img"
    r = runc(writer + [rel(big), "--size-mib", "1024", "--esp-mib", "128"])
    errs = reparse(big, [("ESP", 34, 262177), ("Windows", 262178, 2097117)]) if big.is_file() and r.returncode == 0 else ["not-rc0"]
    alloc = big.stat().st_blocks * 512 if big.exists() else -1
    if r.returncode == 0 and not errs and alloc <= 67108864:
        print(f"ok   live winpereal writer ESP=[34,262177] Windows=[262178,2097117] sparse alloc={alloc}")
    else:
        print(f"FAIL live winpereal rc={r.returncode} errs={errs} alloc={alloc}")
        fails.append("live-winpereal-writer")
        return fails
    rename_windows_to_userdata(big)
    errs = reparse(big, [("ESP", 34, 262177), ("userdata", 262178, 2097117)])
    d = runc([sys.executable, "scripts/deploy-winpe-pe.py", rel(big)])
    plan_ok = ("[262178,458785]" in d.stdout and "[458786,2097117]" in d.stdout and "INFO image=" in d.stdout)
    if not errs and d.returncode == 0 and plan_ok and "Traceback" not in (d.stderr or ""):
        print("ok   live winpereal deploy dry-run rc=0 PLAN userdata [262178,458785] pe [458786,2097117]")
    else:
        print(f"FAIL live winpereal deploy rc={d.returncode} reparse={errs} stdout_tail={d.stdout.strip()[-300:]!r}")
        fails.append("live-winpereal-deploy")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    fix_text = read_or_fail(ROOT / "FUZZFIX21-AUDIT.md")
    if arg == "--seed":
        if fix_text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(fix_text.replace("violations_total=0", "violations_total=9"))
        fails = validate(seed_path.read_text(errors="replace"), FIX_NEEDLES)
        print(f"seed: flipped violations_total=0->9 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        f1 = validate(text, FIX_NEEDLES); f2 = validate(text, FUZZ_NEEDLES)
        fails = f1 if len(f1) <= len(f2) else f2
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    fuzz_text = read_or_fail(ROOT / "FUZZ21-AUDIT.md")
    if fuzz_text is not None:
        ff = validate(fuzz_text, FUZZ_NEEDLES)
        for f in ff: print(f"FAIL FUZZ21 {f}")
        fails += [f"fuzz21:{x}" for x in ff]
    if fix_text is not None:
        ff = validate(fix_text, FIX_NEEDLES)
        for f in ff: print(f"FAIL FUZZFIX21 {f}")
        fails += [f"fuzzfix21:{x}" for x in ff]
    for relpath, want in SCRIPT_SHAS.items():
        got = sha256(ROOT / relpath)
        if got == want:
            print(f"ok   sha256 {relpath} == {want[:16]}...")
        else:
            print(f"FAIL sha256 {relpath}: got {got} want {want}")
            fails.append(f"sha:{relpath}")
    if fix_text is not None:
        if validate(fix_text.replace("violations_total=0", "violations_total=9"), FIX_NEEDLES):
            print("ok   seed(internal): flipped violations_total=0->9 rejected")
        else:
            print("FAIL seed(internal): flipped violations accepted"); fails.append("seed-internal")
        if validate(fix_text.replace("VERDICT FIXED", "VERDICT VIOLATIONS-FOUND"), FIX_NEEDLES):
            print("ok   seed(internal): flipped verdict FIXED rejected")
        else:
            print("FAIL seed(internal): flipped verdict accepted"); fails.append("seed-internal-verdict")
    for relpath, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / relpath)
        if lt is None:
            fails.append(f"log-missing:{relpath}"); continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {relpath}: {n[:80]}")
                fails.append(f"log:{relpath}:{n[:40]}")
    try:
        fails += run_live()
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
