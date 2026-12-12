#!/usr/bin/env python3
"""test-release37.py — stdlib harness for RELEASE37-AUDIT.md (gate delta since RELEASE36).

Asserts: summary count tokens (closed-count token CLOSED-EVIDENCE-PRESENT: 0,
BLOCKER-REFINED: 0 re-validation-only),
v0.2.0-alpha-absent tag token, CHAIN token as found (READINESS-CHAIN: PRESENT-L1-L5),
PRESENT-L1-L5 token, RUNBOOK-CURRENT token, SPEC-CURRENT token,
BOOT-SIZE-NOT-FOUND token,
gate rows G1..G7 sequential, per-row delta/verdict counts derived from the table
matching summary tokens, verbatim RELEASE36 evidence tokens,
GUIDE45 tokens (BISECT :62,67-69,74-75 AP fold, 543 lines, gate :63 untouched) +
SHAFIX52 tokens (LIVE-GUARD -> FIXED bisectproto passes=53, no dedicated script) +
GUIDE46 fold tokens (live in OUTCOME, counted once at G5 in RELEASE35) + STOCKREADY2 tokens (RUNBOOK-CURRENT, 42 lines, no photo/edit) + PHONEREADY4 tokens (RUNBOOK-CURRENT, 52 lines, sha live-match) + SHAFIX54 tokens (status45 race already-resolved, no edit, script sha unchanged) + STATUS46 snapshot-or-absent tokens (PRESENT at inventory snapshot, C11/C13 UNCHANGED, folds nothing new) + RELEASE36 tokens (BLOCKER-REFINED: 0 that lane),
FD12BUILD PASS tokens quoted (FD sha 853c87ce token, img sha 5b82dc20 token 1564672B,
desc 89, heap 0x9A917000+0x012E9000), R09FD4 PASS tokens quoted (10cd638f token,
36a8fc07 token, desc 87), GUIDE gate-table token live at TEST-GUIDE:522
(BOOT_bytes = parsed_int x F) + APPLICABLE-4096 token live at TEST-GUIDE:528
+ BOOT_bytes=67108864 token at 529 (67108864 token),
G3 remaining tokens (G2-NOT-LANDED, PIT-BOOT-OVERSIZE, BOOT-SIZE-NOT-FOUND),
L1-L5 chain tokens (335784 token, L4 PRESENT-BUILD + 1564672 r09rev token,
L5 token as found PRESENT-PASS), plus live rechecks (feeds listdir count 2 +
symlink lexists/readlink, HEAD via expected, GenFw/GenFds via expected path
stat, L4 r09rev present in out/ listdir + stat 1564672, L5 boot12-fd12 stat
1564672, canonical fd12 count 0, git tag list, TEST-GUIDE 522/528/529/530
tokens, STOCK-READY 42 lines + L40 tokens, PHONE-READY 52 lines + GUIDE44
S1/S2 tokens, both-guides CP/slot/SUPPLY counts 0, PIT dump stat 389 +
pit-parse rc2 BOOT-SIZE-NOT-FOUND + parser sha live-match).
NO img hashing, img stat/listdir only; audit carries sha. --seed flips
PRESENT-L1-L5 token in a tmp copy (must FAIL rc1); production audit
untouched (bytes before/after), seed removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE37-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release37"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"

EXPECTED_VERDICTS = {
    "G1": "BLOCKED-SNAPSHOT",
    "G2": "STILL-BLOCKED",
    "G3": "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
    "G4": "BLOCKED-SNAPSHOT",
    "G5": "STILL-BLOCKED",
    "G6": "STILL-BLOCKED",
    "G7": "STILL-BLOCKED",
}

TOKENS = [
    'GATE-CRITERIA: 7',
    'HOST-GATES-CHECKED: 5',
    'CLOSED-EVIDENCE-PRESENT: 0',
    'STILL-BLOCKED: 4',
    'EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1',
    'DEVICE-SNAPSHOT-BLOCKED: 2',
    'PASS: 0 BLOCKED: 7',
    'CHANGED: 0',
    'UNCHANGED: 7',
    'BLOCKER-REFINED: 0',
    'READINESS-CHAIN: PRESENT-L1-L5',
    'CHAIN-STATE-CHANGED: 0',
    'PRESENT-L1-L5',
    'SPEC-CURRENT',
    'RUNBOOK-CURRENT',
    'BOOT-SIZE-NOT-FOUND',
    'SUPPLY-SOURCE-FOUND',
    '67ce7cfc66987afd50232f12793205ddcb69a432',
    'v0.1.0-alpha',
    'v0.2.0-alpha ABSENT',
    'v0.2.0-alpha-absent',
    'readlink=mu_basecore-89034cbb',
    "['mu_basecore-89034cbb', 'mu_basecore-8f10084c']",
    'cfb93724a06ff86ff5ba971413368a7809ee42a5',
    'lexists=True',
    '853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7',
    '853c87ce',
    '5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15',
    '5b82dc20',
    'descriptor count 89 both methods',
    '`DXE Heap` exact-name count 1',
    '0x9A917000+0x012E9000',
    '1564672 B',
    '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d',
    '36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa',
    'descriptor count 87 both methods',
    '1564672 r09rev token',
    '3145728 B',
    'BOOT_bytes = parsed_int × F',
    '`APPLICABLE-4096` line 528',
    'BOOT_bytes=67108864',
    'rejected 512B candidate 8388608',
    '67108864',
    '8388608',
    '16384',
    'size-GO ≠',
    'spec ≠ dump',
    'spec ≠ evidence',
    '`RELEASE36-AUDIT.md` | PRESENT 35236 B 315 lines',
    'evidence words only',
    'gates preserved',
    'PRESENT (landed, 48 lines)',
    '`out/Mu-a71-boot12-fd12.img` | 1564672 | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`',
    'Stage 3 late flash candidate, device-gated; pit gate still required',
    'counted once at G5 in RELEASE35',
    '99f10af58291a209d548079b0be723a8c8e86e9a',
    '`STATUS44-AUDIT.md` carried | PRESENT 35904 B 464 lines',
    '`scripts/test-status44.py` PRESENT 15741 B',
    '`STOCKREADY2-AUDIT.md` sibling | PRESENT 5881 B 78 lines',
    '`scripts/test-stockready2.py` PRESENT 8236 B',
    '`logs/phase-stockready2-*` count 4',
    '`tmp/phase-stockready2` absent',
    'STALE: 0',
    '`PHONEREADY4-AUDIT.md` sibling | PRESENT 7381 B 93 lines',
    '`scripts/test-phoneready4.py` PRESENT 8950 B',
    '`logs/phase-phoneready4-*` count 6',
    '`tmp/phase-phoneready4` absent',
    'no STALE token found',
    '`SHAFIX54-AUDIT.md` sibling | PRESENT 4785 B 97 lines',
    'no dedicated script ABSENT',
    '`logs/phase-shafix54-*` count 8',
    '`tmp/phase-shafix54` absent',
    'ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH64',
    'status45 race no-edit',
    '08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c',
    '`STATUS43-AUDIT.md` PRESENT committed in parent',
    "token `'STATUS43-AUDIT.md` PRESENT'` at `:295`",
    '`STATUS45-AUDIT.md` carried | PRESENT 39727 B 516 lines',
    '`STATUS46-AUDIT.md` sibling | PRESENT at inventory snapshot',
    'audit PRESENT 40355 B 521 lines',
    '`scripts/test-status46.py` PRESENT 17468 B',
    '`logs/phase-status46-*` count 2 at snapshot',
    '`tmp/phase-status46` PRESENT at snapshot with `inventory.py`',
    'C11/C13',
    'READINESS-CHAIN: PASS-L5',
    '`GUIDE46-AUDIT.md` carried | PRESENT 4518 B 80 lines',
    'tmp/phase-release37/',
    'test-release37',
    '389 B junk',
    '0 BOOT entries',
    '`GUIDE45-AUDIT.md` carried | PRESENT 8622 B 159 lines',
    'BISECT AP fold `:62,67-69,74-75`',
    '543 lines kept, BOOT gate untouched',
    '`SHAFIX52-AUDIT.md` carried | PRESENT 5937 B 105 lines',
    'no dedicated script ABSENT',
    'passes=53 fails=0',
    'counted once at G5 in RELEASE33',
    'BISECT-PROTOCOL.md:62,67-69,74-75',
    '`GUIDE44-AUDIT.md` carried | PRESENT 6788 B 125 lines',
    '651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe',
    '4724 B',
    '`LIVE-GUARD → FIXED`',
    'passes=100',
    '`PITGATE2-AUDIT.md` carried | PRESENT 7765 B 161 lines',
    'Flash STOP unchanged',
    'measured-dump-governs',
    '`CP_A715FXXSBDXB1_CP26043001`',
    '`CP-PRESENT: NO`',
    '`CSC-PRESENT: NO`',
    'slot readiness 2/4',
    "counted once at G5 in RELEASE31",
    'G2-NOT-LANDED',
    'PIT-BOOT-OVERSIZE',
    'with G2 landed',
    '335784',
    'CHAIN-L1-FEED-NAME=PRESENT-SYMLINK',
    'CHAIN-L2-GENFW-BINARY=PRESENT',
    'CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK',
    'CHAIN-L4-R09-RETRY=PRESENT-BUILD',
    'CHAIN-L5-FD12=PRESENT-PASS',
    'Photo file + full transcription report (all visible lines, last line first); class letter recorded',
    'No photo received/transcribed, outcome class unrecorded',
    'present + canonical script step line (grep token)',
    'script diff showing the step in the canonical file, not a tmp copy',
    'apply_patch windows-acpi',
    'apply_patch dwc3-host',
    'No hang-fix patch landed in canonical script',
    'Build log + `sha256sum` of FD',
    '3145728 B class',
    'out/Mu-a71-boot*.img',
    'historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+',
    '`with G2 landed` unmet',
    'embedded-only',
    'Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded',
    'No DxeCore-pass photo with MemoryBaseAddress= line',
    'Edited docs in tree + their harnesses pass (tokens for new sha/order present)',
    'TEST-GUIDE.md:522-526',
    'stock AP is absent',
    'Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern)',
    '117/187 pass, 70 fail, 198 glob',
    'delta note naming any baseline-vs-new difference',
    '803.2s',
    'Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead',
    '5853721210',
    'e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00',
    'STOCKAP-AUDIT.md',
    'Downloads CP/CSC DXB1 count 0',
    'DL_CP_CSC_DXB1_COUNT=0',
    '_meta_OS13',
    'AP-PRESENT: YES',
    '`It is not present locally yet`',
]


def head_via(p):
    h = (p / ".git" / "HEAD").read_text(errors="replace").strip()
    if h.startswith("ref:"):
        return (p / ".git" / h[4:].strip()).read_text(errors="replace").strip()
    return h


def live_checks(chk):
    exp = FEEDS / "mu_basecore-8f10084c"
    found = FEEDS / "mu_basecore-89034cbb"
    try:
        names = sorted(os.listdir(FEEDS))
    except OSError as e:
        chk(False, f"live feeds listdir ({e})")
        return
    chk(names == ["mu_basecore-89034cbb", "mu_basecore-8f10084c"],
        f"live feeds listdir count 2 mu+symlink only ({names})")
    chk(os.path.lexists(exp), "live L1 lexists=True")
    chk(exp.is_symlink(), "live L1 islink=True")
    try:
        chk(os.readlink(exp) == "mu_basecore-89034cbb",
            f"live L1 readlink=mu_basecore-89034cbb ({os.readlink(exp)!r})")
    except OSError as e:
        chk(False, f"live L1 readlink ({e})")
    chk(exp.is_dir() and found.is_dir(), "live L1 resolves isdir via expected+found")
    try:
        chk(head_via(exp) == "cfb93724a06ff86ff5ba971413368a7809ee42a5",
            f"live L1 HEAD via expected ({head_via(exp)!r})")
    except Exception as e:
        chk(False, f"live L1 HEAD via expected ({e})")
    binp = exp / "BaseTools/Source/C/bin"
    try:
        bin_names = sorted(os.listdir(binp)) if binp.is_dir() else None
    except OSError as e:
        bin_names = f"ERR {e}"
    print(f"info live L2 bin listdir via expected: {bin_names!r}")
    gf = binp / "GenFw"
    live_gf_ok = os.path.lexists(gf) and gf.exists() and gf.stat().st_size == 335784
    chk(live_gf_ok, "live L2 GenFw bin PRESENT 335784B via expected (token as found)")
    if live_gf_ok:
        chk(bool(gf.stat().st_mode & 0o111), "live L2 GenFw exec bit set")
    chk(isinstance(bin_names, list) and "GenFw" in bin_names,
        f"live L2 bin listdir contains GenFw ({bin_names!r})")
    wrap = exp / "BaseTools/BinWrappers/PosixLike/GenFw"
    chk(wrap.exists() and wrap.stat().st_size == 43,
        "live L2 wrapper PRESENT 43B via expected")
    ffs = exp / "BaseTools/Source/Python/GenFds/FfsInfStatement.py"
    sec = exp / "BaseTools/Source/Python/GenFds/Section.py"
    chk(ffs.exists() and ffs.stat().st_size == 56034,
        "live L3 FfsInfStatement PRESENT-VIA-SYMLINK 56034B via expected")
    chk(sec.exists() and sec.stat().st_size == 6664,
        "live L3 Section PRESENT-VIA-SYMLINK 6664B via expected")
    out_names = os.listdir(ROOT / "out") if (ROOT / "out").exists() else []
    print(f"info live out listdir r09/boot12/fd12: "
          f"{[n for n in out_names if ('r09' in n.lower() or 'boot12' in n.lower() or 'fd12' in n.lower())]!r}")
    r09 = ROOT / "out" / "Mu-a71-boot-r09rev.img"
    chk(os.path.lexists(r09) and "Mu-a71-boot-r09rev.img" in out_names,
        "live L4 r09rev PRESENT-BUILD in out/ listdir (token as found)")
    if r09.exists():
        chk(r09.stat().st_size == 1564672,
            f"live L4 r09rev stat size 1564672 ({r09.stat().st_size})")
    fd12 = ROOT / "out" / "Mu-a71-boot12-fd12.img"
    chk(fd12.exists() and fd12.stat().st_size == 1564672,
        f"live L5 boot12-fd12 PRESENT-PASS stat size 1564672 (no img hashing, sha from audit) "
        f"({fd12.stat().st_size if fd12.exists() else 'ABSENT'})")
    for nm in ("RELEASE36-AUDIT.md", "STOCKREADY2-AUDIT.md", "PHONEREADY4-AUDIT.md",
               "SHAFIX54-AUDIT.md", "STATUS46-AUDIT.md",
               "STATUS45-AUDIT.md", "GUIDE46-AUDIT.md", "DEVSESS4-AUDIT.md", "STATUS44-AUDIT.md", "GUIDE45-AUDIT.md",
               "SHAFIX52-AUDIT.md", "STATUS41-AUDIT.md",
               "GUIDE44-AUDIT.md", "PITGATE2-AUDIT.md"):
        print(f"info live {nm} present={(ROOT / nm).exists()} "
              f"(snapshot-or-absent, printed only; tokens asserted in audit text)")
    tg = ROOT / "TEST-GUIDE.md"
    if tg.exists():
        tgl = tg.read_text(errors="replace").splitlines()
        chk(len(tgl) >= 530 and tgl[521].startswith("BOOT_bytes = parsed_int × F"),
            f"live TEST-GUIDE:522 gate-table token BOOT_bytes = parsed_int × F ({tgl[521][:60] if len(tgl) > 521 else 'MISSING'})")
        chk(len(tgl) >= 524 and "STOP all" in tgl[522] and "PIT-BOOT-OVERSIZE" in tgl[523],
            "live TEST-GUIDE:523-524 STOP all / PIT-BOOT-OVERSIZE tokens")
        chk(len(tgl) >= 528 and "APPLICABLE-4096" in tgl[527],
            f"live TEST-GUIDE:528 APPLICABLE-4096 token ({tgl[527][:60] if len(tgl) > 527 else 'MISSING'})")
        chk(len(tgl) >= 529 and "BOOT_bytes=67108864" in tgl[528] and "8388608" in tgl[528],
            f"live TEST-GUIDE:529 BOOT_bytes=67108864 token ({tgl[528][:60] if len(tgl) > 528 else 'MISSING'})")
        chk(len(tgl) >= 530 and "Flash gate STOP pending same-session device print-pit" in tgl[529],
            "live TEST-GUIDE:530 flash-STOP print-pit token")
    sr = ROOT / "STOCK-READY.md"
    if sr.exists():
        srl = sr.read_text(errors="replace").splitlines()
        chk(len(srl) == 42, f"live STOCK-READY 42 lines ({len(srl)})")
        chk(len(srl) >= 40 and "CP-PRESENT: NO" in srl[39] and "CSC-PRESENT: NO" in srl[39]
            and "slot readiness 2/4" in srl[39],
            "live STOCK-READY L40 CP/CSC + slot readiness 2/4 tokens")
    else:
        chk(False, "live STOCK-READY exists")
    pr = ROOT / "PHONE-READY.md"
    if pr.exists():
        prt = pr.read_text(errors="replace")
        chk(len(prt.splitlines()) == 52, f"live PHONE-READY 52 lines ({len(prt.splitlines())})")
        chk(prt.count("67108864") == 0,
            f"live PHONE-READY 67108864 count 0 ({prt.count('67108864')})")
        chk(prt.count("SUPPLY-SOURCE-FOUND") >= 1,
            f"live PHONE-READY SUPPLY-SOURCE-FOUND count >=1 GUIDE44 present ({prt.count('SUPPLY-SOURCE-FOUND')})")
        chk(AP_META in prt and "AP-PRESENT: YES" in prt and "5853721210" in prt,
            "live PHONE-READY meta AP + AP-PRESENT: YES + 5853721210 tokens")
        chk("CP-PRESENT: NO" in prt and "slot readiness 2/4" in prt,
            "live PHONE-READY CP-PRESENT: NO + slot readiness 2/4 tokens")
        chk(AP_NONMETA not in prt and "It is not present locally yet" not in prt,
            "live PHONE-READY stale non-meta AP name + It is not present locally yet absent")
        print(f"info live PHONE-READY SUPPLY={prt.count('SUPPLY-SOURCE-FOUND')} "
              f"meta={prt.count('_meta_OS13')} stale={prt.count('It is not present locally yet')} "
              f"(GUIDE44 fold asserted live)")
    else:
        chk(False, "live PHONE-READY exists")
    for gn in ("TEST-GUIDE.md", "BISECT-PROTOCOL.md"):
        gp = ROOT / gn
        if gp.exists():
            gt = gp.read_text(errors="replace")
            # Stable subset asserted live; volatile AP size/meta/stale counts
            # printed only (sibling BISECT fold landed after freeze, audit §0).
            chk(gt.count("WEBSTOCK1") == 0 and gt.count("SLOT-ORDER-PROVEN") == 0
                and gt.count("STOCKAP-AUDIT.md") == 0
                and gt.count("e965bdc6") == 0
                and gt.count("DEVSESS1") == 0 and gt.count("DEVSESS2") == 0 and gt.count("DEVSESS3") == 0 and gt.count("DEVSESS4") == 0
                and gt.count("STOCKSESS1") == 0
                and gt.count("STOCKSESS2") == 0 and gt.count("STOCKZIP1") == 0
                and gt.count("CP-PRESENT: NO") == 0 and gt.count("slot readiness 2/4") == 0
                and gt.count("SUPPLY-SOURCE-FOUND") == 0 and gt.count("WEBSTOCK2") == 0
                and gt.count("CP_A715FXXSBDXB1_CP26043001") == 0,
                f"live guide {gn} stable WEBSTOCK1/SLOT/STOCKAP/sha/DEVSESS1/DEVSESS2/DEVSESS3/STOCKSESS1/STOCKSESS2/STOCKZIP1/CP/slot2/SUPPLY/WEBSTOCK2/CPname counts 0 "
                f"(WEBSTOCK1={gt.count('WEBSTOCK1')} SLOT={gt.count('SLOT-ORDER-PROVEN')} CP={gt.count('CP-PRESENT: NO')} SUPPLY={gt.count('SUPPLY-SOURCE-FOUND')})")
            print(f"info live guide {gn} splitlines={len(gt.splitlines())} "
                  f"Odin={gt.count('Odin')} size585={gt.count('5853721210')} meta={gt.count('_meta_OS13')} "
                  f"APYES={gt.count('AP-PRESENT: YES')} staleAPabsent={gt.count('stock AP is absent')} "
                  f"(volatile sibling fold, printed only)")
    tg_txt = (ROOT / "TEST-GUIDE.md").read_text(errors="replace") if (ROOT / "TEST-GUIDE.md").exists() else ""
    chk(len(tg_txt.splitlines()) == 661 and tg_txt.count("stock AP is absent") == 1
        and tg_txt.count("AP-PRESENT: YES") == 0 and tg_txt.count("5853721210") == 0
        and tg_txt.count("_meta_OS13") == 0,
        "live TEST-GUIDE 661 stale AP-absent 1, APYES/size/meta 0 (both-guides unmet)")
    bp = ROOT / "BISECT-PROTOCOL.md"
    if bp.exists():
        bt = bp.read_text(errors="replace"); bl = bt.splitlines()
        chk(len(bl) == 543 and bt.count("stock AP is absent") == 0
            and bt.count("AP-PRESENT: YES") == 1 and bt.count("5853721210") == 1
            and bt.count("_meta_OS13") == 1,
            "live BISECT 543 GUIDE45 AP fold (APYES1 meta1 size1 stale0)")
        chk(bl[61].startswith("- **BOOT overwrite risk \u2014 stock AP present (`AP-PRESENT: YES`).**")
            and "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash." in bl[62]
            and AP_META in bl[66] and "locally now (5853721210 B)**" in bl[68],
            "live BISECT :62/:63/:67/:69 GUIDE45 fold + gate intact")
    bproto = ROOT / "scripts/test-bisectproto.py"
    if bproto.exists():
        bpt = bproto.read_text(errors="replace")
        chk("GUIDE45 meta" in bpt and "stock AP present warning (GUIDE45)" in bpt
            and "present locally now (5853721210 B)" in bpt
            and bpt.count("stock AP is absent") == 0,
            "live bisectproto SHAFIX52 fixed tokens, stale absent (script text only, not run)")
    oc = ROOT / "OUTCOME-AUDIT.md"
    if oc.exists():
        ot = oc.read_text(errors="replace")
        chk("PRESENT (landed, 48 lines)" in ot and "37 lines" not in ot
            and "`out/Mu-a71-boot12-fd12.img` | 1564672 | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`" in ot
            and "Stage 3 late flash candidate, device-gated; pit gate still required" in ot
            and ot.count("67108864") == 0 and "DECISION-ROWS: 27" in ot,
            "live OUTCOME GUIDE46 fold (48-lines token, §2 fd12 row, gates preserved wording, 67108864 absent)")
    photo = ROOT / "PHOTO-INTAKE.md"
    if photo.exists():
        pt = photo.read_text(errors="replace")
        chk(len(pt.splitlines()) == 48 and pt.count("boot12-fd12") == 0,
            f"live PHOTO 48 lines, boot12-fd12 absent ({len(pt.splitlines())})")
    print(f"info live HEAD {(subprocess.run(['git','-C',str(ROOT),'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip())} (volatile, printed not asserted)")
    pit = ROOT / "tmp" / "phase-flash-pit.txt"
    chk(pit.exists() and pit.stat().st_size == 389,
        f"live PIT dump stat 389B junk (0 BOOT entries, spec != dump) ({pit.stat().st_size if pit.exists() else 'ABSENT'})")
    try:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "pit-parse.py"),
                            str(pit)], capture_output=True, text=True, timeout=20)
        chk(r.returncode == 2 and r.stdout.strip() == "BOOT-SIZE-NOT-FOUND"
            and r.stderr.strip() == "BOOT-SIZE-NOT-FOUND",
            f"live pit-parse rc2 BOOT-SIZE-NOT-FOUND ({r.returncode} {r.stdout.strip()!r})")
    except Exception as e:
        chk(False, f"live pit-parse ({e})")
    try:
        sha = hashlib.sha256((ROOT / "scripts" / "pit-parse.py").read_bytes()).hexdigest()
        chk(sha == PARSER_SHA, f"live parser sha live-match ({sha})")
    except Exception as e:
        chk(False, f"live parser sha ({e})")
    for nm, sz in (("Mu-a71-boot-bisect.img", 1517568), ("Mu-a71-boot-pristine.img", 1488896)):
        im = ROOT / "out" / nm
        chk(im.exists() and im.stat().st_size == sz,
            f"live {nm} stat size {sz} (no hashing) ({im.stat().st_size if im.exists() else 'ABSENT'})")
    canon = ROOT / "scripts/fd-build-windows11.sh"
    if canon.exists():
        ct = canon.read_text(errors="replace")
        chk(ct.lower().count("fd12") == 0,
            f"live canonical script fd12 count 0 ({ct.lower().count('fd12')})")
        chk("apply_patch windows-acpi" in ct and "apply_patch dwc3-host" in ct,
            "live canonical apply_patch windows-acpi..dwc3-host present")
    else:
        chk(False, "live canonical script exists")
    patches = list((ROOT / "patches").glob("*.patch")) if (ROOT / "patches").exists() else []
    chk(len(patches) == 54 and not [p for p in patches if "fd12" in p.name.lower()],
        f"live patches count 54 none fd12-named ({len(patches)})")
    dl = Path.home() / "Downloads"
    try:
        dl_names = os.listdir(dl) if dl.exists() else []
        chk(len([n for n in dl_names if n.startswith(("CP_","CSC_","HOME_CSC_")) and "A715FXXSBDXB1" in n]) == 0,
            "live Downloads CP/CSC DXB1 count 0 (G7 files absent)")
    except OSError as e:
        chk(False, f"live Downloads listdir ({e})")
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "tag", "-l", "v*"],
                           capture_output=True, text=True, timeout=20)
        chk(r.returncode == 0 and r.stdout.strip().splitlines() == ["v0.1.0-alpha"],
            f"live tag list v0.1.0-alpha only ({r.stdout.strip()!r})")
    except Exception as e:
        chk(False, f"live git tag -l ({e})")


def verify(text):
    fails = []

    def chk(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    def count_token(name):
        return re.findall(rf"^{re.escape(name)}: (\d+)$", text, flags=re.M)

    derived = {
        "CLOSED-EVIDENCE-PRESENT": "CLOSED-EVIDENCE-PRESENT",
        "STILL-BLOCKED": "STILL-BLOCKED",
        "EVIDENCE-FORM-UNPRODUCIBLE-HERE": "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
        "DEVICE-SNAPSHOT-BLOCKED": "BLOCKED-SNAPSHOT",
    }
    rows = re.findall(
        r"^\| (G\d) \|.*\| (UNCHANGED|CHANGED) \|.*\| ([A-Z][A-Z-]+) \|$",
        text, flags=re.M)
    ids = [r[0] for r in rows]
    expect_ids = [f"G{i}" for i in range(1, 8)]
    chk(ids == expect_ids, f"gate rows sequential {ids} == {expect_ids}")
    verdicts = {g: v for g, _, v in rows}
    chk(verdicts == EXPECTED_VERDICTS,
        f"per-gate verdicts {verdicts} == {EXPECTED_VERDICTS}")
    deltas = {g: d for g, d, _ in rows}
    chk(all(d == "UNCHANGED" for d in deltas.values()),
        f"per-gate deltas all UNCHANGED {deltas}")
    for name, verdict in derived.items():
        n = sum(1 for v in verdicts.values() if v == verdict)
        found = count_token(name)
        chk(bool(found) and all(x == str(n) for x in found),
            f"summary token {name}: derived {n} == tokens {found}")
    chk(count_token("GATE-CRITERIA") == ["7"], "GATE-CRITERIA: 7 token")
    chk(count_token("HOST-GATES-CHECKED") == ["5"], "HOST-GATES-CHECKED: 5 token")
    n_changed = sum(1 for d in deltas.values() if d == "CHANGED")
    n_unchanged = sum(1 for d in deltas.values() if d == "UNCHANGED")
    chk(count_token("CHANGED") == [str(n_changed)],
        f"CHANGED token derived {n_changed} == {count_token('CHANGED')}")
    chk(count_token("UNCHANGED") == [str(n_unchanged)],
        f"UNCHANGED token derived {n_unchanged} == {count_token('UNCHANGED')}")
    chk(count_token("BLOCKER-REFINED") == ["0"], "BLOCKER-REFINED: 0 token (STOCKREADY2/PHONEREADY4 RUNBOOK-CURRENT static re-validations only, no doc edit; SHAFIX54 status45 race no-edit; STATUS46 C11/C13 unchanged; GUIDE46 counted once at G5 in RELEASE35)")
    chk(count_token("CHAIN-STATE-CHANGED") == ["0"], "CHAIN-STATE-CHANGED: 0 token")
    sm = re.findall(r"PASS: (\d+) BLOCKED: (\d+)", text)
    chk(bool(sm) and all(p == "0" and b == "7" for p, b in sm),
        f"summary tokens all PASS: 0 BLOCKED: 7 (found {sm})")
    for tok in TOKENS:
        chk(tok in text, f"token {tok[:70]!r} present")
    live_checks(chk)
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = AUDIT.read_bytes()
        seeded = text.replace("PRESENT-L1-L5", "PRESENT-L1-L4")
        flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE37-AUDIT.md"
        seed.write_text(seeded)
        print(f"seed: flipped PRESENT-L1-L5 token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else [
                "seed flip PRESENT-L1-L5 -> PRESENT-L1-L4 did not apply"]
            after = AUDIT.read_bytes()
            if after != before:
                fails.append("production audit changed during seed")
            if fails:
                print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
                return 1
            print("RESULT PASS (seed UNEXPECTED)")
            return 0
        finally:
            seed.unlink(missing_ok=True)
            try:
                TMP.rmdir()
            except OSError:
                pass
    fails = verify(text)
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
