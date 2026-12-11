# WEBDAVINCI audit — davinci (Redmi K20, SD730) Mu fork deep-fetch

Lane WEBDAVINCI. Caps respected: webfetch pages/raw text only (5 fetches,
cap ≤5); no emulation/QEMU, no builds, no git clone/ops, no binary
downloads. Scratch only `tmp/phase-webdavinci/` (harness seed, removed and
verified absent at lane end). Harness `scripts/test-webdavinci.py`;
logs `logs/phase-webdavinci-*.log`.

Source of repo URL: `WEB730-AUDIT.md` Q2 hit (line 54):
"https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150" —
"GitHub - hiratazx-playground/mu-silicium-davinci-sm7150: Forked from
Project Mu-Silicium for Xiaomi Mi 9T/Redmi K20 · GitHub". WEB730 fetched
only its README and found no Heap/GCD/memmap text there. This lane
deep-fetches the same repo for memmap/heap evidence.

Local baseline (bounded): `WEBALOHA-AUDIT.md:166-198` A71 tokens —
pristine `DXE Heap 0x97700000+0x04500000`, pristine count 71 at R08 input,
FD10 count 89, FD10 tail `DXE Heap Upper 0x9A917000+0x012E9000` with no
descriptor named `DXE Heap` remaining. `acpi/HANGSYNTH5-AUDIT.md` §2
residuals carried unchanged: unmodelled photo text > EL3 CNTVCR freeze >
live corruption > joint memmap interaction (RANK 4).

## 1. Fetch log (5/5, cap reached)

| # | URL | Result |
|---|---|---|
| 1 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150 | Repo main page + rendered README (branch `sm7150-davinci`) |
| 2 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms | Listing: `Xiaomi` vendor dir present |
| 3 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms/Xiaomi | Listing: `davinciPkg` present (alongside `suryaPkg` etc.) |
| 4 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms/Xiaomi/davinciPkg | Listing: `Include`, `Library`, `DeviceBuild.py`, `davinci.dec`, `davinci.dsc`, `davinci.fdf` |
| 5 | https://raw.githubusercontent.com/hiratazx-playground/mu-silicium-davinci-sm7150/sm7150-davinci/Platforms/Xiaomi/davinciPkg/Library/MemoryMapLib/MemoryMapLib.c | 404 (guessed memmap path; not present at that path) |

`Status.md` exists in repo listing (fetch 1) but was **not** fetched:
fetch budget consumed by tree hunts + fetch-5 guess. Windows per-device
status therefore scoped to fetched README only (below).

## 2. Repo identity + README (verbatim quotes, fetch 1)

- About line: "Forked from Project Mu-Silicium for Xiaomi Mi 9T/Redmi K20"
- Default branch token: `sm7150-davinci`; "4,373 Commits"
- README heading: "# Project Silicium UEFI for ARM-Based Devices"
- Description: "This Project focuses on Making ARM-Based Devices Boot
  Operating Systems like Windows or Linux using Custom UEFI Firmware."
- FAQ pointer: "To Check if your Device is Supported, Take a Look at the
  Status Page Referenced in the Section Above."
