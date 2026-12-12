#!/usr/bin/env python3
"""test-release22.py — stdlib harness for RELEASE22-AUDIT.md (gate delta since RELEASE21).

Asserts: summary count tokens (closed-count token CLOSED-EVIDENCE-PRESENT: 0),
v0.2.0-alpha-absent tag token, CHAIN token as found (READINESS-CHAIN: PRESENT-L1-L5),
gate rows G1..G7 sequential, per-row delta/verdict counts derived from the table
matching summary tokens, verbatim RELEASE21 evidence tokens,
FD12BUILD PASS tokens quoted (FD sha 853c87ce token, img sha 5b82dc20 token 1564672B,
desc 89, heap 0x9A917000+0x012E9000), R09FD4 PASS tokens quoted (10cd638f token,
36a8fc07 token, desc 87), GUIDE40 gate-table token live at TEST-GUIDE:522
(BOOT_bytes = parsed_int x F) + APPLICABLE-4096 token live at TEST-GUIDE:528
+ BOOT_bytes=67108864 token at 529 (67108864 token), WEBPIT3 carried
applicability tokens (APPLICABLE-4096, 16384 token, 67108864 verdict factor,
8388608 rejected, on-device PIT dump still required, web != dump) +
WEBSTOCK1 tokens (SLOT-ORDER-PROVEN verdict, S1 exact-device quote, assignment
map, CSC erases / HOME_CSC keeps, boot.img.lz4, Heimdall NO-EVIDENCE,
CP/CSC-not-verified token) + HEALTH38 tokens (clean PASS 12, FAIL-STATE 0,
delta +-0) + STATUS27 tokens (CLAIMS 13, WEBSTOCK1-ABSENT-at-freeze successor)
+ HANGSYNTH23 tokens (PASS-L5, registry carried, boot-cause NONE), G3 remaining
tokens (G2-NOT-LANDED, PIT-BOOT-OVERSIZE, BOOT-SIZE-NOT-FOUND), L1-L5 chain
tokens (335784 token, L4 PRESENT-BUILD + 1564672 r09rev token, L5 token as found
PRESENT-PASS), plus live rechecks (feeds listdir count 2 + symlink
lexists/readlink, HEAD via expected, GenFw/GenFds via expected path stat,
L4 r09rev present in out/ listdir + stat 1564672, L5 boot12-fd12 stat 1564672,
canonical fd12 count 0, git tag list, TEST-GUIDE 522/528/529/530 tokens,
both-guides WEBSTOCK1/SLOT/STOCKAP/size/sha counts 0 + stale absent-AP count 1).
NO hashing, img stat/listdir only; audit carries sha. --seed flips 67108864
token in a tmp copy (must FAIL rc1); production audit untouched (bytes
before/after), seed removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE22-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release22"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")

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
    "GATE-CRITERIA: 7",
    "HOST-GATES-CHECKED: 5",
    "CLOSED-EVIDENCE-PRESENT: 0",
    "STILL-BLOCKED: 4",
    "EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1",
    "DEVICE-SNAPSHOT-BLOCKED: 2",
    "PASS: 0 BLOCKED: 7",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "READINESS-CHAIN: PRESENT-L1-L5",
    "CHAIN-STATE-CHANGED: 0",
    "47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e",
    "bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82",
    "v0.1.0-alpha",
    "v0.2.0-alpha ABSENT",
    "v0.2.0-alpha-absent",
    "readlink=mu_basecore-89034cbb",
    "['mu_basecore-89034cbb', 'mu_basecore-8f10084c']",
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    "lexists=True",
    "islink=True",
    # FD12BUILD PASS tokens quoted (853c87ce token, 5b82dc20 token, desc 89, heap)
    "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
    "853c87ce",
    "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
    "5b82dc20",
    "descriptor count 89 both methods",
    "`DXE Heap` exact-name count 1",
    "0x9A917000+0x012E9000",
    "1564672 B",
    # R09FD4 PASS tokens quoted (10cd638f token, FD 36a8fc07 token, desc 87)
    "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
    "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa",
    "descriptor count 87 both methods",
    "1564672 r09rev token",
    "3145728 B",
    # GUIDE38/GUIDE39/GUIDE40 gate-table tokens (TEST-GUIDE fold, 522-530)
    "GUIDE38/GUIDE39/GUIDE40",
    "at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`",
    "lines 527-530: `Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT 16384 blocks (wrong-device SM-A716 excluded).`",
    "`APPLICABLE-4096 (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.`",
    "`BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.`",
    "`Flash gate STOP pending same-session device print-pit: heimdall print-pit > tmp/phase-flash-pit.txt + pit-parse rc0 + stated F; web PIT is not a device dump.`",
    "`APPLICABLE-4096` guide wording only",
    "`FACTOR-CONFLICT` count 0 in guide",
    "BOOT_bytes=67108864",
    # WEBPIT carried context
    "rejected 512B candidate 8388608 B (16384×512)",
    "67108864",
    "8388608",
    "on-device PIT dump",
    "PASS still needs device PIT dump + photo gates G1/G4",
    "size-GO ≠ flash-GO",
    "spec ≠ dump",
    "16384",
    "`16384` blocks",
    # WEBSTOCK1 sibling PRESENT at snapshot (SLOT-ORDER-PROVEN Odin verdict)
    "`WEBSTOCK1-AUDIT.md` sibling | PRESENT at inventory snapshot",
    "audit PRESENT 10786 B 212 lines",
    "`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`",
    "S1 Samfrew exact SM-A715F/A715FXXSBDXB1 full fetch",
    "map BL→BL AP→AP CP→CP CSC/HOME_CSC→CSC slot",
    "CSC erases / HOME_CSC keeps data",
    "boot.img.lz4",
    "A715FXXSBDXB1",
    "Heimdall direct .lz4 `NO-EVIDENCE`",
    "CP/CSC/HOME_CSC exact-build packages not verified on disk",
    "Was ABSENT at STATUS27/HEALTH38 snapshots",
    "WEBSTOCK1/SLOT-ORDER-PROVEN counts 0 in both guides",
    # HEALTH38 sibling PRESENT at snapshot (clean 12/12, delta +-0)
    "`HEALTH38-AUDIT.md` sibling | PRESENT at inventory snapshot",
    "audit PRESENT 9783 B 182 lines",
    "clean 12/12",
    "delta vs HEALTH37 PASS ±0 FAIL-STATE ±0 TOTAL ±0",
    # STATUS27 sibling PRESENT at snapshot
    "`STATUS27-AUDIT.md` sibling | PRESENT at inventory snapshot",
    "audit PRESENT 34228 B 445 lines",
    "`CLAIMS: 13`, status `CHANGED: 2` (C1 HEAD + C7 disk), `UNCHANGED: 11`",
    "WEBSTOCK1 ABSENT at its 2026-12-12T02:19:48 freeze (successor recheck folded here)",
    "C11 `PASS: 0 BLOCKED: 7` carried",
    # HANGSYNTH23 sibling PRESENT at snapshot (acpi/)
    "`acpi/HANGSYNTH23-AUDIT.md` sibling | PRESENT at inventory snapshot",
    "audit PRESENT 30566 B 341 lines",
    "`READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`",
    "boot-cause NONE on every row",
    # RELEASE21 carried (G5 SHAFIX47/48 refinement counted there, not re-counted)
    "`BLOCKER-REFINED: 1` G5 refined by",
    "SHAFIX47/48",
    "counted once in RELEASE21, not re-counted",
    "not a re-count of RELEASE21",
    # G7 refined sub-blocker (WEBSTOCK1 slot-order landed since RELEASE21)
    "refined sub-blocker, verdict unchanged (WEBSTOCK1 `SLOT-ORDER-PROVEN` landed in tree since RELEASE21/STATUS27-ABSENT",
    "slot-assignment sub-evidence now strong-sourced",
    "Slot order proven ≠ documented in both guides",
    # PITGATE1 spec tokens (BOOT_bytes arithmetic, GO/STOP, bisect/pristine)
    "BOOT_bytes = parsed_int × F",
    "1517568",
    "1488896",
    "1533952",
    "smallest Stage-1",
    "pristine 1488896 B class-A only",
    "boot10 1533952 B proven-fit",
    "`≥ 1564672` → size-GO only (GO*)",
    "389 B junk",
    "0 BOOT entries",
    # G3 remaining exact tokens
    "G2-NOT-LANDED",
    "PIT-BOOT-OVERSIZE",
    "BOOT-SIZE-NOT-FOUND",
    "with G2 landed",
    # GenFw (335784 token)
    "335784",
    # DISKGROWTH volatile margin (snapshot-only)
    "7441920000",
    "DF_FREE 8856391680",
    "margin `+1414471680` vs 7441920000",
    # chain L1-L5, L5 token as found PRESENT-PASS
    "CHAIN-L1-FEED-NAME=PRESENT-SYMLINK",
    "CHAIN-L2-GENFW-BINARY=PRESENT",
    "CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK",
    "CHAIN-L4-R09-RETRY=PRESENT-BUILD",
    "CHAIN-L5-FD12=PRESENT-PASS",
    # G1
    "Photo file + full transcription report (all visible lines, last line first); class letter recorded",
    "No photo received/transcribed, outcome class unrecorded",
    # G2
    "present + canonical script step line (grep token)",
    "script diff showing the step in the canonical file, not a tmp copy",
    "apply_patch windows-acpi",
    "apply_patch dwc3-host",
    "No hang-fix patch landed in canonical script",
    # G3
    "Build log + `sha256sum` of FD",
    "3145728 B class",
    "out/Mu-a71-boot*.img",
    "historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+",
    "`with G2 landed` unmet",
    "embedded-only",
    # G4
    "Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded",
    "No DxeCore-pass photo with MemoryBaseAddress line",
    # G5
    "Edited docs in tree + their harnesses pass (tokens for new sha/order present)",
    "TEST-GUIDE.md:522-526",
    "stock AP is absent",
    # G6
    "Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern)",
    "117/187 pass, 70 fail, 198 glob",
    "delta note naming any baseline-vs-new difference",
    "803.2s",
    # G7
    "Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead",
    "STOCKAP-AUDIT.md",
    "5853721210",
    "e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00",
    "_meta_OS13",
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
        f"live L5 boot12-fd12 PRESENT-PASS stat size 1564672 (no hashing, sha from audit) "
        f"({fd12.stat().st_size if fd12.exists() else 'ABSENT'})")
    print(f"info live FD12BUILD-AUDIT.md present={(ROOT / 'FD12BUILD-AUDIT.md').exists()} "
          f"(snapshot-or-absent, printed only; tokens asserted in audit text)")
    print(f"info live WEBSTOCK1-AUDIT.md present={(ROOT / 'WEBSTOCK1-AUDIT.md').exists()} "
          f"(snapshot-or-absent, printed only; inventory PRESENT-at-snapshot token in audit text)")
    print(f"info live HEALTH38-AUDIT.md present={(ROOT / 'HEALTH38-AUDIT.md').exists()} "
          f"(snapshot-or-absent, printed only; tokens asserted in audit text)")
    print(f"info live STATUS27-AUDIT.md present={(ROOT / 'STATUS27-AUDIT.md').exists()} "
          f"(snapshot-or-absent, printed only; tokens asserted in audit text)")
    print(f"info live acpi/HANGSYNTH23-AUDIT.md present={(ROOT / 'acpi/HANGSYNTH23-AUDIT.md').exists()} "
          f"(snapshot-or-absent, printed only; tokens asserted in audit text)")
    tg = ROOT / "TEST-GUIDE.md"
    if tg.exists():
        tgl = tg.read_text(errors="replace").splitlines()
        chk(len(tgl) >= 530 and tgl[521].startswith("BOOT_bytes = parsed_int × F"),
            f"live TEST-GUIDE:522 gate-table token BOOT_bytes = parsed_int × F ({tgl[521][:60] if len(tgl) > 521 else 'MISSING'})")
        chk(len(tgl) >= 524 and "STOP all" in tgl[522] and "PIT-BOOT-OVERSIZE" in tgl[523],
            "live TEST-GUIDE:523-524 STOP all / PIT-BOOT-OVERSIZE tokens")
        chk(len(tgl) >= 528 and "APPLICABLE-4096" in tgl[527] and "type8 UFS sourced" in tgl[527],
            f"live TEST-GUIDE:528 APPLICABLE-4096 token ({tgl[527][:60] if len(tgl) > 527 else 'MISSING'})")
        chk(len(tgl) >= 529 and "BOOT_bytes=67108864" in tgl[528] and "8388608" in tgl[528],
            f"live TEST-GUIDE:529 BOOT_bytes=67108864 token ({tgl[528][:60] if len(tgl) > 528 else 'MISSING'})")
        chk("FACTOR-CONFLICT" not in tg.read_text(errors="replace"),
            "live TEST-GUIDE FACTOR-CONFLICT count 0 (GUIDE40 fold)")
        chk(len(tgl) >= 530 and "Flash gate STOP pending same-session device print-pit" in tgl[529],
            "live TEST-GUIDE:530 flash-STOP print-pit token")
    for gn in ("TEST-GUIDE.md", "BISECT-PROTOCOL.md"):
        gp = ROOT / gn
        if gp.exists():
            gt = gp.read_text(errors="replace")
            chk(gt.count("stock AP is absent") == 1,
                f"live guide {gn} stale stock AP is absent count 1 ({gt.count('stock AP is absent')})")
            chk(gt.count("WEBSTOCK1") == 0 and gt.count("SLOT-ORDER-PROVEN") == 0
                and gt.count("STOCKAP-AUDIT.md") == 0 and gt.count("5853721210") == 0
                and gt.count("e965bdc6") == 0 and gt.count("_meta_OS13") == 0,
                f"live guide {gn} WEBSTOCK1/SLOT/STOCKAP/size/sha/_meta counts 0 "
                f"(WEBSTOCK1={gt.count('WEBSTOCK1')} SLOT={gt.count('SLOT-ORDER-PROVEN')})")
            print(f"info live guide {gn} splitlines={len(gt.splitlines())} "
                  f"Odin={gt.count('Odin')} (volatile sibling fold, printed not asserted)")
    print(f"info live HEAD {(subprocess.run(['git','-C',str(ROOT),'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip())} (volatile, printed not asserted)")
    pit = ROOT / "tmp" / "phase-flash-pit.txt"
    chk(pit.exists() and pit.stat().st_size == 389,
        f"live PIT dump stat 389B junk (0 BOOT entries, spec != dump) ({pit.stat().st_size if pit.exists() else 'ABSENT'})")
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
    if BOARD.exists():
        chk(BOARD.stat().st_size == 972, "live board stat size 972 (no hashing)")
    else:
        chk(False, "live board exists")
    try:
        u = os.statvfs(ROOT)
        free = u.f_bavail * u.f_frsize
        print(f"info DF_FREE_LIVE {free} margin_vs_7441920000 {free - 7441920000} (volatile, printed not asserted)")
    except Exception as e:
        print(f"info DF_FREE_LIVE ERR {e} (volatile, printed not asserted)")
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
    chk(count_token("BLOCKER-REFINED") == ["1"], "BLOCKER-REFINED: 1 token (G7 WEBSTOCK1 SLOT-ORDER-PROVEN sub-blocker landed since RELEASE21/STATUS27-ABSENT; verdicts unchanged, G5 RELEASE21 refinement not re-counted)")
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
        seeded = text.replace("67108864", "67108865")
        flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE22-AUDIT.md"
        seed.write_text(seeded)
        print(f"seed: flipped 67108864 token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else [
                "seed flip 67108864 -> 67108865 did not apply"]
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
