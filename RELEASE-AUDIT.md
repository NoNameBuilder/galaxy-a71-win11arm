# RELEASE-AUDIT — v0.1.0-alpha GitHub release

Lane DH (publish). Host-only: no flashing/device ops by this lane.
Account: `NoNameBuilder` (`gh` verified, scopes `repo`+`workflow`).

| Item | Value |
|---|---|
| Repo | https://github.com/NoNameBuilder/galaxy-a71-win11arm |
| Tag | `v0.1.0-alpha` |
| Code commit | `483dc51bccd6bad254c25f024a79c6362d2d6b3a` (FD8/ACPI/boot.img source snapshot) |
| Release commit | commit containing this audit = tag target / `HEAD` at tagging (verify: `scripts/test-github-release.py` asserts HEAD == tag target; exact sha recorded in post-release addendum below) |
| Assets | `out/Mu-a71-boot.img`, `out/SILICIUM_UEFI-windows8.fd`, `SHA256SUMS.txt` |

## Asset table (local; remote verified by harness after release)

| Asset | Size (bytes) | SHA256 |
|---|---:|---|
| `Mu-a71-boot.img` | 1519616 | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` |
| `SILICIUM_UEFI-windows8.fd` | 3145728 | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` |
| `SHA256SUMS.txt` | generated from above two (root copy + release asset) | — |

Verify locally: `(cd out && sha256sum -c ../SHA256SUMS.txt)` → both `OK`.
Remote check: `python3 scripts/test-github-release.py` compares remote asset
sizes (and `sha256:` digest when `gh` exposes it) against local files above.

## Tracked-file stats (code commit, before this audit file)

- Tracked files: 333 (+ this audit = 334 at tag), 5,133,126 bytes code-commit tree.
- By area: `acpi/` 128 files, `patches/` 41, `scripts/` 124, `config/` 1
  (`a71.env.example` only), `logs/` 6 (`*.txt` only).
- By suffix: `.py` 111, `.md` 99, `.dsl` 43, `.patch` 41, `.sh` 14,
  `.txt` 7, `.aml` 7, `.asl` 7, `.json` 1, `.example` 1, none 2.
- Largest tracked file: `patches/moorea-common-acpi.patch` (~525 KB).
  No tracked file >50 MB (harness asserts).

## Secrets scan

- Scanned all staged/tracked text files (333 at code commit) for:
  `gh*_`/`github_pat_` tokens, AWS keys, private-key headers, JWTs,
  Bearer tokens, generic `api_key/secret/password = "..."` assignments.
- Result: **CLEAN, 0 hits.** `config/a71.env` (local paths) is gitignored
  and not tracked. One earlier loose-pattern false positive only:
  `XHCI_VERDICT_TOKEN = "POSITIVE part of this patch = UiApp only"`
  in `scripts/test-fd9-stack.py` (verdict string, not a credential).
- No `gh` token strings in tracked files (pattern scan above).

## Ignored paths (`.gitignore`)

`tmp/` (active multi-lane scratch, ~6 GB — never commit/delete others'),
`out/` (538 MB build outputs; release assets only via GitHub Release),
`config/a71.env`, `__pycache__/`, `*.pyc`, `*.efi`, `*.depex`,
`*.fd`, `*.img`, `*.aml` with sole exception `!acpi/moorea-fixed/*.aml`
(7 small Moorea common-table AMLs, ~4 KB total, required FD build inputs),
`logs/*.log` (587 bulk logs, ~25 MB; 6 small `logs/*.txt` tracked),
`vendor/*` except `.gitkeep` (`vendor/` currently empty in git; clone
Moorea/Mu trees locally per `RESEARCH.md`, point `config/a71.env` at them).

## What works / what is NOT proven (release notes summary)

Works host-side: FD8 build PASS (hash above, `FD8-REPORT.md`);
ACPI validator exit 0 (`scripts/check-acpi.py`, `ACPI-CHECK.md`);
boot.img packed + header verified (`BOOTIMG-AUDIT.md`);
GPT/ESP image builder rehearsal minus ISO (`IMAGE-REHEARSAL-AUDIT.md`).

NOT proven: no Windows/device boot on SM7150-A71 yet; Windows needs
user ISO/WinPE ESP (`bootmgfw.efi`+BCD); UFS driver port incomplete;
touch/charger drivers absent. Test only via `fastboot boot`
(never flash), already-unlocked bootloader required, exact SM-A715F only.

## Caveats

- Many scripts contain dev-machine absolute paths (`/home/signalss/...`,
  e.g. `scripts/check-acpi.py` auto-located DTS defaults, Mu tree paths in
  audits). Those are evidence of the original host build, not portable
  defaults — set paths in `config/a71.env` / CLI flags on other machines.
- `logs/*.log` audit evidence referenced by `*.md` reports stays local
  (excluded for repo leanness); tracked `*.txt` + reports carry summaries.
- Parallel lanes were editing `scripts/` during publish; this release is
  the snapshot at the commits above. Uncommitted parallel-lane changes
  in the working tree are deliberately not included/staged by this lane.

## How to cut the next release

```bash
# 1. update EXPECTED sha256/size in scripts/test-github-release.py (+ TAG, README status)
python3 - <<'PY'  # regenerate sums after rebuilding out/ assets
import hashlib, pathlib
lines=[]
for name in ["Mu-a71-boot.img","SILICIUM_UEFI-windows8.fd"]:
    p=pathlib.Path("out")/name
    lines.append(f"# {name} size={p.stat().st_size}")
    lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}")
pathlib.Path("SHA256SUMS.txt").write_text("\n".join(lines)+"\n")
PY
(cd out && sha256sum -c ../SHA256SUMS.txt)
# 2. commit source only (never git add -f ignored tmp/out/logs/*.log)
git add -A && git commit -m "feat: ... (vX.Y.Z)"
git tag vX.Y.Z
# 3. push + release (assets read-only from out/)
git push origin main vX.Y.Z
gh release create vX.Y.Z --repo NoNameBuilder/galaxy-a71-win11arm \
  --title "vX.Y.Z" --notes-file RELEASE-NOTES.md \
  out/Mu-a71-boot.img out/SILICIUM_UEFI-windows8.fd SHA256SUMS.txt
# 4. verify
python3 scripts/test-github-release.py && python3 scripts/test-github-release.py --seed; echo seed_rc=$?  # seed must FAIL (rc=1)
```

## Post-release addendum (filled after tagging/push/release)

Local addendum only — committing it would move `HEAD` past the tag.
Tagged tree contains the audit version above; this section records
the verified remote state for the tagged tree.

- Release: https://github.com/NoNameBuilder/galaxy-a71-win11arm/releases/tag/v0.1.0-alpha
- Release tag target sha (== `HEAD` at tagging): `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`
- Code commit (parent, FD8/ACPI/boot.img snapshot): `483dc51bccd6bad254c25f024a79c6362d2d6b3a`
- Remote assets verified (`gh release view` digest+size == local): both match;
  `SHA256SUMS.txt` remote digest `sha256:7a0d1da8b655e19fdbf0751cfadb98c8e82498c337c9069d219ded6c461498d3`, size 347.
- Harness: normal `RESULT PASS` exit 0; `--seed` `RESULT FAIL` exit 1
  (expected; corrupt expected sha256 for `Mu-a71-boot.img` detected).
  Full output: `logs/phase-ghrel-harness.log` (local, gitignored bulk log).
- `gh release view` reports `targetCommitish: main` (branch name); peeled
  local tag `v0.1.0-alpha^{commit}` == `HEAD` == sha above (harness asserts).
