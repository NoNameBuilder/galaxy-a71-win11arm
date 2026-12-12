#!/usr/bin/env python3
"""SDDGPT1 harness: stdlib only. Live re-scan/re-parse vs SDDGPT1-AUDIT.md tokens.
--seed flips VERDICT in a tmp copy -> FAIL rc1 (self-cleaned)."""
import hashlib, os, re, struct, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "SDDGPT1-AUDIT.md")
PIT = os.path.join(ROOT, "tmp/phase-flash-pit.txt")
DPULL = "/home/signalss/a71/tmp/work/device-pull"
ART = "/home/signalss/a71/artifacts/android"
HARV = "/home/signalss/a71/tmp/harvest2/out"
BAKGPT = os.path.join(ROOT, "tmp/phase-winpe-real1/disk.img.bak-gpt")
GPT_HEADS = [f"{ART}/gpt-head.bin", f"{DPULL}/gpt-head.bin",
             f"{DPULL}/gpt-sda-head-before-rename.bin", f"{DPULL}/gpt-sda-tail-before-rename.bin",
             f"{DPULL}/gpt-after-rename.bin", f"{HARV}/gpt-tail.bin"]
GPT_TAILIDX = [f"{ART}/gpt-tail.bin", f"{DPULL}/gpt-tail.bin"]
KNOWN8 = {os.path.abspath(p) for p in GPT_HEADS + GPT_TAILIDX}
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=SDDGPT-NOT-ON-DISK",
                "SDD_GPT_BLOBS=0 SDD_DIGIT_NAMED=0 LUN3_NAMED=0 BYNAME_SDD_GPT=UNVERIFIED",
                "PIT_LOGFS_ENTRY=59 PIT_LOGFS_ID=52 PIT_LOGFS_OFFBLK=3817 PIT_LOGFS_CNTBLK=2048 PIT_LOGFS_BYTES=8388608 PIT_LOGFS_FILEOFF=3 PIT_FLASH=logfs_ufs_8mb.bin",
                "EXPECTED_SDD16_IDX=16 EXPECTED_GPT_NAME=logfs EXPECTED_GPT_SIZE=8388608",
                "BOOTLOG_COUNTS=sda32,sdb2,sdc2,sdd28",
                "SCOPES_SNAPSHOT=project_excl:31631,a71:97458,artifacts_android:5,device_pull:50,harvest_out:6",
                "SCAN64K_CITED_FILES=61 SCAN64K_CITED_EFI_HITS=6 SCAN64K_METHOD=first65536_bytes_sector_aligned_valid_header SCAN64K_RAW_OCCURRENCES_CITED=7",
                "BIN_EFI64K_PROJECT=0 BIN_EFI64K_A71=6 BIN_FILES_SNAPSHOT=project:23,a71:200",
                "GPT_BINS_PARSED=8 GPT_LUN_ATTRIBUTION=sda_LUN0_all GPT_ENTRIES_EACH=36 GPT_POPULATED_PARSED=32 GPT_IDX16_SDA=dqmdbg GPT_LOGFS_ROWS_ALL=0",
                "GPT_HEAD_SHA256=5baa27ff4c1682938c522445ff21237a5c4d2b4858063371090a4b33e7d5571b",
                "GPT_TAIL_SLICE_SHA256=5d354c9d30951a3b2e6beeaf0d710e0c913c2f480e2f23407d37115b24fc0599",
                "PIT_SHA256=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8 PIT_SIZE=23324",
                "BAKGPT_SIZE=22016 BAKGPT_SHA256_16=8c35ed77d232dd06 BAKGPT_ENTRIES=ESP,userdata BAKGPT_LOGFS=NOT-IN-TABLE BAKGPT_CLASS=HOST-BUILT-EXCLUDED",
                "SDDGPT_TOKEN=SDD-GPT-NOT-ON-DISK"):
        chk(tok in text, f"{label} token {tok!r}")

def proj_excluded(rel):
    return (rel == "SDDGPT1-AUDIT.md" or rel == "scripts/test-sddgpt1.py"
            or rel.startswith("logs/phase-sddgpt1-") or rel == "tmp/phase-sddgpt1"
            or rel.startswith("tmp/phase-sddgpt1/"))

def walk_files(root, exclude_proj=False):
    out = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in (".git", "Build")]
        for f in fn:
            p = os.path.join(dp, f)
            if exclude_proj and proj_excluded(os.path.relpath(p, ROOT)): continue
            out.append(p)
    return out

