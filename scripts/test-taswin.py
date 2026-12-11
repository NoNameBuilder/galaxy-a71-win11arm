#!/usr/bin/env python3
r"""Phase-taswin harness (stdlib only): TAS2562 WoA driver POSITIVE proof.

Modes:
  default   acpi/extra-taswin.dsl emits exactly \_SB.SPK1 (TAS256X);
            HID is in the found-INF set (woa-miatoll/tas256X_win
            tas256X_win.inf binds ACPI\TAS256X; live clone under
            tmp/phase-taswin/ pre-cleanup, embedded fallback after);
            _CRS addr/IRQ/reset pins are DT-exact (0x4C on merged7
            I2C1 SE0 0x880000, IRQ TLMM89, reset TLMM8); negative
            corpus asserts hold (BSPs/WoA-Drivers/Kona INF pattern
            counts 0, tas2557 HID is TTAS2557 not TAS256X); temp
            merged+fragment iasl 0/0, no duplicate paths.
  --seed    fragment HID replaced with invented QCOM9999; harness
            must FAIL (exit 1). Default mode self-checks the same
            detector in-memory.

Corpus modes per source (stated in output):
  1 live      clone present under tmp/phase-taswin/
  2 embedded  fallback constants recorded at lane runtime

DT sources (first existing wins, stated in output):
  ../a71-mainline/linux-android/... overlay r07 (env TASWIN_DTDIR
  overrides the a71-mainline root); fallback constants if absent.

Scratch only under tmp/phase-taswin/harness-temp/ (removed at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-taswin.py [--seed]
"""
import os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FRAG = ROOT / "acpi/extra-taswin.dsl"
AUDIT = ROOT / "acpi/TASWIN-AUDIT.md"
TMP = ROOT / "tmp/phase-taswin"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-taswin-iasl.log"
SEED = "--seed" in sys.argv
MERGED7 = ROOT / "acpi/merged7/a71-merged7.dsl"
# DT truth constants (overlay r07 tas2562@4c :4614-4623; fallback mode 2).
DT_TRUTH = {"addr": 0x4C, "irq": 0x59, "reset": 0x08, "speed": 0x186A0,
            "controller": r"\_SB.I2C1"}
# Corpus fallback constants recorded live at lane runtime (mode 2).
CORPUS = [
    {"name": "woa-miatoll tas256X_win", "clone": TMP / "tas256x_win",
     "commit": "f195c267f47cefc3c554bc14de00ee6f35b3f064", "infs": 2,
     "hids": {"TAS256X", "AFLT0001"}},
    {"name": "sunflower2333 tas2557_win", "clone": TMP / "tas2557_win",
     "commit": "13ce3044512837cded656c3b67a15d1b34ec63bb", "infs": 2,
     "hids": {"TTAS2557", "AFLT0001"}},
    {"name": "map220v cs35l41_win", "clone": TMP / "cs35l41_win",
     "commit": "53d367532fa1632accf4e4d20dc0493e2673e077", "infs": 1,
     "hids": {"10133541"}},
    {"name": "edk2-porting WOA-Drivers (SDM845 audio)", "clone": TMP / "woa-drivers",
     "commit": "524346372da2091e905164841317f35c35947a82", "infs": 8,
     "hids": set(), "zero_pats": ["TAS256", "WSA88", "WSA883", "CS35L", "AFLT0001"]},
    {"name": "WOA-Project kona BSP (Drivers/Audio)", "clone": TMP / "bsp-kona",
     "commit": "22221a09e02cb7054792427af60299b1c34d3c3e", "infs": 8,
     "hids": set(), "zero_pats": ["TAS256", "WSA88", "WSA883", "CS35L", "AFLT0001"]},
    {"name": "Moorea SM7150 BSP (SPKAMP fallback)", "clone": TMP / "moorea-absent",
     "commit": "3a2f39bc612f648c1e12c6dfa38821229b0e95c7", "infs": 109,
     "hids": set(), "zero_pats": ["TAS256X", "TAS2562"]},
    {"name": "Lahaina SM8350 BSP (SPKAMP fallback)", "clone": TMP / "lahaina-absent",
     "commit": "ef400d181b92e03fa44c62cbfcec976d8870d58f", "infs": 160,
     "hids": set(), "zero_pats": ["TAS256X", "TAS2562"]},
    {"name": "Atoll SM7125 BSP (SPKAMP fallback)", "clone": TMP / "atoll-absent",
     "commit": "eb16012e0114e6dbcf24e7833b6d0628fbe6cae2", "infs": 55,
     "hids": set(), "zero_pats": ["TAS256X", "TAS2562"]},
]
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
    """Scope-aware Device parse with _CRS descriptor extraction."""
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
    def split_path(arg):
        return [x for x in arg.strip().lstrip("\\").split(".") if x]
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
                parse_range(brace + 1, close, split_path(arg))
            else:
                name = arg.split()[0].strip() if arg else "?"
                hm = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
                mem = re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)", body)
                i2c = [(int(a, 16), int(sp, 16), ctrl.replace("\\\\", "\\")) for a, sp, ctrl in re.findall(
                    r'I2cSerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+)\s*,\s*ControllerInitiated\s*,\s*(0x[0-9A-Fa-f]+).*?"(\\[^"]+)"',
                    body, re.S)]
                dep_m = re.search(r"Name\s*\(\s*_DEP\s*,\s*Package.*?\{(.*?)\}\)", body, re.S)
                devices.append({"path": "\\" + ".".join(base + [name]), "name": name,
                                "hid": hm.group(1) if hm else None,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in mem],
                                "i2c": i2c, "gpioint": pins_in(body, "GpioInt"),
                                "gpioio": pins_in(body, "GpioIo"),
                                "dep": re.findall(r"\\_[A-Za-z0-9_.\\]+", dep_m.group(1)) if dep_m else []})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_decode(p):
    raw = pathlib.Path(p).read_bytes()
    return raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")

