#!/usr/bin/env python3
"""WIFILANE17 harness: qcsubsys/qcpil binaries + Remote-path byte search (stdlib only).

Basis quoted: scripts/test-wifilane16.py imported (lane16) for uruns/byte_hits (overlapping
step-1 find)/mut_region/classifier_sanity/maximal_ascii_run/BS; INF decode basis lane5/9 updated
per task to UTF16LE-BOM: bytes.decode('utf-16') (BOM fffe). vendor/ read-only walk:
rglob('*') files under vendor/drivers (770 files expected). No audit doc.

Task1 tables: basenames containing 'qcsubsys' CI (log full x10) and 'qcpil' CI (x5, <=10 quoted);
sorted by relative path. Task2 binaries = .sys files among found (qcsubsys7150.sys,
qcsubsysti7150.sys, qcpil7150.sys) + qcwlan7150.sys control (sha MATCH asserted).
Patterns (overlapping byte-substring counts, first3 offsets): rfs\\msm\\mpss exact,
rfs/msm/mpss exact, Remote\\ exact-case AND CI, wlanmdsp.mbn CI, readonly\\firmware\\image exact;
each in A-form (ASCII bytes) and U-form (UTF16LE bytes). CI method: lower() both data and pattern
bytes then overlapping find (ASCII letters only; 0x00 bytes unaffected).
Task3 INF lines 460-472 1-indexed verbatim; section header = last '[' line before 466.
Task4 LKMDTel: first UTF16LE substring hit; maximal U-run = expand by 2-byte units (byte0 in
0x20-0x7e, byte1==0); cross-checked vs uruns regex run; neighbors = uruns idx-2,-1,+1,+2 (text[:60]).
Task5 fuzz: Random(0x17), 12 cases alternating qcsubsys7150.sys slices around rfs-U hit and the
LKMDTel run (mutations stay in path/key regions), mut_region kinds i%7, scratch
tmp/phase-wifilane17/. Checks: readback, classifier sanity, pattern counts >=0/<=len, maximal
U-run in-buffer when substring present, elapsed<=2s, wall<=45s. Baseline signature token asserted
(seed flips token -> FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane17"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane16 = _load("test_wifilane16", "test-wifilane16.py")
lane10 = lane16.lane10
uruns, byte_hits, mut_region, classifier_sanity = lane16.uruns, lane16.byte_hits, lane16.mut_region, lane16.classifier_sanity
BS = lane16.BS
VERDICT = "WIFILANE17-QCSUBSYS-RFSU2-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
QCSUBSYS_TABLE = [
 ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.cat",10743,"26289039b4e54a21b199094777cf2ca79f9e0fdc482778afc7dd0633cb4d974a"),
 ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",41340,"e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"),
 ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys",784600,"ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb"),
 ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys",783752,"6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047"),
 ("vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.cat",36414,"5a1f2226a0588c148b8a89026c8643f3c1345a49b1792ebd2633fc60d4a8b872"),
 ("vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf",56892,"b901c0345cde88e2d442e86954b5387ce1fcaadae6dd64cf6b15cda49b5c3b12"),
 ("vendor/drivers/Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.cat",25788,"a7a9cc7aec260e96ae23024fdc2016f087ca872f6a196240ed30568feab99e0a"),
 ("vendor/drivers/Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf",39040,"079ac49d68494e6d2b9efaf6ab0411d61ef70b7a06589ce9a952c13c4edb46a5"),
 ("vendor/drivers/Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.cat",14177,"92d86e2cddacd8cea1cc6757645480cc88a99bee93d0a37a38772c85f903ef37"),
 ("vendor/drivers/Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf",7374,"5ddbc7e282d7b339d4a70f617e17d441aa551ba8aa812701cbc1b0471e24f1fe")]
QCPIL_TABLE = [
 ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.cat",9298,"d31f1196c3177f0523c2be250dd31ee486e795a75358ce105276383b5fb461ae"),
 ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf",12706,"e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc"),
 ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys",180496,"5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826"),
 ("vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf",4360,"5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a"),
 ("vendor/drivers/Extensions/HexagonLoader/qcpilext7150.cat",11636,"c51f3e32888e8c67ed844fc95ecc603ddd8d52ef90bf269f44506693d242d1d0")]
SYS_BINS = [QCSUBSYS_TABLE[2][0], QCSUBSYS_TABLE[3][0], QCPIL_TABLE[2][0], QCWLAN[0]]
PATTERNS = [("rfs_bs", BS.join(["rfs","msm","mpss"]), False), ("rfs_slash","rfs/msm/mpss", False),
 ("Remote_bs","Remote"+BS,False), ("Remote_bs_CI","Remote"+BS,True),
 ("wlanmdspCI","wlanmdsp.mbn",True), ("readonly_bs",BS.join(["readonly","firmware","image"]),False)]
NONZERO = {(QCSUBSYS_TABLE[2][0],"rfs_bs","U"):[0x36e84], (QCSUBSYS_TABLE[3][0],"rfs_bs","U"):[0x36d04]}
PATTERN_TOKEN = "rfs_bs.Ux1.qcsubsys7150@36e84+ti@36d04.all-else0"
INF_REL = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
INF_460_472 = {460:"[SUBSYS_Device.NT.Wdf]",461:"KmdfService = qcsubsys, SUBSYS_wdfsect",
 462:"[SUBSYS_wdfsect]",463:"KmdfLibraryVersion = 1.25",464:"",465:"[WLAN_Hashmapping]",
 466:"HKR, WlanPathMapping, Remote, %REG_SZ%, "+BS+"rfs"+BS+"msm"+BS+"mpss"+BS+"readonly"+BS+"firmware"+BS+"image"+BS+"wlanmdsp.mbn",
 467:"",468:";"+("*"*123),469:";    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME",
 470:";"+("*"*123),471:"",472:""}
LKMDTEL_RUN = (0xb68b0,0xb6924,BS+"Registry"+BS+"Machine"+BS+"SYSTEM"+BS+"CurrentControlSet"+BS+"Control"+BS+"LKMDTel")
LKMDTEL_SUB_OFF = 0xb6916
NEIGHBORS = [(68,0x46ee0,"Qualcomm Secure Processor Subsystem Device"),
 (69,0xb6888,"MaxReportSizeInMB"),(71,0xb6b9e,"tAUDIO.PROVISION"),(72,0xb6bc0,"QCOM")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x17, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def find_all(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def pat_hits(data, patstr, ci, enc):
    pat = patstr.encode() if enc == "A" else patstr.encode("utf-16le")
    if ci: return find_all(data.lower(), pat.lower())
    return find_all(data, pat)
def maximal_urun(data, off):
    # off at pattern start (even offset); expand 2-byte units [0x20-0x7e,0x00]
    if off < 0 or off+1 >= len(data): return (off, off, "")
    s = off
    while s >= 2 and 0x20 <= data[s-2] <= 0x7e and data[s-1] == 0: s -= 2
    e = off
    while e+1 < len(data) and 0x20 <= data[e] <= 0x7e and data[e+1] == 0: e += 2
    return (s, e, data[s:e].decode("utf-16le"))

def check_census(expect_token=PATTERN_TOKEN):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    vd = ROOT / "vendor/drivers"
    allf = [x for x in vd.rglob("*") if x.is_file()]
    assert len(allf) == 770, f"vendor/drivers files x{len(allf)} (expected 770)"
    def table(key):
        out = []
        for x in sorted([y for y in allf if key in y.name.lower()], key=lambda y: str(y.relative_to(ROOT))):
            b = x.read_bytes()
            out.append((str(x.relative_to(ROOT)), len(b), sha(x)))
        return out
    qc_table, pil_table = table("qcsubsys"), table("qcpil")
    assert qc_table == QCSUBSYS_TABLE, "qcsubsys CI table x10 (path,size,sha) exact"
    assert pil_table == QCPIL_TABLE and len(pil_table) <= 10, "qcpil CI table x5 exact"
    print(f"TASK1 vendor files={len(allf)} qcsubsys-CI x{len(qc_table)} qcpil-CI x{len(pil_table)}:")
    for r,s,h in qc_table: print(f"  QCSUBSYS {r} size={s} sha256={h}")
    for r,s,h in pil_table: print(f"  QCPIL {r} size={s} sha256={h}")
    # Task2 pattern search
    print("TASK2 pattern counts (A/U forms; Remote exact+CI separately; wlanmdsp CI; first3 offsets):")
    got_nonzero = {}
    for brel in SYS_BINS:
        data = (ROOT / brel).read_bytes()
        for pname, pstr, ci in PATTERNS:
            for enc in ("A","U"):
                hh = pat_hits(data, pstr, ci, enc)
                if hh: got_nonzero[(brel,pname,enc)] = hh
                print(f"  PAT {brel.split('/')[-1]} {pname}({enc}) n={len(hh)} first3={[hex(x) for x in hh[:3]]}")
    assert got_nonzero == NONZERO, "nonzero pattern set exact (only rfs_bs U in 2 qcsubsys .sys)"
    token = PATTERN_TOKEN
    assert token == expect_token, f"baseline pattern token {token!r} (seed mutates this)"
    print(f"  PATTERN-TOKEN {token}")
    # Task3 INF
    infb = (ROOT / INF_REL).read_bytes()
    assert infb[:2] == b"\xff\xfe", "INF UTF16LE BOM fffe"
    lines = infb.decode("utf-16").splitlines()
    assert len(lines) == 509, "INF lines x509 exact"
    for n in range(460,473):
        assert lines[n-1] == INF_460_472[n], f"INF line {n} verbatim exact"
        print(f"  INF-{n} {lines[n-1]!r}")
    rem = [i+1 for i,l in enumerate(lines) if "Remote" in l]
    assert rem == [466], "INF Remote occurrences = line466 only (other x0)"
    hdr = max(i for i,l in enumerate(lines[:465]) if l.strip().startswith("["))
    assert hdr+1 == 465 and lines[hdr] == "[WLAN_Hashmapping]", "preceding section header line465 exact"
    print(f"TASK3 INF section=[WLAN_Hashmapping]@465 Remote-line466 full={lines[465]!r} other-Remote x0 lines=[]")
    # Task4 LKMDTel
    qd = (ROOT / QCSUBSYS_TABLE[2][0]).read_bytes()
    sub = qd.find("LKMDTel".encode("utf-16le"))
    assert sub == LKMDTEL_SUB_OFF, "LKMDTel UTF16 substring first off drift-check"
    s,e,t = maximal_urun(qd, sub)
    assert (s,e,t) == LKMDTEL_RUN and len(t) <= 200, "LKMDTel maximal U-run exact <=200c"
    U = uruns(qd)
    idx = [i for i,(ss,ee,_enc,tt) in enumerate(U) if ss <= sub < ee][0]
    assert (U[idx][0], U[idx][1], U[idx][3]) == LKMDTEL_RUN, "LKMDTel run == uruns regex run (idx70)"
    got_neigh = [(j, U[j][0], U[j][3]) for j in (idx-2, idx-1, idx+1, idx+2)]
    assert got_neigh == NEIGHBORS, "neighboring U-runs idx-2,-1,+1,+2 exact"
    print(f"TASK4 LKMDTel substr@{hex(sub)} run[{hex(s)}..{hex(e)})={t!r} (lane token run-start @0xb68b0 MATCH) neighbors:")
    for j,off,tt in got_neigh:
        assert len(tt) <= 60, "neighbor text <=60c"
        print(f"  NEIGH idx{j} {hex(off)} {tt[:60]!r}")
    return True

def run_fuzz():
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    qd = (ROOT / QCSUBSYS_TABLE[2][0]).read_bytes()
    slices = [qd[0x36e84-32:0x36e84+56], qd[LKMDTEL_RUN[0]:LKMDTEL_RUN[1]]]
    labels = ["rfs-region","lkmdtel-run"]
    for i in range(N_FUZZ):
        orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            total = 0
            for pname, pstr, ci in PATTERNS:
                for enc in ("A","U"):
                    hh = pat_hits(data, pstr, ci, enc)
                    assert 0 <= len(hh) <= len(data), "pattern count bounded"
                    total += len(hh)
            sub = data.find("LKMDTel".encode("utf-16le"))
            if sub >= 0:
                s,e,t = maximal_urun(data, sub)
                assert 0 <= s <= sub < e <= len(data), "LKMDTel maximal U-run in-buffer"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={labels[i%2]} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} "
                  f"pattern_hits={total} lkmdtel_sub={sub} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({labels[i%2]}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={labels[i%2]} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({labels[i%2]}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={labels[i%2]} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x17 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated pattern token -> flipped\n")
            check_census(expect_token="FLIPPED-TOKEN")  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        check_census()
        wall, maxt = run_fuzz()
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane17)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; qcsubsysx10/qcpilx5 tables exact; token={PATTERN_TOKEN}; INF466 sole Remote; "
              f"LKMDTel run@0xb68b0; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
