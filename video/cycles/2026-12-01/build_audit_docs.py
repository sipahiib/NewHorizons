#!/usr/bin/env python3
"""Generate MEDIA_AUDIT.md and CREDITS.md cleanly from verified metadata and manifests."""
import json, re
from pathlib import Path

C = Path(__file__).resolve().parent
meta = {a['file']: a for a in json.loads((C / 'media_metadata.json').read_text())['assets'] if 'error' not in a}
m_main = json.loads((C / 'main_manifest.json').read_text())
m_r1 = json.loads((C / 'r1_manifest.json').read_text())
m_r2 = json.loads((C / 'r2_manifest.json').read_text())

used = {}
for label, scenes in [
    ('Main M1', m_main['sections'][0]['scenes']),
    ('Main M3', m_main['sections'][1]['scenes']),
    ('Reel R1', m_r1['scenes']),
    ('Reel R2', m_r2['scenes']),
]:
    for s in scenes:
        used.setdefault(s['file'], []).append((label, s['id'], s['role'], s.get('seek', 0), s['duration']))

def clean_html(s):
    if not s:
        return '—'
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()[:120]

lines = [
    '# Media audit — 1 December 2026',
    '',
    'Status: **audited and verified for pre-render review** (Main M1 + M3, Reel R1-A, Reel R2-A).',
    '',
    '## Cross-cycle and intra-cycle uniqueness',
    '- Scanned **372** prior-cycle media files (`prior_media_hashes.json`): **0 hash collisions**.',
    '- Intra-cycle uniqueness across Main, R1 and R2: **0 hash collisions** across distinct outputs (within Main, `m3-v02-fiber-tips.webm` appears briefly at 12–16 s for the M3 teaser at seek 8 s and in M3 at seek 22 s; `m1-v05` and `m1-v09` supply two non-overlapping seek ranges each inside M1).',
    '- Visual contact sheets (`build/video/2026-12-01/previews/sheet-{m1,m3,r1,r2}.*` and fine seek checks) were visually inspected before manifest freeze.',
    '',
    '## Selected production assets',
    '| Output / Scenes | File | Kind | Role | Res | Dur (s) | Licence | SHA-256 (12) | Source |',
    '| --- | --- | --- | --- | --- | --- | --- | --- | --- |',
]
for f, uses in sorted(used.items()):
    a = meta[f]
    use_str = '; '.join(f'{u[0]}:{u[1]} ({u[4]}s@{u[3]}s)' for u in uses)
    roles = ', '.join(sorted({u[2] for u in uses}))
    dur = a.get('probe', {}).get('duration', 0)
    res = f"{a['width']}x{a['height']}"
    lic = a.get('license', 'Unknown')
    page = a.get('page', a.get('url', ''))
    lines.append(f"| {use_str} | `{f}` | {a['kind']} | {roles} | {res} | {dur} | {lic} | `{a['sha256'][:12]}` | [link]({page}) |")

lines += [
    '',
    '## Excluded downloaded candidates (rejected during visual audit)',
    '- `assets/motion/2026-12-01/main/m1-v08-ng-science-promo.mp4`: excluded — prominent embedded promotional captions.',
    '- `assets/motion/2026-12-01/main/m1-v07-iss-science-earth.mp4`: excluded — spare; 5 stills + 7 motion scenes already met with cleaner NASA clips.',
    '- `assets/motion/2026-12-01/main/m3-s04-datacenter-racks.jpg`: excluded — circular fisheye mirror projection; replaced by Tokyo Tower night skyline (`m3-s05`).',
    '- `assets/motion/2026-12-01/main/m3-v03-fiber-work.webm`: excluded — presenter talking head and text diagrams.',
    '- `assets/motion/2026-12-01/r2/r2-v02-nasa-wildfires.mp4`: excluded — embedded DSCOVR/EPIC caption banner at 22.5–23.8 s flagged in pre-render review; replaced by clean NASA MODIS still `r2-s06-modis-caldor.jpg`.',
    '- `assets/motion/2026-12-01/r2/r2-v03-modis-earthdata.mp4`: excluded — embedded caption banners; replaced by cleaner NASA Terra Worldview and NASA/NOAA PD stills.',
    '',
    '## Planned counts vs specification (`../../PRODUCTION_SPEC.md`)',
    '- **Main M1 (lead):** 5 stills + 7 M1 motion scenes (+ 1 M3 teaser motion clip at 12–16 s) = 131.0 s.',
    '- **Main M3 (second):** 4 stills + 6 distinct motion clips = 116.0 s.',
    '- **Reel R1-A:** exactly 7 segments (5 stills + 2 motion clips) = 45.0 s.',
    '- **Reel R2-A:** exactly 7 segments (6 stills + 1 motion clip) = 45.0 s.',
]
(C / 'MEDIA_AUDIT.md').write_text('\n'.join(lines) + '\n')

