#!/usr/bin/env python3
"""30 novos ícones, renderizador compartilhado. Preserva entradas anteriores, exceto migração dedicada do Firefox."""
import json, xml.etree.ElementTree as ET
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/round11'
g.made.clear()
BASE=g.ROOT/'app/src/main'
ORANGE=('#ffb66e','#e34b25'); RED=('#ff797e','#c91539'); PUR=('#b2a1ff','#5943be'); TEAL=('#7ee6d9','#087f8c'); NAVY=('#7191c7','#243653'); BLUE=('#76c9ff','#1566ce')
items=[]
def add(key,label,category,colors,mark,*components):
    g.tile(key,colors,mark)
    items.append(dict(drawable='glass_'+key,label=label,category=category,components=list(components)))
B='Navegadores'
add('firefox','Firefox',B,PUR,c(64,66,37,'#4435a7')+p('M33 44 Q27 26 42 18 L49 39 Q69 27 86 42 Q74 34 57 48 Q42 64 57 82 Q75 96 91 73 Q101 53 91 37 Q114 52 105 80 Q95 106 64 107 Q24 104 23 69 Q23 54 33 44Z','#ff9e32')+p('M39 42 L44 25 L56 47 L75 48 L62 62 L45 60Z','#ffe2a1'),'org.mozilla.firefox/org.mozilla.firefox.App','org.mozilla.firefox/org.mozilla.fenix.HomeActivity')
add('brave','Brave',B,ORANGE,p('M24 34 L41 20 L50 29 H78 L87 20 L104 34 L98 72 L87 92 L64 108 L41 92 L30 72Z')+p('M39 44 L52 37 H76 L89 44 L83 67 L72 73 L82 84 L64 96 L46 84 L56 73 L45 67Z','#e75a36')+p('M49 53 L59 55 L52 61Z M79 53 L69 55 L76 61Z M56 69 H72 L64 78Z'),'com.brave.browser/com.google.android.apps.chrome.Main')
add('edge','Microsoft Edge',B,LIGHT,p('M104 85 Q85 105 57 103 Q22 101 22 66 Q22 38 51 27 Q83 15 102 41 Q110 52 104 65 Q94 48 77 54 Q60 59 66 76 Q75 91 104 85Z','#147ac6')+p('M22 65 Q22 34 55 25 Q90 16 106 45 Q113 60 103 67 Q97 47 76 51 Q57 50 45 67 Q35 80 42 93 Q22 83 22 65Z','#24b9ad'),'com.microsoft.emmx/com.microsoft.ruby.Main')
add('opera','Opera',B,RED,ring(64,64,34,W,15),'com.opera.browser/com.opera.Opera')
add('vivaldi','Vivaldi',B,RED,c(64,64,43)+p('M36 39 Q33 35 39 34 H53 L65 68 L78 43 Q85 32 95 40 Q101 47 95 55 L72 89 Q65 101 58 89Z','#d83247'))
A='Inteligência artificial'
add('claude','Claude',A,('#eab18f','#bc6a4c'),''.join(s(f'M64 64 L{x} {y}',W,7) for x,y in [(64,23),(87,29),(103,43),(106,66),(97,87),(76,104),(53,106),(31,91),(22,69),(26,44),(44,30)]))
add('perplexity','Perplexity',A,TEAL,s('M35 25 L93 76 V102 L64 82 L35 102 V76 L93 25 V76 H35Z M64 21 V108',W,4.8))
add('copilot','Microsoft Copilot',A,LIGHT,p('M25 64 L45 29 Q52 18 64 29 L83 51 L65 75 L47 60Z','#397de4')+p('M64 29 Q77 20 88 32 L108 59 L81 81 L65 62 L83 51Z','#4abfa4')+p('M25 64 L47 60 L65 75 L44 101 Q33 111 23 96 L18 79Z','#9b78e9')+p('M65 75 L81 81 L108 59 L108 83 Q107 99 91 103 H44Z','#efab4b'))
add('deepseek','DeepSeek',A,SKY,p('M20 68 Q35 75 48 59 Q61 41 83 45 Q95 49 103 38 Q109 56 96 67 Q93 88 71 96 Q40 105 20 68Z')+c(78,61,3,'#1264d7')+p('M88 47 Q91 27 110 24 L105 41Z'))
add('grok','Grok',A,BLACK,s('M35 89 L93 31 M31 43 Q48 21 71 39 M57 90 Q82 107 99 82',W,9))
add('poe','Poe',A,PUR,p('M28 27 H100 Q109 27 109 38 V83 Q109 93 98 93 H62 L39 108 V93 H28 Q19 93 19 83 V38 Q19 27 28 27Z')+p('M64 39 L70 57 L89 64 L70 71 L64 90 L58 71 L39 64 L58 57Z','#7153d3'))
E='Foto e vídeo'
add('lightroom','Adobe Lightroom',E,BLACK,r(20,20,88,88,15,'#123456')+t('Lr',64,82,51,'#8fd5ff'),'com.adobe.lrmobile/com.adobe.lrmobile.LrMobileActivity')
add('photoshop_express','Photoshop Express',E,NAVY,r(20,20,88,88,15,'#072e56')+t('Ps',64,81,48,'#7bc9ff'))
add('snapseed','Snapseed',E,LIGHT,p('M28 100 Q18 43 94 22 Q114 75 58 100 Q40 107 28 100Z','#2ab963')+s('M28 103 Q44 74 82 45','#f5fff6',5)+p('M40 91 Q68 65 98 54 Q88 99 40 91Z','#149b53'),'com.niksoftware.snapseed/com.google.android.apps.snapseed.WelcomeScreenActivity','com.niksoftware.snapseed/com.niksoftware.snapseed.MainActivity')
add('inshot','InShot',E,PINK,s('M37 28 V83 Q37 92 46 92 H100 M28 43 H82 Q91 43 91 52 V100',W,9)+ring(64,64,16,W,6)+c(80,51,3))
add('vn','VN Editor',E,LIGHT,p('M20 38 H32 L44 77 L56 38 H68 L49 93 H39Z','#253246')+p('M73 38 H84 L99 72 V38 H110 V93 H99 L84 59 V93 H73Z','#253246'))
add('kinemaster','KineMaster',E,RED,c(64,64,43)+t('K',64,81,48,'#cf384c')+''.join(c(x,y,3.5,'#cf384c') for x,y in [(64,29),(97,53),(84,95),(44,95),(31,53)]))
add('alight_motion','Alight Motion',E,BLACK,''.join(s(f'M{30+i*6} {85-i*7} Q{48+i*5} {31+i*3} {77+i*3} {36+i*6} Q{112-i*3} {44+i*7} {91-i*4} {92-i*3}',color,6) for i,color in enumerate(['#6bf1c6','#36c4b7','#229c9e'])))
add('ibispaint','ibis Paint X',E,BLACK,ring(64,64,35,'#ffffff',4)+''.join(c(x,y,8,col) for x,y,col in [(64,28,'#f65d6e'),(90,40,'#f6b64e'),(99,68,'#ffec72'),(84,94,'#68d879'),(54,98,'#65c9ff'),(31,78,'#9a83ee'),(32,46,'#ec87c8')])+s('M45 82 L82 45',W,8)+p('M39 89 L45 73 L55 83Z'))
O='Viagem e atividades ao ar livre'
add('strava','Strava',O,ORANGE,p('M64 22 L25 83 H44 L64 50 L84 83 H103Z')+p('M66 83 H82 L92 99 L102 83 H115 L92 115Z','#ffd4a4'))
add('komoot','Komoot',O,LEAF,ring(64,64,39,W,6)+p('M32 83 L56 39 L69 63 L79 50 L98 83Z')+p('M56 39 L47 56 L56 53 L65 56Z','#69b96b'))
add('wikiloc','Wikiloc',O,LEAF,s('M27 83 Q40 27 63 53 T102 38',W,9)+c(27,83,8,'#f5e889')+c(102,38,8,'#f5e889')+s('M39 98 L57 83 L72 97 L95 75',W,4))
add('osmand','OsmAnd',O,ORANGE,p('M64 16 C43 16 30 32 30 49 Q30 70 64 111 Q98 70 98 49 C98 32 85 16 64 16Z')+p('M43 52 L62 31 L86 53 L76 69 L62 56 L50 72Z','#dc692e')+c(64,48,5),'net.osmand/net.osmand.plus.activities.MapActivity','net.osmand.plus/net.osmand.plus.activities.MapActivity')
add('organic_maps','Organic Maps',O,LEAF,p('M64 22 Q38 22 38 49 Q38 68 64 106 Q90 68 90 49 Q90 22 64 22Z')+p('M64 34 Q38 44 51 66 Q76 68 82 40 Q68 39 64 34Z','#24995d')+s('M53 65 L73 45','#a8f2ba',3))
add('alltrails','AllTrails',O,TEAL,s('M20 87 L49 39 L67 67 L82 29 L109 87 H20Z',W,6)+s('M38 105 Q68 89 90 104',W,5))
add('windy','Windy',O,RED,s('M24 50 H82 Q99 50 99 38 Q99 27 87 27 M24 65 H105 M24 80 H74 Q88 80 88 92 Q88 104 75 104',W,7))
U='Segurança e utilitários'
add('proton_mail','Proton Mail',U,PUR,r(21,32,86,65,12,'#ece6ff')+p('M21 39 L64 67 L107 39 V50 L64 81 L21 50Z','#8665da')+p('M21 52 L51 74 L21 90Z','#bba2f5'))
add('proton_vpn','Proton VPN',U,TEAL,p('M27 31 Q28 24 40 28 L102 49 Q111 53 104 65 L70 102 Q64 111 57 102 L25 49 Q20 41 27 31Z','#e8fffb')+p('M42 45 L85 58 L64 85Z','#24bfa8'))
add('gboard','Gboard',U,LIGHT,r(18,29,92,72,12,'#dde8f2')+c(64,47,12,'#4285f4')+t('G',64,53,16)+''.join(r(x,y,10,8,2,'#6f8eac') for x in (29,43,57,71,85) for y in (64,76))+r(45,89,38,5,2,'#6f8eac'),'com.google.android.inputmethod.latin/com.android.inputmethod.latin.setup.SetupActivity')
add('aegis','Aegis Authenticator',U,NAVY,p('M64 18 L103 34 V65 Q103 90 64 111 Q25 90 25 65 V34Z','#e5f1ff')+s('M45 82 L64 42 L83 82 M51 70 H77','#375785',7),'com.beemdevelopment.aegis/com.beemdevelopment.aegis.ui.MainActivity')
# Public historical component lists, candidates only (not device-verified).
extra={
 'glass_strava':'com.strava/com.strava.SplashActivity',
 'glass_komoot':'de.komoot.android/de.komoot.android.app.InspirationActivity',
 'glass_inshot':'com.camerasideas.instashot/com.camerasideas.instashot.DummyActivity',
 'glass_kinemaster':'com.nexstreaming.app.kinemasterfree/com.nextreaming.nexeditorui.MainActivity',
}
for item in items:
    if item['drawable'] in extra:item['components'].append(extra[item['drawable']])
