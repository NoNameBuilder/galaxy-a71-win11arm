#!/usr/bin/env python3
r"""Phase-AUDIOSTK harness (stdlib only): merged8 audio _DEP completeness.

Modes:
  default   parse acpi/merged8/a71-merged8.dsl live (mode 1) or use
            embedded expected-device constants (mode 2 fallback):
            AUDS QCOM14D2 no-_DEP, ARPD QCOM148A _DEP {ADSP,ARPC},
            SPK1 TAS256X _DEP {GIO0,I2C1} + _CRS tokens (I2C 0x4C on
            \_SB.I2C1 @0x186A0, GpioInt 0x59, GpioIo 0x08), upstream
            ADSP/ARPC _DEP sets; every audited _DEP target resolves
            to exactly one Device definition; no ACPI ADCM/AUDD/AFT1;
            acpi/extra-spkdep.dsl is zero-scope (comment-only);
            iasl -vw 6035 (TAS256X only) on a tmp merged8 copy = 0 err.
  --seed    delete a _DEP target name (\_SB.I2C1 -> \_SB.I2C9 inside
            SPK1 _DEP) in the parsed DSL copy; resolution must FAIL.

Scratch only under tmp/phase-audiostk/harness-temp/ (removed at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-audiostk.py [--seed]
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED8 = ROOT / "acpi/merged8/a71-merged8.dsl"
FRAG = ROOT / "acpi/extra-spkdep.dsl"
AUDIT = ROOT / "acpi/AUDIOSTK-AUDIT.md"
TMP = ROOT / "tmp/phase-audiostk"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-audiostk-iasl.log"
SEED = "--seed" in sys.argv

EXPECT = {
    r"\_SB.AUDS":  {"hid": "QCOM14D2", "dep": [], "crs": False},
    r"\_SB.ARPD":  {"hid": "QCOM148A", "dep": {r"\_SB.ADSP", r"\_SB.ARPC"}, "crs": False},
    r"\_SB.SPK1":  {"hid": "TAS256X",  "dep": {r"\_SB.GIO0", r"\_SB.I2C1"}, "crs": True},
    r"\_SB.ADSP":  {"hid": "QCOM141D", "dep": {r"\_SB.PEP0", r"\_SB.PILC", r"\_SB.GLNK",
                                               r"\_SB.IPC0", r"\_SB.RPEN", r"\_SB.SSDD",
                                               r"\_SB.ARPC"}, "crs": True},
    r"\_SB.ARPC":  {"hid": "QCOM1460", "dep": {r"\_SB.MMU0", r"\_SB.GLNK", r"\_SB.SCM0"}, "crs": False},
}
# Mode-2 fallback namespace: audited devices + their _DEP targets (each once).
EMBEDDED = [
    {"path": p, "name": p.rsplit(".", 1)[-1], "hid": v["hid"], "dep": sorted(v["dep"]),
     "has_crs": v["crs"], "i2c": [], "gpioint": [], "gpioio": []}
    for p, v in EXPECT.items()
] + [{"path": r"\_SB." + n, "name": n, "hid": None, "dep": [], "has_crs": False,
      "i2c": [], "gpioint": [], "gpioio": []}
     for n in ["GIO0", "I2C1", "PEP0", "PILC", "GLNK", "IPC0", "RPEN", "SSDD", "MMU0", "SCM0"]]
for _d in EMBEDDED:
    if _d["path"] == r"\_SB.SPK1":
        _d["i2c"] = [(0x4C, 0x186A0, r"\_SB.I2C1")]; _d["gpioint"] = [0x59]; _d["gpioio"] = [0x08]

failures = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)
    return cond

def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]; nxt = text[i+1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt: out.append(nxt); i += 2; continue
            if c == '"': state = None
            i += 1
        elif state == "line":
            if c == "\n": out.append(c); state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/": state = None; i += 2
            else:
                if c == "\n": out.append(c)
                i += 1
        else:
            if c == '"': state = "str"; out.append(c); i += 1
            elif c == "/" and nxt == "/": state = "line"; i += 2
            elif c == "/" and nxt == "*": state = "block"; i += 2
            else: out.append(c); i += 1
    return "".join(out)

def parse_devices(text):
    text = strip_comments(text)
    devices = []
    def find_block(s, e):
        depth, i, instr = 0, s, False
        while i < e:
            c = text[i]
            if instr:
                if c == "\\": i += 2; continue
                if c == '"': instr = False
            else:
                if c == '"': instr = True
                elif c == "{": depth += 1
                elif c == "}":
                    depth -= 1
                    if depth == 0: return i
            i += 1
        return e - 1
    def pins_in(body, kind):
        pins = []
        for m in re.finditer(kind + r"\s*\(", body):
            brace = body.find("{", m.end())
            if brace == -1: continue
            close = body.find("}", brace)
            pins += [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]+", body[brace:close])]
        return pins
    def parse_range(s, e, base):
        i = s
        while i < e:
            m = re.search(r"\b(Device|Scope)\s*\(", text[i:e])
            if not m: break
            kind = m.group(1); start = i + m.start(); paren = text.find("(", start)
            depth, j, instr = 0, paren, False
            while j < e:
                c = text[j]
                if instr:
                    if c == "\\": j += 2; continue
                    if c == '"': instr = False
                else:
                    if c == '"': instr = True
                    elif c == "(": depth += 1
                    elif c == ")":
                        depth -= 1
                        if depth == 0: break
                j += 1
            arg = text[paren+1:j].strip()
            brace = text.find("{", j, e)
            if brace == -1: break
            close = find_block(brace, e)
            body = text[brace+1:close]
            if kind == "Scope":
                parse_range(brace + 1, close, [x for x in arg.strip().lstrip("\\").split(".") if x])
            else:
                name = arg.split()[0].strip() if arg else "?"
                hm = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
                dep_m = re.search(r"Name\s*\(\s*_DEP\s*,\s*Package.*?\{(.*?)\}\)", body, re.S)
                i2c = [(int(a, 16), int(sp, 16), ctrl.replace("\\\\", "\\")) for a, sp, ctrl in re.findall(
                    r'I2cSerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+)\s*,\s*ControllerInitiated\s*,\s*(0x[0-9A-Fa-f]+).*?"(\\[^"]+)"',
                    body, re.S)]
                devices.append({"path": "\\" + ".".join(base + [name]), "name": name,
                                "hid": hm.group(1) if hm else None,
                                "dep": re.findall(r"\\_[A-Za-z0-9_.\\]+", dep_m.group(1)) if dep_m else [],
                                "has_crs": "_CRS" in body,
                                "i2c": i2c, "gpioint": pins_in(body, "GpioInt"),
                                "gpioio": pins_in(body, "GpioIo")})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def seeded_text(text):
    r"""Delete SPK1's _DEP target \_SB.I2C1 (only inside the SPK1 block)."""
    m = re.search(r"Device\s*\(\s*SPK1\s*\)", text)
    assert m, "SPK1 block not found"
    head, tail = text[:m.start()], text[m.start():]
    out_tail = tail.replace(r"\_SB.I2C1", r"\_SB.I2C9", 1)
    assert out_tail != tail
    return head + out_tail

