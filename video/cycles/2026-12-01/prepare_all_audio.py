#!/usr/bin/env python3
"""Synthesize approved 2026-12-01 narration (Main M1+M3, Reel R1-A, Reel R2-A) with Edge TTS and measure durations."""
import json, os, subprocess
from pathlib import Path

C = Path(__file__).resolve().parent
R = C.parents[2]
OUT = R / 'build/video/2026-12-01/audio'
OUT.mkdir(parents=True, exist_ok=True)

PARTS = {
    'main-hook': (
        "Eleven thousand pounds of cancer research, brain tissue and a space farm just docked above Earth."
    ),
    'main-support': (
        "Northrop Grumman's Cygnus XL cargo spacecraft has been captured at the International Space Station with Canadarm two."
    ),
    'main-teaser': (
        "And later, Japan tests an all-light network across one million paths."
    ),
    'main-lead': (
        "On the twenty-ninth of November, Northrop Grumman's larger Cygnus XL cargo ship, named the S S James Jim A. Lovell "
        "in honour of the late Apollo thirteen commander, lifted off atop a SpaceX Falcon nine rocket from Cape Canaveral "
        "on NASA's twenty-fifth commercial resupply mission. On the first of December, at two fifty-four a.m. Eastern time, "
        "NASA astronauts Jessica Watkins and Luke Delaney grappled the spacecraft with Canadarm two before flight controllers "
        "in Houston berthed it to the Earth-facing port of the Unity module.\n\n"
        "The launch and robotic-capture photographs here show this week's mission directly, while the rocket liftoff, orbital "
        "rendezvous, berthing and laboratory clips are NASA archive footage from earlier Cygnus and Space Station operations.\n\n"
        "Microgravity turns the station into a distinct biomedical testbed. Aboard this flight, the Encapsulate-one experiment "
        "investigates how cancer spreads, while D N A Nano B tests targeted nanomaterials designed to carry therapies for cancer "
        "and osteoarthritis. Cardinal Muscle two point zero uses engineered human muscle tissue to screen repurposed "
        "F D A-approved drugs against muscle loss, and a precision health test validates miniature fluid-handling hardware to "
        "keep tiny lab-grown human brain models called my-Brains alive longer in orbit.\n\n"
        "Alongside A R E S radiation sensing, the cargo also carries Ohalo Three, an automated multi-crop growth chamber built "
        "at Kennedy Space Center to test water delivery and food production for future Moon and Mars journeys. Cygnus XL is "
        "scheduled to stay docked until May twenty twenty-seven before departing to burn up safely on re-entry.\n\n"
        "Crucially, these are newly arrived orbital experiments—not proven medical treatments or flight-ready Mars farms. "
        "Turning microgravity studies into everyday therapies on Earth still takes years of further testing."
    ),
    'main-second': (
        "Keeping one million light-speed data paths alive after a disaster could soon take half the effort. On the first of "
        "December, Japanese telecom leader N T T, Fujitsu group company One Finity, and N E C announced the results of a "
        "nationwide-scale trial of optical controller technology for an Open All-Photonic Network, conducted from the "
        "twenty-sixth of August to the twentieth of November.\n\n"
        "Conventional internet backbones convert signals repeatedly between light and electricity, and equipment from competing "
        "manufacturers often requires separate management tools. An Open All-Photonic Network aims to keep data travelling end to "
        "end as light across shared optical paths. In this trial, One Finity's optical controller used open interface "
        "specifications from N T T to manage multi-vendor optical hardware centrally, paired with N E C's automated "
        "provisioning and fault-recovery workflows, building on an IOWN Global Forum recognized proof of concept.\n\n"
        "The Tokyo cityscapes, optical-fibre close-ups, patch panels and server racks shown here are contextual visuals rather "
        "than footage of the testbed itself. Across one million simulated optical paths representing nationwide connectivity "
        "across Japan, the automated recovery workflow cut disaster-recovery operational workload by fifty percent compared with "
        "conventional manual operations.\n\n"
        "For everyday users, faster backbone recovery after earthquakes or severe storms could help keep hospitals, payments "
        "and emergency communications online. Still, key limits remain: this was a first-party vendor trial on simulated paths, "
        "not yet independently audited in live public networks. Commercial system development begins in twenty twenty-seven, "
        "coexistence with legacy gear will be gradual, and severe multi-point disasters still rely on human operators to set "
        "restoration priorities."
    ),
    'main-closing': (
        "That was our latest news. Stay with science, and stay tuned."
    ),
    'r1-ai': (
        "An AI just found a quantum attack on next-gen encryption—here's why your data is still safe. "
        "On the thirtieth of November, Anthropic released four papers and machine-checked Lean four proofs generated by an "
        "internal Claude model, describing a quasi-polynomial quantum algorithm targeting structured module lattices behind "
        "NIST's post-quantum standards, M L Kem and M L D S A. "
        "Shown here alongside archive NIST, quantum-hardware and data-centre visuals, the results were reviewed by twenty-one "
        "independent cryptographers in the Cryptography Incident Review Group. Their verdict: zero practical threat today. "
        "Running this galactic algorithm against NIST's standards would require over two to the thousand quantum operations on "
        "fault-tolerant quantum computers that do not exist, with no classical speedup. "
        "Peer review continues, your encrypted banking stays safe, and post-quantum upgrades should keep moving ahead."
    ),
    'r2-earth': (
        "After twenty-seven years watching Earth's fires, storms and forests, NASA's Terra just went silent. "
        "Following NASA's seventeenth of November decommissioning announcement, Terra stopped collecting new science data on "
        "the first of December. Launched in December nineteen ninety-nine for a six-year mission, it ran more than four times "
        "longer than planned until aging power margins and orbital drift forced retirement, after earlier shutdowns of "
        "M O P I T T and parts of ASTER and CERES. "
        "Using its remaining fuel, NASA will lower Terra's orbit before powering it off in January twenty twenty-seven. "
        "Morning wildfire and smoke trackers must shift to afternoon satellites like NOAA twenty's VIIRS or Europe's Sentinel "
        "three, bringing cross-calibration challenges—while Terra's twenty-seven-year Earthdata archive stays free for everyone."
    ),
}

env = os.environ.copy()
tts_rt = R / 'build/video/2026-11-03/tts-runtime'
if tts_rt.exists():
    env['PYTHONPATH'] = str(tts_rt)

results = {}
for k, text in PARTS.items():
    txt_path = OUT / f'{k}.txt'
    mp3_path = OUT / f'{k}.mp3'
    txt_path.write_text(text + '\n')
    subprocess.run([
        str(R / '.tools-edge-tts/bin/python'), '-m', 'edge_tts',
        '--voice', 'en-GB-RyanNeural', '--rate=-2%',
        '--file', str(txt_path), '--write-media', str(mp3_path)
    ], env=env, check=True)
    dur = float(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'csv=p=0', str(mp3_path)
    ]).decode().strip())
    results[k] = round(dur, 3)
    print(f'{k}: {dur:.3f}s', flush=True)

(C / 'audio_measurements.json').write_text(json.dumps(results, indent=2) + '\n')
print('Saved audio_measurements.json')
