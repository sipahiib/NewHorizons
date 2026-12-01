# Editorial approval — 1 December 2026

Status: **approved by the user; local production of the main video (M1 + M3) and both Reels (R1-A + R2-A) authorised.**

On 1 Dec 2026 (13:55 +03:00), the user replied `m1+m3`, `r1a+r2a`, `confirm` to the proposal in [RESEARCH_PACKET.md](RESEARCH_PACKET.md).

## Approved package

### Main video (≤ 310 s total: flexible M1 incl. 16 s opening + flexible M3 + fixed 10 s closing)
- **Lead (M1):** Cygnus XL (*S.S. James “Jim” A. Lovell*, NG-25) reaches the ISS with cancer, brain-tissue and space-farm science (US; launched 29 Nov, captured 1 Dec 2026).
  - **Approved hook (Hook 1):** *"Eleven thousand pounds of cancer research, brain tissue and a space farm just docked above Earth."*
- **Second (M3):** Japan’s 1-million-path Open All-Photonic Network (Open APN) trial cuts disaster-recovery operational workload in half (Japan; NTT, 1FINITY/Fujitsu group, NEC; announced 1 Dec 2026; trial 26 Aug – 20 Nov 2026).
  - **Approved hook (Hook 1):** *"Keeping one million light-speed data paths alive after a disaster could soon take half the effort."*

### Independent Reels (45–50 s each, exactly 7 visual segments each)
- **R1 — Future of AI (R1-A):** Anthropic’s Claude finds a “galactic” quantum algorithm targeting structured lattice cryptography, assessed by CIRG as no practical threat today (US; 30 Nov 2026).
  - **Approved hook (Hook 1):** *"An AI just found a quantum attack on next-gen encryption—here’s why your data is still safe."*
- **R2 — The Planet Earth (R2-A):** NASA’s flagship Terra satellite ends 27 years of Earth observation (US / Global; timeline announced mid-Nov 2026, science collection ended 1 Dec 2026).
  - **Approved hook (Hook 1):** *"After 27 years watching Earth’s fires, storms and forests, NASA’s Terra just went silent."*

## Approved factual framing and limitations
- **M1:** Present payloads (*miBrains*, cancer/drug-delivery experiments, microgravity welding, **Ohalo III**) as newly arrived research hardware, not proven therapies or ready-to-fly Mars farms. Pin canonical `nasa.gov` URLs and verify exact payload names and timestamps before narrating them.
- **M3:** Present as a first-party vendor trial on **1 million simulated optical paths** (26 Aug – 20 Nov 2026), not independently audited in live public networks; commercial development starts in 2027, legacy coexistence is gradual, and severe multi-point disasters still require human route prioritization.
- **R1-A:** Emphasize CIRG’s independent assessment that deployed encryption and NIST standards (ML-KEM / FIPS 203, ML-DSA / FIPS 204) face **no practical threat** today (asymptotic “galactic” >2¹⁰⁰⁰ quantum ops on non-existent fault-tolerant hardware, zero classical speedup, peer review ongoing), and post-quantum upgrades should continue.
- **R2-A:** State both the mid-November 2026 NASA end-of-operations announcement and the **1 December 2026** science-collection cutoff. Note that MOPITT and parts of CERES/ASTER shut off earlier, remaining fuel lowers Terra’s orbit ahead of a January 2027 power-off, the 27-year Earthdata archive stays freely available, and transitioning morning MODIS workflows to afternoon VIIRS or ESA Sentinel-3 brings cross-calibration challenges.

## Approved visual approach
- Prefer direct official agency/institutional real footage and stills first (NASA PD for M1 and R2-A; primary repo/standard/statement captures for R1-A; official press/institutional material where cleared for M3).
- Contextual real footage and stills are allowed where direct footage is missing (especially M3 telecom/fiber-optic scenes and R1-A hardware/security scenes), clearly distinguished in narration and `CREDITS.md` and never presented as the reported event.
- No generated, procedural, or illustrative animation as main-programme story imagery (`../../PRODUCTION_SPEC.md`). No reused media from any previous NewHorizons video or Reel.
- Every asset’s provenance, licence/usage condition, resolution, SHA-256 hash and direct/contextual status must be audited in `MEDIA_AUDIT.md` before render.

## Scope of authorisation
This approval authorises pinning primary URLs, acquiring and auditing cycle-isolated media within the repository, drafting narration, synthesizing Microsoft Edge TTS (`en-GB-RyanNeural`, `-2%`), running independent pre-render review, rendering the main video and both Reels locally, and running independent output QA.

A material change to a topic, hook or factual framing requires new user approval. This approval does **not** authorise publication, external distribution, purchases, external permission requests, commits or GitHub pushes.

## Final audiovisual acceptance — 1 December 2026
On 1 Dec 2026 (15:33 +03:00), following independent output QA (`MAIN_OUTPUT_QA: PASS`, `R1_OUTPUT_QA: PASS`, `R2_OUTPUT_QA: PASS`), the user replied "accept", confirming final human audiovisual acceptance of:
- Main video: `build/video/newhorizons.mp4` / `build/video/2026-12-01/newhorizons.mp4` (`7fc44a9fc31de865a806af3e51bc5050432d1efedb2c5c67c0c1884ab0fb4223`)
- Reel R1-A: `build/reels/2026-12-01/future-of-ai-claude-quantum-lattices.mp4` (`5bbe5c8416c4ddde566924bce4f7b790da048a7c188743f1f1b84de02c614677`)
- Reel R2-A: `build/reels/2026-12-01/planet-earth-nasa-terra-ends.mp4` (`00e1797caaa55186f1ef85d863bb1b77d7cb68aab81c1531037f33c47f1ce793`)

Local delivery is complete. Publication, external distribution, commits and GitHub pushes remain unauthorised.
