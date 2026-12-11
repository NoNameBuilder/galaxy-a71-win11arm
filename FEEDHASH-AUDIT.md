# FEEDHASH audit — why mu_basecore-89034cbb (found) != mu_basecore-8f10084c (expected)

FEEDHASH_VERDICT=HASH-EXPLAINED

Lane FEEDHASH. Static analysis only: NO builds/fetches/config edits, NO
emulation/QEMU. Python only (`nice -n 10`, clone reads <=512KB/file; sole
`sha1` hit in `scripts/unixnu/*.py`). No git ops except read-only
`git rev-parse HEAD` in the found feed dir. Scratch only
`tmp/phase-feedhash/` (deleted at end, verified absent). Logs:
`logs/phase-feedhash-*.log`. Sources: `FEEDRESTORE4-AUDIT.md` (PIN-MISMATCH:
expected `mu_basecore-8f10084c` ABSENT, found `mu_basecore-89034cbb` at commit
`cfb93724...`, GenFw/Gate3A tokens in found dir, sentinel equal),
`FEEDTOML2-AUDIT.md` (dir=sha1(git+commit)[:8] under schema2), `GENFWDIAG-AUDIT.md`
(old feed path token context: R08/R11 `EDK_TOOLS_PATH = .../mu_basecore-8f10084c/BaseTools`),
`config/a71.env` (`MU_EDK2_DIR` line only, below), FD12SPEC2-AUDIT.md (MODE-A
exact-name expectation, § Options).

**Headline: both hashes come from the SAME current `_clone_dir` code. The
separator is a literal newline, the git form is the full
`https://github.com/microsoft/mu_basecore.git` URL, and only the `revision`
operand differs: schema_version==2 -> full commit -> `8f10084c` (expected);
schema_version!=2 -> `ref` -> `89034cbb` (found). The fetched content commit
is identical (`cfb93724a06ff86ff5ba971413368a7809ee42a5`); only the dir-name
key differs. No old-tool-version hypothesis is needed.**

## 1. Dir-naming function (live clone `/home/signalss/a71/UniXNU`, verbatim)

Bounded listdir `scripts/unixnu/` (31 entries; log
`logs/phase-feedhash-collect.log`); sole `sha1` hit in `scripts/unixnu/*.py`:

```
scripts/unixnu/feeds.py:240: def _clone_dir(ctx, entry, revision=None):
scripts/unixnu/feeds.py:241:     # Commit-specific directories allow targets to resolve different source pins.
scripts/unixnu/feeds.py:242:     revision = (revision or entry.get('commit') or entry.get('ref', '')) if ctx.schema_version == 2 else entry.get('ref', '')
scripts/unixnu/feeds.py:243:     key = hashlib.sha1(f'{entry["git"]}\n{revision}'.encode()).hexdigest()[:8]
scripts/unixnu/feeds.py:244:     return ctx.feeds_dir / f'{Path(entry["git"]).stem}-{key}'
```

Input construction, exactly: `f'{entry["git"]}\n{revision}'` — git URL form as
stored in feeds.toml (full https URL, see §2), then a literal newline
separator, then revision; `.encode()` (utf-8), sha1 hexdigest truncated
`[:8]`. Dir prefix is `Path(entry["git"]).stem` = `mu_basecore` (verified live).
Branch: schema_version==2 uses the passed/pinned revision (falling back to
`commit`, then `ref`); otherwise (schema 1) revision is forced to
`entry.get('ref', '')`, ignoring the pinned commit for naming.

Schema source (why the found fetch took the ref branch):

```
scripts/unixnu/config.py:131:         self.schema_version = self.raw_board.get('schema_version', 1)
```

Sweet device `board.toml` has NO `schema_version` field (token check live this
lane: absent; FEEDRESTORE4-AUDIT.md:160-165 records the same), so
`schema_version` defaults to 1 -> ref branch -> `89034cbb`. The expected
`8f10084c` name is the schema_version==2 branch (commit operand), as
FEEDTOML2-AUDIT.md §2 recomputed. Note `pinned_revision` (feeds.py:247-252)
still resolves the commit for checkout in schema1; only the dir key uses ref,
which is why found-dir HEAD (below) is the correct commit despite the
"wrong" name.

## 2. feeds.toml pin (live verbatim, clone root)

```
feeds.toml:40: name = "edk2"
feeds.toml:41: kind = "refer"
feeds.toml:42: git = "https://github.com/microsoft/mu_basecore.git"
feeds.toml:43: ref = "release/202608"
feeds.toml:44: commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
```

