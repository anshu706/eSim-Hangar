# Hyperframes Composition Brief: eSim-Hangar (`esim-tool-manager`)

## Objective
Create a 20-second polished launch showcase video for `eSim-Hangar` (`esim-tool-manager`) highlighting its UI/UX terminal workflows, security hardening, and engineering verification.

## Output
- Composition directory: `brag-output/composition/`
- Rendered video: `brag-output/brag.mp4`
- Format: `landscape` — `1920x1080` (30 fps)
- Duration: `20` seconds

## Source Material
- Project root: `d:\PROJECTS\eSim-Hangar`
- Primary files read: `README.md`, `tools.yaml`, `esim_tool_manager/cli.py`, `esim_tool_manager/downloader.py`, `esim_tool_manager/configurator.py`, `esim_tool_manager/doctor.py`, `docs/design.md`
- Product name: `eSim-Hangar` (`esim-tool-manager v0.1.0`)
- Tagline / strongest claim: `Offline-resilient. Verified. Non-admin.`
- Key UI or visual moments to recreate:
  - `esim-tool-manager check` terminal detection (`EXIT CODE: 2`)
  - `esim-tool-manager list` Rich table (`Git`, `KiCad`, `Ngspice`, `Python`) + SHA-256 verified download bar
  - `esim-tool-manager configure` unified diff (`+ [eSim]`, `+ [Tools]`, `+ ngspice_path`) with simulated Apply click
  - `doctor` + `108/108` passing tests / `81%` coverage / `0` CVEs engineering proof
- Copy that must appear verbatim:
  - `esim-tool-manager`
  - `Ngspice · KiCad · Python · Git`
  - `SHA-256 VERIFIED`
  - `108` tests passed · `81%` coverage · `0` CVEs
  - `github.com/anshu706/eSim-Hangar`

## Creative Direction
- Tone preset: `polished`
- Creative direction: Crisp engineering showcase with layered dark-slate EDA aesthetics, animated terminal UI, tactile interactions, and beat-locked choreography.
- Interpretation: Confident pacing (`4` scenes across `20s`), readable video-scale typography, varied eases (`power4.out`, `expo.out`, `power3.out`, `circ.out`), and restrained UI SFX.
- Angle: Replacing fragile student Windows EDA setup with an offline-resilient, SHA-256–verified, non-admin CLI built for FOSSEE eSim.
- Hook: Live terminal `esim-tool-manager check` catching `MISSING` tools (`EXIT CODE: 2`) beside `"EDA SETUPS BREAK."`
- Outro / punchline: `eSim-Hangar` — `Offline-resilient. Verified. Non-admin.` (`github.com/anshu706/eSim-Hangar`).
- Avoid:
  - Generic SaaS language
  - Equalizer/waveform bars or strobing
  - Pure `#000`/`#fff` or sub-20px body text

## Visual Identity
- Background: `#0B1220` (elevated card `#121C30`, hairline borders `#2A3B5C` 2px)
- Text: `#EDF2F9` primary, `#9FB0CC` secondary
- Accent: `#FFB703` (EDA amber), `#2EC4B6` (OK/PASS teal), `#FF6B6B` (MISSING alert coral)
- Display font: `"Archivo Black", sans-serif` (weight `400`)
- Body / UI font: `"Montserrat", sans-serif` (weights `400`, `700`)
- Terminal / Data font: `"JetBrains Mono", monospace` (weights `400`, `700`, `tabular-nums`)

## Storyboard
Use `brag-output/brag-plan.md` as the creative contract:
1. **Scene 1 — Hook & Diagnosis (`0.0s–4.4s`)**: `"EDA SETUPS BREAK. AUTOMATE THE STACK."` + terminal typing `esim-tool-manager check` with `MISSING` & `EXIT CODE: 2` reveal.
2. **Scene 2 — Stack & Verified Download (`4.4s–9.3s`)**: `esim-tool-manager list` 4-tool status table + `ngspice-43_64.7z` progress fill + `SHA-256 VERIFIED ✓`.
3. **Scene 3 — Non-Admin Diff & Apply (`9.3s–14.7s`)**: `HKCU\Environment` capability chips + unified `esim_config.ini` diff + animated cursor clicking `"Apply Changes [y]"` at `13.11s`.
4. **Scene 4 — Diagnostics & Finale (`14.7s–20.0s`)**: Animated compliance bars (`108` tests, `81%` coverage, `11` security tests, `0` CVEs) + **`eSim-Hangar`** lockup with radial bloom at `18.56s`.

## Audio
- Audio role: steady clean technical music bed (`0.30` volume, fade-out over final `1.5s`) + crisp motion-matched UI SFX (`0.55–0.75` volume).
- Music: `assets/music/happy-beats-business-moves-vol-12-by-ende-dot-app.mp3`
- Music cue guidance: `assets/music/cues/happy-beats-business-moves-vol-12-by-ende-dot-app.music-cues.json` (`109.96 BPM`; strong cues at `9.29s`, `13.11s`, `17.47s`, `18.56s`; beat grid `5.34s–7.09s`, `15.29s–17.47s`).
- Audio-reactive treatment: subtle; pre-extracted `assets/audio-data.js` RMS/bass modulates radial circuit glow opacity and elevated panel scale (`<= 1.5%`) — no waveforms or equalizers.
- SFX selection (low/medium HF risk only):
  - `assets/sfx/interface/drop_001.ogg` (`2.70s` alert land, `5.34s` row start)
  - `assets/sfx/impact/impactSoft_medium_001.ogg` (`4.39s` transition, `9.29s` transition)
  - `assets/sfx/interface/click_003.ogg` (`8.19s` SHA-256 verified)
  - `assets/sfx/ui/mouseclick1.ogg` (`13.11s` Apply button click)
  - `assets/sfx/impact/impactBell_heavy_000.ogg` (`18.56s` final brand payoff)
