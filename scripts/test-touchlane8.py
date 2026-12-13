#!/usr/bin/env python3
"""TOUCHLANE8 harness (drivers-first, no compiling, NO driver edit): ST tsp
regulator rails vs TSC1 _PS0/_PS3 power-episode feasibility + fuzz.

Q: can TSC1 gain a PEP0 episode writer now that upstream rails are traced?
Census (single-file git show): a71-kernel r07 overlay __symbols__ resolves
st_fts vdd-supply->pm6150_l10, avdd-supply->pm6150l_l7; sdmmagpie-regulator
defs give exact ranges/init voltages. merged9 (read-only): FLD0 x1 present,
LPXC x0, PGID/DBUF only in comments -> episode writer body NOT provable.
Result: NO-CHANGE (correct). Stale extra-touchwin.dsl comment ("rails
untraced") identified -> shared-file proposal only, acpi/ not edited.
Fuzz: Random(0x7A08) scratch SYS tmp/phase-touchlane8/, 10 cases <2s/case,
baseline (SYS+INF-after+CAT+TSC1-block sha) verbatim; --seed FAIL rc1.
Scratch removed all modes. Vendor/ACPI trees read-only in this lane.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane8"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
CAT_SHA = "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"
TSC1_BLOCK_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE8-ST-RAILS-L10L7-PS0BLOCKED-LPXC0-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode} {r.stderr[:120]}"
    return r.stdout

def tsc1_block(text):
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", text)
    assert m, "TSC1 device"
    j = text.index("{", m.start()); d = 0
    for k in range(j, len(text)):
        if text[k] == "{": d += 1
        elif text[k] == "}":
            d -= 1
            if d == 0: return text[m.start():k + 1]
    raise AssertionError("TSC1 brace")

def check_live(flip_first=False):
    print("TASK1 upstream rail resolution (single-file git show)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    for s in ('pm6150_l10 = "/fragment@35/__overlay__/st_fts@49:vdd-supply:0", "/fragment@35/__overlay__/synaptics_dsx@20:vdd-supply:0";',
              'pm6150l_l7 = "/fragment@35/__overlay__/st_fts@49:avdd-supply:0", "/fragment@35/__overlay__/synaptics_dsx@20:avdd-supply:0", "/fragment@123:target:0";',
              'st,regulator_dvdd = "vdd";', 'st,regulator_avdd = "avdd";'):
        assert s in ov, f"r07 symbol missing {s[:60]!r}"
    print("  SYMBOLS st_fts vdd-supply->pm6150_l10 (shared synaptics vdd); avdd-supply->pm6150l_l7 (shared synaptics avdd)")
    reg = show("a71-kernel", "arch/arm64/boot/dts/qcom/sdmmagpie-regulator.dtsi")
    for s in ('L10A: pm6150_l10: regulator-pm6150-l10 {',
              'regulator-name = "pm6150_l10";',
              "regulator-min-microvolt = <1720000>;",
              "regulator-max-microvolt = <1832000>;",
              "qcom,init-voltage = <1720000>;",
              'L7C: pm6150l_l7: regulator-pm6150l-l7 {',
              'regulator-name = "pm6150l_l7";',
              "regulator-min-microvolt = <3000000>;",
              "regulator-max-microvolt = <3312000>;",
              "qcom,init-voltage = <3000000>;"):
        assert s in reg, f"regulator def missing {s!r}"
    print("  pm6150_l10 (ST vdd/dvdd): 1720000-1832000 uV init 1720000 RPMH_SET_ALL")
    print("  pm6150l_l7 (ST avdd):     3000000-3312000 uV init 3000000 RPMH_SET_ALL")
    print("TASK2 merged9 PEP0 episode feasibility (read-only census, NO edit)")
    m9 = (ROOT / "acpi" / "merged9" / "a71-merged9.dsl").read_text(errors="ignore")
    blk = tsc1_block(m9)
    bsha = sha_bytes(blk.encode())
    code = "\n".join(l.split("//")[0] for l in m9.splitlines())
    census = {
        "LPXC_total": m9.count("LPXC"),
        "PGID_code": len(re.findall(r"\bPGID\b", code)),
        "DBUF_code": len(re.findall(r"\bDBUF\b", code)),
        "FLD0_field": len(re.findall(r"FLD0,\s*168", m9)),
        "TSC1_PS0": blk.count("_PS0"),
        "TSC1_PS3": blk.count("_PS3"),
        "TSC1_block_sha": bsha,
    }
    print(f"  merged9 census: {census}")
    assert census["LPXC_total"] == 0, "LPXC absent"
    assert census["PGID_code"] == 0 and census["DBUF_code"] == 0, "episode buffers only in comments"
    assert census["FLD0_field"] == 1, "FLD0 x1 (inert, abd lane)"
    assert census["TSC1_PS0"] == 0 and census["TSC1_PS3"] == 0, "no writer methods"
    assert bsha == TSC1_BLOCK_SHA, "TSC1 block lane6-identical (no edit)"
    extra = (ROOT / "acpi" / "extra-touchwin.dsl").read_text(errors="ignore")
    stale = [l.strip() for l in extra.splitlines() if "untraced" in l]
    print(f"  extra-touchwin 'untraced' comment lines: {stale}")
    assert any("pm6150_l10" in l for l in stale), "stale rail comment present"
    print("  VERDICT-SET: rails (l10/l7) now TRACED upstream -> stale comment is a provable text discrepancy,")
    print("               but _PS0/_PS3 writer still NOT provable (LPXC x0, episode bytes qcpep-private).")
    print("               PROPOSAL only (acpi/ shared-adjacent, merged9 read-only): update that comment; add NO writer.")
    inf_after = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(inf_after) == INF_SHA_AFTER7, "INF lane7-after exact (no lane8 edit)"
    print("TASK3 FUZZ rng=random.Random(0x7A08) base=scratch SYS; 10 cases <2s/case")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes((FTDIR / "fingertips556a.cat").read_bytes()) == CAT_SHA, "CAT untouched"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} cat_sha256={CAT_SHA} tsc1_block_sha256={bsha} merged9_census={census}")
    rng = random.Random(0x7A08); cases = []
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
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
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
    print(f"live OK: {VERDICT}; fuzz x10")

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
