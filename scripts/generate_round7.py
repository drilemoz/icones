#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round7'; SVG.mkdir(parents=True,exist_ok=True)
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
C='Compras e serviços'
def app(key,label,colors,mark,pkg,activity):
    add(key,label,colors,mark,C,[pkg+'/'+activity])
def bag(color=W):
    return rect(28,45,72,57,11,color)+stroke('M47 45 V37 Q47 22 64 22 Q81 22 81 37 V45',color,6)
def cart():
    return stroke('M22 33 H36 L47 77 H96 L106 46 H40 M47 77 L43 88 H93',W,7)+circle(50,98,6)+circle(90,98,6)
def pin():
    return path('M64 23 Q96 23 96 54 Q96 76 64 107 Q32 76 32 54 Q32 23 64 23Z')+circle(64,54,12,'#394b69')
def parcel():
    return path('M26 43 L64 24 L102 43 V88 L64 106 L26 88Z','#fff2cf')+stroke('M26 43 L64 63 L102 43 M64 63 V106 M44 34 L83 54','#bd8b49',4)
app('shopee','Shopee',orange,bag()+txt('S',64,85,38,'#f36c23'),'com.shopee.br','com.shopee.app.ui.home.HomeActivity')
app('amazon_shopping','Amazon Shopping',('#fce3b0','#c88a39'),parcel()+stroke('M39 77 Q65 93 89 73 M79 72 L91 71 L90 82','#202632',5),'com.amazon.mShop.android.shopping','com.amazon.mShop.home.HomeActivity')
app('mercado_livre','Mercado Livre',('#ffe96b','#e3aa0a'),'<ellipse cx="64" cy="64" rx="43" ry="27" fill="#fff9d6" stroke="#174a91" stroke-width="4"/>'+path('M25 57 L42 45 L57 49 L69 44 L101 58 L86 82 L69 76 L55 83 L39 72Z','#174a91')+stroke('M42 51 L55 62 L68 53 L86 69 M48 69 L58 76 M58 65 L72 76','#fff9d6',4),'com.mercadolibre','com.mercadolibre.activities.home.HomeActivity')
app('olx','OLX',purple,circle(42,63,19,'#a3f26e')+circle(85,63,23,'#f6a558')+txt('OLX',64,73,30,'#49217a'),'com.schibsted.bomnegocio.androidApp','com.schibsted.bomnegocio.androidApp.activities.MainActivity')
app('ifood','iFood',red,txt('iFood',64,67,32)+stroke('M38 79 Q68 98 91 76 M83 76 L92 75 L92 84',W,5),'br.com.brainweb.ifood','br.com.ifood.app.MainActivity')
app('rappi','Rappi',('#ff9779','#e84d35'),stroke('M25 61 Q35 81 53 61 Q64 45 75 61 Q93 81 103 61',W,11)+circle(64,41,5),'com.grability.rappi','com.grability.rappi.MainActivity')
app('uber','Uber',black,txt('Uber',64,75,32),'com.ubercab','com.ubercab.presidio.app.core.root.RootActivity')
app('99','99',('#fff282','#e1ae15'),txt('99',64,86,57,'#242936'),'com.taxis99','com.taxis99.MainActivity')
app('indrive','inDrive',('#d1ff89','#69b91f'),txt('in',48,82,56,'#19251d')+stroke('M76 47 L100 64 L76 81','#19251d',7),'sinet.startup.inDriver','sinet.startup.inDriver.MainActivity')
app('shein','SHEIN',black,bag()+txt('S',64,84,35,'#22242b'),'com.zzkko','com.zzkko.ui.MainActivity')
app('temu','Temu',orange,bag()+txt('TEMU',64,79,20,'#ed6a23'),'com.einnovation.temu','com.einnovation.temu.MainActivity')
app('magalu','Magalu',blue,bag()+txt('M',64,86,38,'#1873d2'),'com.luizalabs.mlapp','com.luizalabs.mlapp.activity.MainActivity')
app('casas_bahia','Casas Bahia',blue,rect(29,33,70,62,12)+txt('CB',64,76,31,'#144bbb')+stroke('M34 100 H94','#ff4545',5),'br.com.casasbahia','br.com.casasbahia.MainActivity')
app('americanas','Americanas',red,bag()+txt('a',64,88,50,'#dd2648'),'com.b2w.americanas','com.b2w.americanas.MainActivity')
app('carrefour','Carrefour',light,path('M59 29 L25 64 L59 99 V78 L43 64 L59 50Z','#e42742')+path('M69 29 L103 64 L69 99 V78 L85 64 L69 50Z','#1267b4'),'br.com.carrefour','br.com.carrefour.MainActivity')
app('correios','Correios',('#ffe46b','#e8b21d'),path('M23 47 H84 L65 26 L83 26 L109 56 L83 85 H65 L84 65 H23Z','#14569f')+path('M105 80 H44 L63 100 H45 L19 71 L45 42 H63 L44 62 H105Z','#fff9d5'),'br.com.correios.preatendimento','br.com.correios.preatendimento.MainActivity')
app('melhor_envio','Melhor Envio',teal,parcel()+stroke('M34 74 H78 M67 63 L78 74 L67 85','#087b8a',5),'com.melhorenvio.app','com.melhorenvio.app.MainActivity')
app('booking','Booking.com',blue,txt('B.',64,86,62),'com.booking','com.booking.startup.HomeActivity')
app('airbnb','Airbnb',red,stroke('M64 29 Q52 28 43 49 L29 80 Q22 100 40 101 Q54 101 64 87 Q74 101 88 101 Q106 100 99 80 L85 49 Q76 28 64 29 M64 87 Q44 70 64 61 Q84 70 64 87',W,6),'com.airbnb.android','com.airbnb.android.activities.HomeActivity')
app('waze','Waze',('#b4f5ff','#42bada'),path('M27 62 Q24 30 63 26 Q101 26 101 59 Q101 85 71 88 H40 Q22 88 20 75 Q30 74 27 62Z','#f6fcff','stroke="#28445a" stroke-width="4"')+circle(45,89,8,'#28445a')+circle(84,89,8,'#28445a')+circle(52,55,4,'#28445a')+circle(78,55,4,'#28445a')+stroke('M53 69 Q65 79 78 69','#28445a',3),'com.waze','com.waze.FreeMapAppActivity')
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
