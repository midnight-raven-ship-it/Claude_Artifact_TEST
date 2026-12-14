#!/usr/bin/env python3
"""index.html / google.html のインラインスクリプトを編集したら実行してください。
CSP（Content-Security-Policy）に書かれたスクリプトのハッシュ値を、現在の内容に合わせて更新します。
ハッシュが一致しないとブラウザがスクリプトの実行を拒否し、アプリが動かなくなります。
使い方: python3 tools/update_csp.py
"""
import base64, hashlib, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
for name in ['index.html', 'google.html']:
    path = ROOT / name
    html = path.read_text(encoding='utf-8')
    inline = re.findall(r'<script>(.*?)</script>', html, re.S)
    if len(inline) != 1:
        sys.exit(f'{name}: インラインスクリプトはちょうど1つである必要があります（{len(inline)}個）')
    digest = base64.b64encode(hashlib.sha256(inline[0].encode('utf-8')).digest()).decode()
    new, n = re.subn(r"script-src 'sha256-[A-Za-z0-9+/=]*'", f"script-src 'sha256-{digest}'", html)
    if n != 1:
        sys.exit(f'{name}: CSP の script-src が見つかりません')
    path.write_text(new, encoding='utf-8')
    print(f'{name}: sha256-{digest}')