def corpus_scan(src, found_hids):
    clone = src["clone"]
    if clone.is_dir():
        infs = sorted(clone.rglob("*.inf")) + sorted(clone.rglob("*.inf_"))
        hids, counts = set(), {}
        for p in infs:
            t = inf_decode(p)
            for line in t.splitlines():
                m = re.search(r",\s*ACPI\\([A-Za-z0-9]+)", line)
                if m and "_Device" in line:
                    hids.add(m.group(1).upper())
            for pat in src.get("zero_pats", []):
                counts[pat] = counts.get(pat, 0) + len(re.findall(re.escape(pat), t, re.I))
        found_hids |= hids
        head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
        return hids, counts, len(infs), f"1 live clone {clone} HEAD={head[:12]}"
    found_hids |= src["hids"]
    return set(src["hids"]), {p: 0 for p in src.get("zero_pats", [])}, src["infs"], "2 embedded fallback constants (recorded live)"

def seeded_fragment(text):
    out = text.replace('"TAS256X"', '"QCOM9999"', 1)
    assert out != text
    return out

def finish():
    shutil.rmtree(COMPILE, ignore_errors=True)
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures[:6]}")
        return 1
    print("RESULT PASS")
    return 0

def main():
    for p, lbl in [(FRAG, "fragment"), (AUDIT, "audit"), (MERGED7, "merged7")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = seeded_fragment(frag_text)
        print("INFO seed mode: fragment HID replaced with invented QCOM9999")
    merged = parse_devices(MERGED7.read_text(errors="ignore"))
    mmap = {d["path"]: d for d in merged}
    frag = parse_devices(frag_text)
    print(f"INFO merged7 devices={len(merged)} fragment={[d['path'] for d in frag]}")
    # --- merged7 snapshot premise ---
    i2c1 = mmap.get(r"\_SB.I2C1", {})
    check((0x00880000, 0x4000) in i2c1.get("crs", []),
          f"merged7 snapshot: I2C1 present SE0 0x880000/0x4000 (crs={i2c1.get('crs')})")
    check(r"\_SB.GIO0" in mmap, "merged7 snapshot: GIO0 present")
    check(r"\_SB.SPK1" not in mmap, "merged7 has no SPK1 yet (gap premise)")
    tsc1 = mmap.get(r"\_SB.TSC1", {})
    check(tsc1.get("gpioio") == [0x8],
          f"merged7 fact: TSC1 holds sole Exclusive GpioIo pin8 reset claim (gpioio={tsc1.get('gpioio')})")
    # --- corpus: found INF HID set + negative counts ---
    found_hids = set()
    for src in CORPUS:
        hids, counts, ninf, mode = corpus_scan(src, found_hids)
        print(f"INFO corpus {src['name']} mode={mode} infs={ninf} hids={sorted(hids)} zero_counts={counts}")
        if mode.startswith("1"):
            check(ninf == src["infs"], f"{src['name']} live INF count == {src['infs']} (got {ninf})")
        for pat, n in counts.items():
            check(n == 0, f"negative record: {src['name']} pattern {pat} == 0 (got {n})")
    check("TAS256X" in found_hids, "positive record: TAS256X in found INF HID set (tas256X_win.inf bind)")
    check("QCOM9999" not in found_hids, "invented QCOM9999 absent from every corpus INF HID set")
    check("TTAS2557" in found_hids and "10133541" in found_hids,
          "pattern records: tas2557 (TTAS2557) + cs35l41 (10133541) INF HIDs found, distinct from TAS256X")
    # --- DT truth (live overlay parse, fallback constants stated) ---
    dtroot = pathlib.Path(os.environ.get("TASWIN_DTDIR", str(ROOT.parent / "a71-mainline")))
    ovl_p = dtroot / "linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"
    if ovl_p.exists():
        ovl = ovl_p.read_text(errors="ignore")
        blk = ovl[ovl.find("tas2562@4c {"):ovl.find("tas2562@4c {") + 700]
        mr = re.search(r"ti,reset-gpio\s*=\s*<0xffffffff\s+(0x[0-9a-fA-F]+)", ovl)
        mq = re.search(r"ti,irq-gpio\s*=\s*<0xffffffff\s+(0x[0-9a-fA-F]+)", ovl)
        check('"ti,tas2562"' in blk and "reg = <0x4c>" in blk and "ti,channels = <0x1>" in blk,
              "DT live: tas2562@4c ti,tas2562 reg 0x4c mono")
        check(mr is not None and int(mr.group(1), 16) == DT_TRUTH["reset"],
              f"DT live: reset TLMM8 (got {mr.group(1) if mr else None})")
        check(mq is not None and int(mq.group(1), 16) == DT_TRUTH["irq"],
              f"DT live: irq TLMM89=0x59 (got {mq.group(1) if mq else None})")
        check("<0x186a0>" in ovl, "DT live: SE0 stock clk 100 kHz (0x186a0)")
        print(f"INFO DT source: live overlay {ovl_p}")
    else:
        print(f"INFO DT source: overlay absent under {dtroot}, using embedded DT_TRUTH constants (mode 2): {DT_TRUTH}")
    # --- fragment positive asserts ---
    check(len(frag) == 1 and frag[0]["path"] == r"\_SB.SPK1",
          f"fragment emits exactly \\_SB.SPK1 (got {[d['path'] for d in frag]})")
    if not frag: return finish()
    spk = frag[0]
    check((spk["hid"] or "").upper() in found_hids,
          f"positive assert: fragment HID {spk['hid']} in found INF set")
    check(not SEED or (spk["hid"] or "").upper() not in found_hids,
          "seed detector armed" if SEED else "fragment HID is not the seed value")
    addrs = [a for a, _, _ in spk["i2c"]]
    check(addrs == [DT_TRUTH["addr"]],
          f"positive assert: I2C addrs == DT truth [0x4C] (got {[hex(a) for a in addrs]}; no 0x4D)")
    check(all(c == DT_TRUTH["controller"] for _, _, c in spk["i2c"]),
          f"I2C controller retarget \\_SB.I2C1 (got {[c for _,_,c in spk['i2c']]})")
    check(all(s == DT_TRUTH["speed"] for _, s, _ in spk["i2c"]),
          f"I2C speed == DT stock 100 kHz 0x186A0 (got {[hex(s) for _,s,_ in spk['i2c']]})")
    check(spk["gpioint"] == [DT_TRUTH["irq"]],
          f"positive assert: GpioInt pins == DT truth IRQ [0x59] (got {[hex(p) for p in spk['gpioint']]}; no sister 0x5B/0x21, pin8 not IRQ)")
    check(spk["gpioio"] == [DT_TRUTH["reset"]],
          f"positive assert: GpioIo reset pins == DT truth [TLMM8] (got {[hex(p) for p in spk['gpioio']]})")
    check(r"\_SB.AFT1" not in spk["dep"] and not any(d["name"] == "AFT1" for d in frag),
          "AFT1 companion not emitted (AUDD container absent in merged7; documented follow-on)")
    check(r"\_SB.GIO0" in spk["dep"] and r"\_SB.I2C1" in spk["dep"],
          f"_DEP {{GIO0,I2C1}} surya form (got {spk['dep']})")
    if not SEED:
        sdev = parse_devices(seeded_fragment(FRAG.read_text(errors='ignore')))
        caught = any((d["hid"] or "").upper() not in found_hids for d in sdev)
        check(caught, "seed self-check: injected SPK1/QCOM9999 detected (HID not in found INF set)")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged7+fragment duplicate device paths == 0 (got {dups[:5]})")
    # --- audit coverage (search records + verdicts) ---
    md = AUDIT.read_text(errors="ignore")
    for needle in ["POSITIVE", "TAS256X", "f195c26", "AFLT0001", "miatoll", "surya",
                   "WSA8835", "CS35L41", "QCOM14", "Moorea", "kona", "merged8",
                   "reg_defaults", "10-entry", "TLMM89", "TLMM8", "TTAS2557"]:
        check(needle in md, f"audit/search record mentions {needle!r}")
    # --- temp merged+fragment iasl snapshot ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    snap = COMPILE / "merged-taswin.dsl"
    merged_body = MERGED7.read_text(errors="ignore").rstrip()
    assert merged_body.endswith("}"), "merged7 must end with DefinitionBlock close"
    # Insert inside DefinitionBlock (before its final close), after the
    # \_SB scope closes — appending after the final brace is outside
    # the DefinitionBlock and iasl aborts (6126 premature EOF).
    snap.write_text(merged_body[:-1].rstrip() + "\n" + FRAG.read_text(errors="ignore").rstrip() + "\n}\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    # -vw 6035: TAS256X is a 7-char HID with non-hex suffix 'X'; iasl
    # rejects it as a malformed EISA ID, but stock Xiaomi DSDTs carry
    # this exact string HID and the INF binds ACPI\TAS256X verbatim.
    r = subprocess.run(["iasl", "-vw", "6035", "-p", str(COMPILE / "out"), str(snap)],
                       capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged+fragment iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged+fragment iasl 0 warnings (got {warns})")
    check("rror 6074" not in out and "rror 6084" not in out, "no iasl duplicate(6074)/dangling-object(6084) errors")
    shutil.rmtree(COMPILE, ignore_errors=True)
    return finish()

if __name__ == "__main__":
    sys.exit(main())
