(()=>{'use strict';
 const page=location.pathname.split('/').pop()||'index.html';
 document.querySelectorAll('.v6-nav-link').forEach(a=>{if(a.getAttribute('href')===page)a.setAttribute('aria-current','page')});
 // Old saved chapter URLs continue to resolve after splitting the study desk.
 if(page==='index.html'&&/^#article(?:s|-\d+)$/.test(location.hash))location.replace('study.html'+location.hash);
 // A focused map must close before following its section link.
 document.querySelectorAll('.memory-map').forEach(m=>m.addEventListener('click',e=>{if(e.target.closest('a')&&m.classList.contains('mm-focused'))m.querySelector('.mm-focus')?.click()}));
})();
