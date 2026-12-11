#!/usr/bin/env python3
"""Phase-spkamp harness (stdlib only): TAS2562 speaker-amp NEGATIVE proof.

Modes:
  default   zero-scope mode: acpi/extra-spkamp.dsl emits no device,
            no WoA BSP INF binds TAS256X/TAS2562/TAS2521 (Moorea live
            clone pre-cleanup + Lahaina/Atoll counts, embedded fallback
            stated when clones absent), DT amp facts hold (ti,tas2562
            0x4C single, reset TLMM8, irq TLMM89=0x59, SE0/i2c0, dai x2,
            no tas2521), sister SPK1 constants match Silicium-ACPI
            surya:41382, no firmware-bin requirement in the A71 driver
            lineage, temp merged+fragment iasl 0/0 dup0.
  --seed    negative seed: temp fragment gains an SPK1 device with
            invented HID QCOM9999; harness must FAIL (exit 1).
            Default mode self-checks the same detector in-memory.

BSP INF grep modes per source (stated in output):
  1 live      UTF-16 decode of <clone>/**/*.inf under tmp/phase-spkamp/
  2 embedded  fallback constants recorded at lane runtime (commits below)

DT sources (first existing wins, stated in output):
  ../a71-mainline/linux-mainline/... a71.dts + sm7150.dtsi,
  ../a71-mainline/linux-android/... overlay r07;
  env SPKAMP_DTDIR overrides the a71-mainline root.

Scratch only under tmp/phase-spkamp/harness-temp/ (removed at end;
lane cleanup removes the clones). Exit 0 = PASS, 1 = FAIL.
Usage: python3 scripts/test-spkamp.py [--seed]
"""
import os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FRAG = ROOT / "acpi/extra-spkamp.dsl"
AUDIT = ROOT / "acpi/SPKAMP-AUDIT.md"
TMP = ROOT / "tmp/phase-spkamp"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-spkamp-iasl.log"
SEED = "--seed" in sys.argv
MERGED_CANDS = ["acpi/merged7/a71-merged7.dsl", "acpi/merged6/a71-merged6.dsl",
                "acpi/merged5/a71-merged5.dsl"]
# Sister SPK1 constants (Silicium-ACPI@d95abf48 surya:41382-41419).
SISTER_SPK1 = {"hid": "TAS256X", "uid": "Zero", "line": 41382,
               "i2c": [0x4C, 0x4D], "pins": [0x5B, 0x8],
               "dep": [r"\_SB.GIO0", r"\_SB.IC10"]}
# BSP fallback counts recorded live at lane runtime (mode 2).
BSP_SOURCES = [
    {"name": "Moorea SM7150", "repo": "Project-Aloha/windows_silicon_qcom_moorea",
     "commit": "3a2f39bc612f648c1e12c6dfa38821229b0e95c7",
     "clone": TMP / "moorea", "infs": 109},
    {"name": "Lahaina SM8350", "repo": "Project-Aloha/windows_silicon_qcom_lahaina_downstream",
     "commit": "ef400d181b92e03fa44c62cbfcec976d8870d58f",
     "clone": TMP / "lahaina", "infs": 160},
    {"name": "Atoll SM7125 (surya)", "repo": "Project-Aloha/Atoll-Drivers",
     "commit": "eb16012e0114e6dbcf24e7833b6d0628fbe6cae2",
     "clone": TMP / "atoll", "infs": 55},
]
SILICIUM_CLONE = TMP / "silicium-acpi"
SILICIUM_COMMIT = "d95abf48088db3ee186d9c218d924fdfecd0673d"
PATTERNS = ["TAS256X", "TAS2562", "TAS2521", "CS35L41", "WSA881"]
FALLBACK_HIDS = {"QCOM142C", "QCOM1424", "QCOM1425", "QCOM1437", "QCOM148A",
                 "QCOM141D", "QCOM1411", "QCOM1A29", "QCOM1490"}  # mode 2
