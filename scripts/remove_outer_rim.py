#!/usr/bin/env python3
"""Remove the outer rim from current SVG masters and regenerate PNGs."""
from pathlib import Path
import re, io, json
from concurrent.futures import ProcessPoolExecutor
import cairosvg
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'app/src/main/res/drawable-nodpi'
FOLDERS=[*(f'refined_v{i}' for i in range(1,7)),*(f'round{i}' for i in range(11,17))]
def clean(path):
    xml=path.read_text()
    updated=re.sub(r'<linearGradient id="rim"[^>]*>.*?</linearGradient>', '', xml, flags=re.S)
    updated=re.sub(r'<path\b[^>]*stroke="url\(#rim\)"[^>]*/>', '', updated)
    updated=updated.replace('stop-opacity=".25"','stop-opacity=".14"')
    if updated!=xml: path.write_text(updated)
    raw=cairosvg.svg2png(bytestring=updated.encode(),output_width=1024,output_height=1024)
    master=Image.open(io.BytesIO(raw)).convert('RGBA')
    image=master.resize((512,512),Image.Resampling.LANCZOS)
    alpha=master.getchannel('A').resize((512,512),Image.Resampling.BOX)
    image.putalpha(alpha)
    clean_image=Image.new('RGBA',image.size); clean_image.paste(image,mask=alpha.point(lambda x:255 if x else 0))
    clean_image.save(OUT/(path.stem+'.png'))
    return path.stem
if __name__=='__main__':
    sources={p.stem:p for folder in FOLDERS for p in (ROOT/'artwork'/folder).glob('glass_*.svg')}
    entries=json.loads((ROOT/'app/src/main/assets/catalog.json').read_text())
    names={e['drawable'] for e in entries}|{e['calendarPrefix']+str(d) for e in entries if 'calendarPrefix' in e for d in range(1,32)}
    assert set(sources)==names, (names-set(sources),set(sources)-names)
    with ProcessPoolExecutor(max_workers=6) as pool: done=list(pool.map(clean,sources.values()))
    assert len(done)==len(names)
    print(f'{len(done)} PNGs com contorno externo removido e alfa revisado.')
