#!/usr/bin/env python3
"""Refinamento de Google, comunicação, tela inicial e AL Sistemas. Somente arte."""
import glass_refine as g
from glass_refine import p,s,r,c,ring,t,W,DARK,LIGHT,BLACK,SKY,LEAF,PINK
import math
# Compartilha exatamente a mesma silhueta e renderizador da primeira rodada.
g.SVG=g.ROOT/'artwork/refined_v2'
g.made.clear()
tile=g.tile
B='#4285f4'; G='#34a853'; Y='#fbbc04'; R='#ea4335'; N='#20334e'; PUR=('#a5a3ff','#5146ce'); TEAL=('#6de5e5','#087da5'); ORANGE=('#ffb769','#e85c25')
# Google: cores distintas sobre vidro claro; contraste de documentos por cor.
tile('google',LIGHT,s('M92 39 A35 35 0 0 0 33 48',R,12)+s('M33 48 A35 35 0 0 0 33 80',Y,12)+s('M33 80 A35 35 0 0 0 88 92',G,12)+s('M88 92 Q102 79 100 64 H65',B,12))
def doc(color,inside):
    return p('M30 23 H76 L98 45 V99 Q98 105 92 105 H36 Q30 105 30 99Z',color)+p('M76 23 V45 H98Z','#bcd8ed')+inside
