#!/usr/bin/env python3
"""FEEDRESTORE7 harness: stdlib, bounded python reads (<=512KB/file)."""
import hashlib, os, pathlib, shutil, sys

PROJ = pathlib.Path('/home/signalss/galaxy-a71-win11arm')
AUDIT = PROJ / 'FEEDRESTORE7-AUDIT.md'
BOARD = pathlib.Path('/home/signalss/a71/UniXNU-sweet/board.toml')
FEEDS = pathlib.Path('/home/signalss/a71/UniXNU/out/feeds')
EXPECTED = FEEDS / 'mu_basecore-8f10084c'
TARGET_NAME = 'mu_basecore-89034cbb'
SENT = pathlib.Path('/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw')
SCRATCH = PROJ / 'tmp/phase-feedrestore7'

BOARD_BEFORE = 'c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c'
BOARD_AFTER = 'e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191'
SENT_SHA = '2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd'
COMMIT = 'cfb93724a06ff86ff5ba971413368a7809ee42a5'

TOKENS = [
    'FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE',
    'BOARD_EDIT=1',
    'SYMLINK_CREATED=1',
    'FETCH_ATTEMPT=0',
    BOARD_BEFORE,
    'c9b5e82d',
    BOARD_AFTER,
    'e2485a67',
    TARGET_NAME,
    'mu_basecore-8f10084c',
    COMMIT,
    '2055ecdee465e3e4',
    SENT_SHA,
    'schema_version = 2',
    'Trying to apply common rule',
    'Packing binaries from inf file',
    'is not same with file type',
    '46 files/90 lines',
]

def verify(audit_path):
    fails = []
    def chk(cond, msg):
        print(('PASS ' if cond else 'FAIL ') + msg)
        if not cond:
            fails.append(msg)
    atxt = audit_path.read_bytes().decode('utf-8', 'ignore') if audit_path.exists() else ''
    for t in TOKENS:
        chk(t in atxt, f'audit token {t!r}')
    # board live (reverted)
    data = BOARD.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    txt = data.decode('utf-8', 'ignore')
    chk(sha == BOARD_AFTER, f'board sha256 == after {BOARD_AFTER[:8]} (got {sha[:8]}, size {len(data)})')
    chk(len(data) == 972, 'board size 972')
    chk(sum(1 for l in txt.splitlines() if l.strip() == 'schema_version = 2') == 0, 'board schema_version=2 count 0 (reverted)')
    chk('name = "sweet"' in txt and 'soc = "SM7150"' in txt, 'board sweet/SM7150 lines')
    # symlink live
    chk(os.path.lexists(EXPECTED), 'symlink lexists')
    chk(EXPECTED.is_symlink(), 'expected is_symlink')
    rl = os.readlink(EXPECTED) if EXPECTED.is_symlink() else ''
    chk(rl == TARGET_NAME, f'readlink == {TARGET_NAME} (got {rl!r})')
    chk(EXPECTED.is_dir(), 'expected is_dir via symlink')
    chk((FEEDS / TARGET_NAME).is_dir(), 'target is_dir')
    # HEAD via expected path
    headp = EXPECTED / '.git/HEAD'
    head = headp.read_text().strip() if headp.exists() else ''
    chk(head == COMMIT, f'HEAD via expected == {COMMIT[:12]} (got {head[:12]!r})')
    # GenFw via expected (present per GENFW3: compiled size 335784)
    chk((EXPECTED / 'BaseTools/Source/C/bin/GenFw').exists() and (EXPECTED / 'BaseTools/Source/C/bin/GenFw').stat().st_size == 335784, 'GenFw bin via expected PRESENT 335784B')
    chk((EXPECTED / 'BaseTools/Source/C/bin').is_dir(), 'GenFw bin dir via expected PRESENT')
    wrp = EXPECTED / 'BaseTools/BinWrappers/PosixLike/GenFw'
    chk(wrp.exists() and wrp.stat().st_size == 43, 'wrapper via expected present 43B')
    # Gate3A via expected
    for rel, token, line in [
        ('BaseTools/Source/Python/GenFds/FfsInfStatement.py', 'Trying to apply common rule', 620),
        ('BaseTools/Source/Python/GenFds/FfsInfStatement.py', 'Packing binaries from inf file', 519),
        ('BaseTools/Source/Python/GenFds/Section.py', 'is not same with file type', 134),
    ]:
        fp = EXPECTED / rel
        ok = fp.exists() and fp.stat().st_size <= 512 * 1024
        lines = fp.read_bytes().decode('utf-8', 'ignore').splitlines() if ok else []
        hit = [i + 1 for i, l in enumerate(lines) if token in l]
        chk(ok and hit == [line], f'Gate3A via expected {token!r} in {rel} line {line} (got {hit})')
    # sentinel
    ssha = hashlib.sha256(SENT.read_bytes()).hexdigest() if SENT.exists() else ''
    chk(ssha == SENT_SHA, f'sentinel sha256 prefix {ssha[:16]}')
    # disk
    free = shutil.disk_usage('/home/signalss/a71').free
    chk(free >= 1000000000, f'disk free {free} >= 1000000000')
    return fails

def main():
    if '--seed' in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / 'seed-audit.md'
        seed.write_text(AUDIT.read_text().replace(TARGET_NAME, 'mu_basecore-89034cbX'))
        print(f'SEED flipped target token {TARGET_NAME} in {seed}')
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