- Resources link present: "- [Status](/hiratazx-playground/mu-silicium-davinci-sm7150/blob/sm7150-davinci/Status.md)"
- UEFI base (Credits): "[Microsoft](https://github.com/microsoft/) for
  their [Project Mu](https://microsoft.github.io/mu/) which Powers this
  Project."; "[WOA-Project](https://github.com/WOA-Project/) for their
  [mu_andromeda_platforms](https://github.com/WOA-Project/mu_andromeda_platforms/)
  which is used as Base for this Project."; "[Project Aloha](https://github.com/Project-Aloha/)
  for their [mu_aloha_platforms](https://github.com/Project-Aloha/mu_aloha_platforms/)
  which is used as Reference for some SoCs."
- Device/SoC tokens in fetched README: `Xiaomi Mi 9T/Redmi K20` (davinci)
  in About only; no `SM7150`, no `Snapdragon 730`, no SoC suffix
  (AA/AB/AC) in fetched README text. Repo/branch name carries `sm7150`.
- Windows-✅ claim per device: **absent** in fetched README. Only the
  generic sentence above ("Boot Operating Systems like Windows or
  Linux"). No ✅/❌ davinci row fetched; `Status.md` not fetched (cap).

## 3. Memmap hunt (fetches 2–5, scoped)

- Fetch 2 listing token: `[Xiaomi](/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms/Xiaomi)`
- Fetch 3 listing token: `[davinciPkg](/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms/Xiaomi/davinciPkg)`
- Fetch 4 listing tokens (davinciPkg contents): `Library`, `davinci.dec`,
  `davinci.dsc`, `davinci.fdf`, `DeviceBuild.py`, `Include`. No
  memmap-named file visible at this level; `Library/` contents not
  fetched (cap).
- Fetch 5: guessed raw path
  `Platforms/Xiaomi/davinciPkg/Library/MemoryMapLib/MemoryMapLib.c`
  returned 404 — no descriptor lines obtained.
- Absence scoped to fetched pages/files only: no "DXE Heap", no "GCD",
  no memmap/memory-map descriptor text in any fetched page (fetches
  1–4 listings/rendered README; fetch 5 = 404, no content). This does
  **not** establish absence elsewhere in the repo (e.g. under
  `Library/` or a Silicon package) — those paths were not fetched.

## 4. Comparison table (davinci vs A71 FD10/pristine)

| Token | davinci (fetched pages only) | A71 pristine | A71 FD10-tail | Match/differ/absent |
|---|---|---|---|---|
| Descriptor name `DXE Heap` | absent (fetches 1–5 scoped) | present `0x97700000+0x04500000` | absent by that exact name; tail `DXE Heap Upper` | absent davinci |
| Heap base | absent | `0x97700000` | `0x9A917000` | absent davinci |
| Heap size | absent | `0x04500000` | `0x012E9000` (tail) | absent davinci |
| Heap ResourceType | absent | not stated in bounded pristine token | R08 split upper was `Conv` | absent davinci |
| `DXE Heap Upper` | absent (scoped) | absent at pristine source | present (`0x9A917000+0x012E9000`) | absent davinci |
| Active descriptor count | not stated in fetched pages | 71 at R08 input | 89 FD10 | absent davinci |
| `davinci.dec` / `davinci.dsc` paths | present in fetch-4 listing | n/a (A71 pkg differs) | n/a | present davinciPkg only; contents not fetched |
| Windows per-device ✅ | absent in fetched README (generic claim only; `Status.md` unfetched) | no A71 Windows claim (local baseline) | — | absent davinci scoped |

## 5. Verdict

**NO-NEW-LEAD** — token `WEBDAVINCI-VERDICT-NO-NEW-LEAD`.

Reason (1 line): davinci repo located and `davinciPkg`/`davinci.dec`/
`davinci.dsc` paths confirmed, but no per-device Windows-✅ claim and no
memmap/heap descriptor lines were obtained within the 5-fetch cap
(fetch 5 guessed `MemoryMapLib.c` path 404; `Library/` and `Status.md`
unfetched) — nothing transferable to the A71 FD10 heap/GCD hang.

## 6. Harness

`scripts/test-webdavinci.py` (stdlib): asserts audit contains repo URL
`https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150`,
verdict token `WEBDAVINCI-VERDICT-NO-NEW-LEAD`, `davinciPkg`,
`davinci.dec`, `davinci.fdf`, `sm7150-davinci`,
`Xiaomi Mi 9T/Redmi K20`, `tmp/phase-webdavinci/`, and flipped-token
description `WEBDAVINCI-VERDICT-NO-NEW-LEAK`. Seed: copy of this audit
under `tmp/phase-webdavinci/seed/` with first verdict token flipped to
`WEBDAVINCI-VERDICT-NO-NEW-LEAK` must FAIL the verdict-token count
(normal run asserts this discriminator; `--seed-only` exits 1,
expected). Scratch self-removed; verified absent post-cleanup.
Logs: `logs/phase-webdavinci-harness.log`,
`logs/phase-webdavinci-seed.log`,
`logs/phase-webdavinci-harness-postcleanup.log`,
`logs/phase-webdavinci-seed-postcleanup.log`.
