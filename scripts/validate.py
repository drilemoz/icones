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
