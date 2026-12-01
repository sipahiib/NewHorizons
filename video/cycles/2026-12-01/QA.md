# Independent Output QA — 2026-12-01

Reviewer: Independent Output QA Reviewer (non-renderer). Scope: rendered Main (`M1+M3`, verified after correction round 1), Reel `R1-A`, and Reel `R2-A`.

## Decode, Stream & Audio Checks

Full-file decode (`ffmpeg -v error -i <mp4> -f null -`) passed with **0 errors** on all three MP4s.

- **Main** (`build/video/2026-12-01/newhorizons.mp4`): `h264` High `1920×1080` `60 fps` `yuv420p` `bt709`; `aac` LC `48000 Hz` mono; `257.000 s` (≤310 s; 16 s open + 115 s M1 + 116 s M3 + 10 s close), `15420` frames. Loudness `-16.2 LUFS`, LRA `3.0 LU`, peak `-1.4 dBFS`. Normal ~1 s pauses; story cuts 127.3–131.6 s & 244.3–249.0 s; speech ends `253.68 s` (**3.32 s** tail).
- **R1-A** (`build/reels/2026-12-01/future-of-ai-claude-quantum-lattices.mp4`): `h264` High `1080×1920` `60 fps` `yuv420p` `bt709` (`bt470m` transfer tag); `aac` LC `48000 Hz` mono; `45.000 s` (45–50 s), `2700` frames. Loudness `-16.3 LUFS`, LRA `2.7 LU`, peak `-1.4 dBFS`. 0.54 s lead, 3 ~1 s pauses, no dropouts; speech ends `41.14 s` (**3.86 s** tail ≤4.0 s).
- **R2-A** (`build/reels/2026-12-01/planet-earth-nasa-terra-ends.mp4`): `h264` High `1080×1920` `60 fps` `yuv420p` `bt709`; `aac` LC `48000 Hz` mono; `45.000 s` (45–50 s), `2700` frames. Loudness `-16.2 LUFS`, LRA `3.2 LU`, peak `-1.4 dBFS`. 0.43 s lead, 4 ~1 s pauses, no dropouts; speech ends `41.64 s` (**3.36 s** tail ≤4.0 s).

## Sampled-Frame Visual Inspection

- **Main (`2.0, 6.0, 13.5, 20.0, 32.0, 37.0, 133.0, 138.0, 200.0, 202.0, 248.5, 250.5, 252.5, 254.5 s`):** Pass after correction round 1. M1/M3 titles on/off cleanly (no M1/M2 prefix, no lower card), launch motion (`5.5→6.5 s`), M3 teaser, Cygnus capture, subscribe card (`32.0 s` on / `37.0 s` off), animated bell (`252.0–254.5 s`), no channel name/handle.
  - **Resolved — `M3-07-ntt` (`200.0–211.0 s`):** Re-rendered from clean PNG `m3-s01-ntt-yoyogi-clean.png`; bottom green corruption bar fully eliminated (`0/23040` green bottom pixels across `200.0–210.5 s`, visually verified clean at `200.0 s`).
  - **Resolved — Closing CTA alignment (`248.5 s` & `250.5 s`):** Teal Like highlight (`654..859, 428..511`) cleanly frames `"LIKE"` (`674..855, 444..494`); `"SUBSCRIBE"` (`845..1072, 657..686`) is centered inside its border (`688..1231, 628..715`, ≤1 px offset).
- **R1-A (`2.0, 6.0, 15.0, 27.0, 36.0, 43.5 s`):** Pass. Clean title on/off (no series label), blurred 9:16 backgrounds, zero artifacts, clean unboxed bottom CTA (`43.5 s`).
- **R2-A (`2.0, 6.0, 15.0, 27.0, 36.0, 43.5 s`):** Pass. Clean title on/off, `R2-05-caldor` (`27.0 s`) clean caption-free MODIS imagery, zero artifacts, clean unboxed bottom CTA (`43.5 s`).

## Hashes & Artifacts

- Main SHA-256: `7fc44a9fc31de865a806af3e51bc5050432d1efedb2c5c67c0c1884ab0fb4223`
- R1-A SHA-256: `5bbe5c8416c4ddde566924bce4f7b790da048a7c188743f1f1b84de02c614677`
- R2-A SHA-256: `00e1797caaa55186f1ef85d863bb1b77d7cb68aab81c1531037f33c47f1ce793`
- Contact sheets: `build/video/2026-12-01/qa/contact_sheet_main.png`, `build/video/2026-12-01/qa/contact_sheet_r1.png`, `build/video/2026-12-01/qa/contact_sheet_r2.png`

## Playback Disclaimer

Independent technical, loudness/silence, and sampled-frame QA does not claim full human audiovisual playback; full human viewing and listening acceptance by the user remains required before cleanup or delivery sign-off.

MAIN_OUTPUT_QA: PASS
R1_OUTPUT_QA: PASS
R2_OUTPUT_QA: PASS
