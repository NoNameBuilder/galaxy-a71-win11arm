#!/usr/bin/env python3
"""PHONEREADY44 harness (stdlib only, nice -n 10, <=60s, reads only).
Re-validates PHONE-READY.md: S1 SUPPLY-SOURCE-FOUND + CP/CSC/HOME_CSC
tokens live; S2 `AP-PRESENT: YES` token form as found + meta AP name
+ 5853721210 live; stale wording absent; cap lines <=52 (got 52);
user/gate/photo vs DEVSESS44/PHOTOREC42. Env PHONEREADY44_PHONE=<path>.
--seed: flip SUPPLY-SOURCE-FOUND->SUPPLY-SOURCE-LOST in
tmp/phase-phoneready44/ copy -> FAIL rc1 expected. Exit 0/1/2.
"""
import hashlib, os, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready44"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_SHA = "cf409d2e149c0891a872f258aa3ba640863dab27"
H43PHONE = "5052183091236757247c70d546acdd4816f83e7a"
H46STOCK = "5052183091236757247c70d546acdd4816f83e7a"
H42PHOTO = "a054e7cbd894af1e6326720647ec171a6dc00c55"
H_OUTCOME = "093a3aec29c966d0f660da13fcca2df228e27078"
H41PHONE = "303e82028936ecff8c1f0aa0588822cfece1d4ce"
H44STOCK = "b87a07d649c86db12d5c660d68a6fdccafe02101"
H43STOCK = "665422da681519d4ce2d3dd39496efdf21e08213"
H_DEV42 = "812d238c0b2a8b1291003bcd96236df9684fac51"
H_DEV41 = "6fcbe888d16a76a77953317f0918697dbc47a608"
H40PHONE = "046a34b9228f93cce79e75a876f78657bfd7aa2c"
H_DEV40 = "cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502"
H39PHONE = "5f90a4accbfacb0f80ce26c36d89a0763f912228"
H41STOCK = "f84f38cf356fcb10d8dc0ec121b129b1e02f12b5"
H37PROBE = "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea"
H_DEV39 = "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b"
H_DEV38 = "0a1a50d0490fe816f3232a587f84af70e4927d56"
H38PHONE = "9e99e450a89a692f4df4c74cdd0f9071b978b7bf"
H_DEV37 = "284f6d29fdc953532a21600ef5806147f109bac4"
H35PROBE = "15b63f7062dd51c688103bc94a31935d64574298"
H41SESS = "264f7b626ea32d810e3d61b95503499060a5b7e9"
H45STOCK = "b8c0526d6b57ea861315a1d973c8a16d2bd278f4"
H43SESS = "b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"
H42PHONE = "8b5323cad066a27b19a7bdfde76b8de566e48cd6"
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
 "RUNBOOK-CURRENT", "RUNBOOK-STALE", "PHONEREADY44", "PHONEREADY43", "STOCKREADY46", "PHOTOREC42", "DEVSESS44", "SUPPLY-SOURCE-FOUND",
 SUPPLY, "AP-PRESENT: YES", "`AP-PRESENT: YES`", "lines <=52 (got 52)", PHONE_SHA,
 HEAD_SHA, "cf409d2", H43PHONE, "5052183", H46STOCK, H42PHOTO, "a054e7c", H45STOCK, "b8c0526", H43SESS, "b8ef0e6", H42PHONE, "8b5323c", H_OUTCOME, "093a3ae", H41PHONE, "303e820", H44STOCK, "b87a07d", H43STOCK, "665422d", H41SESS, "264f7b6", H_DEV42, "812d238", H_DEV41, "6fcbe88", H40PHONE, "046a34b", H_DEV40, "cc7d3b7", H39PHONE, "5f90a4a", H41STOCK, "f84f38c", H37PROBE, "8aa079a", H38PHONE, "9e99e45", H_DEV39, "feb60d1", H_DEV38, "0a1a50d", H_DEV37, "284f6d2", H35PROBE, "15b63f7",
 "tmp/phase-phoneready44/", "test-phoneready44", "WEBSTOCK2",
 "SPEC-CURRENT", "PHOTO-CURRENT",
 "STALE: 0", "BOOT-SIZE-NOT-FOUND",
 "5853721210", "50958440", "slot readiness 2/4", "size=389", "67108864",
 "measured-dump-governs", "mtime_ns=1797012606081462440", "S1", "S2",
 PHOTO_SHA, PARSER_SHA, BISECT_SHA, "1517568", STOCK_SHA, "42 lines", "48 lines",
 "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND", "PHOTO-INTAKE.md", "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0",
]
SOURCE_TOKENS = [
 ("PHONEREADY43-AUDIT.md", "RUNBOOK-CURRENT"), ("PHONEREADY43-AUDIT.md", PHONE_SHA),
 ("PHONEREADY43-AUDIT.md", H43PHONE), ("PHONEREADY43-AUDIT.md", "5052183"),
 ("PHONEREADY43-AUDIT.md", "SUPPLY-SOURCE-FOUND"), ("PHONEREADY43-AUDIT.md", "AP-PRESENT: YES"),
 ("PHONEREADY43-AUDIT.md", "SPEC-CURRENT"), ("PHONEREADY43-AUDIT.md", "PHOTO-CURRENT"),
 ("PHONEREADY43-AUDIT.md", "lines <=52 (got 52)"), ("PHONEREADY43-AUDIT.md", STOCK_SHA),
 ("PHONEREADY43-AUDIT.md", "42 lines"), ("PHONEREADY43-AUDIT.md", "48 lines"),
 ("PHONEREADY43-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("PHONEREADY43-AUDIT.md", "5853721210"),
 ("STOCKREADY46-AUDIT.md", "RUNBOOK-CURRENT"), ("STOCKREADY46-AUDIT.md", "STALE: 0"),
 ("STOCKREADY46-AUDIT.md", SUPPLY), ("STOCKREADY46-AUDIT.md", STOCK_SHA),
 ("STOCKREADY46-AUDIT.md", "42 lines"), ("STOCKREADY46-AUDIT.md", "BL-PRESENT: YES"),
 ("STOCKREADY46-AUDIT.md", "AP-PRESENT: YES"), ("STOCKREADY46-AUDIT.md", "CP-PRESENT: NO"),
 ("STOCKREADY46-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("STOCKREADY46-AUDIT.md", "DL_CP_CSC_ANY_COUNT=0"),
 ("STOCKREADY46-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY46-AUDIT.md", H43PHONE), ("STOCKREADY46-AUDIT.md", "5052183"),
 ("STOCKREADY46-AUDIT.md", H45STOCK), ("STOCKREADY46-AUDIT.md", "b8c0526"),
 ("STOCKREADY46-AUDIT.md", "PHONEREADY43"), ("STOCKREADY46-AUDIT.md", "SPEC-CURRENT"),
 ("STOCKREADY46-AUDIT.md", "5853721210"), ("STOCKREADY46-AUDIT.md", "50958440"),
 ("PHOTOREC42-AUDIT.md", "PHOTO-CURRENT"), ("PHOTOREC42-AUDIT.md", PHOTO_SHA),
 ("PHOTOREC42-AUDIT.md", "48 lines"), ("PHOTOREC42-AUDIT.md", H42PHOTO),
 ("PHOTOREC42-AUDIT.md", "a054e7c"), ("PHOTOREC42-AUDIT.md", H43SESS),
 ("PHOTOREC42-AUDIT.md", "b8ef0e6"), ("PHOTOREC42-AUDIT.md", "SPEC-CURRENT"),
 ("PHOTOREC42-AUDIT.md", "BOOT-SIZE-NOT-FOUND"), ("PHOTOREC42-AUDIT.md", "MemoryBaseAddress="),
 ("PHOTOREC42-AUDIT.md", "67108864"), ("PHOTOREC42-AUDIT.md", "OUTCOME-CURRENT"),
 ("PHOTOREC42-AUDIT.md", "PRESENT (landed, 48 lines)"),
 ("DEVSESS44-AUDIT.md", "SPEC-CURRENT"), ("DEVSESS44-AUDIT.md", H42PHOTO),
 ("DEVSESS44-AUDIT.md", "a054e7c"), ("DEVSESS44-AUDIT.md", H43SESS),
 ("DEVSESS44-AUDIT.md", "b8ef0e6"), ("DEVSESS44-AUDIT.md", H42PHONE),
 ("DEVSESS44-AUDIT.md", "8b5323c"), ("DEVSESS44-AUDIT.md", "AP-PRESENT: YES"),
 ("DEVSESS44-AUDIT.md", "67108864"), ("DEVSESS44-AUDIT.md", PHOTO_SHA),
 ("DEVSESS44-AUDIT.md", PARSER_SHA), ("DEVSESS44-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS44-AUDIT.md", "5853721210"), ("DEVSESS44-AUDIT.md", "size=389"),
 ("DEVSESS44-AUDIT.md", "1517568"), ("DEVSESS44-AUDIT.md", "MemoryBaseAddress="),
 ("DEVSESS44-AUDIT.md", "PHOTO-CURRENT"), ("DEVSESS44-AUDIT.md", "present locally yet"),
 ("DEVSESS44-AUDIT.md", "measured-dump-governs"), ("DEVSESS44-AUDIT.md", "mtime_ns=1797012606081462440"),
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
 env = os.environ.get("PHONEREADY44_PHONE")
 phone_path = pathlib.Path(env) if env else ROOT / "PHONE-READY.md"
 if not phone_path.is_absolute(): phone_path = (ROOT / phone_path).resolve()
 audit_path = ROOT / "PHONEREADY44-AUDIT.md"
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
   print("seed: flipped SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in tmp/phase-phoneready44/PHONE-READY.md")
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
