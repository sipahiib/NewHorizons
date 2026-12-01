#!/usr/bin/env python3
"""Deep probe of canonical primary pages + targeted NASA & Wikimedia media catalogs for 2026-12-01."""
import base64, json, re, urllib.parse, urllib.request
from pathlib import Path

C = Path(__file__).resolve().parent
HEADERS = {'User-Agent': 'NewHorizonsEditorial/1.0 (editorial-research@newhorizons.local) curl/8.0'}

def get_text(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', errors='replace'), r.geturl()

def get_json(url, timeout=20):
    txt, u = get_text(url, timeout=timeout)
    return json.loads(txt), u

def strip_html(html):
    html = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<style[^>]*>.*?</style>', ' ', html, flags=re.S | re.I)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()

res = {'pages': {}, 'nasa': {}, 'wm': {}}

# 1. Inspect CIRG statement link from cirg.org
try:
    cirg_html, _ = get_text('https://cirg.org/')
    cirg_links = re.findall(r'href=["\']([^"\']+)["\']', cirg_html)
    res['cirg_links'] = cirg_links
    for l in cirg_links:
        if 'statement' in l.lower() or 'anthropic' in l.lower() or 'lattice' in l.lower():
            full = urllib.parse.urljoin('https://cirg.org/', l)
            txt, fu = get_text(full)
            res['pages']['cirg_statement'] = {'url': fu, 'text': strip_html(txt)[:5000]}
except Exception as e:
    res['cirg_error'] = str(e)

# 2. Fetch NTT 2026 newsrelease list and follow 1 Dec 2026 Open APN link
try:
    ntt_html, _ = get_text('https://group.ntt/en/newsrelease/2026/')
    ntt_links = re.findall(r'href=["\']([^"\']*2026/12/[^"\']*)["\']', ntt_html)
    res['ntt_dec_links'] = list(dict.fromkeys(ntt_links))
    for l in res['ntt_dec_links'][:3]:
        full = urllib.parse.urljoin('https://group.ntt/en/newsrelease/2026/', l)
        txt, fu = get_text(full)
        res['pages']['ntt_' + Path(l).stem] = {'url': fu, 'text': strip_html(txt)[:4500]}
except Exception as e:
    res['ntt_error'] = str(e)

# 3. Fetch NEC press index (root press)
try:
    nec_html, _ = get_text('https://www.nec.com/en/press/index.html')
    nec_links = re.findall(r'href=["\']([^"\']*202612[^"\']*|[^"\']*2026/12[^"\']*)["\']', nec_html)
    res['nec_dec_links'] = list(dict.fromkeys(nec_links))
    for l in res['nec_dec_links'][:4]:
        full = urllib.parse.urljoin('https://www.nec.com/en/press/index.html', l)
        txt, fu = get_text(full)
        clean = strip_html(txt)
        if 'photonic' in clean.lower() or 'apn' in clean.lower() or '1finity' in clean.lower():
            res['pages']['nec_apn'] = {'url': fu, 'text': clean[:4500]}
except Exception as e:
    res['nec_error'] = str(e)

# 4. Fetch NASA M1 primary articles
for k, u in [
    ('nasa_ng25_launch', 'https://www.nasa.gov/news-release/nasa-science-cargo-launch-aboard-northrop-grumman-crs-25/'),
    ('nasa_ng25_capture', 'https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-cargo-craft-captured-with-robotic-arm/'),
    ('nasa_ng25_installed', 'https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-installed-on-station-for-cargo-operations/'),
    ('nasa_terra_earthdata', 'https://www.earthdata.nasa.gov/news/nasa-terra-mission-end-science-data-collection'),
    ('nasa_terra_science_blog', 'https://science.nasa.gov/earth/nasa-terra-satellite/'),
]:
    try:
        html, fu = get_text(u)
        imgs = [i for i in dict.fromkeys(re.findall(r'https://www\.nasa\.gov/wp-content/uploads/[^\s"\'<>?]+', html)) if i.lower().endswith(('.jpg', '.jpeg', '.png'))]
        res['pages'][k] = {'url': fu, 'text': strip_html(html)[:4500], 'images': imgs[:15]}
    except Exception as e:
        res['pages'][k] = {'url': u, 'error': str(e)}

# 5. Decode Anthropic GitHub README & license
try:
    readme_j, _ = get_json('https://api.github.com/repos/anthropics/formal-math/readme')
    res['anthropic_readme'] = base64.b64decode(readme_j['content']).decode('utf-8', errors='replace')
    contents_j, _ = get_json('https://api.github.com/repos/anthropics/formal-math/contents')
    res['anthropic_contents'] = [x['name'] for x in contents_j]
    repo_j, _ = get_json('https://api.github.com/repos/anthropics/formal-math')
    res['anthropic_license'] = repo_j.get('license')
except Exception as e:
    res['anthropic_error'] = str(e)

# 6. Targeted NASA Images API searches (M1 recent CRS-25 / Cygnus / plant growth / biotech + R2 Terra / MODIS / FIRMS)
for key, q, mtype in [
    ('m1_crs25_all', 'CRS-25 OR NG-25 OR Cygnus XL', 'image'),
    ('m1_crs25_vid', 'CRS-25 OR NG-25 OR Cygnus XL', 'video'),
    ('m1_plant_vid', 'Veggie OR plant growth International Space Station', 'video'),
    ('m1_plant_img', 'Advanced Plant Habitat OR Veggie International Space Station', 'image'),
    ('m1_biotech_img', 'cancer OR brain OR tissue International Space Station research', 'image'),
    ('r2_terra_launch_vid', 'Terra launch', 'video'),
    ('r2_terra_spacecraft_img', 'Terra spacecraft Earth Observing System', 'image'),
    ('r2_modis_smoke_img', 'MODIS wildfire smoke Terra', 'image'),
    ('r2_viirs_noaa20_img', 'VIIRS NOAA-20 OR Suomi NPP wildfire', 'image'),
    ('r2_terra_all_vid', 'Terra Earth satellite', 'video'),
]:
    try:
        u = 'https://images-api.nasa.gov/search?' + urllib.parse.urlencode({'q': q, 'media_type': mtype, 'page_size': 10})
        data, _ = get_json(u)
        res['nasa'][key] = [
            {
                'nasa_id': (it['data'][0]).get('nasa_id'),
                'date': ((it['data'][0]).get('date_created') or '')[:10],
                'title': (it['data'][0]).get('title'),
                'desc': ((it['data'][0]).get('description') or '')[:200],
            }
            for it in data.get('collection', {}).get('items', [])[:8]
        ]
    except Exception as e:
        res['nasa'][key] = {'error': str(e)}

# 7. Targeted Wikimedia searches (images with filetype:bitmap and videos with filetype:video)
for key, q in [
    ('m3_fiber_img', 'fiber optic cable network filetype:bitmap'),
    ('m3_datacenter_img', 'data center server rack optical fiber filetype:bitmap'),
    ('m3_tokyo_img', 'Tokyo skyline telecommunications tower Japan filetype:bitmap'),
    ('m3_japan_city_vid', 'Tokyo Japan city night OR skyline filetype:video'),
    ('m3_optical_switch_img', 'optical transceiver OR SFP OR patch panel fiber filetype:bitmap'),
    ('r1_lattice_img', 'lattice cryptography OR 3D lattice grid filetype:bitmap'),
    ('r1_datacenter_vid', 'server room OR supercomputer OR mainframe filetype:video'),
    ('r2_terra_wm_img', 'Terra satellite NASA OR MODIS fire filetype:bitmap'),
    ('r2_terra_wm_vid', 'MODIS OR Terra satellite NASA filetype:video'),
    ('r2_firms_img', 'NASA FIRMS wildfire map OR MODIS fire map filetype:bitmap'),
]:
    try:
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
            'action': 'query', 'list': 'search', 'srnamespace': '6', 'srlimit': '10', 'srsearch': q, 'format': 'json'
        })
        data, _ = get_json(u)
        res['wm'][key] = [x['title'] for x in data.get('query', {}).get('search', [])]
    except Exception as e:
        res['wm'][key] = {'error': str(e)}

(C / 'deep_probe.json').write_text(json.dumps(res, indent=2, ensure_ascii=False))
print('Deep probe done.')
print('CIRG links:', res.get('cirg_links'))
print('NTT dec links:', res.get('ntt_dec_links'))
print('NEC dec links:', res.get('nec_dec_links'))
print('Anthropic contents:', res.get('anthropic_contents'), 'license:', res.get('anthropic_license'))
for k, v in res['pages'].items():
    print('  PAGE', k, '->', 'ERR:' + v['error'] if 'error' in v else f"OK ({len(v['text'])} chars, {len(v.get('images', []))} imgs) {v['url']}")