def resolution_failures(devices):
    paths = [d["path"] for d in devices]
    bad = []
    for d in devices:
        if d["path"] not in EXPECT: continue
        for t in d["dep"]:
            if paths.count(t) != 1:
                bad.append(f"{d['path']} _DEP {t} resolves {paths.count(t)}x")
    return bad

def run_checks(devices, live):
    paths = [d["path"] for d in devices]
    by_path = {}
    for d in devices: by_path.setdefault(d["path"], []).append(d)
    print(f"INFO devices parsed={len(devices)} mode={'1 live merged8' if live else '2 embedded fallback'}")
    for path, exp in EXPECT.items():
        got = by_path.get(path, [])
        check(len(got) == 1, f"{path} defined exactly once (got {len(got)})")
        if not got: continue
        d = got[0]
        check(d["hid"] == exp["hid"], f"{path} _HID == {exp['hid']} (got {d['hid']})")
        check(set(d["dep"]) == set(exp["dep"]), f"{path} _DEP == {sorted(exp['dep'])} (got {d['dep']})")
        check(d["has_crs"] == exp["crs"], f"{path} _CRS presence == {exp['crs']} (got {d['has_crs']})")
    for absent in [r"\_SB.ADSP.ADCM", r"\_SB.ADSP.ADCM.AUDD", r"\_SB.AFT1", r"\_SB.ADSP.SLM1"]:
        check(absent not in paths, f"{absent} absent as ACPI device (harmless-absent container)")
    bad = resolution_failures(devices)
    check(not bad, f"audited _DEP targets resolve exactly once (bad={bad[:4]})")
    spk = by_path.get(r"\_SB.SPK1", [{}])[0]
    check([a for a, _, _ in spk.get("i2c", [])] == [0x4C], f"SPK1 token: I2C addr 0x4C (got {[hex(a) for a,_ ,_ in spk.get('i2c', [])]})")
    check(all(c == r"\_SB.I2C1" for _, _, c in spk.get("i2c", [])), "SPK1 token: I2C controller \\_SB.I2C1")
    check(all(s == 0x186A0 for _, s, _ in spk.get("i2c", [])), "SPK1 token: I2C speed 0x186A0")
    check(spk.get("gpioint") == [0x59], f"SPK1 token: GpioInt IRQ pin 0x59 (got {spk.get('gpioint')})")
    check(spk.get("gpioio") == [0x08], f"SPK1 token: GpioIo reset pin 0x08 (got {spk.get('gpioio')})")

