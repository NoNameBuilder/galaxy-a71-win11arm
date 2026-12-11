#!/usr/bin/env python3
"""Stdlib harness for DEVSWEEP lane (acpi/DEVSWEEP-AUDIT.md).

Re-extracts merged8 device scopes (Device+ThermalZone, brace-depth
stack over Scope/Device/ThermalZone, //-comments stripped respecting
strings; _HID/_CID/_SUB/_HRV; Scope(\\_SB.X) augmentations attach to X)
and vendor/drivers INF Models (UTF-16 decoded, ; comments stripped,
%desc% = Install, HWID,... tokens). Asserts live counts + join
categories. Seed: flip TSC1 HID STFT556A->STFT9999 in a tmp DSL copy
under tmp/phase-devsweep/seed/; TSC1/bound checks must FAIL there.
--seed-only exits 1 when the flipped copy correctly fails.
Own scratch removed on exit.
"""
import argparse
import pathlib
import re
import shutil
import sys
import collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
VENDOR = ROOT / "vendor/drivers"
AUDIT = ROOT / "acpi/DEVSWEEP-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-devsweep/seed"
EXT_PATHS = {"\\_SB.UFS0", "\\_SB.TSC1", "\\_SB.SPK1"}  # uke_ufs, fingertips, tas256X_win
FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)
    return cond


def strip_comment(line):
    in_str = False
    esc = False
    for i, ch in enumerate(line):
        if esc:
            esc = False
            continue
        if ch == "\\":
            esc = True
            continue
        if ch == '"':
            in_str = not in_str
        elif not in_str and ch == "/" and i + 1 < len(line) and line[i + 1] == "/":
            return line[:i]
    return line


