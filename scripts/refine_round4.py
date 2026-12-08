#!/usr/bin/env python3
"""Refinamento de produtividade, compras e serviços. Somente arte, sem mapeamentos."""
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,DARK,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/refined_v4'
g.made.clear()
tile=g.tile
PUR=('#a98cf5','#6342c1'); RED=('#ff7879','#ce1837'); ORANGE=('#ffb46a','#e85b16'); TEAL=('#65e3d9','#087e8f'); NAVY=('#5378b1','#153469'); YELLOW=('#fff38e','#e9c22d')
BLUE='#1769c4'
def office(letter,colors,deep,mid):
    return r(43,23,62,82,8,'#f4f8ff')+r(43,23,62,21,8,mid)+r(43,38,62,7,0,mid)+''.join(r(77,y,20,4,2,mid) for y in (54,65,76,87))+r(20,41,53,52,8,deep)+t(letter,46.5,78,35)
def bag(col=W):
    return s('M47 44 V35 Q47 19 64 19 Q81 19 81 35 V44',col,6)+p('M29 40 H99 L106 97 Q106 105 98 105 H30 Q22 105 22 97Z',col)
def parcel(col='#ffe3ab'):
    return p('M25 43 L64 23 L103 43 V89 L64 109 L25 89Z',col)+p('M25 43 L64 63 V109 L25 89Z','#dfad70')+p('M64 63 L103 43 V89 L64 109Z','#f0c488')+s('M25 43 L64 63 L103 43 M64 63 V109','#ae7949',2.5)+p('M44 33 L84 53 L92 49 L52 29Z','#fff3d1')