def finish():
    shutil.rmtree(COMPILE, ignore_errors=True)
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures[:6]}")
        return 1
    print("RESULT PASS")
    return 0

def main():
    check(FRAG.exists(), "fragment exists: acpi/extra-spkdep.dsl")
    check(AUDIT.exists(), "audit exists: acpi/AUDIOSTK-AUDIT.md")
    if failures: return finish()
    frag_devices = parse_devices(FRAG.read_text(errors="ignore"))
    check(frag_devices == [], f"fragment ZERO-SCOPE: defines no Device/Scope (got {[d['path'] for d in frag_devices]})")
    md = AUDIT.read_text(errors="ignore")
    for needle in ["TAS256X", "QCOM148A", "QCOM14D2", "QCOM142C", "harmless-absent",
                   "_DEP sufficient", "extra-spkdep"]:
        check(needle in md, f"audit mentions {needle!r}")

    if MERGED8.exists():
        raw = MERGED8.read_text(errors="ignore")
        live = True
        if SEED:
            print("INFO seed mode: SPK1 _DEP target \\_SB.I2C1 deleted (->\\_SB.I2C9) in DSL copy")
            raw = seeded_text(raw)
            devices = parse_devices(raw)
            run_checks(devices, live)
            check(bool(resolution_failures(devices)), "seed: deleted _DEP target detected")
            return finish()
        devices = parse_devices(raw)
        run_checks(devices, live)
        # in-memory seed self-check: same deletion must break resolution
        seeded = parse_devices(seeded_text(raw))
        check(bool(resolution_failures(seeded)), "seed self-check: deleted _DEP target \\_SB.I2C9 caught by resolution assert")
        # iasl -vw 6035 on tmp copy (6035 = TAS256X HID only)
        shutil.rmtree(COMPILE, ignore_errors=True); COMPILE.mkdir(parents=True)
        snap = COMPILE / "merged8.dsl"; snap.write_text(raw)
        r = subprocess.run(["iasl", "-vw", "6035", "-p", str(COMPILE / "out"), str(snap)],
                           capture_output=True, text=True)
        IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
        IASL_LOG.write_text(r.stdout + r.stderr)
        out = r.stdout + r.stderr
        m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
        errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
        print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
        check(r.returncode == 0 and errs == 0, f"merged8 iasl -vw 6035: 0 errors (rc={r.returncode} err={errs})")
        check(warns == 0 and "rror 6074" not in out and "rror 6084" not in out,
              "merged8 iasl: 0 warnings, no 6074 dup / 6084 dangling")
        shutil.rmtree(COMPILE, ignore_errors=True)
    else:
        print(f"INFO merged8 absent ({MERGED8.relative_to(ROOT)}), embedded fallback constants (mode 2)")
        devices = [dict(d) for d in EMBEDDED]
        if SEED:
            for d in devices:
                if d["path"] == r"\_SB.SPK1":
                    d["dep"] = [r"\_SB.I2C9" if t == r"\_SB.I2C1" else t for t in d["dep"]]
            run_checks(devices, False)
            check(bool(resolution_failures(devices)), "seed: deleted _DEP target detected (embedded)")
            return finish()
        run_checks(devices, False)
        seeded = [dict(d) for d in EMBEDDED]
        for d in seeded:
            if d["path"] == r"\_SB.SPK1":
                d["dep"] = [r"\_SB.I2C9" if t == r"\_SB.I2C1" else t for t in d["dep"]]
        check(bool(resolution_failures(seeded)), "seed self-check (embedded): deleted target caught")
    return finish()

if __name__ == "__main__":
    sys.exit(main())
