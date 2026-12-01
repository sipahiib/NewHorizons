#!/usr/bin/env python3
"""Download, verify and metadata-log all cycle-isolated media for 2026-12-01 (Main M1+M3, Reel R1-A, Reel R2-A).
Checks Content-Length before downloading so multi-GB raw broadcasts are never fetched."""
import hashlib, json, subprocess, time, urllib.parse, urllib.request
from pathlib import Path

C = Path(__file__).resolve().parent
ROOT = C.parents[2]
HEADERS = {'User-Agent': 'NewHorizonsEditorial/1.0 (editorial-research@newhorizons.local) curl/8.0'}
MAX_BYTES = 280 * 1024 * 1024  # 280 MB hard cap

for sub in ('main', 'r1', 'r2'):
    (ROOT / 'assets/motion/2026-12-01' / sub).mkdir(parents=True, exist_ok=True)

DIRECT_NASA_URLS = [
    ('main/m1-s01-cygnus-launch-nov29.jpg', 'M1', 'still', 'direct',
     'https://www.nasa.gov/wp-content/uploads/2026/11/blog-cygnusxl-ng25-112926.jpg',
     'https://www.nasa.gov/news-release/nasa-science-cargo-launch-aboard-northrop-grumman-crs-25/',
     'NASA — Northrop Grumman Cygnus XL NG-25 launch aboard Falcon 9 (29 Nov 2026)'),
    ('main/m1-s02-cygnus-capture-dec01.jpg', 'M1', 'still', 'direct',
     'https://www.nasa.gov/wp-content/uploads/2026/12/blog-cygusxl-ng25-capture-120126.jpg',
     'https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-cargo-craft-captured-with-robotic-arm/',
     'NASA — Northrop Grumman Cygnus XL NG-25 captured by Canadarm2 (1 Dec 2026)'),
]

NASA_API_ITEMS = [
    # M1 stills (contextual NASA PD)
    ('main/m1-s03-cygnus-unity.jpg', 'M1', 'still', 'contextual', 'iss071e439629', 'image'),
    ('main/m1-s04-plant-habitat.jpg', 'M1', 'still', 'contextual', 'KSC-20161117-PH_SWW01_0024', 'image'),
    ('main/m1-s05-iss-glovebox.jpg', 'M1', 'still', 'contextual', 'iss023e030740', 'image'),
    # M1 motion (compact NASA PD videos)
    ('main/m1-v01-falcon9-launch.mp4', 'M1', 'motion', 'contextual', 'KSC-20260515-MH-SPX01-0001-SpaceX_CRS_34_Launch_SLC_40-M21111', 'video'),
    ('main/m1-v05-iss-research.mp4', 'M1', 'motion', 'contextual', 'jsc2025m000038-NASA_Astronaut_Jonny_Kim_Advances_Research_Aboard_Space_Station_social', 'video'),
    ('main/m1-v06-iss-crops.mp4', 'M1', 'motion', 'contextual', 'KSC-20250806-MH-NAS01-0001-Veg_03J_Aboard_ISS_iss064m120041018-M15939', 'video'),
    ('main/m1-v07-iss-science-earth.mp4', 'M1', 'motion', 'contextual', 'jsc2023m000162_SCIENCETASIA FINAL_v07_HighQuality_1080_MP4', 'video'),
    ('main/m1-v08-ng-science-promo.mp4', 'M1', 'motion', 'contextual', 'Science_Launching_on_NG_CRS-15', 'video'),
    ('main/m1-v09-iss-scientist.mp4', 'M1', 'motion', 'contextual', 'jsc2021m000150_Kate_Rubins_Scientist_in_Space-MP4', 'video'),
    ('main/m1-v10-don-pettit-sci.mp4', 'M1', 'motion', 'contextual', 'jsc2024m000154_Astronaut Moments Don Pettit_MP4', 'video'),
    # R2 NASA PD motion & backup still
    ('r2/r2-v02-nasa-wildfires.mp4', 'R2', 'motion', 'direct', 'GSFC_20171011_Satellite_m12742_Wildfires', 'video'),
    ('r2/r2-v03-modis-earthdata.mp4', 'R2', 'motion', 'direct', 'GSFC_20180605_MODIS_m12819_EarthData', 'video'),
    ('r2/r2-s05-blue-marble.jpg', 'R2', 'still', 'direct', 'GSFC_20171208_Archive_e002131', 'image'),
]

