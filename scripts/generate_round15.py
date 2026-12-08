#!/usr/bin/env python3
"""Expansão de educação, leitura, saúde e produtividade; arte estilizada."""
import json, xml.etree.ElementTree as ET
from math import cos,sin,pi
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/round15'; g.made.clear(); BASE=g.ROOT/'app/src/main'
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
E='Educação e leitura'
add('duolingo','Duolingo',E,LEAF,c(64,63,38,'#90ed41')+c(49,52,17)+c(79,52,17)+c(49,53,7,'#283d35')+c(79,53,7,'#283d35')+p('M55 67 L64 80 L73 67Z','#ffb63b'))
add('babbel','Babbel',E,OR,t('b',64,96,83))
add('busuu','Busuu',E,SKY,r(24,30,80,62,20)+p('M39 88 L35 105 L58 91Z')+t('b',64,77,49,'#1768b8'))
add('memrise','Memrise',E,YEL,p('M24 93 V36 H42 L64 66 L86 36 H104 V93 H86 V65 L64 91 L42 65 V93Z','#24334a'))
add('khan_academy','Khan Academy',E,TEAL,p('M64 19 L103 40 V85 L64 108 L25 85 V40Z')+p('M64 91 Q35 64 43 42 Q64 46 64 68 Q64 46 85 42 Q93 64 64 91Z','#119b90'))
add('coursera','Coursera',E,BLUE,s('M94 42 A35 35 0 1 0 94 86',W,14))
add('udemy','Udemy',E,PUR,p('M30 42 L64 22 L98 42 V57 L64 37 L30 57Z')+s('M40 65 V85 Q40 101 64 101 Q88 101 88 85 V65',W,12))
add('edx','edX',E,NAVY,t('edX',64,78,33))
add('quizlet','Quizlet',E,BLUE,ring(60,60,31,W,10)+s('M80 81 L102 103',W,10))
add('anki','AnkiDroid',E,SKY,r(24,28,80,72,12)+p('M64 35 L72 56 L95 56 L77 70 L84 92 L64 79 L44 92 L51 70 L33 56 L56 56Z','#2668bb'))
add('kindle','Kindle',E,NAVY,p('M19 35 Q43 27 64 44 Q85 27 109 35 V96 Q85 89 64 106 Q43 89 19 96Z')+s('M64 46 V101','#83b9ed',4))
add('kobo','Kobo Books',E,TEAL,t('k',64,96,80))
add('wattpad','Wattpad',E,OR,s('M25 40 L43 88 L64 55 L85 88 L103 40',W,12))
add('audible','Audible',E,OR,s('M22 66 A52 52 0 0 1 106 66 M34 78 A36 36 0 0 1 94 78 M47 90 A20 20 0 0 1 81 90',W,6)+p('M48 98 L64 109 L80 98Z'))
add('goodreads','Goodreads',E,('#e2ccb0','#a77d51'),t('g',64,90,77,'#523820'))
H='Saúde e bem-estar'
add('myfitnesspal','MyFitnessPal',H,BLUE,c(64,35,12)+s('M29 56 L64 52 L99 56 M64 52 L62 79 L40 106 M62 79 L90 104',W,9))
add('yazio','YAZIO',H,LEAF,p('M64 103 C16 75 20 38 43 33 Q56 30 64 46 Q72 30 85 33 C108 38 112 75 64 103Z')+s('M64 45 Q62 25 83 20',W,5))
add('fatsecret','FatSecret',H,TEAL,r(28,31,72,70,16)+s('M43 58 A22 22 0 0 1 85 58 M64 58 L76 46','#168b85',5))
add('fitbit','Fitbit',H,TEAL,''.join(c(x,y,4+(x-34)/22) for x,ys in [(34,[64]),(49,[49,64,79]),(64,[34,49,64,79,94]),(79,[49,64,79]),(94,[64])] for y in ys))
add('garmin_connect','Garmin Connect',H,SKY,p('M64 24 L105 95 H23Z')+p('M64 45 L86 83 H42Z','#2365af'))
add('zepp','Zepp',H,BLACK,s('M27 35 H101 L27 93 H101',W,11))
add('headspace','Headspace',H,LIGHT,c(64,64,39,'#f89435'))
add('calm','Calm',H,SKY,t('Calm',64,74,32))
add('sleep_cycle','Sleep Cycle',H,OR,p('M85 22 Q48 26 48 63 Q48 93 88 99 Q35 119 25 72 Q14 34 53 21 Q70 14 85 22Z')+c(91,35,6))
U='Produtividade e arquivos'
add('obsidian','Obsidian',U,PUR,p('M52 18 L85 30 L104 72 L76 111 L32 92 L22 49Z','#d5baff')+p('M52 18 L61 62 L22 49Z','#a587ee')+p('M61 62 L85 30 L104 72 L76 111Z','#6546bc')+p('M61 62 L32 92 L76 111Z','#9471db'))
add('ticktick','TickTick',U,BLUE,ring(64,64,39,W,6)+s('M42 65 L58 81 L88 47',W,8))
add('anydo','Any.do',U,SKY,s('M33 65 L54 86 L97 38',W,13))
add('dropbox','Dropbox',U,BLUE,p('M22 42 L44 25 L64 42 L44 59Z M64 42 L84 25 L106 42 L84 59Z M22 76 L44 59 L64 76 L44 93Z M64 76 L84 59 L106 76 L84 93Z M44 100 L64 85 L84 100 L64 115Z'))
add('mega','MEGA',U,RED,c(64,64,42)+t('M',64,84,55,'#ce3246'))
add('pcloud','pCloud',U,SKY,cloud()+t('p',65,81,42,'#2469ba'))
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
