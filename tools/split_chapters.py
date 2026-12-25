from pathlib import Path
import re
from html import escape,unescape
from chapter_expansion import DATA

base=Path(__file__).resolve().parents[1]
learn=base/'learn'
source=(learn/'index.html').read_text(encoding='utf8')
assert '<section id="ch10">' in source, 'Run against original combined learning document'
parts=re.findall(r'<section id="ch(\d+)">(.*?)</section>',source,re.S)
assert len(parts)==10
titles=[re.search(r'<h2>(.*?)</h2>',part,re.S)[1] for _,part in parts]
header=source[:source.index('<header>')]
header=header.replace('<link href="visual.css" rel="stylesheet"/>','<link href="visual.css" rel="stylesheet"/><link href="chapters.css" rel="stylesheet"/>')
footer=source[source.index('</main>'):].replace('<script src="visual.js"></script>','<script src="visual.js"></script><script src="chapter-nav.js"></script>')
def page(title,body,active=None):
 return header.replace('<title>作業系統十章學習中心</title>',f'<title>{escape(title)} | OS Lab</title>')+f'<header class="chapter-header"><a href="../index.html">返回功能控制台</a><h1>{escape(title)}</h1>'+ ('<p>作業系統十章學習中心</p>' if active else '<p>依章節閱讀、操作圖解、手算例題與複習考點。</p>')+'</header><main>'+body+footer

def nav(active=None):
 out='<div class="chapter-navigation" aria-label="章節導覽"><a class="chapter-home" href="index.html"'+(' aria-current="page"' if active is None else '')+'>全部章節</a>'
 for i,title in enumerate(titles,1):
  out+=f'<a class="chapter-link" href="ch{i:02}.html" aria-label="第 {i} 章：{escape(title)}"'+(' aria-current="page"' if active==i else '')+f'>Ch{i:02}</a>'
 return out+'</div>'

def text_only(s):
 return ' '.join(unescape(re.sub(r'<[^>]+>',' ',s)).split())
def topic_link(article):
 m=re.search(r'<article[^>]*\bid="([^"]+)"[^>]*>(.*?)</article>',article,re.S)
 if not m:return None
 h=re.search(r'<h4>(.*?)</h4>',m[2],re.S)
 return (m[1],text_only(h[1]),text_only(m[2])) if h else None
def version_cleanup(s):
 for old,new in [('V4 深入觀念、步驟與手算','深入觀念、步驟與手算'),('V5.3｜獨立深化圖解','深化圖解與延伸觀念'),('V5 / WORKSHOP','案例工作坊')]:
  s=s.replace(old,new)
 return s
def exp(n,d):
 prefix=f'topic-{n}-study'
 out=f'<div class="chapter-course" id="study"><h3>章節精讀與考試重點</h3><p class="study-goal"><b>學習目標：</b>{escape(d["goal"])}</p><div class="study-jumps"><a href="#{prefix}-concepts">原理與觀念</a><a href="#{prefix}-compare">比較表</a><a href="#{prefix}-example">完整手算</a><a href="#{prefix}-practice">考點練習</a><a href="#original-topics">原有圖解動畫</a></div>'
 out+=f'<article id="{prefix}-concepts" class="study-panel"><h4>原理與觀念</h4>'
 for title,desc,example in d['concepts']:
  out+=f'<h5>{escape(title)}</h5><p>{escape(desc)}</p><p class="study-example"><b>實例：</b>{escape(example)}</p>'
 out+='</article>'
 out+=f'<article id="{prefix}-compare" class="study-panel"><h4>比較表</h4><div class="scroll"><table><thead><tr>'+''.join(f'<th scope="col">{escape(x)}</th>' for x in d['columns'])+'</tr></thead><tbody>'
 for row in d['rows']:out+='<tr>'+''.join(f'<td>{escape(x)}</td>' for x in row)+'</tr>'
 out+='</tbody></table></div></article>'
 out+=f'<article id="{prefix}-example" class="study-panel"><h4>完整推導｜{escape(d["example"])}</h4><ol>'+''.join(f'<li>{escape(x)}</li>' for x in d['steps'])+'</ol>'
 if d.get('code'):out+='<h5>觀念對照程式碼（教學片段）</h5><pre><code>'+escape(d['code'])+'</code></pre>'
 out+='</article>'
 out+=f'<article id="{prefix}-practice" class="study-panel"><h4>考點練習｜先回答，再展開解答</h4>'
 for i,(q,a) in enumerate(d['practice'],1):out+=f'<details class="study-question"><summary>{i}. {escape(q)}</summary><p><b>答案：</b>{escape(a)}</p></details>'
 return out+'</article></div>'

