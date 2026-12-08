#!/usr/bin/env python3
"""Ícones próprios e componentes reais do diagnóstico Uai Glass 1.0.23."""
import json, xml.etree.ElementTree as ET
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/round16'; g.made.clear(); BASE=g.ROOT/'app/src/main'
entries_new=[]
PUR=('#c5b5ff','#6451d2'); TEAL=('#79ddd8','#087b9d'); OR=('#ffbd80','#ef681a'); RED=('#ff8585','#d32840')
def add(key,label,category,colors,mark,component):
    g.tile(key,colors,mark)
    entries_new.append(dict(drawable='glass_'+key,label=label,category=category,components=[component]))
# Original stylized pictograms, not extracted vendor artwork.
add('bilibili','bilibili','Vídeos e mídia',PINK,
    s('M44 35 L35 22 M84 35 L93 22',W,6)+r(24,36,80,63,15)+r(32,44,64,44,10,'#e74183')+s('M43 61 L51 56 M85 61 L77 56',W,6)+s('M53 73 Q64 81 75 73',W,4)+r(35,96,12,8,4)+r(81,96,12,8,4),
    'com.bilibili.app.in/tv.danmaku.bili.MainActivityV2')
add('business_suite','Business Suite','Redes sociais e comunicação',LIGHT,
    '<defs><linearGradient id="suite" x1="0%" y1="100%" x2="100%" y2="0%"><stop stop-color="#12c3f0"/><stop offset="1" stop-color="#123ba3"/></linearGradient></defs>'+ '<path d="M37 35 A39 39 0 1 1 34 91 L61 65Z" fill="url(#suite)"/>'+p('M37 35 L64 65 L34 91 Q13 62 37 35Z','#1878de')+p('M47 33 A34 34 0 1 1 47 96 L77 65Z','#f2f8ff'),
    'com.facebook.pages.app/com.facebook.pages.app.auth.PagesManagerLoginActivity')
add('dragons','Dragons','Jogos e plataformas',('#7d4356','#28152c'),
    p('M27 104 Q20 77 39 58 L26 27 L54 43 Q67 31 79 32 L96 18 L94 44 L108 58 L87 69 L95 81 L76 87 L62 73 Q42 82 46 105Z','#ffc675')+p('M27 104 Q20 77 39 58 L26 27 L54 43 L48 62 Q32 75 35 104Z','#e97b46')+p('M75 47 L91 52 L77 57Z','#4c2639')+p('M93 77 Q110 82 105 101 Q96 90 90 95Z','#ff9359'),
    'com.kabam.doamobile/com.kabam.doamobile.DoamActivity')
add('elevenlabs','ElevenLabs','Inteligência artificial',LIGHT,
    r(42,25,14,78,5,'#192129')+r(72,25,14,78,5,'#192129'),
    'io.elevenlabs.coreapp/io.elevenlabs.coreapp.MainActivity')
add('flightaware','FlightAware','Transporte e viagens',('#6eb8fa','#163e80'),
    ring(64,64,42,'#94cfff',2)+ring(64,64,29,'#94cfff',2)+s('M64 22 V106 M22 64 H106','#94cfff',2)+p('M61 18 Q64 13 67 18 L72 48 L103 70 V80 L71 68 L69 92 L82 101 V107 L64 102 L46 107 V101 L59 92 L57 68 L25 80 V70 L56 48Z'),
    'com.flightaware.android.liveFlightTracker/com.flightaware.android.liveFlightTracker.splash.SplashActivity')
add('kwai_lite','Kwai Lite','Vídeos e mídia',OR,
    c(45,40,18)+c(76,40,18)+c(45,40,7,'#ef7b36')+c(76,40,7,'#ef7b36')+r(25,56,65,43,12)+p('M88 68 L105 58 V97 L88 86Z')+r(57,90,54,22,10,'#fff1db')+t('LITE',84,105,12,'#b94c18'),
    'kwai.lite.video/com.yxcorp.gifshow.tiny.TinyLaunchActivity')
add('meta_ai','Meta AI','Inteligência artificial',LIGHT,
    '<defs><linearGradient id="meta" x1="0%" y1="0%" x2="100%" y2="100%"><stop stop-color="#0878ff"/><stop offset=".5" stop-color="#7b47f4"/><stop offset="1" stop-color="#e06fc2"/></linearGradient></defs><circle cx="64" cy="64" r="35" fill="none" stroke="url(#meta)" stroke-width="15"/>',
    'com.facebook.stella/com.facebook.wearable.companion.silverstone.main.view.SilverstoneMainActivity')
add('nova_launcher','Nova Launcher','Utilitários Android',RED,
    p('M64 20 L105 52 V98 Q105 105 98 105 H30 Q23 105 23 98 V52Z')+p('M38 64 L64 44 L90 64Z','#e54348')+r(39,72,12,12,3,'#e54348')+r(58,72,12,12,3,'#e54348')+r(77,72,12,12,3,'#e54348')+r(58,91,12,14,3,'#e54348'),
    'com.teslacoilsw.launcher/com.teslacoilsw.launcher.NovaShortcutHandler')
add('nova_prime','Nova Launcher Prime','Utilitários Android',('#ffcc70','#c98b24'),
    p('M64 21 L104 52 V96 Q104 103 97 103 H31 Q24 103 24 96 V52Z','#fff6df')+p('M38 63 L64 43 L90 63Z','#ca8625')+p('M64 66 L69 78 L82 79 L72 88 L75 101 L64 94 L53 101 L56 88 L46 79 L59 78Z','#ca8625'),
    'com.teslacoilsw.launcher.prime/com.teslacoilsw.launcher.prime.NovaLauncherPrimeActivity')
add('uai_flow','Uai Flow','AL Sistemas',PUR,
    p('M20 46 L64 24 L108 46 L64 68Z','#fff')+p('M20 63 L64 85 L108 63 V75 L64 97 L20 75Z','#c8ddff')+p('M20 83 L64 105 L108 83 V92 L64 114 L20 92Z','#9caef4'),
    'alsistemas.uaiflow/alsistemas.uaiflow.MainActivity')
add('yoosee','Yoosee','Casa inteligente',TEAL,
    r(23,32,82,64,16)+r(32,42,64,44,11,'#176b99')+c(64,64,20,'#9bdcfc')+c(64,64,13,'#12334e')+c(59,58,5,'#e9faff')+r(48,97,32,8,4),
    'com.yoosee/com.jwkj.activity.LogoActivity')
corrections={
 'glass_magalu':'com.luizalabs.mlapp/com.luizalabs.mlapp.home.ui.MainActivity',
 'glass_picpay':'com.picpay/com.picpay.PicpayIconAlias',
}
cat=BASE/'assets/catalog.json'; old=json.loads(cat.read_text()); newnames={e['drawable'] for e in entries_new}; entries=[e for e in old if e['drawable'] not in newnames]
assert len(newnames)==11
for e in entries:
    if e['drawable'] in corrections and corrections[e['drawable']] not in e['components']:
        e['components'].append(corrections[e['drawable']])
entries+=entries_new
components=[c for e in entries for c in e['components']]; assert len(components)==len(set(components))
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
# Persist regression fixture for the 13 observed missing/partial components.
fixture={e['components'][0]:e['drawable'] for e in entries_new};fixture.update({comp:name for name,comp in corrections.items()})
(g.ROOT/'artwork/round16/diagnostico_1_0_23.json').write_text(json.dumps(fixture,ensure_ascii=False,indent=2)+'\n')
print(f'{len(entries_new)} novos; {len(entries)} total; {len(components)} associações')
