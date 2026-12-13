#!/usr/bin/env python3
"""BLUETOOTH363 harness: execution-simulate BT-PROPOSAL steps 1-4 textually (stdlib).

Scratch only: tmp/phase-bluetooth-363/ (created, verified, reverted, deleted).
Step2 IASL compile is NOT-EVIDENCED (no-compiling rule); no iasl is run.
Baseline: PASS rc0.  --seed N: mutate one scratch anchor -> FAIL rc1. <2s/case.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetooth-363"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SRC_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA_DSL = UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
SURYA_INF = UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/AcpiTables.inf"
A71_DSC = UEFI / "Platforms/Samsung/a71Pkg/a71.dsc"
A71_FDF = UEFI / "Platforms/Samsung/a71Pkg/a71.fdf"
PROPOSAL = UEFI / "Silicium-ACPI/Platforms/Samsung/a71/BT-PROPOSAL.txt"
PINS = {  # path: (sha256, size)
    SRC_DSL: ("c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b", 161533),
    SURYA_INF: ("155c806cea978ba4e1b914fbd5dd6a6bbbdd87a9694bbfc743d4f36720e7c30f", 508),
    A71_DSC: ("ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53", 5712),
    A71_FDF: ("1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f", 4596),
    PROPOSAL: ("b724a517eb8203b174d6eb7d48dc222198cf9380933ee6b124834edf972db87f", 3240),
}
GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
ASL11 = ["ASL|DSDT.aml", "ASL|Common/SSDT.aml", "ASL|Moorea/APIC.aml", "ASL|Moorea/CSRT.aml",
         "ASL|Moorea/DBG2.aml", "ASL|Moorea/FACP.aml", "ASL|Moorea/FACS.aml", "ASL|Moorea/GTDT.aml",
         "ASL|Moorea/IORT.aml", "ASL|Moorea/MCFG.aml", "ASL|Moorea/PPTT.aml"]
EDITS = [  # step4 verbatim uncomment targets (drop leading '#', keep 2-space indent)
    ("a71.dsc", "  #a71/AcpiTables.inf", "  a71/AcpiTables.inf"),
    ("a71.fdf", "  #INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf",
     "  INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf"),
    ("a71.fdf", "  #INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf",
     "  INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf"),
    ("a71.fdf", "  #INF RuleOverride = ACPITABLE a71/AcpiTables.inf",
     "  INF RuleOverride = ACPITABLE a71/AcpiTables.inf"),
]


def sha(b): return hashlib.sha256(b).hexdigest()


def balance(text):
    depth, pairs, state, i = {"{": 0, "(": 0}, {"}": "{", ")": "("}, None, 0
    while i < len(text):
        c = text[i]
        if state == "str":
            if c == "\\": i += 2; continue
            if c == '"': state = None
        elif state == "line":
            if c == "\n": state = None
        elif state == "block":
            if c == "*" and text[i:i + 2] == "*/": state = None; i += 2; continue
        else:
            if c == '"': state = "str"
            elif text[i:i + 2] == "//": state = "line"; i += 2; continue
            elif text[i:i + 2] == "/*": state = "block"; i += 2; continue
            elif c in depth: depth[c] += 1
            elif c in pairs:
                depth[pairs[c]] -= 1
                assert depth[pairs[c]] >= 0, f"balance negative {c}"
        i += 1
    assert state is None, f"balance unterminated {state}"
    assert depth == {"{": 0, "(": 0}, f"balance {depth}"
    return depth


def bth0_span(text):
    i = text.index("Device (BTH0)")
    j = text.index("{", i)
    depth, state, k = 0, None, j
    while k < len(text):
        c = text[k]
        if state == "str":
            if c == "\\": k += 2; continue
            if c == '"': state = None
        elif state == "line":
            if c == "\n": state = None
        elif state == "block":
            if text[k:k + 2] == "*/": state = None; k += 2; continue
        else:
            if c == '"': state = "str"
            elif text[k:k + 2] == "//": state = "line"; k += 2; continue
            elif text[k:k + 2] == "/*": state = "block"; k += 2; continue
            elif c == "{": depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0: return i, k + 1
        k += 1
    raise AssertionError("BTH0 span unmatched")


def bth0_tokens(text):
    i, k = bth0_span(text)
    body = text[i:k - 1]  # lane362 convention: exclude closing brace (70 tokens)
    body = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", body, flags=re.S))
    return [x for x in re.split(r"\s+", body) if x]


def mutate(seed):
    rng = random.Random(seed)
    which = rng.randrange(5)
    if which == 0:
        p = TMP / "Decompiled/DSDT.dsl"; t = p.read_text()
        assert t.count('Name (PSUB, "SEC07150")') == 1
        p.write_text(t.replace('Name (PSUB, "SEC07150")', 'Name (PSUB, "SEC07151")'))
    elif which == 1:
        p = TMP / "AcpiTables.inf"; t = p.read_text()
        assert t.count(GUID) == 1
        p.write_text(t.replace(GUID, GUID[:-1] + "E"))
    elif which == 2:
        p = TMP / "a71.dsc"; t = p.read_text()
        assert t.count("  a71/AcpiTables.inf") == 1
        p.write_text(t.replace("  a71/AcpiTables.inf", "  a72/AcpiTables.inf"))
    elif which == 3:
        p = TMP / "a71.fdf"; t = p.read_text()
        assert t.count("AcpiTableDxe/AcpiTableDxe.inf") == 1
        p.write_text(t.replace("AcpiTableDxe/AcpiTableDxe.inf", "AcpiTableDxe/AcpiTableDxeX.inf"))
    else:
        p = TMP / "Decompiled/DSDT.dsl"; t = p.read_text()
        i, k = bth0_span(t); span = t[i:k]
        assert span.count('"QCOM1471"') == 1
        p.write_text(t[:i] + span.replace('"QCOM1471"', '"QCOM1472"') + t[k:])
    return which


def run(seed):
    t_case = time.monotonic()
    for path, (h, sz) in PINS.items():
        b = path.read_bytes()
        assert len(b) == sz and sha(b) == h, f"pinned {path} sha/size"
    prop = PROPOSAL.read_text(errors="replace")
    assert prop.count(GUID) == 1 and "SEC07150" in prop and "IDP07150" in prop, "proposal anchors"
    shutil.rmtree(TMP, ignore_errors=True)
    (TMP / "Decompiled").mkdir(parents=True)
    # Steps 1+3: verbatim textual copies. Step2: IASL compile NOT-EVIDENCED (rule).
    shutil.copyfile(SRC_DSL, TMP / "Decompiled/DSDT.dsl")
    shutil.copyfile(SURYA_INF, TMP / "AcpiTables.inf")
    shutil.copyfile(A71_DSC, TMP / "a71.dsc")
    shutil.copyfile(A71_FDF, TMP / "a71.fdf")
    print("STEP1-3 textual copies in scratch; STEP2 IASL compile NOT-EVIDENCED (no-compiling rule)")
    # Step4: apply uncomment edits (each anchor x1 pre-edit)
    for fn, old, new in EDITS:
        p = TMP / fn; t = p.read_text()
        assert t.count(old) == 1, f"pre-edit anchor x1 {fn}:{old!r} got {t.count(old)}"
        p.write_text(t.replace(old, new))
        print(f"STEP4 edit {fn}: {old.strip()!r} -> active x1")
    if seed is not None:
        print(f"SEED {seed} mutation#{mutate(seed)} on scratch copy")
    # --- verify simulated state ---
    dsl_b, inf_b = (TMP / "Decompiled/DSDT.dsl").read_bytes(), (TMP / "AcpiTables.inf").read_bytes()
    assert dsl_b == SRC_DSL.read_bytes(), "DSL copy not byte-identical to merged9"
    assert inf_b == SURYA_INF.read_bytes(), "INF copy not byte-identical to surya"
    dsl = dsl_b.decode(errors="replace")
    surya = SURYA_DSL.read_text(errors="replace")
    assert dsl.count("Device (BTH0)") == 1 and surya.count("Device (BTH0)") == 1, "BTH0 count x1"
    st, su = bth0_tokens(dsl), bth0_tokens(surya)
    assert len(st) == 70 and st == su, f"BTH0 tokens surya==a71 x70 (got {len(st)}/{len(su)})"
    i, k = bth0_span(dsl); span = dsl[i:k]
    for a in ['Name (_HID, "QCOM1471")', "Alias (\\_SB.PSUB, _SUB)", "UartSerialBusV2",
              "FlowControlHardware", "Exclusive", "Return (0x0F)"]:
        assert span.count(a) == 1, f"BTH0 anchor x1 {a!r} got {span.count(a)}"
    assert span.count("\\_SB.UAR4") == 2, "BTH0 UAR4 x2 (_DEP + CRS string)"
    for dep in ["\\_SB.PEP0", "\\_SB.PMIC"]:
        assert span.count(dep) == 1, f"BTH0 _DEP x1 {dep}"
    assert dsl.count('Name (PSUB, "SEC07150")') == 1, "PSUB SEC07150 def x1"
    assert 'Name (PSUB, "SEC07150")' not in span, "PSUB def must be outside BTH0"
    assert dsl.index('Name (PSUB, "SEC07150")') < i, "PSUB def before BTH0 (outside node)"
    assert surya.count('Name (PSUB, "IDP07150")') == 1, "surya PSUB IDP07150 x1 (template)"
    inf = inf_b.decode(errors="replace")
    assert inf.count(GUID) == 1, "INF GUID x1"
    assert re.findall(r"ASL\|[^\s]+", inf) == ASL11, "INF ASL11 list"
    assert len(re.findall(r"ASL\|Moorea/", inf)) == 9, "INF Moorea ASL x9 (+DSDT+SSDT=11)"
    for fn, old, new in EDITS:
        t = (TMP / fn).read_text()
        assert t.count(old) == 0 and t.count(new) == 1, f"post-edit {fn}:{new.strip()!r} x1 active"
    balance(dsl); balance(span)
    print("VERIFY BTH0 surya==a71 tokens70 equal; PSUB SEC07150 x1 outside BTH0; INF GUID x1 ASL11/Moorea9; dsc/fdf active x1; brace/paren balance 0")
    # --- byte-exact revert by reverse-applying edit script ---
    for fn, old, new in reversed(EDITS):
        p = TMP / fn; t = p.read_text()
        assert t.count(new) == 1, f"revert anchor x1 {fn}:{new!r}"
        p.write_text(t.replace(new, old))
    assert (TMP / "a71.dsc").read_bytes() == A71_DSC.read_bytes(), "dsc revert byte-exact"
    assert (TMP / "a71.fdf").read_bytes() == A71_FDF.read_bytes(), "fdf revert byte-exact"
    print("REVERT dsc/fdf byte-exact vs pinned sources (sha256 match); DSL/INF copies byte-identical pre-delete")
    el = time.monotonic() - t_case
    assert el < 2.0, f"case {el:.3f}s >=2s"
    print(f"case elapsed {el:.3f}s (<2s)")


def parse_seed(argv):
    if "--seed" not in argv: return None
    i = argv.index("--seed")
    if i + 1 < len(argv):
        try: return int(argv[i + 1])
        except ValueError: pass
    return 363


def main():
    seed = parse_seed(sys.argv)
    try:
        run(seed)
        if seed is not None:
            print("FAIL unexpected: seed passed"); return 1
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    rc = main()
    assert not TMP.exists(), "scratch not deleted"
    sys.exit(rc)
