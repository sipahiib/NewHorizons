#!/usr/bin/env python3
"""Generate main_manifest.json, r1_manifest.json, r2_manifest.json with exact SHA-256 hashes for 2026-12-01."""
import hashlib, json
from pathlib import Path

C = Path(__file__).resolve().parent
ROOT = C.parents[2]

def sha256(rel: str) -> str:
    h = hashlib.sha256()
    with (ROOT / rel).open('rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()

# 1. MAIN MANIFEST (257.0 s total: 131.0 s M1 incl. 16.0 s opening + 116.0 s M3 + 10.0 s closing)
m1_scenes = [
    {'id': 'M1-01-hook', 'file': 'assets/motion/2026-12-01/main/m1-s01-cygnus-launch-nov29.jpg', 'kind': 'still', 'role': 'direct', 'duration': 5.0},
    {'id': 'M1-02-support', 'file': 'assets/motion/2026-12-01/main/m1-v01-falcon9-launch.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 9.0, 'duration': 7.0},
    {'id': 'M1-03-teaser', 'file': 'assets/motion/2026-12-01/main/m3-v02-fiber-tips.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 8.0, 'duration': 4.0},
    {'id': 'M1-04-capture', 'file': 'assets/motion/2026-12-01/main/m1-s02-cygnus-capture-dec01.jpg', 'kind': 'still', 'role': 'direct', 'duration': 10.0},
    {'id': 'M1-05-unity', 'file': 'assets/motion/2026-12-01/main/m1-s03-cygnus-unity.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M1-06-lab1', 'file': 'assets/motion/2026-12-01/main/m1-v05-iss-research.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 10.0, 'duration': 12.0},
    {'id': 'M1-07-lab2', 'file': 'assets/motion/2026-12-01/main/m1-v09-iss-scientist.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 34.0, 'duration': 12.0},
    {'id': 'M1-08-glovebox', 'file': 'assets/motion/2026-12-01/main/m1-s05-iss-glovebox.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M1-09-lab3', 'file': 'assets/motion/2026-12-01/main/m1-v05-iss-research.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 25.0, 'duration': 12.0},
    {'id': 'M1-10-ledbio', 'file': 'assets/motion/2026-12-01/main/m1-v09-iss-scientist.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 142.0, 'duration': 12.0},
    {'id': 'M1-11-planthab', 'file': 'assets/motion/2026-12-01/main/m1-s04-plant-habitat.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M1-12-crops', 'file': 'assets/motion/2026-12-01/main/m1-v06-iss-crops.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 76.0, 'duration': 12.0},
    {'id': 'M1-13-microg', 'file': 'assets/motion/2026-12-01/main/m1-v10-don-pettit-sci.mp4', 'kind': 'motion', 'role': 'contextual', 'seek': 150.0, 'duration': 12.0},
]

m3_scenes = [
    {'id': 'M3-01-tokyo', 'file': 'assets/motion/2026-12-01/main/m3-s05-tokyo-tower.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M3-02-shibuya', 'file': 'assets/motion/2026-12-01/main/m3-v01-shibuya-tokyo.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 8.0, 'duration': 12.0},
    {'id': 'M3-03-fiber-coil', 'file': 'assets/motion/2026-12-01/main/m3-s02-fiber-illuminated.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M3-04-fiber-tips', 'file': 'assets/motion/2026-12-01/main/m3-v02-fiber-tips.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 22.0, 'duration': 12.0},
    {'id': 'M3-05-patch', 'file': 'assets/motion/2026-12-01/main/m3-s03-fiber-patch.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M3-06-skytree', 'file': 'assets/motion/2026-12-01/main/m3-v05-tokyo-skytree.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 40.0, 'duration': 12.0},
    {'id': 'M3-07-ntt', 'file': 'assets/motion/2026-12-01/main/m3-s01-ntt-yoyogi-clean.png', 'kind': 'still', 'role': 'contextual', 'duration': 11.0},
    {'id': 'M3-08-storm', 'file': 'assets/motion/2026-12-01/main/m3-v06-tokyo-rain.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 0.2, 'duration': 10.0},
    {'id': 'M3-09-night', 'file': 'assets/motion/2026-12-01/main/m3-v04-tokyo-tower-night.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 1.5, 'duration': 12.0},
    {'id': 'M3-10-bridge', 'file': 'assets/motion/2026-12-01/main/m3-v07-rainbow-bridge.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 78.0, 'duration': 14.0},
]

main_overlays = {
    'subscribeOverlay': 'build/video/2026-12-01/overlays/subscribe.png',
    'closing': 'build/video/2026-12-01/overlays/closing-bg.png',
    'closingPanel': 'build/video/2026-12-01/overlays/closing-panel.png',
    'closingBell': 'build/video/2026-12-01/overlays/bell.png',
}
main_sections = [
    {
        'id': 'lead',
        'story': 'M1',
        'title': 'build/video/2026-12-01/overlays/title-cygnus.png',
        'duration': 131.0,
        'audio': 'build/video/2026-12-01/audio/main-lead-assembled.wav',
        'leadingSilence': 0.0,
        'scenes': m1_scenes,
    },
    {
        'id': 'second',
        'story': 'M3',
        'title': 'build/video/2026-12-01/overlays/title-openapn.png',
        'duration': 116.0,
        'audio': 'build/video/2026-12-01/audio/main-second.mp3',
        'leadingSilence': 0.4,
        'scenes': m3_scenes,
    },
    {
        'id': 'closing',
        'closing': True,
        'duration': 10.0,
        'audio': 'build/video/2026-12-01/audio/main-closing.mp3',
        'leadingSilence': 1.8,
    },
]

main_paths = set(main_overlays.values())
for sec in main_sections:
    main_paths.add(sec['audio'])
    if sec.get('title'):
        main_paths.add(sec['title'])
    for s in sec.get('scenes', []):
        main_paths.add(s['file'])

main_manifest = {
    'cycle': '2026-12-01',
    'status': 'prepared-for-review',
    'candidateOutput': 'build/video/2026-12-01/newhorizons.mp4',
    'promotedOutput': 'build/video/newhorizons.mp4',
    'width': 1920,
    'height': 1080,
    'fps': 60,
    'duration': 257.0,
    'openingSeconds': 16,
    'subscribeWindow': [30.0, 35.5],
    'visualCounts': {
        'M1': {'stills': 5, 'motionScenes': 7, 'teaserScene': 1, 'distinctMotionFiles': 5},
        'M3': {'stills': 4, 'motionScenes': 6, 'distinctMotionFiles': 6},
    },
    **main_overlays,
    'sections': main_sections,
    'hashes': {p: sha256(p) for p in sorted(main_paths)},
}
(C / 'main_manifest.json').write_text(json.dumps(main_manifest, indent=2, ensure_ascii=False) + '\n')

# 2. R1 MANIFEST (Future of AI — 45.0 s, exactly 7 segments)
r1_scenes = [
    {'id': 'R1-01-padlock', 'file': 'assets/motion/2026-12-01/r1/r1-s01-lattice-padlock.png', 'kind': 'still', 'role': 'contextual', 'duration': 6.5},
    {'id': 'R1-02-lattice', 'file': 'assets/motion/2026-12-01/r1/r1-s05-hex-lattice.png', 'kind': 'still', 'role': 'contextual', 'duration': 6.5},
    {'id': 'R1-03-zurich', 'file': 'assets/motion/2026-12-01/r1/r1-v02-ibm-zurich-pqc.webm', 'kind': 'motion', 'role': 'direct', 'seek': 34.0, 'duration': 6.0},
    {'id': 'R1-04-qsystem', 'file': 'assets/motion/2026-12-01/r1/r1-s02-quantum-system.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 6.5},
    {'id': 'R1-05-qsuper', 'file': 'assets/motion/2026-12-01/r1/r1-v03-quantum-supercomputer.webm', 'kind': 'motion', 'role': 'contextual', 'seek': 81.5, 'duration': 6.5},
    {'id': 'R1-06-cryo', 'file': 'assets/motion/2026-12-01/r1/r1-s03-cryo-cables.png', 'kind': 'still', 'role': 'contextual', 'duration': 6.5},
    {'id': 'R1-07-rack', 'file': 'assets/motion/2026-12-01/r1/r1-s04-datacenter-rack.jpg', 'kind': 'still', 'role': 'contextual', 'duration': 6.5},
]
r1_paths = {s['file'] for s in r1_scenes} | {
    'build/video/2026-12-01/audio/r1-ai.mp3',
    'build/reels/2026-12-01/r1-overlays/title.png',
    'build/reels/2026-12-01/r1-overlays/cta.png',
}
r1_manifest = {
    'cycle': '2026-12-01',
    'reel': 'R1',
    'gateToken': 'R1_RENDER_GATE: PASS',
    'status': 'prepared-for-review',
    'output': 'build/reels/2026-12-01/future-of-ai-claude-quantum-lattices.mp4',
    'audio': 'build/video/2026-12-01/audio/r1-ai.mp3',
    'leadingSilence': 0.3,
    'titleOverlay': 'build/reels/2026-12-01/r1-overlays/title.png',
    'ctaOverlay': 'build/reels/2026-12-01/r1-overlays/cta.png',
    'title': 'AI FINDS QUANTUM LATTICE ATTACK',
    'titleSeconds': 5.5,
    'ctaSeconds': 3.0,
    'duration': 45.0,
    'width': 1080,
    'height': 1920,
    'fps': 60,
    'visualCounts': {'segments': 7, 'stills': 5, 'motionClips': 2},
    'scenes': r1_scenes,
    'hashes': {p: sha256(p) for p in sorted(r1_paths)},
}
(C / 'r1_manifest.json').write_text(json.dumps(r1_manifest, indent=2, ensure_ascii=False) + '\n')

# 3. R2 MANIFEST (The Planet Earth — 45.0 s, exactly 7 segments)
r2_scenes = [
    {'id': 'R2-01-bluemarble', 'file': 'assets/motion/2026-12-01/r2/r2-s05-blue-marble.jpg', 'kind': 'still', 'role': 'direct', 'duration': 6.5},
    {'id': 'R2-02-launch', 'file': 'assets/motion/2026-12-01/r2/r2-s01-terra-launch.jpg', 'kind': 'still', 'role': 'direct', 'duration': 6.5},
    {'id': 'R2-03-worldview', 'file': 'assets/motion/2026-12-01/r2/r2-v01-terra-worldview.webm', 'kind': 'motion', 'role': 'direct', 'seek': 0.0, 'duration': 4.8},
    {'id': 'R2-04-smoke', 'file': 'assets/motion/2026-12-01/r2/r2-s02-modis-smoke.jpg', 'kind': 'still', 'role': 'direct', 'duration': 6.7},
    {'id': 'R2-05-caldor', 'file': 'assets/motion/2026-12-01/r2/r2-s06-modis-caldor.jpg', 'kind': 'still', 'role': 'direct', 'duration': 5.0},
    {'id': 'R2-06-florida26', 'file': 'assets/motion/2026-12-01/r2/r2-s03-modis-florida-2026.jpg', 'kind': 'still', 'role': 'direct', 'duration': 7.5},
    {'id': 'R2-07-noaa20', 'file': 'assets/motion/2026-12-01/r2/r2-s04-noaa20-viirs.jpg', 'kind': 'still', 'role': 'direct', 'duration': 8.0},
]
r2_paths = {s['file'] for s in r2_scenes} | {
    'build/video/2026-12-01/audio/r2-earth.mp3',
    'build/reels/2026-12-01/r2-overlays/title.png',
    'build/reels/2026-12-01/r2-overlays/cta.png',
}
r2_manifest = {
    'cycle': '2026-12-01',
    'reel': 'R2',
    'gateToken': 'R2_RENDER_GATE: PASS',
    'status': 'prepared-for-review',
    'output': 'build/reels/2026-12-01/planet-earth-nasa-terra-ends.mp4',
    'audio': 'build/video/2026-12-01/audio/r2-earth.mp3',
    'leadingSilence': 0.2,
    'titleOverlay': 'build/reels/2026-12-01/r2-overlays/title.png',
    'ctaOverlay': 'build/reels/2026-12-01/r2-overlays/cta.png',
    'title': 'NASA TERRA ENDS 27-YEAR MISSION',
    'titleSeconds': 5.5,
    'ctaSeconds': 3.0,
    'duration': 45.0,
    'width': 1080,
    'height': 1920,
    'fps': 60,
    'visualCounts': {'segments': 7, 'stills': 6, 'motionClips': 1},
    'scenes': r2_scenes,
    'hashes': {p: sha256(p) for p in sorted(r2_paths)},
}
(C / 'r2_manifest.json').write_text(json.dumps(r2_manifest, indent=2, ensure_ascii=False) + '\n')

# Sanity checks
assert sum(s['duration'] for s in m1_scenes) == 131.0
assert sum(s['duration'] for s in m3_scenes) == 116.0
assert sum(s['duration'] for s in r1_scenes) == 45.0 and len(r1_scenes) == 7
assert sum(s['duration'] for s in r2_scenes) == 45.0 and len(r2_scenes) == 7
print('Manifests generated cleanly: main=257.0s, r1=45.0s (7 segs), r2=45.0s (7 segs)')
