#!/usr/bin/env python3
"""PITMAP1 harness: stdlib only. Live PIT/GPT/bootlog re-parse vs PITMAP1-AUDIT.md tokens.
--seed flips PIT_ENTRIES=74->73 in a tmp copy -> FAIL rc1 (self-cleaned)."""
import hashlib, pathlib, re, struct, sys, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "PITMAP1-AUDIT.md"
PIT = ROOT / "tmp/phase-flash-pit.txt"
DPULL = pathlib.Path("/home/signalss/a71/tmp/work/device-pull")
ART = pathlib.Path("/home/signalss/a71/artifacts/android")
HARV = pathlib.Path("/home/signalss/a71/tmp/harvest2/out")
GPT_PARSED = [(ART/"gpt-head.bin",32,[]),(DPULL/"gpt-head.bin",32,[]),
              (DPULL/"gpt-sda-head-before-rename.bin",32,[]),
              (DPULL/"gpt-sda-tail-before-rename.bin",32,[]),
              (DPULL/"gpt-after-rename.bin",31,["darwin"]),(HARV/"gpt-tail.bin",31,["darwin"])]
GPT_HDRONLY = [ART/"gpt-tail.bin", DPULL/"gpt-tail.bin"]
fails = []

def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: fails.append(msg)

def check_audit_text(text, label):
    for tok in ("VERDICT=PITMAP-TABLE-NAMED",
                "PIT_SIZE=23324 PIT_SHA256=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8 PIT_MATCH_LOGFS3=YES PIT_ENTRIES=74 PIT_DISTINCT_NAMES=72",
                "PIT_LOGFS_ENTRY=59 PIT_LOGFS_ID=52 PIT_LOGFS_OFFBLK=3817 PIT_LOGFS_CNTBLK=2048 PIT_LOGFS_BYTES=8388608 PIT_LOGFS_GRP=3 PIT_LOGFS_FLASH=logfs_ufs_8mb.bin PIT_LOGFS_CORE_ORDINAL=16",
                "PIT_BOOT_ENTRY=20 PIT_BOOT_ID=21 PIT_BOOT_OFFBLK=103435 PIT_BOOT_CNTBLK=16384 PIT_BOOT_BYTES=67108864 PIT_BOOT_GRP=0",
                "PIT_RECOVERY_ENTRY=21 PIT_RECOVERY_ID=22 PIT_RECOVERY_OFFBLK=119819 PIT_RECOVERY_CNTBLK=20197 PIT_RECOVERY_BYTES=82726912 PIT_RECOVERY_GRP=0 BOOT_RECOVERY_ROWS=2",
                "PIT_GROUPS=0:36,1:4,2:4,3:30 PIT_CORE_COUNTS=32,2,2,28",
                "PIT_SORTED_CORE=YES PIT_FILEORDER_DESCENTS=4 PIT_OVERLAPS_ALL=0 PIT_OVERLAPS_CORE=0 PIT_ZERO_CNT_ROWS=2",
                "GPT_SDA_BLOBS=8 GPT_PARSED_BLOBS=6 GPT_HEADERONLY_BLOBS=2 GPT_POP_EACH=32 GPT_IDX16_SDA=dqmdbg GPT_LOGFS_ROWS=0",
                "GPT_VS_PITG0_DISTINCT_MATCH=32 GPT_VS_PITG0_DISTINCT_MISMATCH=1 GPT_VS_PITG0_DISTINCT_MISMATCH_NAMES=DARWIN GPT_VS_PITG0_PERROW_MATCH=190 GPT_VS_PITG0_PERROW_MISMATCH=2 GPT_VS_PITG0_PERROW_TOTAL=192 GPT_CANONICAL_MATCH=32 GPT_CANONICAL_MISMATCH=0",
                "BOOTLOG_COUNTS=sda32,sdb2,sdc2,sdd28"):
        chk(tok in text, f"{label} token {tok!r}")

def pit_entries():
    lines = PIT.read_text(errors="ignore").splitlines()
    ents, cur = [], None
    for ln, l in enumerate(lines, 1):
        m = re.match(r"--- Entry #(\d+) ---", l)
        if m: cur = {"idx": int(m.group(1)), "line": ln}; ents.append(cur); continue
        if cur is None: continue
        for k in ("Identifier", "File Offset (Obsolete)", "Partition Block Size/Offset",
                  "Partition Block Count", "Partition Name", "Flash Filename"):
            if l.startswith(k + ":"): cur[k] = l.split(":", 1)[1].strip()
    for e in ents:
        e["id"] = int(e["Identifier"]); e["grp"] = int(e["File Offset (Obsolete)"])
        e["off"] = int(e["Partition Block Size/Offset"]); e["cnt"] = int(e["Partition Block Count"])
        e["name"] = e["Partition Name"]; e["bytes"] = e["cnt"] * 4096
    return lines, ents

