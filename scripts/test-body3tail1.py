#!/usr/bin/env python3
"""BODY3TAIL1 harness: live strings/parse re-extract asserts BODY3TAIL1-AUDIT.md actuals (stdlib only).
--seed flips BODY3TAIL-CLASSIFIED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-body3tail1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-body3tail1"
AUDIT = ROOT / "BODY3TAIL1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

EXP_RUNS = [  # (offset, len, first120, last120)
    (235034, 2341,
     '<?xml version="1.0" encoding="utf-8"?><PanelName>AMS667UK01</PanelName><PanelDescription>LSI Single DSI Command Mode Pan',
     'Pos> <DSITEvSyncInitVal>2400</DSITEvSyncInitVal> <DSILP11AtInit units="Bool">True</DSILP11AtInit> <DSIControllerMapping>'),
    (237376, 4, '  00', '  00'),
    (237381, 24, ' </DSIControllerMapping>', ' </DSIControllerMapping>'),
    (237406, 1813,
     ' <DSITimingCLKZeroOverride units="Bool">True</DSITimingCLKZeroOverride> <DSITimingCLKPrepareOverride units="Bool">True</',
     ' units="integer">0x3B</DSITimingCLKPreValue> <DSITimingCLKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>'),
]

def elem_class(name):
    # priority stated in audit: panel > DSI-prefix > mdp > backlight > timing-lexical > register-name > other
    if "Panel" in name: return "panel"
    if name.startswith("DSI"): return "dsi"
    if "mdp" in name.lower(): return "mdp"
    if "backlight" in name.lower(): return "backlight"
    if any(k in name for k in ("Timing", "Active", "Porch", "Sync", "Border", "Polarity", "Polairty")):
        return "timing"
    if "register" in name.lower(): return "register-name"
    return "other"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "BODY3TAIL1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("BODY3TAIL-CLASSIFIED", "BODY3TAIL-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped BODY3TAIL-CLASSIFIED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    opens = offs(d, b"<DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens exact", opens == [213822, 228737, 234218, 239219, 244143, 249037], opens)
    check("xmls exact", xmls == [211892, 224460, 230033, 235034, 239958, 244854], xmls)

    open3 = opens[2] if len(opens) > 2 else 234218
    tail_start = open3 + 17 + 282 + 18 + 499
    tail_end = opens[3] if len(opens) > 3 else 239219
    seg = d[tail_start:tail_end]
    check("tail bounds recomputed 235034..239219 len4185",
          (open3, tail_start, tail_end, len(seg)) == (234218, 235034, 239219, 4185)
          and tail_end - tail_start == 4185 and xmls[3] == tail_start,
          f"open3={open3} start={tail_start} end={tail_end} len={len(seg)}")

    runs = [(tail_start + m.start(), len(m.group()), m.group().decode()[:120], m.group().decode()[-120:])
            for m in re.finditer(rb"[\x20-\x7e]{4,}", seg)]
    check("runs 4 exact meta <=40", runs == EXP_RUNS and len(runs) == 4, len(runs))
    for off, ln, pre, suf in EXP_RUNS:
        check(f"audit run {off} first120", pre in audit_text, pre[:40])
        check(f"audit run {off} last120", suf in audit_text, suf[:40])

    txt = seg.decode(errors="replace")
    names = re.findall(r"</?([A-Za-z][A-Za-z0-9_]*)", txt)
    classes = Counter(elem_class(n) for n in names)
    exp_classes = Counter({"dsi": 86, "timing": 36, "panel": 4, "other": 10,
                           "mdp": 0, "backlight": 0, "register-name": 0})
    check("element tags 136 distinct66 classes",
          len(names) == 136 and len(set(names)) == 66
          and all(classes.get(k, 0) == v for k, v in exp_classes.items())
          and sum(classes.values()) == 136, dict(classes))
    check("all tags incl ?xml =137", len(re.findall(r"<[^>]+>", txt)) == 137)
    check("groups exact", re.findall(r'<Group id="([^"]+)">', txt)
          == ["Active Timing", "Display Interface", "DSI Interface"])
    low = seg.lower()
    check("substring ci Panel5 DSI92 Timing53 MDP0 Backlight0 Register0",
          low.count(b"panel") == 5 and low.count(b"dsi") == 92 and low.count(b"timing") == 53
          and low.count(b"mdp") == 0 and low.count(b"backlight") == 0 and low.count(b"register") == 0,
          {k: low.count(k) for k in (b"panel", b"dsi", b"timing", b"mdp", b"backlight", b"register")})

    printable = sum(1 for b in seg if 0x20 <= b <= 0x7E)
    zero = seg.count(0)
    binary = len(seg) - printable - zero
    lf_offs = [tail_start + i for i, b in enumerate(seg) if b == 0x0A]
    check("byte profile printable4182 zero0 binary3 all-LF",
          (printable, zero, binary, lf_offs) == (4182, 0, 3, [237375, 237380, 237405])
          and printable + zero + binary == 4185 and seg.count(b"\t") == 0 and seg.count(b"\r") == 0,
          f"print={printable} zero={zero} binary={binary} lf={lf_offs}")

    def value_at(name):
        m = re.search(rf"<{name}(?:[^>]*)>([^<]*)</{name}>", txt)
        return (m.group(1), tail_start + m.start(1)) if m else (None, None)
    check("PanelName AMS667UK01@235083", value_at("PanelName") == ("AMS667UK01", 235083), value_at("PanelName"))
    check("HorizontalActive 1080@235257", value_at("HorizontalActive") == ("1080", 235257), value_at("HorizontalActive"))
    check("VerticalActive 2400@235712", value_at("VerticalActive") == ("2400", 235712), value_at("VerticalActive"))

    nxt = d[tail_end:tail_end + 200]
    nruns = [(tail_end + m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", nxt)]
    check("next-body first run 239219", nruns[:1] == [(239219, "<DSIInitSequence>05 11 00")], nruns[:1])
    check("tail ends </Group>", seg[-8:] == b"</Group>" and runs[-1][0] + runs[-1][1] == tail_end)

    for tok in ["BODY3TAIL-CLASSIFIED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "BODY3TAIL_OPEN3=234218", "BODY3TAIL_TAILSTART=235034", "BODY3TAIL_END=239219",
                "BODY3TAIL_LEN=4185", "BODY3TAIL_RUNS=4", "BODY3TAIL_PRINT=4182", "BODY3TAIL_ZERO=0",
                "BODY3TAIL_BINARY=3", "BODY3TAIL_ELEMTAGS=136", "BODY3TAIL_DSI=86", "BODY3TAIL_TIMING=36",
                "BODY3TAIL_PANEL=4", "BODY3TAIL_OTHER=10", "BODY3TAIL_MDP=0", "BODY3TAIL_BACKLIGHT=0",
                "BODY3TAIL_REGISTER=0", "BODY3TAIL_PANELNAME=AMS667UK01", "BODY3TAIL_NEXTOPEN=239219",
                "234218+17+282+18+499=235034", "239219 `<DSIInitSequence>05 11 00`"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok, _ in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
