#!/usr/bin/env python3
"""Fetch final primary pages (CRS-25 overview, Terra Nov 17 post, NTT body) and resolve NASA/Wikimedia download metadata."""
import json, re, urllib.parse, urllib.request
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

def clean_body(html):
    html = re.sub(r'<header[^>]*>.*?</header>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<nav[^>]*>.*?</nav>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<footer[^>]*>.*?</footer>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<style[^>]*>.*?</style>', ' ', html, flags=re.S | re.I)
    imgs = [i for i in dict.fromkeys(re.findall(r'https?://[^\s"\'<>?]+\.(?:jpg|jpeg|png)', html, flags=re.I))]
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()
    return txt, imgs

out = {'pages': {}, 'nasa_assets': {}, 'wm_info': {}, 'wm_extra_m3_vids': []}

# 1. Final primary pages
for k, u in [
    ('nasa_crs25_overview', 'https://www.nasa.gov/missions/station/nasas-northrop-grumman-crs-25-mission-overview/'),
    ('nasa_terra_nov17', 'https://science.nasa.gov/blogs/science-news/2026/11/17/nasas-terra-mission-to-end/'),
    ('ntt_apn_body', 'https://group.ntt/en/newsrelease/2026/12/01/261201a.html'),
]:
    try:
        html, fu = get_text(u)
        txt, imgs = clean_body(html)
        out['pages'][k] = {'url': fu, 'text': txt[:9000], 'images': imgs[:25]}
    except Exception as e:
        out['pages'][k] = {'url': u, 'error': str(e)}

# 2. Search Wikimedia for extra M3 real Japan/telecom/network videos
for q in ['Japan train OR Shinkansen OR Tokyo night filetype:video', 'server OR fiber OR telecom OR laser optics filetype:video']:
    try:
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
            'action': 'query', 'list': 'search', 'srnamespace': '6', 'srlimit': '12', 'srsearch': q, 'format': 'json'
        })
        data, _ = get_json(u)
        out['wm_extra_m3_vids'].extend([x['title'] for x in data.get('query', {}).get('search', [])])
    except Exception as e:
        out['wm_extra_m3_vids'].append(f'ERR:{e}')

# 3. Resolve NASA asset.json URLs for candidate M1 + R2 NASA IDs
nasa_ids = [
    # M1 videos
    'KSC-20260515-MH-SPX01-0001-SpaceX_CRS_34_Launch_SLC_40-M21111',
    'iss063m262790744_NG_Cygnus_14_Rendezvous_and_Capture_201005',
    'iss063m262791129_NG_Cygnus_14_Installation_201005',
    'iss061m263080744_2019_1104_Cygnus_NG-12_Capture',
    'jsc2025m000038-NASA_Astronaut_Jonny_Kim_Advances_Research_Aboard_Space_Station_social',
    'KSC-20250806-MH-NAS01-0001-Veg_03J_Aboard_ISS_iss064m120041018-M15939',
    'jsc2023m000162_SCIENCETASIA FINAL_v07_HighQuality_1080_MP4',
    # M1 stills
    'iss071e418235',
    'iss071e439629',
    'KSC-20161117-PH_SWW01_0024',
    'iss023e030740',
    # R2 videos & stills
    'GSFC_20171011_Satellite_m12742_Wildfires',
    'GSFC_20180605_MODIS_m12819_EarthData',
    'GSFC_20171208_Archive_e002131',
    'PIA22836',
]
for nid in nasa_ids:
    try:
        u = f'https://images-api.nasa.gov/asset/{urllib.parse.quote(nid)}'
        data, _ = get_json(u)
        hrefs = [x['href'] for x in data.get('collection', {}).get('items', [])]
        # pick best mp4 or orig jpg/png
        out['nasa_assets'][nid] = [h for h in hrefs if any(h.lower().endswith(ext) for ext in ('.mp4', '.jpg', '.png')) and '~thumb' not in h.lower()][:6]
    except Exception as e:
        out['nasa_assets'][nid] = {'error': str(e)}

