# FEEDDECIDE audit — coordinator decision spec for feed dir-name mismatch (SPEC ONLY)

FEEDDECIDE_VERDICT=SPEC-ONLY-NO-ACTION-TAKEN

Lane FEEDDECIDE. Spec only: NO config edit, NO symlink created, NO
fetch/build, NO emulation/QEMU, NO git ops this lane. Python harness
only (`nice -n 10`, bounded reads of the named audits + the
`MU_EDK2_DIR` config token only). Scratch only
`tmp/phase-feeddecide/` (harness `--seed` copy; deleted at end,
verified absent). Logs: `logs/phase-feeddecide-*.log`.
Coordinator decides A/B/C below; this lane picks none.

Sources read: `FEEDRESTORE4-AUDIT.md` (PIN-MISMATCH, found
`89034cbb` at commit `cfb93724…`, GenFw/Gate3A tokens in found dir,
sentinel equal), `FEEDHASH-AUDIT.md` (sibling snapshot below),
`FD12SPEC2-AUDIT.md` (MODE-A exact-name expectation §1/§2),
`FD12SPEC3-AUDIT.md` (Gate 3A-GenFds §2 + STOP v2 §1),
`config/a71.env` (`MU_EDK2_DIR` line only, read-only),
`R09RESOLVE-AUDIT.md` (G0–G10 approval framing §3/§4).

**FEEDHASH sibling snapshot: PRESENT.** Verdict token
`FEEDHASH_VERDICT=HASH-EXPLAINED` (FEEDHASH-AUDIT.md:3). Exact inputs
quoted by FEEDHASH (only two matches in 26 tries, FEEDHASH §4):

```
sha1("https://github.com/microsoft/mu_basecore.git\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c
sha1("https://github.com/microsoft/mu_basecore.git\nrelease/202608")[:8]=89034cbb
```

Full sha1: expected-input `8f10084c7314d26e1bcc0622ab412f90fa56c6ce`;
found-input `89034cbb85b42ba8f3cbf32e2213406c35c2d281`
(FEEDHASH-AUDIT.md:145-146). Separator is a literal newline; git form
is the full https URL; only the `revision` operand differs —
schema_version==2 → full commit → `8f10084c` (expected);
schema_version!=2 → `ref` → `89034cbb` (found); fetched content
commit identical (FEEDHASH-AUDIT.md:18-24,39-45). No old-tool
hypothesis needed (FEEDHASH-AUDIT.md:148-151).

## 1. Fact table: expected vs found (sourced quotes)

