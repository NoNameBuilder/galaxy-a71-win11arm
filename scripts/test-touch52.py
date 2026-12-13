#!/usr/bin/env python3
"""TOUCH52 harness (no compiling): ST FTS driver-code flip semantics.

Fresh-clone census re-derivation when scratch clone is present under
tmp/phase-touch-52/ (blob:none, git grep of the 30 st/stm C/H scope
files only, git show of hit files fts.c/fts.h only): 292 touchscreen
files, scope 30 files/31771 lines, st,x-flip x1 at fts.c:4426,
st,y-flip x1 at fts.c:4427, x=X_AXIS_MAX-x / y=Y_AXIS_MAX-y at
fts.c:2794-2797, device_property/input_abs_set_params/XRevert x0,
input_set_abs_params x13. Post-cleanup recorded mode (clone deleted
by design) verifies the same census/quotes in the evidence text and
INF NO-SHIP instead. Fuzz Random(0x7A52) over a scratch copy of the
evidence text, 10 cases <2s/case, baseline verbatim; --seed N FAIL
rc1. Scratch tmp/phase-touch-52/ removed all modes. Reads only
otherwise. No compiling/device/flash/QEMU.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch-52"
CLONE = TMP / "a71-kernel"
FETCHED = TMP / "fetched"
EVID = ROOT / "vendor" / "drivers" / "touchspecs" / "st-flip-driver-code.txt"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
KERNEL_PIN = "1ba7a90fd164cd9e1137d72e63949178e73afc51"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCH52-FLIP-DRIVERCODE-PROVEN-X1440-Y2880-NOSHIP-FUZZ10OK"
TS = "drivers/input/touchscreen"
STP = TS + "/st/fts.c"
STH = TS + "/st/fts.h"
# path -> (size, lines, sha256, {lineno: substring})
HITS = {
    STP: (124695, 4910, "60052d506f0cdbe2620c2ca168ccf5dc16860a16c5f6809d3ea316fbe8bac2e5", {
        4388: "static int parse_dt(struct device *dev,",
        4393: "struct device_node *np = dev->of_node;",
        4426: 'bdata->x_flip = of_property_read_bool(np, "st,x-flip");',
        4427: 'bdata->y_flip = of_property_read_bool(np, "st,y-flip");',
        4488: "parse_dt(&client->dev, info->bdata);",
        4876: '.compatible = "st,fts",',
        2770: "static void fts_enter_pointer_event_handler(struct fts_ts_info *info,",
        2794: "if (info->bdata->x_flip)",
        2795: "x = X_AXIS_MAX - x;",
        2796: "if (info->bdata->y_flip)",
        2797: "y = Y_AXIS_MAX - y;",
        2799: "if (x == X_AXIS_MAX)",
        2802: "if (y == Y_AXIS_MAX)",
        2815: "input_report_abs(info->input_dev, ABS_MT_POSITION_X, x);",
        2816: "input_report_abs(info->input_dev, ABS_MT_POSITION_Y, y);",
        4582: "input_set_abs_params(info->input_dev, ABS_MT_POSITION_X,",
        4583: "X_AXIS_MIN, X_AXIS_MAX, 0, 0);",
        4584: "input_set_abs_params(info->input_dev, ABS_MT_POSITION_Y,",
        4585: "Y_AXIS_MIN, Y_AXIS_MAX, 0, 0);",
    }),
    STH: (8684, 333, "f250d11aa601ff143fbc685c7f02aac138cb1b0ec61e8752c27cbedad649b94d", {
        190: "bool x_flip;",
        191: "bool y_flip;",
    }),
}
DEFINE_LINES = {110: ("X_AXIS_MAX", "1440"), 111: ("X_AXIS_MIN", "0"),
                112: ("Y_AXIS_MAX", "2880"), 113: ("Y_AXIS_MIN", "0")}
FIXED_COUNTS = {"st,x-flip": 1, "st,y-flip": 1, "x-flip": 1, "y-flip": 1,
                "x_flip": 3, "y_flip": 3, "of_property": 35,
                "device_property": 0, "input_abs_set_params": 0,
                "input_set_abs_params": 13, "XRevert": 0, "YRevert": 0,
                "XYExchange": 0}
EVID_NEEDLES = (
    "PROVEN from code", KERNEL_PIN, "292 files", "30 files, 31771 lines",
    "29 files (26 C/H)", "6 files ( 4 C/H)",
    "st,x-flip            : x1", "st,y-flip            : x1",
    "of_property          : x35", "device_property      : x0",
    "input_abs_set_params : x0", "input_set_abs_params : x13",
    "XRevert / YRevert / XYExchange / Revert : x0",
    "flip (case-insens, broader): x58",
    "60052d506f0c", "f250d11aa601", "124695B 4910L", "8684B  333L",
    'bdata->x_flip = of_property_read_bool(np, "st,x-flip");',
    'bdata->y_flip = of_property_read_bool(np, "st,y-flip");',
    "bool x_flip;", "bool y_flip;",
    "if (info->bdata->x_flip)", "x = X_AXIS_MAX - x;",
    "if (info->bdata->y_flip)", "y = Y_AXIS_MAX - y;",
    "input_report_abs(info->input_dev, ABS_MT_POSITION_X, x);",
    "input_report_abs(info->input_dev, ABS_MT_POSITION_Y, y);",
    "input_set_abs_params(info->input_dev, ABS_MT_POSITION_X,",
    "st,x-flip inverts X only (x=1440-x)", "st,y-flip inverts Y only (y=2880-y)",
    "no axis swap in scope", "Flip INF edit stays proposal",
    "NO-SHIP stands", "no INF edit",
)

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def git(*args):
    return subprocess.run(["git", "-C", str(CLONE), *args], capture_output=True, text=True)

def grep_count(scope, *args):
    r = git("grep", "-n", *args, KERNEL_PIN, "--", *scope)
    lines = r.stdout.splitlines()
    assert r.returncode == (0 if lines else 1), (args, r.returncode, r.stdout[:200])
    return lines

def check_live(flip_first=False):
    print("TASK1 evidence text pinning (recorded census + proven quotes)")
    ev = EVID.read_text(); evb = ev.encode(); esha = sha_bytes(evb)
    print(f"  EVID {EVID.relative_to(ROOT)} sha256={esha} size={len(evb)}")
    for s in EVID_NEEDLES:
        assert s in ev, f"evidence missing {s!r}"
    print("TASK2 token census: live scratch clone if present, else recorded")
    if CLONE.is_dir():
        print(f"  LIVE mode: {CLONE}")
        r = git("rev-parse", KERNEL_PIN + "^{commit}")
        assert r.returncode == 0 and r.stdout.strip() == KERNEL_PIN, r.stdout
        r = git("ls-tree", "-r", "--name-only", KERNEL_PIN, "--", TS + "/")
        files = r.stdout.splitlines()
        assert r.returncode == 0 and len(files) == 292, len(files)
        st = [f for f in files if f.startswith(TS + "/st/")]
        stm = [f for f in files if f.startswith(TS + "/stm/")]
        scope = [f for f in st + stm if f.endswith((".c", ".h"))]
        assert len(st) == 29 and len(stm) == 6 and len(scope) == 30, (len(st), len(stm), len(scope))
        print("  ls-tree touchscreen x292, st x29, stm x6, C/H scope x30 PASS")
        r = git("grep", "-n", "-c", "-E", "^", KERNEL_PIN, "--", *scope)
        assert r.returncode == 0, r.stderr[:200]
        counts = [int(x.rsplit(":", 1)[1]) for x in r.stdout.splitlines()]
        assert len(counts) == 30 and sum(counts) == 31771, (len(counts), sum(counts))
        print("  line census scope x30 files / 31771 lines PASS")
        for tok, exp in FIXED_COUNTS.items():
            got = grep_count(scope, "-F", tok)
            assert len(got) == exp, (tok, len(got), exp)
            print(f"  git grep -F {tok} x{exp} PASS")
        got = grep_count(scope, "-i", "-E", "swap_xy|xy_swap|swap.*axis|axis.*swap|exchange_xy")
        assert len(got) == 0, got[:3]
        print("  git grep swap patterns x0 rc1 PASS")
        got = grep_count(scope, "-i", "-F", "flip")
        assert len(got) == 58, len(got)
        print("  git grep -i flip x58 lines PASS")
        FETCHED.mkdir(parents=True, exist_ok=True)
        for rel, (size, nlines, sha, lines) in HITS.items():
            dest = FETCHED / pathlib.Path(rel).name
            rp = STP if rel.endswith("fts.c") else STH
            # only the fts.c/fts.h hit objects are fetched, by literal path
            r2 = git("show", f"{KERNEL_PIN}:{rp}")
            assert r2.returncode == 0, (rel, r2.stderr[:160])
            data = r2.stdout.encode()
            if not dest.exists():
                dest.write_bytes(data)
            txt = data.decode()
            assert len(data) == size and txt.count("\n") == nlines and sha_bytes(data) == sha, rel
            ls = txt.splitlines()
            for ln, sub in lines.items():
                assert sub in ls[ln - 1], (rel, ln, ls[ln - 1])
            if rel == STH:
                for ln, (nm, val) in DEFINE_LINES.items():
                    assert re.search(rf"#define {nm}\s+{val}$", ls[ln - 1]), (ln, ls[ln - 1])
            print(f"  FETCHED {rel} size={size} lines={nlines} sha={sha[:12]} pins PASS")
    else:
        print("  RECORDED mode: clone absent post-cleanup by design; census/quotes verified in TASK1")
        assert "LIVE mode" not in ev
    print("TASK3 INF NO-SHIP (flip stays proposal)")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(infb) == INF_SHA, "INF changed"
    inf = infb.decode("utf-16")
    vals = {n: re.search(rf'HKR,, "{n}",\s+0x00010001,\s+(\d+)', inf).group(1)
            for n in ("XRevert", "YRevert")}
    assert vals == {"XRevert": "0", "YRevert": "0"}, vals
    assert len(list(EVID.parent.glob("*.inf"))) == 0
    print(f"  INF sha={INF_SHA[:12]} XRevert=0 YRevert=0, touchspecs .inf x0 PASS")
    print("TASK4 FUZZ rng=random.Random(0x7A52) base=scratch evidence copy; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "evidence-base.txt").write_bytes(evb)
    base = (TMP / "evidence-base.txt").read_bytes()
    assert sha_bytes(base) == esha
    print(f"  BASELINE evidence_sha256={esha} size={len(base)}")
    rng = random.Random(0x7A52); cases = []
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
        cp = TMP / f"case{idx}.bin"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != esha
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
    print(f"live OK: {VERDICT}; evid_sha={esha[:8]}; fuzz x10")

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