def parse_dsl(path):
    lines = path.read_text(errors="ignore").splitlines()
    clean = [strip_comment(l) for l in lines]
    records, bypath, block_stack, pending, depth = [], {}, [], [], 0

    def child_prefix():
        return block_stack[-1]["child_prefix"] if block_stack else "\\"

    def innermost_rec():
        for b in reversed(block_stack):
            if b["rec"] is not None:
                return b["rec"]
        return None

    def scope_target_rec():
        for b in reversed(block_stack):
            if b["kind"] == "Scope":
                return bypath.get(b["child_prefix"])
            if b["rec"] is not None:
                return b["rec"]
        return None

    for lineno, line in enumerate(clean, 1):
        events = []
        for m in re.finditer(r"\b(Device|ThermalZone|Scope)\s*\(\s*([^)]*)\)", line):
            events.append((m.start(), "decl", m))
        for m in re.finditer(r"[{}]", line):
            events.append((m.start(), "brace", m))
        for m in re.finditer(r'_HID\s*,\s*"([^"]+)"', line):
            events.append((m.start(), "hid", m))
        for m in re.finditer(r"_CID\b[^\n]*", line):
            events.append((m.start(), "cid", m))
        for m in re.finditer(r"_HRV\s*,\s*(0x[0-9A-Fa-f]+|\d+)", line):
            events.append((m.start(), "hrv", m))
        for m in re.finditer(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", line):
            events.append((m.start(), "sub", m))
        for m in re.finditer(r"Method\s*\(\s*_SUB\b", line):
            events.append((m.start(), "sub", m))
        for m in re.finditer(r"Name\s*\(\s*_SUB\b", line):
            events.append((m.start(), "sub", m))
        events.sort(key=lambda x: x[0])
        for _, kind, m in events:
            if kind == "decl":
                pending.append((m.group(1), m.group(2).strip(), lineno))
            elif kind == "brace":
                if m.group(0) == "{":
                    depth += 1
                    if pending:
                        k, arg, ln = pending.pop(0)
                        if k == "Scope":
                            block_stack.append({"kind": "Scope", "child_prefix": arg, "rec": None, "depth": depth})
                        else:
                            prefix = child_prefix()
                            path = prefix + arg if prefix.endswith("\\") else prefix + "." + arg
                            rec = {"path": path, "name": arg, "kind": k, "line": ln,
                                   "hid": None, "cid": [], "sub": False, "hrv": None}
                            records.append(rec)
                            bypath[path] = rec
                            block_stack.append({"kind": k, "child_prefix": path, "rec": rec, "depth": depth})
                    else:
                        block_stack.append({"kind": "other", "child_prefix": child_prefix(), "rec": None, "depth": depth})
                else:
                    while block_stack and block_stack[-1]["depth"] == depth:
                        block_stack.pop()
                    depth -= 1
            elif kind == "hid":
                r = innermost_rec() or scope_target_rec()
                if r and r["hid"] is None:
                    r["hid"] = m.group(1)
            elif kind == "cid":
                r = innermost_rec() or scope_target_rec()
                if r:
                    for vv in re.findall(r'"([^"]+)"', m.group(0)):
                        if vv not in r["cid"]:
                            r["cid"].append(vv)
            elif kind == "hrv":
                r = innermost_rec() or scope_target_rec()
                if r and r["hrv"] is None:
                    r["hrv"] = m.group(1)
            elif kind == "sub":
                r = innermost_rec() or scope_target_rec()
                if r:
                    r["sub"] = True
    return records


def decode(raw):
    if raw[:2] == b"\xff\xfe" or raw.count(b"\x00") > len(raw) * 0.2:
        return raw.decode("utf-16le", errors="ignore")
    return raw.decode("utf-8", errors="ignore")


def inf_census(vendor):
    models, sec = {}, {}
    for p in sorted(vendor.rglob("*.inf")):
        rel = str(p.relative_to(vendor))
        txt = decode(p.read_bytes())
        sec[rel] = sum(1 for ln in txt.splitlines() if "SEC07150" in ln)
        hw = []
        for ln in txt.splitlines():
            s = ln.split(";", 1)[0].strip()
            if "=" not in s:
                continue
            lhs, rhs = s.split("=", 1)
            if not lhs.strip().startswith("%"):
                continue
            for t in [x.strip() for x in rhs.split(",")][1:]:
                if "\\" in t:
                    hw.append(t)
        models[rel] = hw
    return models, sec


def classify(records, models):
    idx = collections.defaultdict(list)
    for rel, hws in models.items():
        for h in hws:
            idx[h.upper()].append(rel)
    cats = collections.Counter()
    detail = {}
    for r in records:
        hid, path = r["hid"], r["path"]
        ven_sec = ven_rev = cid_hit = gated = False
        if hid and hid.upper().startswith("QCOM"):
            dev = hid[4:]
            ven_sec = f"ACPI\\VEN_QCOM&DEV_{dev}&SUBSYS_SEC07150".upper() in idx
            ven_rev = f"ACPI\\VEN_QCOM&DEV_{dev}&REV_0001".upper() in idx
            if r["sub"] and not ven_sec:
                gated = any(f"&DEV_{dev}&SUBSYS_" in k and "SEC07150" not in k for k in idx)
        cid_hit = any(f"ACPI\\{c}".upper() in idx for c in r["cid"])
        if not hid:
            cat = "no-HID"
        elif path in EXT_PATHS:
            cat = "external-known"
        elif f"ACPI\\{hid}".upper() in idx:
            cat = "bound-plain"
        elif ven_sec:
            cat = "bound-VEN-SEC"
        elif cid_hit:
            cat = "bound-CID"
        elif ven_rev:
            cat = "bound-REV"
        elif gated:
            cat = "SUBSYS-gated-missing"
        else:
            cat = "unbound-no-INF"
        cats[cat] += 1
        detail[path] = cat
    return cats, detail, idx


def dsl_checks(records, models, label="live"):
    """Return list of failed check names for a parsed DSL (seed reuse)."""
    fails = []
    bypath = {r["path"]: r for r in records}
    def need(cond, name):
        print(("PASS " if cond else "FAIL ") + f"[{label}] {name}")
        if not cond:
            fails.append(name)
        return cond
    need(len(records) == 95, "DSL scopes == 95 (88 Device + 7 ThermalZone)")
    need(sum(1 for r in records if r["kind"] == "Device") == 88, "Device scopes == 88")
    need(sum(1 for r in records if r["kind"] == "ThermalZone") == 7, "ThermalZone scopes == 7")
    need(sum(1 for r in records if r["hid"]) == 89, "HID-bearing scopes == 89")
    need(len({r["hid"] for r in records if r["hid"]}) == 72, "distinct HID == 72")
    need(sum(1 for r in records if not r["hid"]) == 6, "no-HID scopes == 6")
    need(sum(1 for r in records if r["sub"]) == 58, "_SUB scopes == 58 (incl PEP0 Method)")
    need(bypath.get("\\_SB.TSC1", {}).get("hid") == "STFT556A", "TSC1 HID == STFT556A")
    need(bypath.get("\\_SB.SPK1", {}).get("hid") == "TAS256X", "SPK1 HID == TAS256X")
    need(bypath.get("\\_SB.UFS0", {}).get("hid") == "QCOM24A5", "UFS0 HID == QCOM24A5")
    need(bypath.get("\\_SB.SDC2", {}).get("cid") == ["PNP0D40"], "SDC2 _CID == PNP0D40 (Scope augmentation)")
    need(bypath.get("\\_SB.SEN2", {}).get("cid") == ["QCOM146C"], "SEN2 _CID == QCOM146C")
    need(bypath.get("\\_SB.URS0", {}).get("cid") == ["PNP0CA1", "QCOMFFE1"], "URS0 _CID == PNP0CA1,QCOMFFE1")
    need(bypath.get("\\_SB.MMU0", {}).get("hrv") == "0x0001", "MMU0 _HRV == 0x0001")
    need(bypath.get("\\_SB.AMSS.QWLN", {}).get("hid") is None, "QWLN no _HID")
    need(sum(1 for r in records if r["hid"] == "ACPI0007") == 8, "ACPI0007 scopes == 8 (CPU0-7)")
    return fails


def seed_segment():
    """Flip TSC1 HID in tmp DSL copy; True iff flipped copy FAILS dsl_checks."""
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        flipped = DSL.read_text(errors="ignore").replace('"STFT556A"', '"STFT9999"', 1)
        dst = SCRATCH / "a71-merged8.dsl"
        dst.write_text(flipped, encoding="utf-8")
        print(f"seed: flipped STFT556A->STFT9999 in {dst.relative_to(ROOT)}")
        fails = dsl_checks(parse_dsl(dst), {}, label="seed")
        print(f"seed: flipped-copy failures={fails}")
        return len(fails) > 0
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        parent = SCRATCH.parent
        if parent.exists() and not any(parent.iterdir()):
            parent.rmdir()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-only", action="store_true")
    args = ap.parse_args()

    if args.seed_only:
        ok = seed_segment()
        if ok:
            print("SEED-ONLY RESULT: FAIL (expected: flipped STFT9999 must fail TSC1 check)")
            return 1
        print("SEED-ONLY RESULT: PASS (unexpected: flipped copy still passes)")
        return 0

    check(DSL.is_file(), f"merged8 DSL exists: {DSL.relative_to(ROOT)}")
    check('Name (PSUB, "SEC07150")' in DSL.read_text(errors="ignore"), "PSUB SEC07150 present")
    records = parse_dsl(DSL)
    FAILS.extend(dsl_checks(records, {}, label="live"))

    check(VENDOR.is_dir(), "vendor/drivers exists")
    models, sec = inf_census(VENDOR)
    check(len(models) == 110, f"vendor INF total == 110 (got {len(models)})")
    bsp = {k: v for k, v in models.items() if k != "fingertips556a/FingerTipS556A.inf"}
    check(len(bsp) == 109, f"BSP INF (excl fingertips) == 109 (got {len(bsp)})")
    check(models.get("fingertips556a/FingerTipS556A.inf") == ["ACPI\\STFT556A"],
          "fingertips556a on disk binds ACPI\\STFT556A")
    all_acpi = [h for v in models.values() for h in v if h.upper().startswith("ACPI\\")]
    bsp_acpi = [h for v in bsp.values() for h in v if h.upper().startswith("ACPI\\")]
    check(len(all_acpi) == 252, f"ACPI\\\\ Models tokens == 252 (got {len(all_acpi)})")
    check(len({h.upper() for h in all_acpi}) == 158, "distinct ACPI\\\\ Models == 158")
    check(len(bsp_acpi) == 251 and len({h.upper() for h in bsp_acpi}) == 157,
          "BSP109 ACPI\\\\ tokens/distinct == 251/157")
    check(not any("TAS256" in h.upper() for v in models.values() for h in v),
          "TAS256 absent in all 110 vendor INFs (SPK1 external)")
    check(not any("QCOM24A5" in h.upper() or "QCOM2466" in h.upper() for v in models.values() for h in v),
          "QCOM24A5/QCOM2466 absent in vendor (UFS0 external, SDC2 inbox-CID)")

    cats, detail, idx = classify(records, models)
    expect = {"bound-plain": 69, "bound-VEN-SEC": 1, "bound-CID": 2, "bound-REV": 2,
              "SUBSYS-gated-missing": 0, "unbound-no-INF": 12, "external-known": 3, "no-HID": 6}
    for cat, n in sorted(expect.items()):
        check(cats.get(cat, 0) == n, f"join {cat} == {n} (got {cats.get(cat, 0)})")
    check(sum(cats.values()) == 95, "join total == 95 scopes")

    # subtype binders (live lines)
    check(detail.get("\\_SB.BTH0") == "bound-VEN-SEC"
          and "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_SEC07150" in idx, "BTH0 bound-VEN-SEC")
    check(sec.get("Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf") == 1
          and sec.get("Extensions/Bluetooth/qcbtfmuart_ext7150.inf") == 1, "BTH0 SEC counts == 1/1")
    check(detail.get("\\_SB.SEN2") == "bound-CID" and "ACPI\\QCOM146C" in idx, "SEN2 bound-CID QCOM146C")
    check(detail.get("\\_SB.URS0") == "bound-CID" and "ACPI\\QCOMFFE1" in idx, "URS0 bound-CID QCOMFFE1")
    check(detail.get("\\_SB.MMU0") == "bound-REV" and detail.get("\\_SB.MMU1") == "bound-REV"
          and "ACPI\\VEN_QCOM&DEV_1409&REV_0001" in idx
          and sec.get("Drivers/SOC/SMMU/qcsmmu7150.inf") == 0, "MMU0/1 bound-REV, qcsmmu SEC == 0")
    check(detail.get("\\_SB.TSC1") == "external-known", "TSC1 external-known (fingertips on disk)")
    check(detail.get("\\_SB.SPK1") == "external-known" and detail.get("\\_SB.UFS0") == "external-known",
          "SPK1/UFS0 external-known")
    check(sum(sec.values()) == 20 and sum(1 for v in sec.values() if v) == 12,
          "SEC07150 tree-wide == 20 lines / 12 files")
    check(sec.get("Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf") == 1,
          "mcfg_subsys_ext SEC == 1 (live; PILWIN recorded 0)")
    check(sec.get("Extensions/Audio/ACDB/qcacsp7150.inf") == 1
          and sec.get("Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf") == 1,
          "audio ext SEC == 1/1 (AUDWIN patch now in vendor)")

    # PILWIN core+adjacent & AUDWIN audio bound sets (primary verdicts)
    pil = ["\\_SB.PILC", "\\_SB.AMSS", "\\_SB.ADSP", "\\_SB.CDSP", "\\_SB.PDSR",
           "\\_SB.TFTP", "\\_SB.SSDD", "\\_SB.RFS0", "\\_SB.SCM0", "\\_SB.QSM",
           "\\_SB.ARPC", "\\_SB.ARPD", "\\_SB.IPA", "\\_SB.GPS"]
    check(all(detail.get(p) == "bound-plain" for p in pil), "PILWIN 14 bound-plain agree")
    aud = ["\\_SB.AUDS", "\\_SB.ARPD", "\\_SB.ARPC", "\\_SB.ADSP", "\\_SB.QSM", "\\_SB.PILC"]
    check(all(detail.get(p) == "bound-plain" for p in aud), "AUDWIN 6 audio bound-plain agree")
    check(detail.get("\\_SB.SPK1") == "external-known", "AUDWIN SPK1 gap/external agree")

    check(AUDIT.is_file(), "audit exists: acpi/DEVSWEEP-AUDIT.md")
    if AUDIT.is_file():
        at = AUDIT.read_text(errors="ignore")
        for tok in ("95", "89", "72", "bound-plain", "SUBSYS-gated-missing", "external-known"):
            check(tok in at, f"audit token {tok}")

    check(seed_segment(), "seed: flipped STFT9999 tmp DSL copy FAILS checks")

    print(f"RESULT: {'PASS' if not FAILS else 'FAIL'} "
          f"({len(FAILS)} failures, scopes={len(records)}, infs={len(models)}, cats={dict(cats)})")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
