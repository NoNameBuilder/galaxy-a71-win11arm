#!/usr/bin/env python3
"""FEEDRESTORE6 harness: stdlib, bounded python reads (<=512KB/file)."""
import hashlib, os, pathlib, re, shutil, sys

PROJ = pathlib.Path('/home/signalss/galaxy-a71-win11arm')
AUDIT = PROJ / 'FEEDRESTORE6-AUDIT.md'
BOARD = pathlib.Path('/home/signalss/a71/UniXNU-sweet/board.toml')
CLONE = pathlib.Path('/home/signalss/a71/UniXNU')
SENT = pathlib.Path('/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw')
FEEDS = CLONE / 'out/feeds'
SCRATCH = PROJ / 'tmp/phase-feedrestore6'

BOARD_SHA = 'c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c'
REVERT_SHA = 'e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191'
SENT_SHA = '2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd'
COMMIT = 'cfb93724a06ff86ff5ba971413368a7809ee42a5'
VERDICT = 'STOP-NEGATIVE-P1-NOT-UNIQUE'

TOKENS = [
    'FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE',
    'BOARD_EDIT=0',
    'FETCH_ATTEMPT=0',
    BOARD_SHA,
    REVERT_SHA,
    '2055ecdee465e3e4',
    SENT_SHA,
    'mu_basecore-8f10084c',
    'soc_source = "sm8550"',
    'soc_source = "mychip"',
    'os_profile = "ipados-17.7.11-21H461"',
    'os_profile = "<selected OS profile>"',
    'ipados-27.0.1-24A446',
    'SM7150 census hits=10',
    'schema_version = 2 requires [board] soc_source and os_profile',
    'name = "sweet"',
    'soc = "SM7150"',
]

