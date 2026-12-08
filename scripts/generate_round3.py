#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round3'; SVG.mkdir(parents=True,exist_ok=True)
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
B='#4285f4'; G='#34a853'; Y='#fbbc04'; R='#ea4335'; D='#25354d'
light=('#ffffff','#bfcde8')
def add(key,label,colors,mark,*components):
    name='glass_'+key; tile(name,*colors,mark);items.append(dict(drawable=name,label=label,category='Aplicativos do Google',components=list(components)))
def doc(c,lines):
    return path('M35 24 H76 L94 42 V103 H35Z',c)+path('M76 24 V42 H94Z','#ffffff', 'opacity=".55"')+lines
add('google','Google',light,stroke('M91 44 A35 35 0 0 0 34 49',R,12)+stroke('M34 49 A35 35 0 0 0 34 79',Y,12)+stroke('M34 79 A35 35 0 0 0 88 89',G,12)+stroke('M88 89 Q102 76 99 64 H65',B,12),'com.google.android.googlequicksearchbox/com.google.android.googlequicksearchbox.SearchActivity','com.google.android.googlequicksearchbox/com.google.android.apps.gsa.velour.DynamicActivityTrampoline')
add('drive','Google Drive',light,path('M49 26 H73 L103 78 H78Z',Y)+path('M49 26 L20 78 L33 100 L62 48Z',G)+path('M20 78 H103 L90 100 H33Z',B),'com.google.android.apps.docs/com.google.android.apps.docs.app.NewMainActivity','com.google.android.apps.docs/com.google.android.apps.docs.app.DocsActivity')
add('docs','Documentos',('#a8d4ff','#2369dd'),doc(B,stroke('M46 55 H82 M46 68 H82 M46 81 H73',W,5)),'com.google.android.apps.docs.editors.docs/com.google.android.apps.docs.editors.homescreen.HomescreenActivity')
add('sheets','Planilhas',('#8af0b6','#079657'),doc(G,stroke('M46 56 H83 V84 H46Z M46 66 H83 M46 75 H83 M58 56 V84 M71 56 V84',W,2.8)),'com.google.android.apps.docs.editors.sheets/com.google.android.apps.docs.editors.homescreen.HomescreenActivity')
add('slides','Apresentações',('#ffe391','#ec970c'),doc(Y,rect(45,55,39,27,3,W)+rect(49,59,31,19,1,Y)),'com.google.android.apps.docs.editors.slides/com.google.android.apps.docs.editors.homescreen.HomescreenActivity')
add('translate','Google Tradutor',light,rect(24,32,51,61,8,B)+rect(57,43,48,56,8,'#e2e8f4')+txt('G',49,72,30)+txt('A',81,82,29,B),'com.google.android.apps.translate/com.google.android.apps.translate.TranslateActivity','com.google.android.apps.translate/com.google.android.apps.translate.HomeActivity')
add('lens','Google Lens',light,stroke('M31 53 V41 Q31 31 41 31 H54',R,8)+stroke('M74 31 H87 Q97 31 97 41 V54',Y,8)+stroke('M31 74 V87 Q31 97 41 97 H54',B,8)+circle(64,64,17,B)+circle(92,88,9,G),'com.google.ar.lens/com.google.vr.apps.ornament.app.lens.LensLauncherActivity')
add('authenticator','Google Authenticator',light, circle(64,64,34,'#7a8aa1')+circle(64,64,23,'#dfe9f7')+circle(64,64,7,D)+stroke('M64 64 L83 48',D,5)+stroke('M64 29 V38 M64 90 V99 M29 64 H38 M90 64 H99',D,3),'com.google.android.apps.authenticator2/com.google.android.apps.authenticator.AuthenticatorActivity')
add('wallet','Google Carteira',light,rect(25,42,78,52,11,G)+rect(25,37,78,45,11,Y)+rect(25,32,78,43,11,R)+rect(25,51,78,46,11,B)+rect(78,64,25,18,5,'#2765bf')+circle(88,73,3),'com.google.android.apps.walletnfcrel/com.google.commerce.tapandpay.android.wallet.WalletActivity')
add('home','Google Home',light,stroke('M28 60 L64 27 L100 60',R,10)+stroke('M33 56 V99 H53 V77',B,10)+stroke('M95 56 V99 H77 V77',G,10)+stroke('M53 77 H77',Y,10),'com.google.android.apps.chromecast.app/com.google.android.apps.chromecast.app.DiscoveryActivity')
add('fit','Google Fit',light,stroke('M64 94 L34 64 Q16 40 36 32 Q53 23 64 45',B,10)+stroke('M64 45 Q75 23 92 32 Q112 40 94 64',R,10)+stroke('M94 64 L64 94',Y,10)+stroke('M64 94 L46 76',G,10),'com.google.android.apps.fitness/com.google.android.apps.fitness.MainActivity')
add('earth','Google Earth',('#d2e9ff','#447ed9'),circle(64,64,38,B)+path('M33 47 Q54 27 83 39 Q103 48 101 61 Q72 39 33 58Z','#cce4ff')+path('M28 67 Q57 47 98 74 L92 86 Q64 63 33 81Z','#e7f4ff')+path('M42 94 Q67 81 88 91 Q67 108 42 94Z','#cce4ff'),'com.google.earth/com.google.earth.EarthActivity')
add('news','Google Notícias',light,rect(31,27,66,69,7,Y)+rect(24,34,80,65,9,B)+rect(35,47,24,25,3,W)+stroke('M67 50 H92 M67 61 H92 M35 81 H92 M35 88 H79',W,4),'com.google.android.apps.magazines/com.google.apps.dots.android.app.activity.CurrentsStartActivity')
add('youtube_studio','YouTube Studio',('#ff8e9a','#c91536'),path('M64 22 L75 34 L91 32 L95 48 L107 59 L99 74 L100 90 L84 95 L73 108 L59 100 L43 103 L35 88 L21 80 L25 63 L20 48 L36 39 L45 25Z')+circle(64,65,24,'#e1273d')+path('M57 50 L78 65 L57 80Z'),'com.google.android.apps.youtube.creator/com.google.android.apps.youtube.creator.activities.MainActivity')
add('one','Google One',light,stroke('M48 40 L67 28 V53',B,13)+stroke('M67 53 V77',R,13)+stroke('M67 77 V99',G,13)+stroke('M67 45 V59',Y,13),'com.google.android.apps.subscriptions.red/com.google.android.apps.subscriptions.red.MainActivity')
add('play_games','Google Play Jogos',('#b9f7c7','#159c62'),path('M31 42 H97 Q107 58 103 86 Q100 102 88 91 L75 77 H53 L40 91 Q28 102 25 86 Q21 58 31 42Z')+stroke('M45 51 V73 M34 62 H56',G,5)+circle(83,57,5,G)+circle(93,68,5,G),'com.google.android.play.games/com.google.android.gms.games.ui.destination.main.MainActivity','com.google.android.play.games/com.google.android.gms.games.ui.GamesActivity')
add('classroom','Google Classroom',light,rect(24,34,80,59,7,Y)+rect(30,40,68,47,3,G)+circle(64,55,9,W)+rect(48,66,32,14,6,W)+circle(44,61,6,'#bde6cf')+circle(84,61,6,'#bde6cf'),'com.google.android.apps.classroom/com.google.android.apps.classroom.ClassroomActivity')
add('arts','Google Arts & Culture',light,path('M24 45 L64 25 L104 45Z',B)+rect(26,49,76,5,1,B)+rect(28,94,72,6,1,B)+rect(35,57,9,34,1,B)+rect(59,57,9,34,1,B)+rect(83,57,9,34,1,B),'com.google.android.apps.cultural/com.google.android.apps.cultural.activities.MainActivity')
add('tasks','Google Tarefas',light,circle(64,64,36,B)+stroke('M42 66 L57 81 L87 47',W,9),'com.google.android.apps.tasks/com.google.android.apps.tasks.ui.TaskListsActivity')
add('find_hub','Google Localizador',light,circle(64,64,36,G)+circle(64,64,25,'#d3f5dd')+circle(64,64,11,B)+stroke('M64 25 V40 M64 88 V103 M25 64 H40 M88 64 H103',G,5),'com.google.android.apps.adm/com.google.android.apps.adm.activities.MainActivity','com.google.android.apps.adm/com.google.android.apps.adm.ui.MainActivity')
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
print(f'{len(items)} new icons; {len(entries)} catalog entries; 31 calendar variants preserved')
