#!/usr/bin/env python3
"""ACPIDTSFIX83 harness. Stdlib only.
Sections: live/patched checker sha (patch fuzz0 on scratch copy);
patched-tree run (77,0,42) rc0; surya+Moorea run (92,108,99) rc1;
WARN42 grouping by check class (line token 2) from patched-tree output;
AP/BL firmware outer-zip + inner-tar streaming inventory (no extract);
fuzz Random(0xAC83) mutated checker/DTS scratch copies, <=2s/case.
--seed flips patched-tree warn expectation 42->41 -> FAIL rc1.
Scratch tmp/phase-acpidtsfix83/ removed every run. Live checker read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, tarfile, time, zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix83"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
GPU_PATCH = ROOT / "patches/merged10-gpu0-crs-v2.patch"
BASE_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
MOOREA = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Moorea")
DTS_SRC = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
AP_ZIP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
BL_ZIP = pathlib.Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
PATCHED_DSL_SHA = "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}", flush=True)
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, timeout_s=60, extra=()):
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd), flush=True)
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def partition_of(inner_name):
    return inner_name[:-4] if inner_name.endswith(".lz4") else inner_name

def inventory_zip(label, zpath):
    print(f"firmware {label}: path={zpath} size={zpath.stat().st_size}", flush=True)
    outer, inner, acpi_hits = [], [], []
    with zipfile.ZipFile(zpath) as zz:
        for info in zz.infolist():
            outer.append((info.filename, info.file_size))
            print(f"firmware {label} OUTER {info.filename} {info.file_size}", flush=True)
            if info.filename.endswith(".tar.md5"):
                with zz.open(info) as f, tarfile.open(fileobj=f, mode="r|") as tf:
                    for m in tf:  # streaming list only; member data never read/extracted
                        inner.append((m.name, m.size))
                        print(f"firmware {label} INNER partition={partition_of(m.name)} member={m.name} size={m.size}", flush=True)
                        low = m.name.lower()
                        for tok in ("acpi", "dsdt", "ssdt", "aml", "uefi"):
                            if tok in low:
                                acpi_hits.append((tok, m.name))
    print(f"firmware {label}: outer={len(outer)} inner={len(inner)} acpi-name-hits={acpi_hits}", flush=True)
    return outer, inner, acpi_hits

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; tree = SCRATCH / "tree"; fuzzdir = SCRATCH / "fuzz"
    (work / "scripts").mkdir(parents=True); (tree / "acpi/merged9").mkdir(parents=True); fuzzdir.mkdir(parents=True)
    try:
        chk("live checker sha 0212bd01..60000", sha(LIVE) == LIVE_SHA)
        chk("patched-tree inputs exist (surya/moorea/dts/ap/bl)", SURYA_DSL.is_file() and MOOREA.is_dir() and DTS_SRC.is_file() and AP_ZIP.is_file() and BL_ZIP.is_file())
        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip(), flush=True)
        chk("patch fuzz0 rc0 + patched sha", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)
        shutil.copy2(BASE_DSL, tree / "acpi/merged9/a71-merged9.dsl")
        patched_dsl = tree / "acpi/merged9/a71-merged9.dsl"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(tree), "-i", str(GPU_PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        chk("gpu-v2 patch rc0 + patched DSL sha", r.returncode == 0 and sha(patched_dsl) == PATCHED_DSL_SHA)

        # 1a. patched-tree run
        exp_p = (77, 0, 41) if seed else (77, 0, 42)  # --seed flips warn 42->41
        rc_p, summ_p, out_p, err_p = run_checker(patched_checker, patched_dsl)
        print(f"patched-tree: rc={rc_p} SUMMARY {summ_p} (expect {exp_p}) stderr1={err_p.splitlines()[:1]}", flush=True)
        chk("patched-tree (77,0,42) rc0 no-drift" , rc_p == 0 and summ_p == exp_p)
        chk("patched-tree discovers a71-mainline arch DTS", "INFO input dts=/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi" in out_p)

        # 1b. surya + Moorea run
        exp_m = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, extra=("--moorea", str(MOOREA)))
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_m}) lines={len(out_m.splitlines())} stderr1={err_m.splitlines()[:1]}", flush=True)
        chk("surya-moorea (92,108,99) rc1 no-drift", rc_m == 1 and summ_m == exp_m)

        # 3. WARN42 grouping by check class (token2), bounded parse of captured output
        warn_lines = [l for l in out_p.splitlines() if l.startswith("WARN ")]
        groups, first_seen = Counter(), {}
        for i, l in enumerate(warn_lines):
            toks = l.split()
            cls = toks[1] if len(toks) >= 2 else "<unparsed>"
            groups[cls] += 1; first_seen.setdefault(cls, i)
        order = sorted(groups, key=lambda k: (-groups[k], first_seen[k]))
        exp_groups = {"irq-trigger": 13, "irq-complete": 11, "addr-unmatched": 8, "addr-dts": 5,
                      "irq-unmatched": 2, "moorea": 1, "irq-dts": 1, "iasl": 1}
        print(f"WARN grouping total={len(warn_lines)} SUMMARYwarn={summ_p[2] if summ_p else None} groups={len(groups)}", flush=True)
        for cls in order:
            print(f"WARN group class={cls} count={groups[cls]}", flush=True)
        chk("WARN42 grouping exact (13/11/8/5/2/1/1/1=42)", len(warn_lines) == 42 and dict(groups) == exp_groups and sum(groups.values()) == 42)

        # 2. firmware inventory (streaming list only, extract nothing)
        t0 = time.monotonic()
        ap_outer, ap_inner, ap_hits = inventory_zip("AP", AP_ZIP)
        bl_outer, bl_inner, bl_hits = inventory_zip("BL", BL_ZIP)
        print(f"firmware inventory wall={time.monotonic()-t0:.1f}s APouter={len(ap_outer)} APinner={len(ap_inner)} BLouter={len(bl_outer)} BLinner={len(bl_inner)}", flush=True)
        print(f"firmware ACPI-name scan: AP={ap_hits} BL={bl_hits}", flush=True)
        chk("firmware outer/inner counts AP 2/12 BL 2/21", len(ap_outer) == 2 and len(ap_inner) == 12 and len(bl_outer) == 2 and len(bl_inner) == 21)
        chk("firmware no acpi/dsdt/ssdt/aml names; uefi only uefi_sec.mbn.lz4",
            [h for h in ap_hits + bl_hits if h[0] != "uefi"] == [] and [n for t, n in ap_hits + bl_hits if t == "uefi"] == ["uefi_sec.mbn.lz4"])

        # 4. fuzz Random(0xAC83), <=2s/case, baseline SUMMARY verbatim
        print(f"fuzz baseline unmutated SUMMARY patched-tree={summ_p} (expect {exp_p}); surya-moorea={summ_m} (expect {exp_m})", flush=True)
        chk("fuzz baseline SUMMARY verbatim", summ_p == exp_p and summ_m == exp_m)
        rng = random.Random(0xAC83)
        tiny_dsl = fuzzdir / "tiny.dsl"
        tiny_dsl.write_text('DefinitionBlock ("", "SSDT", 2, "X", "T", 0) { Scope (\\) { Device (DEV0) { Name (_HID, "X") } } }\n')
        base_dts = fuzzdir / "sm7150-base.dtsi"
        base_dts.write_bytes(DTS_SRC.read_bytes())
        patched_bytes = patched_checker.read_bytes(); dts_bytes = base_dts.read_bytes()
        edits = 0
        def flip(data, off):
            b = bytearray(data); b[off] = ord("X") if b[off] != ord("X") else ord("Y"); return bytes(b)
        def hexflip(data, reg_off, nhex):
            b = bytearray(data); done = 0; j = reg_off + len(b"reg = <")
            while done < nhex and j < min(len(b), reg_off + 48):
                if chr(b[j]) in "0123456789abcdefABCDEF":
                    b[j] = ord(rng.choice([c for c in "0123456789abcdef" if c != chr(b[j]).lower()])); done += 1
                j += 1
            return bytes(b), done
        fcases = []
        for i, needle in enumerate([b"INFO input dsl=", b"# ---------------- main", b"duplicate paths among"]):
            offs = [m.start() for m in re.finditer(re.escape(needle), patched_bytes)]
            assert offs, needle
            off = rng.choice(offs) + rng.randrange(len(needle))
            mut = fuzzdir / f"checker-mutant{i}.py"; mut.write_bytes(flip(patched_bytes, off)); edits += 1
            fcases.append((f"checker-mutant{i} off={off}", mut, base_dts))
        reg_offs = [m.start() for m in re.finditer(re.escape(b"reg = <"), dts_bytes)]
        assert len(reg_offs) >= 3
        for i, (off, nhex) in enumerate(zip(rng.sample(reg_offs, 3), [2, 1, 1])):
            mut_dts = fuzzdir / f"dts-mutant{i}.dtsi"
            data, done = hexflip(dts_bytes, off, nhex); assert done == nhex
            mut_dts.write_bytes(data); edits += done
            fcases.append((f"dts-mutant{i} regoff={off} hexedits={done}", patched_checker, mut_dts))
        print(f"fuzz rng=Random(0xAC83) cases={len(fcases)} total_byte_edits={edits} (<=12)", flush=True)
        chk("fuzz edits<=12 cases==6", edits <= 12 and len(fcases) == 6)
        tf = time.monotonic(); tally = {}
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
                print(f"FINDING traceback {name}: {err.splitlines()[:2]}", flush=True)
            tally[rc] = tally.get(rc, 0) + 1
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} bounded={bounded} lines={nlines} dt={dt_s:.2f}s traceback={'YES' if tb else 'no'}", flush=True)
            chk(f"fuzz {name} rc_in{{0,1}} no-hang no-traceback bounded", rc in (0, 1) and not tb and bounded and nlines <= 1000 and dt_s <= 2.5)
        fw = time.monotonic() - tf
        print(f"fuzz_wall={fw:.1f}s cases={len(fcases)} rc_tally={tally} edits={edits}", flush=True)
        chk("fuzz wall<=120s", fw <= 120)
        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)", flush=True)
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