WM_ITEMS = [
    # M1 Cygnus / Canadarm2 compact NASA PD videos on Wikimedia Commons (checked via search if missing)
    # M3 stills (4 + 1 backup)
    ('main/m3-s01-ntt-yoyogi.jpg', 'M3', 'still', 'contextual', 'File:NTT Docomo Yoyogi Building 5.jpg'),
    ('main/m3-s02-fiber-illuminated.jpg', 'M3', 'still', 'contextual', 'File:Fiber optic illuminated.jpg'),
    ('main/m3-s03-fiber-patch.jpg', 'M3', 'still', 'contextual', 'File:Fiber patch panel (14072890962).jpg'),
    ('main/m3-s04-datacenter-racks.jpg', 'M3', 'still', 'contextual', 'File:Data Center Fish Eye View (noirlab-racks-155).jpg'),
    ('main/m3-s05-tokyo-tower.jpg', 'M3', 'still', 'contextual', 'File:Tokyo Tower, Minato City.jpg'),
    # M3 motion (6 + 1 backup)
    ('main/m3-v01-shibuya-tokyo.webm', 'M3', 'motion', 'contextual', 'File:Shibuya Crossing, Tokyo, Japan (video).webm'),
    ('main/m3-v02-fiber-tips.webm', 'M3', 'motion', 'contextual', 'File:Fiber Optic Filament Tips (Free to Use Stock Video Footage).webm'),
    ('main/m3-v03-fiber-work.webm', 'M3', 'motion', 'contextual', 'File:Fiber optic cables — How they work.webm'),
    ('main/m3-v04-tokyo-tower-night.webm', 'M3', 'motion', 'contextual', 'File:TokyoTower-night-2019-10-29.webm'),
    ('main/m3-v05-tokyo-skytree.webm', 'M3', 'motion', 'contextual', 'File:Japan - Tokyo Skytree 2012.webm'),
    ('main/m3-v06-tokyo-rain.webm', 'M3', 'motion', 'contextual', 'File:Heavy rain in early spring in Tokyo.webm'),
    ('main/m3-v07-rainbow-bridge.webm', 'M3', 'motion', 'contextual', 'File:Japan, Tokyo - Rainbow bridge 2014.webm'),
    # R1 (2 motion + 5 stills = 7 segments, fast clean downloads)
    ('r1/r1-s05-hex-lattice.png', 'R1', 'still', 'contextual', 'File:16X16 hexagonal lattice.png'),
    ('r1/r1-s01-lattice-padlock.png', 'R1', 'still', 'contextual', 'File:Padlock with lattice background.png'),
    ('r1/r1-v02-ibm-zurich-pqc.webm', 'R1', 'motion', 'direct', 'File:The IBM Research Zurich lab- where NIST-selected post-quantum cryptography algorithms were developed.webm'),
    ('r1/r1-s02-quantum-system.jpg', 'R1', 'still', 'contextual', 'File:IBM Quantum System One.jpg'),
    ('r1/r1-s03-cryo-cables.png', 'R1', 'still', 'contextual', 'File:Cryogenic Coaxial Cables and Cryogenic Flex Cables with Dispersive Background.png'),
    ('r1/r1-v03-quantum-supercomputer.webm', 'R1', 'motion', 'contextual', 'File:The 100,000 Qubit Quantum-Centric Supercomputer of 2033.webm'),
    ('r1/r1-s04-datacenter-rack.jpg', 'R1', 'still', 'contextual', 'File:Rear of rack at NERSC data center - closeup.jpg'),
    # R2 (1 motion + 4 stills, paired with 2 NASA motion + 1 NASA backup still)
    ('r2/r2-v01-terra-worldview.webm', 'R2', 'motion', 'direct', 'File:Worldview- True color imagery from Terra satellite (SVS5260 - travel D002 stage1 Main01 WorldView truecolor 1920x1080).webm'),
    ('r2/r2-s01-terra-launch.jpg', 'R2', 'still', 'direct', 'File:Released to Public Terra Launch (NASA) (446809948).jpg'),
    ('r2/r2-s02-modis-smoke.jpg', 'R2', 'still', 'direct', 'File:Heavy Smoke over Canada (MODIS 2025-07-14).jpg'),
    ('r2/r2-s03-modis-florida-2026.jpg', 'R2', 'still', 'direct', 'File:Fires in Florida (MODIS 2026-06-19).jpg'),
    ('r2/r2-s04-noaa20-viirs.jpg', 'R2', 'still', 'direct', 'File:First Light Image from NOAA-20 VIIRS Captures Thomas Fire (NESDIS 2017-12-14).jpg'),
]

def sha256_file(p: Path):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()