def parse_gpt(path, sec=4096):
    d = open(path, "rb").read(); hdr = d.find(b"EFI PART")
    if hdr < 0: return d, hdr, None, []
    cur, bak = struct.unpack_from("<QQ", d, hdr + 24)
    pelba, num, esz = struct.unpack_from("<QII", d, hdr + 72)
    eoff = hdr + (pelba - cur) * sec
    rows = []
    if 0 <= eoff < len(d) and 0 < num <= 1024 and 56 <= esz <= 512:
        for i in range(num):
            e = d[eoff + i * esz:eoff + (i + 1) * esz]
            if len(e) < 56 or e[:16] == b"\x00" * 16: continue
            f, la = struct.unpack_from("<QQ", e, 32)
            nm = e[56:128].decode("utf-16le", errors="ignore").split("\x00")[0]
            rows.append((i + 1, nm, f, la, (la - f + 1) * sec))
    return d, hdr, (cur, bak, pelba, num, esz, eoff), rows

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

def valid_gpt_offsets(head):
    # sector-aligned `EFI PART` with sane rev=0x00010000 / hdrsize=92.
    # (xbl.elf embeds one stray unaligned string with rev/hdrsize=0.)
    out = []; i = head.find(b"EFI PART")
    while i >= 0:
        if i % 512 == 0 and i + 16 <= len(head) and struct.unpack_from("<II", head, i + 8) == (65536, 92):
            out.append(i)
        i = head.find(b"EFI PART", i + 1)
    return out

