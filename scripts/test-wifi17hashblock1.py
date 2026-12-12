#!/usr/bin/env python3
"""WIFI17HASHBLOCK1 harness: qcsubsys7150.inf [WLAN_Hashmapping] full span (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI17HASHBLOCK1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi17hashblock1"
INF = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
       "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab")
REMOTE = r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"
STAR = ";" + "*" * 123
SPAN = {
 465: "[WLAN_Hashmapping]",
 466: r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 467: "",
 468: STAR,
 469: ";    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME",
 470: STAR,
 471: "", 472: "", 473: "",
}
ADJ_BEFORE = {462: "[SUBSYS_wdfsect]", 463: "KmdfLibraryVersion = 1.25", 464: ""}
ADJ_AFTER = {474: "[Strings]", 475: "; non localizable",
 476: "REG_SZ                 = 0x00000000",
 477: "REG_DWORD              = 0x00010001"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def key_tokens(lines):
    out = []
    for l in lines:
        for t in re.split(r"[,=]", l):
            out.append(t.strip().strip('"'))
    return out

def check_live():
    rel, size, want = INF
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "INF size/sha pin"
    data = p.read_bytes()
    assert data[:2] == b"\xff\xfe", "INF UTF-16LE BOM"
    lines = data.decode("utf-16le").splitlines()
    assert len(lines) == 509, "INF lines x509"
    secs = []
    for i, l in enumerate(lines, 1):
        s = l.strip()
        if s.startswith("[") and "]" in s:
            secs.append((i, s[1:s.index("]")]))
    assert len(secs) == 56, f"sections x56 got {len(secs)}"
    assert secs[-3:] == [(462, "SUBSYS_wdfsect"), (465, "WLAN_Hashmapping"), (474, "Strings")], f"neighbours {secs[-3:]}"
    # span exact verbatim + counts
    span_lines = lines[464:473]
    assert len(SPAN) == 9 and len(span_lines) == 9, "span x9"
    for n, want_line in SPAN.items():
        assert lines[n - 1] == want_line, f"span line :{n} got {lines[n-1]!r}"
    assert lines[464] == "[WLAN_Hashmapping]" and lines[473] == "[Strings]", "header/next :465/:474"
    nonblank = [n for n in range(465, 474) if lines[n - 1].strip()]
    blanks = [n for n in range(465, 474) if not lines[n - 1].strip()]
    comments = [n for n in range(465, 474) if lines[n - 1].strip().startswith(";")]
    assert nonblank == [465, 466, 468, 469, 470], f"nonblank {nonblank}"
    assert blanks == [467, 471, 472, 473], f"blanks {blanks}"
    assert comments == [468, 469, 470], f"comments {comments}"
    assert len(lines[467]) == 124 and len(lines[469]) == 124, "star lines 124 chars"
    # key split per non-comment line
    assert [x.strip() for x in lines[465].split(",")] == ["HKR", "WlanPathMapping", "Remote", "%REG_SZ%", REMOTE], ":466 comma split"
    span_toks = key_tokens(span_lines)
    assert span_toks.count("Local") == 0, "span Local x0"
    assert span_toks.count("Remote") == 1, "span Remote x1"
    assert span_toks.count("WlanPathMapping") == 1, "span WlanPathMapping x1"
    assert span_toks.count("HKR") == 1, "span HKR x1"
    whole_toks = key_tokens(lines)
    assert whole_toks.count("Local") == 0, "whole Local x0"
    assert whole_toks.count("Remote") == 1, "whole Remote x1"
    assert whole_toks.count("WlanPathMapping") == 1, "whole WlanPathMapping x1"
    local_ci = [i for i, l in enumerate(lines, 1) if "local" in l.lower()]
    assert local_ci == [475, 485], f"CI local substring lines {local_ci}"
    # adjacent context exact
    for n, want_line in {**ADJ_BEFORE, **ADJ_AFTER}.items():
        assert lines[n - 1] == want_line, f"adjacent :{n} got {lines[n-1]!r}"
    print("live OK: INF MATCH 41340 e1f7c403...; span 465-473 x9 (5 nonblank/4 blank/3 comment); :466 Remote exact; Local x0 span+whole; adj 462-464/474-477 exact")

TOKENS = ["WIFI17HASHBLOCK-FULL-NAMED",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 "[WLAN_Hashmapping]", "465-473", "474: [Strings]", "462: [SUBSYS_wdfsect]",
 "Local` ×0", "WlanPathMapping / Remote"]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "WIFI17HASHBLOCK1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("wlanmdsp.mbn", "wlanmdsp.zzz"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