assert len(items)==len({e['drawable'] for e in items})==30
cat=BASE/'assets/catalog.json'; old=json.loads(cat.read_text()); new={e['drawable'] for e in items}; entries=[e for e in old if e['drawable'] not in new]
# Migrate only the historical generic Firefox association to the dedicated icon.
for e in entries:
    if e['drawable']=='glass_browser':
        e['components']=[x for x in e['components'] if x!='org.mozilla.firefox/org.mozilla.fenix.HomeActivity']
assert not ({x for e in entries for x in e['components']} & {x for e in items for x in e['components']})
entries+=items
cat.write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
def xmlfile(tree,name):
    ET.indent(tree,space='    '); data=ET.tostring(tree,encoding='utf-8',xml_declaration=True)+b'\n'
    for where in ('assets','res/xml'):(BASE/where/name).write_bytes(data)
appfilter=ET.Element('resources'); drawable=ET.Element('resources'); values=ET.Element('resources'); arr=ET.SubElement(values,'string-array',name='icons');last=None
for e in entries:
    name=e['drawable'];category=e['category']
    if last!=category:ET.SubElement(drawable,'category',title=category);last=category
    ET.SubElement(drawable,'item',drawable=name);ET.SubElement(arr,'item').text=name
    for component in e['components']:
        comp='ComponentInfo{'+component+'}'; ET.SubElement(appfilter,'item',component=comp,drawable=name)
        if 'calendarPrefix' in e:ET.SubElement(appfilter,'calendar',component=comp,prefix=e['calendarPrefix'])
xmlfile(appfilter,'appfilter.xml');xmlfile(drawable,'drawable.xml');ET.indent(values,space='  ');(BASE/'res/values/icon_pack.xml').write_bytes(ET.tostring(values,encoding='utf-8',xml_declaration=True)+b'\n')
print(f'{len(items)} novos ícones; {sum(bool(e["components"]) for e in items)} com candidatos; {len(entries)} no catálogo')
