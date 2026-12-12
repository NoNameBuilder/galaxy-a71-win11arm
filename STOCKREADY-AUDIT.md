# STOCKREADY-AUDIT — STOCK-READY.md cross-map to STOCKAP-AUDIT.md (lane STOCKREADY)

Verdict: `STOCK-READY.md` is 40 lines (limit ≤40), present-on-disk wording.
AP now on disk with `_meta_OS13` name (below); older STOCKAP name without
that token is superseded on disk, kept only as inference history.
APVERIFY snapshot at update time: absent — glob `*APVERIFY*` no files,
glob `logs/*apverify*` no files, grep `APVERIFY` in root `*.md` no matches.
So boot.img-inside-AP is NOT claimed in `STOCK-READY.md` (pending
APVERIFY). This lane did no zip-content reads; only fs metadata stat.
Scratch only `tmp/phase-stockready/` (cleaned at end; see postclean log).

## Cross-map: STOCK-READY field → source verbatim

| STOCK-READY field | Source verbatim | Source |
|---|---|---|
| On-disk AP exact name (with `_meta_OS13`) | `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` at `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` (5582.5M) | Main-agent update to this lane (user-supplied files on disk); fs stat this lane: 5853721210 bytes |
| Zip members recorded | "zip members: AP_..._meta_OS13.tar.md5 7367731322B, _FirmwareInfo_Samfw.com.txt 719B" (full inner name as on line 18 of `STOCK-READY.md`) | Main-agent update; pending APVERIFY verification, not read this lane |
| `_meta_OS13` token | Recorded as-is in on-disk name above; "no meaning claimed" in doc. No STOCKAP inference label exists for this token. | On-disk name (main-agent update) |
| AP zip exact byte size | 5853721210 bytes | fs metadata stat this lane (`os.path.getsize`, no content read) |
| AP sha256 | Pending agent check (APVERIFY), not computed here. Audit-time source: "Record the actual size and sha256 when the file arrives." | `STOCKAP-AUDIT.md` L150-151 |
| AP size was UNKNOWN at STOCKAP audit time | "Size: UNKNOWN locally. No AP size is recorded on this host, and no size is invented here. Do not judge the AP by the BL zip size (50958440 bytes is the BL zip only)." | `STOCKAP-AUDIT.md` L148-151 (superseded for zip size by stat row above) |
| Why: phone may not boot Android after `--BOOT` flash without stock AP restore; recovery reachable | "exact AP tarball must be downloaded first, is not present on this host yet, the phone may not boot Android after a `--BOOT` flash until it arrives, and recovery/Download Mode remain reachable meanwhile" | `STOCKAP-AUDIT.md` L98-101 (quoting `TEST-GUIDE.md`) |
| recovery = our boot images only (plain statement) | "Proven pattern is boot-only, after extracting `boot.img` from the AP tar: `heimdall flash --BOOT out/stock-boot-DXB1.img`" plus our-image instance `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` | `STOCKAP-AUDIT.md` L112-114; `PHONE-READY.md` L31 |
| boot.img inside this AP tar | NOT claimed. Doc: "pending APVERIFY — not claimed here." APVERIFY audit absent at snapshot (see Verdict). | APVERIFY absent snapshot this lane |
| AP pattern line | `AP_<PDA>_<CSC?>_<changelist>_REV00_user_low_ship_MULTI_CERT.tar.md5` | `STOCKAP-AUDIT.md` L65 |
| `AP_` token | "`AP_` — INFERRED prefix, not in BL filename." | `STOCKAP-AUDIT.md` L68 |
| `<PDA>` token | "`<PDA>` — INFERRED reuse of BL field 2, `A715FXXSBDXB1`." | `STOCKAP-AUDIT.md` L69 |
| `<CSC?>` token / UNKNOWN | "`<CSC?>` — INFERRED placeholder, UNKNOWN. CSC token NOT derivable from BL filename (see above). Not filled from BL evidence." | `STOCKAP-AUDIT.md` L70 |
| CSC not derivable (plain line) | "Plainly: the CSC token is NOT derivable from the BL filename." | `STOCKAP-AUDIT.md` L55 |
| `<changelist>` token | "`<changelist>` — INFERRED reuse of BL field 4, `MQB77793475` (label inferred, token verbatim in BL)." | `STOCKAP-AUDIT.md` L71 |
| `REV00` token | "`REV00` — INFERRED reuse of BL field 5." | `STOCKAP-AUDIT.md` L72 |
| suffix token | "`user_low_ship_MULTI_CERT` — INFERRED reuse of BL suffix." | `STOCKAP-AUDIT.md` L73 |
| `.tar.md5` token | "`.tar.md5` — shared suffix observed on BL inner member; applied to AP by inference." | `STOCKAP-AUDIT.md` L74 |
| Outer `.zip` token | "Outer `.zip` — INFERRED wrapping, by BL outer-zip symmetry. The repo-recorded name in §3 carries `.zip`." | `STOCKAP-AUDIT.md` L75 |
| Repo-recorded exact AP name (STOCKAP history, without `_meta_OS13`) | "Repo-recorded exact AP name (separate evidence, not BL-derived)" and name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | `STOCKAP-AUDIT.md` L77, L83 |
| Second field not proven CSC | "its second field repeats the PDA verbatim in repo records... Do not relabel it a proven CSC token from this evidence." | `STOCKAP-AUDIT.md` L86-89 |
| Downloads path convention | "Place it at `/home/signalss/Downloads/AP_...MULTI_CERT.tar.md5.zip`" and "Put the file in `~/Downloads/` with that exact name." Doc now: already there, do not need to fetch/move. | `STOCKAP-AUDIT.md` L152-154; `TEST-GUIDE.md` L517-518 |
| Heimdall: no `--AP`, boot-only | "Heimdall: no `--AP` token in any root `.md` (grep: 0 lines). Heimdall has no AP slot in this repo's proven pattern." and "The AP tarball itself is not heimdall-flashed under this spec." | `STOCKAP-AUDIT.md` L111-116 |
| Odin slot facts | "load each package file into the slot matching its own filename prefix (BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot), exact-variant files only, then use Odin's flash control." | `STOCKAP-AUDIT.md` L117-121 |
| No slot order claimed | "Prefix-to-slot is the naming convention; no temporal slot order is asserted." | `STOCKAP-AUDIT.md` L121-122 |
| STOP: reject wrong variant | "Reject: BL-only files, CSC/OJM-only files, any different PDA build, region, or revision token. Only this AP file can supply stock boot." | `STOCKAP-AUDIT.md` L146-147 |
| BL/CSC-only cannot restore boot | "CSC/OJM-only or BL-only files cannot restore the boot partition." | `STOCKAP-AUDIT.md` L103-104; `TEST-GUIDE.md` L518-519 |
| Model `SM-A715F` only (not `SM-A716*`) | "Model must be SM-A715F only." / "Confirm the model really is SM-A715F (not SM-A716*)." | `PHONE-READY.md` L5; `TEST-GUIDE.md` L354. (`STOCKAP-AUDIT.md` carries `A715F` token only, L139.) |

