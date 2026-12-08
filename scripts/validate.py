from pathlib import Path
import json,struct,xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[1]/'app/src/main'
entries=json.loads((base/'assets/catalog.json').read_text())
names={e['drawable'] for e in entries}
assert len(names)==len(entries) and names
for name in names:
    data=(base/'res/drawable-nodpi'/f'{name}.png').read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    assert struct.unpack('>II',data[16:24])==(512,512)
    assert data[25]==6, name
for f in ('appfilter','drawable'):
    content=(base/f'assets/{f}.xml').read_bytes()
    assert content==(base/f'res/xml/{f}.xml').read_bytes()
    tree=ET.fromstring(content)
    assert all(x.get('drawable') in names for x in tree.findall('item'))
    if f=='drawable': assert {x.get('drawable') for x in tree.findall('item')}==names
    if f=='appfilter':
        components=[x.get('component') for x in tree.findall('item')]
        assert len(components)==len(set(components))
        expected={('ComponentInfo{'+c+'}',e['drawable']) for e in entries for c in e['components']}
        assert expected=={(x.get('component'),x.get('drawable')) for x in tree.findall('item')}
        print(f'{len(components)} associações candidatas')
for f in base.rglob('*.xml'): ET.parse(f)
print(f'{len(names)} ícones PNG RGBA 512×512; XML e catálogo consistentes.')

# Atributo introduzido na API 27 não pode estar em tema base para minSdk 23.
base_styles=ET.parse(base/'res/values/styles.xml').getroot()
modern_styles=ET.parse(base/'res/values-v27/styles.xml').getroot()
assert not any(i.get('name')=='android:windowLightNavigationBar' for i in base_styles.iter('item'))
assert any(i.get('name')=='android:windowLightNavigationBar' and i.text=='true' for i in modern_styles.iter('item'))
assert modern_styles.find('style').get('parent')=='BaseAppTheme'
print('Temas de navegação separados por API 27; tema base preservado.')

# Dynamic calendars must cover all 31 dates, with a matching static fallback.
calendar_entries=[e for e in entries if e.get('calendarPrefix')]
assert calendar_entries
expected_calendars={("ComponentInfo{"+c+"}",e['calendarPrefix']) for e in calendar_entries for c in e['components']}
root=ET.parse(base/'assets/appfilter.xml').getroot()
assert expected_calendars=={(x.get('component'),x.get('prefix')) for x in root.findall('calendar')}
for e in calendar_entries:
    variants=[]
    for day in range(1,32):
        name=e['calendarPrefix']+str(day)
        assert name not in names
        data=(base/'res/drawable-nodpi'/f'{name}.png').read_bytes()
        assert data[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',data[16:24])==(512,512) and data[25]==6
        variants.append(data)
    assert len(set(variants))==31
assert {x.text for x in ET.parse(base/'res/values/icon_pack.xml').find('string-array')}==names
print(f'{len(expected_calendars)} associações de calendário dinâmico; 31 variantes únicas por calendário.')

# The active SVG masters must not reintroduce the external white rim.
root_dir=base.parents[2]
folders=[*(f'refined_v{i}' for i in range(1,7)),*(f'round{i}' for i in range(11,17))]
masters={p.stem:p for folder in folders for p in (root_dir/'artwork'/folder).glob('glass_*.svg')}
expected=names|{e['calendarPrefix']+str(d) for e in calendar_entries for d in range(1,32)}
assert set(masters)==expected
for name,path in masters.items():
    assert 'stroke="url(#rim)"' not in path.read_text(), name
print(f'{len(masters)} fontes ativas sem contorno externo.')

# Regression: components observed on the device in the 1.0.23 diagnostic.
fixture=json.loads((root_dir/'artwork/round16/diagnostico_1_0_23.json').read_text())
assert len(fixture)==13
actual={c:e['drawable'] for e in entries for c in e['components']}
assert all(actual.get(c)==name for c,name in fixture.items()), {c:name for c,name in fixture.items() if actual.get(c)!=name}
print('13 associações do diagnóstico 1.0.23 verificadas.')
