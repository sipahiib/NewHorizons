#!/usr/bin/env python3
"""Pin canonical primary URLs, verify key facts, and search NASA + Wikimedia media catalogs for 2026-12-01."""
import hashlib, json, re, urllib.parse, urllib.request
from pathlib import Path

C = Path(__file__).resolve().parent
ROOT = C.parents[2]
HEADERS = {'User-Agent': 'NewHorizonsEditorial/1.0 (editorial-research@newhorizons.local) curl/8.0'}

def get_json(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode('utf-8', errors='replace')), r.geturl()

def get_text(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', errors='replace'), r.geturl()

def strip_html(html):
    html = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<style[^>]*>.*?</style>', ' ', html, flags=re.S | re.I)
    txt = re.sub(r'<[^>]+>', ' ', html)
    return re.sub(r'\s+', ' ', txt).strip()

out = {'primary_checks': {}, 'nasa_media': {}, 'wikimedia_media': {}, 'prior_hashes_count': 0}

# 1. Scan prior media hashes for zero-reuse check
prior_hashes = {}
for base in [ROOT / 'assets/motion', ROOT / 'build/video']:
    if not base.exists():
        continue
    for p in base.rglob('*'):
        if p.is_file() and '2026-12-01' not in str(p) and p.suffix.lower() in {'.jpg', '.jpeg', '.png', '.mp4', '.webm', '.mov', '.tif', '.tiff'}:
            if p.stat().st_size > 1024:
                h = hashlib.sha256(p.read_bytes()).hexdigest()
                prior_hashes[h] = str(p.relative_to(ROOT))
out['prior_hashes_count'] = len(prior_hashes)
(C / 'prior_media_hashes.json').write_text(json.dumps(prior_hashes, indent=2))

# 2. Primary source probes
primary_urls = {
    'nasa_iss_blog_feed': 'https://www.nasa.gov/blogs/spacestation/feed/',
    'nasa_press_feed': 'https://www.nasa.gov/news-release/feed/',
    'nasa_terra_news': 'https://science.nasa.gov/mission/terra/',
    'earthdata_news': 'https://www.earthdata.nasa.gov/news',
    'anthropic_github_repo': 'https://api.github.com/repos/anthropics/formal-math',
    'anthropic_github_readme': 'https://api.github.com/repos/anthropics/formal-math/readme',
    'anthropic_github_contents': 'https://api.github.com/repos/anthropics/formal-math/contents',
    'cirg_home': 'https://cirg.org/',
    'ntt_press_2026': 'https://group.ntt/en/newsrelease/2026/',
    'nec_press_2026': 'https://www.nec.com/en/press/202612/index.html',
    'nist_fips203': 'https://csrc.nist.gov/pubs/fips/203/final',
    'nist_fips204': 'https://csrc.nist.gov/pubs/fips/204/final',
}
for k, url in primary_urls.items():
    try:
        txt, final_url = get_text(url, timeout=20)
        if url.startswith('https://api.github.com'):
            out['primary_checks'][k] = {'url': final_url, 'status': 'ok', 'json_preview': txt[:2500]}
        else:
            clean = strip_html(txt)
            # extract links matching keywords
            links = re.findall(r'https?://[^\s"\'<>]+', txt)
            interesting = [l for l in dict.fromkeys(links) if any(w in l.lower() for w in ['cygnus', 'ng-25', 'crs-25', 'lovell', 'ohalo', 'terra', 'modis', 'apn', 'photonic', '20261201', '2026/12', '2026/11', 'lattice', 'cirg', 'fips'])][:25]
            out['primary_checks'][k] = {'url': final_url, 'status': 'ok', 'text_preview': clean[:2200], 'links': interesting}
    except Exception as e:
        out['primary_checks'][k] = {'url': url, 'status': 'error', 'error': str(e)}

# 3. Search NASA Images & Video API
nasa_queries = [
    ('m1_cygnus_video', 'Cygnus International Space Station capture', 'video'),
    ('m1_cygnus_image', 'Cygnus Northrop Grumman Canadarm2', 'image'),
    ('m1_ohalo_plant', 'Ohalo plant growth International Space Station', 'image'),
    ('m1_iss_lab_video', 'International Space Station science experiment astronauts', 'video'),
    ('m1_falcon9_video', 'Falcon 9 launch Cape Canaveral', 'video'),
    ('r2_terra_video', 'Terra satellite MODIS', 'video'),
    ('r2_terra_image', 'Terra satellite MODIS Earth', 'image'),
    ('r2_modis_fire_video', 'MODIS wildfire smoke Terra', 'video'),
    ('r2_blue_marble', 'Terra MODIS Blue Marble', 'image'),
]
for key, q, mtype in nasa_queries:
    try:
        u = 'https://images-api.nasa.gov/search?' + urllib.parse.urlencode({'q': q, 'media_type': mtype, 'page_size': 12})
        data, _ = get_json(u, timeout=20)
        items = []
        for it in data.get('collection', {}).get('items', [])[:10]:
            d = (it.get('data') or [{}])[0]
            items.append({
                'nasa_id': d.get('nasa_id'),
                'title': d.get('title'),
                'date_created': d.get('date_created'),
                'center': d.get('center'),
                'description': (d.get('description') or '')[:260],
                'href': it.get('href'),
            })
        out['nasa_media'][key] = items
    except Exception as e:
        out['nasa_media'][key] = {'error': str(e)}

# 4. Search Wikimedia Commons for M3 (optical fiber, telecom, Japan infrastructure) & R1-A (quantum computer, server room, lattice)
wm_queries = [
    ('m3_fiber_video', 'optical fiber OR "fiber optic" filetype:video'),
    ('m3_fiber_image', 'optical fiber cable telecom network'),
    ('m3_datacenter_video', 'data center OR server room filetype:video'),
    ('m3_tokyo_video', 'Tokyo skyline OR telecom tower Japan filetype:video'),
    ('m3_japan_infra_image', 'NTT OR Tokyo fiber optic OR telecom tower'),
    ('r1_quantum_image', 'quantum computer dilution refrigerator'),
    ('r1_quantum_video', 'quantum computer OR supercomputer filetype:video'),
    ('r1_security_video', 'server rack OR cybersecurity OR cryptography filetype:video'),
    ('r2_sentinel3_image', 'Sentinel-3 OR NOAA-20 satellite Earth'),
]
for key, q in wm_queries:
    try:
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
            'action': 'query', 'list': 'search', 'srnamespace': '6', 'srlimit': '10', 'srsearch': q, 'format': 'json'
        })
        data, _ = get_json(u, timeout=20)
        out['wikimedia_media'][key] = [x['title'] for x in data.get('query', {}).get('search', [])]
    except Exception as e:
        out['wikimedia_media'][key] = {'error': str(e)}

(C / 'source_and_media_probe.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
print('Probe complete. Prior media hashes:', out['prior_hashes_count'])
for k, v in out['primary_checks'].items():
    print('  PRIMARY', k, '->', v['status'], v.get('url', '')[:80], 'links:', len(v.get('links', [])))
for k, v in out['nasa_media'].items():
    print('  NASA', k, '->', len(v) if isinstance(v, list) else v)
for k, v in out['wikimedia_media'].items():
    print('  WM', k, '->', len(v) if isinstance(v, list) else v)
