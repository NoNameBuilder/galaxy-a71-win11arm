#!/usr/bin/env python3
"""AUDWIN harness: vendor audio INF census + merged8 bind + subsys patch (stdlib only).

Live mode (default): asserts counts/tokens in read-only vendor/drivers tree,
merged8 audio devices, and patches/audio-subsys-fix.patch shape.
Seed mode (--seed): flips a HID token in a tmp copy of AudioService7150.inf
under tmp/phase-audwin/seed/ -> check must FAIL (exit 1). Seed dir removed.
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor" / "drivers"
DSL = ROOT / "acpi" / "merged8" / "a71-merged8.dsl"
PATCH = ROOT / "patches" / "audio-subsys-fix.patch"
SCRATCH = ROOT / "tmp" / "phase-audwin"

AUDIO_PREFIXES = ("Drivers/Audio/", "Extensions/Audio/",
                  "Extensions/Subsystems/Audio/", "Drivers/USB/USBAudio/")

# rel -> exact model tokens that must be present (verbatim HWIDs)
EXPECT_MODELS = {
    "Drivers/Audio/Orientation/AudioService7150.inf": ["ACPI\\QCOM14D2"],
    "Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf": ["ACPI\\QCOM148A"],
    "Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf": ["ACPI\\QCOM1460"],
    "Drivers/Audio/ADCM/qcadcm7150.inf": ["ADSP\\QCOM1424"],
    "Drivers/Audio/Device/qcauddev7150.inf": ["ADCM\\QCOM1425", "AUDD\\QCOM1437",
        "ADCM\\VEN_QCOM&DEV_1425&SUBSYS_QRD07150", "AUDD\\VEN_QCOM&DEV_1437&SUBSYS_IDP07150"],
    "Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf": ["AUDD\\QCOM142C"],
    "Drivers/Audio/Slimbus/qcslimbus7150.inf": ["ADSP\\QCOM1410"],
    "Drivers/USB/USBAudio/QcUSBAudio7150.inf": ["ACPI\\QCOM1490"],
    "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": ["ACPI\\QCOM141D", "ACPI\\QCOM1420"],
    "Drivers/SOC/HexagonLoader/qcpil7150.inf": ["ACPI\\QCOM14DF"],
    "Extensions/Audio/ACDB/qcacsp7150.inf": ["ADSP\\VEN_QCOM&DEV_1424&SUBSYS_CLS07150",
        "ADSP\\VEN_QCOM&DEV_1424&SUBSYS_QSIP7150"],
    "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf": ["AUDD\\VEN_QCOM&DEV_142C&SUBSYS_CLS07150",
        "AUDD\\VEN_QCOM&DEV_142C&SUBSYS_CLSA7150", "AUDD\\VEN_QCOM&DEV_142C&SUBSYS_QSIP7150"],
    "Extensions/Audio/Device/qcauddev_ext7150.inf": ["ADCM\\QCOM1425",
        "ADCM\\VEN_QCOM&DEV_1425&SUBSYS_QSIP7150"],
    "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf": ["ACPI\\VEN_QCOM&DEV_141D&SUBSYS_SEC07150"],
}

def decode(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "[" in t:
                return t
        except Exception:
            pass
    return b.decode("utf-8", errors="replace")

def model_tokens(text):
    toks = []
    for raw in text.splitlines():
        line = raw.split(";", 1)[0].strip()
        if "=" in line and "\\" in line.split("=", 1)[1]:
            toks += [x.strip() for x in line.split("=", 1)[1].split(",")[1:] if "\\" in x]
    return toks

def check_models(rel, text, fails):
    toks = model_tokens(text)
    for want in EXPECT_MODELS.get(rel, []):
        if want not in toks:
            fails.append(f"{rel}: missing model {want}")
    return toks

def block_has(lines, dev, tok, n=12):
    for i, l in enumerate(lines):
        if re.search(rf"Device \({dev}\)", l):
            return any(tok in lines[j] for j in range(i, min(i + n, len(lines))))
    return False

def live():
    fails = []
    infs = sorted(VENDOR.rglob("*.inf"))
    bsp = [p for p in infs if "fingertips556a" not in str(p.relative_to(VENDOR))]
    print(f"vendor INFs total={len(infs)} bsp(excl fingertips556a)={len(bsp)}")
    if len(bsp) != 109: fails.append(f"BSP INF count {len(bsp)} != 109")
    if len(infs) != 110: fails.append(f"total INF count {len(infs)} != 110 (109 BSP + fingertips)")
    audio = [p for p in bsp if str(p.relative_to(VENDOR)).replace("\\", "/").startswith(AUDIO_PREFIXES)]
    print(f"audio-path INFs={len(audio)}")
    if len(audio) != 14: fails.append(f"audio INF count {len(audio)} != 14")
    all_text = {}
    for rel in EXPECT_MODELS:
        text = decode(VENDOR / rel); all_text[rel] = text
        check_models(rel, text, fails)
        # service .sys presence for base drivers
    for rel, svc in [("Drivers/Audio/ADCM/qcadcm7150.inf", "qcadcm7150.sys"),
                     ("Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf", "qcaudminiport7150.sys"),
                     ("Drivers/Audio/Device/qcauddev7150.inf", "qcauddev7150.sys"),
                     ("Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf", "qcadsprpc7150.sys"),
                     ("Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf", "qcadsprpcd7150.sys"),
                     ("Drivers/Audio/Slimbus/qcslimbus7150.inf", "qcslimbus7150.sys"),
                     ("Drivers/USB/USBAudio/QcUSBAudio7150.inf", "QcUSBAudio7150.sys")]:
        if svc not in all_text[rel]: fails.append(f"{rel}: missing service {svc}")
    if "svchost.exe -k AudioServiceGroup" not in all_text["Drivers/Audio/Orientation/AudioService7150.inf"]:
        fails.append("AudioService7150: NO_DRV svchost service missing")
    # SUBSYS coverage (vendor = pre-audio-patch state)
    if "SUBSYS_SEC07150" in all_text["Extensions/Audio/ACDB/qcacsp7150.inf"]:
        fails.append("qcacsp7150 vendor unexpectedly has SEC07150")
    if "SUBSYS_SEC07150" in all_text["Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf"]:
        fails.append("qcaudminiport_ext vendor unexpectedly has SEC07150")
    if "SUBSYS_SEC07150" not in all_text["Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf"]:
        fails.append("qcsubsys_ext_adsp vendor missing pil-ext SEC07150")
    # SPK1 gap: no TAS256 token in any vendor INF
    tas = [str(p.relative_to(VENDOR)) for p in infs if "TAS256" in decode(p)]
    print(f"TAS256 INF hits={tas}")
    if tas: fails.append(f"TAS256 found in vendor INFs: {tas}")
    # Q6/LPA tokens in audio model lines
    q6 = [t for rel, txt in all_text.items() for t in model_tokens(txt) if re.search(r"LPA|\bQ6\b", t)]
    if q6: fails.append(f"unexpected Q6/LPA model tokens: {q6}")
    # merged8
    lines = DSL.read_text(errors="replace").splitlines()
    checks = [("AUDS", "_HID, \"QCOM14D2\"", True), ("AUDS", "Alias (\\_SB.PSUB, _SUB)", False),
              ("ARPD", "_HID, \"QCOM148A\"", True), ("ARPD", "Alias (\\_SB.PSUB, _SUB)", True),
              ("SPK1", "_HID, \"TAS256X\"", True), ("SPK1", "Alias (\\_SB.PSUB, _SUB)", True),
              ("ADSP", "_HID, \"QCOM141D\"", True), ("ADSP", "Alias (\\_SB.PSUB, _SUB)", True),
              ("ARPC", "_HID, \"QCOM1460\"", True), ("ARPC", "Alias (\\_SB.PSUB, _SUB)", True),
              ("PILC", "_HID, \"QCOM14DF\"", True)]
    for dev, tok, want in checks:
        got = block_has(lines, dev, tok)
        if got != want: fails.append(f"merged8 {dev} has {tok!r}={got} want {want}")
    if 'Name (PSUB, "SEC07150")' not in "\n".join(lines[:40]):
        fails.append("merged8 PSUB SEC07150 missing at head")
    for absent in ("AUDD", "AFT1", "ADCM"):
        if any(re.search(rf"Device \({absent}\)", l) for l in lines):
            fails.append(f"merged8 unexpectedly defines {absent}")
    # patch shape
    if not PATCH.exists():
        fails.append("patches/audio-subsys-fix.patch missing")
    else:
        pt = PATCH.read_bytes().decode("utf-8", errors="replace")
        adds = [l[1:].strip() for l in pt.splitlines() if l.startswith("+") and not l.startswith("+++")]
        dels = [l for l in pt.splitlines() if l.startswith("-") and not l.startswith("---")]
        print(f"patch added_lines={len(adds)} removed={len(dels)}")
        if len(adds) != 2 or dels:
            fails.append(f"patch shape adds={len(adds)} dels={len(dels)} want 2/0")
        want_adds = {"%ACSP.DeviceDesc% = Extension_Device_CLS, ADSP\\VEN_QCOM&DEV_1424&SUBSYS_SEC07150",
                     "%DeviceDesc% = Extension_Device_CLS_Inst, AUDD\\VEN_QCOM&DEV_142C&SUBSYS_SEC07150"}
        if set(adds) != want_adds: fails.append(f"patch added lines differ: {adds}")
        for target in ("a/Extensions/Audio/ACDB/qcacsp7150.inf",
                       "a/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf"):
            if target not in pt: fails.append(f"patch target missing {target}")
        if "diff --git" in pt: fails.append("patch has diff --git headers (stage format omits them)")
    for f in fails: print("FAIL", f)
    print("RESULT", "PASS" if not fails else f"FAIL ({len(fails)})")
    return 1 if fails else 0

def seed():
    rel = "Drivers/Audio/Orientation/AudioService7150.inf"
    seeddir = SCRATCH / "seed"
    if seeddir.exists(): shutil.rmtree(seeddir)
    dst = seeddir / rel; dst.parent.mkdir(parents=True)
    text = decode(VENDOR / rel).replace("ACPI\\QCOM14D2", "ACPI\\QCOM14D9")
    dst.write_bytes(b"\xff\xfe" + text.encode("utf-16-le"))
    fails = []
    check_models(rel, decode(dst), fails)
    shutil.rmtree(seeddir)
    if fails:
        print(f"SEED FAIL detected as expected: {fails[0]}")
        print("RESULT FAIL (seed)")
        return 1
    print("SEED unexpectedly passed")
    return 0

if __name__ == "__main__":
    sys.exit(seed() if "--seed" in sys.argv else live())
