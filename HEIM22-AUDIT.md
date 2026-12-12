# HEIM22-AUDIT — heimdall v2.2.2 print-pit format vs master (host-only)

## Verdict: UNREACHABLE-2.2.2 — parser master-fix risk noted, no parser edit this lane

No `v2.2.2`, `2.2.2`, or `release/v2.2.2` source ref exists in
`Benjamin-Dobell/Heimdall`: the tags page lists only `v1.4.2` … `v1.1.1`,
the releases page states `There aren’t any releases here`, and both
alternate raw refs tried this lane returned 404 (§2). The file-history
page for `Interface.cpp` on master shows no commit after
`May 11, 2017` (§3), so no post-v1.4.2 upstream format-string change is
visible there either. Per `PITWEB-AUDIT.md`, local `/usr/bin/heimdall`
`v2.2.2` (per `HEIMHELP-AUDIT.md`) is a downstream fork, while upstream
master carries `version = "v1.4.2"`; the master `Interface::PrintPit`
quotes in `PITWEB-AUDIT.md` therefore remain unproven for the local
binary. Verdict is neither `FORMAT-SAME` nor `FORMAT-DIFFERS` — it is
`UNREACHABLE-2.2.2`. `scripts/pit-parse.py` NOT edited this lane
(spec-only implication in §5). No device commands, no builds, no binary
downloads — source text via web only, 5 fetches this lane (§2).

Sources read: `PITWEB-AUDIT.md` (master `Interface::PrintPit` quotes,
`v2.2.2` tag 404), `HEIMHELP-AUDIT.md` (local `/usr/bin/heimdall`
`v2.2.2` help verbatim), `scripts/pit-parse.py` (current fixed version:
dashed `ENTRY_RE`, obsolete-line guard in `labelled_int`).

## 1. Master template (quoted in PITWEB-AUDIT.md, not refetched)

Verbatim format-string lines from `PITWEB-AUDIT.md` §1
(`heimdall/source/Interface.cpp`, `void Interface::PrintPit(const PitData *pitData)`,
Benjamin-Dobell/Heimdall master):

```cpp
Interface::Print("\n\n--- Entry #%d ---\n", i);
Interface::Print("Partition Block Size/Offset: %d\n", entry->GetBlockSizeOrOffset());
Interface::Print("Partition Block Count: %d\n", entry->GetBlockCount());
Interface::Print("File Offset (Obsolete): %d\n", entry->GetFileOffset());
Interface::Print("File Size (Obsolete): %d\n", entry->GetFileSize());
Interface::Print("Partition Name: %s\n", entry->GetPartitionName());
```

Load-bearing order (master): `--- Entry #N ---` header, then
`Partition Block Count:` **before** `Partition Name:`, with the two
`(Obsolete)` lines between them.

## 2. Fetch log (5 this lane) + prior PITWEB attempt

| # | URL | Status | Evidence |
|---|---|---|---|
| prior | `https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/v2.2.2/heimdall/source/Interface.cpp` | 404 (PITWEB-AUDIT.md §1 fetch 3) | exact URL tried in PITWEB: no `v2.2.2` tag |
| 1 | `https://github.com/Benjamin-Dobell/Heimdall/tags` | success (200) | tag list §2.1, no 2.x ref |
| 2 | `https://github.com/Benjamin-Dobell/Heimdall/releases` | success (200) | `There aren’t any releases here` |
| 3 | `https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/2.2.2/heimdall/source/Interface.cpp` | 404 | `StatusCode: non 2xx status code (404 GET https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/2.2.2/heimdall/source/Interface.cpp)` |
| 4 | `https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/release/v2.2.2/heimdall/source/Interface.cpp` | 404 | `StatusCode: non 2xx status code (404 GET https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/release/v2.2.2/heimdall/source/Interface.cpp)` |
| 5 | `https://github.com/Benjamin-Dobell/Heimdall/commits/master/heimdall/source/Interface.cpp` | success (200) | file history §3, latest `May 11, 2017` |

Master source was NOT refetched this lane (per lane instruction step 3).

### 2.1 Tag list verbatim (fetch 1, `…/tags`, as shown)

- `v1.4.2` — `May 11, 2017` — commit message `Bumped version to 1.4.2` — `699549e`
- `v1.4.1` — `Jun 1, 2014` — `Autogen'd files for Heimdall 1.4.1` — `fbebc39`
- `v1.4.0` — `Jun 8, 2013` — `910ae1d`
- `v1.3.2` — `Mar 31, 2012` — `Updated version to 1.3.2 and copyright notices to 2012.` — `66f1e84`
- `v1.3.1` — `Sep 12, 2011` — `fbbed42`
- `v1.3.0` — `Jul 27, 2011` — `Minor OS X UI tweaks.` — `ed9b08e`
- `v1.1.1` — `Dec 27, 2010` — `Made "make install" install the udev rules.` — `47faaf0`

No `v2.2.2`, `2.2.2`, `release/v2.2.2`, or any 2.x tag/release name
appears. Releases page (fetch 2) verbatim heading text:
`There aren’t any releases here`.

## 3. Interface.cpp history on master (fetch 5, dates/titles verbatim)

