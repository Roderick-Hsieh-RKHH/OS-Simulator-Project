from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re

base=Path('.').resolve()
paths=[base/'index.html']+[base/d/'index.html' for d in ['task1','task2','task3','learn','extra','advanced','research','quiz','code']]+[base/'learn'/f'ch{i:02}.html' for i in range(1,11)]
class Parse(HTMLParser):
 def __init__(self,src):
  super().__init__(convert_charrefs=True);self.ids=[];self.links=[];self.visible_text=[];self.lessons=[];self.practice=0;self.hidden_context=0;self._stack=[];self.feed(src)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag in ('script','style'):self.hidden_context+=1
  if 'id' in d:self.ids.append(d['id'])
  if 'href' in d:self.links.append(d['href'])
  if 'src' in d:self.links.append(d['src'])
  if 'visual-lesson' in d.get('class','').split():self.lessons.append(d.get('data-key'))
  if 'study-question' in d.get('class','').split():self.practice+=1
 def handle_endtag(self,tag):
  if tag in ('script','style'):self.hidden_context=max(0,self.hidden_context-1)
 def handle_data(self,s):
  if not self.hidden_context:self.visible_text.append(s)
parsed={p:Parse(p.read_text()) for p in paths}
for p,doc in parsed.items():
 duplicate=[key for key,n in Counter(doc.ids).items() if n>1]
 assert not duplicate,(p,duplicate)
 assert 'os-boot' in doc.ids,(p,'missing boot cover')
 assert any(urlsplit(link).path.endswith('/boot-cover.css') or urlsplit(link).path=='boot-cover.css' for link in doc.links),(p,'missing boot cover stylesheet')
 assert any(urlsplit(link).path.endswith('/boot-cover.js') or urlsplit(link).path=='boot-cover.js' for link in doc.links),(p,'missing boot cover script')
 for link in doc.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(p.parent/u.path).resolve() if u.path else p
  assert target.exists(),(p,link)
  if u.fragment and target in parsed:assert u.fragment in parsed[target].ids,(p,link)
 assert not re.search(r'\bV[45](?:\.\d+)?\s*(?:[/｜|·]|深入|工作坊|另有)', ' '.join(doc.visible_text)),p
print('PASS: 20 pages, cover stylesheet and script, local links, intra-page IDs, assets, no visible old version headings')
total=0;practice=0
for i in range(1,11):
 p=base/'learn'/f'ch{i:02}.html';doc=parsed[p]
 assert [j for j in doc.ids if re.fullmatch(r'ch\d+',j)]==[f'ch{i}']
 assert len([j for j in doc.ids if j.startswith(f'topic-{i}-study-')])==4
 assert doc.practice>=3
 total+=len(doc.lessons);practice+=doc.practice
 print(f'PASS Ch{i:02}: {len(doc.lessons)} original animation entries, 4 added study units, {doc.practice} practice questions')
assert total==140,total
assert practice==31,practice
print(f'PASS: {total} animation entries preserved, {practice} new practice questions, 40 study units')
