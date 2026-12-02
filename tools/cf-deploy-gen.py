#!/usr/bin/env python3
"""Erzeugt aus dem Hugo-Build (Standard: ../cf-build) ein JavaScript für das Cloudflare-Tool `execute`
(Direct Upload nach Cloudflare Pages, Projekt taxomation-site).

Aufruf:  python3 tools/cf-deploy-gen.py [BUILD-ORDNER] [AUSGABE.js] [BRANCH]
BRANCH ist optional und standardmäßig 'main' (Produktion). Für eine Vorschau z. B. 'preview-paket-mail'.
Benötigt das Python-Paket `blake3` (Venv: /workspace/taxomation/cf-tools/v).
Das Skript lädt nur Dateien hoch, die Cloudflare noch nicht kennt (check-missing)."""
import os, sys, base64, json, mimetypes, blake3
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '/workspace/taxomation/cf-build')
out = sys.argv[2] if len(sys.argv) > 2 else '/workspace/taxomation/cf-tools/deploy.js'
branch = sys.argv[3] if len(sys.argv) > 3 else 'main'
mimetypes.add_type('font/woff2', '.woff2'); mimetypes.add_type('image/x-icon', '.ico')
mimetypes.add_type('application/pdf', '.pdf'); mimetypes.add_type('application/rss+xml', '.xml')
files = []
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        p = os.path.join(d, f); rel = '/' + os.path.relpath(p, root)
        b64 = base64.b64encode(open(p, 'rb').read()).decode()
        ext = os.path.splitext(f)[1][1:]
        h = blake3.blake3((b64 + ext).encode()).hexdigest()[:32]
        ct = mimetypes.guess_type(f)[0] or 'application/octet-stream'
        files.append(dict(path=rel, hash=h, ct=ct, b64=b64))
js = "async () => {\nconst files=" + json.dumps(files) + ";\n" + r"""
const tok=(await cloudflare.request({method:'GET',path:`/accounts/${accountId}/pages/projects/taxomation-site/upload-token`})).result.jwt;
const H={Authorization:'Bearer '+tok};
const miss=(await cloudflare.request({method:'POST',path:'/pages/assets/check-missing',headers:H,body:{hashes:files.map(f=>f.hash)}})).result;
const todo=files.filter(f=>miss.includes(f.hash));
const up=todo.length ? await cloudflare.request({method:'POST',path:'/pages/assets/upload',headers:H,body:todo.map(f=>({key:f.hash,value:f.b64,metadata:{contentType:f.ct},base64:true}))}) : {success:true,skipped:true};
await cloudflare.request({method:'POST',path:'/pages/assets/upsert-hashes',headers:H,body:{hashes:files.map(f=>f.hash)}});
const manifest={}; files.forEach(f=>manifest[f.path]=f.hash);
const form=new FormData(); form.append('manifest',JSON.stringify(manifest)); form.append('branch',""" + json.dumps(branch) + r""");
const dep=await cloudflare.request({method:'POST',path:`/accounts/${accountId}/pages/projects/taxomation-site/deployments`,body:form});
return {missing:miss.length,uploaded:todo.length,total:files.length,upSuccess:up.success,dep:{id:dep.result.id,url:dep.result.url,aliases:dep.result.aliases,env:dep.result.environment,stage:dep.result.latest_stage}};
}"""
open(out, 'w').write(js)
print(f'{len(files)} Dateien, {len(js)//1024} KB -> {out} (branch {branch})')
