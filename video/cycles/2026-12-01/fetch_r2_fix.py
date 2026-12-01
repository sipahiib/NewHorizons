#!/usr/bin/env python3
"""Fetch clean caption-free direct NASA Terra MODIS replacement still for R2-05."""
import hashlib, json, subprocess, urllib.parse, urllib.request
from pathlib import Path

C = Path(__file__).resolve().parent
ROOT = C.parents[2]
HEADERS = {'User-Agent': 'NewHorizonsEditorial/1.0 (editorial-research@newhorizons.local) curl/8.0'}

title = 'File:Caldor Fire Burn Scar (MODIS 2021-09-02).jpg'
params = {'action': 'query', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|size|sha1|mime|extmetadata', 'format': 'json'}
req = urllib.request.Request('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params), headers=HEADERS)
wdata = json.load(urllib.request.urlopen(req, timeout=25))
page = next(iter(wdata['query']['pages'].values()))
ii = page['imageinfo'][0]
meta = ii.get('extmetadata') or {}
dest = ROOT / 'assets/motion/2026-12-01/r2/r2-s06-modis-caldor.jpg'
subprocess.run(['curl', '--fail', '--location', '--silent', '--show-error', '-A', HEADERS['User-Agent'], '-o', str(dest), ii['url']], check=True)

res = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(dest)], capture_output=True, text=True, check=True)
v = next(s for s in json.loads(res.stdout)['streams'] if s.get('codec_type') == 'video')
sha256 = hashlib.sha256(dest.read_bytes()).hexdigest()
prior = json.loads((C / 'prior_media_hashes.json').read_text())
assert sha256 not in prior, 'Prior collision!'

rec = {
    'file': 'assets/motion/2026-12-01/r2/r2-s06-modis-caldor.jpg',
    'story': 'R2', 'kind': 'still', 'role': 'direct', 'source_kind': 'wikimedia',
    'title': page['title'], 'page': ii['descriptionurl'], 'url': ii['url'],
    'mime': ii['mime'], 'width': v['width'], 'height': v['height'], 'bytes': dest.stat().st_size,
    'sha1': hashlib.sha1(dest.read_bytes()).hexdigest(), 'sha256': sha256,
    'license': (meta.get('LicenseShortName') or {}).get('value'),
    'license_url': (meta.get('LicenseUrl') or {}).get('value'),
    'artist_html': (meta.get('Artist') or {}).get('value'),
    'credit_html': (meta.get('Credit') or {}).get('value'),
    'probe': {'width': v['width'], 'height': v['height'], 'codec': v['codec_name'], 'duration': 0.04, 'bytes': dest.stat().st_size},
}

mm = json.loads((C / 'media_metadata.json').read_text())
mm['assets'] = [a for a in mm['assets'] if a['file'] != rec['file']] + [rec]
(C / 'media_metadata.json').write_text(json.dumps(mm, indent=2, ensure_ascii=False) + '\n')
print('Downloaded replacement:', rec['file'], f"{rec['width']}x{rec['height']}", rec['license'], rec['sha256'][:12])