| Item | Expected (`8f10084c` name) | Found (`89034cbb` name) |
|---|---|---|
| Dir name / presence | `mu_basecore-8f10084c` ABSENT — "expected exact `mu_basecore-8f10084c` ABSENT" (FEEDRESTORE4-AUDIT.md:153-156); "Feed dir token as found: `mu_basecore-89034cbb` PRESENT … expected … ABSENT" | `mu_basecore-89034cbb` PRESENT in `/home/signalss/a71/UniXNU/out/feeds` (FEEDRESTORE4-AUDIT.md:153-158) |
| Config pointer | `MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (config/a71.env:2, read only; also FEEDHASH-AUDIT.md:77) | No config repoint performed (FEEDRESTORE4-AUDIT.md:155-156,170-171) |
| Commit | Hash-input operand full commit (FEEDHASH quote above); schema2 branch `revision = … entry.get('commit') …` (FEEDHASH §1, feeds.py:242) | Found-dir HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` == feeds.toml:44 commit (FEEDHASH-AUDIT.md:84-86; FEEDRESTORE4-AUDIT.md:166-169: fetch log `cfb93724a06f`, sweet `unixnu.lock` `[source."edk2"] commit = "cfb93724…"`) |
| Why the name differs | `sha1("https://github.com/microsoft/mu_basecore.git\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c` (FEEDHASH-AUDIT.md:141) | `sha1("https://github.com/microsoft/mu_basecore.git\nrelease/202608")[:8]=89034cbb` (FEEDHASH-AUDIT.md:142); sweet `board.toml` has NO `schema_version` → schema-1/ref branch (FEEDRESTORE4-AUDIT.md:160-165; FEEDHASH-AUDIT.md:47-60) |
| GenFw | `BaseTools/Source/C/bin/GenFw` absent at expected dir (expected dir absent) (FEEDRESTORE4-AUDIT.md:173-175) | Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` exists, 43 B, exec True, mode 755; **`BaseTools/Source/C/bin/GenFw` ABSENT in found dir** (no `bin/` dir) (FEEDRESTORE4-AUDIT.md:173-175) |
| Gate 3A (FD12SPEC2 §1) | NOT satisfied at expected: "at EXPECTED `mu_basecore-8f10084c` NOT satisfied (dir absent)" (FEEDRESTORE4-AUDIT.md:177-178). Gate definition: feed root present AND `BaseTools/Source/C/bin/GenFw` exec AND `MdeModulePkg` present AND brotli `c/include` present (FD12SPEC2-AUDIT.md:82-86) | NOT a Gate 3A pass at expected path (FEEDRESTORE4-AUDIT.md:183-184); GenFw-bin item fails in found dir too (row above) |
| Gate 3A-GenFds tokens (FD12SPEC3 §2) | Feed paths spelled `…/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py` + `Section.py` (FD12SPEC3-AUDIT.md:91-92,98-104) — unverifiable at absent expected dir | In FOUND only: `FfsInfStatement.py` present (56034 B), `Trying to apply common rule` line 620, `Packing binaries from inf file` line 519; `Section.py` present (6664 B), `is not same with file type` line 134 (FEEDRESTORE4-AUDIT.md:178-183). "Presence/emitter tokens pass in found dir only; do not claim Gate 3A pass at expected path" (FEEDRESTORE4-AUDIT.md:183-184) |
| Sentinel | In-tree GenFw sha256 prefix before `2055ecdee465e3e4` (FEEDRESTORE4-AUDIT.md:51-54) | After == before: "sha256 prefix `2055ecdee465e3e4` == before. PASS" (FEEDRESTORE4-AUDIT.md:186-187) |

Headline fact: dir-name/pin-key mismatch, not fetched-commit
mismatch (FEEDRESTORE4-AUDIT.md:170-171; FEEDHASH-AUDIT.md:22-24).

Barrier applying to every option below (FEEDHASH-AUDIT.md:195-198):
"None of A/B/C alone makes MODE-A eligible while
`BaseTools/Source/C/bin/GenFw` is absent in the found tree."
FD12SPEC3 STOP v2 also stands on any retry: any-match of S1
(`File Type 'PE32' of File ScmDxe.efi … is not same with file type
'DXE_DEPEX' …`), S2, or S3 in a build log = STOP NEGATIVE
(FD12SPEC3-AUDIT.md:32-44,46-52).

## 2. OPTION A — repoint config to found dir

Exact config line change (from → to verbatim; ONE line of
`config/a71.env`, line 2):

```
from: MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c
to:   MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb
```

(FROM line verbatim config/a71.env:2; TO value as spec'd in
FEEDHASH-AUDIT.md:169-170.)

FD12SPEC2 MODE-A name-expectation revision text (proposed
replacement lines; current FD12SPEC2 lines quoted first, then
proposed — spec only, FD12SPEC2-AUDIT.md unedited this lane):

Current (FD12SPEC2-AUDIT.md:63-66,82-86,108):

```
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c && echo CONFIG_FEED_OK || echo CONFIG_FEED_FAIL
test -x /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw && echo CONFIG_GENFW_EXEC_OK || echo CONFIG_GENFW_EXEC_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg && echo CONFIG_MDE_OK || echo CONFIG_MDE_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/c/include && echo CONFIG_BROTLI_OK || echo CONFIG_BROTLI_FAIL
Gate 3A (config feed, decides MODE-A eligibility): feed root
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` present AND
its `BaseTools/Source/C/bin/GenFw` present with exec bit AND
`MdeModulePkg` present AND brotli `c/include` present
EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools
```

Proposed replacement (same lines, `8f10084c` → `89034cbb` only;
every other Gate 3A item unchanged):

