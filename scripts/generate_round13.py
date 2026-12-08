#!/usr/bin/env python3
"""Expansão de energia, eletrônica, automação e desenvolvimento; arte estilizada."""
import json, xml.etree.ElementTree as ET
from math import cos,sin,pi
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/round13'; g.made.clear(); BASE=g.ROOT/'app/src/main'
OR=('#ffc474','#e87323'); PUR=('#bdadff','#6550c7'); TEAL=('#83e8dd','#078b99'); RED=('#ff9590','#d63749'); BLUE=('#80bcff','#2854bf'); NAVY=('#607caa','#202e52'); YEL=('#ffda72','#e6a126'); entries_new=[]
def add(key,label,category,colors,mark,*components):
    g.tile(key,colors,mark); entries_new.append(dict(drawable='glass_'+key,label=label,category=category,components=list(components)))
def sun(x=64,y=37,rad=15,col='#fff1a0'):
    return c(x,y,rad,col)+''.join(s(f'M{x+cos(a)*(rad+5):.2f} {y+sin(a)*(rad+5):.2f} L{x+cos(a)*(rad+11):.2f} {y+sin(a)*(rad+11):.2f}',col,3) for a in [i*pi/4 for i in range(8)])
def panel(col='#24558b'):
    return p('M34 53 H94 L109 94 H19 Z',W)+p('M38 58 H90 L101 89 H27 Z',col)+s('M34 73 H94 M55 58 L51 89 M73 58 L77 89','#c6e8ff',2)+s('M64 95 V107 M45 107 H83',W,5)
