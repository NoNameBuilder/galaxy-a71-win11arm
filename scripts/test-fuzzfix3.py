#!/usr/bin/env python3
"""FUZZFIX3 harness. Stdlib only.

default                 validate FUZZFIX3-AUDIT.md + logs + live sha256 tokens,
                        rebuild FUZZ3 minimized representative cases in
                        tmp/phase-fuzzfix3/ from FUZZ3-AUDIT MINIMIZED_HEX,
                        run both scripts live (no Traceback, clean rc),
                        then remove scratch and assert absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token audit copy under tmp/phase-fuzzfix3/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Any other mode leaves the scratch dir absent. Exit 0=PASS 1=FAIL.
"""
import gzip
import hashlib
import shutil
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix3"
STAGE = ROOT / "scripts/stage-drivers.py"
EXTRACT = ROOT / "scripts/extract-stock-drivers.py"
PATCHES = ["patches/moorea-a71-subsys.patch", "patches/moorea-amss-subsys.patch",
           "patches/moorea-pil-pgm.patch", "patches/moorea-pil-ext-subsys.patch",
           "patches/audio-subsys-fix.patch", "patches/mcfg-subsys-fix.patch"]
NEEDLES = [
    "stage_cases=100 extract_cases=100 total_cases=200",
    "violations_total=0",
    "VERDICT NONE-FOUND",
    "verify-manifest-parse",
    "verify-manifest-shape",
    "stage-inf-decode",
    "stage-dsdt-hrv-int",
    "stage-dsdt-dir-read",
    "stage-manifest-dir-write",
    "stage-manifest-parent-mkdir",
    "stage-out-rmtree-file",
    "ext-image-open",
    "ext-out-mkdir",
    "ext-innerfv-unpack",
    "fuzz_cases_wall_s=27.6",
    "VERIFY PASS: 13 INFs",
    "extracted 42 drivers, missing 0",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix3-run.log": ["violations_total=0", "VERDICT NONE-FOUND",
                                    "fuzz_cases_wall_s=27.6"],
    "logs/phase-fuzzfix3-repro-prefix.log": ["repro verify-parse ff rc=1 traceback=True",
                                             "repro ext-innerfv-unpack rc=1 traceback=True"],
    "logs/phase-fuzzfix3-repro-postfix.log": ["repro ext-innerfv-unpack rc=1 traceback=False"],
}


def validate(text):
    fails = [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]
    for script in (STAGE, EXTRACT):
        try:
            digest = hashlib.sha256(script.read_bytes()).hexdigest()
        except Exception as e:
            fails.append(f"sha256 unreadable {script.name}: {e}")
            continue
        if digest not in text:
            fails.append(f"missing sha256 token for {script.name}: {digest[:16]}...")
    return fails


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def build_stage_seed(dst):
    """13 patch-target INFs from patch pre-images (FUZZ3 reverse-hunk method)."""
    hunks, targets, cur = {}, [], None
    for prel in PATCHES:
        for line in (ROOT / prel).read_text(errors="replace").splitlines():
            if line.startswith("+++ b/"):
                cur = line[6:].strip()
                if cur not in targets:
                    targets.append(cur)
                hunks.setdefault(cur, [])
            elif line.startswith("@@ ") and cur:
                start = int(line.split("@@")[1].split()[0].lstrip("-").split(",")[0])
                hunks[cur].append([start, []])
            elif cur and hunks[cur] and line[:1] in (" ", "-"):
                hunks[cur][-1][1].append(line[1:])
    for rel in targets:
        lines = []
        for start, pre in hunks[rel]:
            while len(lines) < start - 1:
                lines.append("; filler (fuzzfix3 seed)")
            lines.extend(pre)
        lines += ["", "; end fuzzfix3 seed"]
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(b"\xff\xfe" + "\r\n".join(lines).encode("utf-16-le") + b"\r\x00\n\x00")
    return targets


def _section(kind, payload):
    s = struct.pack("<I", (4 + len(payload)) | (kind << 24)) + payload
    return s + b"\x00" * (-len(s) % 4)


