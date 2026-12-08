#!/usr/bin/env python3
"""Expansão de fabricantes e utilitários; componentes históricos são candidatos."""
import json, xml.etree.ElementTree as ET
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK
from math import cos,sin,pi

g.SVG=g.ROOT/'artwork/round12'; g.made.clear(); BASE=g.ROOT/'app/src/main'
OR=('#ffc474','#e87323'); PUR=('#bdadff','#6550c7'); TEAL=('#83e8dd','#078b99'); RED=('#ff9590','#d63749'); BLUE=('#80bcff','#2854bf'); NAVY=('#607caa','#202e52'); YEL=('#ffda72','#e6a126'); entries_new=[]
def add(key,label,category,colors,mark,*components):
    g.tile(key,colors,mark); entries_new.append(dict(drawable='glass_'+key,label=label,category=category,components=list(components)))
def lines(*ys,col=W): return ''.join(s(f'M35 {y} H93',col,5) for y in ys)
def chip(col=W): return r(31,31,66,66,9,col)+r(44,44,40,40,5,'#274c76')+''.join(s(f'M{i} 20 V31 M{i} 97 V108 M20 {i} H31 M97 {i} H108',col,5) for i in (44,64,84))
def wifi(col=W): return s('M20 47 Q64 9 108 47 M34 62 Q64 35 94 62 M49 77 Q64 65 79 77',col,7)+c(64,93,6,col)
def bag(col=W): return r(25,43,78,64,12,col)+s('M46 44 V33 Q46 18 64 18 Q82 18 82 33 V44',col,7)
def folder(col=W): return p('M18 36 Q18 29 25 29 H49 L60 41 H101 Q109 41 109 49 V96 Q109 103 101 103 H25 Q18 103 18 96Z',col)
S='Samsung'
add('samsung_internet','Samsung Internet',S,PUR,c(64,64,32)+s('M23 82 C-1 65 99 26 108 47 C120 72 40 110 23 82Z','#e2ddff',6)+c(64,64,26,'#7661d9')+s('M39 81 Q72 74 93 47',W,6),'com.sec.android.app.sbrowser/com.sec.android.app.sbrowser.SBrowserMainActivity')
add('samsung_notes','Samsung Notes',S,RED,r(28,20,72,88,9)+lines(43,59,75,col='#e29b9e')+p('M58 93 L88 57 L98 65 L67 101 L54 104Z','#b73348'),'com.samsung.android.app.notes/com.samsung.android.app.notes.memolist.MemoListActivity')
add('samsung_myfiles','Samsung Meus Arquivos',S,YEL,folder('#fff6d7')+p('M18 54 H110 L101 99 Q100 105 94 105 H26Z','#ffffff'),'com.sec.android.app.myfiles/com.sec.android.app.myfiles.external.ui.MainActivity','com.sec.android.app.myfiles/com.sec.android.app.myfiles.MainActivity','com.sec.android.app.myfiles/com.sec.android.app.myfiles.common.MainActivity')
add('samsung_gallery','Samsung Galeria',S,PINK,''.join(f'<ellipse cx="64" cy="42" rx="15" ry="27" transform="rotate({a} 64 64)" fill="white" fill-opacity=".86"/>' for a in range(0,360,60))+c(64,64,10,'#ffb9bf'),'com.sec.android.gallery3d/com.samsung.android.gallery.app.activity.GalleryActivity','com.sec.android.gallery3d/com.sec.android.gallery3d.app.GalleryActivity')
add('galaxy_store','Galaxy Store',S,PUR,bag()+p('M44 70 H84 L64 91Z','#8d65d5')+c(51,63,5,'#8d65d5')+c(77,63,5,'#8d65d5'),'com.sec.android.app.samsungapps/com.sec.android.app.samsungapps.SamsungAppsMainActivity')
add('samsung_health','Samsung Health',S,LEAF,c(80,30,11)+s('M43 55 L65 44 L80 60 L99 60 M65 44 L55 77 L78 100 M55 77 L32 100',W,10),'com.sec.android.app.shealth/com.samsung.android.app.shealth.home.HomeMainActivity')
add('galaxy_wearable','Galaxy Wearable',S,BLUE,r(48,12,32,104,12,'#b6d7ff')+r(34,33,60,62,18)+r(40,39,48,50,13,'#2b5099')+s('M64 49 V65 L76 73',W,5),'com.samsung.android.app.watchmanager/com.samsung.android.app.watchmanager.setupwizard.SetupWizardWelcomeActivity')
add('smartthings','SmartThings',S,SKY,''.join(s(f'M64 64 L{x} {y}',W,5) for x,y in [(64,27),(99,50),(86,98),(42,98),(29,50)])+''.join(c(x,y,9) for x,y in [(64,27),(99,50),(86,98),(42,98),(29,50)])+c(64,64,13),'com.samsung.android.oneconnect/com.samsung.android.oneconnect.ui.SCMainActivity')
add('smart_switch','Samsung Smart Switch',S,TEAL,r(23,22,36,68,7,'#d7fff9')+r(69,38,36,68,7)+s('M45 101 H17 M17 101 L27 91 M17 101 L27 111 M83 26 H110 M110 26 L100 16 M110 26 L100 36',W,5),'com.sec.android.easyMover/com.sec.android.easyMover.DistributionActivity')
add('sound_assistant','Sound Assistant',S,NAVY,''.join(s(f'M{x} 28 V100',W,5)+c(x,y,9,'#9fd8ff') for x,y in [(34,48),(54,75),(74,39),(94,86)]),'com.samsung.android.soundassistant/com.sec.android.soundassistant.activities.MainActivity')
X='Xiaomi'
add('xiaomi_home','Xiaomi Home',X,TEAL,p('M17 58 L64 19 L111 58 H100 V104 H28 V58Z')+s('M44 67 Q64 48 84 67 M52 79 Q64 68 76 79','#0f9c91',6)+c(64,89,4,'#0f9c91'),'com.xiaomi.smarthome/com.xiaomi.smarthome.SmartHomeMainActivity')
add('mi_security','Xiaomi Segurança',X,LEAF,p('M64 19 L103 35 V66 Q103 88 64 110 Q25 88 25 66 V35Z')+p('M68 35 L46 68 H62 L56 94 L83 59 H67Z','#28a65c'),'com.miui.securitycenter/com.miui.securitycenter.MainActivity','com.miui.securitycenter/com.miui.securityscan.MainActivity')
add('mi_scanner','Xiaomi Scanner',X,BLUE,s('M23 46 V24 H45 M83 24 H105 V46 M105 82 V104 H83 M45 104 H23 V82',W,7)+''.join(r(x,y,10,10,1) for x,y in [(35,35),(45,35),(35,45),(83,35),(73,35),(83,45),(35,83),(45,83),(35,73),(73,73),(83,83),(83,73)])+s('M24 64 H104','#a4eaff',4),'com.xiaomi.scanner/com.xiaomi.scanner.app.ScanActivity')
add('getapps','Xiaomi GetApps',X,OR,bag()+s('M49 75 H79 M64 60 V90','#e97727',7),'com.xiaomi.mipicks/com.xiaomi.market.ui.MarketTabActivity')
add('mi_themes','Xiaomi Temas',X,PINK,p('M25 30 L50 22 L64 35 L78 22 L103 30 L112 52 L91 64 L85 54 V105 H43 V54 L37 64 L16 52Z')+p('M48 23 Q64 53 80 23 L72 28 Q64 40 56 28Z','#ef87a8'))
add('mi_remote','Mi Remote',X,SKY,r(41,18,46,92,16)+c(64,41,9,'#e45861')+ring(64,67,13,'#377ccb',5)+c(64,67,4,'#377ccb')+r(54,90,20,5,2,'#377ccb'))
U='Utilitários Android'
add('fdroid','F-Droid',U,LEAF,s('M47 35 L38 20 M81 35 L90 20',W,5)+r(25,37,78,56,15)+c(45,54,5,'#268645')+c(83,54,5,'#268645')+r(36,74,56,13,4,'#c9e8bd')+s('M19 49 V78 M109 49 V78',W,7),'org.fdroid.fdroid/org.fdroid.fdroid.views.main.MainActivity','org.fdroid.fdroid/org.fdroid.fdroid.FDroid')
add('aurora_store','Aurora Store',U,PUR,bag('#e9e5ff')+p('M38 87 L62 55 L90 87 H78 L62 68 L48 87Z','#7356cf'))
add('kde_connect','KDE Connect',U,SKY,r(19,24,67,49,5)+r(25,30,55,37,3,'#286ebc')+s('M52 73 V84 M34 84 H70',W,5)+r(76,49,32,58,7,'#eef8ff')+r(82,56,20,39,3,'#48b4e9')+c(92,101,2,'#286ebc'),'org.kde.kdeconnect_tp/org.kde.kdeconnect.UserInterface.MaterialActivity')
add('localsend','LocalSend',U,TEAL,ring(64,64,39,W,5)+ring(64,64,24,W,4)+p('M42 54 L96 34 L76 91 L61 68Z')+s('M61 68 L96 34','#1b9d8f',3))
add('cpu_z','CPU-Z',U,PUR,chip()+t('Z',64,77,34,'#e4d9ff'))
add('aida64','AIDA64',U,RED,p('M64 15 L112 104 H89 L64 51 L39 104 H16Z')+r(44,76,40,11,3)+t('64',64,100,15,'#d63749'))
add('device_info_hw','Device Info HW',U,NAVY,chip()+s('M54 54 H74 M54 64 H74 M54 74 H74','#b9eaff',3))
add('ampere','Ampere',U,OR,r(39,30,50,78,8)+r(53,20,22,10,3)+p('M68 40 L48 72 H62 L57 98 L82 62 H67Z','#e97727'))
add('wifi_analyzer','WiFi Analyzer',U,SKY,wifi()+s('M20 105 H108','#9de2ff',4))
add('network_analyzer','Network Analyzer',U,NAVY,s('M30 35 L98 35 L64 96 Z M64 64 L30 35 M64 64 L98 35 M64 64 V96',W,5)+''.join(c(x,y,9,'#97e4ff') for x,y in [(30,35),(98,35),(64,96),(64,64)]))
add('speedtest','Speedtest',U,BLACK,s('M22 83 A42 42 0 1 1 106 83',W,7)+s('M64 77 L88 42','#59e4ce',6)+c(64,77,7,'#59e4ce')+r(43,92,42,6,3,'#b9d6dd'))
add('fing','Fing',U,TEAL,ring(64,64,39,W,5)+ring(64,64,24,W,4)+s('M64 64 L90 39',W,5)+c(64,64,6)+c(81,81,5,'#bdfcf1'))
add('tailscale','Tailscale',U,BLACK,''.join(c(x,y,8,'#ffffff' if (x,y) in [(40,64),(64,64),(88,64),(64,40),(64,88)] else '#7d8796') for x in (40,64,88) for y in (40,64,88)))
add('syncthing','Syncthing',U,BLUE,ring(64,64,39,W,5)+s('M41 43 L87 52 L65 91 Z',W,5)+c(41,43,9)+c(87,52,9)+c(65,91,9))
assert len(entries_new)==len({e['drawable'] for e in entries_new})==30
cat=BASE/'assets/catalog.json'; old=json.loads(cat.read_text()); newnames={e['drawable'] for e in entries_new}; entries=[e for e in old if e['drawable'] not in newnames]
# Move only the four explicit existing OEM mappings to the corresponding dedicated artwork.
migrate={'glass_notes':{'com.samsung.android.app.notes/com.samsung.android.app.notes.memolist.MemoListActivity'},'glass_files':{'com.sec.android.app.myfiles/com.sec.android.app.myfiles.external.ui.MainActivity'},'glass_gallery':{'com.sec.android.gallery3d/com.samsung.android.gallery.app.activity.GalleryActivity'},'glass_security':{'com.miui.securitycenter/com.miui.securitycenter.MainActivity'}}
for e in entries: e['components']=[x for x in e['components'] if x not in migrate.get(e['drawable'],set())]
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
