(() => {
 'use strict';
 const bookNode=document.getElementById('bibleBookData');if(!bookNode)return;
 const engine=GTReferences.create(JSON.parse(bookNode.textContent));
 const panel=document.getElementById('passageCard'),frame=document.getElementById('passageFrame'),title=document.getElementById('passageTitle'),select=document.getElementById('passagePart'),status=document.getElementById('passageState'),source=document.getElementById('passageSource');
 let trigger=null,parts=[],loadTimer,serial=0;
 function shut(focus=false) {serial++;clearTimeout(loadTimer);panel.hidden=true;frame.removeAttribute('src');frame.hidden=true;trigger?.setAttribute('aria-expanded','false');if(focus)trigger?.focus();trigger=null;}
 function load(index) {
  const token=++serial,part=parts[index];const url=engine.reader(part);source.href=url;
  status.textContent='正在打开信望爱授权阅读器…';frame.hidden=false;frame.src=url;
  clearTimeout(loadTimer);loadTimer=setTimeout(()=>{if(token===serial)status.textContent='若阅读器尚未出现，请使用“原站阅读”。联网内容不会在离线包中保存。';},10000);
 }
 frame.addEventListener('load',()=>{if(!panel.hidden){clearTimeout(loadTimer);status.textContent='阅读器来自信望爱；所选版本为《和合本2010》。可在原站查看上下文。';}});
 function open(button) {
  if(trigger===button&&!panel.hidden){shut();return;}
  shut();trigger=button;parts=engine.parts(button.textContent);if(!parts.length)return;
  button.setAttribute('aria-expanded','true');if(matchMedia('(max-width:720px)').matches)button.scrollIntoView({block:'start',behavior:'instant'});panel.hidden=false;title.textContent=button.textContent;
  select.replaceChildren(...parts.map((p,i)=>new Option(p.book+' '+p.chap+(p.sec?':'+p.sec.replace('-999','起'): '章'),i)));
  select.parentElement.hidden=parts.length<2;load(0);
 }
 document.addEventListener('click',e=>{const b=e.target.closest('.verse-ref');if(b){e.preventDefault();e.stopImmediatePropagation();if(!getSelection()?.toString())open(b);return;}if(!panel.hidden&&!panel.contains(e.target))shut();},true);
 title.addEventListener('click',()=>shut(true));
 document.getElementById('passageClose').addEventListener('click',()=>shut(true));
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden){e.preventDefault();shut(true);}});
 select.addEventListener('change',()=>load(+select.value));
 window.addEventListener('pagehide',()=>shut());
 // Per-element work is lazy; only the prose approaching the viewport is scanned.
 const pending=new WeakSet();const ignored='a,button,script,style,textarea,select,header,nav,footer,code,pre,[data-no-reference],#passageCard,.marks-drawer';
 function scan(el){
  const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest(ignored)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
  const nodes=[];let n;while((n=walker.nextNode()))nodes.push(n);
  for(const node of nodes){const hits=engine.find(node.data);if(!hits.length)continue;const f=document.createDocumentFragment();let at=0;
   for(const hit of hits){f.append(document.createTextNode(node.data.slice(at,hit.start)));const b=document.createElement('button');b.type='button';b.className='verse-ref';b.textContent=hit.label;b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','passageCard');b.title='阅读《和合本修订版2010》';f.append(b);at=hit.end;}
   f.append(document.createTextNode(node.data.slice(at)));node.replaceWith(f);
  }
 }
 function observe(container){for(const el of container.querySelectorAll('p,li,dd,td,th,h3,h4')){if(pending.has(el)||el.closest(ignored))continue;pending.add(el);observer.observe(el);}}
 const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){observer.unobserve(e.target);scan(e.target);}},{rootMargin:'600px'});
 observe(document.body);
 // New disclosure content is already observed; scan on opening to keep keyboard access immediate.
 document.addEventListener('toggle',e=>{if(e.target.open)scan(e.target);},true);
 window.addEventListener('gtstudy:references-refresh',e=>scan(e.detail||document.querySelector('main')));
 // References are reader controls, so they do not reveal masked text by bubbling a click.
})();
