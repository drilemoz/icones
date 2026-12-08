#!/usr/bin/env python3
"""Generate update metadata from the exact signed APK published by CI."""
import hashlib,json,re,sys
from pathlib import Path
version,code=sys.argv[1:]
assert re.fullmatch(r'\d+\.\d+\.\d+',version) and code.isdigit() and int(code)>0
root=Path(__file__).resolve().parents[1]
p=root/'dist'/f'UaiGlass-{version}.apk'
assert p.is_file() and p.stat().st_size>0
h=hashlib.sha256()
with p.open('rb') as f:
    for block in iter(lambda:f.read(65536),b''): h.update(block)
meta=dict(packageName='alsistemas.uaiglass',versionName=version,versionCode=int(code),size=p.stat().st_size,sha256=h.hexdigest())
(root/'dist/update.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Metadados de atualização gerados:',version,code)