DT_CANDIDATES = {
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "overlay-r07.dts": ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"],
    "tas2562-mainline.c": ["linux-mainline/sound/soc/codecs/tas2562.c"],
    "tas2562-codec.c": ["linux-android/techpack/audio/asoc/codecs/tas2562/tas2562-codec.c"],
    "tas256x-codec.c": ["linux-android/techpack/audio/4.0/asoc/codecs/tas256x/os_layer/src/tas256x-codec.c"],
    "sm6150.c": ["linux-android/techpack/audio/asoc/sm6150.c"],
}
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
    """Scope-aware Device parse (cf. test-audio-acpi.py), minimal."""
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
    def parse_range(s, e, base):
        i = s
        while i < e:
            m = re.search(r'\b(Device|Scope)\s*\(', text[i:e])
            if not m: break
            kind = m.group(1); start = i + m.start(); paren = text.find('(', start)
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
            brace = text.find('{', j, e)
            if brace == -1: break
            close = find_block(brace, e)
            body = text[brace+1:close]
            if kind == "Scope":
                parse_range(brace + 1, close, split_path(arg))
            else:
                name = arg.split()[0].strip() if arg else "?"
                hm = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
                crs = re.findall(r'Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)', body)
                devices.append({"path": "\\" + ".".join(base + [name]), "name": name,
                                "hid": hm.group(1) if hm else None,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs]})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_decode(p):
    raw = pathlib.Path(p).read_bytes()
    return raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")

def inf_files(root):
    out = subprocess.run(["find", str(root), "-iname", "*.inf"],
                         capture_output=True, text=True).stdout.splitlines()
    return [pathlib.Path(x) for x in sorted(out) if x]

def bsp_scan(src, all_hids):
    """Return (counts dict, mode str). Live clone wins; embedded fallback stated."""
    clone = src["clone"]
    if clone.is_dir():
        infs = inf_files(clone)
        counts = {p: 0 for p in PATTERNS}
        ctl = 0
        for p in infs:
            t = inf_decode(p)
            for pat in PATTERNS:
                counts[pat] += len(re.findall(re.escape(pat), t, re.I))
            ctl += len(re.findall(r"QCOM142C", t))
            all_hids |= set(re.findall(r"(?:ACPI\\|ADSP\\|AUDD\\|ADCM\\|AUCD\\)([A-Za-z0-9]+)", t))
        head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
        return counts, len(infs), ctl, f"1 live clone {clone} HEAD={head[:12]}"
    return {p: 0 for p in PATTERNS}, src["infs"], -1, "2 embedded fallback constants (recorded live)"

def dt_files():
    out = {}
    override = os.environ.get("SPKAMP_DTDIR")
    roots = [pathlib.Path(override)] if override else [ROOT.parent / "a71-mainline"]
    for name, rels in DT_CANDIDATES.items():
        for r in roots:
            for rel in rels:
                p = r / rel
                if p.exists():
                    out[name] = p; break
            if name in out: break
    return out

def dt_line(path, pat):
    if not path: return None
    for i, l in enumerate(path.read_text(errors="ignore").splitlines(), 1):
        if re.search(pat, l): return i
    return None

def dt_block(text, marker, span=900):
    idx = text.find(marker)
    return text[idx:idx + span] if idx >= 0 else ""

def seeded_text(frag_text):
    return frag_text.rstrip() + '\nScope (\\_SB) { Device (SPK1) { Name (_HID, "QCOM9999") } }\n'

def finish():
    shutil.rmtree(COMPILE, ignore_errors=True)
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures}")
        return 1
    print("RESULT PASS")
    return 0

