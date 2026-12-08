#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round4'; SVG.mkdir(parents=True,exist_ok=True)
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
light=('#ffffff','#c8d8ed'); blue=('#69d5ff','#1754c9'); dark=('#52617e','#151c30'); green=('#7dedaa','#078a56'); purple=('#b986fa','#6320a6'); orange=('#ffc36a','#f06a16'); red=('#ff859b','#c5153c')
H='Tela inicial'; F='Bancos e pagamentos'; W='#f8fbff'
add('alstudio','ALStudio',blue,rect(27,43,74,57,12)+path('M25 31 L95 19 L101 39 L30 51Z')+stroke('M39 31 L49 43 M60 27 L70 39 M82 23 L92 35','#236de0',5)+path('M54 58 L78 72 L54 86Z','#246de0'),H,['alsistemas.alstudio/alsistemas.alstudio.MainActivity'])
add('file_manager_plus','Arquivos — File Manager +',orange,rect(24,30,70,49,8,'#fff5d4')+rect(30,37,72,58,9,'#ffc651')+rect(24,48,80,50,9,'#fff1c7')+rect(50,60,34,33,6,'#c58b40')+txt('F',67,85,27),H,['com.alphainventor.filemanager/com.alphainventor.filemanager.activity.MainActivity','com.alphainventor.filemanager/com.alphainventor.filemanager.MainActivity'])
add('gallery_go','Galeria do Google',light,rect(27,28,74,72,12,'#ffffff')+path('M27 40 Q27 28 39 28 H91 V42 H42 V67 H27Z','#ea4335')+path('M101 39 V83 H87 V42Z','#fbbc04')+path('M27 70 Q55 43 78 84 H27Z','#34a853')+path('M27 83 H101 V91 Q101 100 89 100 H39 Q27 100 27 91Z','#4285f4')+circle(73,55,9,'#fbbc04'),H,['com.google.android.apps.photosgo/com.google.android.apps.photosgo.home.HomeActivity','com.google.android.apps.photosgo/com.google.android.apps.photosgo.HomeActivity','com.google.android.apps.photosgo/com.google.android.apps.photosgo.gallery.GalleryActivity'])
# Six interwoven loops, an original stylized mark.
loops=''.join(f'<g transform="rotate({a} 64 64)">'+stroke('M64 32 Q82 23 93 39 Q103 54 89 66 L60 83','#18785f',5.5)+'</g>' for a in range(0,360,60))
add('chatgpt','ChatGPT',light,loops,H,['com.openai.chatgpt/com.openai.chatgpt.MainActivity','com.openai.chatgpt/com.openai.chatgpt.MainActivityAlias'])
add('aliexpress','AliExpress',red,rect(28,43,72,53,11)+stroke('M47 46 V35 Q64 16 81 35 V46',W,7)+path('M30 68 L52 81 L94 57 L76 88 L53 106Z','#ffcf39'),H,['com.alibaba.aliexpresshd/com.aliexpress.module.welcome.SplashActivity','com.alibaba.aliexpresshd/com.alibaba.aliexpresshd.SplashActivity','com.alibaba.aliexpresshd/com.aliexpress.module.home.MainActivity'])
add('github_manager','GitHub Manager',purple,rect(25,28,48,20,7,'#e3ddff')+rect(25,39,78,60,12,'#e3ddff')+stroke('M45 56 V83 M45 65 H71 Q84 65 84 78','#6a45b3',6)+circle(45,54,7,'#6a45b3')+circle(45,86,7,'#6a45b3')+circle(84,82,7,'#6a45b3'),H,['alsistemas.githubmanager/alsistemas.githubmanager.MainActivity'])
add('flow','Flow',dark,path('M32 37 Q30 33 40 36 L96 51 Q103 54 103 64 Q103 73 96 77 L40 92 Q32 95 32 86Z','#f6fbff')+path('M84 48 L100 52 Q109 64 100 77 L84 82Z','#fbb866')+path('M91 50 L99 52 Q106 64 99 76 L91 79Z','#83c8ff'),H)
# Distinct programmatic bank marks; candidates are not device-verified.
def bank(key,label,colors,mark,pkg,acts=()):
    add(key,label,colors,mark,F,[pkg+'/'+a for a in acts])