# 4. Query Wikimedia imageinfo + licenses for all candidate WM files
wm_titles = [
    # M3 stills
    'File:NTT Docomo Yoyogi Building 5.jpg',
    'File:Fiber optic illuminated.jpg',
    'File:Fiber patch panel (14072890962).jpg',
    'File:Rear of rack at NERSC data center - closeup.jpg',
    'File:Tokyo Tower, Minato City.jpg',
    'File:Data Center Fish Eye View (noirlab-racks-155).jpg',
    # M3 videos
    'File:Shibuya Crossing, Tokyo, Japan (video).webm',
    'File:Fiber Optic Filament Tips (Free to Use Stock Video Footage).webm',
    'File:Fiber optic cables — How they work.webm',
    'File:Data Center Tour & Technical Deep Dive into the Power, Data and Cooling Infrastructure!.webm',
    'File:One minute laser-fiber alignment procedure (for optogenetics).webm',
    'File:Laser LY-RGBW01 presets in smoke PC291932.webm',
    # R1 videos & stills
    'File:The next big leap in cryptography – NIST’s post-quantum cryptography standards.webm',
    'File:The IBM Research Zurich lab- where NIST-selected post-quantum cryptography algorithms were developed.webm',
    'File:The 100,000 Qubit Quantum-Centric Supercomputer of 2033.webm',
    'File:Dilution Fridge with Quantum Processors Enclosed 008 8K.png',
    'File:IBM Quantum System One.jpg',
    'File:Padlock with lattice background.png',
    'File:16X16 hexagonal lattice.png',
    'File:Cryogenic Coaxial Cables and Cryogenic Flex Cables with Dispersive Background.png',
    # R2 videos & stills
    'File:Worldview- True color imagery from Terra satellite (SVS5260 - travel D002 stage1 Main01 WorldView truecolor 1920x1080).webm',
    'File:Released to Public Terra Launch (NASA) (446809948).jpg',
    'File:Heavy Smoke over Canada (MODIS 2025-07-14).jpg',
    'File:Fires in Florida (MODIS 2026-06-19).jpg',
    'File:FIRMS 2023-06-03(@-77.9,48.7,7z).jpg',
    'File:First Light Image from NOAA-20 VIIRS Captures Thomas Fire (NESDIS 2017-12-14).jpg',
    'File:2020-02-22, Sentinel-3 OLCI, True color.jpg',
    'File:MODIS and VIIRS images of Northeastern US (SVS31239 - terra modis true color 20230801 1600).png',
]
params = {
    'action': 'query', 'titles': '|'.join(wm_titles), 'prop': 'imageinfo',
    'iiprop': 'url|size|mime|extmetadata', 'format': 'json'
}
try:
    data, _ = get_json('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params), timeout=25)
    for p in data.get('query', {}).get('pages', {}).values():
        if 'imageinfo' in p:
            ii = p['imageinfo'][0]
            m = ii.get('extmetadata') or {}
            out['wm_info'][p['title']] = {
                'url': ii.get('url'), 'page': ii.get('descriptionurl'),
                'w': ii.get('width'), 'h': ii.get('height'), 'size': ii.get('size'), 'mime': ii.get('mime'),
                'license': (m.get('LicenseShortName') or {}).get('value'),
                'license_url': (m.get('LicenseUrl') or {}).get('value'),
            }
        else:
            out['wm_info'][p.get('title', '?')] = {'error': 'missing'}
except Exception as e:
    out['wm_info'] = {'error': str(e)}

(C / 'final_probe.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
print('Final probe done. Pages:', {k: ('ERR' if 'error' in v else len(v['text'])) for k, v in out['pages'].items()})
print('NASA assets resolved:', sum(1 for v in out['nasa_assets'].values() if isinstance(v, list) and v), '/', len(nasa_ids))
print('WM resolved:', sum(1 for v in out['wm_info'].values() if isinstance(v, dict) and 'url' in v), '/', len(wm_titles))
