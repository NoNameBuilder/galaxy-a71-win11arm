#!/usr/bin/env python3
"""H37: the WinPE BCD patch enables testsigning in both loader objects.

Reads the tracked 16 KiB old-ESP BCD fixture and the patched fixture, runs
scripts/a71-bcd-winpe.py into a scratch file, and checks with reged readback:

  - firmware/BCD-winpe-orig.bin has no testsigning element 16000049 in either
    loader object;
  - the patched output is byte-identical to firmware/BCD-winpe-test.bin and to
    the original old-ESP BCD, and has element 16000049 = hex:01 under both the
    Windows Setup loader {7619dcc9-...} and the Windows loader {7619dcc8-...};
  - patching an already patched hive is idempotent;
  - generating firmware header bytes from the patched fixture works and injects
    exactly 16384 bytes.

Mutants: a short input, an unpatched input passed to --header, a patched hive
with one loader's key missing, and one loader's Element value cleared to 00
must each fail.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = lib.PROJECT
SCRIPT = os.path.join(ROOT, "scripts", "a71-bcd-winpe.py")
ORIG = os.path.join(ROOT, "firmware", "BCD-winpe-orig.bin")
PATCHED = os.path.join(ROOT, "firmware", "BCD-winpe-test.bin")
TMP = os.path.join(ROOT, "tmp", "h37")
SETUP = "{7619dcc9-fafe-11d9-b411-000476eba25f}"
WINDOWS = "{7619dcc8-fafe-11d9-b411-000476eba25f}"
ELEMENT = "16000049"

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def export_elements(hive, obj, out):
    r = subprocess.run(["reged", "-x", hive, "HKEY_LOCAL_MACHINE",
                        "Objects\\%s\\Elements" % obj, out],
                       capture_output=True, text=True)
    text = open(out, encoding="utf-8", errors="replace").read() if os.path.exists(out) else ""
    return r.returncode == 0, text


def element_value(text, element):
    """Return the hex value for Elements\\<element>, or None."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        head = line.strip().lower().rstrip("]")
        if head.endswith("\\elements\\" + element):
            for nxt in lines[i + 1:]:
                st = nxt.strip()
                if st.startswith("["):
                    break
                if st.lower().startswith('"element"=hex:'):
                    return st.split("=hex:", 1)[1].strip().lower()
    return None


def verify_hive(hive):
    fails = []
    for obj in (SETUP, WINDOWS):
        out = os.path.join(TMP, "el-%s.reg" % obj.strip("{}")[:8])
        ok, text = export_elements(hive, obj, out)
        if not ok:
            fails.append("cannot export elements for " + obj)
            continue
        got = element_value(text, ELEMENT)
        if got != "01":
            fails.append("%s element %s = %r, want 01" % (obj, ELEMENT, got))
    return fails


def run_patch(src, dst):
    return subprocess.run([sys.executable, SCRIPT, "--in", src, "--out", dst],
                          capture_output=True, text=True)


def run_header(src, dst):
    return subprocess.run([sys.executable, SCRIPT, "--in", src, "--header", dst],
                          capture_output=True, text=True)


def clear_element(src, dst, obj, value="00"):
    data = open(src, "rb").read()
    open(dst, "wb").write(data)
    reg = os.path.join(TMP, "clear.reg")
    open(reg, "w", encoding="ascii", newline="").write(
        "Windows Registry Editor Version 5.00\r\n\r\n"
        "[HKEY_LOCAL_MACHINE\\BCD00000000\\Objects\\%s\\Elements\\%s]\r\n"
        '"Element"=hex:%s\r\n\r\n' % (obj, ELEMENT, value))
    subprocess.run(["reged", "-C", "-I", dst, "HKEY_LOCAL_MACHINE\\BCD00000000", reg],
                   capture_output=True, text=True)


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    try:
        orig = open(ORIG, "rb").read()
        patched = open(PATCHED, "rb").read()
        check(len(orig) == 16384 and orig[:4] == b"regf", "orig fixture is a 16 KiB BCD hive")
        check(len(patched) == 16384 and patched[:4] == b"regf", "patched fixture is a 16 KiB BCD hive")
        check(ELEMENT.encode("ascii") not in orig, "orig fixture has no testsigning element")
        check(verify_hive(ORIG), "orig fixture fails the testsigning readback")
        check(not verify_hive(PATCHED), "patched fixture has element 16000049=01 in both loaders")
        ok_count = all(export_elements(PATCHED, obj, os.path.join(TMP, "c.reg")) and
                       open(os.path.join(TMP, "c.reg"), encoding="utf-8",
                            errors="replace").read().count("\\Elements\\" + ELEMENT) == 1
                       for obj in (SETUP, WINDOWS))
        check(ok_count, "each loader object carries exactly one 16000049 element")

        out = os.path.join(TMP, "patched.bin")
        r = run_patch(ORIG, out)
        check(r.returncode == 0 and os.path.isfile(out), "patch script succeeds", r.stderr[-200:])
        if r.returncode == 0 and os.path.isfile(out):
            check(open(out, "rb").read() == patched, "patched output equals tracked fixture")
            check(not verify_hive(out), "patched output reads back 01 in both loaders")
        again = os.path.join(TMP, "again.bin")
        r = run_patch(PATCHED, again)
        check(r.returncode == 0 and os.path.isfile(again) and
              open(again, "rb").read() == patched, "patch is idempotent on a patched hive")
        hdr = os.path.join(TMP, "BcdWinPe.h")
        r = run_header(PATCHED, hdr)
        ht = open(hdr, encoding="ascii").read() if os.path.exists(hdr) else ""
        check(r.returncode == 0 and "A71_BCD_WINPE_BYTES  16384u" in ht and
              "0x72, 0x65, 0x67, 0x66" in ht, "header generator emits the 16 KiB fixture")

        # Mutants that must fail, through the real script or the readback.
        short = os.path.join(TMP, "short.bin")
        open(short, "wb").write(orig[:16000])
        check(run_patch(short, os.path.join(TMP, "short-out.bin")).returncode != 0,
              "M1 a short hive is rejected")
        check(run_header(ORIG, os.path.join(TMP, "bad.h")).returncode != 0,
              "M2 an unpatched hive is rejected by --header")
        one = os.path.join(TMP, "one.bin")
        open(one, "wb").write(patched.replace(ELEMENT.encode("ascii"),
                                              b"16000048", 1))
        check(run_header(one, os.path.join(TMP, "one.h")).returncode != 0,
              "M3 a hive with only one patched loader is rejected by --header")
        check(bool(verify_hive(one)), "M3b the readback rejects one patched loader")
        zero = os.path.join(TMP, "zero.bin")
        clear_element(PATCHED, zero, SETUP, "00")
        check(bool(verify_hive(zero)), "M4 an element value 00 is rejected")
        zero2 = os.path.join(TMP, "zero2.bin")
        clear_element(PATCHED, zero2, WINDOWS, "ff")
        check(bool(verify_hive(zero2)), "M5 an element value ff is rejected")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

    if FAILS:
        print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
        for name, detail in FAILS:
            print("FAIL %s %s" % (name, detail))
        return 1
    print("PASS H37: %d checks on the WinPE BCD testsigning patch" % PASS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