def is_meta(name): return bool(re.match(r"(PGPT|SGPT)\d+$", name)) or name in ("PIT", "MD5")

def parse_gpt(path, sec=4096):
    d = path.read_bytes(); hdr = d.find(b"EFI PART")
    if hdr < 0: return d, hdr, None, []
    cur, bak = struct.unpack_from("<QQ", d, hdr + 24)
    pelba, num, esz = struct.unpack_from("<QII", d, hdr + 72)
    eoff = hdr + (pelba - cur) * sec
    rows = []
    if 0 <= eoff < len(d) and 0 < num <= 1024 and 56 <= esz <= 512:
        for i in range(num):
            e = d[eoff + i*esz:eoff + (i+1)*esz]
            if len(e) < 56 or e[:16] == b"\x00"*16: continue
            f, la = struct.unpack_from("<QQ", e, 32)
            nm = e[56:128].decode("utf-16le", errors="ignore").split("\x00")[0]
            rows.append((i+1, nm, f, la, (la-f+1)*sec))
    return d, hdr, (cur, bak, pelba, num, esz, eoff), rows

def overlaps(arr):
    n = 0
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            a, b = arr[i], arr[j]
            if a["cnt"] == 0 or b["cnt"] == 0: continue
            if a["off"] < b["off"]+b["cnt"] and b["off"] < a["off"]+a["cnt"]: n += 1
    return n