tile('docs',LIGHT,doc(B,s('M43 57 H85 M43 69 H85 M43 81 H74',W,4.5)))
tile('sheets',LIGHT,doc('#169b61',s('M43 57 H85 V87 H43Z M43 67 H85 M43 77 H85 M57 57 V87 M71 57 V87',W,3)))
tile('slides',LIGHT,doc('#e6a008',r(42,56,44,32,4,W)+r(47,61,34,22,2,'#e6a008')))
tile('translate',LIGHT,r(21,27,59,62,9,B)+r(51,47,57,59,9,'#e0e6ef')+t('G',50,69,33)+t('A',80,89,32,'#376cbe'))
tile('lens',LIGHT,s('M29 51 V39 Q29 29 39 29 H52',R,8)+s('M76 29 H89 Q99 29 99 39 V51',Y,8)+s('M29 77 V89 Q29 99 39 99 H52',B,8)+c(64,64,17,B)+c(91,91,9,G))
tile('authenticator',LIGHT,r(26,25,76,78,17,'#66778c')+c(64,64,28,'#e9f0f7')+ring(64,64,20,'#9babbd',2)+s('M64 46 V64 L79 72',N,5)+c(64,64,4,N))
tile('wallet',LIGHT,r(24,31,80,46,10,R)+r(24,41,80,47,10,Y)+r(24,51,80,46,10,G)+r(24,61,80,39,10,B)+r(81,72,23,15,5,'#2164bf')+c(89,79.5,2.5,W))
tile('home',LIGHT,s('M26 59 L64 25 L102 59',R,10)+s('M34 56 V101 H55 V77',B,10)+s('M94 56 V101 H73 V77',G,10)+s('M55 77 H73',Y,10))
tile('fit',LIGHT,s('M64 96 L34 64 Q16 43 34 32 Q49 21 64 43',B,10)+s('M64 43 Q79 21 94 32 Q112 43 94 64',R,10)+s('M94 64 L64 96',Y,10)+s('M64 96 L47 79',G,10))
tile('earth',LIGHT,c(64,64,43,'#246bdc')+p('M27 48 Q54 25 88 39 Q102 46 105 59 Q68 38 27 57Z','#b9d8ff')+p('M24 68 Q61 45 103 77 L96 87 Q64 64 32 82Z','#edf6ff')+p('M43 100 Q66 85 89 94 Q69 113 43 100Z','#b9d8ff'))
tile('news',LIGHT,r(31,25,64,70,7,Y)+r(25,30,75,65,8,G)+r(20,39,88,63,9,B)+r(32,51,26,25,3,W)+s('M68 54 H96 M68 65 H96 M32 87 H96',W,4))
tile('one',LIGHT,s('M47 42 L65 29 V52',B,13)+s('M65 52 V72',R,13)+s('M65 72 V98',G,13)+s('M65 44 V56',Y,13))
tile('play_games',LEAF,p('M31 40 H97 Q105 57 105 81 Q105 104 88 93 L75 79 H53 L40 93 Q23 104 23 81 Q23 57 31 40Z')+s('M45 51 V73 M34 62 H56','#15874f',5)+c(83,57,5,'#15874f')+c(94,68,5,'#15874f'))
tile('classroom',LIGHT,r(22,30,84,64,8,Y)+r(28,36,72,52,4,'#16884c')+c(64,52,9,W)+r(48,65,32,15,6,W)+c(44,60,6,'#bce4cb')+c(84,60,6,'#bce4cb'))
tile('arts',LIGHT,p('M21 45 L64 22 L107 45Z',B)+r(24,48,80,7,2,B)+r(25,94,78,8,2,B)+''.join(r(x,58,10,34,2,B) for x in (34,59,84)))
tile('tasks',LIGHT,c(64,64,40,B)+s('M41 65 L57 81 L88 47',W,9))
tile('find_hub',LIGHT,ring(64,64,38,G,6)+ring(64,64,24,'#6cc790',5)+c(64,64,11,B)+s('M64 20 V33 M64 95 V108 M20 64 H33 M95 64 H108',G,4))
# Comunicação: símbolos redesenhados sem duplicação de reflexo no glifo.
tile('messenger',('#69c9ff','#8041e9'),p('M64 25 Q103 25 103 61 Q103 96 64 96 L48 94 L30 103 L35 84 Q25 75 25 61 Q25 25 64 25Z')+p('M39 72 L57 49 L70 60 L90 50 L72 76 L58 65Z','#6a4ee6'))
tile('signal',SKY,c(64,62,30)+p('M43 82 L36 97 L58 89Z')+'<circle cx="64" cy="62" r="41" fill="none" stroke="white" stroke-width="4" stroke-dasharray="10 5" stroke-linecap="round"/>')
tile('facebook_lite',LIGHT,p('M73 106 H58 V67 H44 V52 H58 V42 Q58 24 78 24 H89 V39 H81 Q73 39 73 48 V52 H88 L86 67 H73Z','#1769d8'))
tile('x',BLACK,p('M28 29 H47 L70 58 L94 29 H103 L75 65 L104 100 H84 L62 73 L37 100 H26 L56 66Z')+p('M40 36 L88 93 H93 L44 36Z','#222936'))
tile('discord',PUR,p('M39 40 L51 35 L56 43 Q64 40 72 43 L77 35 L89 40 Q101 59 102 84 L82 94 L76 84 Q64 89 52 84 L46 94 L26 84 Q27 59 39 40Z')+c(51,66,6,'#5963de')+c(77,66,6,'#5963de'))
tile('linkedin',('#54b5ef','#065c9b'),c(38,40,8)+r(30,54,16,45,2)+p('M56 54 H71 V60 Q76 52 86 52 Q99 52 99 69 V99 H84 V74 Q84 65 78 65 Q71 65 71 74 V99 H56Z'))
tile('zoom',SKY,r(24,40,52,48,11)+p('M81 54 L104 40 V88 L81 74Z'))
tile('meet',LIGHT,r(25,39,54,50,5,G)+p('M25 39 L43 25 H79 V39Z',B)+p('M25 39 H43 V75 H25Z',Y)+p('M25 75 H43 V89 H25Z',B)+p('M79 51 L104 35 V93 L79 77Z','#148c4f'))
tile('kwai',ORANGE,r(30,56,60,42,11)+c(46,43,15)+c(76,39,19)+c(46,43,6,'#eb7329')+c(76,39,8,'#eb7329')+p('M92 65 L106 55 V99 L92 89Z'))
tile('clapper',ORANGE,r(28,54,72,45,9)+p('M25 39 L94 24 L99 44 L30 59Z')+s('M40 36 L49 50 M62 31 L71 45 M82 27 L91 40','#e16a2c',4)+p('M55 64 L80 77 L55 90Z','#d94c27'))
tile('reddit',('#ff9b69','#e94316'),c(64,68,35)+c(31,63,10)+c(97,63,10)+s('M64 37 L70 23 L90 28',W,4)+c(93,29,6)+c(50,65,5,'#e7481d')+c(78,65,5,'#e7481d')+s('M50 78 Q64 89 78 78','#e7481d',4))
# Tela inicial e AL Sistemas: ícones distintos, família visual comum.
tile('alstudio',SKY,r(23,47,82,55,12)+p('M22 30 L98 17 L103 39 L27 52Z')+s('M39 29 L49 44 M61 25 L71 40 M83 21 L93 36','#2367c9',5)+p('M54 57 L81 74 L54 91Z','#2367c9'))
tile('file_manager_plus',LIGHT,p('M21 40 Q21 31 30 31 H53 L64 42 H98 Q107 42 107 51 V91 Q107 99 98 99 H30 Q21 99 21 91Z','#eab043')+p('M21 52 H107 V91 Q107 99 98 99 H30 Q21 99 21 91Z','#ffce68')+r(44,55,41,34,7,'#fff9e6')+s('M64 62 V81 M55 71.5 H73','#ad7521',4))
tile('gallery_go',LIGHT,r(23,31,82,66,10,B)+r(31,39,66,50,5,W)+c(79,51,8,Y)+p('M31 88 V71 L51 53 L75 78 L88 66 L97 76 V89Z',G)+p('M31 88 V77 L50 62 L72 88Z','#a0d7a8'))
tile('aliexpress',('#ff8a64','#e83f48'),r(28,42,72,59,13,W)+s('M48 45 V38 A16 16 0 0 1 80 38 V45',W,5)+s('M42 76 Q64 94 86 76','#ed4848',5))
tile('github_manager',PUR,p('M21 37 Q21 29 30 29 H52 L64 41 H98 Q107 41 107 50 V91 Q107 99 98 99 H30 Q21 99 21 91Z')+s('M46 54 V81 M46 64 Q46 74 81 74','#6257cc',5)+c(46,54,7,'#6257cc')+c(46,82,7,'#6257cc')+c(81,74,7,'#6257cc'))
tile('flow',BLACK,p('M30 37 Q30 31 37 34 L98 53 V75 L37 94 Q30 97 30 90Z','#dcecff')+p('M98 53 L107 48 V80 L98 75Z','#7dd8e8')+p('M35 37 L98 53 V59 L35 45Z','#a3e8f0')+p('M35 83 L98 69 V75 L35 92Z','#f6c477'))
tile('tatica_manager',('#7be4a3','#137d4e'),'<rect x="25" y="24" width="78" height="80" rx="9" fill="none" stroke="white" stroke-width="4"/>'+s('M25 64 H103 M48 24 V40 H80 V24 M48 104 V88 H80 V104',W,3)+ring(64,64,12,W,3)+c(43,49,5,'#f8d56b')+c(84,80,5,'#f8d56b')+s('M43 49 L82 79 M73 78 L82 79 L80 70','#f8d56b',3))
tile('uai_cicloviagem',TEAL,ring(33,82,19,W,5)+ring(95,82,19,W,5)+s('M33 82 L52 48 L73 82 H33 M52 48 H82 L95 82 M73 82 L82 48 L77 35 H91 M44 48 H59',W,5)+s('M22 34 L41 19 L58 34','#b8f1d6',3))
tile('uai_glass',PUR,p('M26 51 L64 29 L102 51 L64 73Z','#f8fbff')+p('M26 64 L64 86 L102 64 V75 L64 97 L26 75Z','#bde2ff')+p('M26 77 L64 99 L102 77 V86 L64 108 L26 86Z','#8bc8fa'))
tile('uai_sentinela',BLACK,p('M64 20 L104 36 V65 Q104 93 64 108 Q24 93 24 65 V36Z')+p('M64 31 L94 44 V65 Q94 85 64 96 Q34 85 34 65 V44Z','#477dc3')+p('M37 64 Q64 40 91 64 Q64 88 37 64Z')+c(64,64,11,'#31588b')+c(64,64,4,'#c6eaff'))
tile('uai_teclado',SKY,r(20,34,88,60,13,W)+''.join(r(x,y,11,10,2,'#437bc2') for y in (44,59) for x in (29,44,59,74,89))+r(40,75,48,9,3,'#437bc2'))
tile('uai_music',PINK,p('M54 35 L95 25 V78 C95 91 82 97 72 91 C63 85 71 73 84 73 V44 L65 49 V89 C65 103 47 107 39 99 C30 90 41 78 54 81Z')+s('M24 53 V74 M17 59 V68','#ffdce9',3))
tile('gemini',LIGHT,'<defs><linearGradient id="gem" x1="0%" y1="100%" x2="100%" y2="0%"><stop stop-color="#2572ee"/><stop offset="1" stop-color="#b565ec"/></linearGradient></defs>'+p('M64 20 C71 47 81 57 108 64 C81 71 71 81 64 108 C57 81 47 71 20 64 C47 57 57 47 64 20Z','url(#gem)'))
tile('assistant',LIGHT,c(49,53,20,B)+c(82,42,13,R)+c(82,78,16,Y)+c(49,90,10,G))
print(f'{len(g.made)} recursos refinados')
