/* GTstudy v5: view switching shares the same nodes, so prose is never duplicated. */
(()=>{'use strict';
 const all=s=>Array.from(document.querySelectorAll(s));
 all('.memory-map').forEach(map=>{
  const buttons=Array.from(map.querySelectorAll('[data-mm-view]'));
  function show(b,focus=false){map.dataset.view=b.dataset.mmView;buttons.forEach(x=>{const on=x===b;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1});map.querySelector('.mm-group-label').hidden=b.dataset.mmView!=='groups';if(focus)b.focus();}
  buttons.forEach((b,i)=>{b.addEventListener('click',()=>show(b));b.addEventListener('keydown',e=>{let n;if(e.key==='ArrowRight')n=(i+1)%buttons.length;if(e.key==='ArrowLeft')n=(i+buttons.length-1)%buttons.length;if(e.key==='Home')n=0;if(e.key==='End')n=buttons.length-1;if(n!==undefined){e.preventDefault();show(buttons[n],true)}})});
  map.querySelector('.mm-focus').addEventListener('click',e=>{const on=map.classList.toggle('mm-focused');e.currentTarget.setAttribute('aria-pressed',String(on));e.currentTarget.textContent=on?'退出聚焦':'聚焦';});
 });
 document.addEventListener('keydown',e=>{if(e.key==='Escape')all('.mm-focused .mm-focus').forEach(b=>b.click())});
 all('[data-depth]').forEach(b=>b.addEventListener('click',()=>{const depth=+b.dataset.depth;all('[data-toc-depth]').forEach(d=>d.open=+d.dataset.tocDepth<depth);all('[data-depth]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}));
 // The v4 quick-navigation IDs and handlers are kept. Only presentation changes.
 const toggle=document.getElementById('quickToggle'),items=document.getElementById('quickItems');
 if(toggle&&items){items.hidden=false;toggle.setAttribute('aria-expanded','true');toggle.setAttribute('aria-label','收起快捷导航');}
 // Source-report pages do not load app.js; provide their drawer interaction locally.
 if(!document.querySelector('script[src*="app.js"]')){
  const open=()=>{document.body.classList.toggle(innerWidth<=900?'toc-open':'toc-hidden');};document.getElementById('tocToggle')?.addEventListener('click',open);document.getElementById('tocClose')?.addEventListener('click',()=>{document.body.classList.remove('toc-open');if(innerWidth>900)document.body.classList.add('toc-hidden');});
 }
})();
