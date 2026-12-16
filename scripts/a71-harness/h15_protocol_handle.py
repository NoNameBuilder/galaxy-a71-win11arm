"""H15: LocateDevicePath() hands back a handle, never a protocol interface.

BootFromLun0() finds esp and win by their full device paths. The third argument
of gBS->LocateDevicePath() is an EFI_HANDLE, so a protocol method called on it
reads DxeCore's handle database node as if it were the protocol:

    IHANDLE              EFI_SIMPLE_FILE_SYSTEM_PROTOCOL
    Signature       ->   Revision
    AllHandles.Flink ->  OpenVolume      <-- a heap pointer, called as code

That is the crash seen on the phone: "Synchronous Exception at
0x0000000083916720" right after the "13 wp" mark, when BootCheckImage() called
Fs->OpenVolume() on the handle. This harness pins the rule for every handle that
a LocateDevicePath() call returns:

  - the handle is never used as "<handle>->Method(";
  - the SimpleFileSystem interface comes from gBS->HandleProtocol() on it;
  - BootCheckImage() gets that interface, FileDevicePath() gets the handle
    (DevicePathLib wants a device handle).

--self-test puts each mistake back into a copy of the source and requires the
harness to reject it.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

SOURCE = os.path.join(lib.PKG, "Library/DeviceBootManagerLib/WinBoot.h")


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def locate_handles(text):
    """Variables that receive the OUT handle of a LocateDevicePath() call."""
    found = []
    for m in re.finditer(r"gBS->LocateDevicePath\s*\(([^;]*?)\)\s*;", text, re.S):
        args = [a.strip() for a in m.group(1).split(",")]
        if len(args) != 3:
            continue
        last = args[2]
        if not last.startswith("&"):
            continue
        found.append((last[1:].strip(), m.end()))
    return found


def check_text(text):
    fails = []
    handles = locate_handles(text)
    if len(handles) != 2:
        fails.append("expected 2 LocateDevicePath() calls, found %d" % len(handles))
        return fails

    names = set()
    for name, _end in handles:
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            fails.append("LocateDevicePath out argument %r is not a plain variable" % name)
            continue
        names.add(name)
        # the handle may be passed on as a handle, but never dereferenced as a protocol
        for m in re.finditer(r"\b%s\s*->" % re.escape(name), text):
            line = text.count("\n", 0, m.start()) + 1
            fails.append("%s is used as a protocol on line %d (%s->)" % (name, line, name))

    # interfaces obtained with gBS->HandleProtocol() on such a handle
    resolved = set()
    for m in re.finditer(r"gBS->HandleProtocol\s*\(\s*([A-Za-z_][A-Za-z0-9_]*)\s*,\s*&gEfiSimpleFileSystemProtocolGuid\s*,"
                         r"\s*\(VOID\s*\*\*\s*\)\s*&([A-Za-z_][A-Za-z0-9_]*)\s*\)", text):
        if m.group(1) in names:
            resolved.add(m.group(2))
    if not resolved:
        fails.append("the SimpleFileSystem interface is never taken from a resolved handle")

    # the interface the file calls use comes from the handle; the image path comes from the handle itself
    images = re.findall(r"BootCheckImage\s*\(\s*([A-Za-z_][A-Za-z0-9_]*)\s*,", text)
    if not images:
        fails.append("BootCheckImage() is never called")
    for arg in images:
        if arg not in resolved:
            fails.append("BootCheckImage() gets %r, which is not a file system interface from HandleProtocol()" % arg)

    for arg in re.findall(r"FileDevicePath\s*\(\s*([A-Za-z_][A-Za-z0-9_]*)\s*,", text):
        if arg not in names:
            fails.append("FileDevicePath() gets %r, which is not a device handle from LocateDevicePath()" % arg)
    return fails


def run(override=None):
    text = override if override is not None else read(SOURCE)
    return check_text(text)


def main():
    fails = run()
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H15: LocateDevicePath handles are resolved, never called as protocols")

    if "--self-test" in sys.argv:
        real = read(SOURCE)
        bad = 0
        cases = [
            ("protocol passed where the handle belongs",
             real.replace("BootCheckImage (EspFs,", "BootCheckImage (Fs,", 1)),
            ("method called on the handle",
             real.replace("  Status = gBS->HandleProtocol (Fs, &gEfiSimpleFileSystemProtocolGuid, (VOID **)&EspFs);",
                          "  Status = Fs->OpenVolume (Fs, &Root);", 1)),
            ("interface never taken from the handle",
             real.replace("  Status = gBS->HandleProtocol (Fs, &gEfiSimpleFileSystemProtocolGuid, (VOID **)&EspFs);",
                          "", 1)),
            ("interface passed where the handle belongs",
             real.replace("FileDevicePath (Fs,", "FileDevicePath (EspFs,", 1)),
        ]
        for name, text in cases:
            if text == real:
                print("SELF-TEST FAIL: mutant '%s' did not change the source" % name)
                bad += 1
                continue
            if not run(text):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(cases) - bad, len(cases)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
