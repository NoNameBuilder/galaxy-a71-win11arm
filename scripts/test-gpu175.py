#!/usr/bin/env python3
"""GPU175: re-adjudicate proposal-only GPU0 methods (_ROM DPCC DPIN PMCL).

Hunts their referenced objects in sister DSLs (surya + a52q + every DSDT
under Silicium-ACPI): exact definition line + ACPI path for AVS0 SIDT SIDV
SOID CCST PINA. Then name/path existence of each in acpi/a71.dsl and
acpi/merged9/a71-merged9.dsl (definition vs comment-only vs absent).
Verdict per method: PROMOTABLE(merged9) iff all refs defined in merged9 and
surya/a52q bodies verbatim-equal; else STILL-PROPOSAL with missing refs.
_ROM has no _SB refs but panel mismatch (per-sister PanelName/Buffer) blocks.
No edits to a71.dsl/merged9; no compiling/device/flash/QEMU/git.
Baseline PASS rc0. --seed N: mutations on scratch copies in
tmp/phase-gpu-175/ must each FAIL validation -> rc1 (expected).
Stdlib only.
"""
import bisect, hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SIL = UEFI / "Silicium-ACPI"
DSL = ROOT / "acpi/a71.dsl"
MERGED = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA = SIL / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52Q = SIL / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
SCRATCH = ROOT / "tmp/phase-gpu-175"
PANEL_XML = UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
TARGETS = ["AVS0", "SIDT", "SIDV", "SOID", "CCST", "PINA"]
METHODS = ["_ROM", "DPCC", "DPIN", "PMCL"]
PINS = {
    "a71.dsl": (DSL, "1c1e4a889e9804da8c2a28eb7d9f27690b201158490f3cbf51d3f69f871221f4", 28624),
    "merged9": (MERGED, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b", 161533),
    "surya": (SURYA, "7334b604955cc4de4a73b29b31c5bb37d427f14bfd134e5560899e0b036b58ab", 1736519),
    "a52q": (A52Q, "2404b60c7c7511be303e2cd329bf6a9fc4181d40d19e0bed5c1e51df21103bb9", 2228478),
    "a52sxq": (SIL / "Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl",
               "9a92012112d6be7fd02e84b2e0a9156b9838aa2cb3bb46297b6043842f9cfc50", 803129),
    "miatoll": (SIL / "Platforms/Xiaomi/miatoll/Decompiled/DSDT.dsl",
                "8ae8f4bd30c605f2fae1f9d99f60c94ecd843fda5f90b8aac0a35395f36c0a53", 2231636),
    "panel_xml": (PANEL_XML, "6c1236a27de01d8d40788ffd3e2ee48a8226bf5901623a170803b66b42fcf011", 2999),
}
# Expected sister defs: (kind, line, path) per target, in file order.
EXP_SISTER = {
    "surya": [("Name", "SOID", 77, r"\_SB.SOID"), ("Name", "SIDV", 80, r"\_SB.SIDV"),
              ("Name", "SIDT", 89, r"\_SB.SIDT"), ("Device", "AVS0", 38613, r"\_SB.GPU0.AVS0"),
              ("Name", "PINA", 42635, r"\_SB.PINA"), ("Name", "CCST", 42636, r"\_SB.CCST")],
    "a52q": [("Name", "SOID", 116, r"\_SB.SOID"), ("Name", "SIDV", 119, r"\_SB.SIDV"),
             ("Name", "SIDT", 126, r"\_SB.SIDT"), ("Device", "AVS0", 49652, r"\_SB.GPU0.AVS0"),
             ("Name", "PINA", 53555, r"\_SB.PINA"), ("Name", "CCST", 53556, r"\_SB.CCST")],
    "a52sxq": [("Name", "SOID", 206, r"\_SB.SOID"), ("Name", "SIDV", 209, r"\_SB.SIDV"),
               ("Name", "SIDT", 218, r"\_SB.SIDT"), ("Device", "AVS0", 15025, r"\_SB.GPU0.AVS0"),
               ("Name", "CCST", 18821, r"\_SB.CCST")],
    "miatoll": [("Name", "SOID", 78, r"\_SB.SOID"), ("Name", "SIDV", 81, r"\_SB.SIDV"),
                ("Name", "SIDT", 88, r"\_SB.SIDT"), ("Device", "AVS0", 49277, r"\_SB.GPU0.AVS0"),
                ("Name", "PINA", 53114, r"\_SB.PINA"), ("Name", "CCST", 53115, r"\_SB.CCST")],
}
EXP_BODY = {  # surya (len, sha-prefix pin checked full below for DPCC/DPIN)
    "DPCC": (94, "cd186e429d52530c43037a60e64c16f44844edd962fe577a3977f937ddb36e82", [r"\_SB.CCST"]),
    "DPIN": (94, "5d092bbce4edcc3cac8b87b3c5f06f5f65f846c9fda45d07f88c10ca10477741", [r"\_SB.PINA"]),
    "PMCL": (203349, "f6eee657c655a204eaa23db33b61567946a417df02a697cca513f481280bcefd",
             [r"\_SB.SIDT", r"\_SB.SIDV", r"\_SB.SOID"]),
    "_ROM": (125911, "9bb02b201eadf271acea081d12fa672a0f2005998eb613fec78d10fe0941ebaf", []),
}
EXP_A52Q_BODY_LEN = {"DPCC": 94, "DPIN": 94, "PMCL": 203349, "_ROM": 75340}
EXP_GALAXY_WORD = {  # (rawWord, codeWord) for targets+methods, per file
    "a71.dsl": {n: (0, 0) for n in TARGETS + METHODS},
    "merged9": {"AVS0": (4, 0), "SIDT": (0, 0), "SIDV": (0, 0), "SOID": (9, 0),
                "CCST": (4, 4), "PINA": (0, 0),
                "_ROM": (0, 0), "DPCC": (0, 0), "DPIN": (0, 0), "PMCL": (0, 0)},
}
EXP_VERDICT = {
    "_ROM": "STILL-PROPOSAL(panel-mismatch)",
    "DPCC": "PROMOTABLE(merged9)",
    "DPIN": "STILL-PROPOSAL(PINA-missing)",
    "PMCL": "STILL-PROPOSAL(SIDx-missing+SOIDconst)",
}


def blank(m):
    return "".join("\n" if c == "\n" else " " for c in m.group())


def clean(s):
    s = re.sub(r'"(?:\\.|[^"\\])*"', blank, s)
    s = re.sub(r"/\*.*?\*/", blank, s, flags=re.S)
    s = re.sub(r"//[^\n]*", blank, s)
    return s


def census_defs(text):
    """(defs, externals): (kind,name,line,path) for TARGETS, scope-tracked."""
    c = clean(text)
    starts = [0] + [m.end() for m in re.finditer("\n", c)]
    frames, saves, pending, pending_scope = [], [], None, False
    defs, ext = [], []
    pat = re.compile(r'\b(Device|Scope|Method|ThermalZone|PowerResource|Processor)\s*\(([^)]*)\)(?=\s*\{)'
                     r'|\b(Name|Device|Method|External)\s*\(\s*([A-Za-z0-9_]+)|[{}]')
    for m in pat.finditer(c):
        tok = m.group(0)
        if tok == "{":
            if pending_scope:
                saves.append((1, [list(f) for f in frames])); frames = [pending]
            else:
                frames.append(pending if pending else [])
            pending, pending_scope = None, False
            continue
        if tok == "}":
            if saves and len(frames) == saves[-1][0]:
                frames = saves.pop()[1]
            elif frames:
                frames.pop()
            continue
        if m.group(1):
            kw, arg = m.group(1), m.group(2).strip()
            seg = arg.split(",")[0].strip().lstrip("\\")
            if kw in ("Device", "Method") and seg in TARGETS:
                flat = [s for f in frames for s in f]
                defs.append((kw, seg, bisect.bisect_right(starts, m.start()),
                             "\\" + ".".join(flat + [seg])))
            if kw == "Scope":
                pending, pending_scope = [x for x in seg.split(".") if x], True
            else:
                pending, pending_scope = ([seg] if seg else []), False
            continue
        kw, nm = m.group(3), m.group(4)
        if nm in TARGETS:
            flat = [s for f in frames for s in f]
            rec = (kw, nm, bisect.bisect_right(starts, m.start()), "\\" + ".".join(flat + [nm]))
            (ext if kw == "External" else defs).append(rec)
    return defs, ext


def word_counts(text):
    c = clean(text)
    out = {}
    for n in TARGETS + METHODS:
        pat = r'\b' + re.escape(n) + r'\b'
        out[n] = (len(re.findall(pat, text)), len(re.findall(pat, c)))
    return out


def extract_body(src, name, start=0):
    j = src.find(f"Method ({name},", start)
    if j < 0:
        return ""
    b = clean(src)
    k = b.find("{", j)
    d = 0
    for x in range(k, len(b)):
        d += b[x] == "{"
        d -= b[x] == "}"
        if d == 0:
            return src[j:x + 1]
    return ""


def rom_panel_names(body):
    byts = []
    for line in body.splitlines():
        if re.search(r'/\*\s*[0-9A-Fa-f]{4}\s*\*/', line):
            byts += [int(x, 16) for x in re.findall(r'0x([0-9A-Fa-f]{2})\b', line.split("//")[0])]
    txt = bytes(byts).decode(errors="ignore")
    return re.findall(r'<PanelName>([^<]+)</PanelName>', txt), txt


def sister_ctx():
    v, files = [], []
    texts = {}
    for rel in [p for p in (list(SIL.rglob("DSDT.dsl")) + list(SIL.rglob("DSDT.asl")))]:
        files.append(rel)
    files.sort(key=lambda p: str(p.relative_to(SIL)))
    census = {}
    for p in files:
        rel = str(p.relative_to(SIL))
        text = p.read_text(errors="ignore")
        texts[rel] = text
        defs, ext = census_defs(text)
        census[rel] = {"defs": defs, "ext": ext, "size": p.stat().st_size,
                       "lines": text.splitlines()}
        for kind, nm, ln, path in defs:
            want = r"\_SB.GPU0.AVS0" if nm == "AVS0" else "\\_SB." + nm
            if path != want:
                v.append(f"sister {rel} {nm}@{ln} path {path}!={want}")
    if len(files) != 40:
        v.append(f"sister DSDT count {len(files)}!=40")
    keyrel = {"surya": "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
              "a52q": "Platforms/Samsung/a52q/Decompiled/DSDT.dsl",
              "a52sxq": "Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl",
              "miatoll": "Platforms/Xiaomi/miatoll/Decompiled/DSDT.dsl"}
    for key, exp in EXP_SISTER.items():
        got = census[keyrel[key]]["defs"]
        if got != exp:
            v.append(f"sister {key} defs {got}!={exp}")
    for label, (path, sha, size) in PINS.items():
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != sha or len(data) != size:
            v.append(f"pin {label} sha/size mismatch {len(data)}")
    # GPU0 method bodies (surya / a52q / a52sxq)
    bodies = {}
    for key in ("surya", "a52q", "a52sxq"):
        text = census[keyrel[key]]["lines"]
        src = "\n".join(text)
        gi = src.find("Device (GPU0)")
        bodies[key] = {m: extract_body(src, m, gi) for m in METHODS}
    for m in METHODS:
        sb, ab = bodies["surya"][m], bodies["a52q"][m]
        ln, sha, refs = EXP_BODY[m]
        if len(sb) != ln or hashlib.sha256(sb.encode()).hexdigest() != sha:
            v.append(f"surya {m} len/sha mismatch {len(sb)}")
        if len(ab) != EXP_BODY.get(m, (EXP_A52Q_BODY_LEN[m],))[0] and len(ab) != EXP_A52Q_BODY_LEN[m]:
            v.append(f"a52q {m} len {len(ab)}")
        got_refs = sorted(set(re.findall(r"\\_SB\.[A-Za-z0-9_]+", sb)))
        if got_refs != refs:
            v.append(f"surya {m} refs {got_refs}!={refs}")
        if re.search(r'\bAVS0\b', sb):
            v.append(f"surya {m} unexpectedly refs AVS0")
    if bodies["surya"]["DPCC"] != bodies["a52q"]["DPCC"]:
        v.append("DPCC surya!=a52q body")
    if bodies["surya"]["DPIN"] != bodies["a52q"]["DPIN"]:
        v.append("DPIN surya!=a52q body")
    if bodies["surya"]["PMCL"].replace("0x01A9", "0x0197") != bodies["a52q"]["PMCL"]:
        v.append("PMCL surya/a52q differ beyond SOID const 0x01A9/0x0197")
    # _ROM panel mismatch: per-sister PanelName + Buffer sizes all differ
    rp = {}
    for key in ("surya", "a52q", "a52sxq"):
        names, _ = rom_panel_names(bodies[key]["_ROM"])
        mm = re.search(r'Buffer \((0x[0-9A-Fa-f]+)\)', bodies[key]["_ROM"])
        rp[key] = (names[:1], mm.group(1) if mm else None, len(bodies[key]["_ROM"]))
    if rp["surya"][0] != ["NT36672C Tianma"] or rp["a52q"][0] != ["AMS646YD04"] \
            or rp["a52sxq"][0] != ["AMS646YD01"]:
        v.append(f"_ROM panel names {rp}")
    if len({rp[k][2] for k in rp}) != 3:
        v.append(f"_ROM lens not all-distinct {rp}")
    panel = PANEL_XML.read_text(errors="ignore")
    if "S6E3FA9" not in panel or "AMB667UM06" not in panel or "NT36672C" in panel:
        v.append("a71 panel XML identity mismatch")
    return {"violations": v, "census": census, "files": files, "bodies": bodies,
            "rom_panels": rp, "keyrel": keyrel}


def validate(a71, merged, ctx):
    v = list(ctx["violations"])
    info = {}
    for label, data in (("a71.dsl", a71), ("merged9", merged)):
        _, sha, size = PINS[label]
        if hashlib.sha256(data).hexdigest() != sha:
            v.append(f"{label} sha mismatch")
        if len(data) != size:
            v.append(f"{label} size {len(data)}!={size}")
        text = data.decode(errors="ignore")
        defs, ext = census_defs(text)
        wc = word_counts(text)
        info[label] = {"defs": defs, "ext": ext, "words": wc, "text": text}
        if wc != EXP_GALAXY_WORD[label]:
            v.append(f"{label} word/code counts {wc}!={EXP_GALAXY_WORD[label]}")
        for m in METHODS:
            if text.count(f"Method ({m},") != 0:
                v.append(f"{label} Method ({m}, x{text.count(f'Method ({m},')}!=0")
    if info["a71.dsl"]["defs"] != []:
        v.append(f"a71.dsl defs {info['a71.dsl']['defs']}!=[]")
    exp_merged = [("Name", "CCST", 493, r"\_SB.CCST")]
    if info["merged9"]["defs"] != exp_merged:
        v.append(f"merged9 defs {info['merged9']['defs']}!={exp_merged}")
    mlines = info["merged9"]["text"].splitlines()
    if len(mlines) < 493 or mlines[492].strip() != "Name (CCST, Buffer (One) { 0x02 })":
        v.append("merged9 L493 CCST line mismatch")
    # verdicts computed from refs + galaxy def paths + body equality/panel flags
    defpaths = {lab: {d[3] for d in info[lab]["defs"]} for lab in info}
    verdicts, missing = {}, {}
    sb = ctx["bodies"]["surya"]
    for m in METHODS:
        refs = sorted(set(re.findall(r"\\_SB\.[A-Za-z0-9_]+", sb[m])))
        missing[m] = {"a71.dsl": [r for r in refs if r not in defpaths["a71.dsl"]],
                      "merged9": [r for r in refs if r not in defpaths["merged9"]]}
    if ctx["rom_panels"]["surya"] != ctx["rom_panels"]["a52q"]:
        verdicts["_ROM"] = "STILL-PROPOSAL(panel-mismatch)"
    if not missing["DPCC"]["merged9"] and sb["DPCC"] == ctx["bodies"]["a52q"]["DPCC"]:
        verdicts["DPCC"] = "PROMOTABLE(merged9)"
    else:
        verdicts["DPCC"] = "STILL-PROPOSAL(CCST-missing)"
    verdicts["DPIN"] = ("PROMOTABLE(merged9)" if not missing["DPIN"]["merged9"]
                        else "STILL-PROPOSAL(PINA-missing)")
    pmcl_ok = not missing["PMCL"]["merged9"] and \
        sb["PMCL"].replace("0x01A9", "0x0197") == ctx["bodies"]["a52q"]["PMCL"]
    verdicts["PMCL"] = ("PROMOTABLE(merged9)" if pmcl_ok
                        else "STILL-PROPOSAL(SIDx-missing+SOIDconst)")
    if verdicts != EXP_VERDICT:
        v.append(f"verdicts {verdicts}!={EXP_VERDICT}")
    info["verdicts"], info["missing"] = verdicts, missing
    # AVS0 is referenced by none of the four bodies (checked vs ctx): if a
    # galaxy copy claimed AVS0 as blocker its def-absence is recorded, not used.
    info["avs0_in_bodies"] = {m: bool(re.search(r'\bAVS0\b', sb[m])) for m in METHODS}
    return v, info


MUTS = [  # (file, old, new) same-length
    ("merged9", b"Name (CCST, Buffer (One) { 0x02 })", b"Name (CCST, Buffer (One) { 0x03 })"),
    ("merged9", b"Name (CCST,", b"Name (CCSX,"),
    ("a71.dsl", b"Method (DITH,", b"Method (DPCC,"),
    ("merged9", b"Name (PSUB,", b"Name (SIDT,"),
    ("a71.dsl", b"Name (PSUB,", b"Name (SOID,"),
    ("merged9", b"Name (HPDS, Zero)", b"Name (PINA, Zero)"),
    ("a71.dsl", b"Method (BLCP,", b"Method (PMCL,"),
    ("merged9", b"Name (HDFL, Zero)", b"Name (SIDV, Zero)"),
]


def apply_mut(a71, merged, idx):
    lab, old, new = MUTS[idx]
    buf = bytearray(a71 if lab == "a71.dsl" else merged)
    j = buf.find(old)
    assert j >= 0 and len(old) == len(new), (idx, old)
    buf[j:j + len(old)] = new
    na, nm = (bytes(buf), merged) if lab == "a71.dsl" else (a71, bytes(buf))
    return lab, j, old, new, na, nm


def main():
    seed_arg = None
    if "--seed" in sys.argv:
        i = sys.argv.index("--seed")
        seed_arg = int(sys.argv[i + 1]) if i + 1 < len(sys.argv) else 175
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        ctx = sister_ctx()
        a71 = DSL.read_bytes()
        merged = MERGED.read_bytes()
        if seed_arg is not None:
            rng = random.Random(seed_arg)
            (SCRATCH / "baseline-a71.dsl").write_bytes(a71)
            (SCRATCH / "baseline-merged9.dsl").write_bytes(merged)
            t0 = time.monotonic()
            v0, _ = validate((SCRATCH / "baseline-a71.dsl").read_bytes(),
                             (SCRATCH / "baseline-merged9.dsl").read_bytes(), ctx)
            dt0 = time.monotonic() - t0
            print(f"FUZZCASE 00 baseline-scratch viol={len(v0)} dt={dt0:.3f}s "
                  f"{'OK' if not v0 else 'VIOLATION ' + ';'.join(v0[:3])}")
            detected = 0
            for i in range(1, 9):
                idx = rng.randrange(8)
                lab, pos, old, new, na, nm = apply_mut(a71, merged, idx)
                pa = SCRATCH / f"mut{i:02d}-a71.dsl"
                pm = SCRATCH / f"mut{i:02d}-merged9.dsl"
                pa.write_bytes(na)
                pm.write_bytes(nm)
                t0 = time.monotonic()
                viol, _ = validate(pa.read_bytes(), pm.read_bytes(), ctx)
                dt = time.monotonic() - t0
                hit = bool(viol) and dt <= 2.0
                detected += 1 if hit else 0
                print(f"FUZZCASE {i:02d} seed={seed_arg} mut{idx} {lab} @{pos} "
                      f"{old!r}->{new!r} viol={len(viol)} dt={dt:.3f}s "
                      f"{'DETECTED' if hit else 'MISSED/SLOW'} {';'.join(viol[:3])}")
            print(f"SEED-ONLY RESULT: seed={seed_arg} detected={detected}/8 baselineViol={len(v0)}")
            if not v0 and detected == 8:
                print("SEED FAIL (expected, all mutations detected)")
                return 1
            print("SEED PASS (UNEXPECTED: baseline bad or mutation missed)")
            return 0
        v, info = validate(a71, merged, ctx)
        for label in ("a71.dsl", "merged9", "surya", "a52q", "a52sxq", "miatoll", "panel_xml"):
            path, sha, size = PINS[label]
            print(f"PIN {label} path={path} size={size} sha={sha}")
        print(f"SISTER-COUNT {len(ctx['files'])} (all DSDT.dsl/.asl under Silicium-ACPI)")
        for p in ctx["files"]:
            rel = str(p.relative_to(SIL))
            c = ctx["census"][rel]
            ds = ";".join(f"{nm}@{ln}:{path}({k})" for k, nm, ln, path in c["defs"]) or "-"
            es = ";".join(f"{nm}@{ln}:{path}" for k, nm, ln, path in c["ext"]) or "-"
            miss = ",".join(n for n in TARGETS if n not in {d[1] for d in c["defs"]}) or "-"
            print(f"SISTER {rel} size={c['size']} defs={ds} ext={es} missing={miss}")
        for key in ("surya", "a52q", "a52sxq", "miatoll"):
            rel = ctx["keyrel"][key]
            lines = ctx["census"][rel]["lines"]
            for kind, nm, ln, path in EXP_SISTER[key]:
                print(f"DEFINE {key} L{ln} {path} {kind}: {lines[ln-1].strip()}")
        for lab in ("a71.dsl", "merged9"):
            inf = info[lab]
            ds = ";".join(f"{nm}@{ln}:{path}({k})" for k, nm, ln, path in inf["defs"]) or "-"
            print(f'GALAXY {lab} defs={ds} ext={inf["ext"] or "-"}')
            print(f"GALAXY {lab} words(raw,code)={inf['words']}")
        print(f'GALAXY merged9 L493: {info["merged9"]["text"].splitlines()[492].strip()}')
        sb, ab = ctx["bodies"]["surya"], ctx["bodies"]["a52q"]
        for m in METHODS:
            refs = sorted(set(re.findall(r"\\_SB\.[A-Za-z0-9_]+", sb[m])))
            print(f"BODY {m} suryaLen={len(sb[m])} sha={hashlib.sha256(sb[m].encode()).hexdigest()} "
                  f"a52qLen={len(ab[m])} sha={hashlib.sha256(ab[m].encode()).hexdigest()} "
                  f"suryaEqA52q={sb[m] == ab[m]} refs={refs} AVS0inBody={info['avs0_in_bodies'][m]}")
        print(f"ROM-PANELS {ctx['rom_panels']}")
        print(f"PMCL-SOIDCONST surya=0x01A9 a52q=0x0197 normEq={sb['PMCL'].replace('0x01A9', '0x0197') == ab['PMCL']}")
        for m in ("DPCC", "DPIN"):
            print(f"QUOTE {m} verbatim-surya/a52q:\n{sb[m]}")
        pm_tail = [l for l in sb["PMCL"].splitlines() if "SIDT" in l or "SIDV" in l or "SOID ==" in l]
        print(f"QUOTE PMCL-ref-lines surya: {pm_tail}")
        print(f"QUOTE _ROM-head surya: {sb['_ROM'].splitlines()[:3]}")
        for m in METHODS:
            print(f"VERDICT {m}={info['verdicts'][m]} missingA71={info['missing'][m]['a71.dsl']} "
                  f"missingMerged9={info['missing'][m]['merged9']}")
        print("VERDICT-NOTE DPCC=true only for merged9 (CCST defined there L493); a71.dsl alone "
              "CCST x0, needs CCST transplant first. AVS0 referenced by none of the four bodies.")
        if v:
            for x in v:
                print("FAIL " + x)
            print(f"HARNESS_FAIL ({len(v)} failures)")
            return 1
        print("PASS BASELINE exact: sister40 census, galaxy defs CCST-only-in-merged9, "
              "verdicts _ROM/DPIN/PMCL STILL-PROPOSAL + DPCC PROMOTABLE(merged9)")
        print("HARNESS_PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
