const assert=require('node:assert/strict'),fs=require('node:fs');
const r=require('../dist/reference-core.js').create(require('../dist/bible-books.json'));
for(const [text,count,chap,sec] of [['罗9:11',1,9,'11'],['约6:37,44；10:29；17:2,9,12；18:9',4,6,'37,44'],['路24:25—27、44—47',1,24,'25-27,44-47'],['创1:1—2:3',2,1,'1-999'],['犹24—25',1,1,'24-25'],['约二9',1,1,'9'],['罗马书13章',1,13,''],['罗9:11～13',1,9,'11-13']]) {
 const hit=r.find(text)[0];assert(hit,text);assert.equal(hit.label,text);assert.equal(hit.parts.length,count);assert.equal(hit.parts[0].chap,chap);assert.equal(hit.parts[0].sec,sec);
 const url=new URL(r.reader(hit.parts[0]));assert.equal(url.searchParams.get('VERSION2'),'rcuv');assert.equal(url.protocol,'https:');assert.equal(url.hostname,'bible.fhl.net');
}
assert.equal(r.find('比利时第34条，1561年；罗99:1').length,0);
const report={date:'2026-12-04',cases:9,version_parameter:'VERSION2=rcuv',pages:[]};
for(const file of fs.readdirSync('dist').filter(f=>f.endsWith('.html'))) {
 const html=fs.readFileSync('dist/'+file,'utf8').replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi,'').replace(/<[^>]*>/g,' ');
 const refs=r.find(html);report.pages.push({file,reference_groups:refs.length});assert(fs.readFileSync('dist/'+file,'utf8').includes('passages.js?v=8.0.0'));
}
fs.writeFileSync('qa/v8-reference-check.json',JSON.stringify(report,null,2));console.log(JSON.stringify(report));
