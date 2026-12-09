const assert=require('node:assert/strict'),E=require('../extra/core.js');let n=0;function test(name,f){f();console.log('PASS '+name);n++}
test('buffer empty blocks',()=>{let b=E.buffer(3);assert.match(E.bufferStep(b,'consume'),/阻塞/);assert.equal(b.items.length,0)});
test('buffer full and FIFO',()=>{let b=E.buffer(2);E.bufferStep(b,'produce');E.bufferStep(b,'produce');assert.match(E.bufferStep(b,'produce'),/阻塞/);assert.match(E.bufferStep(b,'consume'),/物品 1/);assert.deepEqual(b.items,[2])});
test('safe Banker',()=>{let r=E.banker([3,3,2],[[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]],[[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]);assert.equal(r.safe,true);assert.deepEqual(r.sequence,[1,3,0,2,4]);assert.deepEqual(r.steps.at(-1).after,[10,5,7])});
test('unsafe Banker',()=>assert.equal(E.banker([0,0],[[1,0],[0,1]],[[1,1],[1,1]]).safe,false));
test('invalid allocation',()=>assert.throws(()=>E.banker([1],[[2]],[[1]])));
test('address translation',()=>assert.deepEqual(E.translate(2500,1024,[3,1,5,null]),{page:2,offset:452,status:'hit',frame:5,physical:5572}));
test('absent page',()=>assert.equal(E.translate(3072,1024,[3,1,5,null]).status,'fault'));
test('invalid address',()=>assert.equal(E.translate(4096,1024,[3,1,5,null]).status,'invalid'));
test('invalid page size',()=>assert.throws(()=>E.translate(0,100,[1])));
console.log(`${n}/${n} passed`);
