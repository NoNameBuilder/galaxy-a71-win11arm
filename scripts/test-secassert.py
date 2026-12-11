#!/usr/bin/env python3
"""SEC/PEI assert census harness (stdlib only, host-only).

Live-reads out/SILICIUM_UEFI-windows10.fd, extracts the SEC FFS TE
payload (outer FVMAIN_COMPACT first FFS, TE section type 0x12), and
asserts the acpi/SECASSERT-AUDIT.md census: FD10 sha/size, SEC TE
identity (ImageBase, [Sec] token x1 / [Pei] x0), ASSERT fmt x1,
ASCII>=4 census 585, assert-like (cmp, no %) 58 hits / 56 unique
(embedded set), cap-expression ABSENT (MemoryDescriptorCount /
MemoryInitPei / MAX_ARM not in TE: CAP128 dead 89<128, constant-
folded), DestMax SAFE_STRING prints present-but-not-asserts,
SecVectorTable string present-but-unreferenced, and the embedded
DebugAssert pairing table (75 sites, file/line/expr verbatim from
capstone disasm of the FD10 TE itself, logs/phase-secassert-
disasm3.log: VA = 0x9fc00000 + 0x158 + TEoff, DebugAssert at
TE+0x3e9c; file+expr literals re-verified in TE strings here).

Seed: --seed copies FD to tmp/phase-secassert/seed.fd, flips the
'!' byte of 'Hob != ((void *) 0)' expression in the tmp copy;
sha/expr asserts must FAIL exit 1 (seed copy removed by harness).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED. No device ops, no git."""
import argparse, hashlib, os, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
FD10_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
FD10_SIZE = 3145728
SEC_FFS_SIZE = 499640
TE_LEN = 499368
TE_FD_OFF = 0x158

