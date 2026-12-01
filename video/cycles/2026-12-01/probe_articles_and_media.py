#!/usr/bin/env python3
"""Fetch clean <main>/<article> bodies of primary sources and search remaining media catalogs for 2026-12-01."""
import base64, json, re, urllib.parse, urllib.request
from pathlib import Path

C = Path(__file__).resolve().parent
HEADERS = {'User-Agent': 'NewHorizonsEditorial/1.0 (editorial-research@newhorizons.local) curl/8.0'}

def get_text(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', errors='replace'), r.geturl()

def get_json(url, timeout=20):
    t, u = get_text(url, timeout=timeout)
    return json.loads(t), u

def extract_body(html):
    m = re.search(r'<main[^>]*>(.*?)</main>', html, flags=re.S | re.I) or re.search(r'<article[^>]*>(.*?)</article>', html, flags=re.S | re.I)
    chunk = m.group(1) if m else html
    chunk = re.sub(r'<script[^>]*>.*?</script>', ' ', chunk, flags=re.S | re.I)
    chunk = re.sub(r'<style[^>]*>.*?</style>', ' ', chunk, flags=re.S | re.I)
    imgs = [i for i in dict.fromkeys(re.findall(r'https?://[^\s"\'<>?]+\.(?:jpg|jpeg|png|webp)', chunk, flags=re.I))]
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', chunk)).strip()
    return txt, imgs

out = {'articles': {}, 'terra_wp': [], 'anthropic_lattices': {}, 'wm_extra': {}, 'nasa_extra': {}}

# 1. Clean article bodies
for k, u in [
    ('nasa_ng25_launch', 'https://www.nasa.gov/news-release/nasa-science-cargo-launch-aboard-northrop-grumman-crs-25/'),
    ('nasa_ng25_capture', 'https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-cargo-craft-captured-with-robotic-arm/'),
    ('nasa_ng25_installed', 'https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-installed-on-station-for-cargo-operations/'),
    ('ntt_apn', 'https://group.ntt/en/newsrelease/2026/12/01/261201a.html'),
    ('cirg_stmt1', 'https://cirg.org/statements/1/'),
    ('terra_home', 'https://terra.nasa.gov/'),
]:
    try:
        html, fu = get_text(u)
        txt, imgs = extract_body(html)
        out['articles'][k] = {'url': fu, 'text': txt[:6500], 'images': imgs[:15]}
    except Exception as e:
        out['articles'][k] = {'url': u, 'error': str(e)}

# 2. Find NASA Terra end-of-science canonical post via WP REST API on science.nasa.gov & www.nasa.gov
for api in [
    'https://science.nasa.gov/wp-json/wp/v2/posts?search=Terra+December+2026&per_page=5',
    'https://science.nasa.gov/wp-json/wp/v2/search?search=Terra+science+data+collection&per_page=5',
    'https://www.nasa.gov/wp-json/wp/v2/search?search=Terra+December+2026&per_page=5',
    'https://www.nasa.gov/wp-json/wp/v2/search?search=Ohalo+CRS-25&per_page=5',
]:
    try:
        data, _ = get_json(api)
        out['terra_wp'].append({'api': api, 'hits': [{'title': x.get('title'), 'url': x.get('url') or x.get('link')} for x in data]})
    except Exception as e:
        out['terra_wp'].append({'api': api, 'error': str(e)})

# 3. Anthropic lattices folder README and papers
try:
    lat_c, _ = get_json('https://api.github.com/repos/anthropics/formal-math/contents/lattices')
    out['anthropic_lattices']['files'] = [x['name'] for x in lat_c]
    try:
        lr, _ = get_json('https://api.github.com/repos/anthropics/formal-math/contents/lattices/README.md')
        out['anthropic_lattices']['readme'] = base64.b64decode(lr['content']).decode('utf-8', errors='replace')[:4000]
    except Exception as e:
        out['anthropic_lattices']['readme_err'] = str(e)
    try:
        lp, _ = get_json('https://api.github.com/repos/anthropics/formal-math/contents/lattices/papers')
        out['anthropic_lattices']['papers'] = [x['name'] for x in lp]
    except Exception as e:
        out['anthropic_lattices']['papers_err'] = str(e)
except Exception as e:
    out['anthropic_lattices']['error'] = str(e)

# 4. Extra Wikimedia Commons searches for M3 (Japan telecom/Tokyo/fiber/servers) & R2 (Terra satellite photo/launch)
for k, q in [
    ('m3_fiber_photo', 'Fiber optic light OR optical fiber cable filetype:bitmap'),
    ('m3_server_photo', 'Server room OR data center rack filetype:bitmap'),
    ('m3_tokyo_photo', 'Tokyo Tower OR Tokyo skyline night filetype:bitmap'),
    ('m3_ntt_photo', 'NTT Docomo Yoyogi OR NTT building Tokyo filetype:bitmap'),
    ('m3_tokyo_vid', 'Tokyo filetype:video'),
    ('m3_network_vid', 'network OR server OR ethernet OR laser filetype:video'),
    ('r1_crypto_img', 'NIST cryptography OR post-quantum OR lattice filetype:bitmap'),
    ('r2_terra_sat_img', 'Terra spacecraft OR EOS AM-1 OR Terra launch filetype:bitmap'),
    ('r2_terra_launch_wm_vid', 'Atlas IIAS OR Terra launch OR MODIS filetype:video'),
    ('r2_noaa20_img', 'NOAA-20 OR VIIRS satellite filetype:bitmap'),
]:
    try:
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
            'action': 'query', 'list': 'search', 'srnamespace': '6', 'srlimit': '12', 'srsearch': q, 'format': 'json'
        })
        data, _ = get_json(u)
        out['wm_extra'][k] = [x['title'] for x in data.get('query', {}).get('search', [])]
    except Exception as e:
        out['wm_extra'][k] = {'error': str(e)}

# 5. Extra NASA Images API searches (Terra spacecraft, ISS science videos, Falcon 9 launch, Ohalo)
for k, q, mt in [
    ('m1_iss_earth_vid', 'International Space Station Earth orbit 4K', 'video'),
    ('m1_iss_science_img', 'International Space Station astronaut science experiment glovebox', 'image'),
    ('r2_terra_sat', 'Terra spacecraft', 'image'),
    ('r2_modis_vid', 'MODIS Earth', 'video'),
]:
    try:
        u = 'https://images-api.nasa.gov/search?' + urllib.parse.urlencode({'q': q, 'media_type': mt, 'page_size': 10})
        data, _ = get_json(u)
        out['nasa_extra'][k] = [
            {'nasa_id': it['data'][0].get('nasa_id'), 'date': (it['data'][0].get('date_created') or '')[:10], 'title': it['data'][0].get('title')}
            for it in data.get('collection', {}).get('items', [])[:8]
        ]
    except Exception as e:
        out['nasa_extra'][k] = {'error': str(e)}

(C / 'articles_and_extra_media.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
print('Done.')
for k, v in out['articles'].items():
    print('  ART', k, '->', 'ERR:'+v['error'] if 'error' in v else f"OK {len(v['text'])} chars, {len(v['images'])} imgs")
print('  TERRA WP:', json.dumps(out['terra_wp'])[:500])
print('  ANTHROPIC LATTICES:', out['anthropic_lattices'].get('files'), out['anthropic_lattices'].get('papers'))
