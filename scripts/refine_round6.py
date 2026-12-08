#!/usr/bin/env python3
"""Última rodada: 28 recursos restantes, sem alterar catálogo ou associações."""
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK
import json, xml.etree.ElementTree as ET
import re

g.SVG=g.ROOT/'artwork/refined_v6'
g.made.clear()
PUR=('#ac9cf7','#5742ba'); TEAL=('#67dedf','#087e97'); RED=('#ff827a','#cd324a'); ORANGE=('#ffc275','#e56823'); NAVY=('#6385b9','#1f345b')
marks={
'accubattery':(LEAF,r(24,37,77,54,9)+r(101,52,7,24,3)+r(32,45,61,38,4,'#148d52')+p('M67 45 L48 65 H63 L57 83 L81 59 H65Z')),
'devcheck':(NAVY,r(27,27,74,74,13,'#eaf4ff')+r(35,35,58,58,8,'#315b89')+''.join(s(f'M{x} 19 V27 M{x} 101 V109',W,3) for x in (43,64,85))+''.join(s(f'M19 {y} H27 M101 {y} H109',W,3) for y in (43,64,85))+s('M41 67 H50 L57 49 L69 81 L77 61 H87','#9fe6ed',5)),
'dreamina':(PUR,p('M64 18 Q69 50 101 64 Q69 78 64 110 Q59 78 27 64 Q59 50 64 18Z')+p('M94 24 Q97 38 110 41 Q97 45 94 58 Q91 45 78 41 Q91 38 94 24Z','#a8f2fb')+c(34,35,4,'#e2d5ff')),
'indeed':(SKY,s('M40 43 Q64 19 87 38',W,5)+c(65,53,9)+r(57,67,16,36,7)),
'fm_radio':(BLACK,s('M39 36 L89 20',W,4)+r(23,36,82,66,12,'#dae4ef')+r(32,44,64,14,4,'#4a6b8d')+c(47,79,15,'#344b68')+ring(47,79,9,'#95b6d8',2)+c(85,76,8,'#344b68')+s('M85 70 V75','#e6f4ff',2)),
'podcasts':(PUR,ring(64,53,33,W,4)+ring(64,53,23,W,4)+c(64,53,9)+r(54,69,20,37,9)),
'swiftkey':(SKY,r(19,34,90,59,13,'#edf8ff')+''.join(r(x,y,10,9,2,'#438acb') for x in (29,43,57,71,85) for y in (45,58))+r(42,73,44,8,3,'#438acb')+s('M33 50 L58 63 L87 48','#f5b951',3)),
'wallpapers':(LIGHT,r(21,26,86,76,12,'#487eb6')+c(83,47,10,'#ffe48a')+p('M22 90 L48 53 L70 80 L82 66 L107 93 V102 H22Z','#bce9db')+p('M22 95 L44 72 L65 95Z','#77c6b2')),
'moto_livewallpaper':(NAVY,c(64,64,43,'#8ecbff')+p('M24 74 Q46 34 64 67 Q83 100 104 52 Q106 88 86 101 Q56 117 32 93Z','#786be2')+p('M30 87 Q55 60 75 87 Q87 100 101 82 Q88 106 64 107 Q43 107 30 87Z','#e8c8ff')+c(83,35,5)),
'moto_help':(SKY,c(64,64,40)+s('M49 49 Q49 34 64 34 Q81 34 81 49 Q81 59 69 65 Q64 68 64 77','#266cba',7)+c(64,91,4.5,'#266cba')),
'moto_appbox':(TEAL,p('M23 42 L64 23 L105 42 L64 61Z','#ecfbff')+p('M23 42 L64 61 V106 L23 86Z','#bceaf5')+p('M105 42 L64 61 V106 L105 86Z','#73c9df')+s('M44 32 L85 51', '#268daa',4)),
'moto_games':(PUR,p('M35 40 H93 Q103 40 108 66 L111 83 Q112 101 98 98 L78 80 H50 L30 98 Q16 101 17 83 L20 66 Q25 40 35 40Z')+s('M44 51 V71 M34 61 H54','#634ac4',5)+c(83,56,5,'#634ac4')+c(94,67,5,'#634ac4')),
'moto':(SKY,c(64,64,43,'#eaf4ff')+p('M25 83 L42 38 L64 68 L86 38 L103 83 H92 L84 60 L64 87 L44 60 L36 83Z','#2767aa')),
'moto_store':(SKY,r(27,43,74,57,12)+s('M48 45 V38 A16 16 0 0 1 80 38 V45',W,5)+p('M42 78 L51 56 L64 71 L77 56 L86 78 H79 L75 67 L64 82 L53 67 L49 78Z','#2779cf')),
'pixlr':(TEAL,p('M31 87 L75 27 L97 47 L53 107Z','#f5fcff')+p('M31 87 L53 107 L24 111Z','#ffd384')+s('M34 36 H56 M45 25 V47',W,4)+c(97,82,5,'#c8f8ff')),
'snaptube':(ORANGE,r(22,30,84,67,16,'#fff8e6')+p('M58 42 H70 V65 H86 L64 87 L42 65 H58Z','#e88320')),
'zedge':(PUR,p('M30 30 H99 V42 L51 87 H99 V101 H29 V88 L77 44 H30Z')+c(99,30,4,'#c8c1ff')),
'vivo':(PUR,t('vivo',64,78,36)),
'yougov':(RED,c(64,64,40)+t('You',64,60,24,'#c63848')+t('Gov',64,84,24,'#c63848')),
'dimo':(LEAF,r(25,36,78,58,13,'#f3fff7')+r(78,54,25,23,6,'#93dcae')+c(87,65,3,'#268f55')+s('M33 44 H68','#89d6a5',4)),
}
# Preserve the remaining recognizable historical pictograms, but use the common
# silhouette and remove the duplicate shadow. Distinct apps retain their colors.
ns={'s':'http://www.w3.org/2000/svg'}
# Fixed scope from v1.0.18; subsequent catalog expansion must not change it.
remaining={'glass_yougov', 'glass_podcasts', 'glass_pixlr', 'glass_freereels', 'glass_accubattery', 'glass_snaptube', 'glass_fm_radio', 'glass_wallpapers', 'glass_zedge', 'glass_moto', 'glass_dreamina', 'glass_hello_feed', 'glass_moto_appbox', 'glass_hello_you', 'glass_goodshort', 'glass_indeed', 'glass_glint_reels', 'glass_moto_livewallpaper', 'glass_devcheck', 'glass_dimo', 'glass_swiftkey', 'glass_muse', 'glass_vivo', 'glass_netshort', 'glass_moto_help', 'glass_moto_store', 'glass_plotpop', 'glass_moto_games'}
assert len(remaining)==28
for name in sorted(remaining):
    key=name.removeprefix('glass_')
    if key in marks:
        colors,mark=marks[key]
    else:
        root=ET.parse(g.ROOT/'artwork/round10'/f'{name}.svg').getroot()
        colors=tuple(x.attrib['stop-color'] for x in root.findall("s:defs/s:linearGradient[@id='bg']/s:stop",ns))
        children=list(root.find('s:g',ns))
        assert children[4].tag.endswith('}g') and 'opacity' in children[4].attrib
        mark=''.join(ET.tostring(x,encoding='unicode') for x in children[5:])
        mark=re.sub(r'\bns0:', '', mark).replace(' xmlns:ns0="http://www.w3.org/2000/svg"','')
        mark=re.sub(r'font-size="(10|11|12|13|14)"',lambda m:f'font-size="{int(m.group(1))+2}"',mark)
    g.tile(key,colors,mark)
assert set(g.made)==remaining
print(f'{len(g.made)} ícones refinados; {len(marks)} pictogramas redesenhados.')
