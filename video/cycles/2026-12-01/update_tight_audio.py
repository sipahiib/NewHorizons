#!/usr/bin/env python3
"""Re-synthesize tightened main-support, main-teaser, r1-ai and r2-earth tracks with Edge TTS and verify timings."""
import json, os, re, subprocess
from pathlib import Path

C = Path(__file__).resolve().parent
R = C.parents[2]
OUT = R / 'build/video/2026-12-01/audio'

UPDATED = {
    'main-support': (
        "Northrop Grumman's Cygnus XL cargo ship has been captured at the Space Station with Canadarm two."
    ),
    'main-teaser': (
        "Later: Japan tests an all-light network across one million paths."
    ),
    'r1-ai': (
        "An AI just found a quantum attack on next-gen encryption—here's why your data is still safe. "
        "On the thirtieth of November, Anthropic published four papers and Lean four proofs from an internal Claude model, "
        "outlining a quasi-polynomial quantum attack on structured lattices behind NIST's M L Kem and M L D S A standards. "
        "Shown with archive NIST and quantum-lab visuals, twenty-one independent cryptographers in the Cryptography Incident "
        "Review Group confirmed no practical threat today: it demands over two to the thousand operations on non-existent "
        "quantum hardware, with no classical speedup. Peer review continues, your data stays safe, and post-quantum upgrades "
        "should go on."
    ),
    'r2-earth': (
        "After twenty-seven years watching Earth's fires, storms and forests, NASA's Terra just went silent. "
        "Following NASA's seventeenth of November notice, Terra ended science data collection on the first of December. "
        "Launched in December nineteen ninety-nine for six years, it lasted four times longer until aging power and orbital "
        "drift forced retirement, after earlier shutdowns of M O P I T T and parts of ASTER and CERES. "
        "Remaining fuel will lower its orbit before January twenty twenty-seven power-off. Morning fire trackers must shift "
        "to afternoon NOAA twenty VIIRS or Sentinel three, bringing cross-calibration challenges—while Terra's Earthdata "
        "archive stays free."
    ),
}

env = os.environ.copy()
tts_rt = R / 'build/video/2026-11-03/tts-runtime'
if tts_rt.exists():
    env['PYTHONPATH'] = str(tts_rt)

m = json.loads((C / 'audio_measurements.json').read_text())
for k, text in UPDATED.items():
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
    res = subprocess.run(['ffmpeg', '-i', str(mp3_path), '-af', 'silencedetect=n=-45dB:d=0.1', '-f', 'null', '-'], capture_output=True, text=True)
    starts = re.findall(r'silence_start: ([\d.]+)', res.stderr)
    ends = re.findall(r'silence_end: ([\d.]+)', res.stderr)
    m[k] = round(dur, 3)
    print(f'{k}: raw={dur:.3f}s | speech={ends[0] if ends else 0}..{starts[-1] if starts else dur}', flush=True)

(C / 'audio_measurements.json').write_text(json.dumps(m, indent=2) + '\n')
print('Updated audio_measurements.json:', json.dumps(m, indent=2))
