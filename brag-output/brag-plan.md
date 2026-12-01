# Brag Plan: eSim-Hangar (`esim-tool-manager`)

## What is this app?
`esim-tool-manager` is a non-admin, offline-resilient Windows CLI that automates installing, checking, updating, rolling back, and configuring external EDA tools (Ngspice, KiCad, Python, Git) for FOSSEE eSim.

## The angle
Every hardware/EDA student on Windows hits broken `PATH` variables, version mismatches, and dropped downloads before simulating a single circuit. `esim-tool-manager` turns that fragile setup into a verified, one-command, reversible workflow—zero `shell=True`, zero admin rights, SHA-256 verified, and tested by 108 automated checks.

## Hook (first 2-3 seconds)
A live terminal types `esim-tool-manager check` on an unconfigured machine and catches `Ngspice: MISSING`, `KiCad: MISSING`, and `EXIT CODE: 2` against a bold headline: **"EDA SETUPS BREAK. AUTOMATE THE STACK."**

## Key moments (the middle)
- **Live Status & Verified Direct Download (Scene 2):** The real `esim-tool-manager list` table (`Git 2.52.0`, `KiCad 10.0.8`, `Ngspice 43.0`, `Python 3.14.2`) paired with a resilient download card showing `ngspice-43_64.7z` streaming with HTTP `Range` resume, offline cache, and `SHA-256 VERIFIED ✓`.
- **Non-Admin HKCU PATH + Unified Diff & Revert (Scene 3):** Real unified diff of `esim_config.ini` (`+ [eSim]`, `+ [Tools]`, `+ ngspice_path`) alongside an interactive cursor clicking **Apply Changes** to update `HKCU\Environment` with one-command `--revert` safety.
- **Engineering Proof & Brand Lockup (Scene 4):** `doctor` health sweep and animated compliance metrics (`108/108` tests passing, `81%` core coverage, `11` security abuse cases, `0` CVEs via `pip-audit`) beside the **`eSim-Hangar`** lockup.

## Outro / punchline
`eSim-Hangar` — *Offline-resilient. Verified. Non-admin.* (`github.com/anshu706/eSim-Hangar · v0.1.0`)

## User flow worth showing
`esim-tool-manager check` (detects missing tools, Exit 2) → `install ngspice` (SHA-256 verified download + cache) → `configure` (HKCU `PATH` + `esim_config.ini` unified diff apply) → `doctor` (all checks green).

## Tone
- Preset: `polished`
- Creative direction: crisp engineering launch film with tactile terminal UI and kinetic precision
- Interpretation: Dark deep-circuit slate palette, high-contrast display headlines paired with `JetBrains Mono` telemetry, purposeful push/blur transitions locked to strong music cues, and restrained low-risk UI SFX.

## Format: landscape — 1920x1080
## Duration: 20s

## Visual identity (from the project)
- Background: `#0B1220` (deep slate navy; elevated panel `#121C30`, border `#2A3B5C`)
- Accent: `#FFB703` (EDA copper-amber) + `#2EC4B6` (OK/PASS status teal) + `#FF6B6B` (MISSING alert coral)
- Text: `#EDF2F9` (primary) / `#9FB0CC` (secondary)
- Display font: `Archivo Black`
- Body / UI font: `Montserrat`
- Terminal / Data font: `JetBrains Mono`
- Strongest visual element: Rich terminal tool status table (`list` / `check`), unified `esim_config.ini` diff card, and `doctor` compliance matrix.

## Share copy (draft)
Built `esim-tool-manager` (eSim-Hangar) for FOSSEE eSim on Windows: offline-resilient installs, SHA-256 verification, HKCU PATH diffs with one-command revert, and 108 passing tests on Windows CI.

## Audio direction
- Role: steady, clean rhythmic bed with restrained motion-matched UI and impact accents
- Music: `happy-beats-business-moves-vol-12-by-ende-dot-app.mp3`
- Music treatment: start at `0s`, `0.30` volume, smooth fade-out over the last `1.5s`
- Music cue guidance: bundled preset `happy-beats-business-moves-vol-12-by-ende-dot-app.music-cues.json` read (`109.96 BPM`). Target strongCues: `8.74s` / `9.29s` (Scene 3 transition), `13.11s` (Configure Apply click), `17.47s` / `18.56s` (Metrics & Finale lockup). Beat-grid windows: `6.00s–7.64s` for tool status rows, `15.29s–17.47s` for metric fills.
- Audio-reactive treatment: subtle; use pre-extracted audio RMS/bass to modulate radial background glow and terminal card presence (no waveform bars or strobing).
- SFX posture: sparse/moderate, low-to-medium HF risk only (`interface/click_003.ogg`, `interface/drop_001.ogg`, `ui/mouseclick1.ogg`, `impact/impactSoft_medium_001.ogg`, `impact/impactBell_heavy_000.ogg`).
- Restraint rule: never stack bright clicks rapidly on every character; let music and copy lead.