def bolt(col=W): return p('M70 20 L40 68 H59 L52 108 L91 54 H69 Z',col)
def house(col=W):return p('M16 59 L64 19 L112 59 H101 V106 H27 V59Z',col)
def waves(col=W):return s('M21 46 Q64 8 107 46 M34 62 Q64 36 94 62 M49 78 Q64 65 79 78',col,6)+c(64,94,5,col)
def graph(col=W):return s('M25 26 V100 H105',col,5)+s('M31 86 L48 68 L64 77 L82 44 L102 30',col,6)
def chip(col=W):return r(32,32,64,64,10,col)+r(44,44,40,40,6,'#214870')+''.join(s(f'M{i} 20 V32 M{i} 96 V108 M20 {i} H32 M96 {i} H108',col,4) for i in (44,64,84))
def radio(col=W):return s('M64 50 V103 M48 103 H80 M43 64 Q27 48 43 32 M85 64 Q101 48 85 32 M31 75 Q7 48 31 21 M97 75 Q121 48 97 21',col,5)+c(64,48,7,col)
E='Energia solar'
add('victronconnect','VictronConnect',E,BLUE,r(25,32,78,62,10)+r(32,39,64,48,6,'#144c99')+s('M40 62 L54 75 L86 48','#e5f8ff',7)+s('M48 101 H80',W,5))
add('victron_vrm','Victron VRM',E,NAVY,graph()+c(102,30,6,'#ffd65b')+r(35,86,10,9,2,'#79c7ff'))
add('fusionsolar','FusionSolar',E,RED,sun(64,38,13,'#ffedac')+panel('#8a293c'))
add('solaredge','SolarEdge Monitoring',E,RED,p('M24 36 H104 L83 55 H44 L35 64 H87 L66 82 H29 L24 93 H104 V106 H14 V88 L44 55 H24Z')+c(94,31,7,'#ffce87'))
add('sems_portal','SEMS Portal',E,SKY,graph()+sun(92,29,10,'#ffe28a'))
add('shinephone','ShinePhone',E,TEAL,r(34,18,60,92,10)+r(40,28,48,65,5,'#167d89')+sun(64,48,10)+s('M47 72 L58 64 L68 77 L80 60',W,4)+c(64,101,3,'#167d89'))
add('solarman_smart','SOLARMAN Smart',E,OR,sun(64,34,14)+panel('#bc5a1e'))
add('pv_master','PV Master',E,BLUE,r(20,36,88,62,9)+r(29,44,70,30,4,'#1b538b')+bolt('#f9d86c')+c(35,86,4,'#1b538b')+c(49,86,4,'#1b538b'))
add('pvoutput','PVOutput',E,LEAF,sun(87,36,12)+s('M22 91 H106 M30 91 V72 H43 V91 M53 91 V59 H66 V91 M76 91 V45 H89 V91',W,7))
E='Eletrônica e ciência'
add('electrodoc','Electrodoc',E,NAVY,s('M18 64 H34 L41 52 L51 76 L61 52 L71 76 L81 52 L90 64 H110',W,6)+s('M33 34 H95 M33 94 H95','#85dfff',4)+c(33,34,5)+c(95,94,5))
add('everycircuit','EveryCircuit',E,BLACK,s('M25 35 H53 V48 M75 48 V35 H103 V91 H77 M51 91 H25 Z','#8aff9f',5)+s('M53 56 H75 M53 64 H75 M64 64 V80',W,5)+c(64,89,9,'#8aff9f'))
add('arduino_iot','Arduino IoT Cloud',E,TEAL,s('M64 61 C43 30 20 42 20 61 C20 80 43 92 64 61 C85 30 108 42 108 61 C108 80 85 92 64 61',W,8)+s('M32 61 H48 M80 61 H96 M88 53 V69',W,4)+s('M46 27 Q64 14 82 27','#d3fff5',4))
add('nrf_connect','nRF Connect',E,BLUE,ring(64,64,42,W,5)+s('M64 25 V103 L89 78 L39 40 M64 25 L89 50 L39 89',W,6))
add('serial_bluetooth','Serial Bluetooth Terminal',E,NAVY,r(20,25,88,78,8,'#14253d')+s('M32 46 L45 58 L32 70 M52 71 H67','#80f5b4',5)+s('M84 42 V87 L99 72 L75 49 M84 42 L99 57 L75 80',W,4))
add('phyphox','phyphox',E,OR,s('M23 79 Q35 27 48 79 T73 79 T99 79',W,7)+s('M23 99 H104',W,4)+c(48,79,5,'#ffe7a9'),'de.rwth_aachen.phyphox/de.rwth_aachen.phyphox.ExperimentList.ExperimentListActivity')
add('science_journal','Arduino Science Journal',E,TEAL,r(28,20,72,88,8)+r(34,20,10,88,3,'#b7eae7')+s('M52 76 L61 55 L71 69 L86 39','#11868b',5)+s('M52 88 H86','#11868b',4))
H='Casa inteligente'
add('tuya_smart','Tuya Smart',H,OR,house()+ring(64,73,22,'#e87b27',6)+s('M64 50 V70','#e87b27',7))
add('smart_life','Smart Life',H,SKY,house()+s('M43 72 Q64 52 85 72 M51 83 Q64 72 77 83','#267bca',6)+c(64,93,5,'#267bca'))
add('alexa','Amazon Alexa',H,SKY,ring(64,61,37,W,8)+p('M41 88 L30 106 L62 96Z'))
add('home_assistant','Home Assistant',H,SKY,house()+s('M64 103 V47 M64 77 L43 57 M64 88 L86 66','#2188c7',5)+c(64,46,5,'#2188c7')+c(43,56,5,'#2188c7')+c(86,65,5,'#2188c7'),'io.homeassistant.companion.android/io.homeassistant.companion.android.launch.LaunchActivity','io.homeassistant.companion.android.minimal/io.homeassistant.companion.android.launch.LaunchActivity')
add('ewelink','eWeLink',H,BLUE,ring(64,64,39,W,8)+s('M36 64 H92 M66 34 Q33 64 66 94 M66 34 Q100 64 66 94',W,5))
add('tapo','TP-Link Tapo',H,TEAL,r(25,31,78,70,19)+c(64,66,26,'#27768c')+c(64,66,17,'#17374c')+c(56,57,7,'#8ce6e5'))
add('kasa','Kasa Smart',H,LEAF,house()+s('M48 72 L61 86 L86 57','#18864f',8))
add('philips_hue','Philips Hue',H,BLACK,c(64,49,28,'#fff0c3')+p('M47 65 H81 L74 91 H54Z','#fff0c3')+r(54,94,20,7,3,'#c4ccdb')+s('M27 31 L18 23 M101 31 L110 23 M64 15 V7','#ffc976',5)+s('M47 54 Q64 36 81 54','#edac5d',4))
T='Telecomunicações'
add('meu_tim','Meu TIM',T,BLUE,r(25,34,78,60,12,'#163c91')+''.join(r(34,y,22,6,3,'#ff4b57') for y in (46,58,70))+t('TIM',76,73,21))
add('minha_claro','Minha Claro',T,RED,ring(60,64,37,W,5)+t('Claro',60,72,20)+s('M88 37 L99 24 M99 46 L114 42 M78 27 L82 15',W,4))
add('opensignal','Opensignal',T,SKY,radio()+ring(64,48,11,'#a9f0ff',3))
D='Desenvolvimento'
add('acode','Acode',D,BLACK,s('M48 40 L22 64 L48 88 M80 40 L106 64 L80 88','#82c8ff',7)+s('M72 31 L56 97',W,6),'com.foxdebug.acode/com.foxdebug.acode.MainActivity')
add('pydroid','Pydroid 3',D,BLUE,p('M31 20 H65 Q80 20 80 36 V53 H47 Q34 53 34 66 H19 V39 Q19 20 31 20Z','#a6d8ff')+p('M97 108 H63 Q48 108 48 92 V75 H81 Q94 75 94 62 H109 V89 Q109 108 97 108Z','#ffdc68')+c(58,31,4,'#2866a0')+c(70,97,4,'#9c6b22'))
add('juicessh','JuiceSSH',D,OR,r(21,27,86,74,10,'#3d3028')+s('M34 47 L50 64 L34 81 M60 81 H84','#ffcc86',6)+bolt('#ffad46').replace('M70 20 L40 68 H59 L52 108 L91 54 H69 Z','M91 36 L78 57 H89 L85 71 L103 50 H92Z'))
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
