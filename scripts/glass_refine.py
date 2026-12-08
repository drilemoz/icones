#!/usr/bin/env python3
"""Redesenho vetorial dos essenciais e apps populares. Não altera associações."""
from pathlib import Path
import cairosvg
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'app/src/main/res/drawable-nodpi'
SVG=ROOT/'artwork/refined_v1'
W='#ffffff'; DARK='#223047'; BLUE='#1675e8'; RED='#f23b45'; GREEN='#22b768'
def p(d,f=W): return f'<path d="{d}" fill="{f}"/>'
def s(d,c=W,w=6): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def r(x,y,w,h,rx,f=W):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"/>'
def c(x,y,rad,f=W):return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}"/>'
def ring(x,y,rad,col=W,w=5):return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def t(v,x,y,size,col=W,weight=700):return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="middle" fill="{col}">{v}</text>'
# Continuous rounded silhouette; consistent safe area, unobtrusive glass edge.
SH='M64 5 C112 5 123 16 123 64 C123 112 112 123 64 123 C16 123 5 112 5 64 C5 16 16 5 64 5Z'
LIGHT=('#ffffff','#e0e8f2'); BLACK=('#414856','#121722'); SKY=('#70c6ff','#1264d7'); LEAF=('#75e984','#0ca14b'); PINK=('#ff789a','#d82b5a')
made=[]
def tile(key,colors,mark):
    name='glass_'+key
    a,b=colors
    xml=f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128"><defs><linearGradient id="bg" x1="0%" y1="0%" x2="85%" y2="100%"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><radialGradient id="glow" cx="24%" cy="8%" r="85%"><stop stop-color="white" stop-opacity=".25"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient><linearGradient id="rim" x2="0%" y2="100%"><stop stop-color="white" stop-opacity=".65"/><stop offset=".52" stop-color="white" stop-opacity=".09"/><stop offset="1" stop-color="#102030" stop-opacity=".16"/></linearGradient><clipPath id="mask"><path d="{SH}"/></clipPath></defs><g clip-path="url(#mask)"><path d="{SH}" fill="url(#bg)"/><rect width="128" height="128" fill="url(#glow)"/><path d="{SH}" fill="none" stroke="url(#rim)" stroke-width="2.6"/>{mark}</g></svg>'''
    SVG.mkdir(parents=True,exist_ok=True)
    (SVG/f'{name}.svg').write_text(xml+'\n')
    # Supersample edges for a clean 512 px master.
    import io
    raw=cairosvg.svg2png(bytestring=xml.encode(),output_width=1024,output_height=1024)
    Image.open(io.BytesIO(raw)).convert('RGBA').resize((512,512),Image.Resampling.LANCZOS).save(OUT/f'{name}.png',optimize=True)
    made.append(name)
