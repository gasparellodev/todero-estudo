from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from statistics import mean
import hashlib
import json
import subprocess
import tempfile
import re

c = Path(__file__).parent
targets = json.loads((c / 'alvos-B.json').read_text())
scale = 'scale=20:20:flags=area,format=gray'
variants = [
    scale,
    'crop=iw:ih*0.72:0:ih*0.14,' + scale,
    'crop=iw*0.75:ih:iw*0.125:0,' + scale,
    'crop=iw*0.72:ih*0.72:iw*0.14:ih*0.14,' + scale,
    'crop=iw:ih*0.52:0:ih*0.24,' + scale,
]

def run(args):
    return subprocess.run(args, capture_output=True, check=False).stdout

def frames(path, filters, rate, limit):
    result = run(['ffmpeg', '-nostdin', '-v','error','-threads','1','-filter_threads','1','-i',str(path),
                  '-t',str(limit),'-vf',f'fps={rate},{filters}','-pix_fmt','gray','-f','rawvideo','-'])
    return [result[i:i + 400] for i in range(0,len(result),400) if len(result[i:i+400])==400]

def webpframes(path):
    info = run(['webpmux','-info',str(path)]).decode()
    match = re.search(r'Number of frames: (\d+)', info)
    if not match:
        return []
    rows = []
    with tempfile.TemporaryDirectory() as td:
        for i in sorted({1, *(round(1 + (int(match[1])-1)*x/35) for x in range(36))}):
            frame=Path(td)/'frame.webp'
            run(['webpmux','-get','frame',str(i),str(path),'-o',str(frame)])
            raw = run(['ffmpeg','-nostdin','-v','error','-i',str(frame),'-vf',scale,'-frames:v','1','-f','rawvideo','-'])
            if len(raw)==400:
                rows.append(raw)
    return rows

def signature(frame):
    shift = mean(frame)
    amplitude = mean(abs(v-shift) for v in frame)
    return tuple((v-shift)/max(amplitude,13) for v in frame)

def differences(page_frames, ad_frames):
    page_seq=[signature(a) for a in page_frames]
    candidates=[]
    for i,p in enumerate(page_seq):
        best = min(((mean(abs(a-b) for a,b in zip(p, f)),j) for j,f in enumerate(ad_frames)), default=(9,0))
        candidates.append((round(best[0],3),i,best[1]))
    return sorted(candidates)[:12]

def job(target):
    d = json.loads((c/f"b-{target['slug']}.json").read_text())
    medias = [(m['file'], Path(d['folder'])/m['file']) for m in d['material'] if m.get('file')]
    ads = [(ad['id'],Path(ad['file'])) for ad in target['ads'] if ad.get('kind')=='.mp4']
    if not medias or not ads:
        return target['slug'], []
    output = []
    for file,path in medias:
        page_frames=webpframes(path) if path.suffix=='.webp' else frames(path,scale,3,45)
        for adid,adpath in ads:
            exact=hashlib.sha256(path.read_bytes()).digest()==hashlib.sha256(adpath.read_bytes()).digest()
            by_crop=[]
            for var in variants:
                ad_frames=[signature(x) for x in frames(adpath,var,3,190)]
                by_crop.append(differences(page_frames,ad_frames))
            output.append(dict(media=file,ad=adid,exact=exact,frames=len(page_frames),crops=by_crop))
    return target['slug'], output

with ThreadPoolExecutor(max_workers=4) as pool:
    results=dict(pool.map(job,targets))
(c/'comparacao-B.json').write_text(json.dumps(results,indent=2))
for prod, comparisons in results.items():
    for m in comparisons:
        scores=[(crop[0] if crop else (9,0,0)) for crop in m['crops']]
        print(prod,m['media'],m['ad'],m['frames'],min(scores))
