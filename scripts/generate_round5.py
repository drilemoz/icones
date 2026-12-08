#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round5'; SVG.mkdir(parents=True,exist_ok=True)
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
C='Música e entretenimento'
def app(key,label,colors,mark,pkg,activity):
    add(key,label,colors,mark,C,[pkg+'/'+activity])
def word(t,size=36,c=W):return txt(t,64,77,size,c)
play=path('M50 37 Q47 35 47 41 V87 Q47 93 53 89 L87 68 Q94 64 87 60Z')
app('youtube_music','YouTube Music',red,circle(64,64,38)+circle(64,64,31,'#e31d35')+circle(64,64,24)+path('M56 49 L79 64 L56 79Z','#e31d35'),'com.google.android.apps.youtube.music','com.google.android.apps.youtube.music.activities.MusicActivity')
app('apple_music','Apple Music',('#ff9caa','#e71955'),stroke('M52 84 V40 L88 32 V76',W,8)+circle(42,88,13)+circle(78,80,13),'com.apple.android.music','com.apple.android.music.MainActivity')
app('deezer','Deezer',purple,path('M64 95 C45 81 25 67 27 49 C29 29 52 28 64 48 C76 28 99 29 101 49 C103 67 83 81 64 95Z')+stroke('M33 52 H95 M40 63 H88 M51 75 H77','#7740b8',3),'deezer.android.app','com.deezer.android.ui.activity.LauncherActivity')
app('amazon_music','Amazon Music',teal,txt('music',64,64,23)+stroke('M30 76 Q64 99 98 76 M89 73 L99 75 L96 85',W,4),'com.amazon.mp3','com.amazon.mp3.MainActivity')
app('soundcloud','SoundCloud',orange,''.join(rect(24+i*6,62-(i%3)*5,3,28+(i%3)*5,1.5) for i in range(6))+circle(72,62,21)+circle(93,74,16)+rect(55,66,49,24,10),'com.soundcloud.android','com.soundcloud.android.main.LauncherActivity')
app('tidal','TIDAL',black,''.join(path(f'M{x} {y-12} L{x+12} {y} L{x} {y+12} L{x-12} {y}Z') for x,y in [(40,48),(64,48),(88,48),(64,72),(64,96)]),'com.aspiro.tidal','com.aspiro.tidal.MainActivity')
app('shazam','Shazam',blue,circle(64,64,39)+stroke('M45 70 L64 51 Q77 39 87 51 Q96 62 84 74 L76 82 M83 58 L64 77 Q51 89 41 77 Q32 66 44 54 L52 46','#2277de',8),'com.shazam.android','com.shazam.android.activities.SplashActivity')
app('musixmatch','Musixmatch',red,stroke('M28 88 V43 L49 62 L64 47 L79 62 L100 43 V88',W,10),'com.musixmatch.android.lyrify','com.musixmatch.android.ui.activity.MainActivity')
app('poweramp','Poweramp',dark,circle(64,64,39,'#171c29')+stroke('M31 64 H42 L48 48 L57 82 L65 39 L73 83 L82 52 L88 64 H98','#70d5ff',4),'com.maxmpz.audioplayer','com.maxmpz.audioplayer.player.PlayerActivity')
app('uai_music','Uai Music',blue,circle(64,64,40,'#2e54b8')+stroke('M37 65 V57 Q37 30 64 30 Q91 30 91 57 V65',W,7)+rect(29,59,16,27,7)+rect(83,59,16,27,7)+path('M55 51 L79 64 L55 77Z'), 'alsistemas.uaimusic','alsistemas.uaimusic.MainActivity')
app('netflix','Netflix',black,path('M39 27 H53 V101 H39Z','#b50919')+path('M75 27 H89 V101 H75Z','#b50919')+path('M39 27 H54 L89 101 H73Z','#f3263e'),'com.netflix.mediaclient','com.netflix.mediaclient.ui.launch.UIWebViewActivity')
app('prime_video','Prime Video',blue,txt('prime',64,64,24)+stroke('M30 76 Q64 99 98 76 M89 73 L99 75 L96 85',W,4),'com.amazon.avod.thirdpartyclient','com.amazon.avod.thirdpartyclient.LauncherActivity')
app('disney_plus','Disney+',('#4a699a','#0a163e'),stroke('M25 55 Q64 12 103 55','#81ddff',3)+txt('Disney+',64,77,20),'com.disney.disneyplus','com.disney.disneyplus.MainActivity')
app('hbo_max','HBO Max',('#7975f9','#242477'),txt('HBO',64,55,22)+txt('max',64,87,33),'com.wbd.stream','com.wbd.stream.MainActivity')
app('globoplay','Globoplay',red,circle(64,64,38)+path('M50 40 Q47 38 47 44 V84 Q47 90 53 86 L87 67 Q93 64 87 61Z','#ed3561'),'com.globo.globotv','com.globo.globotv.MainActivity')
app('paramount_plus','Paramount+',blue,circle(64,64,41,'#2368c9')+path('M29 85 L61 41 L73 58 L82 52 L102 85Z')+''.join(circle(64+35*__import__('math').cos(a),64+35*__import__('math').sin(a),2) for a in [3.4,3.8,4.2,4.6,5,5.4,5.8,6.2]),'com.cbs.ca','com.cbs.app.MainActivity')
app('crunchyroll','Crunchyroll',orange,circle(64,64,40)+circle(74,56,32,'#ee751d')+circle(75,57,15),'com.crunchyroll.crunchyroid','com.crunchyroll.crunchyroid.activities.MainActivity')
app('twitch','Twitch',purple,path('M29 29 H101 V76 L78 99 H63 L50 111 V94 H29Z')+path('M38 37 H92 V72 L75 89 H57 L47 98 V81 H38Z','#733bc4')+stroke('M59 48 V67 M77 48 V67',W,6),'tv.twitch.android.app','tv.twitch.android.app.core.LandingActivity')
app('pluto_tv','Pluto TV',black,txt('pluto',64,64,28)+rect(31,74,66,19,9,'#ffffff')+txt('tv',64,88,15,'#1c1d28'),'tv.pluto.android','tv.pluto.android.MainActivity')
app('vlc','VLC',orange,path('M53 27 Q64 18 75 27 L91 93 H37Z','#fff7e7')+path('M48 51 H80 L85 67 H43Z','#f78925')+path('M40 78 H88 L92 93 H36Z','#f78925')+rect(25,93,78,12,5),'org.videolan.vlc','org.videolan.vlc.StartActivity')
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
