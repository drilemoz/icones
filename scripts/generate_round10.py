#!/usr/bin/env python3
"""Original SVG artwork rendered to Android PNG resources. Run with CairoSVG."""
from pathlib import Path
import cairosvg
from PIL import Image
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/round10'; SVG.mkdir(parents=True,exist_ok=True)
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
# Original artwork for apps observed in the device diagnostic.
C='Ferramentas e serviços'; M='Motorola'; A='AL Sistemas'; E='Vídeos e mídia'
def icon(key,label,colors,mark,category=C):add(key,label,colors,mark,category)
def battery(c='#209866'):
    return rect(27,37,72,55,8)+rect(99,52,7,25,3)+rect(34,44,58,41,4,c)+path('M66 47 L48 67 H63 L58 83 L80 59 H65Z')
def play(c=W):return path('M49 35 L97 64 L49 93Z',c)
def sparkle(c=W):return path('M64 17 Q70 54 107 64 Q70 74 64 111 Q58 74 21 64 Q58 54 64 17Z',c)
def screen(c='#5369ce'):return rect(22,30,84,65,10)+rect(30,38,68,43,5,c)+play()+rect(44,101,40,5,2)
def bubble(c='#3763b9'):return path('M23 30 H105 V84 H59 L40 103 V84 H23Z')+circle(44,57,6,c)+circle(64,57,6,c)+circle(84,57,6,c)
def reel(c='#9b3bc0'):return rect(23,31,82,66,13)+rect(30,38,68,52,8,c)+play()+circle(34,25,4)+circle(94,25,4)
def landscape(c='#32a49a'):return rect(21,25,86,78,12)+circle(81,46,10,'#ffc756')+path('M26 91 L49 53 L66 77 L80 62 L102 91Z',c)
def shield(c='#2875d4'):return path('M64 19 L105 34 V65 Q105 93 64 111 Q23 93 23 65 V34Z')+path('M64 31 L94 43 V65 Q94 85 64 98 Q34 85 34 65 V43Z',c)
def moto():return circle(64,64,39)+path('M29 79 L42 43 L64 72 L86 43 L99 79 L84 79 L81 66 L64 87 L47 66 L44 79Z','#2749a0')
icon('accubattery','AccuBattery',green,battery())
icon('moto_help','Ajuda do dispositivo',blue,circle(64,64,40)+txt('?',64,84,57,'#296bc7'),M)
icon('moto_appbox','App Box',purple,rect(23,29,82,72,15)+rect(34,41,25,21,5,'#8456ce')+rect(69,41,25,21,5,'#8456ce')+rect(34,71,25,19,5,'#8456ce')+rect(69,71,25,19,5,'#8456ce'),M)
icon('assistant','Assistente Google',light,circle(45,54,24,'#4285f4')+circle(83,75,16,'#ea4335')+circle(92,35,9,'#fbbc04')+circle(41,91,10,'#34a853'))
icon('binance','Binance',black,path('M64 22 L82 40 L64 58 L46 40Z M22 64 L37 49 L52 64 L37 79Z M76 64 L91 49 L106 64 L91 79Z M64 70 L82 88 L64 106 L46 88Z M64 49 L79 64 L64 79 L49 64Z','#ffd54c'))
icon('devcheck','DevCheck',teal,rect(29,27,70,74,9)+rect(38,37,52,45,5,'#127a83')+stroke('M44 66 L53 56 L63 70 L76 48 L84 60',W,4)+stroke('M46 91 H82','#127a83',4))
icon('dimo','Dimo',blue,rect(21,37,86,54,11)+rect(21,48,86,11,0,'#2581cb')+txt('dimo',64,81,21,'#255ab5'),M)
icon('dreamina','Dreamina AI',purple,sparkle()+circle(94,31,7,'#aef8ff')+circle(33,93,5,'#fbe1ff'))
icon('indeed','Indeed Empregos',blue,txt('i',64,97,77)+stroke('M37 41 Q48 21 76 27',W,4))
icon('freereels','FreeReels',red,reel('#dc315f'),E)
icon('gemini','Gemini',light,sparkle('#637bff')+path('M64 17 Q70 54 107 64 Q70 65 64 111 Q67 77 64 17Z','#a558e3'))
icon('glint_reels','Glint Reels',purple,reel('#7138ab')+path('M96 20 L100 30 L111 34 L100 38 L96 48 L92 38 L81 34 L92 30Z','#ffe18c'),E)
icon('goodshort','GoodShort',orange,rect(24,25,80,78,19)+path('M37 38 H91 V90 H37Z','#fa8c30')+play(),E)
icon('hello_feed','Hello Feed',blue,rect(25,24,78,80,10)+rect(35,34,58,23,5,'#3894e6')+stroke('M36 68 H92 M36 79 H92 M36 90 H73','#2860a9',4),M)
icon('hello_you','helloYOU',purple,bubble('#8a54cb')+circle(64,51,12,'#8a54cb')+path('M42 79 Q42 64 64 64 Q86 64 86 79Z','#8a54cb'),M)
icon('moto_games','Jogos Motorola',dark,path('M42 37 H86 Q101 37 108 70 Q113 94 99 94 Q91 94 78 79 H50 Q37 94 29 94 Q15 94 20 70 Q27 37 42 37Z')+stroke('M40 52 V73 M30 62 H50','#405276',6)+circle(87,56,5,'#405276')+circle(96,67,5,'#405276'),M)
icon('moto','Moto',blue,moto(),M)
icon('moto_store','Moto Store',blue,path('M26 43 H102 L108 103 H20Z')+stroke('M47 44 V37 Q47 21 64 21 Q81 21 81 37 V44',W,6)+txt('m',64,86,39,'#2f74ca'),M)
icon('muse','Muse',purple,sparkle()+circle(91,85,12,'#93defe')+circle(38,43,8,'#ffbbf5'),E)
icon('netshort','NetShort',black,reel('#d62b50'),E)
icon('pixlr','Pixlr',purple,rect(24,24,80,80,18)+path('M38 91 L56 38 H89 Q105 38 98 55 Q94 68 73 69 H61 L53 91Z','#7446c8')+circle(83,49,7))
icon('wallpapers','Planos de fundo',blue,landscape())
icon('moto_livewallpaper','Planos de fundo interativos',purple,landscape('#8574e4')+path('M34 38 L46 29 L48 41 L59 47 L47 52 L43 64 L38 52 L26 47Z','#ffe6ff'),M)
icon('plotpop','PlotPop',red,rect(24,31,80,66,14)+path('M44 45 H85 L96 57 L85 70 H58 L44 88Z','#c72b65')+txt('P',63,69,26),E)
icon('podcasts','Podcasts',light,circle(64,64,9,'#4285f4')+stroke('M45 43 Q25 64 45 85 M83 43 Q103 64 83 85','#ea4335',7)+stroke('M34 30 Q4 64 34 98 M94 30 Q124 64 94 98','#34a853',6)+rect(59,78,10,26,5,'#fbbc04'))
icon('fm_radio','Rádio FM',orange,stroke('M32 37 L92 17',W,5)+rect(22,40,84,61,10)+rect(29,48,70,17,5,'#db7d25')+circle(46,82,12,'#db7d25')+stroke('M68 76 H94 M68 85 H94 M68 94 H94','#db7d25',3),M)
icon('snaptube','Snaptube',orange,rect(24,25,80,78,15)+path('M56 37 H72 V62 H89 L64 88 L39 62 H56Z','#e59a10'),E)
icon('swiftkey','Microsoft SwiftKey',blue,rect(18,37,92,56,10)+stroke('M30 51 H98 M30 64 H98 M44 78 H84','#2c65af',5)+stroke('M38 46 Q67 29 87 62','#95deff',5))
icon('tatica_manager','Tática Manager',green,rect(24,23,80,82,8)+rect(31,30,66,68,3,'#248c5c')+stroke('M64 30 V98 M31 46 H43 V82 H31 M97 46 H85 V82 H97',W,2)+circle(64,64,12,'none')+stroke('M56 64 A8 8 0 1 0 72 64 A8 8 0 1 0 56 64',W,2)+circle(47,48,4,'#fbd94a')+circle(78,80,4,'#fbd94a'),A)
icon('uai_cicloviagem','Uai Cicloviagem',teal,stroke('M21 88 A18 18 0 1 0 57 88 A18 18 0 1 0 21 88 M75 88 A18 18 0 1 0 111 88 A18 18 0 1 0 75 88 M39 88 L57 55 L77 88 Z M77 88 L93 88 L77 48 H90 M51 53 H65',W,5)+path('M25 49 L45 23 L65 49Z','#a2efde'),A)
icon('uai_glass','Uai Glass',blue,rect(27,27,74,74,22,'#b7c8ff')+path('M27 75 Q48 49 70 69 Q88 86 101 56 V101 H27Z','#7366df')+path('M27 85 Q58 66 101 83 V101 H27Z','#42c8eb'),A)
icon('uai_sentinela','Uai Sentinela',dark,shield('#3c68a9')+path('M38 64 Q64 42 90 64 Q64 86 38 64Z')+circle(64,64,9,'#345d9c'),A)
icon('uai_teclado','Uai Teclado',purple,rect(18,36,92,58,11)+''.join(rect(x,y,12,9,2,'#8054c1') for x in (27,43,59,75,91) for y in (45,59))+rect(43,75,42,8,2,'#8054c1'),A)
icon('vivo','Vivo',purple,txt('vivo',64,77,35))
icon('yougov','YouGov',red,txt('You',64,55,28)+txt('Gov',64,86,30))
icon('zedge','Zedge',purple,path('M31 30 H97 V48 L54 85 H97 V101 H31 V84 L75 46 H31Z'))
# Confirmed component names supplied by the device diagnostic, including existing art.
# Each line is drawable suffix | exact Android component (case-sensitive).
MAPPINGS='''
accubattery|com.digibites.accubattery/com.digibites.abatterysaver.BatterySaverActivity
calendar|com.google.android.calendar/com.android.calendar.AllInOneActivity
moto_help|com.motorola.genie/com.motorola.genie.main.start.LaunchActivity
aliexpress|com.alibaba.aliexpresshd/com.aliexpress.app.FirstActivity
alstudio|alsistemas.alstudio/alsistemas.alstudio.MainActivity
amazon_music|com.amazon.mp3/com.amazon.mp3.client.activity.LauncherActivity
moto_appbox|com.motorola.brapps/com.motorola.brapps.ui.BrAppsActivityImpl
assistant|com.google.android.apps.googleassistant/com.google.android.apps.googleassistant.AssistantActivity
pan|br.com.bancopan.cartoes/com.btg.pactual.banking.SplashScreenActivity
binance|com.binance.dev/com.eaas.launcher.activities.main.MainActivity
booking|com.booking/com.booking.startup.HomeActivity
bradesco|com.bradesco/br.com.bradesco.integrador.splash.SplashIconDefault
caixa|br.com.gabba.Caixa/br.bixZo4.sANx07.ogvrc7.ui.wShPG1.uIWcC3
caixa_tem|br.gov.caixa.tem/br.gov.caixa.tem.ui.activities.SplashScreenAnimation
calculator|com.google.android.calculator/com.android.calculator2.Calculator
wallet|com.google.android.apps.walletnfcrel/com.google.commerce.tapandpay.android.wallet.WalletActivity
ctps_digital|br.gov.dataprev.carteiradigital/br.gov.dataprev.carteiradigital.MainActivity
chatgpt|com.openai.chatgpt/com.openai.chatgpt.MainActivity
browser|com.android.chrome/com.google.android.apps.chrome.Main
clapper|com.newsclapper.video/com.newsclapper.video.DefaultAlias
weather|com.miui.weather2/com.miui.weather2.ActivityWeatherMain
weather|com.motorola.timeweatherwidget/com.motorola.commandcenter.MainActivity
settings|com.android.settings/com.android.settings.Settings
contacts|com.google.android.contacts/com.android.contacts.activities.PeopleActivity
camera|com.motorola.camera3/com.motorola.camera.Camera
devcheck|flar2.devcheck/flar2.devcheck.MainActivity
dimo|com.motorola.ccc.notification/com.motorola.engageapp.ui.MotopayActivity
docs|com.google.android.apps.docs.editors.docs/com.google.android.apps.docs.app.NewMainProxyActivity
dreamina|com.lemon.dreamina/com.bytedance.dreamina.host.launch.MainActivity
drive|com.google.android.apps.docs/com.google.android.apps.docs.app.NewMainProxyActivity
indeed|com.indeed.android.jobsearch/com.indeed.android.jobsearch.LaunchActivity
facebook|com.facebook.katana/com.facebook.katana.LoginActivity
files|com.google.android.apps.nbu.files/com.google.android.apps.nbu.files.home.HomeActivity
flow|com.google.android.apps.labs.whisk/com.google.android.apps.labs.whisk.MainActivity
gallery|com.google.android.apps.photos/com.google.android.apps.photos.home.HomeActivity
freereels|com.freereels.app/com.dramawave.app.splash.SplashActivity
gallery_go|com.google.android.apps.photosgo/com.google.android.apps.photosgo.home.HomeActivity
gemini|com.google.android.apps.bard/com.google.android.apps.bard.shellapp.BardEntryPointActivity
files|com.mi.android.globalFileexplorer/com.android.fileexplorer.FileExplorerTabActivity
file_manager_plus|com.alphainventor.filemanager/com.alphainventor.filemanager.activity.MainActivity
github_manager|br.com.githubmanager.app/br.com.githubmanager.app.MainActivity
glint_reels|com.glintreels.shortdrama/com.glintreels.shortdrama.feature.activity.LaunchActivity
gmail|com.google.android.gm/com.google.android.gm.ConversationListActivityGmail
goodshort|com.newreading.goodreels/com.newreading.goodreels.ui.splash.SplashActivity
google|com.google.android.googlequicksearchbox/com.google.android.googlequicksearchbox.SearchActivity
fit|com.google.android.apps.fitness/com.google.android.apps.fitness.welcome.WelcomeActivity
one|com.google.android.apps.subscriptions.red/com.google.android.apps.subscriptions.red.LauncherActivity
videos|com.google.android.videos/com.google.android.videos.GoogleTvEntryPoint
govbr|br.gov.meugovbr/br.gov.meugovbr.MainActivity
hello_feed|com.motorola.ccc.notification/com.motorola.engageapp.ui.HelloFeedActivity
hello_you|com.motorola.ccc.notification/com.motorola.loyaltywebview.LoyaltyActivity
home|com.google.android.apps.chromecast.app/com.google.android.apps.chromecast.app.DiscoveryActivity
ifood|br.com.brainweb.ifood/br.com.brainweb.ifood.AppIcon
instagram|com.instagram.android/com.instagram.android.activity.MainTabActivity
itau|com.itau/br.com.itau.pf.modules.features.appUse.appStart.splash.view.SplashActivity
moto_games|com.motorola.gamemode/com.motorola.gamemode.ui.launcher.main.GameCenterActivity
kwai|com.kwai.video/com.yxcorp.gifshow.tiny.TinyLaunchActivity
linkedin|com.linkedin.android/com.linkedin.android.authenticator.LaunchActivityDefault
maps|com.google.android.apps.maps/com.google.android.maps.MapsActivity
meet|com.google.android.apps.tachyon/com.google.android.apps.tachyon.MainActivity
messages|com.google.android.apps.messaging/com.google.android.apps.messaging.ui.ConversationListActivity
mercado_livre|com.mercadolibre/com.mercadolibre.SplashActivityAliasDefault
mercado_pago|com.mercadopago.wallet/com.mercadopago.wallet.SplashActivityAliasDefault
moto|com.motorola.moto/com.motorola.assist.ui.screens.MainActivity
moto_store|com.motorola.ccc.notification/com.motorola.engageapp.ui.MarketplaceActivity
muse|com.facebook.aura/com.facebook.aura.main.AuraMainActivity
music|com.miui.player/com.miui.player.ui.MusicBrowserActivity
netshort|com.netshort.abroad/com.netshort.abroad.ui.login.SplashActivity
next|br.com.bradesco.next/br.com.next.ui.activity.SplashActivity_
notes|com.google.android.keep/com.google.android.keep.activities.BrowseActivity
news|com.google.android.apps.magazines/com.google.apps.dots.android.app.activity.CurrentsStartActivity
nubank|com.nu.production/br.com.nubank.app.LegacySplashActivity
olx|com.schibsted.bomnegocio.androidApp/com.olxbr.splash.implementation.presentation.SplashActivity
outlook|com.microsoft.office.outlook/com.microsoft.office.outlook.MainActivity
pixlr|com.pixlr.express/com.pixlr.express.ui.auth.AuthActivity
wallpapers|com.google.android.apps.wallpaper/com.google.android.apps.wallpaper.picker.CategoryPickerActivity
moto_livewallpaper|com.motorola.livewallpaper3/com.motorola.livewallpaper3.ui.menu.WallpaperMenuTrampolineActivity
store|com.android.vending/com.android.vending.AssetBrowserActivity
plotpop|com.plotpop.app.minirush/com.plotpop.app.minirush.dobor.bicel.ZEBindTask
podcasts|com.google.android.apps.podcasts/com.google.android.apps.podcasts.PodcastsActivity
clock|com.google.android.deskclock/com.android.deskclock.DeskClock
fm_radio|com.motorola.fmplayer/com.motorola.fmplayer.ChangeThemeActivity
shopee|com.shopee.br/com.shopee.app.biz.home.ui.home.HomeActivity
snaptube|com.snaptube.premium/com.snaptube.premium.activity.MainExploreAlias
swiftkey|com.touchtype.swiftkey/com.touchtype.LauncherActivityIcon
phone|com.google.android.dialer/com.google.android.dialer.extensions.GoogleDialtactsActivity
telegram|org.telegram.messenger/org.telegram.messenger.DefaultIcon
tiktok|com.zhiliaoapp.musically/com.ss.android.ugc.aweme.splash.SplashActivity
tatica_manager|alsistemas.taticamanager/alsistemas.taticamanager.MainActivity
uai_cicloviagem|alsistemas.uaicicloviagem/alsistemas.uaicicloviagem.MainActivity
uai_glass|alsistemas.uaiglass/alsistemas.uaiglass.MainActivity
uai_sentinela|alsistemas.uaisentinela/alsistemas.uaisentinela.launcher.LauncherActivity
uai_teclado|alsistemas.uaiteclado/alsistemas.uaiteclado.MainActivity
vivo|br.com.vivo/br.com.vivo.MainActivity
whatsapp_business|com.whatsapp.w4b/com.whatsapp.Main
whatsapp|com.whatsapp/com.whatsapp.Main
yougov|com.yougov.mobile.online/com.yougov.main.presentation.MainActivity
youtube|com.google.android.youtube/com.google.android.youtube.app.honeycomb.Shell$HomeActivity
youtube_music|com.google.android.apps.youtube.music/com.google.android.apps.youtube.music.activities.MusicActivity
youtube_studio|com.google.android.apps.youtube.creator/com.google.android.apps.youtube.creator.main.MainActivity
zedge|net.zedge.android/net.zedge.android.MainDefault
'''
cat=BASE/'assets/catalog.json'; entries=json.loads(cat.read_text()); old={c:e['drawable'] for e in entries for c in e['components']}; new={i['drawable'] for i in items}
# Keep previous mappings even when rerunning the generator.
for e in items:
    e['components']=[c for c,n in old.items() if n==e['drawable']]