def sha1_file(p: Path):
    h = hashlib.sha1()
    with p.open('rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()

def ffprobe_info(p: Path):
    res = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(p)],
        capture_output=True, text=True, check=True
    )
    meta = json.loads(res.stdout)
    v = next((s for s in meta.get('streams', []) if s.get('codec_type') == 'video'), None)
    if not v:
        raise RuntimeError(f'No video stream in {p}')
    return {
        'width': v.get('width'), 'height': v.get('height'),
        'codec': v.get('codec_name'), 'fps': v.get('avg_frame_rate'),
        'duration': round(float(meta.get('format', {}).get('duration', 0) or 0), 3),
        'bytes': p.stat().st_size,
    }

def head_size(url: str):
    try:
        req = urllib.request.Request(url, method='HEAD', headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as r:
            cl = r.headers.get('Content-Length')
            return int(cl) if cl and cl.isdigit() else None
    except Exception:
        return None

def download(url: str, dest: Path, max_time=120):
    if dest.exists() and dest.stat().st_size > 1024:
        return True
    for attempt in range(2):
        if attempt > 0:
            time.sleep(2)
        r = subprocess.run([
            'curl', '--fail', '--location', '--silent', '--show-error',
            '-A', HEADERS['User-Agent'], '--connect-timeout', '15', '--max-time', str(max_time),
            '--max-filesize', str(MAX_BYTES),
            '-o', str(dest), url
        ])
        if r.returncode == 0 and dest.exists() and dest.stat().st_size > 1024:
            return True
        if dest.exists():
            dest.unlink()
    return False

def get_json(url: str):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode('utf-8', errors='replace'))

entries = []

