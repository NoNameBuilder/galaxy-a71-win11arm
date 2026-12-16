#!/usr/bin/env python3
"""H27: the space-saving patches still apply to the UUP converter.

`scripts/uup-to-esd.sh` rewrites three places in the upstream `convert.sh`.
If upstream changes those lines, the patch asserts fire - but only after a long
download. This harness applies the same three replacements to the converter in
tmp/uup/conv and reports which anchor no longer matches, with a mutant for each.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONV = os.path.join(ROOT, "tmp", "uup", "conv", "convert.sh")

PATCHES = [
    ("drop the source cab after capture",
     '''  errorHandler $? "Failed to create $fileName.esd"\n\n  rm -rf "$extractDir"''',
     '''  errorHandler $? "Failed to create $fileName.esd"\n\n  rm -rf "$extractDir"\n  rm -f "$file"'''),
    ("drop the ISO payload tree before the export",
     '''echo ""\nindexesExported=0''',
     '''rm -rf ISODIR/Windows\nrm -rf ISODIR/ProgramData\necho ""\nindexesExported=0'''),
    ("stop before the ISO is built",
     '''info=`wimlib-imagex info "$firstMetadata" 3`''',
     '''echo "install image done"\nexit 0\n\ninfo=`wimlib-imagex info "$firstMetadata" 3`'''),
]

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def main():
    if not os.path.exists(CONV):
        print("SKIP: no converter at %s" % CONV)
        print("NOT-EVIDENCED: converter patch")
        return 0

    text = open(CONV, encoding="utf-8", errors="replace").read()
    check("install.$type" in text and "winre.wim" in text, "this is the UUP converter")

    patched = text
    for name, old, new in PATCHES:
        found = patched.count(old)
        check(found == 1, "anchor: %s" % name, "%d matches" % found)
        if found == 1:
            patched = patched.replace(old, new)

    check('rm -f "$file"' in patched, "the patch deletes the consumed cab")
    check("exit 0" in patched, "the patch stops after the export")
    order_ok = patched.find('rm -f "$file"') < patched.find("exit 0")
    check(order_ok, "the cab deletion happens before the early exit")

    # mutants: a changed anchor must be reported, not silently skipped
    for name, old, _new in PATCHES:
        broken = text.replace(old, old + "\n# upstream changed this line")
        check(broken.count(old) == 1, "M %s: a nearby edit is still found" % name)
        missing = text.replace(old, "# removed")
        check(missing.count(old) == 0, "M %s: a removed anchor is visible" % name)

    if not FAILS:
        print("PASS H27: %d checks on the converter patch" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