Full commit `cfb93724a06ff86ff5ba971413368a7809ee42a5` taken from this live
line, corroborated by found-dir HEAD (§3) — not from the short `cfb93724...`
in older audits. Config token (read only, no edit):

```
MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c
```

## 3. Found vs expected dir + same-commit evidence

- `mu_basecore-89034cbb` PRESENT, `mu_basecore-8f10084c` ABSENT in
  `/home/signalss/a71/UniXNU/out/feeds` (live this lane; FEEDRESTORE4 §VERIFY).
- Found dir `.git` present; read-only `git rev-parse HEAD` in found dir =
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` (rc0) == feeds.toml:44 commit.
  Same commit, different key. (FEEDRESTORE4 also: fetch log
  `== fetch https://github.com/microsoft/mu_basecore.git cfb93724a06f`,
  sweet `unixnu.lock` `[source."edk2"] commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"`,
  sentinel prefix `2055ecdee465e3e4` equal before/after.)
- GenFw/Gate3A in found dir (FEEDRESTORE4, recorded not re-proven here):
  `BaseTools/BinWrappers/PosixLike/GenFw` wrapper exec present (43B);
  `BaseTools/Source/C/bin/GenFw` ABSENT in found dir; GenFds emitter pair
  present in found dir only. This matters for Options (§5): renaming alone
  does not satisfy the script-gate GenFw path.

## 4. Hash tests (python hashlib sha1; full table in collect log)

Method validated on (a) as-coded current values: schema1-as-coded
`https://github.com/microsoft/mu_basecore.git` + `\n` + `release/202608`
reproduces found `89034cbb` exactly. Then (b) URL variants
(`microsoft/mu_basecore.git`, `https://github.com/microsoft/mu_basecore.git`,
`git@github.com:microsoft/mu_basecore.git`) x separators (`\n` as-coded,
empty) x revisions (full commit, `release/202608`, short `cfb93724`,
short12 `cfb93724a06f`) = 24 candidates, plus 2 reversed-order spot checks.
Full sha1 + input repr per candidate: `logs/phase-feedhash-collect.log`.
First8 per candidate (`https`=full URL, `short`=microsoft/..., `ssh`=git@...;
`FULL`=full commit above, `REF`=`release/202608`):

| # | url | sep | rev | first8 |
|---|---|---|---|---|
| 01 | short | \n | FULL | 59b4dd95 |
| 02 | short | \n | REF | 5a8a29d1 |
| 03 | short | \n | cfb93724 | 971983ca |
| 04 | short | \n | cfb93724a06f | 89fca242 |
| 05 | short | (empty) | FULL | b8e94516 |
| 06 | short | (empty) | REF | a6fa97e1 |
| 07 | short | (empty) | cfb93724 | c0b21a7f |
| 08 | short | (empty) | cfb93724a06f | 444f5926 |
| 09 | https | \n | FULL | 8f10084c |
| 10 | https | \n | REF | 89034cbb |
| 11 | https | \n | cfb93724 | 8e999753 |
| 12 | https | \n | cfb93724a06f | 0cb000e6 |
| 13 | https | (empty) | FULL | c4be95ba |
| 14 | https | (empty) | REF | b4635e61 |
| 15 | https | (empty) | cfb93724 | f50d03c5 |
| 16 | https | (empty) | cfb93724a06f | f7ddd6cc |
| 17 | ssh | \n | FULL | b5ed8cd3 |
| 18 | ssh | \n | REF | 6790859d |
| 19 | ssh | \n | cfb93724 | 42942947 |
| 20 | ssh | \n | cfb93724a06f | ceef7a73 |
| 21 | ssh | (empty) | FULL | 8328afcd |
| 22 | ssh | (empty) | REF | 236a267a |
| 23 | ssh | (empty) | cfb93724 | e42f4fcd |
| 24 | ssh | (empty) | cfb93724a06f | 49257256 |

(Harness recomputes independently and does not depend on this table.)

Exact matches (only two in all 26 tries):

```
sha1("https://github.com/microsoft/mu_basecore.git\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c
sha1("https://github.com/microsoft/mu_basecore.git\nrelease/202608")[:8]=89034cbb
```