# DebugAssert pairing table: (file, line, expr) verbatim, FD10 TE binary.
ROWS75 = [
    ('Hob.c', 169, 'Hob != ((void *) 0)'),  # 0x9fc025b4
    ('ArmMmuLibCore.c', 728, 'ArmReadCurrentEL () < 0xC'),  # 0x9fc025e0
    ('ArmMmuLibCore.c', 566, '((CcaProtectionAttribute & (CcaProtectionAttribute - 1)) == 0)'),  # 0x9fc02750
    ('ArmMmuLibCore.c', 97, '0'),  # 0x9fc027d4
    ('ArmMmuLibCore.c', 167, 'RootTableLevel >= 0 || ArmLpa2Enabled ()'),  # 0x9fc02818
    ('Hob.c', 754, 'Hob != ((void *) 0)'),  # 0x9fc02a04
    ('Hob.c', 713, 'Hob != ((void *) 0)'),  # 0x9fc02a4c
    ('AutoGen.c', 387, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc02e54
    ('FwVol.c', 932, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc02f4c
    ('FwVol.c', 964, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc03010
    ('Hob.c', 609, 'Hob != ((void *) 0)'),  # 0x9fc030dc
    ('Hob.c', 654, 'Hob != ((void *) 0)'),  # 0x9fc0313c
    ('PrePiLib.c', 76, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc031c4
    ('PrePiLib.c', 51, '((BOOLEAN)(0==1))'),  # 0x9fc03234
    ('PrePiLib.c', 82, 'Buffer != 0'),  # 0x9fc0324c
    ('ArmMmuLibCore.c', 784, '0'),  # 0x9fc03344
    ('PrePiLib.c', 90, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc034e0
    ('PrePiLib.c', 96, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc037d4
    ('PrePiLib.c', 141, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc03854
    ('PrePiLib.c', 147, '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)'),  # 0x9fc038d8
    ('Hob.c', 448, '(((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)'),  # 0x9fc03904
    ('Hob.c', 451, 'Hob != ((void *) 0)'),  # 0x9fc03974
    ('PrePiLib.c', 187, '((BOOLEAN)(0==1))'),  # 0x9fc039bc
    ('BasePeCoff.c', 1211, '(UINTN)FixupData <= (UINTN)ImageContext->FixupData + ImageContext->FixupDataSize'),  # 0x9fc03b08
    ('DebugLib.c', 110, 'Format != ((void *) 0)'),  # 0x9fc03fa8
    ('ArmArchTimerLib.c', 34, 'TimerFreq != 0'),  # 0x9fc0408c
    ('Hob.c', 574, 'Hob != ((void *) 0)'),  # 0x9fc043e0
    ('Hob.c', 273, 'HobStart != ((void *) 0)'),  # 0x9fc0443c
    ('Hob.c', 503, 'Hob != ((void *) 0)'),  # 0x9fc04514
    ('Hob.c', 835, '(((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)'),  # 0x9fc04554
    ('Hob.c', 838, 'Hob != ((void *) 0)'),  # 0x9fc045b8
    ('ZeroMemWrapper.c', 47, 'Buffer != ((void *) 0)'),  # 0x9fc046dc
    ('ZeroMemWrapper.c', 48, 'Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)'),  # 0x9fc04700
    ('String.c', 655, 'Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength'),  # 0x9fc04800
    ('String.c', 647, 'String != ((void *) 0)'),  # 0x9fc04838
    ('String.c', 825, 'AsciiStrSize (FirstString)'),  # 0x9fc04888
    ('String.c', 826, 'AsciiStrSize (SecondString)'),  # 0x9fc048ac
    ('SetMemWrapper.c', 48, '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)'),  # 0x9fc04978
    ('IoLibNoIo.c', 547, '(Address & 3) == 0'),  # 0x9fc04a24
    ('IoLibNoIo.c', 581, '(Address & 3) == 0'),  # 0x9fc04a68
    ('CopyMemWrapper.c', 51, '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)'),  # 0x9fc04c18
    ('CopyMemWrapper.c', 52, '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)'),  # 0x9fc04c38
    ('BasePeCoff.c', 2021, 'ReadSize != ((void *) 0)'),  # 0x9fc056c4
    ('BasePeCoff.c', 2022, 'FileHandle != ((void *) 0)'),  # 0x9fc056e0
    ('BasePeCoff.c', 2023, 'Buffer != ((void *) 0)'),  # 0x9fc056fc
    ('ArmMmuLibCore.c', 305, '((RegionStart | RegionEnd) & 0xFFF) == 0'),  # 0x9fc05a68
    ('ArmMmuLibCore.c', 345, 'Level < 3'),  # 0x9fc05b9c
    ('ArmMmuLibCore.c', 226, 'Level <= 3'),  # 0x9fc05de0
    ('LzmaDecompress.c', 146, 'SourceSize >= (5 + 8)'),  # 0x9fc05fa4
    ('GuidedSectionExtraction.c', 55, 'InputSection != ((void *) 0)'),  # 0x9fc05fd4
    ('GuidedSectionExtraction.c', 56, 'OutputBufferSize != ((void *) 0)'),  # 0x9fc05ff0
    ('GuidedSectionExtraction.c', 57, 'ScratchBufferSize != ((void *) 0)'),  # 0x9fc0600c
    ('GuidedSectionExtraction.c', 58, 'SectionAttribute != ((void *) 0)'),  # 0x9fc06028
    ('GuidedSectionExtraction.c', 139, 'OutputBuffer != ((void *) 0)'),  # 0x9fc06164
    ('GuidedSectionExtraction.c', 140, 'InputSection != ((void *) 0)'),  # 0x9fc06180
    ('FwVol.c', 517, 'SectionLength != 0'),  # 0x9fc06268
    ('FwVol.c', 343, 'Section->Type == 0x01'),  # 0x9fc06314
    ('BaseUefiDecompressLib.c', 687, 'Source != ((void *) 0)'),  # 0x9fc06464
    ('Unaligned.c', 144, 'Buffer != ((void *) 0)'),  # 0x9fc06484
    ('BaseUefiDecompressLib.c', 751, 'Source != ((void *) 0)'),  # 0x9fc06578
    ('FwVol.c', 279, '(((EFI_COMMON_SECTION_HEADER2 *) (UINTN) Section)->ExtendedSize) > 0x00FFFFFF'),  # 0x9fc06a74
    ('FwVol.c', 321, 'Section->Type == 0x01'),  # 0x9fc06ad4
    ('FwVol.c', 222, '((BOOLEAN)(0==1))'),  # 0x9fc06dbc
    ('PrintLibInternal.c', 633, '(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))'),  # 0x9fc06e88
    ('PrintLibInternal.c', 599, '(Format != ((void *) 0))'),  # 0x9fc079c8
    ('Unaligned.c', 195, 'Buffer != ((void *) 0)'),  # 0x9fc07bc0
    ('Unaligned.c', 222, 'Buffer != ((void *) 0)'),  # 0x9fc07c40
    ('UefiConfig.c', 20, 'PlatformType != "NULL"'),  # 0x9fc07cf0
    ('LShiftU64.c', 33, 'Count < 64'),  # 0x9fc07fc0
    ('LzmaDecompress.c', 47, '((BOOLEAN)(0==1))'),  # 0x9fc07ffc
    ('QuickSort.c', 48, 'BufferToSort != ((void *) 0)'),  # 0x9fc089e8
    ('QuickSort.c', 50, 'BufferOneElement != ((void *) 0)'),  # 0x9fc08a00
    ('SetMem16Wrapper.c', 55, '(((Length) & ((sizeof (Value)) - 1U)) == 0U)'),  # 0x9fc09b04
    ('SetMem16Wrapper.c', 53, '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)'),  # 0x9fc09b44
    ('SetMem16Wrapper.c', 54, '((((UINTN) (Buffer)) & ((sizeof (Value)) - 1U)) == 0U)'),  # 0x9fc09b60
]

EXPECTED_ASSERT_LIKE_UNIQUE = [
    '!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)',
    '((((UINTN) (Buffer)) & ((sizeof (Value)) - 1U)) == 0U)',
    '(((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)',
    '(((EFI_COMMON_SECTION_HEADER2 *) (UINTN) Section)->ExtendedSize) > 0x00FFFFFF',
    '(((Length) & ((sizeof (Value)) - 1U)) == 0U)',
    '(((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)',
    '((BOOLEAN)(0==1))',
    '((CcaProtectionAttribute & (CcaProtectionAttribute - 1)) == 0)',
    '((RegionStart | RegionEnd) & 0xFFF) == 0',
    '((UINTN)SecVectorTable & ((1 << 11)-1)) == 0',
    '(Address & 3) == 0',
    '(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))',
    '(DestMax != 0)',
    '(DestMax <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))',
    '(DestMax > SourceLen)',
    '(Format != ((void *) 0))',
    '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)',
    '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)',
    '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)',
    '(UINTN)FixupData <= (UINTN)ImageContext->FixupData + ImageContext->FixupDataSize',
    '4x>@',
    '<null guid>',
    '<null string>',
    '<null time>',
    '>jc8',
    '@9c<',
    'ArmReadCurrentEL () < 0xC',
    'Buffer != ((void *) 0)',
    'Buffer != 0',
    'BufferOneElement != ((void *) 0)',
    'BufferToSort != ((void *) 0)',
    'Count < 64',
    'FileHandle != ((void *) 0)',
    'Format != ((void *) 0)',
    'Hob != ((void *) 0)',
    'HobStart != ((void *) 0)',
    'InputSection != ((void *) 0)',
    'Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength',
    'Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)',
    'Level < 3',
    'Level <= 3',
    'OutputBuffer != ((void *) 0)',
    'OutputBufferSize != ((void *) 0)',
    'PlatformType != "NULL"',
    'ReadSize != ((void *) 0)',
    'RootTableLevel >= 0 || ArmLpa2Enabled ()',
    'ScratchBufferSize != ((void *) 0)',
    'Section->Type == 0x01',
    'SectionAttribute != ((void *) 0)',
    'SectionLength != 0',
    'Source != ((void *) 0)',
    'SourceSize >= (5 + 8)',
    'String != ((void *) 0)',
    'Th>@',
    'TimerFreq != 0',
    '`.text.Ar<',
]

fails = []
blocked = False

def check(label, ok, detail=''):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f'  {detail}' if detail else ''))
    if not ok: fails.append(label)
    return ok

def a8(x): return (x + 7) & ~7

def extract_te(fd):
    # outer FV header at 0: header len @0x30 (ext @0x34), first FFS walk
    hlen, = struct.unpack_from('<H', fd, 0x30)
    ext, = struct.unpack_from('<H', fd, 0x34)
    start = a8(ext and (ext + struct.unpack_from('<I', fd, ext + 16)[0]) or hlen)
    assert fd[start:start+16] == uuid.UUID(SEC_GUID).bytes_le, 'first FFS is not SEC'
    size = fd[start+0x14] | fd[start+0x15] << 8 | fd[start+0x16] << 16
    ffs = fd[start:start+size]
    q = 24; te = None
    while q + 4 <= len(ffs):
        ss = int.from_bytes(ffs[q:q+3], 'little'); st = ffs[q+3]
        if ss < 4 or q + ss > len(ffs): break
        if st == 0x12: te = ffs[q+4:q+ss]  # EFI_SECTION_PE32
        q = (q + ss + 3) & ~3
    return start, size, te

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--fd', default=str(ROOT / 'out/SILICIUM_UEFI-windows10.fd'))
    ap.add_argument('--seed', action='store_true', help='flip Hob expr byte in tmp copy, must FAIL exit 1')
    ap.add_argument('--seed-fd', default=str(ROOT / 'tmp/phase-secassert/seed.fd'))
    args = ap.parse_args()
    if os.environ.get('SECASSERT_SEED') == '1': args.seed = True
    seed_path = None
    if args.seed:
        src = Path(args.fd)
        if not src.is_file(): print('RESULT: BLOCKED (seed source missing)'); return 2
        seed_path = Path(args.seed_fd)
        if not seed_path.is_absolute(): seed_path = ROOT / seed_path
        allowed = (ROOT / 'tmp/phase-secassert').resolve()
        if allowed not in seed_path.resolve().parents and seed_path.resolve() != allowed:
            print('RESULT: BLOCKED (seed path must be under tmp/phase-secassert/)'); return 2
        data = bytearray(src.read_bytes())
        i = data.find(b'Hob != ((void *) 0)')
        assert i > 0, 'seed target expr not found'
        data[i+4] ^= 0x1E  # '!' -> '?' in tmp copy only
        seed_path.parent.mkdir(parents=True, exist_ok=True)
        seed_path.write_bytes(data)
        print(f'SEED applied: flipped expr byte at FD off {i:#x} (Hob != -> Hob ?) in tmp copy {seed_path}')
        args.fd = str(seed_path)
    path = Path(args.fd)
    if not path.is_file(): print(f'RESULT: BLOCKED (FD missing: {path})'); return 2
    fd = path.read_bytes()
    print(f'FD10: {path} ({len(fd)} B)')
    check('FD10 size == 3145728', len(fd) == FD10_SIZE, f'got {len(fd)}')
    check('FD10 sha256 == recorded', hashlib.sha256(fd).hexdigest() == FD10_SHA, hashlib.sha256(fd).hexdigest()[:16])
    try:
        start, secsize, te = extract_te(fd)
    except Exception as e:
        print(f'RESULT: BLOCKED (SEC TE extract failed: {e})'); return 2
    check('SEC FFS (outer first) size == 499640', secsize == SEC_FFS_SIZE, f'got {secsize} @fd {start:#x}')
    check('TE payload present, len == 499368', te is not None and len(te) == TE_LEN, f'got {len(te) if te else None}')
    if te is None: print('RESULT: BLOCKED (no TE section)'); return 2
    check('TE signature VZ (0x5a56)', te[0:2] == b'\x56\x5a', te[0:2].hex())
    imgbase, = struct.unpack_from('<Q', te, 16)
    check('TE ImageBase == 0x9fc00000', imgbase == 0x9fc00000, hex(imgbase))
    check('module token Sec\\x00 count == 1 ([Sec] only)', te.count(b'Sec\x00') == 1, str(te.count(b'Sec\x00')))
    check('module token Pei\\x00 count == 0 (no PEI token/PEIM)', te.count(b'Pei\x00') == 0, str(te.count(b'Pei\x00')))
    check('ASSERT fmt count == 1', te.count(b'ASSERT [%a] %a(%d): %a') == 1, str(te.count(b'ASSERT [%a] %a(%d): %a')))
    strs = [m.group().decode() for m in re.finditer(rb'[ -~]{4,}', te)]
    hits = [s for s in strs if '%' not in s and re.search(r'==|!=|<=|>=|<|>', s)]
    check('TE ASCII>=4 strings == 585', len(strs) == 585, f'got {len(strs)}')
    check('assert-like cmp/no-% hits == 58', len(hits) == 58, f'got {len(hits)}')
    check('assert-like unique == 56 (embedded set)', sorted(set(hits)) == EXPECTED_ASSERT_LIKE_UNIQUE, f'got {len(set(hits))} unique')
    check('cap expr ABSENT: MemoryDescriptorCount not in TE', b'MemoryDescriptorCount' not in te)
    check('cap file ABSENT: MemoryInitPei not in TE (CAP128 source-only)', b'MemoryInitPei' not in te)
    check('MAX_ARM token ABSENT in TE', b'MAX_ARM' not in te)
    check('SecVectorTable expr string present x1 (string-only, BEFORE)', te.count(b'((UINTN)SecVectorTable') == 1, str(te.count(b'((UINTN)SecVectorTable')))
    check('DestMax SAFE_STRING family present x3 (prints, not asserts)', all(te.count(x.encode()) == 1 for x in ['(DestMax > SourceLen)', '(DestMax != 0)', '(DestMax <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))']))
    check('SAFE_STRING_CONSTRAINT_CHECK fmt present x1', te.count(b'SAFE_STRING_CONSTRAINT_CHECK') == 1, str(te.count(b'SAFE_STRING_CONSTRAINT_CHECK')))
    ref_exprs = {e for _, _, e in ROWS75}
    check('census rows == 75 DA sites', len(ROWS75) == 75, f'got {len(ROWS75)}')
    check('unique exprs == 47', len(ref_exprs) == 47, f'got {len(ref_exprs)}')
    check('unique files == 22', len({f for f, _, _ in ROWS75}) == 22, f"got {len({f for f, _, _ in ROWS75})}")
    missing = [(f, e) for f, ln, e in ROWS75 if e not in strs and e.encode() not in te]
    check('all 75 row expr literals present in TE', not missing, str(missing[:3]))
    missf = sorted({f for f, _, _ in ROWS75 if f.encode() not in te})
    check('all 22 row file literals present in TE', not missf, str(missf))
    check('Hob expr count == 1 (deduped literal, many sites)', te.count(b'Hob != ((void *) 0)') == 1, str(te.count(b'Hob != ((void *) 0)')))
    check('Hob != NULL source form ABSENT (binary expands NULL)', b'Hob != NULL' not in te)
    print(f'ROWS75 files={len({f for f, _, _ in ROWS75})} exprs==47 Hob-sites={sum(1 for f,_,e in ROWS75 if e.startswith("Hob !="))}')
    if seed_path is not None:
        # seed copy removed by harness (lane scratch rule); FAIL verdict stands
        try: seed_path.unlink()
        except OSError: pass
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    print('RESULT: PASS')
    return 0

if __name__ == '__main__':
    sys.exit(main())

