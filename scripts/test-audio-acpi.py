#!/usr/bin/env python3
"""Phase-audio harness (stdlib only): ARPD fragment + negative proof.

Modes:
  default   positive mode: acpi/extra-audio.dsl contains exactly
            ARPD (HID in Moorea INF set, no _CRS so DT subset is
            vacuous, _DEP targets present in merged5+fragment,
            no negative-seat devices, temp merged5+fragment iasl
            0 errors/0 warnings/0 dups). Also asserts the DT/INF
            facts behind every NEGATIVE verdict in the audit
            classification table.
  --seed    negative seed: temp fragment HID replaced with
            invented QCOM9999; harness must FAIL (exit 1).
            Normal mode also self-checks the same detector
            in-memory.

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-audio/moorea/**/*.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes (in-repo)
  3 embedded    fallback constants below (relevant HIDs only)

DT sources (first existing wins, stated in output):
  sm7150.dtsi / sm7150-samsung-a71.dts under
  ../a71-mainline/linux-mainline/... (host checkout), overlay r07
  and sdmmagpie.dtsi under ../a71-mainline/linux-android/...;
  env AUDIO_DTDIR overrides a root containing
  arch/arm64/boot/dts/{qcom,samsung}/.

Scratch only under tmp/phase-audio/harness-temp/ (removed by
harness at end; lane cleanup removes the clones).
Exit 0 = PASS, 1 = FAIL.
Usage: python3 scripts/test-audio-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
FRAG = ROOT / "acpi/extra-audio.dsl"
AUDIT = ROOT / "acpi/AUDIO-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-audio"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-audio-iasl.log"
SEED = "--seed" in sys.argv
NAMES = ["ARPD"]
NEGATIVE_NAMES = ["BAM5", "SPK1", "CDI", "SLM1", "ADCM", "AUDD", "MBHC", "QCRT"]
EXPECTED_HID = {"ARPD": "QCOM148A"}
CANDIDATE_PATHS = [
    r"\_SB.ARPD", r"\_SB.BAM5", r"\_SB.SPK1", r"\_SB.CDI",
    r"\_SB.ADSP.SLM1", r"\_SB.ADSP.ADCM", r"\_SB.ADSP.ADCM.AUDD",
    r"\_SB.ADSP.ADCM.AUDD.MBHC", r"\_SB.ADSP.ADCM.AUDD.QCRT",
]
EXPECTED_VERDICT = {p: ("ADD-FRAGMENT" if p == r"\_SB.ARPD" else "NEGATIVE")
                    for p in CANDIDATE_PATHS}
FALLBACK_CODES = {"148A", "1460", "141D", "14D2", "1420", "140A",
                  "1432", "1410", "1424", "1425", "142C", "1437"}  # mode 3
DT_CANDIDATES = {
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sm7150-sec-a71-eur-overlay-r07.dts": ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"],
    "sdmmagpie.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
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
    """Scope-aware Device/ThermalZone/Processor parse (cf. test-auds-acpi.py)."""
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
    def hid_of(body):
        hid = None; cid = []; uid = None
        m = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
        if m: hid = m.group(1)
        nm = re.search(r'Name\s*\(\s*_CID\b', body)
        if nm:
            openp = body.find('(', nm.start()); depth, j = 0, openp
            while j < len(body):
                if body[j] == '(': depth += 1
                elif body[j] == ')':
                    depth -= 1
                    if depth == 0: break
                j += 1
            cid = re.findall(r'"([^"]*)"', body[openp:j])
        um = re.search(r'Name\s*\(\s*_UID\s*,\s*([^)]+)\)', body)
        if um: uid = um.group(1).strip()
        return hid, cid, uid
    def split_path(arg):
        return [x for x in arg.strip().lstrip("\\").split(".") if x]
    def parse_range(s, e, base):
        i = s
        while i < e:
            m = re.search(r'\b(Device|ThermalZone|Processor|Scope)\s*\(', text[i:e])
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
            ln = text.count("\n", 0, start) + 1
            if kind == "Scope":
                parse_range(brace + 1, close, split_path(arg))
            else:
                name = arg.split()[0].strip() if arg else "?"
                full = "\\" + ".".join(base + [name])
                hid, cid, uid = hid_of(body)
                dep = []
                dm = re.search(r'Name\s*\(\s*_DEP\b', body)
                if dm:
                    openp = body.find('(', dm.start()); depth2, j2 = 0, openp
                    while j2 < len(body):
                        if body[j2] == '(': depth2 += 1
                        elif body[j2] == ')':
                            depth2 -= 1
                            if depth2 == 0: break
                        j2 += 1
                    dep = re.findall(r'\\_SB(?:\.[\w]+)+', body[openp:j2])
                crs = re.findall(r'Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)', body)
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "uid": uid, "line": ln, "dep": dep,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs]})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_decode(p):
    raw = pathlib.Path(p).read_bytes()
    return raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")

def inf_codes():
    """Return (codes:set[str], mode:str). Codes are 4-hex suffixes e.g. '148A'."""
    clone = TMP / "moorea"
    if clone.is_dir():
        codes = set()
        for p in clone.rglob("*.inf"):
            txt = inf_decode(p)
            codes |= set(re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_)(\w{4})", txt, re.I))
        if codes:
            return codes, f"1 tmp-clone ({clone}, {len(list(clone.rglob('*.inf')))} INFs UTF-16 decoded)"
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set()
        for inf in d.get("infs", []):
            codes |= {c.upper() for c in inf.get("hid_codes", [])}
        if codes:
            return codes, "2 manifest (out/driver-manifest.json infs[].hid_codes)"
    return set(FALLBACK_CODES), "3 embedded fallback constants"

def dt_files():
    out = {}
    override = os.environ.get("AUDIO_DTDIR")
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

def dt_block(text, marker, span=1400):
    idx = text.find(marker)
    return text[idx:idx + span] if idx >= 0 else ""

def hid_in_inf(hid, cid, codes):
    cands = ([hid] if hid else []) + list(cid)
    return any(c.upper().replace("QCOM", "") in codes for c in cands)

def main():
    for p, lbl in [(MERGED5, "merged5"), (FRAG, "fragment"), (AUDIT, "audit"), (FIXTURE, "fixture")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = frag_text.replace('"QCOM148A"', '"QCOM9999"', 1)
        print("INFO seed mode: fragment temp HID QCOM148A -> invented QCOM9999")
        check('"QCOM9999"' in frag_text, "seed injected invented HID into temp fragment")
    merged = parse_devices(MERGED5.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    fmap = {d["name"]: d for d in frag}
    print(f"INFO merged5 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: candidates absent in merged5, chain present ---
    for p in CANDIDATE_PATHS:
        check(p not in mmap, f"merged5 lacks {p} (gap premise)")
    check(mmap.get(r"\_SB.ADSP", {}).get("hid") == "QCOM141D",
          f"merged5 ADSP HID == QCOM141D (got {mmap.get(chr(92)+'_SB.ADSP',{}).get('hid')})")
    check(mmap.get(r"\_SB.ARPC", {}).get("hid") == "QCOM1460",
          f"merged5 ARPC HID == QCOM1460 (got {mmap.get(chr(92)+'_SB.ARPC',{}).get('hid')})")
    check(mmap.get(r"\_SB.AUDS", {}).get("hid") == "QCOM14D2",
          f"merged5 AUDS HID == QCOM14D2 (got {mmap.get(chr(92)+'_SB.AUDS',{}).get('hid')})")
    # --- fixture sister sets ---
    fx = json.loads(FIXTURE.read_text())
    surya = {x["name"]: x for x in fx.get("surya", [])}
    a52q = {x["name"]: x for x in fx.get("a52q", [])}
    check(surya.get("ARPD", {}).get("hid") == "QCOM148A" and surya.get("ARPD", {}).get("line") == 39222,
          f"fixture surya ARPD HID == QCOM148A line 39222 (got {surya.get('ARPD')})")
    check(surya.get("SPK1", {}).get("hid") == "TAS256X", "fixture surya SPK1 HID == TAS256X")
    check("SPK1" not in a52q, "fixture a52q has no SPK1 (surya-only, as audited)")
    check(surya.get("BAM5", {}).get("hid") == "QCOM140A", "fixture surya BAM5 HID == QCOM140A")
    check(surya.get("CDI", {}).get("hid") == "QCOM1432", "fixture surya CDI HID == QCOM1432")
    for n in ["SLM1", "ADCM", "AUDD", "MBHC", "QCRT"]:
        check(n in surya and surya[n]["hid"] is None,
              f"fixture surya {n} present with null HID (got {surya.get(n)})")
    # --- INF set ---
    codes, mode = inf_codes()
    print(f"INFO INF HID set mode: {mode}; relevant codes present: {sorted(codes & {'148A','1460','141D','14D2','1410','1424','1425','142C','1437','140A'})}")
    if not mode.startswith("2"):
        check({'148A', '1460', '141D'} <= codes, "INF set contains ARPD chain codes 148A/1460/141D")
    # --- clone-specific INF binding facts (skipped without clone) ---
    clone = TMP / "moorea"
    if clone.is_dir():
        def inf_text(rel):
            p = clone / rel
            check(p.exists(), f"Moorea INF exists: {rel}")
            return inf_decode(p) if p.exists() else ""
        check(r"ACPI\QCOM148A" in inf_text("Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf"),
              "INF bind: qcadsprpcd7150 ACPI\\QCOM148A (ARPD)")
        check(r"ADSP\QCOM1410" in inf_text("Drivers/Audio/Slimbus/qcslimbus7150.inf"),
              "INF bind: qcslimbus7150 ADSP\\QCOM1410 (registry PDO, SLM1 negative fact)")
        check(r"ADSP\QCOM1424" in inf_text("Drivers/Audio/ADCM/qcadcm7150.inf"),
              "INF bind: qcadcm7150 ADSP\\QCOM1424 (registry PDO, ADCM negative fact)")
        check(r"ADCM\QCOM1425" in inf_text("Drivers/Audio/Device/qcauddev7150.inf"),
              "INF bind: qcauddev7150 ADCM\\QCOM1425 (AUDD function PDO)")
        check(r"AUDD\QCOM142C" in inf_text("Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf"),
              "INF bind: qcaudminiport AUDD\\QCOM142C (endpoint PDO)")
        tas_hits = [str(p) for p in clone.rglob("*.inf") if "TAS256" in inf_decode(p)]
        check(not tas_hits, f"INF absence fact: no TAS256X bind in any Moorea INF (got {tas_hits[:3]})")
        slim_reg = inf_text("Drivers/Audio/Slimbus/qcslimbus7150.inf")
        check("0x62D84000" in slim_reg and "SLM1" in slim_reg,
              "INF fact: qcslimbus HW registry carries SLM1 BamBaseAddr 0x62D84000 (not ACPI BAM5)")
    else:
        print("INFO Moorea clone absent: clone-specific INF binding checks skipped (modes 2/3 above)")
    # --- DT presence parse ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    dtsi = dts.get("sm7150.dtsi"); a71 = dts.get("sm7150-samsung-a71.dts")
    ovl = dts.get("sm7150-sec-a71-eur-overlay-r07.dts"); sdm = dts.get("sdmmagpie.dtsi")
    check(bool(dtsi and a71 and ovl and sdm),
          "all 4 DT sources located (sm7150.dtsi, a71.dts, overlay r07, sdmmagpie.dtsi)")
    if failures and not (dtsi and a71 and ovl and sdm):
        return finish()
    dtsi_t = dtsi.read_text(errors="ignore"); a71_t = a71.read_text(errors="ignore")
    ovl_t = ovl.read_text(errors="ignore"); sdm_t = sdm.read_text(errors="ignore")
    check(dt_line(dtsi, r"remoteproc_adsp") is not None,
          f"ARPD DT: sm7150.dtsi remoteproc_adsp line {dt_line(dtsi, r'remoteproc_adsp')}")
    check(dt_line(dtsi, r'"apr_audio_svc"') is not None,
          f"ARPD DT: sm7150.dtsi apr_audio_svc line {dt_line(dtsi, chr(34) + 'apr_audio_svc' + chr(34))}")
    slim_stub = dt_block(dtsi_t, "slim@62dc0000", 300)
    check("0x62dc0000 0 0x10000" in slim_stub,
          "SLM1/BAM5 DT fact: mainline slim_aud stub reg len 0x10000 only (sister 0x2C000/0x30000 not subset)")
    sdm_blk = dt_block(sdm_t, "slim@62dc0000", 900)
    m2 = re.search(r"reg\s*=\s*<0x([0-9a-fA-F]+)\s+0x([0-9a-fA-F]+)>,\s*<0x([0-9a-fA-F]+)\s+0x([0-9a-fA-F]+)>", sdm_blk)
    check(m2 is not None and (int(m2.group(1), 16), int(m2.group(2), 16), int(m2.group(3), 16), int(m2.group(4), 16))
          == (0x62DC0000, 0x2C000, 0x62D84000, 0x2A000),
          f"SLM1/BAM5 DT fact: sdmmagpie slim_aud regs parsed (got {m2.groups() if m2 else None})")
    check("<0 163 0>" in sdm_blk and "<0 164 0>" in sdm_blk,
          "SLM1/BAM5 DT fact: sdmmagpie slim IRQs 163/164 present")
    check('status = "disabled"' in sdm_blk,
          "SLM1/BAM5 DT fact: sdmmagpie slim_aud status disabled")
    check(dt_line(a71, r"wcd937x_tx: codec@0,3") is not None,
          f"codec DT: a71.dts wcd937x_tx codec@0,3 line {dt_line(a71, r'wcd937x_tx: codec@0,3')}")
    check(dt_line(a71, r"wcd937x_rx: codec@0,4") is not None,
          f"codec DT: a71.dts wcd937x_rx codec@0,4 line {dt_line(a71, r'wcd937x_rx: codec@0,4')}")
    check("reg = <0 3>" in dt_block(a71_t, "wcd937x_tx", 400), "codec DT: wcd937x_tx reg <0 3> (SoundWire slave)")
    check("reg = <0 4>" in dt_block(a71_t, "wcd937x_rx", 400), "codec DT: wcd937x_rx reg <0 4> (SoundWire slave)")
    check(dt_line(a71, r"qcom,wcd9375-codec") is not None,
          f"codec DT: a71.dts bolero wcd9375 line {dt_line(a71, r'qcom,wcd9375-codec')}")
    tas_blk = dt_block(a71_t, "tas2562@4c", 700)
    check("reg = <0x4c>" in tas_blk and "ti,tas2562" in tas_blk,
          "SPK1 DT fact: a71.dts tas2562@4c reg <0x4c> single address")
    check(dt_line(a71, r"a71_snd: sound") is not None,
          f"codec DT: a71.dts a71_snd sound node line {dt_line(a71, r'a71_snd: sound')}")
    mq = re.search(r"ti,irq-gpio\s*=\s*<0xffffffff\s+(0x[0-9a-fA-F]+)", ovl_t)
    check(mq is not None and int(mq.group(1), 16) == 0x59,
          f"SPK1 DT fact: overlay ti,irq-gpio == 0x59 (89), sister pin 91 wrong (got {mq.group(1) if mq else None})")
    mr = re.search(r"ti,reset-gpio\s*=\s*<0xffffffff\s+(0x[0-9a-fA-F]+)", ovl_t)
    check(mr is not None and int(mr.group(1), 16) == 0x8,
          "SPK1 DT fact: overlay ti,reset-gpio == 8 (matches sister pin 8)")
    check(dt_line(ovl, r"cam_mipi_sel") is not None,
          "AUDD DT fact: overlay tlmm51 is cam_mipi_sel (surya AUDD pin 51 conflicts)")
    tav_blk = dt_block(ovl_t, "tavil_codec {", 500)
    check('status = "disabled"' in tav_blk,
          "SLM1 DT fact: overlay tavil_codec (slim slave) status disabled on A71")
    for nm, t in [("sm7150.dtsi", dtsi_t), ("a71.dts", a71_t), ("overlay", ovl_t)]:
        check(re.search(r"GIC_SPI 13[678]\b", t) is None,
              f"AUDD DT fact: no GIC_SPI 136/137/138 (surya AUDD IRQs) in {nm}")
    # --- classification table covers all candidates (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    pat = re.compile(r"\|\s*(\\_SB\.(?:ARPD|BAM5|SPK1|CDI|ADSP\.SLM1|ADSP\.ADCM\.AUDD\.MBHC|ADSP\.ADCM\.AUDD\.QCRT|ADSP\.ADCM\.AUDD|ADSP\.ADCM))\s*\|")
    for line in md.splitlines():
        m = pat.match(line)
        if m: rows[m.group(1)] = line
    check(set(rows) == set(CANDIDATE_PATHS),
          f"audit classification table covers all 9 candidates (got {sorted(rows)})")
    for p in CANDIDATE_PATHS:
        check(EXPECTED_VERDICT[p] in rows.get(p, ""),
              f"audit verdict {p} == {EXPECTED_VERDICT[p]}")
    # --- mode branch ---
    frag_names = [d["name"] for d in frag]
    print("INFO positive mode: asserting fragment devices")
    if not SEED:
        seeded = frag_text.replace('"QCOM148A"', '"QCOM9999"', 1)
        sdev = parse_devices(seeded)
        caught = any((d["hid"] == "QCOM9999") and not hid_in_inf(d["hid"], d["cid"], codes) for d in sdev)
        check(caught, "seed self-check: invented HID QCOM9999 in temp fragment detected (not in INF set)")
    check(frag_names == NAMES, f"fragment devices == [ARPD] only (got {frag_names})")
    check(len(frag_names) == len(set(frag_names)), "fragment device names unique")
    neg_present = [n for n in frag_names if n in NEGATIVE_NAMES]
    check(not neg_present, f"fragment emits no NEGATIVE devices (got {neg_present})")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged5+fragment duplicate device paths == 0 (got {dups[:5]})")
    d = fmap.get("ARPD")
    check(d is not None, "fragment has Device(ARPD)")
    if d:
        check(d["hid"] == EXPECTED_HID["ARPD"], f"ARPD fragment HID == surya QCOM148A (got {d['hid']})")
        check(d["cid"] == [], f"ARPD fragment _CID == [] (got {d['cid']})")
        check(hid_in_inf(d["hid"], d["cid"], codes),
              f"ARPD HID in INF set (hid={d['hid']} mode={mode.split()[0]})")
        check(d["dep"] == [r"\_SB.ADSP", r"\_SB.ARPC"],
              f"ARPD _DEP == sister {{ADSP,ARPC}} (got {d['dep']})")
        known = set(mmap) | {x["path"] for x in frag}
        missing = [t for t in d["dep"] if t not in known]
        check(not missing, f"ARPD _DEP targets present in merged5+fragment (missing={missing})")
        check(not d["crs"], f"ARPD has no _CRS (sister pattern; DT subset vacuous) crs={d['crs']}")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", strip_comments(frag_text)))
    check(nsub == 1, f"ARPD carries sister _SUB Alias x1 (inert: plain-HID INF, no SUBSYS line); count={nsub}")
    # --- temp merged compile: merged5 + fragment ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = MERGED5.read_text(errors="ignore").rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged5 tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-audio.dsl"
    merged_path.write_text("\n".join(text) + "\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)],
                       capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged5+fragment iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged5+fragment iasl 0 warnings (got {warns})")
    check("rror 6074" not in out and "rror 6084" not in out, "no iasl duplicate(6074)/dangling-object(6084) errors")
    shutil.rmtree(COMPILE, ignore_errors=True)
    return finish()

def finish():
    shutil.rmtree(COMPILE, ignore_errors=True)
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures}")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