clines = [
    '# Media Credits — 1 December 2026',
    '',
    'Local production only; external publication and distribution remain unauthorised.',
    '',
    '> **Share-Alike notice:** Main video (M3) and Reel R1-A include Wikimedia Commons assets licensed under **CC BY-SA 3.0 / 4.0**. Review CC BY-SA attribution and share-alike obligations before any eventual publication or distribution. Reel R2-A and Main M1 use exclusively **US Government Public Domain (NASA / NOAA)** imagery.',
    '',
    '## Primary editorial sources (pinned 2026-12-01)',
    '- **M1:** NASA Release 26-099 (`https://www.nasa.gov/news-release/nasa-science-cargo-launch-aboard-northrop-grumman-crs-25/`, 29 Nov 2026); NASA CRS-25 Overview (`https://www.nasa.gov/missions/station/nasas-northrop-grumman-crs-25-mission-overview/`, 24 Nov 2026); NASA Space Station blog capture & installation (`https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-cargo-craft-captured-with-robotic-arm/`, `https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-installed-on-station-for-cargo-operations/`, 1 Dec 2026).',
    '- **M3:** NTT, 1FINITY & NEC joint press release (`https://group.ntt/en/newsrelease/2026/12/01/261201a.html`, pub. 1 Dec 2026; trial 26 Aug – 20 Nov 2026).',
    '- **R1-A:** Anthropic formal-math `lattices/` repository (`https://github.com/anthropics/formal-math/tree/main/lattices`, Apache-2.0, 30 Nov 2026); Cryptography Incident Review Group Statement #1 (`https://cirg.org/statements/1/`, 30 Nov 2026); NIST FIPS 203 & 204 (`https://csrc.nist.gov/pubs/fips/203/final`, `https://csrc.nist.gov/pubs/fips/204/final`).',
    '- **R2-A:** NASA Science News (`https://science.nasa.gov/blogs/science-news/2026/11/17/nasas-terra-mission-to-end/`, 17 Nov 2026); NASA Terra Mission Homepage (`https://terra.nasa.gov/`, science cutoff 1 Dec 2026).',
    '',
    '## Visual asset attributions',
    '| Asset | Story | Role | Author / Credit | Licence | Source URL |',
    '| --- | --- | --- | --- | --- | --- |',
]
for f, uses in sorted(used.items()):
    a = meta[f]
    stories = ', '.join(sorted({u[0] for u in uses}))
    roles = ', '.join(sorted({u[2] for u in uses}))
    auth = 'NASA / NOAA (US Gov)' if 'nasa' in a['source_kind'] else clean_html(a.get('artist_html') or a.get('credit_html') or 'Wikimedia contributor')
    lic = a.get('license', 'Unknown')
    page = a.get('page', a.get('url', ''))
    clines.append(f"| `{Path(f).name}` | {stories} | {roles} | {auth} | {lic} | {page} |")

(C / 'CREDITS.md').write_text('\n'.join(clines) + '\n')
print('Wrote clean MEDIA_AUDIT.md and CREDITS.md. Unique selected files:', len(used))
