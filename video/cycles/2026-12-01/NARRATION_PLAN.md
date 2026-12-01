# Narration plan — 1 December 2026

Voice: Microsoft Edge TTS `en-GB-RyanNeural`, rate `-2%` (per [PRODUCTION_SPEC.md](../../PRODUCTION_SPEC.md)).

## Measured durations (`audio_measurements.json`)

| Deliverable / Segment | Audio file | Raw duration | Speech span | Planned slot | Tail / Margin |
| --- | --- | ---: | --- | ---: | ---: |
| Main opening — hook (0:00–0:05.95) | `main-hook.mp3` → `main-hook-trim.wav` | 6.648 s (trim 5.70 s) | 0.07–5.62 s | 5.95 s | 0.25 s pause |
| Main opening — support (0:05.95–0:11.60) | `main-support.mp3` → `main-support-trim.wav` | 6.192 s (trim 5.22 s) | 0.06–5.14 s | 5.65 s | 0.43 s pause |
| Main opening — teaser (0:11.60–0:16.00) | `main-teaser.mp3` → `main-teaser-trim.wav` | 5.280 s (trim 4.32 s) | 0.06–4.24 s | 4.40 s | 0.08 s pad |
| Main M1 lead body (0:16.00–2:11.00) | `main-lead.mp3` | 112.152 s | 0.24–111.27 s | 115.00 s | 3.73 s |
| **Main M1 assembled total** | `main-lead-assembled.wav` | **131.000 s** | 0.07–127.27 s | **131.00 s** | — |
| Main M3 second story (2:11.00–4:07.00) | `main-second.mp3` (+0.4 s lead) | 113.736 s | 0.64–113.26 s | **116.00 s** | 2.74 s |
| Main closing CTA (4:07.00–4:17.00) | `main-closing.mp3` (+1.8 s lead) | 5.736 s | 1.96–6.67 s | **10.00 s** | 3.33 s |
| **Main total runtime** | `build/video/2026-12-01/newhorizons.mp4` | — | — | **257.00 s (4:17)** | ≤ 310 s ceiling |
| **Reel R1-A (Future of AI)** | `r1-ai.mp3` (+0.3 s lead) | 41.736 s | 0.54–41.14 s | **45.00 s** | **3.86 s** (≤ 4.0 s) |
| **Reel R2-A (The Planet Earth)** | `r2-earth.mp3` (+0.2 s lead) | 42.336 s | 0.43–41.64 s | **45.00 s** | **3.36 s** (≤ 4.0 s) |

*Opening note:* `main-hook` uses the exact user-approved Hook 1 text without speed stretching; its trimmed spoken span runs 0.07–5.62 s (crossing 5.0 s by 0.62 s as the supporting launch footage enters at 5.0 s), while `main-support` runs 5.95–11.17 s and `main-teaser` runs 11.60–15.92 s inside the exact 16.000 s opening window with zero clipped words.

---

## Final scripts

### Main opening (0:00–0:16)
- **Hook (0:00–0:05.95):** Eleven thousand pounds of cancer research, brain tissue and a space farm just docked above Earth.
- **Support (0:05.95–0:11.60):** Northrop Grumman's Cygnus XL cargo ship has been captured at the Space Station with Canadarm two.
- **Teaser (0:11.60–0:16.00):** Later: Japan tests an all-light network across one million paths.

### Main M1 body (0:16–2:11)
On the twenty-ninth of November, Northrop Grumman's larger Cygnus XL cargo ship, named the S S James Jim A. Lovell in honour of the late Apollo thirteen commander, lifted off atop a SpaceX Falcon nine rocket from Cape Canaveral on NASA's twenty-fifth commercial resupply mission. On the first of December, at two fifty-four a.m. Eastern time, NASA astronauts Jessica Watkins and Luke Delaney grappled the spacecraft with Canadarm two before flight controllers in Houston berthed it to the Earth-facing port of the Unity module.