def word(t,c=W,s=34):return txt(t,64,76,s,c)
def card(c=W):return rect(23,39,82,51,10,c)+rect(23,49,82,9,'#ffffff55')+rect(34,69,20,10,3,'#ffffff99')
bank('nubank','Nubank',purple,stroke('M31 83 V53 Q31 39 45 39 Q59 39 59 53 V76 Q59 90 74 90 Q89 90 89 76 V44',W,10)+stroke('M89 44 Q103 44 103 58 V82',W,8),'com.nu.production',['br.com.nubank.shell.screens.splash.SplashActivity','br.com.nubank.app.valhalla.ValhallaBaseSplashActivity','br.com.nubank.app.LegacySplashActivity'])
bank('inter','Banco Inter',orange,word('inter',W,34),'br.com.intermedium',['br.com.intermedium.MainActivity','br.com.intermedium.ui.splash.SplashActivity'])
bank('itau','Itaú',orange,rect(24,24,80,80,16,'#17417e')+word('itaú','#fff1ba',33),'com.itau',['com.itau.MainActivity','com.itau.ui.splash.SplashActivity'])
bank('bradesco','Bradesco',red,stroke('M30 50 Q49 29 78 44 Q96 52 100 71 M65 32 V94 M48 60 V94',W,8),'com.bradesco',['com.bradesco.MainActivity','com.bradesco.splash.SplashActivity'])
bank('bb','Banco do Brasil',('#fff47c','#edca17'),stroke('M30 52 L55 28 L95 68 L73 90 L43 60 M98 77 L73 101 L33 61 L55 39 L85 69','#174cba',9),'br.com.bb.android',['br.com.bb.android.MainActivity','br.com.bb.android.activity.MainActivity'])
bank('caixa','CAIXA',blue,stroke('M36 31 L92 97',W,19)+stroke('M92 31 L36 97','#ffac43',19),'br.com.gabba.Caixa',['br.com.gabba.Caixa.MainActivity','br.com.gabba.Caixa.SplashActivity'])
bank('caixa_tem','CAIXA Tem',blue,rect(25,33,78,59,15)+path('M34 83 L28 105 L53 90Z')+txt('tem',64,70,28,'#1972b7')+circle(92,31,10,'#fbb03b'),'br.gov.caixa.tem',['br.gov.caixa.tem.MainActivity','br.gov.caixa.tem.activities.MainActivity'])
bank('santander','Santander',red,path('M65 23 Q81 44 72 58 Q100 70 99 87 Q95 102 64 102 Q34 102 29 87 Q25 69 52 61 Q46 47 58 35 Q57 49 65 55 Q72 41 65 23Z'),'com.santander.app',['com.santander.app.MainActivity','com.santander.app.SplashActivity'])
bank('picpay','PicPay',green,stroke('M38 96 V35 H67 Q89 35 89 57 Q89 78 67 78 H51',W,11)+circle(91,92,5),'com.picpay',['com.picpay.MainActivity','com.picpay.splash.SplashActivity'])
bank('mercado_pago','Mercado Pago',blue,circle(64,64,40,'#d9f3ff')+stroke('M33 59 L50 47 L65 61 L76 54 L94 69 M35 70 L53 87 L72 84 L92 65','#2479bd',7)+stroke('M54 72 L66 83 M62 65 L78 78','#2479bd',5),'com.mercadopago.wallet',['com.mercadopago.wallet.MainActivity','com.mercadopago.wallet.SplashActivity'])
bank('pagbank','PagBank',green,circle(64,64,35,'#fff38a')+stroke('M42 88 V40 H65 Q85 40 85 56 Q85 72 65 72 H49','#17764f',9),'br.com.uol.ps.myaccount',['br.com.uol.ps.myaccount.MainActivity','br.com.uol.ps.myaccount.ui.splash.SplashActivity'])
bank('c6','C6 Bank',dark,word('C6',W,44),'com.c6bank.app',['com.c6bank.app.MainActivity','com.c6bank.app.SplashActivity'])
bank('neon','Neon',blue,stroke('M38 89 V39 L90 89 V39',W,12),'br.com.neon',['br.com.neon.MainActivity','br.com.neon.ui.splash.SplashActivity'])
bank('pan','Banco PAN',blue,word('PAN',W,32),'br.com.bancopan.cartoes',['br.com.bancopan.cartoes.MainActivity','br.com.bancopan.cartoes.SplashActivity'])
bank('next','next',green,word('next',W,34),'br.com.bradesco.next',['br.com.bradesco.next.MainActivity','br.com.bradesco.next.SplashActivity'])
bank('sicredi','Sicredi',green,''.join(f'<g transform="rotate({i*60} 64 64)">'+path('M65 29 Q89 35 80 57 L65 64Z')+'</g>' for i in range(6)),'br.com.sicredi.app',['br.com.sicredi.app.MainActivity','br.com.sicredi.app.SplashActivity'])
bank('sicoob','Sicoob',('#8ce2bd','#07846f'),stroke('M64 28 L99 90 H29Z',W,11)+stroke('M48 56 L80 56 L64 85Z','#b8e442',7),'br.com.sicoobnet',['br.com.sicoobnet.MainActivity','br.com.sicoobnet.SplashActivity'])
bank('paypal','PayPal',blue,stroke('M45 86 L54 31 H76 Q98 31 91 52 Q88 67 67 67 H51',W,12)+stroke('M57 98 L66 54 H83 Q103 54 95 73 Q91 85 72 85 H61','#7de2ff',10),'com.paypal.android.p2pmobile',['com.paypal.android.p2pmobile.activity.MainActivity','com.paypal.android.p2pmobile.activity.SplashActivity'])
bank('wise','Wise',green,stroke('M32 42 L57 86 L70 59 L82 86 L100 42','#143d2b',10),'com.transferwise.android',['com.transferwise.android.MainActivity','com.transferwise.android.SplashActivity'])
bank('recargapay','RecargaPay',purple,circle(64,64,35)+path('M65 31 L43 67 H62 L56 98 L86 56 H67Z','#6a39a8'),'com.recarga.recarga',['com.recarga.recarga.MainActivity','com.recarga.recarga.SplashActivity'])
# Idempotent catalog generation; preserve other rounds.
cat=BASE/'assets/catalog.json'; entries=json.loads(cat.read_text()); new={i['drawable'] for i in items}; entries=[e for e in entries if e['drawable'] not in new]
for e in entries:
    e.setdefault('category','Essenciais')
    if e['drawable']=='glass_email':e['components']=[c for c in e['components'] if not c.startswith('com.google.android.gm/')]
    if e['drawable']=='glass_calendar':
        e['calendarPrefix']='glass_calendar_day_'
        for c in ['com.google.android.calendar/com.android.calendar.LaunchActivity','com.android.calendar/com.android.calendar.LaunchActivity','com.samsung.android.calendar/com.samsung.android.calendar.activity.MainActivity']:
            if c not in e['components']:e['components'].append(c)
entries+=items
# Additional candidate launcher activities; no guesses for variable WebAPK IDs.
extra={
 'glass_drive':['com.google.android.apps.docs/com.google.android.apps.docs.app.MainActivity','com.google.android.apps.docs/com.google.android.apps.docs.app.DriveMainActivity'],
 'glass_youtube_studio':['com.google.android.apps.youtube.creator/com.google.android.apps.youtube.creator.MainActivity','com.google.android.apps.youtube.creator/com.google.android.apps.youtube.creator.activities.CreatorActivity'],
}
for e in entries:
    for c in extra.get(e['drawable'],[]):
        if c not in e['components']:e['components'].append(c)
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
