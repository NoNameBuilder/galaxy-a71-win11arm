#!/usr/bin/env python3
"""PHONEREADY39 harness (stdlib only, nice -n 10, <=60s, reads only).
Re-validates PHONE-READY.md: S1 SUPPLY-SOURCE-FOUND + CP/CSC/HOME_CSC
tokens live; S2 `AP-PRESENT: YES` token form as found + meta AP name
+ 5853721210 live; stale wording absent; cap lines <=52 (got 52);
user/gate/photo vs DEVSESS39/PHOTOREC37. Env PHONEREADY39_PHONE=<path>.
--seed: flip SUPPLY-SOURCE-FOUND->SUPPLY-SOURCE-LOST in
tmp/phase-phoneready39/ copy -> FAIL rc1 expected. Exit 0/1/2.
"""
import hashlib, os, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready39"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_SHA = "5f90a4accbfacb0f80ce26c36d89a0763f912228"
H38PHONE = "9e99e450a89a692f4df4c74cdd0f9071b978b7bf"
H41STOCK = "f84f38cf356fcb10d8dc0ec121b129b1e02f12b5"
H37PROBE = "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea"
H_DEV39 = "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b"
H_DEV38 = "0a1a50d0490fe816f3232a587f84af70e4927d56"
H40STOCK = "fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466"
H37PHONE = "45cb09838371c3630578f654411dc52fe5c5a62e"
H36PHONE = "627871049c702d252f444767e810e6df7c1eb1ca"
H39STOCK = "602e99cc7348bc19f929ecffda51e51e50c3ee0b"
H_DEV37 = "284f6d29fdc953532a21600ef5806147f109bac4"
H35PROBE = "15b63f7062dd51c688103bc94a31935d64574298"
PHOTO_SHA = "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
STOCK_SHA = "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"
PHONE_TOKENS = [
 SUPPLY, CP_TOK, CSC_TOK, HOME_TOK, "CP-PRESENT: NO", "CSC-PRESENT: NO",
 "HOME_CSC-PRESENT: NO", "slot readiness 2/4", "user download same-package needed",
 "`AP-PRESENT: YES`", "AP-PRESENT: YES", AP_META,
 "It is present locally now (5853721210 B)",
 "until same-package CP+CSC arrive the phone may not boot Android after a `--BOOT` flash",
 "CSC/OJM-only or BL-only files cannot restore the boot partition.",
 "Do not invent restore steps — ask the agent.",
 "Model must be SM-A715F only. Battery at least 50%.",
 "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet.",
 "do not reflash boot10/boot11 just to recreate Stage 0.",
 "Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F.",
 "Alt entry (agent): from recovery `adb reboot download`",
 "Use a USB data cable (not charge-only), plugged directly into the computer.",
 "`sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash.",
 "heimdall detect", "heimdall print-pit > tmp/phase-flash-pit.txt",
 "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.",
 "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
 "BOOT raw_token=... parsed_int=...",
 "`BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size in raw `tmp/phase-flash-pit.txt`, no abort.",
 "Gate: img size must be ≤ BOOT size else STOP — do not flash.",
 "img size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
 "photograph the FULL screen, top to bottom, all lines, no crop.",
 "After `BOOT upload successful`, run no reboot command: the phone reboots itself.",
 "Fill PHOTO-INTAKE.md (one form per flash + boot)",
 "Agent transcribes all visible lines (hex verbatim, last line first) and records outcome class (A)/(B)/(C).",
 "No positive `heimdall detect`: stop. Do not retry blindly.",
 "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until power-off",
]
PHONE_ABSENT = [AP_NONMETA, "It is not present locally yet"]
AUDIT_TOKENS = [
 "RUNBOOK-CURRENT", "RUNBOOK-STALE", "PHONEREADY39", "PHONEREADY38", "STOCKREADY41", "PHOTOREC37", "DEVSESS39", "SUPPLY-SOURCE-FOUND",
 SUPPLY, "AP-PRESENT: YES", "`AP-PRESENT: YES`", "lines <=52 (got 52)", PHONE_SHA,
 HEAD_SHA, "5f90a4a", H38PHONE, "9e99e45", H41STOCK, "f84f38c", H37PROBE, "8aa079a", H_DEV39, "feb60d1", H_DEV38, "0a1a50d", H40STOCK, "fc7953c", H37PHONE, "45cb098", H36PHONE, "6278710", H39STOCK, "602e99c", H_DEV37, "284f6d2", H35PROBE, "15b63f7",
 "tmp/phase-phoneready39/", "test-phoneready39", "WEBSTOCK2",
 "SPEC-CURRENT", "PHOTO-CURRENT",
 "STALE: 0", "BOOT-SIZE-NOT-FOUND",
 "5853721210", "50958440", "slot readiness 2/4", "size=389", "67108864",
 "measured-dump-governs", "mtime_ns=1797012606081462440", "S1", "S2",
 PHOTO_SHA, PARSER_SHA, BISECT_SHA, "1517568", STOCK_SHA, "42 lines", "48 lines",
 "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND", "PHOTO-INTAKE.md", "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0",
]
SOURCE_TOKENS = [
 ("PHONEREADY38-AUDIT.md", "RUNBOOK-CURRENT"), ("PHONEREADY38-AUDIT.md", PHONE_SHA),
 ("PHONEREADY38-AUDIT.md", H38PHONE), ("PHONEREADY38-AUDIT.md", "9e99e45"),
 ("PHONEREADY38-AUDIT.md", H39STOCK), ("PHONEREADY38-AUDIT.md", "602e99c"),
 ("PHONEREADY38-AUDIT.md", H_DEV37), ("PHONEREADY38-AUDIT.md", "284f6d2"),
 ("PHONEREADY38-AUDIT.md", H35PROBE), ("PHONEREADY38-AUDIT.md", "15b63f7"),
 ("PHONEREADY38-AUDIT.md", "SUPPLY-SOURCE-FOUND"), ("PHONEREADY38-AUDIT.md", "AP-PRESENT: YES"),
 ("PHONEREADY38-AUDIT.md", STOCK_SHA), ("PHONEREADY38-AUDIT.md", "42 lines"),
 ("PHONEREADY38-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("PHONEREADY38-AUDIT.md", "DL_CP_CSC_ANY_COUNT=0"),
 ("PHONEREADY38-AUDIT.md", "SPEC-CURRENT"), ("PHONEREADY38-AUDIT.md", "PHOTO-CURRENT"),
 ("PHONEREADY38-AUDIT.md", "5853721210"), ("PHONEREADY38-AUDIT.md", "50958440"),
 ("PHONEREADY38-AUDIT.md", "slot readiness 2/4"), ("PHONEREADY38-AUDIT.md", "size=389"),
 ("PHONEREADY38-AUDIT.md", "67108864"), ("PHONEREADY38-AUDIT.md", "measured-dump-governs"),
 ("PHONEREADY38-AUDIT.md", "48 lines"), ("PHONEREADY38-AUDIT.md", "lines <=52 (got 52)"),
 ("STOCKREADY41-AUDIT.md", "RUNBOOK-CURRENT"), ("STOCKREADY41-AUDIT.md", "STALE: 0"),
 ("STOCKREADY41-AUDIT.md", SUPPLY), ("STOCKREADY41-AUDIT.md", H41STOCK),
 ("STOCKREADY41-AUDIT.md", "f84f38c"), ("STOCKREADY41-AUDIT.md", H38PHONE),
 ("STOCKREADY41-AUDIT.md", "9e99e45"), ("STOCKREADY41-AUDIT.md", H_DEV38),
 ("STOCKREADY41-AUDIT.md", "0a1a50d"), ("STOCKREADY41-AUDIT.md", H40STOCK),
 ("STOCKREADY41-AUDIT.md", "fc7953c"), ("STOCKREADY41-AUDIT.md", STOCK_SHA),
 ("STOCKREADY41-AUDIT.md", "42 lines"), ("STOCKREADY41-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"),
 ("STOCKREADY41-AUDIT.md", "DL_CP_CSC_ANY_COUNT=0"), ("STOCKREADY41-AUDIT.md", "PHONEREADY38"),
 ("STOCKREADY41-AUDIT.md", "SPEC-CURRENT"), ("STOCKREADY41-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY41-AUDIT.md", "AP-PRESENT: YES"), ("STOCKREADY41-AUDIT.md", "5853721210"),
 ("PHOTOREC37-AUDIT.md", "PHOTO-CURRENT"), ("PHOTOREC37-AUDIT.md", PHOTO_SHA),
 ("PHOTOREC37-AUDIT.md", H38PHONE), ("PHOTOREC37-AUDIT.md", "9e99e45"),
 ("PHOTOREC37-AUDIT.md", H_DEV38), ("PHOTOREC37-AUDIT.md", "0a1a50d"),
 ("PHOTOREC37-AUDIT.md", H_DEV39), ("PHOTOREC37-AUDIT.md", "feb60d1"),
 ("PHOTOREC37-AUDIT.md", H37PROBE), ("PHOTOREC37-AUDIT.md", "8aa079a"),
 ("PHOTOREC37-AUDIT.md", "BOOT-SIZE-NOT-FOUND"), ("PHOTOREC37-AUDIT.md", "MemoryBaseAddress="),
 ("PHOTOREC37-AUDIT.md", "67108864"), ("PHOTOREC37-AUDIT.md", "SPEC-CURRENT"),
 ("PHOTOREC37-AUDIT.md", "48 lines"), ("PHOTOREC37-AUDIT.md", "OUTCOME-CURRENT"),
 ("DEVSESS39-AUDIT.md", "SPEC-CURRENT"), ("DEVSESS39-AUDIT.md", H_DEV39),
 ("DEVSESS39-AUDIT.md", "feb60d1"), ("DEVSESS39-AUDIT.md", H_DEV38),
 ("DEVSESS39-AUDIT.md", "0a1a50d"), ("DEVSESS39-AUDIT.md", "AP-PRESENT: YES"),
 ("DEVSESS39-AUDIT.md", "67108864"), ("DEVSESS39-AUDIT.md", PHOTO_SHA),
 ("DEVSESS39-AUDIT.md", PARSER_SHA), ("DEVSESS39-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS39-AUDIT.md", "5853721210"), ("DEVSESS39-AUDIT.md", "size=389"),
 ("DEVSESS39-AUDIT.md", "1517568"), ("DEVSESS39-AUDIT.md", "MemoryBaseAddress="),
 ("DEVSESS39-AUDIT.md", "PHOTO-CURRENT"), ("DEVSESS39-AUDIT.md", "present locally yet"),
 ("DEVSESS39-AUDIT.md", "measured-dump-governs"),
]
fails = []; passes = 0
def norm(t): return re.sub(r"\s+", " ", t)
def check(cond, label):
 global passes
 if cond: passes += 1; print(f"PASS {label}")
 else: fails.append(label); print(f"FAIL {label}")
def validate_phone(text, prefix=""):
 n = norm(text)
 check(text.count("SUPPLY-SOURCE-FOUND") >= 1, f"{prefix}PHONE SUPPLY-SOURCE-FOUND count >=1 (got {text.count('SUPPLY-SOURCE-FOUND')})")
 check(text.count("`AP-PRESENT: YES`") >= 1, f"{prefix}PHONE `AP-PRESENT: YES` count >=1 (got {text.count(chr(96)+'AP-PRESENT: YES'+chr(96))})")
 for tok in PHONE_TOKENS: check(tok in n, f"{prefix}PHONE token: {tok[:70]}")
 for tok in PHONE_ABSENT: check(tok not in n, f"{prefix}PHONE stale absent: {tok[:70]}")
 nl = len(text.splitlines())
 check(nl <= 52, f"{prefix}lines <=52 (got {nl})"); check(nl == 52, f"{prefix}lines ==52 unchanged (got {nl})")
def main():
 seed = "--seed" in sys.argv[1:]
 env = os.environ.get("PHONEREADY39_PHONE")
 phone_path = pathlib.Path(env) if env else ROOT / "PHONE-READY.md"
 if not phone_path.is_absolute(): phone_path = (ROOT / phone_path).resolve()
 audit_path = ROOT / "PHONEREADY39-AUDIT.md"
 if not phone_path.exists() or not audit_path.exists():
  print(f"BLOCKED phone/audit absent: phone={phone_path} audit={audit_path}"); return 2
 try:
  text = phone_path.read_text(errors="replace")
  print(f"INFO phone_lines={len(text.splitlines())} phone_bytes={phone_path.stat().st_size} phone_sha256={hashlib.sha256(phone_path.read_bytes()).hexdigest()}")
  if seed:
   if "SUPPLY-SOURCE-FOUND" not in norm(text): print("FAIL seed token absent"); return 1
   before = hashlib.sha256(phone_path.read_bytes()).hexdigest()
   SCRATCH.mkdir(parents=True, exist_ok=True)
   flipped = text.replace("SUPPLY-SOURCE-FOUND", "SUPPLY-SOURCE-LOST")
   (SCRATCH / "PHONE-READY.md").write_text(flipped)
   print(f"seed: flipped SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in tmp/phase-phoneready39/PHONE-READY.md")
   validate_phone(flipped, prefix="seed ")
   check(hashlib.sha256(phone_path.read_bytes()).hexdigest() == before, "seed production PHONE-READY untouched")
  else:
   validate_phone(text)
   check(hashlib.sha256(phone_path.read_bytes()).hexdigest() == PHONE_SHA, "PHONE sha256 == live sha")
   audit = norm(audit_path.read_text(errors="replace"))
   for tok in AUDIT_TOKENS: check(tok in audit, f"audit token: {tok[:70]}")
   for rel, tok in SOURCE_TOKENS:
    p = ROOT / rel; src = p.read_text(errors="replace") if p.exists() else None
    check(src is not None and tok in norm(src), f"source {rel}: {tok[:60]}")
 finally:
  if SCRATCH.exists(): shutil.rmtree(SCRATCH)
 print(f"RESULT passes={passes} fails={len(fails)} scratch_absent={not SCRATCH.exists()}")
 if fails: print("OVERALL FAIL"); return 1
 print("OVERALL PASS"); return 0
if __name__ == "__main__": sys.exit(main())
