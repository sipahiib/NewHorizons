#!/usr/bin/env python3
"""Assemble exact 16.000s opening + 115.000s M1 body = 131.000s lead audio without clipping any speech."""
import json, subprocess
from pathlib import Path

C = Path(__file__).resolve().parent
R = C.parents[2]
A = R / 'build/video/2026-12-01/audio'

def run(args):
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', *map(str, args)], check=True)

# Trim ONLY verified leading/trailing silence (with generous 60ms+ safety margins)
# main-hook speech: 0.250..5.802 -> keep 0.18..5.88 = 5.70s
run(['-i', A / 'main-hook.mp3', '-af', 'atrim=start=0.18:end=5.88,asetpts=PTS-STARTPTS', '-c:a', 'pcm_s16le', A / 'main-hook-trim.wav'])
# main-support speech: 0.244..5.317 -> keep 0.18..5.40 = 5.22s
run(['-i', A / 'main-support.mp3', '-af', 'atrim=start=0.18:end=5.40,asetpts=PTS-STARTPTS', '-c:a', 'pcm_s16le', A / 'main-support-trim.wav'])
# main-teaser speech: 0.239..4.417 -> keep 0.18..4.50 = 4.32s
run(['-i', A / 'main-teaser.mp3', '-af', 'atrim=start=0.18:end=4.50,asetpts=PTS-STARTPTS', '-c:a', 'pcm_s16le', A / 'main-teaser-trim.wav'])

# Exact 16.000s opening:
# 0.00..5.70 hook + 0.25s pause = 5.95s
# 5.95..11.17 support + 0.43s pause = 11.60s
# 11.60..15.92 teaser + 0.08s pad = 16.00s
# Then 16.00..131.00 M1 body (115.00s; raw speech 112.152s)
graph = (
    "[0:a]aresample=48000,apad,atrim=duration=5.95[a0];"
    "[1:a]aresample=48000,apad,atrim=duration=5.65[a1];"
    "[2:a]aresample=48000,apad,atrim=duration=4.40[a2];"
    "[3:a]aresample=48000,apad,atrim=duration=115.0[a3];"
    "[a0][a1][a2][a3]concat=n=4:v=0:a=1[out]"
)
run([
    '-i', A / 'main-hook-trim.wav',
    '-i', A / 'main-support-trim.wav',
    '-i', A / 'main-teaser-trim.wav',
    '-i', A / 'main-lead.mp3',
    '-filter_complex', graph, '-map', '[out]',
    '-c:a', 'pcm_s16le', A / 'main-lead-assembled.wav'
])

m = json.loads((C / 'audio_measurements.json').read_text())
m['opening_assembled'] = 16.000
m['lead_total'] = 131.000
m['second_total'] = 116.000
m['closing_total'] = 10.000
m['main_total_runtime'] = 257.000
m['r1_total_runtime'] = 45.000
m['r2_total_runtime'] = 45.000
(C / 'audio_measurements.json').write_text(json.dumps(m, indent=2) + '\n')
print('Assembled main-lead-assembled.wav (131.0s); Main total = 257.0s; R1 = 45.0s; R2 = 45.0s')
