#!/usr/bin/env python3
"""FUZZ7/FUZZFIX7 harness. Stdlib only, text tokens + live spot-check.

default                 validate FUZZ7-AUDIT.md + FUZZFIX7-AUDIT.md + logs;
                        live spot-check in tmp/phase-fuzz7/ (cleaned after);
                        PASS only if scratch absent at end.
<path>                  validate that audit file instead (flipped tmp FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz7/,
                        validate it must FAIL, clean scratch, exit 1 (expected).
Exit 0=PASS 1=FAIL.
"""
import hashlib, shutil, struct, subprocess, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz7"
SECTOR = 512
NEEDLES = [
    "deploy_cases=102 push_cases=100 total_cases=202",
    "violations_deploy=0 violations_push=0 violations_total=0",
    "VERDICT NONE-FOUND",
    "rc_dist_deploy: rc=0x2, rc=1x96, rc=2x4",
    "rc_dist_push: rc=0x22, rc=1x73, rc=2x5",
    "dry_cases=178 execute_cases=24",
    "max_case_s=0.132",
    "fuzz_cases_wall_s=33.7",
    "total_wall_s=34.1",
    "rng_seed=20261218",
    "MINIMIZED none: no violations to minimize (violations_total=0)",
    "20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9",
    "b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca",
]
FIX_NEEDLES = [
    "RESULT PASS: 0 failure(s), 48 checks",
    "RESULT PASS: 0 failure(s), 37 checks",
    "0 groups, 0 fixes, 0 lines changed",
]
LOG_NEEDLES = {
    "logs/phase-fuzz7-run.log": ["deploy_cases=102 push_cases=100 total_cases=202",
                                  "violations_deploy=0 violations_push=0 violations_total=0",
                                  "VERDICT NONE-FOUND", "fuzz_cases_wall_s=33.7",
                                  "rc_dist_deploy: rc=0x2, rc=1x96, rc=2x4",
                                  "rc_dist_push: rc=0x22, rc=1x73, rc=2x5"],
    "logs/phase-fuzz7-minimize.log": ["MINIMIZED none: no violations to minimize (violations_total=0)",
                                       "total_wall_s=34.1", "VERDICT NONE-FOUND"],
    "logs/phase-fuzz7-baseline-push1.log": ["RESULT PASS: 0 failure(s), 48 checks"],
    "logs/phase-fuzz7-baseline-deploy1.log": ["RESULT PASS: 0 failure(s), 37 checks"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def nice_py(script, *args):
    exe = shutil.which("nice")
    cmd = ([exe, "-n", "10"] if exe else []) + [sys.executable, str(script)]
    return cmd + [str(a) for a in args]


def run_live():
    """Live fixed-behaviour spot-check. Returns list of failure strings."""
    fails = []
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        pe = SCRATCH / "pe.bin"
        pe.write_bytes(b"FUZZ7-SYNTHETIC-PE\x00" * 100)
        # build small synthetic GPT, rename Windows->userdata (CRC-fixed)
        img = SCRATCH / "userdata.img"
        r = subprocess.run(nice_py(ROOT / "scripts/make-gpt.py", img, "--size-mib", 6, "--esp-mib", 1),
                           capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            return [f"make-gpt failed rc={r.returncode}"]
        rename_entry(img, "Windows", "userdata")
        before = sha_file(img)
        r = subprocess.run(nice_py(ROOT / "scripts/deploy-winpe-pe.py", img, "--pe-image", pe),
                           capture_output=True, text=True, timeout=10)
        out = (r.stdout or "") + (r.stderr or "")
        # 6MiB userdata is undersize for the 838825984B shrink: clean rc1, sha-stable
        if r.returncode != 1 or "Traceback" in out or "FAIL" not in out:
            fails.append(f"deploy dry undersize rc={r.returncode} tb={'Traceback' in out}")
        if sha_file(img) != before:
            fails.append("deploy dry-run modified image sha")
        # truncated image: deploy + push both clean rc1, no Traceback
        trunc = SCRATCH / "trunc.img"
        data = img.read_bytes()[:1500]
        trunc.write_bytes(data)
        for script, extra in (("deploy-winpe-pe.py", []), ("push-winpe-contents.py", [])):
            r = subprocess.run(nice_py(ROOT / f"scripts/{script}", trunc, "--pe-image", pe, *extra),
                               capture_output=True, text=True, timeout=10)
            out = (r.stdout or "") + (r.stderr or "")
            if r.returncode != 1 or "Traceback" in out or "FAIL" not in out:
                fails.append(f"{script} truncated rc={r.returncode} tb={'Traceback' in out}")
        # push dry-run on pe-renamed synthetic: rc0, sha-stable
        img2 = SCRATCH / "pe.img"
        r = subprocess.run(nice_py(ROOT / "scripts/make-gpt.py", img2, "--size-mib", 6, "--esp-mib", 1),
                           capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            fails.append(f"make-gpt2 rc={r.returncode}")
        else:
            rename_entry(img2, "Windows", "pe")
            before2 = sha_file(img2)
            r = subprocess.run(nice_py(ROOT / "scripts/push-winpe-contents.py", img2, "--pe-image", pe),
                               capture_output=True, text=True, timeout=10)
            out = (r.stdout or "") + (r.stderr or "")
            if r.returncode != 0 or "Traceback" in out:
                fails.append(f"push dry rc={r.returncode} tb={'Traceback' in out} out={out[:200]!r}")
            if sha_file(img2) != before2:
                fails.append("push dry-run modified image sha")
        return fails
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


def rename_entry(path, old, new):
    total = path.stat().st_size // SECTOR
    with open(path, "r+b") as f:
        for my_lba in (1, total - 1):
            f.seek(my_lba * SECTOR)
            raw = bytearray(f.read(SECTOR))
            hsize = struct.unpack_from("<I", raw, 12)[0]
            ent_lba = struct.unpack_from("<Q", raw, 72)[0]
            num = struct.unpack_from("<I", raw, 80)[0]
            esz = struct.unpack_from("<I", raw, 84)[0]
            f.seek(ent_lba * SECTOR)
            entries = bytearray(f.read(num * esz))
            done = False
            for i in range(num):
                off = i * esz
                nm = bytes(entries[off + 56:off + esz]).decode("utf-16-le").split("\0")[0]
                if nm.lower() == old.lower():
                    entries[off + 56:off + esz] = new.encode("utf-16-le").ljust(esz - 56, b"\0")
                    done = True
            assert done, old
            f.seek(ent_lba * SECTOR)
            f.write(bytes(entries))
            struct.pack_into("<I", raw, 88, crc(bytes(entries)))
            struct.pack_into("<I", raw, 16, 0)
            struct.pack_into("<I", raw, 16, crc(bytes(raw[:16]) + b"\0" * 4 + bytes(raw[20:hsize])))
            f.seek(my_lba * SECTOR)
            f.write(bytes(raw))


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZ7-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("deploy_cases=102", "deploy_cases=101")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped deploy_cases=102->101 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        shutil.rmtree(SCRATCH, ignore_errors=True)
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(ROOT / "FUZZ7-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    fix_text = read_or_fail(ROOT / "FUZZFIX7-AUDIT.md")
    if fix_text is None:
        fails.append("missing FUZZFIX7-AUDIT.md")
    else:
        for n in NEEDLES:
            if n not in fix_text and n not in ("rc_dist_deploy: rc=0x2, rc=1x96, rc=2x4",
                                                "rc_dist_push: rc=0x22, rc=1x73, rc=2x5",
                                                "dry_cases=178 execute_cases=24", "max_case_s=0.132",
                                                "MINIMIZED none: no violations to minimize (violations_total=0)"):
                print(f"FAIL FUZZFIX7 missing token: {n[:80]}")
                fails.append(f"fix:{n[:40]}")
        for n in FIX_NEEDLES:
            if n not in fix_text:
                print(f"FAIL FUZZFIX7 missing token: {n[:80]}")
                fails.append(f"fix:{n[:40]}")
    for old, new in (("deploy_cases=102", "deploy_cases=101"), ("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")):
        if validate(text.replace(old, new)):
            print(f"ok   seed(internal): flipped {old}->{new} rejected")
        else:
            print(f"FAIL seed(internal): flipped {old} accepted")
            fails.append("seed-internal")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    if SCRATCH.exists():
        print(f"note scratch present at start (live check will rebuild+clean): {SCRATCH}")
    live_fails = run_live()
    for f in live_fails:
        print(f"FAIL live: {f}")
        fails.append(f"live:{f}")
    if not live_fails:
        print("ok   live: deploy dry sha-stable rc1-clean, trunc deploy+push rc1 no-Traceback, push dry rc0 sha-stable")
    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
