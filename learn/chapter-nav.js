(()=>{'use strict';
const search=document.getElementById('chapter-search');
const cards=[...document.querySelectorAll('.chapter-card')];
function filter(){
 if(!search)return;
 const query=search.value.trim().toLowerCase();
 let count=0,topics=0;
 cards.forEach(card=>{
   const n=card.dataset.chapter;
   const matchChapter=!query||card.dataset.chapterSearch.toLowerCase().includes(query)||query==='ch'+n||query==='ch'+n.padStart(2,'0');
   const list=card.querySelector('.chapter-results');
   let matches=0;
   list.querySelectorAll('li').forEach(item=>{
     const match=matchChapter||item.dataset.topicSearch.toLowerCase().includes(query)||item.textContent.toLowerCase().includes(query);
     item.hidden=!match; if(match)matches++;
   });
   card.hidden=!(matchChapter||matches);
   list.hidden=!query||!matches;
   if(!card.hidden){count++;topics+=matches;}
 });
 document.getElementById('chapter-search-count').textContent=query?(count?'找到 '+count+' 章、'+topics+' 個相關主題':'沒有符合的章節，請換個關鍵詞。'):'共 10 章';
}
if(search){
 search.addEventListener('input',filter);
 // form-memory may restore a search value after this script has loaded.
 window.addEventListener('DOMContentLoaded',filter);
 if(window.parent===window){
   const hash=location.hash.slice(1);
   const old=hash.match(/^ch(\d+)$|^topic-(\d+)-/);
   const n=old&&Number(old[1]||old[2]);
   if(n>=1&&n<=10)location.replace('ch'+String(n).padStart(2,'0')+'.html'+(old[2]?'#'+hash:''));
 }
}
const localSearch=document.getElementById('learn-search');
if(localSearch)window.addEventListener('DOMContentLoaded',()=>{
 if(localSearch.value)localSearch.dispatchEvent(new Event('input'));
 // A direct link to a topic should never be hidden by a saved filter.
 if(window.parent===window&&location.hash){
   const target=document.getElementById(location.hash.slice(1));
   if(target?.closest('[hidden]')){localSearch.value='';localSearch.dispatchEvent(new Event('input'));}
   if(target)target.scrollIntoView({block:'start',behavior:'instant'});
 }
});
})();