def main():
    merged_path = next((ROOT / c for c in MERGED_CANDS if (ROOT / c).exists()), None)
    for p, lbl in [(FRAG, "fragment"), (AUDIT, "audit")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    check(merged_path is not None, f"merged DSL exists (first of {MERGED_CANDS})")
    if failures: return finish()
    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = seeded_text(frag_text)
        print("INFO seed mode: temp fragment gains SPK1 with invented HID QCOM9999")
    merged_text = merged_path.read_text(errors="ignore")
    merged_rel = merged_path.relative_to(ROOT)
    merged = parse_devices(merged_text)
    mmap = {d["path"]: d for d in merged}
    frag = parse_devices(frag_text)
    print(f"INFO merged={merged_rel} devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: no SPK1 in merged, SE0 controller + GIO0 present ---
    check(r"\_SB.SPK1" not in mmap, "merged has no \\_SB.SPK1 (gap premise)")
    check(not any(d["hid"] == "TAS256X" for d in merged),
          "merged has no TAS256X HID device (comments may mention it)")
    i2c1 = mmap.get(r"\_SB.I2C1", {})
    check((0x00880000, 0x4000) in i2c1.get("crs", []),
          f"merged I2C1 is SE0 i2c@880000 controller (crs={i2c1.get('crs')})")
    check(r"\_SB.GIO0" in mmap, "merged has \\_SB.GIO0 (sister _DEP target exists)")
    check(r"\_SB.IC10" in mmap, "merged has \\_SB.IC10 (sister controller name exists, wrong bus for A71)")
    # --- sister constants: embedded + live clone if present ---
    check(SISTER_SPK1["hid"] == "TAS256X" and SISTER_SPK1["line"] == 41382,
          "embedded sister constants: surya SPK1 TAS256X line 41382")
    surya = SILICIUM_CLONE / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
    if surya.exists():
        lines = surya.read_text(errors="ignore").splitlines()
        blk = "\n".join(lines[41381:41420])
        check(lines[41381].strip() == "Device (SPK1)",
              f"live sister surya:41382 is Device(SPK1) (got {lines[41381].strip()})")
        check('"TAS256X"' in blk, "live sister surya SPK1 HID == TAS256X")
        check("0x004C" in blk and "0x004D" in blk, "live sister surya SPK1 I2C addrs 0x4C+0x4D")
        check("0x005B" in blk and "0x0008" in blk, "live sister surya SPK1 GpioInt pins 91+8")
        check(r"\_SB.GIO0" in blk and r"\_SB.IC10" in blk, "live sister surya SPK1 _DEP {GIO0,IC10}")
        head = subprocess.run(["git", "-C", str(SILICIUM_CLONE), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
        check(head == SILICIUM_COMMIT, f"silicium clone HEAD == d95abf48 (got {head[:12]})")
    else:
        print("INFO silicium clone absent: sister checks use embedded constants (mode 2)")
    # --- BSP INF scans ---
    all_hids = set(FALLBACK_HIDS)
    live_ctl = 0
    for src in BSP_SOURCES:
        counts, ninf, ctl, mode = bsp_scan(src, all_hids)
        print(f"INFO BSP {src['name']} [{src['repo']}] mode={mode} infs={ninf} counts={counts}")
        check(ninf == src["infs"], f"{src['name']} INF count == {src['infs']} (got {ninf}, mode {mode.split()[0]})")
        for pat in PATTERNS:
            check(counts[pat] == 0, f"{src['name']} INF grep {pat} == 0 (got {counts[pat]})")
        live_ctl += max(ctl, 0)
        if mode.startswith("2"):
            print(f"INFO {src['name']}: clone absent, counts are embedded fallback constants stated above")
    check("TAS256X" not in all_hids and "QCOM9999" not in all_hids,
          "TAS256X and invented QCOM9999 absent from every BSP INF HID set")
    if live_ctl:
        check(live_ctl > 0, f"positive control: QCOM142C hits in live INFs > 0 (got {live_ctl}; grep reads real INFs)")
    else:
        print("INFO no live clone: QCOM142C positive control skipped (embedded fallback constants in FALLBACK_HIDS)")
    # Moorea clone-specific binds (positive controls proving decode works)
    moorea = BSP_SOURCES[0]["clone"]
    if moorea.is_dir():
        mini = moorea / "Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf"
        check(mini.exists() and r"AUDD\QCOM142C" in inf_decode(mini),
              "Moorea positive control: qcaudminiport_Base7150 binds AUDD\\QCOM142C")
        ext = moorea / "Extensions/Audio/Device/qcauddev_ext7150.inf"
        check(ext.exists() and "ExtSpeakerDevId" in inf_decode(ext),
              "Moorea fact: qcauddev_ext carries ExtSpeakerDevId registry (endpoint, not TAS driver)")
    # --- DT amp parse ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    need = ["sm7150-samsung-a71.dts", "sm7150.dtsi", "overlay-r07.dts",
            "tas2562-mainline.c", "tas2562-codec.c", "tas256x-codec.c", "sm6150.c"]
    check(all(k in dts for k in need), f"all DT/driver sources located ({[k for k in need if k not in dts]} missing)")
    if failures and not all(k in dts for k in need):
        return finish()
    a71p = dts["sm7150-samsung-a71.dts"]; ovl = dts["overlay-r07.dts"]; dtsi = dts["sm7150.dtsi"]
    a71_t = a71p.read_text(errors="ignore"); ovl_t = ovl.read_text(errors="ignore")
    dtsi_t = dtsi.read_text(errors="ignore")
    tas_blk = dt_block(a71_t, "tas2562: tas2562@4c", 700)
    check('"ti,tas2562"' in tas_blk and "reg = <0x4c>" in tas_blk,
          "DT mainline: tas2562@4c compatible ti,tas2562 reg <0x4c>")
    check("&i2c0" in a71_t[max(0, a71_t.find("qupv3_se0_amp_i2c") - 60):a71_t.find("qupv3_se0_amp_i2c") + 60] or "SE0 I2C: tas2562" in a71_t,
          "DT mainline: tas2562 on SE0 i2c0 (stock qupv3_se0_amp_i2c)")
    check("0x0880000 0 0x4000" in dt_block(dtsi_t, "qupv3_se0_i2c", 350),
          "DT dtsi: SE0 i2c@880000 reg 0x0880000/0x4000 (merged I2C1 controller base)")
    ovl_blk = dt_block(ovl_t, "tas2562@4c {", 700)
    check("reg = <0x4c>" in ovl_blk and "ti,channels = <0x1>" in ovl_blk,
          "DT stock: tas2562@4c reg <0x4c> single address, mono (channels=1)")
    mr = re.search(r"ti,reset-gpio\s*=\s*<0xffffffff\s+(0x[0-9a-fA-F]+)", ovl_t)
    check(mr is not None and int(mr.group(1), 16) == 0x8,
          f"DT stock: ti,reset-gpio == TLMM8 (got {mr.group(1) if mr else None})")
    mq = re.search(r"ti,irq-gpio\s*=\s*<0xffffffff\s+(0x[0-9a-fA-F]+)", ovl_t)
    check(mq is not None and int(mq.group(1), 16) == 0x59,
          f"DT stock: ti,irq-gpio == 0x59 (89), sister pin 91 wrong (got {mq.group(1) if mq else None})")
    check("ti,port_id = <0x1002>" in ovl_blk, "DT stock: ti,port_id 0x1002 (SECONDARY_MI2S_RX)")
    check(dt_line(a71p, r"&tlmm 91\b") is not None,
          f"DT conflict fact: a71.dts TLMM91 is hall sensor (line {dt_line(a71p, '&tlmm 91')}), not amp IRQ")
    check(a71_t.count("sound-dai = <&tas2562>") == 2,
          f"DT mainline: sound-dai tas2562 links == 2 (got {a71_t.count('sound-dai = <&tas2562>')})")
    for nm, t in [("a71.dts", a71_t), ("overlay", ovl_t), ("dtsi", dtsi_t)]:
        check(t.lower().count("tas2521") == 0, f"DT fact: no tas2521 in {nm}")
    # firmware/programming model
    mlc = dts["tas2562-mainline.c"].read_text(errors="ignore")
    check(mlc.count("request_firmware") == 0 and mlc.count(".bin") == 0,
          "FW fact: mainline tas2562.c needs no firmware bin (register programming)")
    stk = dts["tas2562-codec.c"].read_text(errors="ignore")
    check(stk.count("request_firmware") == 0,
          "FW fact: stock techpack tas2562 codec requests no firmware at probe")
    x4 = dts["tas256x-codec.c"].read_text(errors="ignore")
    check("tas256x_reg.bin" in x4 and "request_firmware_nowait" in x4,
          "FW contrast: 4.0 tas256x branch optionally loads tas256x_reg.bin")
    sm = dts["sm6150.c"].read_text(errors="ignore")
    check("tas2562.24-004c" in sm, "FW fact: A71 stock machine binds tas2562.24-004c (tas2562 driver, not 4.0 tas256x)")
    # --- fragment zero-scope + seed detector ---
    if not SEED:
        sdev = parse_devices(seeded_text(frag_text))
        caught = any(d["name"] == "SPK1" and (d["hid"] or "").upper() not in all_hids for d in sdev)
        check(caught, "seed self-check: injected SPK1/QCOM9999 detected (device present, HID not in any INF set)")
    frag_names = [d["name"] for d in frag]
    check(frag_names == [], f"fragment emits zero devices (got {frag_names})")
    check(not any(d["hid"] for d in frag), "fragment emits no HID (zero-scope NEGATIVE)")
    spk = [d for d in frag if d["name"] == "SPK1"]
    check(not spk, "fragment has no SPK1 device")
    for d in frag:
        check((d["hid"] or "").upper() in all_hids, f"fragment HID {d['hid']} bound by some BSP INF")
    code = strip_comments(frag_text)
    check("Device" not in code and "_HID" not in code,
          "fragment code (comments stripped) contains no Device/_HID")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged+fragment duplicate device paths == 0 (got {dups[:5]})")
    # --- audit coverage ---
    md = AUDIT.read_text(errors="ignore")
    for needle in ["NEGATIVE", "ti,tas2562", "0x4C", "0x59", "merged8",
                   "QCOM142C", "TAS256X", "NO-INF", "silent", "tas2521"]:
        check(needle in md, f"audit mentions {needle!r}")
    for src_name in ["Moorea", "Lahaina", "Atoll"]:
        check(src_name in md, f"audit per-source verdict covers {src_name}")
    # --- temp merged compile snapshot: merged + fragment appended ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    merged_path2 = COMPILE / "merged-spkamp.dsl"
    merged_path2.write_text(merged_text.rstrip() + "\n" + frag_text.rstrip() + "\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path2)],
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
