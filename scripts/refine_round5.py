#!/usr/bin/env python3
"""Refinamento visual de jogos e apps brasileiros; não modifica associações."""
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,LIGHT,BLACK,SKY,LEAF,PINK
import xml.etree.ElementTree as ET
import re

g.SVG=g.ROOT/'artwork/refined_v5'
g.made.clear()
PUR=('#a78af5','#6544bd'); RED=('#ff777a','#bf233d'); GOLD=('#ffe498','#bf8033'); TEAL=('#65e5df','#078b95'); NAVY=('#497cae','#172c53'); ORANGE=('#ffb75f','#e76b19')
# Novos pictogramas específicos. Os demais preservam a silhueta reconhecível,
# removem a sombra duplicada e recebem a base vetorial comum.
marks={
 'steam':(NAVY,ring(82,43,23,W,7)+ring(82,43,13,'#c6e6ff',4)+s('M28 76 L53 88 L72 60',W,12)+ring(53,88,15,W,6)+s('M29 75 L51 87','#c8e6ff',5)),
 'xbox':(LEAF,c(64,64,42)+p('M32 38 Q64 41 64 54 Q64 41 96 38 Q84 54 74 64 Q90 83 96 94 Q76 84 64 71 Q52 84 32 94 Q38 82 54 64 Q43 53 32 38Z','#157b42')),
 'minecraft':(LEAF,p('M64 20 L105 43 L64 67 L23 43Z','#a4e85d')+p('M23 43 L64 67 V108 L23 84Z','#a46d43')+p('M105 43 L64 67 V108 L105 84Z','#754b34')+p('M23 43 L64 67 L105 43 V57 L93 64 V73 L80 80 V72 L64 82 L51 75 V82 L38 74 V64 L23 57Z','#5fba48')+p('M42 32 L55 39 L47 44 L34 37Z M72 31 L87 39 L78 44 L63 36Z','#73c342')+p('M33 74 L44 80 V88 L33 82Z M51 87 L58 91 V98 L51 94Z','#c28a54')+p('M79 85 L92 77 V85 L79 93Z','#97633f')),
 'roblox':(BLACK,'<path d="M39 19 L110 39 L89 110 L18 89Z M52 48 L47 76 L76 83 L82 54Z" fill="#ffffff" fill-rule="evenodd"/>'),
 'epic_games':(BLACK,p('M25 25 H103 V83 L64 108 L25 83Z','#f3f6fb')+p('M30 30 H98 V80 L64 102 L30 80Z','#242932')+t('EPIC',64,61,26)+t('GAMES',64,81,15)),
 'clash_royale':(SKY,p('M21 39 L43 57 L64 28 L85 57 L107 39 L97 92 H31Z','#ffd66a')+p('M64 28 L85 57 L107 39 L97 92 H64Z','#ecaa37')+r(31,91,66,10,4,'#fff1a2')+c(64,74,9,'#df4262')+c(61,71,3,'#ffb2af')),
 'clash_of_clans':(RED,p('M25 29 H103 V64 Q103 94 64 110 Q25 94 25 64Z','#ffdb88')+p('M34 39 H94 V64 Q94 86 64 100 Q34 86 34 64Z','#c44a37')+p('M64 39 H94 V64 Q94 86 64 100Z','#983527')+r(59,40,10,53,2,'#ffe3a1')),
 'free_fire':(BLACK,p('M65 18 Q83 41 74 57 Q94 48 102 74 Q110 105 64 109 Q20 105 27 76 Q32 54 48 42 Q44 63 58 68 Q73 49 65 18Z','#ffc86c')+p('M65 66 Q86 89 76 100 Q64 111 51 100 Q43 88 65 66Z','#ed7733')),
 'free_fire_max':(('#96723e','#2c2420'),p('M65 17 Q84 39 75 55 Q95 46 101 70 Q109 98 65 104 Q23 99 29 72 Q34 54 49 42 Q45 61 58 65 Q71 48 65 17Z','#ffe398')+r(28,82,72,26,6,'#392d24')+t('MAX',64,101,20,'#ffe398')),
 'asphalt_legends':(BLACK,p('M17 75 L30 58 L46 40 H82 L98 58 L111 75 V94 H17Z','#ef4e55')+p('M37 58 L51 46 H77 L91 58Z','#ccecff')+r(24,74,25,8,3)+r(79,74,25,8,3)+r(45,85,38,7,3,'#242c36')+r(24,92,18,10,3,'#1c2531')+r(86,92,18,10,3,'#1c2531')),
 'ppsspp':(SKY,p('M64 20 L108 64 L64 108 L20 64Z','#d5efff')+p('M64 29 L99 64 L64 99 L29 64Z','#3677c9')+p('M64 39 L76 51 L64 63 L52 51Z M39 64 L51 52 L63 64 L51 76Z M89 64 L77 52 L65 64 L77 76Z M64 89 L52 77 L64 65 L76 77Z','#f5fbff')),
 'govbr':(LIGHT,t('gov.br',64,74,29,'#1759ae')+r(26,83,25,6,3,'#f8c747')+r(54,83,25,6,3,'#2eb86a')+r(82,83,20,6,3,'#53a5ec')),
 'meu_inss':(LEAF,c(64,53,35,'#f4fbef')+p('M28 53 L64 29 L100 53 L64 77Z','#30a65b')+c(64,53,16,'#2466b5')+s('M50 51 Q66 45 78 57','#f6faff',3)+t('INSS',64,105,22)),
 'sus_digital':(TEAL,p('M48 21 H80 V48 H107 V80 H80 V107 H48 V80 H21 V48 H48Z')+s('M32 65 H49 L58 52 L70 77 L80 61 H96','#138f98',5)),
 'mg_app':(RED,p('M64 21 L108 97 H20Z','#fff7f5')+p('M64 42 L88 84 H40Z','#c92e42')+t('MG',64,113,17)),
 'copasa':(SKY,p('M64 20 Q38 54 29 73 Q19 106 64 110 Q109 106 99 73 Q90 54 64 20Z','#e9f8ff')+p('M30 77 Q47 61 64 77 Q82 92 98 77 Q102 102 64 105 Q29 102 30 77Z','#70c5ff')+s('M43 87 Q51 96 63 96','#ffffff',4)),
 'cemig':(LEAF,p('M72 18 L31 72 H60 L53 110 L99 52 H68Z','#fff0a1')+p('M72 18 L31 72 H60 L53 110 L74 80 L68 52Z','#ffda68')),
 'enem':(NAVY,p('M17 45 L64 22 L111 45 L64 68Z')+p('M34 58 V83 Q64 103 94 83 V58 L64 74Z','#c3e6ff')+s('M104 50 V82',W,4)+c(104,84,4)+t('ENEM',64,113,15)),
 'fgts':(LEAF,r(23,29,82,63,11,'#eaf9ee')+r(31,37,66,47,8,'#16874c')+t('FGTS',64,68,21)+s('M39 102 H89',W,5)),
 'poupatempo':(ORANGE,c(64,58,36,'#fff9e9')+s('M64 34 V59 L83 72','#df7a23',6)+c(64,58,4,'#df7a23')+s('M35 103 H93',W,5)),
}
# Read the foreground only from the historical SVGs, never re-run historical
# generators (which would overwrite catalog/associations).
ns={'s':'http://www.w3.org/2000/svg'}
for folder in ('round8','round9'):
    for file in sorted((g.ROOT/'artwork'/folder).glob('glass_*.svg')):
        key=file.stem.removeprefix('glass_')
        if key in marks:
            colors,mark=marks[key]
        else:
            root=ET.parse(file).getroot()
            stops=root.findall("s:defs/s:linearGradient[@id='bg']/s:stop",ns)
            colors=tuple(x.attrib['stop-color'] for x in stops)
            # The old clipped group has four background elements, one shadow
            # group, then the clean vector foreground. Keep only the latter.
            group=root.find('s:g',ns); children=list(group)
            assert children[4].tag.endswith('}g') and 'opacity' in children[4].attrib
            mark=''.join(ET.tostring(x,encoding='unicode') for x in children[5:])
            mark=re.sub(r'\bns0:', '', mark).replace(' xmlns:ns0="http://www.w3.org/2000/svg"','')
            # Remove tiny text only if decorative? Keep labels; strengthen small lettering.
            mark=re.sub(r'font-size="(10|11|12|13|14)"',lambda m:f'font-size="{min(int(m.group(1))+2,16)}"',mark)
        g.tile(key,colors,mark)
assert len(g.made)==40 and len(set(g.made))==40
print(f'{len(g.made)} recursos refinados; {len(marks)} pictogramas redesenhados e demais com acabamento unificado.')