## Scope notes

- Lane instruction limits agent-next step in `STOCK-READY.md` to verifying
  name tokens + recording size/sha256. `STOCKAP-AUDIT.md` L154-156 also
  lists unzip/extract/verify-header steps for when AP arrives; those are
  not copied as new instructions here, and no flash step is added beyond
  the quoted heimdall/Odin facts above.
- UNKNOWNs preserved verbatim: `<CSC?>` (INFERRED placeholder, UNKNOWN),
  CSC token NOT derivable. AP zip size now fs-stat exact (5853721210);
  AP sha256 still pending APVERIFY (not computed, no heavy reads).
- `_meta_OS13` appears only in on-disk name/members as supplied; no
  STOCKAP inference label applied to it, no meaning claimed.

## Harness and seed

- `scripts/test-stockready.py` — stdlib, metadata stat only. Token asserts
  on `STOCK-READY.md`: `SM-A715F`, full on-disk AP name with `_meta_OS13`,
  inner member + 7367731322, fs-stat size 5853721210, `AP_<PDA>_<CSC?>_...`
  pattern, `UNKNOWN`, CSC-not-derivable, heimdall/Odin/STOP facts,
  pending-APVERIFY boot.img omission, stale fetch-wording absent,
  line count ≤40. Optional `<path>` arg validates an alternate copy.
- Seed: flipped model token (`SM-A715F`→`SM-A716F`) in a `tmp/phase-stockready/`
  copy must FAIL rc1 (see seed log); internal in-memory seed also checked
  on every run.

## Deliverables and cleanup

- `STOCK-READY.md` (40 lines), this audit, `scripts/test-stockready.py`.
- `logs/phase-stockready-harness.log`, `logs/phase-stockready-seed.log`,
  `logs/phase-stockready-postclean.log`.
- Scratch `tmp/phase-stockready/` cleaned at end; absence verified in
  postclean log. No git ops. No builds, no QEMU, no network fetches,
  no zip-content reads this lane.
