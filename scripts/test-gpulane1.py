#!/usr/bin/env python3
"""GPULANE1 harness: independent live re-extract asserts GPULANE1-AUDIT headline counts/lines/shas.
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-gpulane/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix f8c319e4 in a tmp copy of GPULANE1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPULANE1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpulane"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
INF = DXKM / "qcdx7150.inf"
SYS = DXKM / "qcdxkm7150.sys"
PRIST = ROOT / "tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
PRIST_INF_SHA = "94734ad4cef055d9e2445eca0509a102611821dea78d6437609b9cfac560e3c1"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
DXKM29 = {'qcdx11arm32um7150.dll': (2003280, 'bc89636220ad68e1629edbafa5821305bef71dd5c036183854dfb805f035cc58'), 'qcdx11arm64xum7150.dll': (6601256, '502b74ab64f0b4bf617de12c367553aa6e9470e9860c8723ec2e197836cc49b1'), 'qcdx11chpeum7150.dll': (3649088, '8d2d7c5fa0b46085ea69645902fe360034368370f953cf00d61069aa20d1f762'), 'qcdx11x86um7150.dll': (2759432, '31e76c61c4c82c20e68a3fdead7c8c834739a89e099f870387be66a7b405c137'), 'qcdx12arm32um7185.dll': (2811032, '29e3d4b572fbc6c630c6ae269a5c4eca1b8a664184e4e9df8eca1d6e22e195d4'), 'qcdx12arm64xum7150.dll': (8472512, '84a6d5dd5767de0c1c2c63c52a988a3c3eba46a422277c93f7be307188d63450'), 'qcdx12chpeum7150.dll': (4532280, 'dd7a10f931ce12f7a8539b7d927e5ffaa7cd3f0669d82a48951219cd9e67a7f7'), 'qcdx12x86um7150.dll': (3703544, '7b5a2d046256395fded1e52c26553b405593fdd47f766af4b562de9dc46fa15a'), 'qcdxarm32compiler7150.dll': (8122248, '7d728c6814cd3612e73ebfa0eda5e9f40a2cd55fff58c6ecc1741f6e6cc6cd78'), 'qcdxarm64xcompiler7150.dll': (23046080, 'a8126b18fdf2a0d6e4594c5aa77e6dfa16c756329d095bdd9848f61e467ffac8'), 'qcdxchpecompiler7150.dll': (13517904, 'e01ab514427f3acd0bca4ee9b50cf48694f45dcce83dbe4d53303c0f518cf4fd'), 'qcdxkm7150.sys': (2875504, '02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c'), 'qcdxkmsuc7150.mbn': (14272, '7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771'), 'qcdxsdarm32.dll': (912432, '04a88312668ecf518cb33e331973e50af204ee7dc0c6698b586addf2763e8092'), 'qcdxsdarm64x.dll': (5016600, '85b58bfdbae291c27477bb67fda0047114099df6824d5e352276fa5d310dbb7f'), 'qcdxsdchpe.dll': (2920216, '17abb2f1855207c22a0d566cf4295a76f9d1c6001a452a25f231f7400fdde49d'), 'qcdxsdx86.dll': (1278608, '71ab928a33820246980b2bc310140bea7614f3bcc225f1e0a10551c161c4a72e'), 'qcdxx86compiler7150.dll': (10083888, '301b0315294772c71c42d8abdb0fef324ac7007fafd8e9deea479afd6999c5ad'), 'qchdcpumd7150.dll': (72920, '60d984f110f1fad537b6ebf69dd7466044a3532afb17ad636a3fa6f18bd85795'), 'qcvidencarm64xmfth2647150.dll': (1018584, '28eab6561cd2f5ee75235e74b65ff727408756f6a980b3bbbcbf96286d32d7ea'), 'qcvidencarm64xmfthevc7150.dll': (1018584, '56f821ca085d30098b093ecf387ca3a38e485f4e119b9a334a4002a4e1a397ac'), 'qcvidencarm64xum7150.dll': (202352, '5a15a7485ee63f24e318b81387ba4ced0c59c9308afc49ec77b6d3d37574825c'), 'qcvidencmfth2647150.dll': (404696, '380824891e48f815dcfa54440eaf21a67032757cfa63d725f031e6cb7d4a4603'), 'qcvidencmfthevc7150.dll': (404696, 'a1b3edfc2ec5791c60415b9a4df3cf92296f4dd58719c6cf2c8140bf8a0f943f'), 'qcvidencum7150.dll': (89816, '52544c69325d49acd509578f45bbbe6277a40a3e8a0bdc744a8e538fb55f7c3a'), 'qcvidencx86mfth2647150.dll': (449752, 'd88e806072b3d7b27a6c4e801d88519f1e236c4a30523ef14ad3a8bd3a87e553'), 'qcvidencx86mfthevc7150.dll': (449752, '755a6a3f678e844f06c9c45e4ec84bd9020c05e267277eb4aa78e3788059af6f'), 'qcvidencx86um7150.dll': (98008, '3c060d0b061002cbfb10ab5d19f6038a25de21067cfa7cf0fff3e1de564e87e7'), 'qcvss7150.mbn': (1159200, 'da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d')}
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPULANE1-CHAIN-INFFW-NAMED-BINARYLITERAL-GAPS", INF_SHA, PRIST_INF_SHA, SYS_SHA,
            "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d",
            "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771",
            "qcvss7150.mbn", "qcdxkmsuc7150.mbn", "QCDX.Files.NTarm_11",
            "ServiceBinary = %13%\\qcdxkm7150.sys", "0x2a3ec8", "PILRegistration",
            "PanelCfg1BrightnessMinLuminance", "319970"]
    return [t for t in toks if t not in text]

def offs(data, pat):
    out, i = [], data.find(pat)
    while i != -1:
        out.append(i); i = data.find(pat, i + 1)
    return out

def section_of(lines, lineno):
    sec = None
    for i in range(lineno):
        if lines[i].strip().startswith("["):
            sec = lines[i].strip()
    return sec

def runs_a(data):
    out, s = [], None
    for i, b in enumerate(data + b"\x00"):
        if 32 <= b < 127:
            if s is None: s = i
        else:
            if s is not None and i - s >= 4: out.append((s, data[s:i].decode()))
            s = None
    return out

def runs_u(data):
    out, s, ch = [], None, []
    for off in range(0, len(data) - 1, 2):
        lo, hi = data[off], data[off + 1]
        if hi == 0 and 32 <= lo < 127:
            if s is None: s, ch = off, [chr(lo)]
            else: ch.append(chr(lo))
        else:
            if s is not None and len(ch) >= 4: out.append((s, "".join(ch)))
            s, ch = None, []
    if s is not None and len(ch) >= 4: out.append((s, "".join(ch)))
    return out

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPULANE1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(INF_SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {INF_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        # INF identity + structure
        raw = INF.read_bytes() if INF.is_file() else b""
        check(len(raw) == 77110 and hashlib.sha256(raw).hexdigest() == INF_SHA and raw[:2] == b"\xff\xfe",
              "INF staged 77110 sha=f8c319e4... UTF-16LE BOM")
        lines = raw.decode("utf-16").splitlines() if raw else []
        check(len(lines) == 369, f"INF lines=369 (got {len(lines)})")
        headers = [(i + 1, l.strip()) for i, l in enumerate(lines) if l.strip().startswith("[") and l.strip().endswith("]")]
        check(len(headers) == 31 and headers[0] == (14, "[Version]") and headers[-1] == (332, "[Strings]"),
              f"INF headers=31 first14/last332 (got {len(headers)})")
        check(sum(l.lower().count("models") for l in lines) == 0 and lines[98].strip() == "%QC% = QC, NTARM64"
              and lines[100].strip() == "[QC.NTARM64]", "no literal Models; [QC.NTARM64]:101 via :99")

        exp_models = {
            102: "%QC_Device%     = QCDX_Inst,          ACPI\\QCOM143A",
            103: "%QC_Device%     = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A",
            104: "%QC_Device_PAD% = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A&REV_0D13",
            105: "%QC_Device_PAD% = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A&REV_0912",
            106: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150",
            107: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
            108: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150",
        }
        check(all(lines[n - 1].strip() == v for n, v in exp_models.items()),
              "Models entries :102-108 verbatim x7")

        copy_lines = [i + 1 for i, l in enumerate(lines) if l.strip().startswith("CopyFiles")]
        addreg_lines = [i + 1 for i, l in enumerate(lines) if l.strip().startswith("AddReg")]
        addsvc_lines = [i + 1 for i, l in enumerate(lines) if l.strip().startswith("AddService")]
        check(copy_lines == [112, 118, 124, 130, 136], f"CopyFiles directives x5 {copy_lines}")
        check(addreg_lines == [113, 119, 125, 131, 137], f"AddReg directives x5 {addreg_lines}")
        check(addsvc_lines == [243, 246, 249, 252, 255]
              and all(lines[n - 1].strip() == "AddService = QCDX, 0x00000002, QCDX_Service," for n in addsvc_lines),
              f"AddService x5 {addsvc_lines}")
        check(lines[261].strip() == "ServiceBinary = %13%\\qcdxkm7150.sys"
              and lines[256].strip() == "[QCDX_Service]"
              and lines[259].strip() == "StartType     = %SERVICE_DEMAND_START%",
              "Service section :257-262 ServiceBinary %13%\\qcdxkm7150.sys")
        check(lines[28].strip() == "QCDX.Files.NTarm_13   = 13" and lines[29].strip() == "QCDX.Files.NTarm_11   = 11"
              and lines[30].strip() == "QCDX.Files.NTarm_10   = 10, SysWow64", "DestinationDirs :29-33 check")

        # CopyFiles file sections: rows per section (29 total)
        def span_rows(hdr_line, next_hdr):
            return [i for i in range(hdr_line + 1, next_hdr) if lines[i - 1].strip()]
        rows13 = span_rows(292, 307); rows11 = span_rows(307, 313); rows10 = span_rows(313, 323)
        rows102 = span_rows(323, 326); rows103 = span_rows(326, 332)
        check((len(rows13), len(rows11), len(rows10), len(rows102), len(rows103)) == (13, 4, 7, 1, 4)
              and len(rows13 + rows11 + rows10 + rows102 + rows103) == 29,
              f"CopyFiles file-lines 13/4/7/1/4=29 (got {len(rows13)}/{len(rows11)}/{len(rows10)}/{len(rows102)}/{len(rows103)})")
        check(lines[292].strip() == "qcdxkm7150.sys" and section_of(lines, 293) == "[QCDX.Files.NTarm_13]",
              ":293 qcdxkm7150.sys NTarm_13 DIRID13")
        check(lines[309].strip() == "qcvss7150.mbn,,,            0x00004000"
              and lines[310].strip() == "qcdxkmsuc7150.mbn,,,        0x00004000"
              and section_of(lines, 310) == "[QCDX.Files.NTarm_11]" and section_of(lines, 311) == "[QCDX.Files.NTarm_11]",
              ":310/:311 mbn NTarm_11 DIRID11")
        check(lines[59].strip() == "qcvss7150.mbn              = 0,," and section_of(lines, 60) == "[SourceDisksFiles]"
              and sum(l.lower().count(".mbn") for l in lines) == 4, ".mbn INF x4 :60/:61/:310/:311")
        check(lines[288].strip() == "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200"
              and lines[289].strip() == "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970",
              "PanelcfgOverrides :289=200 :290=319970")

        # pristine compare
        praw = (PRIST / "qcdx7150.inf").read_bytes() if (PRIST / "qcdx7150.inf").is_file() else b""
        plines = praw.decode("utf-16").splitlines() if praw else []
        check(len(praw) == 77692 and hashlib.sha256(praw).hexdigest() == PRIST_INF_SHA and len(plines) == 368
              and [i + 1 for i, l in enumerate(plines) if ".mbn" in l.lower()] == [60, 61, 309, 310],
              "pristine INF 77692 sha=94734ad4... 368 lines mbn[60,61,309,310]")
        for name in ["qcvss7150.mbn", "qcdxkmsuc7150.mbn", "qcdxkm7150.sys", "qcdx7150.cat"]:
            check((DXKM / name).read_bytes() == (PRIST / name).read_bytes(), f"staged==pristine {name}")
        check((DXKM / "qcdx7150.inf").read_bytes() != (PRIST / "qcdx7150.inf").read_bytes(), "staged INF != pristine INF")

        # DXKM inventory (hash all 31; assert 29-file table + 7150-filename x0 in sys/dll)
        allfiles = sorted(p for p in DXKM.iterdir() if p.is_file())
        exts = {}
        for p in allfiles: exts[p.suffix.lower()] = exts.get(p.suffix.lower(), 0) + 1
        check(len(allfiles) == 31 and exts == {".sys": 1, ".dll": 26, ".mbn": 2, ".inf": 1, ".cat": 1},
              f"DXKM dir 31 files ext={exts}")
        bad7150 = []
        for name, (size, sha) in DXKM29.items():
            p = DXKM / name
            b = p.read_bytes() if p.is_file() else b""
            if not (len(b) == size and hashlib.sha256(b).hexdigest() == sha):
                check(False, f"inventory {name} size/sha")
            if p.suffix.lower() in (".sys", ".dll"):
                for t in ("qcvss7150", "qcdxkmsuc7150"):
                    if b.count(t.encode()) or b.count(t.encode("utf-16le")):
                        bad7150.append((name, t))
        check(not bad7150, f"7150 filenames x0 A/U in all 27 sys/dll (bad={bad7150})")
        check(not FAILURES or all("inventory" not in f for f in FAILURES), "DXKM29 size/sha table x29 all match")

        # DXKM sys string census
        data = SYS.read_bytes() if SYS.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SYS_SHA, "DXKM sys 2875504 sha=02b3e5ab...")
        tok_exp = {
            ("SecureUcodeLoad", "A"): [0x2a3ec8], ("SecureUcodeAuthenticate", "A"): [0x2a3ed8],
            ("LoadImage", "A"): [], ("AuthenticateImage", "A"): [], ("VerifyImage", "A"): [],
            ("LoadAndReset", "A"): [0x2ad1e9, 0x2ad219, 0x2ad270, 0x2ad2b8, 0x2adef4, 0x2adf2c],
            ("TZ_AUTH", "A"): [0x2ad248, 0x2ad290],
            ("LOAD_IMAGE", "A"): [0x2ad4ad, 0x2ad57b, 0x2ad5b3, 0x2ad5fa, 0x2ad632],
            ("PILRegistration", "A"): [0x2a3cc0], ("PILActivation", "A"): [0x2a3cd0],
            ("PIL", "A"): [0x2a3cc0, 0x2a3cd0, 0x2ad244, 0x2ad28c, 0x2ad4a6, 0x2ad574, 0x2ad5ac, 0x2ad5f4, 0x2ad62c],
            ("IOCTL_PIL", "A"): [0x2ad23e, 0x2ad286, 0x2ad4a0, 0x2ad56e, 0x2ad5a6, 0x2ad5ee, 0x2ad626],
            ("Gmu", "A"): [0x1490ca, 0x149113, 0x14911f, 0x149134, 0x14914c, 0x14915b, 0x16a99a, 0x16a9cc, 0x16a9da, 0x16a9e6,
                          0x16aab6, 0x16aac2, 0x16aad7, 0x16aaef, 0x16aafe, 0x2a3148, 0x2a3150, 0x2a3160, 0x2a3d0f, 0x2a3d1f],
            ("7150", "A"): [], ("qcvss7150", "A"): [], ("qcdxkmsuc7150", "A"): [],
            (".mbn", "A"): [0x2a66b8], ("\\SystemRoot", "A"): [0x13da30],
            ("qcdxkmsuc", "U"): [0x2a3e28, 0x2a3e50, 0x2a3e78, 0x2a3ea0],
            ("\\SystemRoot", "U"): [0x142fd0, 0x143030, 0x18a7c0, 0x18b270, 0x18b330],
            ("qcdxsrmstore.dat", "U"): [0x142ffa, 0x14305a],
            ("qcvss7150", "U"): [], ("7150", "U"): [], ("PIL", "U"): [], ("Gmu", "U"): [],
        }
        for (tok, enc), exp in tok_exp.items():
            pat = tok.encode() if enc == "A" else tok.encode("utf-16le")
            check(offs(data, pat) == exp, f"token {tok!r} {enc} x{len(exp)} offsets(first)={[hex(x) for x in exp[:3]]}...")
        check(len(offs(data, ".mbn".encode("utf-16le"))) == 18 and len(offs(data, "qcvss".encode("utf-16le"))) == 13,
              ".mbn U x18, qcvss U x13 (other-SoC tables)")
        ra, ru = runs_a(data), runs_u(data)
        check(not any("PIL" in s and "gmu" in s.lower() for _, s in ra + ru),
              "PIL+Gmu both-in-one-run x0 A/U")
        check(any(s == "PILRegistration" and o == 0x2a3cc0 for o, s in ra)
              and any(s == "DisableGmuCG" and o == 0x2a3d08 for o, s in ra)
              and 0x2a3d08 - 0x2a3cd0 == 56, "PILAct->DisableGmuCG proximity 56B adjacency only")
        check(any(s == "\\SystemRoot\\system32\\qcdxsrmstore.dat" for _, s in ru)
              and any(s == "\\SystemRoot\\System32\\drivers\\paneldriver.sys" for _, s in ru),
              "SystemRoot U runs dat/paneldriver verbatim")

        # companion scopes
        targets = ["qcdxsrmstore.dat", "paneldriver.sys", "bridgedriver.sys", "qcdispproxy.sys"]
        for scope, expn in [(ROOT / "vendor/drivers/Drivers/Graphics", 31),
                            (ROOT / "vendor/drivers", 770),
                            (ROOT / "tmp/phase-drivers2/moorea-pristine/Drivers/Graphics", 31)]:
            allf = [p for p in scope.rglob("*") if p.is_file()]
            hits = {t: len([p for p in allf if p.name.lower() == t]) for t in targets}
            check(len(allf) == expn and all(v == 0 for v in hits.values()),
                  f"companions x0 in {scope.relative_to(ROOT)} files={len(allf)} hits={hits}")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPULANE1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