Full sha1: expected-input `8f10084c7314d26e1bcc0622ab412f90fa56c6ce`;
found-input `89034cbb85b42ba8f3cbf32e2213406c35c2d281`. Reversed order
(`revision\nURL`) gives `3efb08e0` / `b5559ec5` — no match. Short-commit
forms give no match. **VERDICT: HASH-EXPLAINED** — exact input producing
`8f10084c` is the schema2 operand above; exact input producing found
`89034cbb` is the schema1 (ref) operand above. Old-tool difference: not
required, ruled unnecessary by current-code branch reproduction.

## 5. Options spec (no action taken; coordinator decision)

FD12SPEC2 MODE-A exact-name expectation (quoted, impact baseline):

```
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c && echo CONFIG_FEED_OK || echo CONFIG_FEED_FAIL
Gate 3A (config feed, decides MODE-A eligibility): feed root
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` present AND
its `BaseTools/Source/C/bin/GenFw` present with exec bit AND
`MdeModulePkg` present AND brotli `c/include` present
`EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
```

(FD12SPEC2-AUDIT.md:63,82-86,108; MODE-A step 2 also requires no
`MU_EDK2_DIR=` override and post-staging header token above.)

- **A. Repoint config `MU_EDK2_DIR` to found dir.** One-line config edit:
  `MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`.
  Same-commit evidence: found HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`
  == feeds.toml:44 (above). Impact: breaks FD12SPEC2 literal expectations —
  Gate3A fixed-path tests and the `EDK_TOOLS_PATH = ...8f10084c/BaseTools`
  post-staging token would need amending to the `89034cbb` name in the same
  approved change; config value then diverges from every historical
  R08/R11/GENFWDIAG token. Still does NOT pass Gate3A as-is: found dir lacks
  `BaseTools/Source/C/bin/GenFw` (only BinWrappers wrapper) per FEEDRESTORE4.
- **B. Symlink old-name -> found dir.** Create
  `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` ->
  `mu_basecore-89034cbb`. Impact: zero config change; FD12SPEC2 fixed-path
  `test -d`/`test -x` follow the symlink and the script-derived
  `EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"` string still spells `8f10084c`,
  so the quoted post-staging token matches literally. Risks: any tool
  resolving realpath sees `89034cbb`; a future schema2 fetch creating a real
  `8f10084c` dir would collide with the symlink (remove symlink first);
  GenFw bin gate still fails through the symlink (target lacks
  `BaseTools/Source/C/bin/GenFw`) — symlink fixes the name, not Gate3A.
- **C. Fetch with old tool.** Not needed per HASH-EXPLAINED: re-fetching
  under the current schema1 (sweet) context reproduces `89034cbb` again. If
  a real (non-symlink) `8f10084c` dir is required, the current tool under a
  schema_version==2 board context produces exactly that name at the same
  commit (schema2 branch, §1) — no old tool required. Any fetch lane must
  still separately satisfy Gate3A GenFw-exec/brotli items before MODE-A.

Recommended reading (no action): B if only the exact-name gate wiring must
pass unchanged, A only with a paired FD12SPEC2 token amendment, C-schema2
only if a real dir is mandated. None of A/B/C alone makes MODE-A eligible
while `BaseTools/Source/C/bin/GenFw` is absent in the found tree.

## 6. Harness

`scripts/test-feedhash.py` (stdlib, python only): parses live feeds.toml
git/ref/commit itself, recomputes all 24 URL/sep/rev candidates plus the two
as-coded branch hashes independently, asserts `89034cbb` reproduced (schema1
ref input), asserts the `8f10084c` match set is exactly the single
https+`\n`+full-commit input, checks found-dir HEAD file == full commit,
expected dir ABSENT / found PRESENT, sweet board schema_version absent,
config `MU_EDK2_DIR` token == expected path, and audit tokens including
`FEEDHASH_VERDICT=HASH-EXPLAINED`. `--seed`: copies audit to
`tmp/phase-feedhash/seed-audit.md`, flips every expected-hash token
`8f10084c` -> `8f10084X` in the copy, seeded verify must FAIL rc1;
production audit untouched (sha256 before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| collect + hash tests | rc0 | `logs/phase-feedhash-collect.log` |
| `nice -n 10 python3 scripts/test-feedhash.py` | PASS rc0 | `logs/phase-feedhash-harness.log` |
| `nice -n 10 python3 scripts/test-feedhash.py --seed` | FAIL rc1 expected | `logs/phase-feedhash-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedhash-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedhash-seed-postclean.log` |

Cleanup: `tmp/phase-feedhash/` deleted, verified absent
(`logs/phase-feedhash-cleanup.log`). No config edits, no fetches, no builds.
