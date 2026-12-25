'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('OS-Lab-Offline.html','utf8');
const script=html.match(/<script>(const pages=[\s\S]*?)<\/script>/)[1];
const frames=[];const outerEvents={};const historyEntries=[];const topButtons=[{dataset:{path:'index.html'}},{dataset:{path:'learn/index.html'}}];const stack={append(el){frames.push(el)}};
function node(){const x={hidden:false,messages:[],setAttribute(){},focus(){},contentWindow:{postMessage(msg){x.messages.push(msg)}}};return x}
const context={document:{getElementById:()=>stack,createElement:node,querySelectorAll:()=>topButtons},window:{addEventListener:(k,f)=>outerEvents[k]=f},history:{state:null,replaceState(v){this.state=v;historyEntries.splice(0,1,v)},pushState(v){this.state=v;historyEntries.push(v)}},location:{hash:''},localStorage:{getItem:()=>null},Map,encodeURIComponent,decodeURIComponent};
vm.createContext(context);vm.runInContext(script,context);
const pages=vm.runInContext('pages',context);
assert.equal(Object.keys(pages).length,20);
function current(){return vm.runInContext('currentPath',context)}
function active(){return vm.runInContext('frame',context)}
function load(){if(active().onload){active().onload()}}
function childBridge(path){
  const js=[...pages[path].matchAll(/<script>([\s\S]*?)<\/script>/g)].at(-1)[1];
  const childEvents={};const docEvents={};const targets={};
  const c={document:{addEventListener:(k,f)=>docEvents[k]=f,getElementById:id=>targets[id],documentElement:{classList:{toggle(){}}}},parent:{postMessage(msg){outerEvents.message({source:active().contentWindow,data:msg})}},window:{addEventListener:(k,f)=>childEvents[k]=f,dispatchEvent(){}},Event:function(){}};
  vm.createContext(c);vm.runInContext(js,c);
  return {click(route,href){let prevented=false;const link={dataset:{route},getAttribute:()=>href};docEvents.click({preventDefault(){prevented=true},target:{closest:s=>s==='[data-route]'&&route?link:s==='a'?link:null}});assert(prevented)},childEvents,targets,parent:c.parent};
}
function chapterRoute(n){return 'learn/ch'+String(n).padStart(2,'0')+'.html'}
vm.runInContext("openPage('index.html')",context);load();
topButtons[1].onclick();assert.equal(current(),'learn/index.html');load();
for(let i=1;i<=10;i++){
 const path=chapterRoute(i);assert(pages['learn/index.html'].includes('data-route="'+path+'"'));
 const from=childBridge('learn/index.html');from.click(path);assert.equal(current(),path);load();
 assert(pages[path].includes('id="ch'+i+'"'));
 for(let j=1;j<=10;j++)assert(pages[path].includes('data-route="'+chapterRoute(j)+'"'));
 assert.equal(frames.filter(f=>!f.hidden).length,1);
 childBridge(path).click('learn/index.html');assert.equal(current(),'learn/index.html');
}
console.log('PASS: overview → each of 10 distinct chapter frames → directory, all interchapter routes present');
childBridge('learn/index.html').click('learn/ch06.html');let ch6=active();load();let local=childBridge('learn/ch06.html');let scrolled=false;
local.targets['topic-6-1']={closest(){return null},scrollIntoView(){scrolled=true}};
local.click(undefined,'#topic-6-1');assert.equal(current(),'learn/ch06.html');assert(ch6.messages.some(m=>m.osHash==='topic-6-1'));
local.childEvents.message({source:local.parent,data:{osHash:'topic-6-1'}});assert(scrolled);
childBridge('learn/ch06.html').click('learn/ch07.html');assert.equal(current(),'learn/ch07.html');
outerEvents.popstate({state:{osRoute:'learn/ch06.html#topic-6-1'}});assert.equal(current(),'learn/ch06.html');assert.equal(active(),ch6);
assert(ch6.messages.some(m=>m.osPageHidden));
outerEvents.popstate({state:{osRoute:'learn/ch07.html'}});assert.equal(current(),'learn/ch07.html');
console.log('PASS: internal topic click sends explicit route, target scroll request, back/forward and cached frame');
vm.runInContext("openPage('learn/index.html#ch10')",context);assert.equal(current(),'learn/ch10.html');
vm.runInContext("openPage('learn/index.html#topic-5-2')",context);assert.equal(current(),'learn/ch05.html');assert(active().messages.some(m=>m.osHash==='topic-5-2'));
console.log('PASS: legacy chapter and topic routes resolve to separate chapter frames');
const from5=childBridge('learn/ch05.html');
const rejectedBefore=current();outerEvents.message({source:{},data:{osRoute:'learn/ch02.html'}});assert.equal(current(),rejectedBefore);
from5.click('task1/index.html');assert.equal(current(),'task1/index.html');
assert(pages['task1/index.html'].includes('data-route="learn/ch05.html"'));
childBridge('task1/index.html').click('learn/ch05.html');assert.equal(current(),'learn/ch05.html');
console.log('PASS: simulator ↔ chapter routing and inactive-frame message rejection');
let scripts=0;
for(const [path,inner] of Object.entries(pages)){for(const match of inner.matchAll(/<script>([\s\S]*?)<\/script>/g)){new vm.Script(match[1],{filename:path});scripts++}}
console.log('PASS: '+scripts+' embedded scripts compile');