# 1. Direct NASA blog/press images
for rel, story, kind, role, url, page, title in DIRECT_NASA_URLS:
    dest = ROOT / 'assets/motion/2026-12-01' / rel
    print('GET NASA DIRECT', rel, flush=True)
    if not download(url, dest):
        entries.append({'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'error': 'download_failed'})
        continue
    pinfo = ffprobe_info(dest)
    entries.append({
        'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'kind': kind, 'role': role,
        'source_kind': 'nasa_direct', 'title': title, 'page': page, 'url': url,
        'width': pinfo['width'], 'height': pinfo['height'], 'bytes': pinfo['bytes'],
        'sha256': sha256_file(dest), 'license': 'Public domain (NASA)', 'license_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
    })

# 2. NASA Images API items (pick highest quality under MAX_BYTES)
for rel, story, kind, role, nid, mtype in NASA_API_ITEMS:
    dest = ROOT / 'assets/motion/2026-12-01' / rel
    print('GET NASA API', rel, nid, flush=True)
    try:
        adata = get_json(f'https://images-api.nasa.gov/asset/{urllib.parse.quote(nid)}')
        hrefs = [x['href'].replace('http://', 'https://', 1).replace(' ', '%20') for x in adata.get('collection', {}).get('items', [])]
        url = None
        if mtype == 'video':
            cands = []
            for pref in ('~large.mp4', '~medium.mp4', '~orig.mp4', '~mobile.mp4'):
                h = next((x for x in hrefs if x.lower().endswith(pref)), None)
                if h and h not in cands:
                    cands.append(h)
            for h in cands:
                sz = head_size(h)
                print(f'  cand {Path(h).name} size={sz}', flush=True)
                if sz is None or sz <= MAX_BYTES:
                    url = h
                    break
        else:
            for pref in ('~large.jpg', '~orig.jpg', '~orig.png', '~medium.jpg'):
                url = next((x for x in hrefs if x.lower().endswith(pref)), None)
                if url:
                    break
        if not url:
            raise RuntimeError('No candidate under size cap')
        if not download(url, dest, max_time=120):
            raise RuntimeError('curl download failed')
        pinfo = ffprobe_info(dest)
        entries.append({
            'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'kind': kind, 'role': role,
            'source_kind': 'nasa_images_api', 'nasa_id': nid, 'page': f'https://images.nasa.gov/details/{urllib.parse.quote(nid)}',
            'url': url, 'width': pinfo['width'], 'height': pinfo['height'], 'bytes': pinfo['bytes'],
            'sha256': sha256_file(dest), 'license': 'Public domain (NASA)', 'license_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
            'probe': pinfo,
        })
        print(f"  OK {rel}: {pinfo['width']}x{pinfo['height']} dur={pinfo['duration']}s ({pinfo['bytes']//1024}KB)", flush=True)
    except Exception as e:
        print(f'  ERR {rel}: {e}', flush=True)
        entries.append({'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'nasa_id': nid, 'error': str(e)})

# 3. Also grab 2 compact Wikimedia Cygnus/ISS Canadarm2 clips if available
try:
    q = 'Cygnus OR Canadarm2 ISS NASA filetype:video'
    sdata = get_json('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
        'action': 'query', 'list': 'search', 'srnamespace': '6', 'srlimit': '8', 'srsearch': q, 'format': 'json'
    }))
    cygnus_wm = [x['title'] for x in sdata.get('query', {}).get('search', []) if 'cygnus' in x['title'].lower() or 'canadarm' in x['title'].lower()][:2]
    for idx, t in enumerate(cygnus_wm, 2):
        WM_ITEMS.insert(0, (f'main/m1-v0{idx}-wm-cygnus.webm', 'M1', 'motion', 'contextual', t))
except Exception as e:
    print('WM cygnus search err:', e)

# 4. Wikimedia Commons items (batched API query)
titles = [t for _, _, _, _, t in WM_ITEMS]
params = {'action': 'query', 'titles': '|'.join(titles), 'prop': 'imageinfo', 'iiprop': 'url|size|sha1|mime|extmetadata', 'format': 'json'}
wdata = get_json('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params))
norm = {n['from']: n['to'] for n in wdata.get('query', {}).get('normalized', [])}
pages = {p['title']: p for p in wdata.get('query', {}).get('pages', {}).values()}

for rel, story, kind, role, title in WM_ITEMS:
    dest = ROOT / 'assets/motion/2026-12-01' / rel
    ntitle = norm.get(title, title)
    page = pages.get(ntitle)
    if not page or 'imageinfo' not in page:
        print('MISSING WM', title, flush=True)
        entries.append({'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'title': title, 'error': 'missing'})
        continue
    ii = page['imageinfo'][0]
    meta = ii.get('extmetadata') or {}
    sz = ii.get('size', 0)
    url = ii['url']
    if sz > MAX_BYTES:
        print('SKIP WM TOO LARGE', rel, sz, flush=True)
        entries.append({'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'title': ntitle, 'error': f'too_large_{sz}'})
        continue
    print('GET WM', rel, f"({sz//1024}KB)", flush=True)
    if not download(url, dest, max_time=150):
        print('  ERR WM download', rel, flush=True)
        entries.append({'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'title': ntitle, 'error': 'download_failed'})
        continue
    time.sleep(0.6)
    local_sha1 = sha1_file(dest)
    pinfo = ffprobe_info(dest)
    rec = {
        'file': f'assets/motion/2026-12-01/{rel}', 'story': story, 'kind': kind, 'role': role,
        'source_kind': 'wikimedia', 'title': ntitle, 'page': ii['descriptionurl'], 'url': url,
        'mime': ii['mime'], 'width': pinfo['width'], 'height': pinfo['height'], 'bytes': pinfo['bytes'],
        'sha1': local_sha1, 'sha256': sha256_file(dest),
        'license': (meta.get('LicenseShortName') or {}).get('value'),
        'license_url': (meta.get('LicenseUrl') or {}).get('value'),
        'artist_html': (meta.get('Artist') or {}).get('value'),
        'credit_html': (meta.get('Credit') or {}).get('value'),
        'probe': pinfo,
    }
    print(f"  OK {rel}: {pinfo['width']}x{pinfo['height']} dur={pinfo['duration']}s ({rec['license']})", flush=True)
    entries.append(rec)

# 5. Cross-cycle and intra-cycle hash collision checks
prior = json.loads((C / 'prior_media_hashes.json').read_text()) if (C / 'prior_media_hashes.json').exists() else {}
prior_collisions = [e['file'] for e in entries if e.get('sha256') in prior]
seen = {}
intra_collisions = []
for e in entries:
    h = e.get('sha256')
    if not h:
        continue
    if h in seen:
        intra_collisions.append((seen[h], e['file']))
    else:
        seen[h] = e['file']

out = {
    'cycle': '2026-12-01',
    'status': 'downloaded-for-audit',
    'prior_cycle_hash_collisions': prior_collisions,
    'intra_cycle_hash_collisions': intra_collisions,
    'assets': entries,
}
(C / 'media_metadata.json').write_text(json.dumps(out, indent=2, ensure_ascii=False) + '\n')
errs = [e['file'] for e in entries if 'error' in e]
print(f'DONE. Total={len(entries)}, Errors={len(errs)}, PriorCollisions={len(prior_collisions)}, IntraCollisions={len(intra_collisions)}')
if errs:
    print('ERRORS:', errs)
