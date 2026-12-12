#!/usr/bin/env python3
"""FUZZFIX2 harness. Stdlib only.

default                 validate FUZZFIX2-AUDIT.md + logs + new script shas,
                        rebuild the 9 FUZZ2 minimized cases live from
                        FUZZ2-AUDIT.md MINIMIZED_HEX in tmp/phase-fuzzfix2/,
                        assert clean rc (no Traceback), assert baselines,
                        then remove scratch and assert absent. PASS post-cleanup.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix2/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import hashlib, re, shutil, struct, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix2"
MU_SRC = Path("/home/signalss/a71/uefi")
NEEDLES = [
    "pack_cases=110 gpt_cases=110 total_cases=220",
    "violations_pack=0 violations_gpt=0 violations_total=0",
    "VERDICT FIXED",
    "VERDICT NONE-FOUND",
    "mode=pre cases=9 tracebacks=9",
    "mode=post cases=9 tracebacks=0",
    "out_bytes=1519616",
    "tiny_out_bytes=6144",
    "gpt_out_bytes=8388608",
    "fuzz_wall_s=33.5",
    "pack-toml-parse", "pack-toml-missing-key", "pack-toml-wrong-type",
    "pack-shim-short", "pack-workdir-mkdir", "pack-outparent-mkdir",
    "gpt-struct-entry", "gpt-out-open", "gpt-out-parent-mkdir",
    "esp=0 rc=0",
    "scripts/pack-bootimg.py sha256 d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a",
    "scripts/make-gpt.py sha256 703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix2-repro-pre.log": ["mode=pre cases=9 tracebacks=9"],
    "logs/phase-fuzzfix2-repro-post.log": ["mode=post cases=9 tracebacks=0"],
    "logs/phase-fuzzfix2-rerun.log": ["pack_cases=110 gpt_cases=110 total_cases=220",
                                      "violations_pack=0 violations_gpt=0 violations_total=0",
                                      "VERDICT NONE-FOUND", "fuzz_wall_s=33.5"],
    "logs/phase-fuzzfix2-baseline-pack-real.log": ["size=1519616", "pack-bootimg: OK"],
    "logs/phase-fuzzfix2-baseline-pack-tiny.log": ["size=6144", "pack-bootimg: OK"],
}
SCRIPT_SHAS = {
    "scripts/pack-bootimg.py": "d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a",
    "scripts/make-gpt.py": "703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0",
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run_live():
    """Rebuild fuzz2 minimized cases from FUZZ2-AUDIT hex; assert clean."""
    fails = []
    fuzz2 = read_or_fail(ROOT / "FUZZ2-AUDIT.md")
    if fuzz2 is None:
        return ["fuzz2-audit-unreadable"]
    hexes = {}
    for m in re.finditer(r"^MINIMIZED_HEX (\S+) ([0-9a-f]+)$", fuzz2, re.M):
        hexes[m.group(1)] = m.group(2)
    for cid in ("pack#018", "pack#012", "pack#006", "pack#064", "pack#069",
                "pack#075", "gpt#014", "gpt#007", "gpt#011"):
        if cid not in hexes:
            fails.append(f"no MINIMIZED_HEX for {cid} in FUZZ2-AUDIT.md")
    if fails:
        return fails
    pack = SCRATCH / "pack"; mu = pack / "mu"; gpt = SCRATCH / "gpt"
    if pack.exists():
        shutil.rmtree(pack)
    for d in ("Resources/Configs", "Resources/DTBs", "Resources/Scripts", "BootShim"):
        (mu / d).mkdir(parents=True)
    (mu / "Resources/Configs/a71.toml").write_text(
        (MU_SRC / "Resources/Configs/a71.toml").read_text().replace("0x300000", "0x40"))
    shim = bytearray((MU_SRC / "BootShim/BootShim.bin").read_bytes())
    struct.pack_into("<QQ", shim, 8, 0x9FC00000, 0x40)
    (mu / "BootShim/BootShim.bin").write_bytes(bytes(shim))
    (mu / "Resources/DTBs/a71.dtb").write_bytes((MU_SRC / "Resources/DTBs/a71.dtb").read_bytes()[:64])
    shutil.copyfile(MU_SRC / "Resources/ramdisk", mu / "Resources/ramdisk")
    shutil.copyfile(MU_SRC / "Resources/Scripts/mkbootimg.py", mu / "Resources/Scripts/mkbootimg.py")
    (pack / "seed.fd").write_bytes((ROOT / "out/SILICIUM_UEFI-windows8.fd").read_bytes()[:64])
    prist = SCRATCH / "pristine"
    prist.mkdir(exist_ok=True)
    for name, src in [("a71.toml", mu / "Resources/Configs/a71.toml"),
                      ("BootShim.bin", mu / "BootShim/BootShim.bin"),
                      ("seed.fd", pack / "seed.fd"),
                      ("a71.dtb", mu / "Resources/DTBs/a71.dtb"),
                      ("ramdisk", mu / "Resources/ramdisk")]:
        shutil.copyfile(src, prist / name)

    def reset():
        shutil.copyfile(prist / "a71.toml", mu / "Resources/Configs/a71.toml")
        shutil.copyfile(prist / "BootShim.bin", mu / "BootShim/BootShim.bin")
        shutil.copyfile(prist / "seed.fd", pack / "seed.fd")
        shutil.copyfile(prist / "a71.dtb", mu / "Resources/DTBs/a71.dtb")
        shutil.copyfile(prist / "ramdisk", mu / "Resources/ramdisk")
        w = pack / "work"
        if w.is_dir():
            shutil.rmtree(w)
        elif w.exists():
            w.unlink()
        for n in ("workfile", "blocker"):
            p = pack / n
            if p.is_dir():
                shutil.rmtree(p)
            elif p.exists():
                p.unlink()
            p.write_bytes(b"x")
        if gpt.exists():
            shutil.rmtree(gpt)
        gpt.mkdir(parents=True)
        (gpt / "outdir").mkdir()
        (gpt / "blocker").write_bytes(b"x")

    def runc(cmd):
        return subprocess.run(["nice", "-n", "10"] + cmd, capture_output=True,
                              text=True, timeout=20, cwd=str(ROOT))

    def pack_cmd():
        return [sys.executable, "scripts/pack-bootimg.py", "--fd", "tmp/phase-fuzzfix2/pack/seed.fd",
                "--mu-src", "tmp/phase-fuzzfix2/pack/mu", "--work-dir", "tmp/phase-fuzzfix2/pack/work",
                "--out", "tmp/phase-fuzzfix2/pack/out.img"]

    cases = [
        ("pack#018", "toml"), ("pack#012", "toml"), ("pack#006", "toml"),
        ("pack#064", "shim"), ("pack#069", "packargs"), ("pack#075", "packargs"),
        ("gpt#014", "gptargs"), ("gpt#007", "gptargs"), ("gpt#011", "gptargs"),
    ]
    rel = "tmp/phase-fuzzfix2"
    for cid, kind in cases:
        reset()
        data = bytes.fromhex(hexes[cid])
        if kind == "toml":
            (mu / "Resources/Configs/a71.toml").write_bytes(data)
            cmd = pack_cmd()
        elif kind == "shim":
            (mu / "BootShim/BootShim.bin").write_bytes(data)
            cmd = pack_cmd()
        elif kind == "packargs":
            cmd = [sys.executable, "scripts/pack-bootimg.py"] + data.decode().replace("tmp/phase-fuzz2", rel).split(" ")
        else:
            cmd = [sys.executable, "scripts/make-gpt.py"] + data.decode().replace("tmp/phase-fuzz2", rel).split(" ")
        try:
            r = runc(cmd)
        except Exception as e:
            fails.append(f"{cid} run exception: {e}")
            continue
        ok = r.returncode == 1 and "Traceback" not in r.stderr
        print(f"ok   live {cid}: rc={r.returncode} traceback={'Traceback' in r.stderr}" if ok
              else f"FAIL live {cid}: rc={r.returncode} traceback={'Traceback' in r.stderr} stderr={r.stderr[:200]!r}")
        if not ok:
            fails.append(f"live {cid} rc={r.returncode}")
    # baselines live: tiny pack rc0, gpt rc0, esp=0 preserved rc0
    reset()
    r = runc(pack_cmd())
    if r.returncode == 0 and (pack / "out.img").stat().st_size == 6144 and "Traceback" not in r.stderr:
        print("ok   live baseline tiny pack rc=0 out_bytes=6144")
    else:
        fails.append(f"baseline tiny pack rc={r.returncode}")
    for label, esp, expect in [("gpt_baseline", "1", 8388608), ("gpt_esp0", "0", 8388608)]:
        out = SCRATCH / f"{label}.img"
        if out.exists():
            out.unlink()
        r = runc([sys.executable, "scripts/make-gpt.py", str(out.relative_to(ROOT)),
                  "--size-mib", "8", "--esp-mib", esp])
        if r.returncode == 0 and out.stat().st_size == expect and "Traceback" not in r.stderr:
            print(f"ok   live baseline {label} rc=0 out_bytes={expect}" + (" ESP=[34,33] preserved" if esp == "0" else ""))
        else:
            fails.append(f"baseline {label} rc={r.returncode}")
    return fails


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX2-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(text.replace("violations_total=0", "violations_total=9"))
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total=0->9 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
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
    text = read_or_fail(ROOT / "FUZZFIX2-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    for rel, want in SCRIPT_SHAS.items():
        got = sha256(ROOT / rel)
        if got == want:
            print(f"ok   sha256 {rel} == {want[:16]}...")
        else:
            print(f"FAIL sha256 {rel}: got {got} want {want}")
            fails.append(f"sha:{rel}")
    flipped = text.replace("violations_total=0", "violations_total=9")
    if validate(flipped):
        print("ok   seed(internal): flipped violations_total=0->9 rejected")
    else:
        print("FAIL seed(internal): flipped violations accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("VERDICT FIXED", "VERDICT VIOLATIONS-FOUND")
    if validate(flipped2):
        print("ok   seed(internal): flipped verdict FIXED->VIOLATIONS-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    try:
        fails += run_live()
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
