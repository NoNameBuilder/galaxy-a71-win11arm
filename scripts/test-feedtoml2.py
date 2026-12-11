#!/usr/bin/env python3
"""FEEDTOML2 harness: static live recompute (410 census, sweet entry, edk2 pin,
_clone_dir sha1, mu_basecore census, quoted lines) vs FEEDTOML2-AUDIT.md.
--seed flips verdict word in a tmp audit copy -> must FAIL rc1.
Stdlib only, bounded reads (<=512KB/file), no tool execution/imports."""
import hashlib, pathlib, sys, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDTOML2-AUDIT.md"
CLONE = pathlib.Path("/home/signalss/a71/UniXNU")
SEED_DIR = ROOT / "tmp" / "phase-feedtoml2"
SEED_AUDIT = SEED_DIR / "audit-seed.md"
MAX = 512 * 1024
HEAD = "7b1237932be1c66c85b39ddb702e1473deb1cc3b"
EDK2_GIT = "https://github.com/microsoft/mu_basecore.git"
EDK2_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
EXPECTED_MU = {
    ("scripts/unixnu/cli.py", 30),
    ("scripts/unixnu/firmware.py", 36),
    ("scripts/unixnu/package.py", 22),
    ("scripts/unixnu/package.py", 24),
    ("scripts/unixnu/ramdisk.py", 23),
}
TOKENS = [
    "FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED",
    "FETCH_ATTEMPT=0",
    "410",
    "sweet",
    "sha1(",
    "8f10084c",
    "mu_basecore-8f10084c",
    EDK2_COMMIT,
    EDK2_GIT,
    "p.add_argument('-D', '--device', metavar='DIR', help='device repository (remembered; or UNIXNU_DEVICE)')",
    "device = args.device or os.environ.get('UNIXNU_DEVICE') or state.get('device')",
    "no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards",
    "has no board.toml",
    "def cmd_fetch(ctx):",
    "sources[(kind, name)] = entry",
    "key = hashlib.sha1(f'{entry[\"git\"]}\\n{revision}'.encode()).hexdigest()[:8]",
    "return ctx.feeds_dir / f'{Path(entry[\"git\"]).stem}-{key}'",
    'name = "edk2"',
    'repository = "CrackerCat/UniXNU-sweet"',
    'revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"',
    'soc = "SM7150"',
    "from unixnu.cli import main",
    HEAD,
    './unixnu fetch -D "$DEVICE_DIR"',
    "./unixnu defconfig <name> -D ../UniXNU-<device>",
    "./unixnu fetch -D ../UniXNU-sweet",
    "FEED_GENFDS_FFS_OK",
    "FEED_GENFDS_SECTION_OK",
    "Trying to apply common rule",
    "Packing binaries from inf file",
    "is not same with file type",
    "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py",
    "scripts/unixnu/cli.py:30",
    "scripts/unixnu/firmware.py:36",
    "scripts/unixnu/package.py:22",
    "scripts/unixnu/package.py:24",
    "scripts/unixnu/ramdisk.py:23",
]

