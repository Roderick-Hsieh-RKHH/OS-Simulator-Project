from pathlib import Path
import re,json,posixpath
base=Path(__file__).resolve().parents[1]
paths=['index.html','task1/index.html','task2/index.html','task3/index.html','learn/index.html','extra/index.html','advanced/index.html']
def inline(path):
 p=base/path;s=p.read_text(encoding='utf8')
 s=re.sub(r'<link rel="stylesheet" href="([^"]+)"\s*>',lambda m:'<style>'+ (p.parent/m[1]).read_text(encoding='utf8')+'</style>',s)
 s=re.sub(r'<script src="([^"]+)"\s*></script>',lambda m:'<script>'+ (p.parent/m[1]).read_text(encoding='utf8')+'</script>',s)
 return s
pages={}
for path in paths:
 s=inline(path)
 def replace(m):
  target=m[1]
  if target.startswith('#'):return m[0]
  target=posixpath.normpath(posixpath.join(posixpath.dirname(path),target.split('#')[0]))+('#'+target.split('#',1)[1] if '#' in target else '')
  return f'href="#" data-route="{target}"'
 s=re.sub(r'href="([^"]+)"',replace,s)
 s+='<script>document.addEventListener("click",e=>{const a=e.target.closest("[data-route]");if(a){e.preventDefault();parent.postMessage({osRoute:a.dataset.route},"*")}});window.addEventListener("message",e=>{if(e.source===parent&&e.data&&e.data.osHash){document.getElementById(e.data.osHash)?.scrollIntoView()}});</script>'
 pages[path]=s
payload=json.dumps(pages,ensure_ascii=False).replace('<','\\u003c')
labels=['首頁','CPU 排程','程序同步','頁面置換','十章學習','延伸實驗','進階實驗']
buttons=''.join(f'<button data-path="{p}">{l}</button>' for p,l in zip(paths,labels))
result='''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OS Lab V4 — 單檔離線版</title><style>body{margin:0;background:#101c35;font:16px system-ui;color:white;display:flex;flex-direction:column;height:100dvh}nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center;padding:9px 14px}button{font:inherit;padding:7px 12px;border:1px solid #6d8bb5;background:#254367;color:white;border-radius:7px;cursor:pointer}button[aria-current=true]{background:#1c69d9}iframe{border:0;flex:1;width:100%;background:white}strong{margin-right:10px}</style><nav><strong>OS LAB V4 · 離線版</strong>'''+buttons+'''</nav><iframe id="viewer" title="OS 模擬器內容" sandbox="allow-scripts"></iframe><script>const pages='''+payload+''';const frame=document.getElementById('viewer');let hash='';function openPage(route){const [path,h='']=route.split('#');if(!Object.hasOwn(pages,path))return;hash=h;frame.srcdoc=pages[path];document.querySelectorAll('[data-path]').forEach(b=>b.setAttribute('aria-current',String(b.dataset.path===path)))}frame.onload=()=>{if(hash)frame.contentWindow.postMessage({osHash:hash},'*')};document.querySelectorAll('[data-path]').forEach(b=>b.onclick=()=>openPage(b.dataset.path));window.addEventListener('message',e=>{if(e.source===frame.contentWindow&&typeof e.data?.osRoute==='string')openPage(e.data.osRoute)});openPage('index.html');</script></html>'''
(base/'OS-Lab-Offline.html').write_text(result,encoding='utf8')
