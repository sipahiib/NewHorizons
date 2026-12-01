# Independent Pre-Render Review — 2026-12-01

Reviewer: Independent pre-render reviewer (non-author). Scope: Main (M1 + M3), Reel R1-A, Reel R2-A (updated after R2 correction round 1).

## Checklist verification

- **Approval (`APPROVAL.md`):** Confirmed user approval (`m1+m3`, `r1a+r2a`, `confirm`, 1 Dec 2026) covering Main M1 + M3, R1-A, R2-A, and all four Hook 1 texts (verbatim in `NARRATION_PLAN.md` and audio `.txt` scripts).
- **Editorial accuracy & limits:** Claims, dates, figures, and limits match `RESEARCH_PACKET.md`, `APPROVAL.md`, and pinned sources (`articles_and_extra_media.json`, `final_probe.json`): M1 (29 Nov launch, 1 Dec 2:54 a.m. EST capture, Unity berthing, ~11,000 lb, May 2027, research-only); M3 (1 Dec release, 26 Aug–20 Nov trial, 1M simulated paths, 50% workload cut, IOWN-GF PoC, 2027 start & human-priority limits); R1-A (30 Nov Anthropic 4 papers + Lean 4, ML-KEM/ML-DSA, 21-member CIRG no practical threat, >2¹⁰⁰⁰ ops, no classical speedup); R2-A (17 Nov notice, 1 Dec cutoff, Dec 1999 launch, MOPITT/ASTER/CERES shutdowns, Jan 2027 power-off, VIIRS/Sentinel-3 cross-calibration, free Earthdata archive).
- **Asset integrity, hashes & uniqueness:** Independently verified via Python and `ffprobe`:
  - All 34 visuals (20 Main, 7 R1, 7 R2), 5 audio files, and 10 overlay PNGs exist and match recorded SHA-256 digests 100%.
  - Every visual appears in `MEDIA_AUDIT.md` and `CREDITS.md` with provenance, licence, resolution, and role.
  - **0 collisions** against 372 prior-cycle hashes (`prior_media_hashes.json`), independent prior scan, and cross-deliverable checks.
  - Every motion clip's `seek + duration` fits true video-stream PTS (`ffprobe` packets); tightest margins: `r2-v01` (4.800/4.984 s), `m3-v06` (10.200/10.424 s), `m3-v04` (13.500/14.014 s).
- **Timing & voice (`PRODUCTION_SPEC.md`):** Edge TTS `en-GB-RyanNeural` at `-2%`, no stretching, no covers/thumbnails.
  - **Main:** 257.0 s (≤ 310 s); exact 16.0 s opening inside 131.0 s M1 (5 stills + 7 M1 clips + 1 teaser); 116.0 s M3 (4 stills + 6 clips), recorded in `main_manifest.json`; exact 10.0 s closing with exact closing sentence. Speech fits cleanly (`lead` 0.07–127.26 s; `second` 0.64–113.25 s; `closing` 2.03–6.64 s).
  - **Reels R1-A & R2-A:** 45.0 s each (45–50 s), exact 7 segments (R1: 5 stills + 2 clips; R2: 6 stills + 1 clip). Speech spans: R1 0.54–41.13 s (3.87 s tail ≤ 4.0 s); R2 0.43–41.63 s (3.37 s tail ≤ 4.0 s).
- **Overlays:** Verified pixel alpha and layout: Main titles 62.0% opacity (alpha 158/255), 5.5 s, no M1/M2 or lower card; subscribe at 00:30–00:35.5 (5.5 s); closing glass panel + animated bell, no handle. Reel titles 63.9% (~64%) opacity, 5.5 s, no series label; unboxed CTA final 3.0 s; non-overlapping.

## Blocking findings (resolved)

- **R2 (`R2-05-wildfires` → `R2-05-caldor`) — RESOLVED (round 1):** Excluded `r2-v02-nasa-wildfires.mp4` (DSCOVR/EPIC embedded caption banner at 22.5–23.8 s) and replaced segment 5 with `assets/motion/2026-12-01/r2/r2-s06-modis-caldor.jpg` (`1609×1218`, Public domain NASA MODIS, SHA-256 `c7b44345b1c1...`). Visually verified clean and caption-free; `r2_manifest.json` (7 segments, 6 stills + 1 clip, 45.0 s), `MEDIA_AUDIT.md`, and `CREDITS.md` verified consistent with 0 collisions. No blocking findings remain.

## Non-blocking notes

- **Main:** Opening hook crosses 5.0 s by 0.62 s and teaser begins at 11.66 s to keep verbatim Hook 1 without stretching (fits exact 16.0 s opening cleanly). `M1-07-lab2` (`m1-v09`) has small NASA archive corner tags (`MICRO-14`, `PLANT HABITAT-02`) and `M1-10-ledbio` includes brief muted mic/group shots (archive status disclosed); narration over-discloses "orbital rendezvous" (M1) and "server racks" (M3). Check closing Like highlight alignment in QA.
- **R1-A:** Narration mentions *"archive NIST and quantum-lab visuals"* while `R1-03-zurich` (`r1-v02`) is IBM Research Zurich (NIST PQC co-developer) tagged `direct`; update role to `contextual` if revising docs.

MAIN_RENDER_GATE: PASS
R1_RENDER_GATE: PASS
R2_RENDER_GATE: PASS
