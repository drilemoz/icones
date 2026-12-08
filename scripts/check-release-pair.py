#!/usr/bin/env python3
"""Verify the public APK/metadata pair without private credentials."""
import hashlib,json,sys
from pathlib import Path
meta,apk,version,code=sys.argv[1:]
p=Path(apk); m=json.loads(Path(meta).read_text())
assert m['packageName']=='alsistemas.uaiglass'
assert m['versionName']==version and m['versionCode']==int(code)
assert p.stat().st_size==m['size']>0
h=hashlib.sha256()
with p.open('rb') as f:
    for block in iter(lambda:f.read(65536),b''): h.update(block)
assert h.hexdigest()==m['sha256']
print('APK e update.json correspondem:',version,code)
