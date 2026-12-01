#!/usr/bin/env python3
"""Cycle-isolated Reel renderer for 2026-12-01 (R1 and R2); enforces approval, review, and SHA-256 gates."""
import argparse, hashlib, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
C = Path(__file__).resolve().parent

ap = argparse.ArgumentParser()
ap.add_argument('manifest', help='r1_manifest.json or r2_manifest.json')
args = ap.parse_args()

m = json.loads((C / args.manifest).read_text())
assert 'approved by the user' in (C / 'APPROVAL.md').read_text().lower()
assert m['gateToken'] in (C / 'REVIEW.md').read_text(), f"Independent review gate missing: {m['gateToken']}"
assert 45.0 <= m['duration'] <= 50.0
assert len(m['scenes']) == 7
assert abs(sum(s['duration'] for s in m['scenes']) - m['duration']) < 0.001

for rel, digest in m['hashes'].items():
    h = hashlib.sha256()
    with (ROOT / rel).open('rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    assert h.hexdigest() == digest, f'Hash mismatch: {rel}'

work = ROOT / f"build/reels/{C.name}/work-{m['reel'].lower()}"
work.mkdir(parents=True, exist_ok=True)

def run(cmd):
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-filter_complex_threads', '1', *cmd], check=True)

segments = []
t_cursor = 0.0
cta_start = m['duration'] - m['ctaSeconds']

for i, s in enumerate(m['scenes']):
    out_seg = work / f'seg-{i:02}.mp4'
    cmd = ['-loop', '1', '-framerate', '60'] if s['kind'] == 'still' else []
    if s['kind'] == 'motion' and s.get('seek', 0) > 0:
        cmd += ['-ss', str(s['seek'])]
    cmd += ['-i', str(ROOT / s['file'])]
    pre = 'setpts=PTS-STARTPTS,setsar=1' if s['kind'] == 'motion' else 'setsar=1'
    graph = (
        f"[0:v]{pre},split=2[f][b];"
        "[b]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,"
        "gblur=sigma=12,eq=brightness=-0.38:saturation=0.55,scale=1080:1920[bg];"
        "[f]scale=1080:1080:force_original_aspect_ratio=decrease[fg];"
        "[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=60[base]"
    )
    overlays = []
    seg_end = t_cursor + s['duration']
    if t_cursor < m['titleSeconds']:
        overlays.append((m['titleOverlay'], f"lt(t,{m['titleSeconds'] - t_cursor:.3f})"))
    if seg_end > cta_start:
        overlays.append((m['ctaOverlay'], f"gte(t,{max(0.0, cta_start - t_cursor):.3f})"))
    final = 'base'
    for idx, (ov, en) in enumerate(overlays, 1):
        cmd += ['-loop', '1', '-framerate', '60', '-i', str(ROOT / ov)]
        graph += f";[{final}][{idx}:v]overlay=0:0:shortest=1:enable='{en}'[o{idx}]"
        final = f'o{idx}'
    run([
        *cmd, '-filter_complex', graph, '-map', f'[{final}]',
        '-t', str(s['duration']), '-an',
        '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '18',
        '-pix_fmt', 'yuv420p', '-r', '60',
        '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
        str(out_seg)
    ])
    segments.append(out_seg)
    t_cursor = seg_end
    print(m['reel'], i + 1, '/ 7', flush=True)

concat_list = work / 'concat.txt'
concat_list.write_text(''.join(f"file '{p}'\n" for p in segments))
out_mp4 = ROOT / m['output']
out_mp4.parent.mkdir(parents=True, exist_ok=True)
delay_ms = round(m.get('leadingSilence', 0.0) * 1000)
audio_out = work / 'audio.m4a'
run([
    '-i', str(ROOT / m['audio']),
    '-af', f"aresample=48000,adelay={delay_ms}:all=1,apad,atrim=duration={m['duration']},loudnorm=I=-16:LRA=7:TP=-1.5",
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', str(audio_out)
])
run([
    '-f', 'concat', '-safe', '0', '-i', str(concat_list),
    '-i', str(audio_out),
    '-map', '0:v', '-map', '1:a', '-t', str(m['duration']),
    '-c', 'copy', '-bsf:v', 'h264_metadata=sample_aspect_ratio=1/1',
    '-aspect', '9:16', '-movflags', '+faststart',
    str(out_mp4)
])
print('Reel rendered:', out_mp4)
