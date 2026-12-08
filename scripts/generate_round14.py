#!/usr/bin/env python3
"""Expansão de transporte, viagens, meteorologia e outdoor; arte estilizada."""
import json, xml.etree.ElementTree as ET
from math import cos,sin,pi
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/round14'; g.made.clear(); BASE=g.ROOT/'app/src/main'
OR=('#ffc474','#e87323'); PUR=('#bdadff','#6550c7'); TEAL=('#83e8dd','#078b99'); RED=('#ff9590','#d63749'); BLUE=('#80bcff','#2854bf'); NAVY=('#607caa','#202e52'); YEL=('#ffda72','#e6a126'); entries_new=[]
def add(key,label,category,colors,mark,*components):
    g.tile(key,colors,mark); entries_new.append(dict(drawable='glass_'+key,label=label,category=category,components=list(components)))
def pin(): return p('M64 19 C39 19 28 36 28 54 C28 77 64 109 64 109 C64 109 100 77 100 54 C100 36 89 19 64 19Z')+c(64,53,13,'#3869a9')
def plane(): return p('M61 17 Q64 12 67 17 L74 48 L108 71 V80 L73 68 L70 94 L83 103 V109 L64 104 L45 109 V103 L58 94 L55 68 L20 80 V71 L54 48Z')
def bus(): return r(25,24,78,76,13)+r(33,33,62,35,7,'#326aab')+r(33,74,62,8,3,'#326aab')+c(40,90,5,'#326aab')+c(88,90,5,'#326aab')+r(32,97,12,10,3)+r(84,97,12,10,3)
def cloud(): return p('M34 87 C12 87 13 58 32 55 C33 33 64 27 77 48 C100 39 118 60 108 79 Q102 87 90 87Z')
def sun(x=64,y=52,col='#ffdf75'): return c(x,y,22,col)+''.join(s(f'M{x+cos(a)*28:.1f} {y+sin(a)*28:.1f} L{x+cos(a)*36:.1f} {y+sin(a)*36:.1f}',col,4) for a in [i*pi/4 for i in range(8)])
def mountain(): return p('M15 99 L49 42 L63 63 L82 28 L114 99Z')+p('M49 42 L39 59 L49 55 L57 63Z','#aac8df')+p('M82 28 L69 51 L82 45 L93 54Z','#aac8df')
def route(): return ring(32,92,9,W,5)+ring(95,31,9,W,5)+s('M32 80 V62 Q32 47 48 47 H78 Q95 47 95 42',W,6)
T='Transporte e viagens'
add('moovit','Moovit',T,OR,bus()+s('M19 19 L32 12 M96 12 L109 19',W,4))
add('citymapper','Citymapper',T,LEAF,ring(64,64,40,W,7)+s('M42 80 L64 39 L86 80 M50 66 H78',W,7))
add('blablacar','BlaBlaCar',T,SKY,r(20,37,63,44,17)+p('M33 78 L30 94 L49 80Z')+r(60,53,48,39,15,'#a1ebff')+p('M91 90 L99 103 L81 91Z','#a1ebff'))
add('buser','Buser',T,PINK,bus()+r(48,42,32,12,4,'#ea86b2'))
add('clickbus','ClickBus',T,BLUE,bus()+p('M63 57 L63 88 L73 80 L81 94 L88 89 L80 76 L93 75Z','#ffdb79'))
add('latam','LATAM Airlines',T,NAVY,p('M21 35 H97 L83 49 H34Z','#ef597a')+p('M34 51 H108 L94 65 H48Z','#f3a4bd')+p('M48 67 H93 L79 81 H60Z')+p('M61 83 H80 L69 98Z'))
add('gol','GOL',T,OR,t('GOL',64,77,35)+s('M26 90 H102',W,4))
add('azul','Azul Linhas Aéreas',T,NAVY,plane()+''.join(r(x,y,9,9,2,k) for x,y,k in [(91,25,'#87ed94'),(102,25,'#ffd96f'),(91,36,'#79a9ff'),(102,36,'#ff8f7b')]))
add('flightradar24','Flightradar24',T,YEL,ring(64,64,43,'#293b54',5)+ring(64,64,28,'#293b54',3)+s('M64 21 V107 M21 64 H107','#293b54',3)+p('M61 30 L70 56 L90 66 L88 73 L69 68 L67 88 L61 88 L58 68 L40 73 L38 66 L58 56Z','#293b54'))
add('skyscanner','Skyscanner',T,SKY,s('M28 81 A36 36 0 0 1 100 81 M42 81 A22 22 0 0 1 86 81',W,7)+s('M64 24 V34 M24 41 L31 48 M104 41 L97 48',W,5))
add('kayak','KAYAK',T,OR,t('K',64,94,76))
add('tripadvisor','Tripadvisor',T,TEAL,c(43,64,25,'#173e39')+c(85,64,25,'#173e39')+c(43,64,17,W)+c(85,64,17,W)+c(43,64,8,'#173e39')+c(85,64,8,'#173e39')+p('M57 84 L71 84 L64 96Z','#173e39'))
add('rome2rio','Rome2Rio',T,TEAL,route()+p('M51 33 L78 22 L73 49 L65 40 L55 43Z'))
add('omio','Omio',T,BLUE,ring(64,64,34,W,13)+c(96,30,8,'#f8c56d'))
add('rail_planner','Rail Planner',T,NAVY,r(34,19,60,77,13)+r(42,29,44,32,5,'#305b94')+c(47,76,6,'#305b94')+c(81,76,6,'#305b94')+s('M46 96 L33 111 M82 96 L95 111 M43 105 H85',W,5))
M='Meteorologia'
add('weather_channel','The Weather Channel',M,BLUE,r(25,25,78,78,5,'#164f9c')+t('THE',64,47,16)+t('WEATHER',64,66,12)+t('CHANNEL',64,84,12))
add('accuweather','AccuWeather',M,OR,sun(64,64,W))
add('weather_underground','Weather Underground',M,TEAL,cloud()+s('M34 97 L45 89 L55 97 L65 89 L75 97 L86 89 L97 97',W,4))
add('ventusky','Ventusky',M,BLUE,s('M18 46 C45 18 64 66 109 30 M18 63 C55 35 70 82 109 49 M18 82 C54 54 74 101 109 68',W,7)+s('M97 61 L109 68 L103 80',W,5))
add('windguru','Windguru',M,SKY,s('M19 43 H78 Q100 43 94 29 Q87 17 76 28 M19 64 H102 M19 85 H74 Q96 85 93 99 Q87 111 77 100',W,6))
add('meteoblue','meteoblue',M,BLUE,sun(79,40)+cloud()+s('M42 94 L36 105 M66 94 L60 105 M90 94 L84 105','#a8e2ff',4))
add('rainviewer','RainViewer',M,PUR,ring(64,64,40,W,4)+ring(64,64,24,W,3)+p('M64 64 L99 43 A40 40 0 0 1 99 84Z','#8effc7')+c(64,64,6))
O='Navegação e outdoor'
add('gaia_gps','Gaia GPS',O,LEAF,mountain()+s('M26 105 H102',W,4))
add('locus_map','Locus Map',O,TEAL,pin()+s('M24 98 L51 82 L77 98 L104 82',W,4))
add('mapy','Mapy.com',O,LEAF,p('M20 38 L48 26 L78 38 L108 25 V92 L78 104 L48 92 L20 104Z')+s('M48 27 V91 M78 38 V103','#78bb71',4)+s('M26 78 L55 57 L79 74 L101 48','#4f9d55',5))
add('geocaching','Geocaching',O,LEAF,r(25,25,78,78,8)+s('M34 85 L56 63 L71 77 L94 42','#28784a',7)+c(44,44,9,'#28784a'))
add('relive','Relive',O,YEL,s('M28 90 V38 H62 Q87 38 87 57 Q87 76 62 76 H48 L93 98','#273349',9))
add('ride_with_gps','Ride with GPS',O,RED,ring(34,83,20,W,5)+ring(94,83,20,W,5)+s('M34 83 L54 43 L75 83 H34 L67 54 H91 L94 83 M47 42 H63 M87 44 H99',W,5))
add('trailforks','Trailforks',O,OR,s('M34 103 V71 L64 41 M64 41 L93 70 V103 M64 41 V21',W,8)+c(64,21,5))
add('peakfinder','PeakFinder',O,SKY,mountain()+s('M24 38 H44 M34 28 V48 M87 22 H107 M97 12 V32',W,3))
assert len(entries_new)==len({e['drawable'] for e in entries_new})==30
cat=BASE/'assets/catalog.json'; old=json.loads(cat.read_text()); newnames={e['drawable'] for e in entries_new}; entries=[e for e in old if e['drawable'] not in newnames]
assert not ({x for e in entries for x in e['components']} & {x for e in entries_new for x in e['components']})
entries+=entries_new
cat.write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
def xmlfile(tree,name):
    ET.indent(tree,space='    '); data=ET.tostring(tree,encoding='utf-8',xml_declaration=True)+b'\n'
    for where in ('assets','res/xml'):(BASE/where/name).write_bytes(data)
appfilter=ET.Element('resources'); drawable=ET.Element('resources'); values=ET.Element('resources'); arr=ET.SubElement(values,'string-array',name='icons');last=None
for e in entries:
    name=e['drawable']; category=e['category']
    if last!=category:ET.SubElement(drawable,'category',title=category);last=category
    ET.SubElement(drawable,'item',drawable=name);ET.SubElement(arr,'item').text=name
    for component in e['components']:
        comp='ComponentInfo{'+component+'}';ET.SubElement(appfilter,'item',component=comp,drawable=name)
        if 'calendarPrefix' in e:ET.SubElement(appfilter,'calendar',component=comp,prefix=e['calendarPrefix'])
xmlfile(appfilter,'appfilter.xml');xmlfile(drawable,'drawable.xml');ET.indent(values,space='  ');(BASE/'res/values/icon_pack.xml').write_bytes(ET.tostring(values,encoding='utf-8',xml_declaration=True)+b'\n')
print(f'{len(entries_new)} novos; {sum(bool(e["components"]) for e in entries_new)} com candidatos; {len(entries)} total; {sum(len(e["components"]) for e in entries)} componentes')
