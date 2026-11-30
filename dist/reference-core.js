/* Shared reference parser; keeps every visible character from the source. */
(function (scope) {
  'use strict';
  function create(books) {
    const aliases = books.flatMap(b => b.aliases).sort((a,b) => b.length-a.length);
    const esc = v => v.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
    const bookPattern = aliases.map(esc).join('|');
    const unit = '\\d{1,3}(?:章)?(?:[:：]\\d{1,3}(?:[-–—～〜~－]\\d{1,3}(?::\\d{1,3})?)?(?:[,，、]\\d{1,3}(?:[-–—～〜~－]\\d{1,3})?)*)?(?:[-–—～〜~－]\\d{1,3}(?:章)?)?(?:节)?';
    const pattern = new RegExp('('+bookPattern+')\\s*('+unit+'(?:[;；]\\s*(?=\\d{1,3}[:：])'+unit+')*)','g');
    function parts(label) {
      const name = aliases.find(a => label.startsWith(a)); if (!name) return [];
      const book = books.find(b => b.aliases.includes(name));
      const segments = label.slice(name.length).replace(/章|节/g,'').replace(/[–—～〜~－]/g,'-').replace(/[，、]/g,',').replace(/：/g,':').trim().split(/[;；]/);
      const result = [];
      for (const s of segments) {
        const m = s.trim().match(/^(\d+)(?::(\d+(?:-\d+(?::\d+)?)?(?:,\d+(?:-\d+)?)*))?(?:-(\d+))?$/);
        if (!m) continue;
        let first=+m[1]; let last=m[3]?+m[3]:first; let sec=m[2]||'';
        if(book.chapters===1 && !m[2] && !label.includes('章')) {sec=String(first)+(m[3]?'-'+last:'');first=1;last=1;}
        const cross=sec.match(/^(\d+)-(\d+):(\d+)$/);
        if(cross) { last=+cross[2]; sec=cross[1]+'-999'; }
        if(first<1 || first>book.chapters || last<first || last>book.chapters) continue;
        for(let chap=first;chap<=last;chap++) result.push({book:book.name,fhl:book.fhl,usfm:book.usfm,chap,sec:cross?(chap===first?sec:chap===last?'1-'+cross[3]:''):sec});
      }
      return result;
    }
    function find(text) {
      pattern.lastIndex=0; const found=[]; let m;
      while((m=pattern.exec(text))) { const p=parts(m[0]); if(p.length) found.push({label:m[0],start:m.index,end:m.index+m[0].length,parts:p}); }
      return found;
    }
    function reader(part) {
      const u=new URL('https://bible.fhl.net/new/read.php');
      u.search=new URLSearchParams({chineses:part.fhl,chap:part.chap,sec:part.sec||'',VERSION2:'rcuv',TABFLAG:'1'});return u.href;
    }
    return {find,parts,reader};
  }
  if (typeof module !== 'undefined' && module.exports) module.exports={create}; else scope.GTReferences={create};
})(typeof window==='undefined'?globalThis:window);
