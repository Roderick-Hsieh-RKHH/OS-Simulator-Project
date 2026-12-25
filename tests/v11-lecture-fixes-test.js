'use strict';
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const root = process.cwd();
const read = p => fs.readFileSync(p, 'utf8');
const homepage = read('index.html'), coverCss = read('boot-cover.css');
assert(homepage.includes('<link rel="stylesheet" href="boot-cover.css">'));
assert(homepage.indexOf('href="boot-cover.css"') < homepage.indexOf('<body'));
assert(coverCss.includes('#os-boot[hidden]{display:none!important}'));
assert(coverCss.includes('body.os-boot-open>:not(#os-boot)'));
console.log('PASS: multipage homepage loads cover styling before body and includes show/hide rules');
const c = {}; vm.createContext(c); vm.runInContext(read('quiz/data.js'), c);
const byId = id => c.OSQuestions.find(q => q.id === id);
const q7 = byId('07-2'), q8 = byId('08-2');
assert(q7.question.includes('讀者優先') && q7.question.includes('第一位 Reader'));
assert.equal(q7.choices[q7.correct], '最後一個 Reader 離開');
assert(q8.question.includes('Available=1') && q8.question.includes('P0 Allocation=1、Max=3') && q8.question.includes('P1 Allocation=1、Max=2'));
const banker = require(root + '/extra/core.js').banker([1], [[1], [1]], [[3], [2]]);
assert.deepEqual(banker.sequence, [1, 0]);
assert.equal(q8.choices[q8.correct], 'P1');
console.log('PASS: quiz questions state their conditions; Banker case independently gives P1 first');

const ch4 = read('learn/ch04.html'), ch5 = read('learn/ch05.html'), ch7 = read('learn/ch07.html'), ch8 = read('learn/ch08.html'), ch9 = read('learn/ch09.html');
assert(ch7.includes(q7.question)); assert(ch8.includes(q8.question));
assert(ch4.includes('04.2 · 講義 PDF 23–31 多核心主題的延伸補充'));
assert(ch4.includes('此為講義 Ch04 PDF 23–31 多核心主題的延伸補充'));
assert(ch5.includes('05.1 · 閱讀 PDF 3–53'));
assert(ch5.includes('05.2 · 閱讀 PDF 16–53'));
assert(!ch5.includes('05.2 · 閱讀 PDF 3–53'));
assert(ch5.includes('id="topic-5-supplement-smt"') && ch5.includes('8 個邏輯處理器') && ch5.includes('不保證倍增'));
assert(ch9.includes('id="topic-9-supplement-asid"') && ch9.includes('ASID 被重用') && ch9.includes('必要的 TLB 失效與同步'));
console.log('PASS: chapter text clarifies references and numbering, and explains SMT and ASID limitations');

const index = read('learn/index.html');
for (const [chapter, id, keyword] of [[5, 'topic-5-supplement-smt', 'SMT'], [9, 'topic-9-supplement-asid', 'ASID']]) {
  const card = index.match(new RegExp('<article class="chapter-card" data-chapter="' + chapter + '"[\\s\\S]*?</article>'));
  assert(card, chapter);
  const item = card[0].match(new RegExp('<li data-topic-search="([^"]*' + keyword + '[^"]*)"><a href="ch' + String(chapter).padStart(2,'0') + '\\.html#' + id + '">([^<]+)</a></li>'));
  assert(item, keyword);
  const row = {dataset: {topicSearch: item[1]}, textContent: item[2], hidden:false};
  const list = {hidden:true, querySelectorAll(){return [row]}};
  const fakeCard = {dataset:{chapter:String(chapter),chapterSearch:'chapter'}, hidden:false, querySelector(){return list}};
  const search = {value: keyword, addEventListener(name, fn){this[name] = fn}};
  const count = {textContent:''};
  const context = {document:{getElementById(id){return id==='chapter-search'?search:id==='chapter-search-count'?count:null},querySelectorAll(){return [fakeCard]}},window:{parent:{},addEventListener(){}}};
  vm.createContext(context); vm.runInContext(read('learn/chapter-nav.js'), context); search.input();
  assert(!fakeCard.hidden && !row.hidden && !list.hidden && count.textContent.includes('1 個相關主題'));
}
console.log('PASS: directory search finds SMT and ASID and links to their chapter anchors');

for (const [chapter, keyword, source] of [[5, 'SMT', ch5], [9, 'ASID', ch9]]) {
  const id = 'topic-' + chapter + '-supplement-' + keyword.toLowerCase();
  const match = source.match(new RegExp('<article id="' + id + '"[\\s\\S]*?</article>'));
  assert(match);
  const article = {textContent:match[0].replace(/<[^>]+>/g,' '), hidden:false, querySelector(){return null}};
  const other = {textContent:'other topic',hidden:false,querySelector(){return null}};
  const section = {id:'ch'+chapter,hidden:false,querySelector(){return null},querySelectorAll(selector){return selector.startsWith('article') ? [article,other] : []}};
  const search = {value:keyword,addEventListener(name,fn){this[name]=fn}};
  const count = {textContent:''};
  const context = {OSVisualData:{},window:{addEventListener(){}},document:{getElementById(id){return id==='learn-search'?search:id==='learn-count'?count:null},querySelectorAll(selector){return selector==='.visual-lesson'?[]:[section]}}};
  vm.createContext(context); vm.runInContext(read('learn/visual.js'),context); search.input();
  assert(!article.hidden && other.hidden && !section.hidden && count.textContent.includes('主題卡：1'));
}
console.log('PASS: chapter search finds each new topic and filters unrelated content');

const outer = read('OS-Lab-Offline.html');
const code = outer.match(/<script>(const pages=[\s\S]*?)<\/script>/)[1];
const pages = JSON.parse(code.slice('const pages='.length,code.indexOf(';const stack=')));
assert.equal(Object.keys(pages).length, 20);
for (const [name, needle] of [['learn/ch04.html','多核心主題的延伸補充'], ['learn/ch05.html','topic-5-supplement-smt'], ['learn/ch09.html','topic-9-supplement-asid'], ['learn/ch07.html',q7.question], ['learn/ch08.html',q8.question], ['quiz/index.html',q7.question], ['quiz/index.html',q8.question], ['learn/index.html','topic-9-supplement-asid']]) assert(pages[name].includes(needle), name + ': ' + needle);
console.log('PASS: rebuilt offline bundle includes the same updated questions and lesson routes');