overview='<section class="chapter-directory"><h2>選擇章節</h2>'+nav()+'<label for="chapter-search">搜尋章節與名詞</label><input id="chapter-search" type="search" placeholder="例如 Semaphore、TLB、FCFS" autocomplete="off"/><p id="chapter-search-count" aria-live="polite">共 10 章</p><div class="chapter-card-grid">'
for (n,part),d,title in zip(parts,DATA,titles):
 n=int(n)
 part=version_cleanup(part)
 # Preserve all original sections and visual animation keys; introduce a new
 # full lesson before the original link index so learners see the expansion first.
 expanded=exp(n,d)
 part=part.replace('<div aria-label="第 '+str(n)+' 章主題索引"',expanded+'<h3 id="original-topics">原有圖解、動畫與進階案例</h3><div aria-label="第 '+str(n)+' 章主題索引"',1)
 assert expanded in part
 # Chapter navigation stays available on long pages via bottom navigation.
 previous=f'<a class="chapter-step" href="ch{n-1:02}.html">← Ch{n-1:02} {escape(titles[n-2])}</a>' if n>1 else '<a class="chapter-step" href="index.html">← 全部章節</a>'
 following=f'<a class="chapter-step next" href="ch{n+1:02}.html">Ch{n+1:02} {escape(titles[n])} →</a>' if n<10 else '<a class="chapter-step next" href="../quiz/index.html">完成學習 · 自我測驗 →</a>'
 content='<section class="chapter-directory chapter-controls">'+nav(n)+f'<label for="learn-search">搜尋本章內容</label><input id="learn-search" type="search" placeholder="搜尋本章關鍵詞" autocomplete="off"/><p id="learn-count" aria-live="polite"></p><div class="chapter-links"><a href="#study">精讀與手算</a><a href="#original-topics">圖解與案例</a><a href="../quiz/index.html">自我測驗</a></div></section>'+f'<section id="ch{n}">{part}</section><section class="chapter-pagination">{previous}<a class="chapter-step" href="index.html">全部章節</a>{following}</section>'
 (learn/f'ch{n:02}.html').write_text(page(f'Ch{n:02} · {title}',content,n),encoding='utf8')
 articles=[topic_link(m[0]) for m in re.finditer(r'<article\b[^>]*>.*?</article>',part,re.S)]
 articles=[a for a in articles if a]
 topiclist=''.join(f'<li data-topic-search="{escape(a[2],quote=True)}"><a href="ch{n:02}.html#{a[0]}">{escape(a[1])}</a></li>' for a in articles)
 # Full source text is searchable but only matching topics are shown.
 overview+=f'<article class="chapter-card" data-chapter="{n}" data-chapter-search="{escape(title+" "+d["goal"],quote=True)}"><a class="chapter-card-main" href="ch{n:02}.html"><span class="chapter-code">Ch{n:02}</span><h3>{escape(title)}</h3><p>{escape(d["goal"])}</p><span class="chapter-open">進入章節 →</span></a><ul class="chapter-results" hidden>{topiclist}</ul></article>'
overview+='</div><div class="study-intro"><a class="button" href="../quiz/index.html">跨章自我測驗（30 題）</a> <a class="button secondary" href="../research/index.html">深入實驗工作台</a></div></section>'
(learn/'index.html').write_text(page('作業系統十章學習中心',overview),encoding='utf8')
# Keep historical external deep links working in the multi-file site and update all
# internal inbound links to the new proper chapter destinations.
for p in base.rglob('*.html'):
 if p.name=='OS-Lab-Offline.html':continue
 s=p.read_text(encoding='utf8')
 s=re.sub(r'learn/index\.html#ch(\d+)(?=")',lambda m:'learn/ch'+m[1].zfill(2)+'.html',s)
 s=s.replace('V5 / CODE TRACE','程式碼追蹤').replace('OS Lab V5 | 深入實驗','OS Lab | 深入實驗').replace('V5 / SYSTEMS WORKBENCH','深入實驗工作台').replace('OS LAB V5 · 教學簡化模型','OS LAB · 教學簡化模型')
 p.write_text(s,encoding='utf8')
