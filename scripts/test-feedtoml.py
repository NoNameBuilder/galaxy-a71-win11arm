#!/usr/bin/env python3
"""FEEDTOML harness: recompute device names from KEPT clone devices.toml,
compare with audit DEVICE-NAMES block (sets + order), assert census tokens.
--seed flips one key name in a tmp/phase-feedtoml/ copy -> must FAIL rc1.
Stdlib only, bounded reads (<=1MB per file)."""
import hashlib, pathlib, re, sys, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDTOML-AUDIT.md"
TOML = pathlib.Path("/home/signalss/a71/UniXNU/devices.toml")
CLONE = pathlib.Path("/home/signalss/a71/UniXNU")
SEED_DIR = ROOT / "tmp" / "phase-feedtoml"
SEED_TOML = SEED_DIR / "devices-seed.toml"
MAX = 1_000_000

EXPECTED = [
    "FEEDTOML_VERDICT=A71-ABSENT",
    "FETCH_ATTEMPT=0",
    "size=192080",
    "lines=5777",
    "410 `[[device]]` tables",
    "schema_version = 2",
    "[[device]]",
    "pass -D DIR (or set UNIXNU_DEVICE)",
    "unixnu: no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards",
    "names containing substring `a71` = []",
    'no `name = "a71"` entry',
    "65ac5fa6d0c370661187770e2a71dbb4209c2104",
    "file_line_hits=4 name_hits=[] any_field_hits=4",
    "file_line_hits=0 name_hits=[] any_field_hits=0",
    "file_line_hits=32 name_hits=[] any_field_hits=32",
    "file_line_hits=2 name_hits=[] any_field_hits=2",
    'revision = "9f07af3b0bb431a01de12ab92f531619a7104083"',
    'revision = "86e64537fa71951f420b0b3ef442455b936e6c71"',
    'revision = "c4c1a3a26cd45f75a718267f5ba77b2bc8ff4415"',
    'soc = "SM7150"',
    'name = "sweet"',
    'repository = "CrackerCat/UniXNU-sweet"',
    'title = "Redmi Note 10 Pro (sweet)"',
    'name = "sweet-zeroninevibedslop"',
    'repository = "zeroninevibedslop/UniXNU-sweet"',
    'title = "Xiaomi Redmi Note 10 Pro (zeroninevibedslop)"',
    "README.md",
    "board.toml",
    "proprietary-files.txt",
    "`__init__.py` (size=90, lines=1): UNIXNU_DEVICE ABSENT, -D ABSENT.",
    "`boot_template.py` (size=12634, lines=263): UNIXNU_DEVICE ABSENT, -D ABSENT.",
    "`bootimg.py` (size=11745, lines=201): UNIXNU_DEVICE ABSENT, -D 2 hit(s).",
    "f'-DFD_BASE={base}'",
    "f'-DREQUIRES_KERNEL_HEADER={int(requires_header)}'",
    "p.add_argument('-D', '--device', metavar='DIR', help='device repository (remembered; or UNIXNU_DEVICE)')",
    "f = sub.add_parser('fetch', parents=[c], help='update module submodules, shallow-fetch git sources and write unixnu.lock')",
    "f.add_argument('names', nargs='*', help='sources to fetch (default: all)')",
    './unixnu defconfig "$DEFCONFIG" -D ../UniXNU-device',
    "./unixnu defconfig <name> -D ../UniXNU-<device>",
    "| `-D DIR` | Device repository. Remembered after the first use. |",
    'The environment variables `UNIXNU_DEVICE`, `UNIXNU_OUT`, `UNIXNU_UEFI`, `UNIXNU_EDK2`, `UNIXNU_KERNELCACHE`, `UNIXNU_DTB`, `UNIXNU_IPSW`, `UNIXNU_UNIQUE_CHIP_ID` and `JOBS` supply the same values.',
    './unixnu fetch -D "$DEVICE_DIR"',
    "7b12379",
    "7b1237932be1c66c85b39ddb702e1473deb1cc3b",
    "FEEDRESTORE3 fetch spec: NONE",
]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def audit_names(text):
    m = re.search(r"DEVICE-NAMES-BEGIN\n(.*?)\nDEVICE-NAMES-END", text, re.S)
    if not m:
        return None
    return re.findall(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", m.group(1))

def verify(toml_path, audit_text):
    fails = []
    if toml_path.stat().st_size > MAX:
        return [f"toml too large: {toml_path.stat().st_size}"]
    try:
        data = tomllib.loads(toml_path.read_text())
    except Exception as e:
        return [f"toml parse fail: {e}"]
    if list(data.keys()) != ["schema_version", "device"]:
        fails.append(f"top keys {list(data.keys())} != ['schema_version','device']")
    devs = data.get("device") or []
    names = [d.get("name") for d in devs if isinstance(d, dict)]
    if len(names) != 410 or len(set(names)) != 410:
        fails.append(f"name count/unique {len(names)}/{len(set(names))} != 410/410")
    # tokens recomputed live
    for tok, exp_names in [("a71", []), ("sm-a715", []), ("a715", []),
                           ("galaxy", []), ("davinci", []), ("surya", [])]:
        got = [n for n in names if tok in str(n).lower()]
        if got != exp_names:
            fails.append(f"live name hits {tok}: {got} != {exp_names}")
    sm7150_names = [d.get("name") for d in devs if str(d.get("soc", "")).lower() == "sm7150"]
    if sm7150_names != ["sweet", "sweet-zeroninevibedslop"]:
        fails.append(f"live SM7150 names {sm7150_names}")
    # audit name block vs toml (set + order)
    an = audit_names(audit_text)
    if an is None:
        fails.append("DEVICE-NAMES block missing in audit")
    else:
        if set(an) != set(names):
            fails.append(f"name SET mismatch audit-only={sorted(set(an)-set(names))[:5]} toml-only={sorted(set(names)-set(an))[:5]}")
        if an != names:
            fails.append("name ORDER mismatch audit block != toml file order")
        if len(an) != 410:
            fails.append(f"audit name count {len(an)} != 410")
    for tok in EXPECTED:
        if tok not in audit_text:
            fails.append(f"audit missing token: {tok[:80]!r}")
    if "FEEDTOML_VERDICT=A71-TOKEN-PRESENT" in audit_text:
        fails.append("audit contains wrong verdict A71-TOKEN-PRESENT")
    # examples/device live names asserted in audit
    ex = CLONE / "examples" / "device"
    if ex.is_dir():
        for n in sorted(x.name for x in ex.iterdir()):
            if n not in audit_text:
                fails.append(f"audit missing examples/device name {n!r}")
    else:
        fails.append("examples/device dir absent live")
    # cli first3 live
    sdir = CLONE / "scripts" / "unixnu"
    py = sorted(x.name for x in sdir.iterdir() if x.is_file() and x.suffix == ".py")[:3] if sdir.is_dir() else []
    if py != ["__init__.py", "boot_template.py", "bootimg.py"]:
        fails.append(f"live cli first3 {py}")
    return fails

def main():
    seed = "--seed" in sys.argv
    audit_text = AUDIT.read_text()
    if AUDIT.stat().st_size > MAX:
        print("FAIL audit too large"); return 1
    if not seed:
        fails = verify(TOML, audit_text)
        if fails:
            for f in fails: print(f"FAIL {f}")
            print("RESULT FAIL"); return 1
        print("PASS names=410 set+order match, verdict A71-ABSENT, tokens ok")
        print("RESULT PASS"); return 0
    # seed: flip one key name in tmp copy only
    before = (sha(AUDIT), sha(TOML))
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    txt = TOML.read_text()
    flipped = txt.replace('name = "sheng"', 'name = "shengseedflip"', 1)
    if flipped == txt:
        print("FAIL seed replace did not change copy"); return 1
    SEED_TOML.write_text(flipped)
    try:
        fails = verify(SEED_TOML, audit_text)
    finally:
        try: SEED_TOML.unlink()
        except FileNotFoundError: pass
        try: SEED_DIR.rmdir()
        except OSError: pass
    after = (sha(AUDIT), sha(TOML))
    if before != after:
        print("FAIL production audit/toml changed during seed"); return 1
    if fails:
        for f in fails[:10]: print(f"SEED-DETECTED {f}")
        print("RESULT FAIL (expected seed rc1)"); return 1
    print("FAIL seed NOT detected (unexpected pass)"); return 1

if __name__ == "__main__":
    sys.exit(main())