def read(rel):
    p = CLONE / rel
    if p.stat().st_size > MAX:
        raise ValueError(f"{rel} too large {p.stat().st_size}")
    return p.read_text(errors="ignore")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(audit_text):
    fails = []
    for tok in TOKENS:
        if tok not in audit_text:
            fails.append(f"audit missing token: {tok[:90]!r}")
    if "DEVICE-INDEPENDENT-FEEDX" in audit_text:
        fails.append("audit contains seeded verdict DEVICE-INDEPENDENT-FEEDX")
    if audit_text.count("DEVICE-INDEPENDENT-FEED") < 2:
        fails.append("verdict word DEVICE-INDEPENDENT-FEED count <2")
    # devices.toml census + sweet (410 names token, sweet token)
    try:
        devs = tomllib.loads(read("devices.toml"))["device"]
    except Exception as e:
        return fails + [f"devices.toml parse fail: {e}"]
    names = [d.get("name") for d in devs]
    if len(names) != 410 or len(set(names)) != 410:
        fails.append(f"device count {len(names)}/{len(set(names))} != 410/410")
    if [n for n in names if "a71" in str(n).lower()]:
        fails.append("a71 name present live")
    sm = [d["name"] for d in devs if str(d.get("soc", "")).lower() == "sm7150"]
    if sm != ["sweet", "sweet-zeroninevibedslop"]:
        fails.append(f"SM7150 names {sm}")
    sweet = next((d for d in devs if d.get("name") == "sweet"), None)
    if not sweet or sweet.get("repository") != "CrackerCat/UniXNU-sweet" \
            or sweet.get("revision") != "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e" \
            or sweet.get("soc") != "SM7150" or sweet.get("board") != "sweet":
        fails.append(f"sweet entry mismatch {sweet}")
    if sweet and "mu_basecore" in str(sweet).lower():
        fails.append("sweet entry references mu_basecore live")
    # root feeds.toml edk2 pin + clone-dir hash
    try:
        srcs = tomllib.loads(read("feeds.toml"))["source"]
    except Exception as e:
        return fails + [f"feeds.toml parse fail: {e}"]
    edk2 = next((s for s in srcs if s.get("name") == "edk2"), None)
    if not edk2 or edk2.get("git") != EDK2_GIT or edk2.get("commit") != EDK2_COMMIT:
        fails.append(f"edk2 entry mismatch {edk2}")
    key = hashlib.sha1(f"{EDK2_GIT}\n{EDK2_COMMIT}".encode()).hexdigest()[:8]
    if key != "8f10084c":
        fails.append(f"_clone_dir key {key} != 8f10084c")
    # cli/tool bounded set: cli* listdir + mu_basecore census + devices.toml absence
    sdir = CLONE / "scripts" / "unixnu"
    py = sorted(p for p in sdir.iterdir() if p.is_file() and p.suffix == ".py")
    cli_star = sorted(p.name for p in py if p.name.startswith("cli"))
    if cli_star != ["cli.py"] or len(py) != 30:
        fails.append(f"cli*={cli_star} py_count={len(py)} != ['cli.py']/30")
    mu_hits = set()
    devtoml_hits = 0
    for p in py + [CLONE / "unixnu"]:
        rel = str(p.relative_to(CLONE))
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            if "mu_basecore" in line.lower():
                mu_hits.add((rel, i))
            if "devices.toml" in line:
                devtoml_hits += 1
    if mu_hits != EXPECTED_MU:
        fails.append(f"mu_basecore census {sorted(mu_hits)} != {sorted(EXPECTED_MU)}")
    if devtoml_hits != 0:
        fails.append(f"devices.toml hits in scripts/unixnu/*.py+unixnu = {devtoml_hits} != 0")
    # quoted clone lines live
    if "p.add_argument('-D', '--device'" not in read("scripts/unixnu/cli.py"):
        fails.append("cli.py -D line missing live")
    if "os.environ.get('UNIXNU_DEVICE')" not in read("scripts/unixnu/config.py"):
        fails.append("config.py UNIXNU_DEVICE line missing live")
    if "hashlib.sha1" not in read("scripts/unixnu/feeds.py") or "_clone_dir" not in read("scripts/unixnu/feeds.py"):
        fails.append("feeds.py _clone_dir/sha1 missing live")
    for rel, needle in [("docs/porting/migration.md", './unixnu fetch -D "$DEVICE_DIR"'),
                        ("docs/building.md", "./unixnu defconfig <name> -D ../UniXNU-<device>")]:
        if needle not in read(rel):
            fails.append(f"docs token missing live {rel}: {needle}")
    # HEAD via python read of ref file
    ref = (CLONE / ".git/HEAD").read_text().strip().split(": ", 1)[-1]
    head = (CLONE / ".git" / ref).read_text().strip() if (CLONE / ".git" / ref).is_file() else ""
    if head != HEAD:
        fails.append(f"HEAD {head} != {HEAD}")
    return fails

def main():
    seed = "--seed" in sys.argv
    if AUDIT.stat().st_size > MAX:
        print("FAIL audit too large"); return 1
    audit_text = AUDIT.read_text()
    if not seed:
        fails = verify(audit_text)
        if fails:
            for f in fails: print(f"FAIL {f}")
            print("RESULT FAIL"); return 1
        print("PASS devices=410/verdict DEVICE-INDEPENDENT-FEED/mu_basecore-8f10084c hash+census ok")
        print("RESULT PASS"); return 0
    before = (sha(AUDIT), sha(CLONE / "devices.toml"), sha(CLONE / "feeds.toml"))
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    flipped = audit_text.replace("DEVICE-INDEPENDENT-FEED", "DEVICE-INDEPENDENT-FEEDX", 1)
    if flipped == audit_text:
        print("FAIL seed replace did not change copy"); return 1
    SEED_AUDIT.write_text(flipped)
    try:
        fails = verify(SEED_AUDIT.read_text())
    finally:
        try: SEED_AUDIT.unlink()
        except FileNotFoundError: pass
        try: SEED_DIR.rmdir()
        except OSError: pass
    after = (sha(AUDIT), sha(CLONE / "devices.toml"), sha(CLONE / "feeds.toml"))
    if before != after:
        print("FAIL production audit/clone tomls changed during seed"); return 1
    if fails:
        for f in fails[:10]: print(f"SEED-DETECTED {f}")
        print("RESULT FAIL (expected seed rc1)"); return 1
    print("FAIL seed NOT detected (unexpected pass)"); return 1

if __name__ == "__main__":
    sys.exit(main())
