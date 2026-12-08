#!/usr/bin/env python3
"""Refinamento de finanças e entretenimento, sem modificar catálogo ou componentes."""
import math
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,DARK,LIGHT,BLACK,SKY,LEAF,PINK

g.SVG=g.ROOT/'artwork/refined_v3'
g.made.clear()
tile=g.tile
PUR=('#b46bef','#681bb2'); RED=('#ff777e','#c50c35'); ORANGE=('#ffb46a','#e75a09'); TEAL=('#69e4e9','#087d9e'); NAVY=('#466791','#14274b'); GREEN=('#83df65','#149642'); YELLOW=('#fff18a','#e8c52c')
def word(v,size=32,col=W,y=75): return t(v,64,y,size,col)
def diamond(x,y,z,f=W): return p(f'M{x} {y-z} L{x+z} {y} L{x} {y+z} L{x-z} {y}Z',f)
# Finanças: marcas estilizadas, silhuetas com áreas livres consistentes.
tile('nubank',PUR,s('M26 86 V55 C26 39 53 38 53 55 V77 C53 94 80 94 80 77 V43 M80 43 C80 33 102 34 102 52 V84',W,9))
tile('inter',ORANGE,word('inter',32))
tile('itau',('#ffb85b','#ec780f'),r(22,22,84,84,18,'#164b93')+word('itaú',34,'#ffe88e'))
tile('bradesco',RED,s('M27 51 Q53 27 83 43 Q94 50 101 66 M64 34 V95 M47 65 V95',W,7)+s('M27 96 H101',W,5))
tile('bb',YELLOW,s('M28 52 L53 27 L97 71 L73 95 L43 65 M100 78 L75 103 L30 58 L54 34 L84 64','#164aa9',9))
tile('caixa',SKY,p('M28 28 H48 L101 101 H81Z')+p('M81 28 H101 L48 101 H28 L54 64Z','#ffb34d')+p('M54 64 L64 50 L74 64 L64 78Z','#ffdd9c'))
tile('caixa_tem',SKY,p('M35 30 H94 Q104 30 104 41 V83 Q104 94 94 94 H55 L32 105 L35 94 Q24 94 24 83 V41 Q24 30 35 30Z')+word('tem',31,'#176bb8',73)+c(100,29,9,'#ffc04d'))
tile('santander',RED,p('M64 23 C82 44 73 48 78 61 C93 66 104 76 104 85 C104 98 86 104 64 104 C42 104 24 98 24 85 C24 75 35 66 50 61 C47 53 49 45 57 37 C54 49 60 56 64 60 C71 49 71 37 64 23Z'))
tile('picpay',('#69e89d','#09884c'),s('M35 99 V30 H67 Q91 30 91 55 Q91 80 67 80 H48',W,10)+r(72,85,20,20,3,W)+r(78,91,8,8,1,'#159b57'))
tile('mercado_pago',LIGHT,'<ellipse cx="64" cy="64" rx="45" ry="34" fill="#bde9ff" stroke="#1464a6" stroke-width="4"/>'+p('M21 56 L42 44 L59 54 L72 48 L108 69 L87 84 L72 92 L47 83 L20 68Z','#f9fbff')+s('M21 56 L42 44 L59 54 L72 48 L108 69 M21 68 L47 83 L72 92 L87 84 L108 69 M43 63 L56 52 L74 65 M53 72 L73 88 M63 66 L83 81','#1464a6',4))
tile('pagbank',('#72e6a3','#16844b'),c(64,64,43,'#f4ec75')+s('M42 91 V35 H67 Q87 35 87 55 Q87 75 67 75 H54','#127952',10))
tile('c6',BLACK,word('C6',49))
tile('neon',TEAL,s('M33 92 V36 L95 92 V36',W,11))
tile('pan',SKY,word('PAN',36))
tile('next',('#a1ee71','#24ad43'),word('next',35,'#12392c'))
tile('sicredi',GREEN,''.join(f'<g transform="rotate({i*60} 64 64)">'+p('M65 23 Q93 30 85 52 L65 64Z',W if i%2==0 else '#d7f4c3')+'</g>' for i in range(6)))
tile('sicoob',('#86dfb8','#147a66'),p('M64 22 L108 98 H20Z')+p('M64 43 L86 81 H42Z','#1a896c')+p('M42 81 L64 43 L64 81Z','#bbde53'))
tile('paypal',LIGHT,p('M39 27 H73 Q99 27 94 48 Q90 67 66 69 H57 L51 99 H32Z','#153c80')+p('M58 46 H86 Q108 46 101 66 Q97 84 76 84 H70 L65 105 H48Z','#2796d7'))
tile('wise',('#d0fc8b','#79cc57'),s('M26 41 H58 L43 64 H67 L51 91 M74 41 L85 85 L105 41','#174a31',9))
tile('recargapay',PUR,c(64,64,41)+p('M69 27 L39 70 H61 L56 101 L90 54 H68Z','#6c32b2'))
tile('binance',BLACK,''.join(diamond(x,y,z,'#f5bc31') for x,y,z in [(64,30,10),(30,64,10),(98,64,10),(64,98,10),(64,64,11)])+s('M43 51 L64 30 L85 51 M43 77 L64 98 L85 77','#f5bc31',9))
# Entretenimento: marcas ampliadas, sem sombra duplicada nem reflexo sobre o símbolo.
tile('youtube_music',RED,ring(64,64,40,W,5)+c(64,64,29)+p('M55 46 L82 64 L55 82Z','#d91835'))
tile('apple_music',PINK,p('M51 38 L95 27 V80 C95 94 76 100 69 89 C62 78 76 68 85 72 V47 L61 53 V92 C61 107 40 110 33 99 C26 89 41 77 51 82Z'))
tile('deezer',PUR,p('M64 101 L31 72 C7 50 29 26 47 37 Q57 39 64 50 Q71 39 81 37 C99 26 121 50 97 72Z')+s('M32 53 H96 M40 65 H88 M53 78 H75','#823dd1',4))
tile('amazon_music',TEAL,word('music',27,W,62)+s('M26 76 Q64 101 101 76 M90 73 L102 76 L98 88',W,5))
tile('soundcloud',ORANGE,''.join(r(20+i*6,64-(i%4)*5,3.6,26+(i%4)*5,1.8) for i in range(6))+c(75,61,22)+c(95,75,15)+r(55,65,54,25,11))
tile('tidal',BLACK,''.join(diamond(x,y,12) for x,y in [(40,44),(64,44),(88,44),(64,68),(64,92)]))
tile('shazam',SKY,c(64,64,43)+s('M45 69 L65 49 Q77 39 87 51 Q96 62 83 75 L75 83 M83 59 L63 79 Q51 89 41 77 Q32 66 45 53 L53 45','#1676d5',8))
tile('musixmatch',RED,s('M27 91 V38 L48 61 L64 46 L80 61 L101 38 V91',W,9)+s('M48 78 L64 94 L80 78','#ffd0cf',5))
tile('poweramp',BLACK,c(64,64,43,'#151b29')+ring(64,64,41,'#6e8aa7',2)+s('M27 64 H38 L47 49 L56 82 L64 35 L74 90 L83 52 L91 64 H101','#79d5ff',4.5))
tile('netflix',BLACK,p('M37 24 H54 V104 H37Z','#b90923')+p('M74 24 H91 V104 H74Z','#b90923')+p('M37 24 H54 L91 104 H73Z','#f53145'))
tile('prime_video',SKY,word('prime',26,W,62)+s('M28 76 Q64 100 100 76 M89 73 L101 76 L97 88',W,5))
tile('disney_plus',NAVY,s('M22 55 Q64 15 106 55','#8ce3ff',3.5)+word('Disney+',21,W,77))
tile('hbo_max',('#777cf0','#272575'),word('HBO',25,W,53)+word('max',36,W,88))
tile('globoplay',RED,p('M64 21 C88 21 108 39 108 64 C108 89 88 107 64 107 C40 107 20 89 20 64 C20 39 40 21 64 21Z')+p('M50 39 Q47 38 47 43 V85 Q47 90 52 87 L87 67 Q93 64 87 61Z','#e52a47'))
tile('paramount_plus',SKY,c(64,64,43,'#1359b8')+p('M27 85 L62 39 L75 59 L83 51 L101 85Z')+''.join(c(64+35*math.cos(a),64+35*math.sin(a),2.1) for a in [3.35+i*.27 for i in range(12)]))
tile('crunchyroll',ORANGE,c(64,64,43)+c(75,53,32,'#ed7218')+c(76,55,15))
tile('twitch',PUR,p('M29 25 H104 V73 L78 99 H64 L48 111 V94 H29Z')+p('M38 34 H94 V69 L73 90 H57 L48 99 V82 H38Z','#7139c2')+s('M58 46 V65 M77 46 V65',W,6))
tile('pluto_tv',BLACK,word('pluto',29,W,62)+r(31,72,66,22,11,'#f9de4b')+word('tv',16,'#23232c',89))
tile('vlc',ORANGE,p('M54 24 Q64 17 74 24 L94 94 H34Z','#fff8ec')+p('M49 42 H79 L85 60 H43Z','#ec7216')+p('M40 73 H88 L94 94 H34Z','#ec7216')+r(23,94,82,11,5,W))
assert len(g.made)==40 and len(set(g.made))==40
print(f'{len(g.made)} recursos refinados')
