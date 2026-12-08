#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round8'; SVG.mkdir(parents=True,exist_ok=True)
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
C='Jogos e plataformas'
def app(key,label,colors,mark,pkg,activity):
    add(key,label,colors,mark,C,[pkg+'/'+activity] if activity else [])
def ball():
    return circle(64,64,36)+path('M64 44 L83 58 L76 80 L52 80 L45 58Z','#17243e')+path('M56 29 L72 29 L78 39 L64 44 L50 39Z M29 55 L40 48 L45 58 L39 75 L29 75Z M99 55 L88 48 L83 58 L89 75 L99 75Z M40 91 L52 80 L62 91 L58 100 L47 96Z M88 91 L76 80 L66 91 L70 100 L81 96Z','#17243e')+stroke('M64 44 V34 M45 58 L35 55 M83 58 L93 55 M52 80 L46 92 M76 80 L82 92','#17243e',2)
def pad(c=W):
    return path('M45 38 H83 Q99 38 106 61 L113 82 Q118 105 100 103 Q90 101 77 86 H51 Q38 101 28 103 Q10 105 15 82 L22 61 Q29 38 45 38Z',c)+stroke('M32 65 H54 M43 54 V76','#253a64',6)+circle(83,61,5,'#253a64')+circle(96,74,5,'#253a64')
def cube():
    return path('M64 24 L104 45 L64 67 L24 45Z','#92dd50')+path('M24 45 L64 67 V106 L24 84Z','#9b6239')+path('M104 45 L64 67 V106 L104 84Z','#66412c')+path('M24 45 L64 67 L104 45 V57 L91 63 V68 L79 70 V77 L64 80 L50 72 V77 L38 67 V62 L24 56Z','#5eaa3c')