def build_extract_image(path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("extmod", EXTRACT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    entries, seed = [], 1
    for name in sorted(mod.DRIVERS):
        ui = name.encode("utf-16-le") + b"\x00\x00"
        pe = b"MZ" + bytes([seed % 251]) * 14
        dep = b"\x06" + bytes([seed % 251]) * 4
        body = b"".join([_section(0x15, ui), _section(0x10, pe), _section(0x13, dep)])
        hdr = bytearray(24)
        hdr[0:16] = uuid.UUID(int=seed).bytes_le
        hdr[0x12] = 0x07
        size = 24 + len(body)
        hdr[0x14] = size & 0xFF; hdr[0x15] = (size >> 8) & 0xFF; hdr[0x16] = (size >> 16) & 0xFF
        entries.append(bytes(hdr) + body); seed += 1
    total = 0x10008
    fv = bytearray(total)
    struct.pack_into("<Q", fv, 0x20, total)
    fv[0x28:0x2C] = b"_FVH"
    struct.pack_into("<H", fv, 0x30, 56)
    p = 56
    for e in entries:
        fv[p:p + len(e)] = e
        p += (len(e) + 7) & ~7
    path.write_bytes(gzip.compress(bytes(fv)))


def run(args):
    try:
        p = subprocess.run(["nice", "-n", "10", "python3"] + [str(a) for a in args],
                           capture_output=True, text=True, timeout=30)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "TIMEOUT"


def live_cases(fails):
    """Rebuild FUZZ3 minimized representatives from FUZZ3-AUDIT hex, run live."""
    fuzz3 = read_or_fail(ROOT / "FUZZ3-AUDIT.md")
    if fuzz3 is None:
        return
    hexmap = {}
    for line in fuzz3.splitlines():
        if line.startswith("MINIMIZED_HEX "):
            parts = line.split()
            if len(parts) == 3:
                hexmap[parts[1]] = parts[2]
    for cid in ("stage#004", "stage#013", "stage#018", "stage#035", "extract#096"):
        if cid not in hexmap:
            print(f"FAIL FUZZ3 hex missing: {cid}")
            fails.append(f"hex:{cid}")
    if fails:
        return
    work = SCRATCH / "live"
    sdir, edir = work / "stage", work / "extract"
    sdir.mkdir(parents=True, exist_ok=True); edir.mkdir(parents=True, exist_ok=True)
    targets = build_stage_seed(sdir / "src")
    build_extract_image(edir / "xbl.img")
    dsdt = ROOT / "acpi/extra-audio.dsl"
    checks = []

    def check(tag, args, want_rc, want_sub=None):
        rc, out, err = run(args)
        ok = rc == want_rc and "Traceback" not in err and (want_sub is None or want_sub in out + err)
        print(f"{'ok  ' if ok else 'FAIL'} live {tag}: rc={rc} traceback={'Traceback' in err}")
        if not ok:
            fails.append(f"live:{tag}:rc={rc}:err={(err.strip().splitlines() or [''])[0][:100]}")
        checks.append(ok)

    (sdir / "m-ff.json").write_bytes(bytes.fromhex(hexmap["stage#004"]))
    check("verify-parse(stage#004 ff)", [STAGE, "--verify", "--out", sdir / "src",
          "--manifest", sdir / "m-ff.json"], 1, "VERIFY FAIL: manifest unparseable")
    (sdir / "m-arr.json").write_bytes(bytes.fromhex(hexmap["stage#013"]))
    check("verify-shape(stage#013 [])", [STAGE, "--verify", "--out", sdir / "src",
          "--manifest", sdir / "m-arr.json"], 1, "VERIFY FAIL: manifest bad shape")
    (sdir / "o-nosha").mkdir(exist_ok=True)
    (sdir / "o-nosha/x.inf").write_bytes(b"\xff\xfe;\x00")
    (sdir / "m-nosha.json").write_text('{"infs":[{"path":"x.inf"}]}')
    check("verify-entry-nosha", [STAGE, "--verify", "--out", sdir / "o-nosha",
          "--manifest", sdir / "m-nosha.json"], 1, "HASH-MISMATCH")
    src2 = sdir / "src-badinf"; shutil.copytree(sdir / "src", src2)
    (src2 / targets[0]).write_bytes(bytes.fromhex(hexmap["stage#018"]))
    check("inf-decode(stage#018 fffe3b)", [STAGE, "--src", src2, "--out", sdir / "o-badinf",
          "--manifest", sdir / "m-badinf.json", "--dsdt", dsdt], 1, "FAIL: INF utf-16 decode failed")
    (sdir / "hrv.dsl").write_bytes(bytes.fromhex(hexmap["stage#035"]))
    check("dsdt-hrv(stage#035)", [STAGE, "--src", sdir / "src", "--out", sdir / "o-hrv",
          "--manifest", sdir / "m-hrv.json", "--dsdt", sdir / "hrv.dsl"], 0)
    (sdir / "dsdt-dir").mkdir(exist_ok=True)
    check("dsdt-dir", [STAGE, "--src", sdir / "src", "--out", sdir / "o-dsdir",
          "--manifest", sdir / "m-dsdir.json", "--dsdt", sdir / "dsdt-dir"], 1, "FAIL: cannot read DSDT")
    (sdir / "man-dir").mkdir(exist_ok=True)
    check("manifest-dir", [STAGE, "--src", sdir / "src", "--out", sdir / "o-mdir",
          "--manifest", sdir / "man-dir", "--dsdt", dsdt], 1, "FAIL: cannot write manifest")
    (sdir / "blocker-file").write_bytes(b"x")
    check("manifest-parent-file", [STAGE, "--src", sdir / "src", "--out", sdir / "o-mpar",
          "--manifest", sdir / "blocker-file/m.json", "--dsdt", dsdt], 1, "FAIL: cannot write manifest")
    (sdir / "out-file").write_bytes(b"x")
    check("out-is-file", [STAGE, "--src", sdir / "src", "--out", sdir / "out-file",
          "--manifest", sdir / "m-ofile.json", "--dsdt", dsdt], 0)
    check("ext-image-missing", [EXTRACT, edir / "nope.img", edir / "o1"], 1, "FAIL: cannot read image")
    (edir / "blocker-file").write_bytes(b"x")
    check("ext-out-is-file", [EXTRACT, edir / "xbl.img", edir / "blocker-file"], 1, "FAIL: cannot create out dir")
    (edir / "bad.img").write_bytes(bytes.fromhex(hexmap["extract#096"]))
    check("ext-innerfv(extract#096)", [EXTRACT, edir / "bad.img", edir / "o3"], 1,
          "no DXE firmware volume found")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX3-AUDIT.md")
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

    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        print("FAIL")
        return 1
    fails = []
    text = read_or_fail(ROOT / "FUZZFIX3-AUDIT.md")
    if text is None:
        print("FAIL")
        return 1
    fails += validate(text)
    if validate(text.replace("violations_total=0", "violations_total=9")):
        print("ok   seed(internal): flipped violations_total=0->9 rejected")
    else:
        print("FAIL seed(internal): flipped violations_total accepted")
        fails.append("seed-internal")
    if validate(text.replace("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")):
        print("ok   seed(internal): flipped verdict NONE-FOUND->VIOLATIONS-FOUND rejected")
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
    live_cases(fails)
    shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        print(f"FAIL scratch still present after cleanup: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
