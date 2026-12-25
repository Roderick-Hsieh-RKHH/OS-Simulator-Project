'use strict';
const vm=require('vm'),fs=require('fs'),assert=require('assert');
const search={value:'',addEventListener(k,f){this[k]=f}},count={textContent:''};
function card(n,goal,topics){
 const rows=topics.map(name=>({dataset:{topicSearch:name},textContent:name,hidden:false}));
 const list={hidden:true,querySelectorAll(){return rows}};
 return {dataset:{chapter:String(n),chapterSearch:goal},hidden:false,querySelector(){return list},rows,list}
}
const cards=[card(1,'作業系統導論',['interrupt','DMA']),card(6,'同步工具',['Mutex','Semaphore']),card(9,'主記憶體',['TLB','Paging'])];
const win={parent:{},addEventListener(){}};
const ctx={document:{getElementById(id){return id==='chapter-search'?search:id==='chapter-search-count'?count:null},querySelectorAll(){return cards}},window:win};
vm.createContext(ctx);vm.runInContext(fs.readFileSync('learn/chapter-nav.js','utf8'),ctx);
for(const [q,expected] of [['semaphore',[6]],['Ch09',[9]],['不存在',[]],['',[1,6,9]]]){
 search.value=q;search.input();assert.deepEqual(cards.filter(x=>!x.hidden).map(x=>+x.dataset.chapter),expected);
}
search.value='TLB';search.input();assert.equal(cards[2].list.hidden,false);assert.equal(cards[2].rows[1].hidden,true);assert.equal(cards[2].rows[0].hidden,false);
assert(count.textContent.includes('1 個相關主題'));
console.log('PASS: chapter directory keyword search, chapter number search, no matches, clear, matching topic results');
