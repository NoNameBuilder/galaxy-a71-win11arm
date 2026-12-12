#!/usr/bin/env python3
"""ACPIDTSFIX79 harness (permanent ACPI-CHECK lane, round 79). Stdlib only.
Reuse quoted: test-acpidtsfix78.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix78.py stdout method quoted (lane23-78): captured
splitlines, 1-based indices, total-lines count; substring counts via
str.count; first-token = split()[0]; INFO-input positions = lines
startswith 'INFO' with 'input' whitespace token (lane35 method quoted).
Fuzz (lane71 spec, Random(0xAC73)) mutated patched-checker copies /
mutated DTS inputs, <=12
single-byte edits total, each case timeout 2s (hang rc124 = FAIL),
no traceback, output-lines bounded <=1000, SUMMARY counts bounded
when present; baseline = main --moorea SUMMARY (92,108,99) verbatim.
Mutations stay in string/comment/hex-digit bytes so copies remain
valid Python / parseable DTS (crash-free by construction, verified).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
total vs314; line90 FULL + first-token/INFO; line91 FULL + first-token/
INFO; line92 first-token/INFO (log); line89 recheck MPCS-line41749/
0x0ace2000; line88 recheck 0x0ace0000/first-token; fuzz. --seed
flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix79/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix79"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
MOOREA = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Moorea")
DTS_SRC = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, timeout_s=60, extra=()):
    # lane78 basis verbatim shape (test-acpidtsfix78.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; cap = SCRATCH / "capture"; fuzzdir = SCRATCH / "fuzz"
    (work / "scripts").mkdir(parents=True); cap.mkdir(parents=True); fuzzdir.mkdir(parents=True)
    try:
        chk("live checker sha", sha(LIVE) == LIVE_SHA)
        chk("moorea dir exists", MOOREA.is_dir())
        chk("dts source exists", DTS_SRC.is_file())
        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch fuzz0 rc0 + patched sha vs token", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)

        # --- surya --moorea rerun (lane78 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (vs314 plainly numbers only; 1-based lane23-78 quoted)")
        chk("stdout total lines==314 vs314", len(outlines) == 314)

        # --- line90 FULL(<=120c) + first-token/INFO count ---
        l90 = outlines[89] if len(outlines) >= 90 else ""
        ft90 = l90.split()[0] if l90.split() else None
        print(f"line90_full len={len(l90)} first_token={ft90} INFO_count={l90.count('INFO')}: {l90}")
        chk("line90 first-token PASS INFO==0 len<=120", ft90 == "PASS" and l90.count("INFO") == 0 and len(l90) <= 120)

        # --- line91 FULL(<=120c) + first-token/INFO count ---
        l91 = outlines[90] if len(outlines) >= 91 else ""
        ft91 = l91.split()[0] if l91.split() else None
        print(f"line91_full len={len(l91)} first_token={ft91} INFO_count={l91.count('INFO')}: {l91}")
        chk("line91 first-token PASS INFO==0 len<=120", ft91 == "PASS" and l91.count("INFO") == 0 and len(l91) <= 120)

        # --- line92 first-token/INFO (log statement; numbers plainly) ---
        l92 = outlines[91] if len(outlines) >= 92 else ""
        ft92 = l92.split()[0] if l92.split() else None
        print(f"line92_log len={len(l92)} first_token={ft92} INFO_count={l92.count('INFO')}: {l92}")
        chk("line92 first-token WARN INFO==0 (log)", ft92 == "WARN" and l92.count("INFO") == 0)

        # --- line89 recheck MPCS line41749/0x0ace2000 (lane78 reconcile) ---
        l89 = outlines[88] if len(outlines) >= 89 else ""
        print(f"line89_recheck len={len(l89)} MPCSline41749_count={l89.count('MPCS line41749')} hex0ace2000_count={l89.count('0x0ace2000')}: {l89}")
        chk("line89 MPCSline41749==1 0x0ace2000==1 agree lane78", l89.count("MPCS line41749") == 1 and l89.count("0x0ace2000") == 1)

        # --- line88 recheck 0x0ace0000/first-token (lane78 reconcile) ---
        l88 = outlines[87] if len(outlines) >= 88 else ""
        ft88 = l88.split()[0] if l88.split() else None
        print(f"line88_recheck len={len(l88)} first_token={ft88} hex0ace0000_count={l88.count('0x0ace0000')}: {l88}")
        chk("line88 0x0ace0000==1 first-token PASS agree lane78", l88.count("0x0ace0000") == 1 and ft88 == "PASS")

        # --- FUZZ Random(0xAC73): mutated copies, <=12 edits, <=2s/case ---
        pos = [i for i, l in enumerate(outlines, 1) if l.startswith("INFO") and "input" in l.split()]
        exp_pos = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(pos)} expected {exp_pos}; moorea SUMMARY verbatim {summ_m} (expect (92, 108, 99))")
        chk("fuzz baseline INFO-input7 verbatim + SUMMARY92/108/99 verbatim", len(pos) == exp_pos and summ_m == exp_moorea)
        rng = random.Random(0xAC73)
        tiny_dsl = fuzzdir / "tiny.dsl"
        tiny_dsl.write_text('DefinitionBlock ("", "SSDT", 2, "X", "T", 0) { Scope (\\) { Device (DEV0) { Name (_HID, "X") } } }\n')
        base_dts = fuzzdir / "sm7150-base.dtsi"
        base_dts.write_bytes(DTS_SRC.read_bytes())
        patched_bytes = patched_checker.read_bytes()
        dts_bytes = base_dts.read_bytes()
        edits = 0
        def flip(data, off):
            b = bytearray(data)
            b[off] = ord("X") if b[off] != ord("X") else ord("Y")
            return bytes(b)
        def hexflip(data, reg_off, nhex):
            # flip nhex hex digits within 24 bytes after a "reg = <" offset
            b = bytearray(data); done = 0; j = reg_off + len(b"reg = <")
            while done < nhex and j < min(len(b), reg_off + 48):
                if chr(b[j]) in "0123456789abcdefABCDEF":
                    choices = [c for c in "0123456789abcdef" if c != chr(b[j]).lower()]
                    b[j] = ord(rng.choice(choices)); done += 1
                j += 1
            return bytes(b), done
        fcases = []  # (name, checker_path, dts_path)
        for i, needle in enumerate([b"INFO input dsl=", b"# ---------------- main", b"duplicate paths among"]):
            offs = [m.start() for m in re.finditer(re.escape(needle), patched_bytes)]
            assert offs, needle
            off = rng.choice(offs) + rng.randrange(len(needle))
            mut = fuzzdir / f"checker-mutant{i}.py"
            mut.write_bytes(flip(patched_bytes, off)); edits += 1
            fcases.append((f"checker-mutant{i} off={off}", mut, base_dts))
        reg_offs = [m.start() for m in re.finditer(re.escape(b"reg = <"), dts_bytes)]
        assert len(reg_offs) >= 3
        chosen = rng.sample(reg_offs, 3)
        for i, (off, nhex) in enumerate(zip(chosen, [2, 1, 1])):
            mut_dts = fuzzdir / f"dts-mutant{i}.dtsi"
            data, done = hexflip(dts_bytes, off, nhex)
            assert done == nhex
            mut_dts.write_bytes(data); edits += done
            fcases.append((f"dts-mutant{i} regoff={off} hexedits={done}", patched_checker, mut_dts))
        print(f"fuzz rng=Random(0xAC73) cases={len(fcases)} total_byte_edits={edits} (<=12)")
        chk("fuzz edits<=12 cases==6", edits <= 12 and len(fcases) == 6)
        t0 = time.monotonic(); tally = {}
        for name, ck, dt in fcases:
            ts = time.monotonic()
            try:
                rr = subprocess.run(["nice", "-n", "10", "timeout", "2", "python3", str(ck), "--dts", str(dt), str(tiny_dsl)],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=5)
                rc, out, err = rr.returncode, rr.stdout, rr.stderr
            except subprocess.TimeoutExpired:
                rc, out, err = None, "", "py-timeout>2s guard"
            dt_s = time.monotonic() - ts
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
            summ = tuple(int(x) for x in m.groups()) if m else None
            bounded = summ is None or all(0 <= v <= 10000 for v in summ)
            tb = "Traceback (most recent call last)" in err
            nlines = len(out.splitlines())
            if tb:
                print(f"FINDING traceback {name}: {err.splitlines()[:2]}")
            tally[rc] = tally.get(rc, 0) + 1
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} summary={'present' if summ else 'ABSENT'} bounded={bounded} lines={nlines} dt={dt_s:.2f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} no-hang(<=2s) no-traceback counts+lines bounded", rc in (0, 1) and not tb and bounded and nlines <= 1000 and dt_s <= 2.5)
        fw = time.monotonic() - t0
        print(f"fuzz_wall={fw:.1f}s cases={len(fcases)} rc_tally={tally} edits={edits}")
        chk("fuzz wall<=120s", fw <= 120)

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
