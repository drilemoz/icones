#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round2'; SVG.mkdir(parents=True,exist_ok=True)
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
phone=path('M47 36 Q51 34 56 45 L59 51 Q60 55 53 59 Q61 73 73 77 Q79 69 84 72 L93 78 Q97 81 93 87 Q88 96 77 93 Q46 83 36 53 Q33 42 47 36Z')
bubble=stroke('M38 89 L42 75 A33 33 0 1 1 55 94 Z',W,5)
play=path('M55 45 L83 64 L55 83Z','#e72539')
items=[]
def add(key,label,colors,mark,*components):
    name='glass_'+key; tile(name,*colors,mark);items.append(dict(drawable=name,label=label,category='Redes sociais e comunicação',components=list(components)))
add('whatsapp','WhatsApp',('#65f29c','#079c53'),bubble+phone,'com.whatsapp/com.whatsapp.Main')
add('whatsapp_business','WhatsApp Business',('#70e9aa','#087d58'),bubble+txt('B',66,80,43),'com.whatsapp.w4b/com.whatsapp.Main')
add('telegram','Telegram',('#72dbff','#1276ce'),path('M28 59 L97 32 Q102 30 100 38 L87 94 Q86 99 80 95 L62 80 L53 89 L51 72 L87 44 L45 66Z'),'org.telegram.messenger/org.telegram.ui.LaunchActivity','org.telegram.messenger.web/org.telegram.ui.LaunchActivity')
add('messenger','Messenger',('#87c7ff','#8535ef'),path('M30 63 A34 30 0 1 1 65 93 L47 100 L47 89 A34 30 0 0 1 30 63Z')+path('M40 72 L57 49 L69 59 L88 50 L71 76 L59 65Z','#6749ef'),'com.facebook.orca/com.facebook.orca.auth.StartScreenActivity','com.facebook.orca/com.facebook.messenger.intents.IntentHandlerActivity')
add('signal','Signal',('#72b9ff','#1759de'),circle(64,62,29)+path('M42 79 L35 95 L57 87Z')+'<circle cx="64" cy="62" r="38" fill="none" stroke="white" stroke-width="4" stroke-dasharray="9 5"/>','org.thoughtcrime.securesms/org.thoughtcrime.securesms.MainActivity','org.thoughtcrime.securesms/org.thoughtcrime.securesms.RoutingActivity')
add('instagram','Instagram',('#a85af7','#ff7250'),'<rect x="32" y="32" width="64" height="64" rx="18" fill="none" stroke="white" stroke-width="7"/>'+ '<circle cx="64" cy="64" r="15" fill="none" stroke="white" stroke-width="7"/>'+circle(84,44,5),'com.instagram.android/com.instagram.mainactivity.MainActivity')
add('facebook','Facebook',('#69b9ff','#1556d7'),path('M73 105 H58 V67 H46 V53 H58 V43 Q58 24 77 24 H88 V39 H80 Q73 39 73 47 V53 H87 L85 67 H73Z'),'com.facebook.katana/com.facebook.katana.LoginActivity','com.facebook.katana/com.facebook.katana.activity.FbMainTabActivity')
add('facebook_lite','Facebook Lite',('#f7fbff','#a9c9ef'),path('M73 105 H58 V67 H46 V53 H58 V43 Q58 24 77 24 H88 V39 H80 Q73 39 73 47 V53 H87 L85 67 H73Z','#1468dc'),'com.facebook.lite/com.facebook.lite.MainActivity')
add('x','X',('#666b7b','#151824'),path('M32 30 H49 L70 57 L93 30 H101 L74 63 L102 99 H85 L62 70 L37 99 H28 L58 64Z')+path('M44 37 L89 92 H94 L48 37Z','#30333e'),'com.twitter.android/com.twitter.app.main.MainActivity')
add('youtube','YouTube',('#ff8188','#d9082e'),rect(28,39,72,50,15)+play,'com.google.android.youtube/com.google.android.youtube.app.honeycomb.Shell$HomeActivity')
add('tiktok','TikTok',('#495366','#10141e'),'<g transform="translate(-3 2)">'+path('M66 29 H78 Q80 43 94 47 V61 Q83 60 77 55 V80 A20 20 0 1 1 57 60 V73 A8 8 0 1 0 66 80Z','#ff446d')+'</g><g transform="translate(2 -2)">'+path('M66 29 H78 Q80 43 94 47 V61 Q83 60 77 55 V80 A20 20 0 1 1 57 60 V73 A8 8 0 1 0 66 80Z','#42e6e8')+'</g>'+path('M66 29 H78 Q80 43 94 47 V61 Q83 60 77 55 V80 A20 20 0 1 1 57 60 V73 A8 8 0 1 0 66 80Z'),'com.zhiliaoapp.musically/com.ss.android.ugc.aweme.splash.SplashActivity','com.ss.android.ugc.trill/com.ss.android.ugc.aweme.splash.SplashActivity')
add('gmail','Gmail',('#fefeff','#cdd9ef'),stroke('M34 86 V42 L64 64 L94 42 V86','#ea4335',10)+stroke('M34 86 V49','#4285f4',10)+stroke('M94 86 V49','#34a853',10)+stroke('M94 42 L82 51','#fbbc04',10),'com.google.android.gm/com.google.android.gm.ConversationListActivityGmail','com.google.android.gm/com.google.android.gm.GmailActivity')
add('discord','Discord',('#a6a3ff','#5055d7'),path('M42 39 L52 36 L56 43 Q64 40 72 43 L76 36 L86 39 Q98 55 99 82 L81 91 L76 82 Q64 86 52 82 L47 91 L29 82 Q30 55 42 39Z')+circle(51,66,6,'#565de0')+circle(77,66,6,'#565de0'),'com.discord/com.discord.main.MainActivity','com.discord/com.discord.app.AppActivity$Main')
add('linkedin','LinkedIn',('#67c8fa','#08649e'),circle(40,43,7)+rect(34,55,13,40,2)+path('M57 55 H70 V61 Q75 53 84 54 Q96 54 96 70 V95 H83 V73 Q83 65 77 65 Q70 65 70 74 V95 H57Z'),'com.linkedin.android/com.linkedin.android.authenticator.LaunchActivity')
add('zoom','Zoom',('#80c7ff','#235bdf'),rect(29,42,47,44,10)+path('M78 55 L99 43 V85 L78 73Z'),'us.zoom.videomeetings/us.zoom.videomeetings.LauncherActivity')
add('meet','Google Meet',('#fafcff','#d7e8f6'),rect(30,39,48,50,5,'#34a853')+path('M30 39 H78 V52 H44 V74 H30Z','#fbbc04')+path('M30 39 L43 27 H78 V39Z','#4285f4')+path('M78 51 L101 36 V92 L78 77Z','#008d55')+path('M30 74 H44 V89 H30Z','#4285f4'),'com.google.android.apps.tachyon/com.google.android.apps.tachyon.MainActivity','com.google.android.apps.meetings/com.google.android.apps.meetings.home.HomeActivity')
add('spotify','Spotify',('#3f605a','#111b21'),circle(64,64,36,'#36e481')+stroke('M42 52 Q65 44 88 57','#152a25',6)+stroke('M45 65 Q65 58 84 69','#152a25',5)+stroke('M48 77 Q64 71 80 80','#152a25',4),'com.spotify.music/com.spotify.music.MainActivity')
add('kwai','Kwai',('#ffbe76','#f26b10'),rect(33,56,54,38,9)+circle(48,44,14)+circle(75,40,17)+circle(48,44,6,'#f78c29')+circle(75,40,8,'#f78c29')+path('M89 65 L102 56 V93 L89 84Z'),'com.kwai.video/com.yxcorp.gifshow.HomeActivity','com.kwai.video/com.yxcorp.gifshow.activity.MainActivity')
add('clapper','Clapper',('#ffb56b','#df482a'),rect(31,54,66,43,8)+path('M27 44 L89 29 L94 47 L31 62Z')+path('M36 42 L46 39 L56 54 L46 57Z','#e85d3a')+path('M60 36 L70 34 L80 48 L70 51Z','#e85d3a')+path('M56 64 L76 76 L56 88Z','#e85d3a'),'com.clapper.app/com.clapper.app.MainActivity','com.clapper.app/com.clapper.app.activity.MainActivity')
add('reddit','Reddit',('#ffae7b','#ed471e'),circle(64,66,36)+circle(34,60,9)+circle(94,60,9)+stroke('M65 42 L72 28 L88 32','#fff',4)+circle(91,33,6)+circle(51,63,5,'#ee4d25')+circle(77,63,5,'#ee4d25')+stroke('M50 77 Q64 86 78 77','#ee4d25',4),'com.reddit.frontpage/com.reddit.frontpage.MainActivity','com.reddit.frontpage/com.reddit.launch.main.MainActivity')
# Calendar variants: static fallback without a misleading day; 31 numbered drawables.
for day in [None,*range(1,32)]:
    mark=rect(29,31,70,70,12)+path('M29 43 Q29 31 41 31 H87 Q99 31 99 43 V49 H29Z','#fb5364')+rect(43,24,7,17,3,'#fff')+rect(78,24,7,17,3,'#fff')
    mark+=txt(str(day),64,86,40,'#293349') if day else (rect(43,59,10,9,2,'#8491a7')+rect(59,59,10,9,2,'#8491a7')+rect(75,59,10,9,2,'#8491a7')+rect(43,75,10,9,2,'#8491a7')+rect(59,75,10,9,2,'#8491a7')+rect(75,75,10,9,2,'#8491a7'))
    tile('glass_calendar' if day is None else f'glass_calendar_day_{day}', '#ffb3ba','#d84766',mark)
# Idempotent catalog generation; preserve other rounds.
cat=BASE/'assets/catalog.json'; entries=json.loads(cat.read_text()); new={i['drawable'] for i in items}; entries=[e for e in entries if e['drawable'] not in new]
for e in entries:
    e.setdefault('category','Essenciais')
    if e['drawable']=='glass_email':e['components']=[c for c in e['components'] if not c.startswith('com.google.android.gm/')]
    if e['drawable']=='glass_calendar':
        e['calendarPrefix']='glass_calendar_day_'
        for c in ['com.google.android.calendar/com.android.calendar.LaunchActivity','com.android.calendar/com.android.calendar.LaunchActivity','com.samsung.android.calendar/com.samsung.android.calendar.activity.MainActivity']:
            if c not in e['components']:e['components'].append(c)
entries+=items;cat.write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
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
print(f'{len(items)} new icons; {len(entries)} catalog entries; 31 calendar variants')