The launch and robotic-capture photographs here show this week's mission directly, while the rocket liftoff, orbital rendezvous, berthing and laboratory clips are NASA archive footage from earlier Cygnus and Space Station operations.

Microgravity turns the station into a distinct biomedical testbed. Aboard this flight, the Encapsulate-one experiment investigates how cancer spreads, while D N A Nano B tests targeted nanomaterials designed to carry therapies for cancer and osteoarthritis. Cardinal Muscle two point zero uses engineered human muscle tissue to screen repurposed F D A-approved drugs against muscle loss, and a precision health test validates miniature fluid-handling hardware to keep tiny lab-grown human brain models called my-Brains alive longer in orbit.

Alongside A R E S radiation sensing, the cargo also carries Ohalo Three, an automated multi-crop growth chamber built at Kennedy Space Center to test water delivery and food production for future Moon and Mars journeys. Cygnus XL is scheduled to stay docked until May twenty twenty-seven before departing to burn up safely on re-entry.

Crucially, these are newly arrived orbital experiments—not proven medical treatments or flight-ready Mars farms. Turning microgravity studies into everyday therapies on Earth still takes years of further testing.

### Main M3 second story (2:11–4:07)
Keeping one million light-speed data paths alive after a disaster could soon take half the effort. On the first of December, Japanese telecom leader N T T, Fujitsu group company One Finity, and N E C announced the results of a nationwide-scale trial of optical controller technology for an Open All-Photonic Network, conducted from the twenty-sixth of August to the twentieth of November.

Conventional internet backbones convert signals repeatedly between light and electricity, and equipment from competing manufacturers often requires separate management tools. An Open All-Photonic Network aims to keep data travelling end to end as light across shared optical paths. In this trial, One Finity's optical controller used open interface specifications from N T T to manage multi-vendor optical hardware centrally, paired with N E C's automated provisioning and fault-recovery workflows, building on an IOWN Global Forum recognized proof of concept.

The Tokyo cityscapes, optical-fibre close-ups, patch panels and server racks shown here are contextual visuals rather than footage of the testbed itself. Across one million simulated optical paths representing nationwide connectivity across Japan, the automated recovery workflow cut disaster-recovery operational workload by fifty percent compared with conventional manual operations.

For everyday users, faster backbone recovery after earthquakes or severe storms could help keep hospitals, payments and emergency communications online. Still, key limits remain: this was a first-party vendor trial on simulated paths, not yet independently audited in live public networks. Commercial system development begins in twenty twenty-seven, coexistence with legacy gear will be gradual, and severe multi-point disasters still rely on human operators to set restoration priorities.

### Main closing (4:07–4:17)
That was our latest news. Stay with science, and stay tuned.

### Reel R1-A — Future of AI (45.0 s)
An AI just found a quantum attack on next-gen encryption—here's why your data is still safe. On the thirtieth of November, Anthropic published four papers and Lean four proofs from an internal Claude model, outlining a quasi-polynomial quantum attack on structured lattices behind NIST's M L Kem and M L D S A standards. Shown with archive NIST and quantum-lab visuals, twenty-one independent cryptographers in the Cryptography Incident Review Group confirmed no practical threat today: it demands over two to the thousand operations on non-existent quantum hardware, with no classical speedup. Peer review continues, your data stays safe, and post-quantum upgrades should go on.

### Reel R2-A — The Planet Earth (45.0 s)
After twenty-seven years watching Earth's fires, storms and forests, NASA's Terra just went silent. Following NASA's seventeenth of November notice, Terra ended science data collection on the first of December. Launched in December nineteen ninety-nine for six years, it lasted four times longer until aging power and orbital drift forced retirement, after earlier shutdowns of M O P I T T and parts of ASTER and CERES. Remaining fuel will lower its orbit before January twenty twenty-seven power-off. Morning fire trackers must shift to afternoon NOAA twenty VIIRS or Sentinel three, bringing cross-calibration challenges—while Terra's Earthdata archive stays free.
