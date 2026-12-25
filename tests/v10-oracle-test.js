'use strict';
const assert=require('assert'),OS=require('../core.js');let seed=17812026;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function cpuOracle(input,algo,q){let p=input.map((v,i)=>({...v,i,left:v.b,ct:null})),ready=[],current=null,slice=0,t=0;while(p.some(x=>x.left>0)){
 for(const x of p)if(x.a===t)ready.push(x);
 if(algo==='RR'&&current&&slice===q){ready.push(current);current=null;slice=0}
 if(algo==='SRTF'&&current){ready.push(current);current=null}
 if(!current&&ready.length){if(algo==='SJF'||algo==='SRTF')ready.sort((a,b)=>(algo==='SJF'?a.b-b.b:a.left-b.left)||a.a-b.a||a.i-b.i);current=ready.shift();slice=0}
 if(current){current.left--;slice++;if(!current.left){current.ct=t+1;current=null;slice=0}}t++;if(t>1000)throw Error('oracle loop')}
 return p.map(x=>x.ct)}
function pageOracle(seq,n,algo){let f=Array(n).fill(null),recency=[],queue=[],bits=Array(n).fill(0),ptr=0,fault=0;for(let t=0;t<seq.length;t++){let x=seq[t],i=f.indexOf(x);if(i<0){fault++;i=f.indexOf(null);if(i<0){if(algo==='FIFO'){let old=queue.shift();i=f.indexOf(old)}else if(algo==='LRU'){let old=recency[0];i=f.indexOf(old)}else if(algo==='OPT'){let best=-1;for(let j=0;j<n;j++){let k=seq.slice(t+1).indexOf(f[j]);let dist=k<0?Infinity:k;if(dist>best){best=dist;i=j}}}else{while(bits[ptr]){bits[ptr]=0;ptr=(ptr+1)%n}i=ptr;ptr=(ptr+1)%n}let old=f[i];recency=recency.filter(v=>v!==old)}else if(algo==='Clock')ptr=(i+1)%n;f[i]=x;if(algo==='FIFO')queue.push(x)}recency=recency.filter(v=>v!==x);recency.push(x);bits[i]=1}return fault}
for(let k=0;k<600;k++){let jobs=Array.from({length:1+rand(7)},()=>({a:rand(12),b:1+rand(8)})),q=1+rand(5);for(const alg of ['FCFS','SJF','RR','SRTF'])assert.deepStrictEqual(OS.schedule(jobs,alg,q).rows.map(r=>r.c),cpuOracle(jobs,alg,q),JSON.stringify({jobs,q,alg}))}
console.log('PASS 2400 CPU schedules vs independent time-step oracle');for(let k=0;k<600;k++){let seq=Array.from({length:1+rand(35)},()=>rand(8)),n=1+rand(6);for(const alg of ['FIFO','LRU','Clock','OPT'])assert.equal(OS.pages(seq,n,alg).fault,pageOracle(seq,n,alg),JSON.stringify({seq,n,alg}))}console.log('PASS 2400 replacement sequences vs independent oracle');
