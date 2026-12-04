(()=>{'use strict';
 const $=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
 const page=location.pathname.split('/').pop()||'index.html';
 const moved={overview:'foundations.html',covenant:'foundations.html',compare:'confessions.html',creeds:'confessions.html',memory:'practice.html',sources:'sources.html'};
 if(page==='index.html'&&moved[location.hash.slice(1)]){location.replace(moved[location.hash.slice(1)]+location.hash);return;}
 document.body.classList.add('toc-hidden');document.body.classList.remove('toc-open');$('#tocToggle')?.setAttribute('aria-expanded','false');
 function directory(on){if(on){document.body.classList.remove('v7-focus');const panel=$('#v7SettingsPanel');if(panel)panel.hidden=true;const focusButton=$('#v7Focus');if(focusButton){focusButton.setAttribute('aria-pressed','false');focusButton.textContent='进入专注阅读';}}document.body.classList.toggle('toc-open',on);document.body.classList.add('toc-hidden');$('#tocToggle')?.setAttribute('aria-expanded',String(on));}
 // Own directory behavior at every width: an overlay, with no reserved page margin.
 document.addEventListener('click',e=>{if(e.target.closest('#tocToggle')){e.preventDefault();e.stopImmediatePropagation();directory(!document.body.classList.contains('toc-open'));}else if(e.target.closest('#tocClose')||e.target.id==='tocBackdrop'){e.preventDefault();e.stopImmediatePropagation();directory(false);}},true);
 all('#toc a').forEach(a=>a.addEventListener('click',()=>directory(false)));
 document.addEventListener('keydown',e=>{if(e.key==='Escape')directory(false)});
 all('.v6-nav-link').forEach(a=>{if(a.getAttribute('href')===page)a.setAttribute('aria-current','page')});
 function revealHash(){const id=decodeURIComponent(location.hash.slice(1));if(!id)return;const target=document.getElementById(id);if(!target)return;let p=target;while(p){if(p.tagName==='DETAILS')p.open=true;p=p.parentElement;}}
 revealHash();window.addEventListener('hashchange',revealHash);
 all('a[href^="#article-"]').forEach(a=>a.addEventListener('click',()=>{const target=document.querySelector(a.getAttribute('href'));const wrap=target?.closest('.v8-article');if(wrap){wrap.hidden=false;wrap.open=true;}}));
 const wrappers=all('.v8-article');
 if(wrappers.length){
  if(!location.hash)wrappers[0].open=true;
  const sync=()=>wrappers.forEach(w=>{w.hidden=!!w.querySelector('.article-card')?.hidden});
  ['input','change','click'].forEach(type=>document.addEventListener(type,e=>{if(e.target.closest('#articleSearch,#groupFilter,#resetSearch'))queueMicrotask(sync)}));
  $('#v8ExpandArticles')?.addEventListener('click',e=>{const visible=wrappers.filter(w=>!w.hidden),open=visible.some(w=>!w.open);visible.forEach(w=>w.open=open);e.currentTarget.textContent=open?'收起条目':'展开条目';});
  $('#showOriginals')?.addEventListener('click',()=>{wrappers.forEach(w=>{if(!w.hidden&&w.querySelector('.original')?.open)w.open=true})});
  all('[data-open-article]').forEach(a=>a.addEventListener('click',()=>{const w=$('#article-'+a.dataset.openArticle)?.closest('.v8-article');if(w){w.hidden=false;w.open=true;}}));
 }
 // Font and note preferences retain their original storage keys and data model.
})();
