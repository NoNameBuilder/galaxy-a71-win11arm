#!/usr/bin/env python3
"""DisplayReEnablerDxe adjudication harness (lane DG, host-only).

Parses DisplayReEnablerDxe source from a tmp copy under tmp/phase-dispdxe/
(preferred: tmp/phase-dispdxe/copies/... left by the lane; else a fresh
copy made here from the Mu source tree, then removed). If neither the tmp
copy nor the Mu source is locatable, falls back to the embedded fixture
below (labelled FIXTURE-FALLBACK, exit BLOCKED=2) -- fixture constants are
the Stall(1000)/Off/On/LocateProtocol tokens and the empty panel-ID /
register-write sets, identical to the parsed sets asserted here.

Asserts the INERT-BLOAT verdict evidence sets (acpi/DISPDXE-AUDIT.md):
source has no panel-ID constants, no hex/register constants, no MMIO/DSI
writes, exactly Stall(1000) Off->On via gEfiDisplayPowerStateProtocolGuid;
surya packages it (DXE.inc:61/APRIORI.inc:80), pristine a71/a52q do not,
and zero of 27 Samsung pkgs mention it in any Include/*.inc, *.fdf or
*.dsc, while Samsung b4q/gts8p (custom display) and a52q are Windows-OK
in Status.md without it. QcomPkg.dsc.inc:54 builds it for all boards.
Then apply-tests patches/a71pkg-fv-trim-fix.patch (comment-only, zero
INF lines) rc0 on pristine tmp copies of a71 DXE.inc/APRIORI.inc.
--seed increments the sole numeric constant in the parsed tmp-copy text,
Stall(1000)->Stall(1001); harness must FAIL (exit 1).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dispdxe"
SRC_C_REL = "Silicon/Qualcomm/QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.c"
SRC_INF_REL = "Silicon/Qualcomm/QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf"
FILE_GUID = "BB137A47-96F3-4A7B-BFA3-BDBFF9678076"
PWR_GUID = "F352021D-9593-4432-BF04-67B9F3B76008"
EXPECTED_STALL = 1000
FORBIDDEN_SRC = re.compile(
    r"mmio|write32|write64|read32|read64|volatile|mdss_|dsi_|dsiinit|"
    r"panel|nt36672|huaxing|tianma|s6e3fa|ana6705|boe_|timing|0x[0-9a-f]+",
    re.I)
UAE = "\u2705"  # check mark used in Status.md

FIXTURE_C = """// embedded fixture fallback only (tmp copy + Mu source both absent)
Status = gBS->LocateProtocol (&gEfiDisplayPowerStateProtocolGuid, NULL, (VOID *)&mDisplayPowerProtocol);
mDisplayPowerProtocol->SetDisplayPowerState (mDisplayPowerProtocol, EfiDisplayPowerStateOff);
gBS->Stall (1000);
mDisplayPowerProtocol->SetDisplayPowerState (mDisplayPowerProtocol, EfiDisplayPowerStateOn);
"""

fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def env_from_config(key):
    if os.environ.get(key):
        return os.environ[key]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text(errors="ignore").splitlines():
            s = line.strip()
            if s.startswith(key + "="):
                return s.split("=", 1)[1].strip()
    return ""


def resolve_mu_src(arg):
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = env_from_config("MU_SILICIUM_SRC")
    if cfg:
        return Path(cfg), "config/a71.env MU_SILICIUM_SRC"
    return Path("/home/signalss/a71/uefi"), "default /home/signalss/a71/uefi"


def read_mu(mu_src, rel):
    p = mu_src / rel
    if not p.is_file():
        block(f"Mu file missing: {rel}")
        return None
    return p.read_text(errors="ignore")


def line_no(text, needle):
    for i, ln in enumerate(text.splitlines(), 1):
        if needle in ln:
            return i
    return -1


def obtain_source_c(mu_src, args):
    """Return (text, label). Prefers existing lane tmp copy; else fresh
    tmp copy from Mu source (removed by caller); else embedded fixture."""
    tmp_copy = SCRATCH / "copies" / SRC_C_REL
    if tmp_copy.is_file():
        return tmp_copy.read_text(errors="ignore"), "tmp-copy tmp/phase-dispdxe/copies/..."
    src = mu_src / SRC_C_REL
    if src.is_file():
        work = SCRATCH / "harness-src"
        dst = work / SRC_C_REL
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        text = dst.read_text(errors="ignore")
        shutil.rmtree(work, ignore_errors=True)
        return text, "fresh-tmp-copy (copied from Mu source, removed)"
    return FIXTURE_C, "FIXTURE-FALLBACK embedded (tmp copy + Mu source absent)"


def check_source(mu_src, args):
    text, label = obtain_source_c(mu_src, args)
    print(f"source-c origin: {label}")
    if "FIXTURE-FALLBACK" in label:
        block("source fixture fallback used; real tmp-copy/Mu parse unavailable")
    if args.seed:
        new = re.sub(r"Stall\s*\(\s*1000\s*\)", "Stall (1001)", text, count=1)
        print("SEED applied: tmp-copy Stall(1000) -> Stall(1001) (+1, must FAIL)")
        text = new
    stalls = [int(x) for x in re.findall(r"Stall\s*\(\s*(\d+)\s*\)", text)]
    check("source Stall constants == [1000]", stalls == [EXPECTED_STALL], f"got {stalls}")
    off = text.find("EfiDisplayPowerStateOff")
    stall = text.find("Stall")
    on = text.find("EfiDisplayPowerStateOn")
    check("source order LocateProtocol -> Off -> Stall -> On",
          0 <= text.find("LocateProtocol (&gEfiDisplayPowerStateProtocolGuid") < off < stall < on,
          f"off={off} stall={stall} on={on}")
    bad = FORBIDDEN_SRC.findall(text)
    check("source panel-ID/register/hex constant set is empty", not bad,
          f"hits={bad[:6]}" if bad else "no panel/token/hex hits")
    check("source has no Mmio/DSI register writes",
          not re.search(r"Mmio|Write32|Write64|DSI|MDSS", text))
    inf = read_mu(mu_src, SRC_INF_REL) or ""
    check("INF FILE_GUID == BB137A47-96F3-4A7B-BFA3-BDBFF9678076", FILE_GUID in inf)
    check("INF Protocols == DisplayPower only, Depex TRUE",
          "gEfiDisplayPowerStateProtocolGuid" in inf and "[Depex]\n  TRUE" in inf)
    dec = read_mu(mu_src, "Silicon/Qualcomm/QcomPkg/QcomPkg.dec") or ""
    check("QcomPkg.dec defines DisplayPower protocol GUID",
          "0xf352021d" in dec.lower() and "0x9593" in dec.lower())
    hdr = read_mu(mu_src, "Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIDisplayPwr.h") or ""
    check("EFIDisplayPwr.h GUID macro + Off/On states (no panel data)",
          "0xf352021d" in hdr.lower() and "EfiDisplayPowerStateOff" in hdr and "EfiDisplayPowerStateOn" in hdr)
    dscinc = read_mu(mu_src, "Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc") or ""
    check("QcomPkg.dsc.inc:54 builds DisplayReEnablerDxe [Components] for all",
          line_no(dscinc, "QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf") == 54,
          f"line={line_no(dscinc, 'DisplayReEnablerDxe.inf')}")


def check_presence(mu_src):
    surya_dxe = read_mu(mu_src, "Platforms/Xiaomi/suryaPkg/Include/DXE.inc") or ""
    surya_apr = read_mu(mu_src, "Platforms/Xiaomi/suryaPkg/Include/APRIORI.inc") or ""
    check("surya fork: DXE.inc:61 packages it (USE_CUSTOM branch)",
          line_no(surya_dxe, "DisplayReEnablerDxe.inf") == 61,
          f"line={line_no(surya_dxe, 'DisplayReEnablerDxe.inf')}")
    check("surya fork: APRIORI.inc:80 packages it",
          line_no(surya_apr, "DisplayReEnablerDxe.inf") == 80,
          f"line={line_no(surya_apr, 'DisplayReEnablerDxe.inf')}")
    for pkg, rel_dir in (("a71", "Platforms/Samsung/a71Pkg"), ("a52q", "Platforms/Samsung/a52qPkg")):
        for name in ("DXE.inc", "APRIORI.inc"):
            t = read_mu(mu_src, f"{rel_dir}/Include/{name}") or ""
            check(f"pristine {pkg} {name}: DisplayReEnabler absent (no INF line)",
                  "DisplayReEnabler" not in t)
    for pkg, want in (("a71", "1"), ("a52q", "0"), ("surya", "1")):
        rel = {"a71": "Platforms/Samsung/a71Pkg/a71.dsc",
               "a52q": "Platforms/Samsung/a52qPkg/a52q.dsc",
               "surya": "Platforms/Xiaomi/suryaPkg/surya.dsc"}[pkg]
        t = read_mu(mu_src, rel) or ""
        m = re.search(r"USE_CUSTOM_DISPLAY_DRIVER\s*=\s*(\d+)", t)
        check(f"{pkg} USE_CUSTOM_DISPLAY_DRIVER == {want}", bool(m) and m.group(1) == want,
              f"got {m.group(1) if m else 'none'}")
    # All Samsung pkgs: zero mentions in Include/*.inc, *.fdf, *.dsc.
    sroot = mu_src / "Platforms/Samsung"
    pkgs = sorted(p for p in sroot.iterdir() if p.is_dir()) if sroot.is_dir() else []
    check("Samsung pkg count == 27", len(pkgs) == 27, f"got {len(pkgs)}")
    hits = []
    for pkg in pkgs:
        for pat in ("Include/*.inc", "*.fdf", "*.dsc"):
            for f in sorted(pkg.glob(pat)):
                if "DisplayReEnabler" in f.read_text(errors="ignore"):
                    hits.append(str(f.relative_to(mu_src)))
    check("zero Samsung pkgs package DisplayReEnabler (whole vendor scan)", not hits,
          f"hits={hits}" if hits else "0/27 pkgs, 0 files")
    # Status.md: Samsung without it, Windows-OK.
    status = read_mu(mu_src, "Status.md") or ""
    slines = status.splitlines()

    def status_ok(codename):
        for i, ln in enumerate(slines):
            if f"**Codename:** {codename}" in ln:
                win = disp = False
                for j in range(i, min(i + 40, len(slines))):
                    if "| Windows Boot" in slines[j]:
                        win = UAE in slines[j]
                    if re.search(r"\| (Main )?Display", slines[j]):
                        disp = UAE in slines[j]
                return win, disp
        return None, None

    for codename in ("a52q", "b4q", "gts8p"):
        win, disp = status_ok(codename)
        check(f"Status.md {codename}: Windows Boot OK + Display OK without module",
              win is True and disp is True, f"win={win} disp={disp}")
    win, disp = status_ok("b5q")
    check("Status.md b5q control: Windows Boot NOT ok (excluded from success set)",
          win is False, f"win={win} disp={disp}")


def check_a71_displaydxe(mu_src):
    p = mu_src / "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi"
    if not p.is_file():
        block("a71 stock DisplayDxe.efi not locatable; GUID/string asserts skipped")
        return
    data = p.read_bytes()
    guid_bytes = struct.pack("<IHH", 0xF352021D, 0x9593, 0x4432) + bytes(
        [0xBF, 0x04, 0x67, 0xB9, 0xF3, 0xB7, 0x60, 0x08])
    cnt = data.count(guid_bytes)
    check("a71 DisplayDxe.efi contains DisplayPower GUID bytes exactly once",
          cnt == 1, f"count={cnt} size={len(data)}")
    low = data.lower()
    for needle in (b"samsung_panel_power_up", b"panel_boe_amoled_fhd_plus_dsc_cmd.xml",
                   b"ss_dsi_panel_s6e3fa9"):
        check(f"a71 DisplayDxe.efi embeds Samsung panel init string {needle.decode()!r}",
              needle in low)
    dtb = mu_src / "Resources/DTBs/a71.dtb"
    if dtb.is_file():
        blob = dtb.read_bytes().lower()
        check("a71.dtb strings: mdss/dsi nodes present, no panel compatible string",
              blob.count(b"mdss") > 0 and blob.count(b"dsi") > 0 and blob.count(b"panel") == 0,
              f"mdss={blob.count(b'mdss')} dsi={blob.count(b'dsi')} panel={blob.count(b'panel')}")
    else:
        block("a71.dtb not locatable; DT string check skipped")


def check_audit_and_patches(mu_src):
    audit = ROOT / "acpi/DISPDXE-AUDIT.md"
    if not audit.is_file():
        block("acpi/DISPDXE-AUDIT.md missing")
    else:
        t = audit.read_text(errors="ignore")
        for needle in ("INERT-BLOAT", "Reject sync",
                       "CONFIRMED sister-missing packaging gap",
                       "DROP", "Stall (1000)"):
            check(f"audit contains verdict evidence token {needle!r}", needle in t)
    orig = ROOT / "patches/a71pkg-fv-trim.patch"
    if orig.is_file():
        ot = orig.read_text(errors="ignore")
        n = len(re.findall(r"^\+  INF QcomPkg/Drivers/DisplayReEnablerDxe/", ot, re.M))
        check("original fv-trim.patch adds DisplayReEnabler INF x2 (conflict fixture)",
              n == 2, f"count={n}")
    else:
        block("patches/a71pkg-fv-trim.patch missing")
    fix = ROOT / "patches/a71pkg-fv-trim-fix.patch"
    if not fix.is_file():
        block("patches/a71pkg-fv-trim-fix.patch missing")
        return
    ft = fix.read_text(errors="ignore")
    nfix = len(re.findall(r"^\+.*INF QcomPkg/Drivers/DisplayReEnablerDxe/", ft, re.M))
    check("fv-trim-fix.patch adds zero DisplayReEnabler INF lines", nfix == 0, f"count={nfix}")
    work = SCRATCH / "harness-patchtest"
    if work.exists():
        shutil.rmtree(work)
    rels = ("Platforms/Samsung/a71Pkg/Include/DXE.inc",
            "Platforms/Samsung/a71Pkg/Include/APRIORI.inc")
    for rel in rels:
        src = mu_src / rel
        if not src.is_file():
            block(f"pristine {rel} not locatable")
            return
        dst = work / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(work), "-i", str(fix)],
                       capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP fv-trim-fix exit={r.returncode} out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
    check("fv-trim-fix.patch applies rc0 on pristine tmp copies", r.returncode == 0)
    if r.returncode == 0:
        for rel in rels:
            t = (work / rel).read_text(errors="ignore")
            inf_hits = re.findall(r"^\s*INF\s+\S*DisplayReEnabler", t, re.M)
            check(f"patched {Path(rel).name}: no DisplayReEnabler INF, omission comment present",
                  not inf_hits and "intentionally not packaged" in t,
                  f"inf_hits={inf_hits}")
    shutil.rmtree(work, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mu-src", default="")
    ap.add_argument("--seed", action="store_true",
                    help="Stall(1000)->Stall(1001) in parsed tmp-copy text (must FAIL)")
    args = ap.parse_args()
    if os.environ.get("DISPDXE_SEED") == "1":
        args.seed = True
    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (locatable: "
          f"{'yes' if (mu_src / SRC_C_REL).is_file() else 'no'})")
    print("--- DisplayReEnablerDxe source (tmp copy) ---")
    check_source(mu_src, args)
    print("--- surya/a71/a52q/Samsung presence ---")
    check_presence(mu_src)
    print("--- a71 stock DisplayDxe / DTB ---")
    check_a71_displaydxe(mu_src)
    print("--- audit + fv-trim-fix patch ---")
    check_audit_and_patches(mu_src)
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