Commits page for `heimdall/source/Interface.cpp` on `master`
(https://github.com/Benjamin-Dobell/Heimdall/commits/master/heimdall/source/Interface.cpp),
top of history as shown:

- `May 11, 2017` — `Bumped version to 1.4.2` — `699549e`
- `May 11, 2017` — `It's 2017. Where did the years go?` — `8709370`
- `May 9, 2014` — `fix --stdout-errors handling` — `d5cd49b`
- `May 6, 2014` — `Updated copyright notices to 2014` — `9f957a1`
- `May 6, 2014` — `Bumped version number to 1.4.1` — `3dae56a`
- `May 6, 2014` — `Minor code clean up.` — `3af0c3a`
- `May 12, 2013` — `Update copyright notices, version identifier and documentation for 1.4.0 release.` — `07dcba5`
- `Mar 7, 2013` — `- Removed legacy command line hard-coded partition name parameters.` — `ebbc3e7`
- `Jan 23, 2013` — `- Incrementing to 1.4 RC2.` — `8c6b20a`
- `Jan 22, 2013` — `- Changed interpretation of packet size reponses of 0 from meaning "don't` — `31b1b0b`
- `Oct 1, 2012` — `Heimdall 1.4 RC1:` — `6cd6b35`
- `Mar 31, 2012` — `Updated version to 1.3.2 and copyright notices to 2012.` — `66f1e84`
- `Mar 29, 2012` — `Renamed partitionType to chipIdentifier as partition type was incorrect.` — `907c942`
- `Sep 11, 2011` — `Heimdall 1.3.1` — `0de82e0`
- older entries (2011) continue below; no entry postdates `May 11, 2017`.

No commit title on this page mentions a print-pit/format-string change,
and none postdates the `v1.4.2` bump. This proves only that upstream
master stopped at v1.4.2-era in 2017 — it says nothing about the
downstream v2.2.2 fork binary, whose source ref is unreachable above.

## 4. Verdict reasoning

- `FORMAT-SAME` requires v2.2.2 quotes matching master templates —
  no v2.2.2 source was reachable at `v2.2.2` (PITWEB prior), `2.2.2`
  (fetch 3, 404), or `release/v2.2.2` (fetch 4, 404), and no such tag
  exists in the verbatim tag list (fetch 1). Cannot claim SAME.
- `FORMAT-DIFFERS` requires quoting both formats — the v2.2.2 side
  cannot be quoted. Cannot claim DIFFERS.
- Therefore: **UNREACHABLE-2.2.2**.

## 5. Implication for `scripts/pit-parse.py` (spec only, no edit)

- Current fixed parser (per `PITWEB-AUDIT.md` §3: dashed
  `--- Entry #N ---` boundary via
  `ENTRY_RE = re.compile(r"(?i)^[\s\-]*entry\s*#\d+\b")`, obsolete-line
  guard in `labelled_int`, `Partition Block Count:` taken from before
  `Partition Name:` in the same entry via `backward_labelled`) is
  proven only against the master template.
- **Master-fix risk:** if the local v2.2.2 fork prints a different
  order (e.g. `Partition Name:` before `Partition Block Count:`),
  different labels, or a non-dashed entry header, the master-specific
  paths could miss or misattribute the size. The parser's tolerant
  forward/second-pass paths may still cope, but that is unproven —
  neither SAME nor DIFFERS evidence exists for v2.2.2.
- Spec for a future lane (no edit now): obtain a real v2.2.2
  `print-pit` sample (e.g. `--file` form on a known PIT file, or an
  authorised device capture), run the current parser on it, and only
  then adjust rules if a proven mismatch appears. Until then, do not
  treat the master-fix as proven for the v2.2.2 binary.

## 6. Harness (`scripts/test-heim22.py`, stdlib)

- Default: asserts audit tokens — verdict word `UNREACHABLE-2.2.2`,
  master template token `Partition Block Count:`, master tokens
  `--- Entry #%d ---` and `Partition Name: %s`, fetch URLs/statuses
  (tags, releases, both 404 alternate refs, commits page), verbatim
  tag names `v1.4.2`/`v1.1.1`, releases text
  `There aren’t any releases here`, latest commit
  `Bumped version to 1.4.2` / `May 11, 2017`, and current parser
  master-fix tokens (`[\s\-]*entry`, `obsolete`). Scratch:
  `tmp/phase-heim22/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-heim22/`, flips
  verdict token `UNREACHABLE-2.2.2` → `FORMAT-SAME` in the copy, runs
  the token asserts against the copy → FAIL rc1 expected.
- Results: default PASS rc0 (`logs/phase-heim22-harness.log`), seed
  FAIL rc1 expected (`logs/phase-heim22-seed.log`), plus post-cleanup
  reruns (`logs/phase-heim22-harness-postclean.log`,
  `logs/phase-heim22-seed-postclean.log`).

## 7. Deliverables / cleanup

- Deliverables: this audit (`HEIM22-AUDIT.md`),
  `scripts/test-heim22.py`, `logs/phase-heim22-*.log`.
  `scripts/pit-parse.py` NOT edited.
- Scratch `tmp/phase-heim22/` deleted, verified absent in
  `logs/phase-heim22-cleanup.log`.