def bounded_files():
    files = []
    def walk_root(root):
        if not root.exists():
            return
        for dirpath, dirnames, filenames in os.walk(root):
            rel_dir = pathlib.Path(dirpath).relative_to(root)
            depth = len(rel_dir.parts) if str(rel_dir) != '.' else 0
            if depth > 3:
                dirnames[:] = []
                continue
            dirnames[:] = sorted(d for d in dirnames if not d.startswith('.'))
            if depth == 3:
                dirnames[:] = []
            for fn in sorted(filenames):
                fp = pathlib.Path(dirpath) / fn
                if fp.suffix.lower() in {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip', '.gz', '.bin', '.a', '.o', '.so', '.dylib'}:
                    continue
                if fp.stat().st_size > 512 * 1024:
                    continue
                files.append(fp)
    walk_root(CLONE / 'docs')
    walk_root(CLONE / 'examples')
    files += sorted((CLONE / 'scripts/unixnu').glob('*.py'))
    files.append(CLONE / 'unixnu')
    return files

def verify(audit_path):
    fails = []
    def chk(cond, msg):
        print(('PASS ' if cond else 'FAIL ') + msg)
        if not cond:
            fails.append(msg)
    # audit tokens
    atxt = audit_path.read_bytes().decode('utf-8', 'ignore') if audit_path.exists() else ''
    for t in TOKENS:
        chk(t in atxt, f'audit token {t!r}')
    # board live
    data = BOARD.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    txt = data.decode('utf-8', 'ignore')
    chk(sha == REVERT_SHA, f'board sha256 == {REVERT_SHA[:8]} (got {sha[:8]}, size {len(data)})')
    chk(len(data) == 972, 'board size 972')
    lines = txt.splitlines()
    chk(sum(1 for l in lines if l.strip() == 'schema_version = 2') == 0, 'board schema_version=2 count 0')
    chk('soc_source' not in txt, 'board soc_source absent')
    chk('os_profile' not in txt, 'board os_profile absent (note: placeholder path strings in audit only)')
    chk('name = "sweet"' in txt and 'soc = "SM7150"' in txt, 'board sweet/SM7150 lines')
    # revert reconstruction
    kept = [l for l in lines if l.strip() != 'schema_version = 2']
    recon = ('\n'.join(kept) + '\n').encode()
    chk(hashlib.sha256(recon).hexdigest() == REVERT_SHA and len(recon) == 972,
        'revert reconstruction sha/size e2485a67/972')
    # disk
    free = shutil.disk_usage('/home/signalss/a71').free
    chk(free >= 2000000000, f'disk free {free} >= 2000000000')
    # sentinel
    ssha = hashlib.sha256(SENT.read_bytes()).hexdigest() if SENT.exists() else ''
    chk(ssha == SENT_SHA, f'sentinel sha256 prefix {ssha[:16]}')
    # feeds / found / expected
    chk((FEEDS / 'mu_basecore-8f10084c').exists(), 'mu_basecore-8f10084c PRESENT')
    found = FEEDS / 'mu_basecore-89034cbb'
    chk(found.exists(), 'mu_basecore-89034cbb present')
    head = (found / '.git/HEAD').read_text().strip() if (found / '.git/HEAD').exists() else ''
    chk(head == COMMIT, f'found HEAD == {COMMIT[:12]} (got {head[:12]})')
    chk((found / 'BaseTools/Source/C/bin/GenFw').exists() and (found / 'BaseTools/Source/C/bin/GenFw').stat().st_size == 335784, 'found GenFw bin PRESENT 335784B')
    wrp = found / 'BaseTools/BinWrappers/PosixLike/GenFw'
    chk(wrp.exists() and wrp.stat().st_size == 43, 'found GenFw wrapper present 43B')
    for rel, token in [
        ('BaseTools/Source/Python/GenFds/FfsInfStatement.py', 'Trying to apply common rule'),
        ('BaseTools/Source/Python/GenFds/FfsInfStatement.py', 'Packing binaries from inf file'),
        ('BaseTools/Source/Python/GenFds/Section.py', 'is not same with file type'),
    ]:
        fp = found / rel
        ok = fp.exists() and fp.stat().st_size <= 512 * 1024 and token in fp.read_bytes().decode('utf-8', 'ignore')
        chk(ok, f'Gate3A found token {token!r} in {rel}')
    # P1 bounded recomputation
    files = bounded_files()
    soc_vals, os_vals = set(), set()
    sm_lines = 0
    sm_bad = 0
    pat_soc = re.compile(r'soc_source\s*=\s*"([^"]+)"')
    pat_os = re.compile(r'os_profile\s*=\s*"([^"]+)"')
    pat_sm = re.compile(r'SM7150|sm7150')
    for fp in files:
        try:
            t = fp.read_bytes().decode('utf-8', 'ignore')
        except Exception:
            continue
        for m in pat_soc.finditer(t):
            soc_vals.add(m.group(1))
        for m in pat_os.finditer(t):
            os_vals.add(m.group(1))
        for line in t.splitlines():
            if pat_sm.search(line):
                sm_lines += 1
                if 'soc_source' in line or 'os_profile' in line:
                    sm_bad += 1
    print(f'P1 bounded files={len(files)} soc_values={sorted(soc_vals)} os_values={sorted(os_vals)} SM7150_lines={sm_lines} SM7150_with_keys={sm_bad}')
    chk(soc_vals == {'sm8550', 'mychip'}, 'P1 soc_source assignment values == {sm8550,mychip} (no SM7150)')
    chk(os_vals == {'ipados-17.7.11-21H461', 'ipados-27.0.1-24A446', '<selected OS profile>'},
        'P1 os_profile assignment values == 3 documented (no sweet-specific)')
    chk(sm_lines == 10 and sm_bad == 0, 'P1 SM7150 census hits=10, none with soc_source/os_profile')
    # supplementary enums
    rfeeds = (CLONE / 'feeds.toml').read_bytes().decode('utf-8', 'ignore')
    chk('kind = "soc"' not in rfeeds, 'SUPP root feeds.toml has no kind="soc" source')
    pos = CLONE / 'profiles/os'
    names = sorted(os.listdir(pos)) if pos.exists() else []
    chk(names == ['ipados-17.7.11-21H461', 'ipados-26.5.2-23F84', 'ipados-27.0.1-24A446', 'macos-27.3-26C5035r'],
        f'SUPP profiles/os names {names}')
    sweet = pathlib.Path('/home/signalss/a71/UniXNU-sweet')
    for fn in ('feeds.toml', 'local.toml', 'porting.toml'):
        chk(not (sweet / fn).exists(), f'SUPP sweet/{fn} absent')
    return fails

def main():
    if '--seed' in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / 'seed-audit.md'
        seed.write_text(AUDIT.read_text().replace('FEEDRESTORE6_VERDICT=' + VERDICT, 'FEEDRESTORE6_VERDICT=FLIPPED'))
        print(f'SEED flipped verdict token in {seed}')
        fails = verify(seed)
        seed.unlink(missing_ok=True)
        after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        print(f'production audit sha before={before[:16]} after={after[:16]} unchanged={before == after} seed_removed={not seed.exists()}')
        if before != after or seed.exists():
            fails.append('seed isolation')
        if fails:
            print(f'SEED RESULT FAIL rc1 expected ({len(fails)} failures)')
            return 1
        print('SEED RESULT UNEXPECTED PASS')
        return 1
    fails = verify(AUDIT)
    if fails:
        print(f'RESULT FAIL rc1 ({len(fails)} failures)')
        return 1
    print('RESULT PASS')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
