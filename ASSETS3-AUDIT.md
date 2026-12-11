# ASSETS3 audit — live `out/*.img` re-verify vs ASSETS2 + disk snapshot

Lane ASSETS3. Read-only catalog. NO EMULATION/QEMU, NO builds, no git ops.
Scratch only `tmp/phase-assets3/` (seed audit copy in tmp, self-cleaned;
removed at end, verified absent). Sources: `ASSETS2-AUDIT.md` (13 imgs,
sizes/sha256, 8 literal oversize >1533952 B, df 13989396480 B then),
`R09FD3-AUDIT.md` (r09rev ABSENT STOP, canonical FD untouched token
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B), `FD12SPEC-AUDIT.md` (`out/Mu-a71-boot12-fd12.img` proposed
name — existence check only), `GENFWDIAG-AUDIT.md` (disk-line search:
no disk/free-bytes line stated — grep for free/7441920000/bytes found
none except GenFw file sizes; nothing to compare from that lane).
Logs: `logs/phase-assets3-*.log`. Harness: `scripts/test-assets3.py`.

**Result: census unchanged, no size/sha mismatch on any of the 13 imgs.**
Method order: (1) python `os.listdir` names+sizes only first
(`logs/phase-assets3-census.log`), (2) ONE `nice -n 10 sha256sum` pass
over the present ASSETS2-list imgs as a literal list
(`logs/phase-assets3-live.log`, rc0). Embedded-FD checks NOT repeated
(ASSETS2/build audits own them — no FD extraction, no embedded compare
this lane).

## 1. Census — `out/` names vs ASSETS2 13-img list

Live `out/` entries: 25 (13 `.img` + 11 `.fd` at 3145728 B each +
`driver-manifest.json`). Img names/sizes match ASSETS2 exactly. New
names: none. Vanished names: none.

Absent-name verdicts (existence only):

- `Mu-a71-boot-r09rev.img ABSENT` — absent live, consistent with
  R09FD3 STOP NEGATIVE (no FD/img produced, canonical FD untouched).
- `Mu-a71-boot12-fd12.img ABSENT` — absent live; FD12SPEC proposed
  name not yet created (no build/pack this lane).

## 2. Live size+sha256 — census table vs ASSETS2 (all match)

| Image | Live size | Live sha256 (= ASSETS2 record?) | sha-match? |
|---|---:|---|---|
| `out/Mu-a71-boot-bisect.img` | 1517568 B | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | match |
| `out/Mu-a71-boot-pristine.img` | 1488896 B | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` | match |
| `out/Mu-a71-boot-seclog.img` | 1542144 B | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` | match |
| `out/Mu-a71-boot-memmaprev.img` | 1564672 B | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` | match |
| `out/Mu-a71-boot12.img` | 1564672 B | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | match |
| `out/Mu-a71-boot11.img` | 1564672 B | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | match |
| `out/Mu-a71-boot10.img` | 1533952 B | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | match |
| `out/Mu-a71-boot9.img` | 1533952 B | `4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143` | match |
| `out/Mu-a71-boot.img` | 1519616 B | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` | match |
| `out/a71-esp-rehearsal.img` | 805340672 B | `e7b5dc9ec37080b57000d00673bb013d43fe95de1d4f8345f9701d61762415be` | match |
| `out/a71-winpe.img` | 1677721600 B | `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7` | match |
| `out/Mu-a71-boot-r08rev.img` | 1564672 B | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | match |
| `out/Mu-a71-boot-r11rev.img` | 1564672 B | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | match |

No mismatch headline. Sizes also match ASSETS2 per row (census log).
Embedded-FD checks NOT repeated — ASSETS2/build audits own them.

## 3. Disk free — now vs recorded lines

Recorded primary token (post-sha-pass `statvfs`, `logs/phase-assets3-live.log`):
DF_FREE 8724459520

- Census reading this lane: `statvfs` 8722702336 B, `df -B1` Available
  8722685952 B (`logs/phase-assets3-census.log`).
- Post-sha reading: `statvfs` 8724459520 B, `df -B1` Available
  8724508672 B (`logs/phase-assets3-live.log`). Free drifts between
  runs (concurrent lanes).

| Comparison | Bytes | Delta vs now (8724459520) |
|---|---:|---:|
| `ASSETS2-AUDIT.md` recorded | 13989396480 | -5264936960 |
| `R09FD3-AUDIT.md` gate `statvfs` | 10099458048 | -1374998528 |
| `R09FD3-AUDIT.md` gate `df` Available | 10099449856 | -1374990336 |
| `GENFWDIAG-AUDIT.md` disk line | none stated | n/a |
| Build gate | 7441920000 | +1282539520 |

Gate verdict: live free 8724459520 B ≥ 7441920000 B build gate — PASS,
margin +1282539520 B (shrunk from ASSETS2-era margin, still above gate;
free fell 5264936960 B since ASSETS2 record).

## 4. Oversize recount

- Total `out/*.img` live: 13 (no new/vanished).
- Oversize count 8 literal >1533952 B across all 13 (6 boot imgs:
  seclog, memmaprev, boot11, boot12, r08rev, r11rev + 2 carriers:
  esp-rehearsal, winpe), same as ASSETS2. Boot10 class ≤1533952 B: 5
  (bisect, pristine, boot.img, boot9, boot10). BOOT-partition fit not
  claimed for oversize imgs (margin uncomputable, per ASSETS2).

## Harness / seed / cleanup

`scripts/test-assets3.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(each img name + sha present, absent-name tokens, DF_FREE recorded
token as found above, oversize count token, embedded-FD-not-repeated
token), live listdir census (names+sizes == ASSETS2 13), oversize
recount, absent-live checks, live free > 7441920000 gate assert
(prints `DF_FREE_LIVE`). No re-hash in harness (single sha256sum pass
above owns live shas).

- Normal: PASS rc0 (`logs/phase-assets3-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets3/seed-audit.md`, first
  sha-prefix flipped for Mu-a71-boot-bisect.img): FAIL rc1 expected
  (`logs/phase-assets3-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets3-harness-postclean.log`),
  seed FAIL (`logs/phase-assets3-seed-postclean.log`), scratch deleted
  again (`logs/phase-assets3-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets3.py`,
`logs/phase-assets3-*.log`.
