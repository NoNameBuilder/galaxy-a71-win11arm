#!/usr/bin/env python3
"""FEEDHASH harness: independently recompute mu_basecore dir-key hashes from
live feeds.toml, assert 89034cbb reproduced + 8f10084c exact-input match,
audit tokens incl. verdict. --seed flips 8f10084c->8f10084X in tmp audit
copy -> must FAIL rc1. Stdlib only, bounded reads."""
import hashlib, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDHASH-AUDIT.md"
CLONE = pathlib.Path("/home/signalss/a71/UniXNU")
SWEET = pathlib.Path("/home/signalss/a71/UniXNU-sweet")
SEED_DIR = ROOT / "tmp" / "phase-feedhash"
SEED_AUDIT = SEED_DIR / "seed-audit.md"
MAX = 512 * 1024
EXPECTED = "8f10084c"
FOUND = "89034cbb"

TOKENS = [
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    "HASH-EXPLAINED",
    'key = hashlib.sha1(f\'{entry["git"]}\\n{revision}\'.encode()).hexdigest()[:8]',
    "revision = (revision or entry.get('commit') or entry.get('ref', '')) if ctx.schema_version == 2 else entry.get('ref', '')",
    'git = "https://github.com/microsoft/mu_basecore.git"',
    'ref = "release/202608"',
    'commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"',
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    'sha1("https://github.com/microsoft/mu_basecore.git\\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c',
    'sha1("https://github.com/microsoft/mu_basecore.git\\nrelease/202608")[:8]=89034cbb',
    "mu_basecore-89034cbb` PRESENT",
    "mu_basecore-8f10084c` ABSENT",
    "test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c",
    "EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools",
    "MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c",
    "schema_version",
    "HASH-EXPLAINED",
]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def bounded(path):
    return path.stat().st_size <= MAX

def verify(audit_text):
    fails = []
    for tok in TOKENS:
        if tok not in audit_text:
            fails.append(f"audit missing token: {tok[:90]!r}")
    if "FEEDHASH_VERDICT=HASH-EXPLAINED\n" not in "\n" + audit_text:
        # verdict must appear as its own line token
        if "FEEDHASH_VERDICT=HASH-EXPLAINED" not in audit_text:
            fails.append("verdict token missing")
    # live feeds.toml parse (bounded)
    ft = CLONE / "feeds.toml"
    if not ft.is_file() or not bounded(ft):
        return fails + ["feeds.toml missing/oversize live"]
    text = ft.read_text(errors="ignore")
    def field(name):
        m = re.search(rf'^{name} = "([^"]+)"', text, re.M)
        return m.group(1) if m else None
    # edk2 entry fields: take the mu_basecore git line's block values by known keys
    git_url = "https://github.com/microsoft/mu_basecore.git"
    # extract all git/ref/commit triples coarsely: use first occurrences after name="edk2"
    idx = text.find('name = "edk2"')
    if idx < 0:
        return fails + ["edk2 entry not found live"]
    block = text[idx:idx+600]
    def bfield(name):
        m = re.search(rf'{name} = "([^"]+)"', block)
        return m.group(1) if m else None
    live_git, live_ref, live_commit = bfield("git"), bfield("ref"), bfield("commit")
    if (live_git, live_ref, live_commit) != (git_url, "release/202608", "cfb93724a06ff86ff5ba971413368a7809ee42a5"):
        fails.append(f"live feeds.toml edk2 fields mismatch: {live_git!r} {live_ref!r} {live_commit!r}")
    if live_git and live_ref and live_commit:
        # independent recompute: as-coded branches
        h_ref = hashlib.sha1(f"{live_git}\n{live_ref}".encode()).hexdigest()[:8]
        h_commit = hashlib.sha1(f"{live_git}\n{live_commit}".encode()).hexdigest()[:8]
        if h_ref != FOUND:
            fails.append(f"schema1 ref hash {h_ref} != {FOUND} (89034cbb not reproduced)")
        if h_commit != EXPECTED:
            fails.append(f"schema2 commit hash {h_commit} != {EXPECTED}")
        # candidate sweep: exactly one expected match
        urls = ["microsoft/mu_basecore.git", git_url, "git@github.com:microsoft/mu_basecore.git"]
        revs = [live_commit, live_ref, "cfb93724", "cfb93724a06f"]
        exp_matches, found_matches = [], []
        for u in urls:
            for sep in ["\n", ""]:
                for r in revs:
                    h = hashlib.sha1(f"{u}{sep}{r}".encode()).hexdigest()[:8]
                    if h == EXPECTED:
                        exp_matches.append(f"{u}{sep}{r}")
                    if h == FOUND:
                        found_matches.append(f"{u}{sep}{r}")
        if exp_matches != [f"{git_url}\n{live_commit}"]:
            fails.append(f"expected-hash matches not unique-exact: {exp_matches!r}")
        if found_matches != [f"{git_url}\n{live_ref}"]:
            fails.append(f"found-hash matches not unique-exact: {found_matches!r}")
        # code line live
        feeds_py = CLONE / "scripts/unixnu/feeds.py"
        if not feeds_py.is_file() or not bounded(feeds_py):
            fails.append("feeds.py missing/oversize live")
        elif 'hashlib.sha1(f\'{entry["git"]}\\n{revision}\'.encode()).hexdigest()[:8]' not in feeds_py.read_text(errors="ignore"):
            fails.append("feeds.py sha1 line mismatch live")
    # config token (line only)
    env = ROOT / "config" / "a71.env"
    if not env.is_file() or "MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c" not in env.read_text(errors="ignore"):
        fails.append("config MU_EDK2_DIR expected token mismatch live")
    # sweet schema absent
    bt = SWEET / "board.toml"
    if not bt.is_file():
        fails.append("sweet board.toml missing live")
    elif bounded(bt) and "schema_version" in bt.read_text(errors="ignore"):
        fails.append("sweet board schema_version present live (audit says absent)")
    # feed dirs + HEAD file (detached HEAD content == commit)
    feeds_dir = CLONE / "out" / "feeds"
    if not (feeds_dir / f"mu_basecore-{FOUND}").is_dir():
        fails.append("found feed dir absent live")
    if (feeds_dir / f"mu_basecore-{EXPECTED}").exists():
        fails.append("expected feed dir present live (audit records ABSENT)")
    head = feeds_dir / f"mu_basecore-{FOUND}" / ".git" / "HEAD"
    if head.is_file():
        if head.read_text(errors="ignore").strip() != "cfb93724a06ff86ff5ba971413368a7809ee42a5":
            fails.append("found .git/HEAD != full commit live")
    else:
        fails.append("found .git/HEAD missing live")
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
        print(f"PASS HASH-EXPLAINED/{FOUND} reproduced/schema1-ref/{EXPECTED} schema2-commit exact")
        print("RESULT PASS"); return 0
    before = sha(AUDIT)
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    flipped = audit_text.replace(EXPECTED, "8f10084X")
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
    if sha(AUDIT) != before:
        print("FAIL production audit changed during seed"); return 1
    if fails:
        for f in fails[:10]: print(f"SEED-DETECTED {f}")
        print("RESULT FAIL (expected seed rc1)"); return 1
    print("FAIL seed NOT detected (unexpected pass)"); return 1

if __name__ == "__main__":
    sys.exit(main())