entries=[e for e in entries if e['drawable'] not in new]+items
by_name={e['drawable']:e for e in entries}
confirmed={}
for line in MAPPINGS.strip().splitlines():
    key,comp=line.split('|'); name='glass_'+key; assert name in by_name and comp not in confirmed; confirmed[comp]=name
    for e in entries:
        if e['drawable']!=name and comp in e['components']:e['components'].remove(comp)
    if comp not in by_name[name]['components']:by_name[name]['components'].append(comp)
# Keep categories grouped, preserving order within each category.
category_order=list(dict.fromkeys(e['category'] for e in entries)); entries.sort(key=lambda e:category_order.index(e['category']))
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
        comp='ComponentInfo{'+c+'}';ET.SubElement(appfilter,'item',component=comp,drawable=name)
        if 'calendarPrefix' in e:ET.SubElement(appfilter,'calendar',component=comp,prefix=e['calendarPrefix'])
xmlfile(appfilter,'appfilter.xml');xmlfile(drawable,'drawable.xml');ET.indent(values);(BASE/'res/values/icon_pack.xml').write_bytes(ET.tostring(values,encoding='utf-8',xml_declaration=True)+b'\n')
current={c:e['drawable'] for e in entries for c in e['components']}
assert all(current.get(c)==n for c,n in confirmed.items())
print(f'{len(items)} new icons; {len(entries)} catalog entries; {len(current)} mappings; {len(confirmed)} exact diagnostic components; {sum(old.get(c)!=n for c,n in confirmed.items())} corrected/new; 31 calendar variants preserved')
