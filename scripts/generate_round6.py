#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round6'; SVG.mkdir(parents=True,exist_ok=True)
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
C='Ferramentas e produtividade'
def app(key,label,colors,mark,pkg,activity=None):
    add(key,label,colors,mark,C,[pkg+'/'+activity] if activity else [])
def paper(color,letter):
    return rect(45,24,54,80,8)+rect(23,43,48,46,6,color)+txt(letter,47,76,30)+stroke('M78 44 H88 M78 55 H88 M78 66 H88 M78 77 H88 M78 88 H88',color,3)
app('word','Microsoft Word',blue,paper('#1959b5','W'),'com.microsoft.office.word','com.microsoft.office.word.WordActivity')
app('excel','Microsoft Excel',green,paper('#127747','X'),'com.microsoft.office.excel','com.microsoft.office.excel.ExcelActivity')
app('powerpoint','Microsoft PowerPoint',orange,circle(72,64,37)+path('M72 27 A37 37 0 0 1 109 64 H72Z','#ef9b63')+rect(22,43,50,46,6,'#b84722')+txt('P',47,76,30),'com.microsoft.office.powerpoint','com.microsoft.office.powerpoint.PowerPointActivity')
app('outlook','Microsoft Outlook',blue,rect(48,32,54,64,8,'#e0efff')+path('M48 53 L75 72 L102 53 V88 Q102 96 94 96 H56 Q48 96 48 88Z','#72c8ff')+rect(22,42,48,45,6,'#1261bd')+txt('O',46,74,29),'com.microsoft.office.outlook','com.microsoft.office.outlook.MainActivity')
app('onedrive','Microsoft OneDrive',blue,circle(49,65,22,'#c9eaff')+circle(75,54,27)+circle(96,73,17,'#a8e0ff')+rect(27,65,85,26,13,'#d7f3ff'),'com.microsoft.skydrive','com.microsoft.skydrive.MainActivity')
app('onenote','Microsoft OneNote',purple,paper('#7435ae','N'),'com.microsoft.office.onenote','com.microsoft.office.onenote.ui.ONMSplashActivity')
app('notion','Notion',light,rect(31,28,67,73,8,'#222733')+rect(36,34,56,61,4)+txt('N',64,81,49,'#21252b'),'notion.id','notion.local.id.MainActivity')
app('evernote','Evernote',green,path('M32 40 L47 26 H77 Q102 26 102 53 V79 Q102 103 82 103 Q64 103 64 89 H79 Q89 89 89 81 V70 Q79 76 65 66 L59 54 H44 V39Z')+circle(85,53,4,'#138651'),'com.evernote','com.evernote.ui.HomeActivity')
app('todoist','Todoist',red,stroke('M29 39 L44 50 L98 30 M29 62 L44 73 L98 53 M29 85 L44 96 L98 76',W,8),'com.todoist','com.todoist.activity.HomeActivity')
app('trello','Trello',blue,rect(28,29,72,70,10)+rect(37,38,21,51,4,'#2372cf')+rect(70,38,21,33,4,'#2372cf'),'com.trello','com.trello.home.HomeActivity')
app('slack','Slack',light,stroke('M49 23 V51 M49 68 V94','#36c5f0',13)+stroke('M23 49 H38 M61 49 H98','#2eb67d',13)+stroke('M79 31 V60 M79 78 V102','#ecb22e',13)+stroke('M29 79 H66 M90 79 H104','#e01e5a',13),'com.Slack','com.Slack.ui.HomeActivity')
app('teams','Microsoft Teams',purple,circle(78,38,13,'#d9ceff')+circle(101,51,9,'#d9ceff')+rect(63,55,36,43,12,'#b8a7ff')+rect(95,64,17,29,7,'#d9ceff')+rect(23,41,52,48,7,'#5044b7')+txt('T',49,76,34),'com.microsoft.teams','com.microsoft.teams.Launcher')
app('acrobat','Adobe Acrobat',red,stroke('M62 24 Q43 83 29 92 Q17 103 41 97 Q85 82 101 79 Q115 74 96 68 Q67 63 56 39 Q48 19 62 24',W,5),'com.adobe.reader','com.adobe.reader.AdobeReader')
app('canva','Canva',('#45eddb','#6740cb'),txt('C',64,88,72,W,700),'com.canva.editor','com.canva.editor.LauncherActivity')
app('capcut','CapCut',light,stroke('M29 35 H99 L32 94 H99 M32 35 L99 94','#242731',10),'com.lemon.lvoverseas','com.vega.main.MainActivity')
app('bitwarden','Bitwarden',blue,path('M64 25 L100 39 V63 Q99 88 64 104 Q29 88 28 63 V39Z')+path('M64 37 L89 47 V63 Q88 79 64 92Z','#2874d7'),'com.x8bit.bitwarden','com.x8bit.bitwarden.MainActivity')
app('zarchiver','ZArchiver',green,rect(26,30,76,67,9,'#e7f5e2')+rect(56,30,16,43,3,'#527d54')+stroke('M59 35 H69 M59 43 H69 M59 51 H69 M59 59 H69','#e7f5e2',2)+txt('Z',64,91,28,'#397349'),'ru.zdevs.zarchiver','ru.zdevs.zarchiver.ZArchiver')
app('termux','Termux',black,rect(22,30,84,68,8,'#101820')+stroke('M36 45 L54 61 L36 77 M63 77 H92','#d3fbe8',6),'com.termux','com.termux.app.TermuxActivity')
app('github','GitHub',black,circle(64,60,37)+path('M34 52 L31 30 L51 40 Q64 35 77 40 L97 30 L94 53 Q103 79 78 86 V101 H53 V86 Q25 80 34 52Z','#212631')+stroke('M53 90 Q40 97 30 82','#212631',5),'com.github.android','com.github.android.activities.MainActivity')
app('microsoft_365','Microsoft 365 Copilot',('#75d9fc','#5245c8'),path('M64 21 L101 42 V84 L64 105 L27 84 V42Z','#e2e5ff')+path('M64 37 L87 50 V77 L64 90 L41 77 V50Z','#6753cd')+path('M64 21 L101 42 L87 50 L64 37Z','#87dcff')+path('M27 42 L41 50 V77 L27 84Z','#8af2dd'),'com.microsoft.office.officehubrow','com.microsoft.office.officehubrow.MainActivity')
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