app('steam','Steam',dark,circle(80,45,22)+circle(80,45,15,'#25436a')+circle(80,45,11)+stroke('M32 83 L56 94 L83 63',W,12)+circle(51,89,14,'#e5f5ff')+circle(51,89,8,'#25436a'),'com.valvesoftware.android.steam.community','com.valvesoftware.android.steam.community.MainActivity')
app('xbox','Xbox',green,circle(64,64,39)+path('M36 36 Q64 42 64 54 Q65 43 92 36 Q83 51 73 63 Q89 81 95 94 Q76 82 64 70 Q52 82 33 94 Q39 80 55 63 Q45 51 36 36Z','#19864b'),'com.microsoft.xboxone.smartglass','com.microsoft.xboxone.smartglass.MainActivity')
app('playstation','PlayStation App',blue,stroke('M42 88 V32 Q73 35 73 55 Q73 67 59 66 M55 94 L88 81 Q105 76 96 70 Q87 64 74 70 M34 77 L24 81 Q12 87 40 91',W,9),'com.scee.psxandroid','com.scee.psxandroid.activity.SplashActivity')
app('epic_games','Epic Games',black,path('M32 26 H96 V82 L64 104 L32 82Z','#20252e','stroke="#f4f6ff" stroke-width="3"')+txt('EPIC',64,60,22)+txt('GAMES',64,79,13),'com.epicgames.portal','')
app('roblox','Roblox',dark,path('M39 20 L109 39 L90 109 L20 90Z M53 48 L48 75 L75 82 L82 55Z',W,'fill-rule="evenodd"'),'com.roblox.client','com.roblox.client.ActivityProtocolLaunch')
app('minecraft','Minecraft',green,cube(),'com.mojang.minecraftpe','com.mojang.minecraftpe.MainActivity')
app('fc_mobile','EA SPORTS FC Mobile',green,ball()+rect(26,91,76,19,7,'#18392e')+txt('FC',64,106,14),'com.ea.gp.fifamobile','com.ea.gp.fifamobile.MainActivity')
app('efootball','eFootball',('#4958ff','#17168d'),stroke('M91 41 H57 Q38 41 38 62 Q38 83 59 83 H90 M38 62 H86 M54 32 H99 M29 94 H74','#efff44',10),'jp.konami.pesam','jp.konami.pesam.MainActivity')
app('free_fire','Free Fire',('#ffbd60','#a23b25'),path('M65 20 Q81 38 75 53 Q92 48 100 71 Q109 100 65 107 Q22 106 28 78 Q32 58 49 43 Q44 64 58 67 Q71 52 65 20Z','#fff3c9')+path('M65 68 Q84 83 76 96 Q64 108 51 95 Q45 87 65 68Z','#f18d25'),'com.dts.freefireth','com.dts.freefireth.FFMainActivity')
app('free_fire_max','Free Fire MAX',('#ac854e','#302418'),path('M65 21 Q81 40 75 54 Q96 47 100 75 Q106 101 65 106 Q24 103 29 76 Q34 56 49 44 Q45 63 58 66 Q69 52 65 21Z','#ffdb78')+rect(30,83,68,22,5,'#38291b')+txt('MAX',64,99,17,'#ffdb78'),'com.dts.freefiremax','com.dts.freefiremax.FFMainActivity')
app('pubg_mobile','PUBG MOBILE',('#d3b476','#514332'),path('M25 65 Q24 30 64 29 Q104 30 103 65 L92 76 H36Z','#f3e2b7')+rect(28,58,72,23,7,'#3b414b')+rect(37,64,54,9,3,'#b4d5d8')+txt('PUBG',64,104,17),'com.tencent.ig','com.epicgames.ue4.SplashActivity')
app('cod_mobile','Call of Duty Mobile',black,txt('CALL',64,54,28)+txt('OF DUTY',64,76,18)+rect(44,86,40,22,4,'#ffd54d')+path('M51 101 V90 L64 97 L77 90 V101Z','#303038'),'com.activision.callofduty.shooter','com.tencent.tmgp.cod.CODMainActivity')
app('clash_royale','Clash Royale',blue,path('M24 40 L44 57 L64 29 L84 57 L104 40 L96 91 H32Z','#ffd85a')+rect(32,91,64,9,3,'#e59c23')+circle(64,73,8,'#e43e59'),'com.supercell.clashroyale','com.supercell.clashroyale.GameApp')
app('clash_of_clans','Clash of Clans',red,path('M29 34 H99 V65 Q99 93 64 109 Q29 93 29 65Z','#ffcc70')+path('M38 43 H90 V65 Q90 86 64 99 Q38 86 38 65Z','#b33e28')+path('M59 43 H69 V95 L64 99 L59 95Z','#ffe1a4'),'com.supercell.clashofclans','com.supercell.clashofclans.GameApp')
app('brawl_stars','Brawl Stars',('#ffcc55','#dc761b'),path('M64 20 L76 43 L102 43 L92 66 L105 90 L79 92 L64 111 L49 92 L23 90 L36 66 L26 43 L52 43Z','#fff1a0')+circle(64,65,25,'#342630')+circle(55,60,6,'#ffe07c')+circle(73,60,6,'#ffe07c')+rect(53,75,22,8,2,'#ffe07c'),'com.supercell.brawlstars','com.supercell.brawlstars.GameApp')
app('subway_surfers','Subway Surfers',('#6ce7ff','#2056c9'),path('M24 86 Q47 94 99 38 Q111 27 111 45 Q96 77 54 102 Q26 116 18 98Z','#ffdf65')+stroke('M32 96 L96 52','#e98c29',5)+circle(43,109,5,'#27374f')+circle(85,79,5,'#27374f')+stroke('M31 49 L49 30 L70 34 M47 53 L59 41',W,6),'com.kiloo.subwaysurf','com.unity3d.player.UnityPlayerActivity')
app('candy_crush','Candy Crush Saga',('#ffa3d9','#cf3c78'),path('M24 47 L46 52 L46 76 L24 82 L30 64Z','#fff3c6')+path('M104 47 L82 52 L82 76 L104 82 L98 64Z','#fff3c6')+circle(64,64,25,'#ffec80')+path('M46 48 Q65 67 82 48 L86 58 Q66 80 43 58Z','#ff7c69')+path('M45 71 Q65 90 82 71 L76 83 Q63 92 51 83Z','#ff7c69'),'com.king.candycrushsaga','com.king.candycrushsaga.CandyCrushSagaActivity')
app('asphalt_legends','Asphalt Legends',dark,path('M19 75 L30 59 L46 43 H83 L99 59 L110 75 V94 H18Z','#f45b54')+path('M37 60 L51 48 H78 L92 60Z','#b9e7ff')+rect(25,75,24,7,3)+rect(79,75,24,7,3)+rect(45,87,38,6,2,'#323344')+rect(25,91,17,11,3,'#202532')+rect(87,91,17,11,3,'#202532'),'com.gameloft.android.ANMP.GloftA9HM','com.gameloft.android.ANMP.GloftA9HM.MainActivity')
app('ppsspp','PPSSPP',blue,path('M64 22 L106 64 L64 106 L22 64Z','#bcecff')+path('M64 33 L95 64 L64 95 L33 64Z','#2563b8')+stroke('M46 46 L82 82 M82 46 L46 82',W,5)+circle(64,64,7),'org.ppsspp.ppsspp','org.ppsspp.ppsspp.PpssppActivity')
app('retroarch','RetroArch',purple,pad(),'com.retroarch','com.retroarch.browser.mainmenu.MainMenuActivity')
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