```
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb && echo CONFIG_FEED_OK || echo CONFIG_FEED_FAIL
test -x /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/bin/GenFw && echo CONFIG_GENFW_EXEC_OK || echo CONFIG_GENFW_EXEC_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg && echo CONFIG_MDE_OK || echo CONFIG_MDE_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/c/include && echo CONFIG_BROTLI_OK || echo CONFIG_BROTLI_FAIL
Gate 3A (config feed, decides MODE-A eligibility): feed root
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb` present AND
its `BaseTools/Source/C/bin/GenFw` present with exec bit AND
`MdeModulePkg` present AND brotli `c/include` present
EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools
```

Knock-on amendments in the same approved change (not optional under
A): FD12SPEC3 Gate 3A-GenFds feed paths/checks
(FD12SPEC3-AUDIT.md:91-92,98-104,111-112) and the FD12SPEC2 §3
escalation/restored-path lines (FD12SPEC2-AUDIT.md:169-171,175-176)
still spell `8f10084c`; MODE-A step 2 otherwise stands (no
`MU_EDK2_DIR=` override, `-u MU_EDK2_DIR …` list, post-staging
`EDK_TOOLS_PATH` token must appear — FD12SPEC2-AUDIT.md:101-110).

R09 retry preconditions restated (R09RESOLVE-AUDIT.md §3/§4, short):
GO count = 11 (G0–G10), all PASS before any tmp-copy edit/build —
G0 coordinator approval (approves R09 literals; the feed-option
choice itself is an additional approval, not covered by G0 as
written), G1 sentinel-before, G2 script verbatim, G3 SRC+disk, G4
depprobe replay, G5 U1 literal in hand, G6 U2 literal in hand, G7
tmp-copy guards, G8 J2 caps staged, G9 defaults, G10 syntax+diff
gate. "Coordinator approval is still required before any build…
No build lane may proceed on this audit alone"
(R09RESOLVE-AUDIT.md:296-301). On top of G0–G10, an FD12 retry
additionally needs FD12SPEC2 MODE-A eligibility (§1 Gate 3A +
§2 step 2) and FD12SPEC3 Gate 3A-GenFds, under STOP v2 (§1).

Hardcode census for OPTION A (token `8f10084c`, glob
`scripts/*.sh` + `scripts/*.py`, snapshot at this lane's start,
BEFORE this lane's new harness was written; claim-scoped to that
glob/snapshot): **90 matching lines in 46 files — 0 in `*.sh`,
90 in `*.py` test harnesses.** A repoint therefore breaks nothing
in the shell build scripts by this token (FD12SPEC2-AUDIT.md:105-106:
script derives `EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"` from the
env value), but every `.py` harness below that reads feed files via
a hardcoded `Path("…/mu_basecore-8f10084c…")` or asserts the
`8f10084c` audit token would need a paired amendment or would fail
against the absent expected dir. File:lines:

```
scripts/test-assets4.py:62,82
scripts/test-chksum.py:17
scripts/test-chksum2.py:19
scripts/test-cntvct.py:16
scripts/test-cpudxe.py:37
scripts/test-dxeseq.py:27
scripts/test-efierr.py:6
scripts/test-efirt.py:36
scripts/test-envdxe.py:51
scripts/test-exc2.py:13
scripts/test-exchandler.py:105
scripts/test-falseassert.py:6
scripts/test-fbserial.py:17,169
scripts/test-fd12spec2.py:48,49
scripts/test-fd12spec3.py:61,62,63
scripts/test-feedhash.py:3,4,15,27,30,31,32,33,106
scripts/test-feedrestore.py:16,17,31,72
scripts/test-feedrestore2.py:17,18,40,95
scripts/test-feedrestore3.py:31,32,75,76,89,90,122
scripts/test-feedrestore4.py:20,42,91,92,154
scripts/test-feedtoml2.py:30,31,56,111,112,160
scripts/test-feedweb.py:22,34,45,48,49,50,103
scripts/test-gap529.py:15
scripts/test-gcd.py:31
scripts/test-gcd2357.py:19
scripts/test-genfwdiag.py:14,29
scripts/test-handledb.py:19
scripts/test-hangsynth7.py:6,32
scripts/test-hobline.py:5,24
scripts/test-hobzero.py:27
scripts/test-imgattr.py:42
scripts/test-memprot.py:27
scripts/test-memprot2.py:15
scripts/test-memprot3.py:36
scripts/test-mmualoc.py:25
scripts/test-pageassert.py:39
scripts/test-pagetbl.py:19
scripts/test-r09fd2.py:49
scripts/test-r09fd3.py:52
scripts/test-release2.py:29
scripts/test-release4.py:47
scripts/test-rtc513uefi.py:37
scripts/test-scmdiag.py:9,12
scripts/test-secphit.py:22
scripts/test-status1.py:49
scripts/test-status2.py:55
```

OPTION A risks: (i) paired-amendment scope above (46 harness files
+ FD12SPEC2/FD12SPEC3 lines) if those harnesses must stay green —
unamended, their feed reads target the absent dir; (ii) config
value diverges from every historical R08/R11/GENFWDIAG token
(FEEDHASH-AUDIT.md:175-176); (iii) still does NOT pass Gate 3A:
found dir lacks `BaseTools/Source/C/bin/GenFw`
(FEEDHASH-AUDIT.md:176-177); (iv) reversible by reverting the one
config line, but any bulk harness amendments are a larger revert.

## 3. OPTION B — symlink expected-name → found dir

Exact command spec (spec only; NOT run this lane). Precondition:
expected path absent (`test -e …/mu_basecore-8f10084c` must fail,
else STOP — never overwrite a real dir):

```
ln -s /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c
```

Post-creation checks (spec): `test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
→ CONFIG_FEED_OK (path resolves through the symlink); Gate 3A-GenFds
`test -f`/`grep -n` lines (FD12SPEC3-AUDIT.md:98-104) resolve into
the found tree at the `8f10084c` spelling.

Same hardcode census as OPTION A (identical snapshot: 90 matching
lines, 46 files, 0 in `*.sh` — list in §2 above, not repeated).
Under B that census is inert: **the symlink keeps all paths valid**
— every hardcoded `…/mu_basecore-8f10084c/…` read and the
script-derived `EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"` string
still spell `8f10084c`, so FD12SPEC2 fixed-path `test -d`/`test -x`
and the quoted post-staging token match literally with zero config
change (FEEDHASH-AUDIT.md:180-183).

OPTION B risks: (i) any tool resolving realpath sees `89034cbb`
(FEEDHASH-AUDIT.md:183-184) — build-log header tokens are then
spelling-dependent, verify at staging; (ii) a future schema2 fetch
creating a real `8f10084c` dir collides with the symlink — remove
symlink first (FEEDHASH-AUDIT.md:184-185); (iii) tool re-fetch
wiping it: UNVERIFIED from the named sources — whether a future
`unixnu fetch` cleans unknown entries under `out/feeds/` is not
stated in any source read this lane (a schema1 fetch targets the
`89034cbb` path per §1, so it should not need the symlink name);
the fetch lane must listdir `out/feeds` before/after and treat a
missing symlink as "recreate per this spec", not as a dir present;
(iv) gitignore: the symlink lives outside this project repo (under
`/home/signalss/a71/UniXNU/out/feeds/`), so this repo's `.gitignore`
cannot delete or hide it; the UniXNU clone's own ignore/clean
policy for `out/` is not in the named sources — UNVERIFIED, same
listdir guard as (iii); (v) GenFw bin gate still fails through the
symlink (target lacks `BaseTools/Source/C/bin/GenFw`) — symlink
fixes the name, not Gate 3A (FEEDHASH-AUDIT.md:186-187).
Reversibility: `rm` the symlink only; config untouched.

## 4. OPTION C — wait-for-old-name / real `8f10084c` dir

Dependency: FEEDHASH verdict. Snapshot PRESENT =
`HASH-EXPLAINED` (§ header): waiting/re-fetching under the current
sweet (schema1) context reproduces `89034cbb` again — ref branch is
forced (FEEDHASH-AUDIT.md:188-190; feeds.py:242 branch in §1). Time
passing changes nothing; "wait" alone produces no old-name dir.

Evidence needed before C is executable (coordinator/fetch lane):
(1) a schema_version==2 board context in hand (the branch that
feeds the full-commit operand → `8f10084c` at the same commit
`cfb93724a06ff86ff5ba971413368a7809ee42a5`; FEEDHASH-AUDIT.md:
190-193) — no old tool version required (FEEDHASH-AUDIT.md:148-151);
(2) a fetch under that context creating a REAL (non-symlink)
`mu_basecore-8f10084c` dir (if B's symlink exists, remove it first,
§3 risk ii); (3) post-fetch re-check of ALL MODE-A items at the
real dir: FD12SPEC2 Gate 3A four items (incl.
`BaseTools/Source/C/bin/GenFw` exec — not supplied by a name change
alone; §1 barrier) + FD12SPEC3 Gate 3A-GenFds pair/emitter strings.
None of (1)–(3) is in hand at this snapshot; C is the only option
that yields a real old-name dir, and the heaviest (new fetch +
separate GenFw-bin satisfaction).

## 5. Recommendation CRITERIA only (coordinator decides; no pick forced)

| Criterion | Evidence at this snapshot | Discriminates |
|---|---|---|
| Commit-equality evidence | STRONG: HASH-EXPLAINED — both names are current-code `_clone_dir` outputs over the same feeds.toml pin; found HEAD `cfb93724…` == feeds.toml:44 (FEEDHASH-AUDIT.md:18-24,84-86,140-151; §1 table) | Gates A/B content-safety: name mismatch is key-only, not content drift |
| Hardcode-count | A: 90 matching lines / 46 `.py` files (0 `.sh`) need paired amendment or stay red (§2 census). B: 0 amendments, all paths valid via symlink (§3). C: 0 amendments (real dir at old spelling) | A vs B/C on blast radius |
| Reversibility | A: one config line revert (+ bulk revert if harnesses amended). B: remove one symlink, config untouched. C: heaviest — new fetch tree; revert = delete/ignore extra dir + repoint | B lightest, C heaviest |
| Gate completeness (all options) | GenFw bin absent in found tree ⇒ no A/B/C alone passes FD12SPEC2 Gate 3A GenFw-exec item (§1 barrier); FD12SPEC3 GenFds tokens present in found tree only | Equalizer: option choice does not clear MODE-A eligibility by itself |

Dominance statement (per FEEDHASH snapshot PRESENT): the
commit-equality criterion dominates as the gating criterion — with
HASH-EXPLAINED, A and B both rest on identical fetched content, so
the decision reduces to hardcode-count/reversibility, which the
coordinator weighs above. (FEEDHASH's own reading, quoted not
adopted: "B if only the exact-name gate wiring must pass unchanged,
A only with a paired FD12SPEC2 token amendment, C-schema2 only if a
real dir is mandated" — FEEDHASH-AUDIT.md:195-198.)

## 6. Harness / cleanup (this spec lane)

`scripts/test-feeddecide.py` (stdlib, reads this audit + the
`MU_EDK2_DIR` config token only): asserts audit tokens
(`89034cbb`, `8f10084c`, `OPTION A`, `OPTION B`, `OPTION C`,
`FEEDHASH_VERDICT=HASH-EXPLAINED`, both exact sha1 input lines,
found commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`, GenFw
wrapper token, Gate 3A-GenFds tokens, sentinel prefix
`2055ecdee465e3e4`, census `90`/`46`, config FROM/TO lines) and
that `config/a71.env` still carries the FROM line (spec-only: no
repoint applied). `--seed`: copies audit to
`tmp/phase-feeddecide/seed-audit.md`, flips `89034cbb` →
`89034cbX` in the copy; seeded verify must FAIL rc1; production
audit untouched (sha256 before/after); seed copy + scratch dir
removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feeddecide.py` | PASS rc0 | `logs/phase-feeddecide-harness.log` |
| `nice -n 10 python3 scripts/test-feeddecide.py --seed` | FAIL rc1 expected | `logs/phase-feeddecide-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feeddecide-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feeddecide-seed-postclean.log` |

Cleanup: `tmp/phase-feeddecide/` deleted, verified absent
(`logs/phase-feeddecide-cleanup.log`). Deliverables only: this
audit, `scripts/test-feeddecide.py`, `logs/phase-feeddecide-*.log`.
No config/symlink/fetch/build action taken.