## Storyboard

### Scene 1 — Hook & Broken Setup Diagnosis — 4.4s (0.0s–4.4s)
Split frame: Left shows bold headline `"EDA SETUPS BREAK."` + `"Automate Ngspice, KiCad, Python & Git on Windows."` Right shows a terminal typing `esim-tool-manager check` and snapping in `Ngspice: MISSING`, `KiCad: MISSING`, and `EXIT CODE: 2`.
Sequential/interaction: yes — command types out in discrete states (`0.3s–1.8s`), missing alerts pop at `2.19s` and `2.73s`.
Audio intent: focused curiosity turning into crisp diagnostic alert.
Audio-coupled idea: soft drop SFX on `EXIT CODE: 2` arrival (`2.73s`).
Music: steady clean pulse (`vol-12`).
Transition mood: clean push slide → Scene 2 at `4.39s`.

### Scene 2 — Managed Stack & Verified Offline Download — 4.9s (4.4s–9.3s)
Left card shows `esim-tool-manager list` live status table (`Git`, `KiCad`, `Ngspice`, `Python`) with colored status pills; Right card shows `ngspice-43_64.7z` downloading via HTTPS with `scaleX` progress bar `0 → 100%`, `HTTP Range Resume`, and `SHA-256 VERIFIED ✓`.
Sequential/interaction: yes — 4 tool rows arrive sequentially (`5.34s`, `6.00s`, `6.56s`, `7.09s`), progress bar completes at `8.19s` with verified badge lock.
Audio intent: steady forward momentum, reassuring verification click.
Audio-coupled idea: subtle UI drop at first row + verified lock near `8.19s`.
Transition mood: clean blur crossfade → Scene 3 at `9.29s` (strong cue).

### Scene 3 — Non-Admin HKCU PATH + Unified Diff — 5.4s (9.3s–14.7s)
Left column highlights `"NON-ADMIN CONFIG + REVERT"` with 3 capability badges (`HKCU\Environment Only`, `Unified Diff Preview`, `1-Click --revert`). Right column displays real `esim_config.ini` unified diff (`+ [eSim]`, `+ [Tools]`, `+ ngspice_path`), and an animated cursor moves to `"Apply Changes [y]"` and clicks at `13.11s` (strong cue), turning status to `APPLIED · SNAPSHOT SAVED`.
Sequential/interaction: yes — diff lines sweep in, cursor glides and triggers `cursor-click-ripple` + button spring at `13.11s`.
Audio intent: mechanical precision, crisp tactile click.
Audio-coupled idea: `ui/mouseclick1.ogg` at `13.11s` on Apply button press.
Transition mood: push slide → Scene 4 at `14.73s`.

### Scene 4 — Diagnostics, Proof Metrics & Brand Finale — 5.3s (14.7s–20.0s)
Left panel shows `doctor` & Engineering Proof bars (`108 / 108` Tests, `81%` Coverage, `11` Security Abuse Cases, `0` CVEs `pip-audit`). Right panel locks in **`eSim-Hangar`** / `esim-tool-manager v0.1.0`, tagline `"Offline-resilient. Verified. Non-admin."`, and `github.com/anshu706/eSim-Hangar` backed by a warm radial glow bloom.
Sequential/interaction: yes — metric bars fill and count up (`15.29s–17.47s`), hero badge settles at `18.56s` (strong cue) and holds to `20.0s`.
Audio intent: confident payoff and clean finish.
Audio-coupled idea: `impact/impactBell_heavy_000.ogg` at `18.56s` strong cue on brand payoff; music fades smoothly over last `1.5s`.
Transition mood: hold & soft settle to finish (`20.0s`).

**Music mood for this video:** `polished` (`happy-beats-business-moves-vol-12-by-ende-dot-app.mp3`)
**Audio summary:** Clean upbeat technical pulse throughout, reinforced by restrained UI clicks/drops on diagnostic and diff beats and a resonant bell on the final `eSim-Hangar` payoff.
