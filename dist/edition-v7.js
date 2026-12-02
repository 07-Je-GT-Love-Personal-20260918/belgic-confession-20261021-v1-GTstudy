(()=>{'use strict';
 const $=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
 const storage='gtstudy-reading-v7';let prefs={palette:'ocean',last:1};try{prefs={...prefs,...JSON.parse(localStorage.getItem(storage)||'{}')}}catch{}
 const save=()=>{try{localStorage.setItem(storage,JSON.stringify(prefs))}catch{}};
 const palettes=['ocean','jade','plum','amber'];
 function apply(){document.documentElement.dataset.palette=palettes.includes(prefs.palette)?prefs.palette:'ocean';all('[data-v7-palette]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.v7Palette===prefs.palette)));}
 apply();all('[data-v7-palette]').forEach(b=>b.addEventListener('click',()=>{prefs.palette=b.dataset.v7Palette;apply();save()}));
 const panel=$('#v7SettingsPanel'),trigger=$('#v7Settings');
 function settings(open){if(!panel)return;panel.hidden=!open;trigger?.setAttribute('aria-expanded',String(open));}
 trigger?.addEventListener('click',()=>settings(panel.hidden));$('#v7SettingsClose')?.addEventListener('click',()=>settings(false));
 document.addEventListener('click',e=>{if(!panel?.hidden&&!panel.contains(e.target)&&!trigger?.contains(e.target))settings(false)});
 function focus(on){document.body.classList.toggle('v7-focus',on);const b=$('#v7Focus');if(b){b.setAttribute('aria-pressed',String(on));b.textContent=on?'退出专注阅读':'进入专注阅读';}document.body.classList.remove('toc-open');}
 $('#v7Focus')?.addEventListener('click',()=>{focus(!document.body.classList.contains('v7-focus'));settings(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'){focus(false);settings(false)}});
 const local=$('.v6-local-toc'),search=$('#v7TocSearch');
 all('[data-v7-depth]').forEach(b=>b.addEventListener('click',()=>{if(search)search.value='';local?.querySelectorAll('[hidden]').forEach(e=>e.hidden=false);const level=Number(b.dataset.v7Depth);local?.querySelectorAll('details').forEach(d=>{let depth=0,p=d.parentElement;while(p&&p!==local){if(p.tagName==='DETAILS')depth++;p=p.parentElement;}d.open=level===3||depth<level-1});all('[data-v7-depth]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}));
 search?.addEventListener('input',()=>{const q=search.value.trim().toLocaleLowerCase();const ds=Array.from(local.querySelectorAll('details'));local.querySelectorAll('a').forEach(a=>{a.hidden=!!q&&!a.textContent.toLocaleLowerCase().includes(q)});ds.reverse().forEach(d=>{const own=d.querySelector(':scope > summary')?.textContent.toLocaleLowerCase()||'';const hit=!q||own.includes(q)||Array.from(d.querySelectorAll('a')).some(a=>!a.hidden);d.hidden=!hit;if(q&&hit){d.open=true;if(own.includes(q))d.querySelectorAll('[hidden]').forEach(x=>x.hidden=false);const a=d.querySelector(':scope > summary a');if(a)a.hidden=false;}});});
 all('[data-open-article]').forEach(a=>a.addEventListener('click',()=>{const d=$('#article-'+a.dataset.openArticle+' .v6-depth');if(d)d.open=true;}));
 // Keep internal jumps from leaving the matching article hidden by search filters.
 all('a[href^="#article-"]').forEach(a=>a.addEventListener('click',()=>{if($('#articleSearch'))$('#articleSearch').value='';if($('#groupFilter'))$('#groupFilter').value='';if($('#articleSearch'))$('#articleSearch').dispatchEvent(new Event('input',{bubbles:true}));}));
 const resume=$('#v7Resume');if(resume&&Number.isInteger(prefs.last)&&prefs.last>=1&&prefs.last<=37){resume.hidden=false;resume.href='study.html#article-'+prefs.last;resume.textContent='继续上次阅读 · 第'+prefs.last+'条 →';}
 const cards=all('.article-card');if(cards.length){let pending;const observer=new IntersectionObserver(entries=>{const seen=entries.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top)[0];if(seen){prefs.last=Number(seen.target.dataset.n);clearTimeout(pending);pending=setTimeout(save,500)}},{rootMargin:'-15% 0px -65% 0px',threshold:0});cards.forEach(c=>observer.observe(c));window.addEventListener('pagehide',()=>{clearTimeout(pending);save()});}
})();