def run_checks():
    text = AUDIT.read_text(errors="ignore"); check_audit_text(text, "audit")
    chk(PIT.stat().st_size == 23324, "PIT size=23324")
    chk(hashlib.sha256(PIT.read_bytes()).hexdigest() ==
        "c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8", "PIT sha256 MATCH LOGFS3")
    lines, ents = pit_entries()
    chk(len(ents) == 74 and "Entry Count: 74" in lines and "Logic unit count: 4" in lines, f"PIT entries={len(ents)} == 74 header")
    chk(len({e['name'] for e in ents}) == 72, "PIT distinct names=72 (XBL/XBL_CONFIG x2 LUN1/LUN2)")
    # LOGFS row exact
    logfs = [e for e in ents if e["name"] == "LOGFS"]
    chk(len(logfs) == 1 and logfs[0]["idx"] == 59 and logfs[0]["line"] == 915 and logfs[0]["id"] == 52
        and logfs[0]["off"] == 3817 and logfs[0]["cnt"] == 2048 and logfs[0]["bytes"] == 8388608
        and logfs[0]["grp"] == 3 and logfs[0]["Flash Filename"] == "logfs_ufs_8mb.bin", f"PIT LOGFS row {logfs}")
    # boot/recovery rows exact (name contains, case-insens.)
    br = [(e["idx"], e["id"], e["name"], e["grp"], e["off"], e["cnt"], e["bytes"])
          for e in ents if "BOOT" in e["name"].upper() or "RECOVERY" in e["name"].upper()]
    chk(br == [(20, 21, "BOOT", 0, 103435, 16384, 67108864),
               (21, 22, "RECOVERY", 0, 119819, 20197, 82726912)], f"BOOT/RECOVERY rows={br}")
    # groups / core / ordinals
    groups = {g: [e for e in ents if e["grp"] == g] for g in (0,1,2,3)}
    core = {g: [e for e in v if not is_meta(e["name"])] for g, v in groups.items()}
    chk({g: len(v) for g, v in groups.items()} == {0:36,1:4,2:4,3:30}, "PIT groups 0:36,1:4,2:4,3:30")
    chk([len(core[g]) for g in (0,1,2,3)] == [32,2,2,28], "PIT core counts 32,2,2,28")
    chk(core[3][4]["name"] == "ABL" and core[3][15]["name"] == "LOGFS" and core[3][15]["idx"] == 59,
        "group3 core ABL ordinal5 LOGFS ordinal16")
    # sorted / descents / overlaps (half-open pairs within group, zero-cnt skipped)
    desc = []
    for g in (0,1,2,3):
        v = groups[g]
        desc += [(v[i]["idx"], v[i+1]["idx"]) for i in range(len(v)-1) if v[i+1]["off"] < v[i]["off"]]
    chk(all([e["off"] for e in core[g]] == sorted(e["off"] for e in core[g]) for g in core), "core file-order offset ascending each group")
    chk(desc == [(31,32),(37,38),(41,42),(71,72)], f"all-entries descents={desc} (core->PGPT each group)")
    chk(sum(overlaps(groups[g]) for g in groups) == 0 and sum(overlaps(core[g]) for g in core) == 0, "overlaps all=0 core=0")
    chk([(e["idx"],e["name"]) for e in ents if e["cnt"] == 0] == [(31,"USERDATA"),(71,"PAD")], "zero-cnt rows USERDATA#31 PAD#71")
    # full-table lines present in audit (idx|id|grp|name|off|cnt|bytes)
    missing = [e["idx"] for e in ents if f"| {e['idx']} | {e['id']} | {e['grp']} | {e['name']} | {e['off']} | {e['cnt']} | {e['bytes']} |" not in text]
    chk(not missing, f"full 74-row table in audit missing={missing}")
    # GPT cross-check vs PIT group0 names (upper-folded names only)
    pit_g0 = {e["name"].upper() for e in groups[0]}; pit_all = {e["name"].upper() for e in ents}
    distinct = set(); per_match = per_mis = 0
    for p, want_match, want_mis in GPT_PARSED:
        d, hdr, h, rows = parse_gpt(p)
        names = [r[1] for r in rows]; distinct.update(n.upper() for n in names)
        m = sum(1 for n in names if n.upper() in pit_g0); mis = [n for n in names if n.upper() not in pit_g0]
        per_match += m; per_mis += len(mis)
        chk(h and h[3] == 36 and len(rows) == 32 and rows[15][1] == "dqmdbg" and not any("log" in n.lower() for n in names)
            and m == want_match and mis == want_mis, f"GPT {p.name} pop32 idx16=dqmdbg match={m} mismatch={mis}")
    for p in GPT_HDRONLY:
        d, hdr, h, rows = parse_gpt(p)
        chk(len(d) == 12288 and hdr == 8192 and h and h[3] == 36 and not rows, f"GPT header-only {p} entries absent")
    chk((per_match, per_mis, per_match+per_mis) == (190, 2, 192), f"GPT per-row vs PITg0 match={per_match} mismatch={per_mis}")
    chk(len(distinct) == 33 and sorted(distinct-pit_g0) == ["DARWIN"] and len(distinct & pit_g0) == 32
        and sorted(distinct-pit_all) == ["DARWIN"], "GPT distinct vs PIT match32 mismatch DARWIN")
    d, hdr, h, rows = parse_gpt(GPT_PARSED[0][0]); cnames = {r[1].upper() for r in rows}
    chk(len(cnames) == 32 and cnames <= pit_g0 and pit_g0 - cnames == {"PGPT0","PIT","MD5","SGPT0"},
        "canonical sda GPT subset PITg0, PITg0-minus-GPT=meta4")
    chk(not any(e["name"] == "LOGFS" for e in ents if e["grp"] == 0), "LOGFS not in PIT group0/sda")
    # boot-log priority counts corroborate core counts
    blog = (DPULL/"last_kmsg.txt").read_text(errors="ignore").splitlines()
    for dev, want, ln in (("sda",32,7599),("sdb",2,7594),("sdc",2,7593),("sdd",28,7604)):
        toks = re.findall(rf"\b{dev}\d+\b", blog[ln-1])
        chk(len(toks) == want and toks[0] == f"{dev}1" and toks[-1] == f"{dev}{want}", f"bootlog :{ln} {dev} count={len(toks)}")
    chk(not (ROOT/"tmp/phase-pitmap1/seed-PITMAP1-AUDIT.md").exists(), "no seed leftover")

def main():
    if "--seed" in sys.argv:
        tmp = ROOT/"tmp/phase-pitmap1"; tmp.mkdir(parents=True, exist_ok=True)
        seed = tmp/"seed-PITMAP1-AUDIT.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace("PIT_ENTRIES=74", "PIT_ENTRIES=73", 1))
        before = len(fails); check_audit_text(seed.read_text(errors="ignore"), "seed")
        seed.unlink(missing_ok=True)
        print("SEED-RESULT", "FAIL rc1 as required" if len(fails) > before else "UNEXPECTED PASS")
        return 1 if len(fails) > before else 0
    run_checks(); print("RESULT", "PASS" if not fails else f"FAIL n={len(fails)}")
    return 1 if fails else 0

if __name__ == "__main__": sys.exit(main())
