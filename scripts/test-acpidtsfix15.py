#!/usr/bin/env python3
"""ACPIDTSFIX15 harness (permanent ACPI-CHECK lane, round 15). Stdlib only.
Reuse quoted: test-acpidtsfix14.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix14.py reserved method quoted: first bracket
[0xBASE+0xSIZE) match, dec = int(token,16). iasl codes parse quoted
from lane13/14: quoted-string tokens inside bracketed (codes [...]) span.
test-acpidtsfix14.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC15), --moorea variants, <=3 cases.
Methods stated: INFO-input = startswith 'INFO input '; kind counts =
lines containing substring (literal; 'dts=' also matches inside
'stock-dts=', overlap stated). pdc device = token index2; SPI via
SPI([0-9]+); ACPI via ACPI-([0-9]+). Whitespace-token count = len(split()).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
INFO-input all + kinds; reserved bases/sizes; pdc numbers; iasl recount;
fuzz. --seed flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix15/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix15"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
MOOREA = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Moorea")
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
    # lane14 basis verbatim shape (test-acpidtsfix14.py run_checker)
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
    work = SCRATCH / "work"; cap = SCRATCH / "capture"
    (work / "scripts").mkdir(parents=True); cap.mkdir(parents=True)
    try:
        chk("live checker sha", sha(LIVE) == LIVE_SHA)
        chk("moorea dir exists", MOOREA.is_dir())
        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch fuzz0 rc0 + patched sha vs token", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)

        # --- surya --moorea rerun (lane14 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- INFO-input x7 all verbatim + kind substring counts ---
        # method: startswith 'INFO input '; kind = lines containing literal substring
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        for i, l in enumerate(iinput, 1):
            print(f"info_input_full[{i}] len={len(l)}: {l}")
        kc = {s: sum(1 for l in iinput if s in l) for s in ["dsl=", "dts=", "stock-dts"]}
        print(f"info_input kind substring lines-containing counts={kc} (note: literal 'dts=' also matches inside 'stock-dts=' lines, so counts overlap and sum>7; plain-kind split dsl1/plain-dts3/stock3 also stated)")
        print(f"info_input lines#4={iinput[3][:200] if len(iinput) >= 4 else 'MISSING'}")
        print(f"info_input lines#5={iinput[4][:200] if len(iinput) >= 5 else 'MISSING'}")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO-input kind substring counts dsl=1 dts=6 stock-dts=3 (overlap stated)", kc == {"dsl=": 1, "dts=": 6, "stock-dts": 3})

        # --- reserved-ok bases + sizes (lane14 first-bracket method quoted) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        devs, bases, sizes = [], [], []
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)  # lane14 quoted
            bdec = int(m.group(1), 16) if m else None; sdec = int(m.group(2), 16) if m else None
            devs.append(dev); bases.append(bdec); sizes.append(sdec)
            print(f"reserved_row[{i}] dev={dev} basehex={m.group(1) if m else None} basedec={bdec} sizehex={m.group(2) if m else None} sizedec={sdec}: {l[:200]}")
        smallest = None
        if devs and bases and None not in bases:
            j = bases.index(min(bases)); smallest = (devs[j], bases[j])
        print(f"reserved devices={devs} bases_dec={bases} sizes_dec={sizes} smallest_base={smallest}")
        chk("reserved devices QWLN/QSM/VFE0", devs == ["QWLN", "QSM", "VFE0"])
        chk("reserved bases_dec==2538602496/2549088256/2326790144 smallest VFE0", bases == [2538602496, 2549088256, 2326790144] and smallest == ("VFE0", 2326790144))
        chk("reserved sizes recheck lane14 1572864/6291456/5242880", sizes == [1572864, 6291456, 5242880])

        # --- pdc-irq x3 numbers (methods stated) ---
        pdc = [l for l in outlines if l.startswith("PASS pdc-irq")]
        pdevs, pspis, pacpis = [], [], []
        for i, l in enumerate(pdc):
            dev = l.split()[2] if len(l.split()) > 2 else None
            spi = re.findall(r"SPI([0-9]+)", l); acpi = re.findall(r"ACPI-([0-9]+)", l)
            pdevs.append(dev); pspis.append(spi[0] if spi else None); pacpis.append(acpi[0] if acpi else None)
            print(f"pdc_row[{i}] dev3={dev} SPI={spi} ACPI={acpi}: {l[:200]}")
        print(f"pdc devices={pdevs} SPI={pspis} ACPI={pacpis} row3=({pdevs[2] if len(pdevs) > 2 else None},{pspis[2] if len(pspis) > 2 else None})")
        chk("pdc devices USB0x3 SPI486/488/489 ACPI518/520/521", pdevs == ["USB0"] * 3 and pspis == ["486", "488", "489"] and pacpis == ["518", "520", "521"])

        # --- iasl recount: distinct codes + whitespace tokens (lane13/14 parse quoted) ---
        iasl = [l for l in outlines if l.startswith("FAIL iasl")]
        dist_counts, ws_counts, code_counts = [], [], []
        for i, l in enumerate(iasl):
            bm = re.search(r"\(codes \[(.*)\]\)", l)
            codes = re.findall(r"'([^']+)'", bm.group(1)) if bm else []
            dist_counts.append(len(set(codes))); code_counts.append(len(codes)); ws_counts.append(len(l.split()))
            print(f"iasl_recount[{i}] distinct_codes={len(set(codes))} code_tokens={len(codes)} whitespace_tokens={len(l.split())} len={len(l)} head160={l[:160]}")
        print(f"iasl recount distinct={dist_counts} code_tokens={code_counts} whitespace_tokens={ws_counts} (341ea candidate was code-tokens lane13, whitespace differs plainly 347/365)")
        chk("iasl distinct==17ea whitespace==347/365 code_tokens==341ea", dist_counts == [17, 17] and ws_counts == [347, 365] and code_counts == [341, 341])

        # --- FUZZ Random(0xAC15): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} (lane14) expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC15)
        draws = [rng.randint(1000, 9999) for _ in range(2)]
        print(f"fuzz rng draws={draws}")
        fcases = [
            ("moorea-trailing-slash", ["--moorea", str(MOOREA) + "/", str(SURYA_DSL)]),
            ("moorea-decompiled-subdir", ["--moorea", str(MOOREA / "Decompiled"), str(SURYA_DSL)]),
            ("moorea-nested-nonexistent", ["--moorea", str(SCRATCH / f"no/such/{draws[1]}"), str(SURYA_DSL)]),
        ]
        chk("fuzz case count 3 (<=3)", len(fcases) == 3)
        t0 = time.monotonic(); tally = {}
        for name, args in fcases:
            ts = time.monotonic()
            try:
                rr = subprocess.run(["nice", "-n", "10", "timeout", "10", "python3", str(patched_checker), *args],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15)
                rc, out, err = rr.returncode, rr.stdout, rr.stderr
            except subprocess.TimeoutExpired:
                rc, out, err = None, "", "timeout>10s"
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
            summ = tuple(int(x) for x in m.groups()) if m else None
            tb = [x for x in err.splitlines() if "Traceback (most recent call last)" in x]
            if tb:
                print(f"FINDING traceback {name}: {tb[0]}")
            tally[rc] = tally.get(rc, 0) + 1
            rel = f"vs-main-delta={tuple(summ[i]-summ_m[i] for i in range(3)) if summ and summ_m else 'n/a'}"
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} {rel} summary={'present' if summ else 'ABSENT'} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} no-traceback summary-parseable-or-absent-stated", rc in (0, 1) and not tb)
            if name == "moorea-trailing-slash":
                chk("fuzz trailing-slash == main (92,108,99)", summ == summ_m == exp_moorea)
            if name == "moorea-decompiled-subdir":
                chk("fuzz decompiled-subdir == lane7 known (70,105,98)", summ == (70, 105, 98))
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=3 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