def run_checks():
    check_audit_text(open(AUDIT, errors="ignore").read(), "audit")
    # cited dump dirs: exact recursive file counts (read-only dumps)
    cited = {}
    for name, r in (("artifacts", ART), ("device_pull", DPULL), ("harvest", HARV)):
        cited[name] = walk_files(r)
        print(name, "files", len(cited[name]), flush=True)
    chk((len(cited["artifacts"]), len(cited["device_pull"]), len(cited["harvest"])) == (5, 50, 6),
        "cited dirs files=5,50,6")
    allcited = cited["artifacts"] + cited["device_pull"] + cited["harvest"]
    chk(len(allcited) == 61, "cited files total=61")
    # first-64KiB EFI PART scan over every cited-dir file
    hits64 = {}; raw64 = 0
    for p in allcited:
        try: head = open(p, "rb").read(65536)
        except OSError: continue
        raw64 += head.count(b"EFI PART")
        v = valid_gpt_offsets(head)
        if v: hits64[os.path.abspath(p)] = v[0]
    chk(raw64 == 7, f"scan64k cited raw EFI PART occurrences={raw64} == 7 (6 valid + xbl.elf stray@48812)")
    want64 = {f"{ART}/gpt-head.bin": 4096, f"{ART}/gpt-tail.bin": 8192,
              f"{DPULL}/gpt-after-rename.bin": 0, f"{DPULL}/gpt-head.bin": 4096,
              f"{DPULL}/gpt-sda-head-before-rename.bin": 4096, f"{DPULL}/gpt-tail.bin": 8192}
    want64 = {os.path.abspath(k): v for k, v in want64.items()}
    chk(hits64 == want64, f"scan64k cited EFI hits={sorted(hits64.values())} paths==known6")
    # parse the 8 known sda GPT bins (stdlib struct)
    for p in GPT_HEADS:
        d, hdr, h, rows = parse_gpt(p)
        ok = (h is not None and h[3] == 36 and len(rows) == 32
              and rows[15] == (16, "dqmdbg", 42507, 46602, 16777216)
              and rows[21] == (22, "recovery", 119819, 140015, 82726912)
              and rows[31][1] in ("userdata", "darwin")
              and not any("log" in r[1].lower() for r in rows))
        chk(ok, f"GPT sda {os.path.basename(p)} num=36 pop=32 idx16=dqmdbg no-logfs idx32={rows[31][1] if len(rows)>31 else '?'}")
    for p in GPT_TAILIDX:
        d, hdr, h, rows = parse_gpt(p)
        chk(len(d) == 12288 and hdr == 8192 and h and h[0] == 31218687 and h[1] == 1 and h[3] == 36
            and not rows and d.find("modemst1".encode("utf-16le")) < 0,
            f"GPT tail slice {os.path.basename(p)} hdr-only entries-absent")
    chk(sha(GPT_HEADS[0]) == "5baa27ff4c1682938c522445ff21237a5c4d2b4858063371090a4b33e7d5571b",
        "gpt-head sha256 full")
    chk(sha(GPT_TAILIDX[0]) == "5d354c9d30951a3b2e6beeaf0d710e0c913c2f480e2f23407d37115b24fc0599"
        and sha(GPT_TAILIDX[0]) == sha(GPT_TAILIDX[1]), "gpt-tail slice sha256 x2 identical")
    # project bak-gpt (host-built, excluded): 512-B GPT, ESP+userdata only
    d, hdr, h, rows = parse_gpt(BAKGPT, sec=512)
    chk(os.path.getsize(BAKGPT) == 22016 and sha(BAKGPT).startswith("8c35ed77d232dd06")
        and hdr == 512 and [r[1] for r in rows] == ["ESP", "userdata"]
        and rows[0][4] == 134217728 and not any("log" in r[1].lower() for r in rows),
        "bak-gpt ESP/userdata no-logfs host-built")
    # name sweep invariants over project(excl deliverables)+a71 trees
    proj = walk_files(ROOT, exclude_proj=True); a71 = walk_files("/home/signalss/a71")
    print(f"live files project_excl={len(proj)} a71={len(a71)} (volatile totals, snapshot quoted in audit)", flush=True)
    sdd_digit = [p for p in proj + a71 if re.search(r"sdd\d", os.path.basename(p), re.I)]
    lun3 = [p for p in proj + a71 if "lun3" in os.path.basename(p).lower()]
    gpt_bins = [p for p in proj + a71 if re.search(r"gpt.*\.bin$", os.path.basename(p), re.I)]
    chk(not sdd_digit and not lun3, f"name sweep sdd<digit>=0 lun3=0 (got {len(sdd_digit)}/{len(lun3)})")
    chk({os.path.abspath(p) for p in gpt_bins} == KNOWN8, f"gpt*.bin files==known8 (got {len(gpt_bins)})")
    # .bin-wide first-64KiB EFI scan: project 0 hits, a71 exactly known6
    for label, files, want in (("project", proj, {}), ("a71", a71, want64)):
        hh = {}
        for p in files:
            if not p.lower().endswith(".bin"): continue
            try: head = open(p, "rb").read(65536)
            except OSError: continue
            v = valid_gpt_offsets(head)
            if v: hh[os.path.abspath(p)] = v[0]
        chk(hh == want, f".bin scan64k {label} EFI hits=={len(want)} (got {len(hh)})")
    # PIT #59 live spot-check
    chk(os.path.getsize(PIT) == 23324 and sha(PIT) ==
        "c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8", "PIT size+sha256")
    plines = open(PIT, errors="ignore").read().splitlines()
    blk = plines[914:927]
    chk(blk[0] == "--- Entry #59 ---" and "Identifier: 52" in blk and "Partition Block Size/Offset: 3817" in blk
        and "Partition Block Count: 2048" in blk and "File Offset (Obsolete): 3" in blk
        and "Partition Name: LOGFS" in blk and "Flash Filename: logfs_ufs_8mb.bin" in blk
        and 2048 * 4096 == 8388608, "PIT entry59 LOGFS id52 off3817 cnt2048 bytes8388608")
    # boot-log priority counts
    blog = open(f"{DPULL}/last_kmsg.txt", errors="ignore").read().splitlines()
    for dev, want, ln in (("sda", 32, 7599), ("sdd", 28, 7604)):
        toks = re.findall(rf"\b{dev}\d+\b", blog[ln - 1])
        chk(len(toks) == want and toks[0] == f"{dev}1" and toks[-1] == f"{dev}{want}",
            f"bootlog :{ln} {dev} count={len(toks)} == {want}")
    chk(not os.path.exists(os.path.join(ROOT, "tmp/phase-sddgpt1/seed-SDDGPT1-AUDIT.md")), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = os.path.join(ROOT, "tmp/phase-sddgpt1"); os.makedirs(tmp, exist_ok=True)
        seed = os.path.join(tmp, "seed-SDDGPT1-AUDIT.md")
        open(seed, "w").write(open(AUDIT, errors="ignore").read().replace(
            "VERDICT=SDDGPT-NOT-ON-DISK", "VERDICT=SDDGPT-VERIFIED"))
        before = len(fails)
        check_audit_text(open(seed, errors="ignore").read(), "seed")
        os.unlink(seed)
        print("SEED-RESULT", "FAIL rc1 as required" if len(fails) > before else "UNEXPECTED PASS")
        return 1 if len(fails) > before else 0
    run_checks()
    print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