# Produtividade: marcas simplificadas, placas e pictogramas de alto contraste.
tile('word',SKY,office('W',SKY,'#1452a0','#77b8f3'))
tile('excel',LEAF,office('X',LEAF,'#126341','#75c6a0'))
tile('powerpoint',ORANGE,c(72,64,40,'#ffe1cb')+p('M72 24 A40 40 0 0 1 112 64 H72Z','#fb9263')+p('M72 64 H112 A40 40 0 0 1 72 104Z','#e86538')+r(18,40,55,54,8,'#a63720')+t('P',45.5,78,36))
tile('outlook',SKY,r(46,27,62,75,8,'#eaf6ff')+p('M46 45 H108 V60 L77 81 L46 60Z','#83d1ff')+p('M46 60 L77 81 L108 60 V94 Q108 102 100 102 H54 Q46 102 46 94Z','#c7e8ff')+s('M49 97 L67 80 M105 97 L87 80','#85b9ed',2)+r(19,40,54,54,8,'#1255a8')+t('O',46,78,35))
tile('onedrive',SKY,c(74,52,29,'#f4fbff')+c(44,65,22,'#b7e4ff')+c(95,73,19,'#d6f1ff')+p('M23 74 Q40 60 62 70 Q88 59 109 76 V82 Q109 96 95 96 H36 Q23 96 23 82Z','#e7f8ff'))
tile('onenote',PUR,office('N',PUR,'#61318e','#bb99e8'))
tile('notion',LIGHT,p('M27 31 L79 21 L104 33 V97 L52 108 L27 94Z','#212631')+p('M32 35 L52 43 V101 L32 91Z','#e4e8ee')+p('M56 45 L99 36 V93 L56 102Z',W)+p('M32 31 L79 26 L98 32 L51 40Z',W)+p('M61 52 L68 50 L90 78 V46 L95 45 V89 L89 91 L67 64 V95 L61 96Z','#212631'))
tile('evernote',LEAF,p('M30 44 L46 27 H76 Q102 27 102 54 V79 Q102 103 82 103 Q64 103 64 88 H78 Q88 88 88 80 V70 Q75 74 65 65 L58 55 H43 V44Z')+p('M30 44 L46 27 V43Z','#b7e9c4')+c(84,52,4,'#158749'))
tile('todoist',RED,s('M27 40 L45 51 L100 29 M27 62 L45 73 L100 51 M27 84 L45 95 L100 73',W,9))
tile('trello',SKY,r(24,24,80,80,15,'#eaf7ff')+r(35,35,24,57,5,'#1465c0')+r(69,35,24,37,5,'#3997e5'))
tile('slack',LIGHT,s('M49 25 V51 M49 70 V101','#36c5f0',13)+s('M25 49 H38 M63 49 H101','#2eb67d',13)+s('M79 26 V58 M79 78 V102','#ecb22e',13)+s('M26 79 H65 M91 79 H103','#e01e5a',13))
tile('teams',PUR,c(77,35,15,'#e2d9ff')+c(101,48,10,'#c1b6ff')+r(64,54,35,46,12,'#c5b8ff')+r(96,62,17,29,7,'#e5dfff')+r(19,40,56,54,8,'#4f3eaa')+t('T',47,78,37))
tile('acrobat',RED,s('M63 25 Q46 76 30 94 Q22 104 43 96 Q75 82 99 80 Q111 78 98 70 Q69 66 56 38 Q49 20 63 25',W,5.8))
tile('canva',('#51e0dc','#7043cd'),s('M86 39 C77 21 47 25 33 48 C17 75 34 102 59 100 C77 99 91 85 96 73 M91 70 Q103 65 99 56',W,8)+s('M62 94 Q80 91 88 81','#dcf7ff',3))
tile('capcut',LIGHT,s('M28 30 H100 Q105 30 100 36 L29 92 Q24 98 31 98 H100 M28 30 L100 98','#202631',8)+s('M34 45 H94 M34 83 H94','#202631',4))
tile('bitwarden',SKY,p('M64 21 L104 37 V63 Q104 91 64 108 Q24 91 24 63 V37Z')+p('M64 33 L92 45 V63 Q92 83 64 95Z','#1769c4')+p('M64 33 L36 45 V63 Q36 83 64 95Z','#d7efff'))
tile('zarchiver',LEAF,p('M23 34 H49 L56 43 H105 V99 H23Z','#f4f7d8')+r(59,43,14,36,3,'#488b58')+''.join(r(62,y,8,2,1,'#ebf7e3') for y in range(46,76,6))+t('Z',63,97,25,'#286c42'))
tile('termux',BLACK,r(19,29,90,70,9,'#0d1620')+r(24,34,80,9,3,'#27384a')+c(31,38.5,2,'#a7efd3')+s('M34 51 L53 66 L34 81 M63 81 H91','#e1fff2',6))
tile('github',BLACK,c(64,64,43)+p('M34 51 L32 31 L50 41 Q64 35 78 41 L96 31 L94 51 Q102 78 77 85 V101 H51 V85 Q26 78 34 51Z','#222733')+s('M52 91 Q41 98 33 84','#222733',5))
tile('microsoft_365',('#63cef2','#5641bd'),p('M64 20 L102 42 V85 L64 107 L26 85 V42Z','#e7ebff')+p('M64 36 L87 50 V77 L64 91 L41 77 V50Z','#5644bd')+p('M64 20 L102 42 L87 50 L64 36Z','#8af2ff')+p('M26 42 L41 50 V77 L26 85Z','#a1ffe0')+p('M64 91 L87 77 L102 85 L64 107Z','#bcb1ff'))
# Compras e serviços: silhuetas distintas e marcas estilizadas.
tile('shopee',ORANGE,bag()+t('S',64,91,42,'#ed6424'))
tile('amazon_shopping',('#ffe8bd','#d3a46f'),parcel()+s('M39 77 Q64 96 88 75 M79 73 L90 73 L89 83','#27313c',5))
tile('mercado_livre',YELLOW,'<ellipse cx="64" cy="64" rx="46" ry="33" fill="#fff9de" stroke="#174a91" stroke-width="4"/>'+p('M20 58 L42 44 L59 53 L72 47 L108 67 L87 84 L72 92 L46 83 L20 68Z','#174a91')+s('M32 62 L47 51 L59 58 L71 53 L94 70 M43 67 L58 79 M54 64 L74 82 M64 64 L83 77','#fff9de',4))
tile('olx',LIGHT,ring(42,64,24,'#7034c6',9)+s('M70 37 V90 H91 M80 46 L105 83 M105 46 L80 83','#7034c6',7))
tile('ifood',RED,t('iFood',64,67,34)+s('M34 79 Q65 101 95 76 M85 76 L96 75 L95 85',W,5))
tile('rappi',ORANGE,p('M21 59 Q23 82 43 86 Q57 86 64 73 Q71 86 85 86 Q105 82 107 59 Q100 67 89 66 Q77 47 64 61 Q51 47 39 66 Q28 67 21 59Z'))
tile('uber',BLACK,t('Uber',64,76,35)+s('M28 90 H100','#a7b6c8',2))
tile('99',YELLOW,t('99',64,89,63,'#222733'))
tile('indrive',('#d8ff91','#8cc83b'),s('M30 52 V91 M47 91 V52 Q75 43 75 66 V91 M84 52 L105 72 L84 91','#20342a',7)+c(30,36,5,'#20342a'))
tile('shein',BLACK,bag()+t('S',64,92,42,'#212631'))
tile('temu',ORANGE,bag()+t('TEMU',64,82,23,'#e96220')+s('M43 91 H85','#e96220',3))
tile('magalu',SKY,bag()+t('M',64,91,43,'#126ad0')+r(28,96,72,5,2,'#8bd6ff'))
tile('casas_bahia',NAVY,r(23,25,82,78,13,'#f6faff')+t('CB',64,76,38,'#164ca0')+r(32,87,64,7,3,'#ec3646'))
tile('americanas',RED,t('a',64,91,84)+s('M43 103 H85','#ffd1d3',3))
tile('carrefour',LIGHT,p('M54 27 L19 64 L54 101 V79 L37 64 L54 49Z','#e62b42')+p('M67 26 L109 64 L67 102 L77 80 Q53 85 53 64 Q53 43 77 48Z','#1765ac'))
tile('correios',YELLOW,p('M23 45 H81 L63 26 H82 L108 55 L82 83 H63 L81 64 H23Z','#1654a0')+p('M105 82 H47 L65 101 H46 L20 72 L46 44 H65 L47 63 H105Z','#fff8dc'))
tile('melhor_envio',TEAL,p('M26 40 L64 21 L102 40 V89 L64 108 L26 89Z','#e2f9f5')+s('M26 40 L64 59 L102 40 M64 59 V108','#91dcd5',3)+s('M33 73 H85 M73 61 L85 73 L73 85','#147e80',6))
tile('booking',NAVY,t('B.',64,89,70))
tile('airbnb',RED,s('M64 27 C52 27 47 37 40 51 L28 79 Q18 100 36 103 Q51 107 64 88 Q77 107 92 103 Q110 100 100 79 L88 51 Q76 27 64 27 M64 88 Q43 68 64 59 Q85 68 64 88',W,6.5))
tile('waze',('#a9f4ff','#42b8de'),'<path d="M27 61 Q24 29 63 26 Q103 26 103 60 Q103 86 71 89 H41 Q22 89 19 75 Q31 74 27 61Z" fill="#f7fcff" stroke="#253b50" stroke-width="4" stroke-linejoin="round"/>'+c(43,89,8,'#253b50')+c(84,89,8,'#253b50')+c(52,54,4,'#253b50')+c(78,54,4,'#253b50')+s('M53 67 Q65 79 78 67','#253b50',3.5))
assert len(g.made)==40 and len(set(g.made))==40
print(f'{len(g.made)} recursos refinados')
