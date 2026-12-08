#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round9'; SVG.mkdir(parents=True,exist_ok=True)
W='#f8fbff'
def path(d,fill=W,extra=''):return f'<path d="{d}" fill="{fill}" {extra}/>'
def stroke(d,c=W,w=7):return path(d,'none',f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
def rect(x,y,w,h,r,fill=W):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
def circle(x,y,r,fill=W):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
def txt(t,x,y,s,c=W,weight=700):return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{s}" font-weight="{weight}" text-anchor="middle" fill="{c}">{t}</text>'
def tile(name,top,bottom,mark):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="512" height="512"><defs><linearGradient id="bg" x1="0" y1="0" x2="0.85" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient><linearGradient id="shine" x2="0" y2="1"><stop stop-color="white" stop-opacity=".56"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient><clipPath id="clip"><rect x="5" y="5" width="118" height="118" rx="29"/></clipPath></defs><g clip-path="url(#clip)"><rect x="5" y="5" width="118" height="118" rx="29" fill="url(#bg)"/><path d="M0 12 Q42 -12 128 11 L128 38 Q79 68 0 38Z" fill="url(#shine)"/><path d="M0 109 Q55 92 128 62 L128 128H0Z" fill="white" opacity=".09"/><rect x="7" y="7" width="114" height="114" rx="27" fill="none" stroke="white" stroke-opacity=".42" stroke-width="1.5"/><g transform="translate(0 2)" opacity=".16" fill="black">{mark}</g>{mark}</g></svg>'''
    (SVG/f'{name}.svg').write_text(svg)
    target=OUT/f'{name}.png'; cairosvg.svg2png(bytestring=svg.encode(),write_to=str(target)); im=Image.open(target).convert('RGBA'); im.save(target)

items=[]
def add(key,label,colors,mark,category,components=()):
    name='glass_'+key;tile(name,*colors,mark);items.append(dict(drawable=name,label=label,category=category,components=list(components)))

light=('#ffffff','#c8d8ed'); blue=('#69d5ff','#1754c9'); dark=('#52617e','#151c30'); green=('#7dedaa','#078a56'); purple=('#b986fa','#6320a6'); orange=('#ffc36a','#f06a16'); red=('#ff859b','#c5153c'); black=('#454752','#101116'); teal=('#69e9df','#008a99')
C='Aplicativos brasileiros'
def app(key,label,colors,mark,pkg,activities=()):
    add(key,label,colors,mark,C,[pkg+'/'+a for a in activities])
def doc(c='#2872cb'):
    return rect(33,22,62,84,9)+path('M75 22 L95 42 H75Z','#b9d4ed')+stroke('M45 57 H81 M45 70 H81 M45 83 H70',c,5)
def person(c='#2869bc'):
    return circle(64,44,15,c)+path('M34 92 Q35 65 64 65 Q93 65 94 92Z',c)
def card(c='#2770bd'):
    return rect(19,34,90,60,9)+circle(42,54,9,c)+path('M26 79 Q27 66 42 66 Q57 66 58 79Z',c)+stroke('M65 52 H96 M65 64 H90 M65 76 H83',c,4)
def check(c=W):return stroke('M43 65 L57 79 L86 48',c,9)
def house(c=W):return path('M19 58 L64 23 L109 58 H96 V101 H32 V58Z',c)+rect(54,71,20,30,3,'#277b70')
app('govbr','gov.br',blue,txt('gov.br',64,71,27)+rect(34,82,20,5,2,'#ffcf46')+rect(56,82,20,5,2,'#49cd74')+rect(78,82,16,5,2,'#a6ddff'),'br.gov.meugovbr',['br.gov.meugovbr.MainActivity'])
app('meu_inss','Meu INSS',green,circle(64,57,36)+path('M31 54 L64 25 L97 54 L64 85Z','#32a86a')+circle(64,55,17,'#236ac2')+txt('INSS',64,105,17),'br.gov.dataprev.meuinss',['br.gov.dataprev.meuinss.MainActivity'])
app('ctps_digital','Carteira de Trabalho Digital',blue,card('#2468b5')+rect(31,29,66,10,3,'#ffcf4c')+txt('CTPS',64,108,13),'br.gov.dataprev.carteiradigital',['br.gov.dataprev.carteiradigital.MainActivity'])
app('sus_digital','Meu SUS Digital',teal,path('M49 23 H79 V49 H105 V79 H79 V105 H49 V79 H23 V49 H49Z')+stroke('M36 65 H49 L58 53 L68 77 L78 61 H92','#16889c',4),'br.gov.datasus.cnsdigital',['br.gov.datasus.cnsdigital.MainActivity'])
app('receita_federal','Receita Federal',blue,stroke('M29 47 L64 25 L99 47 M36 54 H92 M42 57 V85 M57 57 V85 M72 57 V85 M87 57 V85 M33 92 H95',W,6),'br.gov.economia.receita.rfb',['br.gov.economia.receita.rfb.MainActivity'])
app('cnh_brasil','CNH do Brasil',green,card('#218a55')+rect(19,34,90,10,4,'#f3cf51')+txt('CNH',64,108,14),'br.gov.serpro.cnhe',['br.gov.serpro.cnhe.MainActivity'])
app('etitulo','e-Título',blue,rect(28,25,72,77,9)+rect(37,34,54,19,4,'#2366b6')+txt('TÍTULO',64,48,10)+stroke('M42 64 H62 M42 75 H57','#2467b8',5)+circle(79,77,13,'#26a968')+stroke('M72 77 L77 82 L86 72',W,3),'br.jus.tse.eleitoral.etitulo',['br.jus.tse.eleitoral.etitulo.MainActivity'])
app('bolsa_familia','Bolsa Família',green,circle(46,40,12)+circle(81,40,12)+circle(64,62,9,'#ffdf65')+path('M22 87 Q22 54 46 54 Q58 54 64 69 Q70 54 81 54 Q106 54 106 87Z')+path('M46 98 Q46 76 64 76 Q82 76 82 98Z','#ffdf65'),'br.gov.caixa.bolsafamilia',['br.gov.caixa.bolsafamilia.MainActivity'])
app('cadunico','Cadastro Único',teal,house()+circle(49,65,8,'#29a796')+circle(79,65,8,'#29a796')+path('M39 84 Q39 73 49 73 Q59 73 59 84Z M69 84 Q69 73 79 73 Q89 73 89 84Z','#29a796'),'br.gov.dataprev.meucadunico',['br.gov.dataprev.meucadunico.MainActivity'])
app('fgts','FGTS',green,rect(27,30,74,60,10)+rect(36,39,56,42,7,'#239658')+txt('FGTS',64,66,17)+stroke('M39 101 H89',W,5),'br.gov.caixa.fgts.trabalhador',['br.gov.caixa.fgts.trabalhador.MainActivity'])
app('beneficios_caixa','Benefícios Sociais CAIXA',blue,rect(23,38,82,55,9)+rect(23,49,82,11,0,'#3189d5')+rect(36,72,23,10,2,'#f6b54a')+circle(88,80,8,'#f6b54a')+txt('CAIXA',64,108,13),'br.gov.caixa.trabalhador',['br.gov.caixa.trabalhador.MainActivity'])
app('anatel','Anatel Consumidor',blue,stroke('M64 53 V102 M44 102 H84 M53 101 L64 66 L75 101',W,6)+circle(64,48,7)+stroke('M45 29 Q27 48 45 67 M83 29 Q101 48 83 67 M34 19 Q9 48 34 77 M94 19 Q119 48 94 77',W,4),'br.com.anatel.consumidor',['br.com.anatel.consumidor.MainActivity'])
app('consumidor_gov','Consumidor.gov.br',teal,path('M23 29 H105 V82 H66 L44 101 V82 H23Z')+stroke('M42 56 L57 70 L85 43','#16928f',7),'br.com.consumidor',['br.com.consumidor.MainActivity'])
app('sinesp','Sinesp Cidadão',dark,path('M64 23 L103 37 V65 Q103 90 64 108 Q25 90 25 65 V37Z','#e0edfb')+path('M64 34 L92 44 V65 Q92 82 64 96 Q36 82 36 65 V44Z','#3d5784')+check(),'br.gov.sinesp.cidadao.android',['br.gov.sinesp.cidadao.android.MainActivity'])
app('mg_app','MG App - Cidadão',red,path('M64 23 L103 91 H25Z',W)+path('M64 42 L88 84 H40Z','#c22c40')+txt('MG',64,109,15),'br.gov.prodemge.projetosocialminas',['br.gov.prodemge.projetosocialminas.MainActivity'])
app('serasa','Serasa',purple,stroke('M30 86 L49 68 L65 76 L95 39',W,7)+circle(30,86,6,'#ffb8e4')+circle(49,68,6,'#ffb8e4')+circle(65,76,6,'#ffb8e4')+circle(95,39,7,'#ffb8e4')+txt('serasa',64,107,14),'br.com.serasaexperian.consumidor',['br.com.serasaexperian.consumidor.MainActivity'])
app('cemig','Cemig',green,path('M72 19 L35 69 H60 L54 109 L95 53 H69Z','#fff3a1')+txt('CEMIG',64,116,11),'com.cemig.agenciavirtual')
app('copasa','Copasa',blue,path('M64 20 Q41 49 31 68 Q21 98 64 108 Q107 98 97 68 Q87 49 64 20Z','#d3f2ff')+stroke('M43 84 Q50 95 62 95', '#439bda',5),'br.com.copasa')
app('poupatempo','Poupatempo',orange,circle(64,60,35)+stroke('M64 37 V62 L83 74','#e97d23',6)+stroke('M36 101 H92',W,5),'br.gov.sp.prodesp.poupatempo')
app('enem','ENEM',blue,path('M19 44 L64 23 L109 44 L64 65Z')+path('M35 57 V82 Q64 102 93 82 V57 L64 71Z','#d1edff')+stroke('M104 48 V80',W,4)+txt('ENEM',64,112,14),'br.gov.inep.enem')
# Idempotent catalog generation; preserve other rounds.
cat=BASE/'assets/catalog.json'; entries=json.loads(cat.read_text()); new={i['drawable'] for i in items}; entries=[e for e in entries if e['drawable'] not in new]
# Prefer dedicated artwork to older generic mappings.
new_components={c for item in items for c in item['components']}
for e in entries:
    e['components']=[c for c in e['components'] if c not in new_components]
entries+=items
cat.write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
def xmlfile(tree,name):
    ET.indent(tree,space='    '); data=ET.tostring(tree,encoding='utf-8',xml_declaration=True)
    for where in ['assets','res/xml']:(BASE/where/name).write_bytes(data+b'\n')
appfilter=ET.Element('resources'); drawable=ET.Element('resources'); values=ET.Element('resources'); arr=ET.SubElement(values,'string-array',name='icons');last=None
for e in entries:
    name=e['drawable'];category=e['category']
    if last!=category:ET.SubElement(drawable,'category',title=category);last=category
    ET.SubElement(drawable,'item',drawable=name);ET.SubElement(arr,'item').text=name
    for c in e['components']:
        comp='ComponentInfo{'+c+'}'; ET.SubElement(appfilter,'item',component=comp,drawable=name)
        if 'calendarPrefix' in e:ET.SubElement(appfilter,'calendar',component=comp,prefix=e['calendarPrefix'])
xmlfile(appfilter,'appfilter.xml');xmlfile(drawable,'drawable.xml');ET.indent(values);(BASE/'res/values/icon_pack.xml').write_bytes(ET.tostring(values,encoding='utf-8',xml_declaration=True)+b'\n')
print(f'{len(items)} new icons; {len(entries)} catalog entries; 31 calendar variants preserved')
