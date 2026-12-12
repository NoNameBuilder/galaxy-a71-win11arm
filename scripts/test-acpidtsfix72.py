#!/usr/bin/env python3
"""ACPIDTSFIX72 harness (permanent ACPI-CHECK lane, round 72). Stdlib only.
Reuse quoted: test-acpidtsfix71.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix71.py stdout method quoted (lane23-71): captured
splitlines, 1-based indices, total-lines count; substring counts via
str.count; first-token = split()[0]; INFO-input positions = lines
startswith 'INFO' with 'input' whitespace token (lane35 method quoted).
Fuzz (lane71 spec, Random(0xAC66)) mutated patched-checker copies /
mutated DTS inputs, <=12
single-byte edits total, each case timeout 2s (hang rc124 = FAIL),
no traceback, output-lines bounded <=1000, SUMMARY counts bounded
when present; baseline = main --moorea SUMMARY (92,108,99) verbatim.
Mutations stay in string/comment/hex-digit bytes so copies remain
valid Python / parseable DTS (crash-free by construction, verified).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
total vs314; line76 FULL + first-token/INFO; line77 FULL + first-token/
INFO; line78 first-token/INFO (log); line75 recheck IPA-line39308/
0x01e40000; line74 recheck 0x33333333/first-token; fuzz. --seed
flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix72/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix72"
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
    # lane71 basis verbatim shape (test-acpidtsfix71.py run_checker)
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

        # --- surya --moorea rerun (lane71 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (vs314 plainly numbers only; 1-based lane23-71 quoted)")
        chk("stdout total lines==314 vs314", len(outlines) == 314)

        # --- line76 FULL(<=120c) + first-token/INFO count ---
        l76 = outlines[75] if len(outlines) >= 76 else ""
        ft76 = l76.split()[0] if l76.split() else None
        print(f"line76_full len={len(l76)} first_token={ft76} INFO_count={l76.count('INFO')}: {l76}")
        chk("line76 first-token WARN INFO==0 len<=120", ft76 == "WARN" and l76.count("INFO") == 0 and len(l76) <= 120)

        # --- line77 FULL(<=120c) + first-token/INFO count ---
        l77 = outlines[76] if len(outlines) >= 77 else ""
        ft77 = l77.split()[0] if l77.split() else None
        print(f"line77_full len={len(l77)} first_token={ft77} INFO_count={l77.count('INFO')}: {l77}")
        chk("line77 first-token WARN INFO==0 len<=120", ft77 == "WARN" and l77.count("INFO") == 0 and len(l77) <= 120)

        # --- line78 first-token/INFO (log statement; numbers plainly) ---
        l78 = outlines[77] if len(outlines) >= 78 else ""
        ft78 = l78.split()[0] if l78.split() else None
        print(f"line78_log len={len(l78)} first_token={ft78} INFO_count={l78.count('INFO')}: {l78}")
        chk("line78 first-token WARN INFO==0 (log)", ft78 == "WARN" and l78.count("INFO") == 0)

        # --- line75 recheck IPA line39308/0x01e40000 (lane71 reconcile) ---
        l75 = outlines[74] if len(outlines) >= 75 else ""
        print(f"line75_recheck len={len(l75)} IPAline39308_count={l75.count('IPA line39308')} hex01e40000_count={l75.count('0x01e40000')}: {l75}")
        chk("line75 IPAline39308==1 0x01e40000==1 agree lane71", l75.count("IPA line39308") == 1 and l75.count("0x01e40000") == 1)

        # --- line74 recheck 0x33333333/first-token (lane71 reconcile) ---
        l74 = outlines[73] if len(outlines) >= 74 else ""
        ft74 = l74.split()[0] if l74.split() else None
        print(f"line74_recheck len={len(l74)} first_token={ft74} hex33333333_count={l74.count('0x33333333')}: {l74}")
        chk("line74 0x33333333==1 first-token WARN agree lane71", l74.count("0x33333333") == 1 and ft74 == "WARN")

        # --- FUZZ Random(0xAC66): mutated copies, <=12 edits, <=2s/case ---
        pos = [i for i, l in enumerate(outlines, 1) if l.startswith("INFO") and "input" in l.split()]
        exp_pos = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(pos)} expected {exp_pos}; moorea SUMMARY verbatim {summ_m} (expect (92, 108, 99))")
        chk("fuzz baseline INFO-input7 verbatim + SUMMARY92/108/99 verbatim", len(pos) == exp_pos and summ_m == exp_moorea)
        rng = random.Random(0xAC66)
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
        print(f"fuzz rng=Random(0xAC66) cases={len(fcases)} total_byte_edits={edits} (<=12)")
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
