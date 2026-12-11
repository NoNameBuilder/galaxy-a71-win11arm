#!/usr/bin/env python3
"""Phase-VFE0 harness (stdlib only): VFE0 aggregate-window union proof.

Hypothesis under test: surya sister VFE0 _CRS windows are an aggregate
register space = union of stock DT camera per-IP regs (+ gaps), so every
sister window should be subset of union(DT camss-child regs + pil_camera_mem).
Verdict encoded from the live trace (see acpi/VFE0-AUDIT.md): NEGATIVE --
only 3/11 windows union-covered, 8/11 cross gaps claimed by no DT reg;
extra-vfe0.dsl therefore emits no VFE0 device (comment-only fragment).

Modes:
  default   union gates on surya/a52q sister windows, per-window gap table
            vs embedded expectation, fragment zero-scope asserts, _DEP
            targets of CAMP/JPGE present in merged4+all fragments, seed
            detector self-check (+0x10000 on the union-exact 0xACC4000
            window exits the union at 0xACC9000 -> detected), temp
            snapshot compile merged4+extra-camp+extra-vfe+extra-vfe0
            (iasl 0 errors/0 warnings/0 dup, log logs/phase-vfe0-iasl.log).
  --seed    temp fragment with ONE seeded VFE0 window: surya 0xACC4000
            window size 0x5000+0x10000 (crosses the union boundary at
            0xACC9000). The fragment-window subset-of-union assert must
            FAIL (exit 1). Choice stated: 0xACC4000/0x5000 is union-covered
            exactly up to contiguity end 0xACC9000, so +0x10000 definitely
            exits the union; no base-shift fallback needed.

DT ground-truth modes (stated in output):
  1 tmp-clone   parse tmp/phase-vfe0/stock-kernel/.../sdmmagpie-camera.dtsi
                (all reg= windows) + sdmmagpie.dtsi pil_camera_mem live,
                plus all-sdmmagpie.dtsi-regs gap check.
  2 fixture     FIXTURE_REGS/FIXTURE_SPIS below (same stock values; used
                post-cleanup when the clone is gone; mode printed).

Sister ground truth: live parse of tmp/phase-vfe0/Silicium-ACPI surya+a52q
DSDTs when present, else embedded constants (mode stated).

Scratch only under tmp/phase-vfe0/harness-temp/ (removed at end; the lane
clones under tmp/phase-vfe0/ are removed by the lane, fixture mode then
applies). Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-vfe0-acpi.py [--seed]
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED4 = ROOT / "acpi/merged4/a71-merged4.dsl"
CAMPFRAG = ROOT / "acpi/extra-camp.dsl"
VFEFRAG = ROOT / "acpi/extra-vfe.dsl"
VFE0FRAG = ROOT / "acpi/extra-vfe0.dsl"
AUDIT = ROOT / "acpi/VFE0-AUDIT.md"
TMP = ROOT / "tmp/phase-vfe0"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-vfe0-iasl.log"
SEED = "--seed" in sys.argv

# surya (SM7150) sister VFE0, Silicium-ACPI@d95abf4 surya:41866-41966.
SURYA_HID, SURYA_UID = "QCOM1428", "0x16"
SURYA_DEP = ["\\_SB.MMU0", "\\_SB.PEP0", "\\_SB.CAMP"]
SURYA_CRS = [(0x0AC00000, 0x20000), (0x0AC48000, 0x1000),
             (0x0AC5A000, 0x4000), (0x0AC6B000, 0x1000),
             (0x0AC6F000, 0x8000), (0x0AC87000, 0xA000),
             (0x0AC91000, 0xA000), (0x0ACAF000, 0x6200),
             (0x0ACB6000, 0x6200), (0x0ACC4000, 0x5000),
             (0x8AB00000, 0x500000)]
SURYA_MODES = ["ReadWrite", "ReadWrite", "ReadWrite", "ReadWrite",
               "ReadOnly", "ReadOnly", "ReadOnly", "ReadWrite",
               "ReadWrite", "ReadWrite", "ReadWrite"]
SURYA_INTS = [0x1EB, 0x1EF, 0x1F1, 0x1F3, 0x1D2,
              0x1EE, 0x1FC, 0x1F0, 0x1F2, 0x1D6]
# a52q (SM7125) sister VFE0, a52q:52686-52772: different window set.
A52Q_HID, A52Q_UID = "QCOM0828", "0x16"
A52Q_DEP = ["\\_SB.MMU0", "\\_SB.PEP0", "\\_SB.CAMP"]
A52Q_CRS = [(0x0AC00000, 0x20000), (0x0AC48000, 0x1000),
            (0x0AC6B000, 0x1000), (0x0AC6F000, 0x8000),
            (0x0AC87000, 0xA000), (0x0ACAF000, 0x5000),
            (0x0ACB6000, 0x5000), (0x0ACC4000, 0x5000),
            (0x97A00000, 0x500000)]
A52Q_INTS = [0x1F5, 0x1EF, 0x1F1, 0x1F3, 0x1F8,
             0x1FC, 0x1F0, 0x1F2, 0x1F9]
# Embedded union expectation for surya (0-based window idx -> gaps vs
# camera-union+pil). Covered windows {1,9,10}; single-node-contained {1,10};
# {9} covered only because cam_csid_lite0 ACC8000/1000 abuts vfe_lite0.
EXPECTED_GAPS = {
    0: [(0x0AC06000, 0xA000), (0x0AC1B000, 0x5000)],
    2: [(0x0AC5B400, 0x2C00)],
    3: [(0x0AC6BA00, 0x600)],
    4: [(0x0AC72000, 0x5000)],
    5: [(0x0AC8A000, 0x7000)],
    6: [(0x0AC94000, 0x7000)],
    7: [(0x0ACB4200, 0x1000)],
    8: [(0x0ACBB200, 0x1000)],
}
EXPECTED_COVERED = {1, 9, 10}
EXPECTED_SINGLE = {1, 10}
EXPECTED_POW2 = [True, True, True, True, True, False, False, False, False, False, False]
EXPECTED_A52Q_COVERED = {1, 5, 6, 7}  # vs A71 stock union; DRAM SM7125 differs
# Seed: surya W9 (union-exact to ACC9000) grown by +0x10000 exits the union.
SEED_WIN = (0x0ACC4000, 0x5000 + 0x10000)
# Fixture mode 2: unique reg windows of stock sdmmagpie-camera.dtsi
# (28 reg entries, AC42000 x3 deduped -> 26) + pil_camera_mem.
FIXTURE_REGS = [(0x0AC00000, 0x6000), (0x0AC10000, 0x8000), (0x0AC18000, 0x3000),
                (0x0AC40000, 0x1000), (0x0AC42000, 0x6000), (0x0AC48000, 0x1000),
                (0x0AC4A000, 0x1000), (0x0AC4B000, 0x1000), (0x0AC4E000, 0x4000),
                (0x0AC52000, 0x4000), (0x0AC5A000, 0x1000), (0x0AC5B000, 0x400),
                (0x0AC6B000, 0xA00), (0x0AC6F000, 0x3000), (0x0AC87000, 0x3000),
                (0x0AC91000, 0x3000), (0x0ACAF000, 0x5200), (0x0ACB3000, 0x1000),
                (0x0ACB6000, 0x5200), (0x0ACBA000, 0x1000), (0x0ACC4000, 0x4000),
                (0x0ACC8000, 0x1000), (0x0ACE0000, 0x2000), (0x0ACE2000, 0x2000),
                (0x0ACE4000, 0x2000), (0x0ACE6000, 0x2000), (0x8AB00000, 0x500000)]
FIXTURE_SPIS = {434, 438, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468,
                474, 475, 476, 477, 478, 479, 607}
STOCK_CAM = TMP / "stock-kernel/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi"
STOCK_DTSI = TMP / "stock-kernel/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"
SURYA_DSDT = TMP / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52Q_DSDT = TMP / "Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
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
    """Scope-aware Device parse (same pattern as test-camp-acpi.py)."""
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
                crs = re.findall(r'Memory32Fixed\s*\(\s*(\w+)\s*,\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)', body)
                ints = re.findall(r'Interrupt\s*\([^)]*\)\s*\{\s*(0x[0-9A-Fa-f]+)', body, re.S)
                sta = re.search(r'Method\s*\(\s*_STA.*?Return\s*\(\s*([^)]*)\)', body, re.S)
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "uid": uid, "line": ln, "dep": dep,
                                "sta": sta.group(1).strip() if sta else None,
                                "ints": [int(x, 16) for x in ints],
                                "crs_modes": crs,
                                "crs": [(int(b, 16), int(l, 16)) for _, b, l in crs]})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def dt_regs(path):
    txt = path.read_text(errors="ignore")
    out = []
    for m in re.finditer(r'\breg\s*=\s*((?:<[^>]*>(?:\s*,?\s*)?)+);', txt, re.S):
        for g in re.findall(r'<([^>]*)>', m.group(1)):
            toks = [int(t, 0) for t in g.split() if re.fullmatch(r'(0x[0-9a-fA-F]+|\d+)', t)]
            if len(toks) == 2:
                out.append((toks[0], toks[1]))
            elif len(toks) == 4:
                out.append(((toks[0] << 32) | toks[1], (toks[2] << 32) | toks[3]))
    return out

def dt_spis(path):
    txt = path.read_text(errors="ignore")
    return {int(x) for x in re.findall(r'\binterrupts\s*=\s*<\s*0\s+(\d+)\s+0\s*>', txt)}

def dt_line(path, pat):
    if not path: return None
    for i, l in enumerate(path.read_text(errors="ignore").splitlines(), 1):
        if re.search(pat, l): return i
    return None

def dt_ground_truth():
    if STOCK_CAM.exists() and STOCK_DTSI.exists():
        cam = dt_regs(STOCK_CAM)
        pil = [r for r in dt_regs(STOCK_DTSI) if r == (0x8AB00000, 0x500000)]
        soc_all = dt_regs(STOCK_DTSI)
        regs = sorted(set(cam) | set(pil))
        mode = (f"1 tmp-clone ({STOCK_CAM}, {len(cam)} camera reg entries -> "
                f"{len(regs)} unique incl pil_camera_mem; {len(soc_all)} sdmmagpie.dtsi regs for gap check)")
        return regs, dt_spis(STOCK_CAM), mode, soc_all
    return sorted(FIXTURE_REGS), set(FIXTURE_SPIS), \
        "2 fixture constants (embedded stock camera regs+pil+SPIs; tmp clone absent)", None

def merge(regs):
    iv = sorted((b, b + l) for b, l in regs)
    out = []
    for s, e in iv:
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out

def gaps_of(win, merged):
    b, l = win; e = b + l; gs = []; cur = b
    for s, ee in merged:
        if ee <= cur: continue
        if s > cur: gs.append((cur, min(s, e) - cur))
        cur = max(cur, ee)
        if cur >= e: break
    if cur < e: gs.append((cur, e - cur))
    return [(s, ln) for s, ln in gs if ln > 0]

def single_contained(win, regs):
    b, l = win
    return any(db <= b and b + l <= db + dl for db, dl in regs)

def is_pow2(x):
    return x > 0 and (x & (x - 1)) == 0

def insert_fragments(base_text, frag_texts):
    lines = base_text.rstrip().splitlines()
    assert lines[-1].strip() == "}" and lines[-2].strip() == "}", \
        "merged4 tail shape changed; update harness insert point"
    ins = []
    for t in frag_texts:
        ins += t.rstrip().splitlines()
    lines[-2:-2] = ins
    return "\n".join(lines) + "\n"

def seed_fragment_text():
    b, l = SEED_WIN
    return (f"Scope (\\_SB)\n{{\n    Device (VFE0)\n    {{\n"
            f"        Name (_DEP, Package (0x03) {{ \\_SB.MMU0, \\_SB.PEP0, \\_SB.CAMP }})\n"
            f"        Name (_HID, \"QCOM1428\")\n        Name (_UID, 0x16)\n"
            f"        Method (_CRS, 0, NotSerialized)\n        {{\n"
            f"            Name (RBUF, ResourceTemplate ()\n            {{\n"
            f"                Memory32Fixed (ReadWrite, 0x{b:08X}, 0x{l:08X},)\n"
            f"            }})\n            Return (RBUF)\n        }}\n    }}\n}}\n")

def main():
    for p, lbl in [(MERGED4, "merged4"), (CAMPFRAG, "extra-camp fragment"),
                   (VFEFRAG, "extra-vfe fragment"), (VFE0FRAG, "extra-vfe0 fragment"),
                   (AUDIT, "VFE0 audit")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text = VFE0FRAG.read_text(errors="ignore")
    camp_text = CAMPFRAG.read_text(errors="ignore")
    vfe_text = VFEFRAG.read_text(errors="ignore")
    merged = parse_devices(MERGED4.read_text(errors="ignore"))
    mmap = {d["path"]: d for d in merged}
    print(f"INFO merged4 devices={len(merged)} mode={'seed' if SEED else 'normal'}")

    # --- premise: merged4 camera state + _DEP anchors ---
    for n in ["CAMP", "JPGE", "VFE0", "MPCS", "CAMS", "CAMF"]:
        check(f"\\_SB.{n}" not in mmap, f"merged4 lacks \\_SB.{n} (gap premise; CAMP/JPGE land via fragments)")
    for n in ["PEP0", "PMIC", "MMU0"]:
        check(f"\\_SB.{n}" in mmap, f"merged4 has \\_SB.{n} (_DEP anchor present)")

    # --- DT ground truth ---
    regs, spis, dt_mode, soc_all = dt_ground_truth()
    acpi_irqs = {s + 32 for s in spis}
    merged_union = merge(regs)
    print(f"INFO DT ground truth mode: {dt_mode}")
    if STOCK_CAM.exists():
        check(regs == sorted(FIXTURE_REGS),
              "clone-mode DT union == fixture constants (camss-child regs + pil, deduped merge)")
        check(dt_line(STOCK_CAM, r"camss@|cam-ss@") is None,
              "stock DT: no camss@/cam-ss@ aggregate node (per-IP nodes; union is over those)")
        check(dt_line(STOCK_CAM, r"cam_vfe0:") is not None and dt_line(STOCK_CAM, r"cam_csid_lite0:") is not None,
              f"DT cam_vfe0 line {dt_line(STOCK_CAM, r'cam_vfe0:')}, cam_csid_lite0 line {dt_line(STOCK_CAM, r'cam_csid_lite0:')} (W9 union neighbours)")
        check(dt_line(STOCK_DTSI, r"pil_camera_mem:.*camera_region@8ab00000") is not None,
              f"stock pil_camera_mem camera_region@8ab00000 line {dt_line(STOCK_DTSI, r'pil_camera_mem:')}")
    else:
        print("INFO DT mode 2: node-line/soc-wide asserts skipped (fixture constants carry regs/SPIs)")

    # --- sister ground truth (live or embedded) ---
    surya_crs, surya_ints, surya_modes = SURYA_CRS, SURYA_INTS, SURYA_MODES
    a52q_crs, a52q_ints = A52Q_CRS, A52Q_INTS
    if SURYA_DSDT.exists() and A52Q_DSDT.exists():
        sd = {d["name"]: d for d in parse_devices(SURYA_DSDT.read_text(errors="ignore"))}
        ad = {d["name"]: d for d in parse_devices(A52Q_DSDT.read_text(errors="ignore"))}
        sv, av = sd.get("VFE0"), ad.get("VFE0")
        check(sv is not None and sv["hid"] == SURYA_HID and sv["uid"] == SURYA_UID and sv["dep"] == SURYA_DEP,
              f"sister live surya VFE0 HID/UID/_DEP ok (got hid={sv['hid'] if sv else None} uid={sv['uid'] if sv else None} dep={sv['dep'] if sv else None})")
        check(sv is not None and sv["crs"] == SURYA_CRS and sv["ints"] == SURYA_INTS
              and [m for m, _, _ in sv["crs_modes"]] == SURYA_MODES,
              "sister live surya VFE0 windows/modes/IRQs == embedded constants (11 windows)")
        check(sv is not None and sv["sta"] is None, "sister live surya VFE0: no _STA (default present)")
        check(av is not None and av["hid"] == A52Q_HID and av["uid"] == A52Q_UID and av["dep"] == A52Q_DEP,
              f"sister live a52q VFE0 HID/UID/_DEP ok (got hid={av['hid'] if av else None})")
        check(av is not None and av["crs"] == A52Q_CRS and av["ints"] == A52Q_INTS and av["sta"] is None,
              "sister live a52q VFE0 windows/IRQs == embedded constants (9 windows, no _STA)")
        print("INFO sister mode: 1 tmp-clone live parse (Silicium-ACPI@d95abf4 surya+a52q)")
    else:
        print("INFO sister mode: 2 embedded surya/a52q constants (tmp clone absent)")

    # --- union gates: surya ---
    covered = {i for i, w in enumerate(surya_crs) if not gaps_of(w, merged_union)}
    single = {i for i, w in enumerate(surya_crs) if single_contained(w, regs)}
    print(f"INFO surya windows union-covered {len(covered)}/11 idx={sorted(covered)} single-node-contained idx={sorted(single)}")
    for i, w in enumerate(surya_crs):
        g = gaps_of(w, merged_union)
        print(f"INFO W{i} 0x{w[0]:X}/0x{w[1]:X} pow2={is_pow2(w[1])} single={i in single} union={i in covered} gaps={[(hex(s), hex(l)) for s, l in g]}")
    check(covered == EXPECTED_COVERED,
          f"surya union-covered idx == {sorted(EXPECTED_COVERED)} (3/11: AC48000 exact, ACC4000 via csid-lite adjacency, 8AB00000 pil); got {sorted(covered)}")
    check(single == EXPECTED_SINGLE,
          f"surya single-DT-node-contained idx == {sorted(EXPECTED_SINGLE)} (2/11); got {sorted(single)}")
    got_gaps = {i: gaps_of(w, merged_union) for i, w in enumerate(surya_crs) if gaps_of(w, merged_union)}
    check(got_gaps == EXPECTED_GAPS,
          f"surya per-window union gaps == expected 8/11 violation table (got { {k: [(hex(s), hex(l)) for s, l in v] for k, v in got_gaps.items()} })")
    check([is_pow2(w[1]) for w in surya_crs] == EXPECTED_POW2,
          f"surya window sizes pow2 flags == {EXPECTED_POW2} (W0-W4 pow2; W5-W10 non-pow2 roundups)")
    check(all(b in {rb for rb, _ in regs} for b, _ in surya_crs),
          "surya window bases all trace to a DT reg base (lengths/gaps fail, bases pass)")
    check(all(i in acpi_irqs for i in surya_ints),
          "surya 10 IRQs all trace to stock SPIs+32")
    if soc_all is not None:
        all_merged = merge(regs + soc_all)
        bad_soc = {i: gaps_of(w, all_merged) for i, w in enumerate(surya_crs) if gaps_of(w, all_merged)}
        check(set(bad_soc) == set(EXPECTED_GAPS),
              f"even vs ALL sdmmagpie.dtsi regs ({len(soc_all)} regs) the same 8 windows keep gaps (no unrelated SoC node claims them; got idx={sorted(bad_soc)})")
        gap_claimed = [(i, g) for i, gs in EXPECTED_GAPS.items() for g in gs
                       if any(db < g[0] + g[1] and g[0] < db + dl for db, dl in soc_all)]
        check(not gap_claimed,
              f"no sdmmagpie.dtsi reg overlaps any surya union gap (claimed={gap_claimed[:3]}); gaps are unassigned holes, not other-IP space")

    # --- union gates: a52q identity ---
    a_covered = {i for i, w in enumerate(a52q_crs) if not gaps_of(w, merged_union)}
    print(f"INFO a52q windows union-covered vs A71 stock union {len(a_covered)}/9 idx={sorted(a_covered)}")
    check(a_covered == EXPECTED_A52Q_COVERED,
          f"a52q covered idx == {sorted(EXPECTED_A52Q_COVERED)} (its 0x5000 VFE lengths fit vfe+csid union; surya 0x6200 do not); got {sorted(a_covered)}")
    check(surya_crs != a52q_crs and surya_ints != a52q_ints and SURYA_HID != A52Q_HID,
          "surya vs a52q VFE0 NOT identical (HID, window set 11v9, DRAM base, IRQs all differ; _DEP/_UID/no-_STA shared)")

    # --- DRAM window source conflict ---
    ml = ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
    if ml.exists():
        check(dt_line(ml, r"camera@8cb00000") is not None and (0x8AB00000, 0x500000) in regs,
              f"DRAM conflict: stock pil 0x8AB00000/0x500000 (sister-exact) vs mainline camera@8cb00000 line {dt_line(ml, r'camera@8cb00000')}")
    else:
        print("INFO mainline sm7150.dtsi not beside repo; DRAM conflict asserted from audit constants (stock 8AB00000 in fixture regs)")

    # --- seed detector self-check (both modes) ---
    check(not gaps_of(surya_crs[9], merged_union),
          "seed base window surya W9 0xACC4000/0x5000 is union-covered (exact to ACC9000)")
    check(bool(gaps_of(SEED_WIN, merged_union)),
          f"seed detector: W9 size+0x10000 -> 0x{SEED_WIN[1]:X} exits union (gaps={[(hex(s), hex(l)) for s, l in gaps_of(SEED_WIN, merged_union)]}); chosen window note: +0x10000 exits at ACC9000, no base-shift needed")

    # --- seed mode: seeded fragment must FAIL the subset assert ---
    if SEED:
        print("INFO seed mode: temp VFE0 fragment with W9 size+0x10000 (0x15000)")
        seed_devs = parse_devices(seed_fragment_text())
        sv = next((d for d in seed_devs if d["name"] == "VFE0"), None)
        check(sv is not None and sv["crs"] == [SEED_WIN] and sv["dep"] == SURYA_DEP,
              f"seed fragment parses as VFE0 with seeded window (got {sv['crs'] if sv else None})")
        bad = [w for w in (sv["crs"] if sv else []) if gaps_of(w, merged_union)]
        check(not bad,
              f"seed fragment every window subset of DT union (bad={[(hex(b), hex(l)) for b, l in bad]}); "
              "seeded +0x10000 window must be caught here")
        return finish()

    # --- fragment asserts (zero-scope NEGATIVE) ---
    frag = parse_devices(frag_text)
    cleaned = strip_comments(frag_text)
    check([d["name"] for d in frag] == [],
          f"extra-vfe0 fragment emits NO device (got {[d['name'] for d in frag]}); NEGATIVE zero-scope")
    check('"QCOM1428"' not in cleaned and "Device (VFE0)" not in cleaned and "Memory32Fixed" not in cleaned,
          "extra-vfe0 fragment code carries no VFE0 Device/_HID/_CRS (1428 only in comments)")
    check("NEGATIVE" in frag_text and "3/11" in frag_text,
          "extra-vfe0 fragment header states NEGATIVE + 3/11 union result")

    # --- _DEP targets across merged4 + camp + vfe + vfe0 fragments ---
    camp_devs = parse_devices(camp_text)
    vfe_devs = parse_devices(vfe_text)
    known = set(mmap) | {d["path"] for d in camp_devs} | {d["path"] for d in vfe_devs} | {d["path"] for d in frag}
    check(any(d["name"] == "CAMP" for d in camp_devs), "extra-camp snapshot has CAMP (VFE0 _DEP target exists via fragment)")
    for d in camp_devs + vfe_devs:
        miss = [t for t in d["dep"] if t not in known]
        if d["name"] == "CAMP":
            check(d["dep"] == ["\\_SB.PEP0", "\\_SB.PMIC"] and not miss,
                  f"CAMP _DEP verbatim + satisfiable (got {d['dep']}, missing={miss})")
        if d["name"] == "JPGE":
            check(not miss, f"JPGE _DEP satisfiable in merged4+camp+vfe+vfe0 (dep={d['dep']}, missing={miss})")
    check(all(not gaps_of(w, merged_union) for d in frag for w in d["crs"]),
          "every fragment window subset of DT union (vacuous: 0 windows emitted)")
    # would-be sister _DEP is NOT the blocker:
    check(all(t in (known | {"\\_SB.VFE0"}) for t in SURYA_DEP),
          f"sister VFE0 _DEP {SURYA_DEP} targets would all exist in merged4+extra-camp (CAMP present) -- _DEP/_STA not blockers, _CRS gate is")

    # --- audit coverage ---
    md = AUDIT.read_text(errors="ignore")
    check(all(s in md for s in ["3/11", "8/11", "0xAC00000", "0xACC4000", "0x8AB00000", "0x8CB00000", "NEGATIVE", "csid-lite0"]),
          "VFE0-AUDIT covers 3/11+8/11 verdict, key windows, DRAM conflict, csid-lite union neighbour")

    # --- temp snapshot compile: merged4 + camp + vfe + vfe0 ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    try:
        text = insert_fragments(MERGED4.read_text(errors="ignore"),
                                [camp_text, vfe_text, frag_text])
    except AssertionError as e:
        check(False, f"merged4 insert point: {e}")
        return finish()
    merged_path = COMPILE / "merged-vfe0.dsl"
    merged_path.write_text(text)
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)],
                       capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged4+camp+vfe+vfe0 iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged4+camp+vfe+vfe0 iasl 0 warnings (got {warns})")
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
