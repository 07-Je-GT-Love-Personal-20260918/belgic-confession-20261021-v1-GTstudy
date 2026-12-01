"""V6 editorial architecture: overview, focused study, context, texts, practice."""
from bs4 import BeautifulSoup
import json, re, copy
from study_v5 import icon, PATHS

def named_icon(name):
 return f'<svg class="v5-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{PATHS[name]}"/></svg>'
VERSION='6.0.0'
DATE='2026-12-01'

def apply(root):
 out=root/'dist'
 raw=[x['html'] for d in json.loads((out/'originals.json').read_text(encoding='utf8'))['documents'] for x in d['sections']]
 h=(out/'index.html').read_text(encoding='utf8')
 saved={}
 for i,r in enumerate(raw):
  if r in h:saved[f'GT6_RAW_{i}_END']=r;h=h.replace(r,f'GT6_RAW_{i}_END')
 home=BeautifulSoup(h,'html.parser')
 study=copy.deepcopy(home)
 # One task per page: the long 37-article exposition gets its own study desk.
 sm=study.select_one('main'); articles=sm.select_one('#articles').extract()
 footer=sm.select_one('footer').extract() if sm.select_one('footer') else None
 end=sm.select_one('#v5-endnotes').extract() if sm.select_one('#v5-endnotes') else None
 sm.clear()
 sm.append(BeautifulSoup('<section class="v6-intro" id="top"><p class="eyebrow">STUDY / 37 ARTICLES</p><h1>读懂一条，<br>再连接整全的福音。</h1><p class="v6-lead">先读核心，再展开论证；用经文查验，以生活回应。</p><a class="text-link" href="index.html">← 返回学习总览</a></section>','html.parser'))
 sm.append(articles)
 if footer:sm.append(footer)
 if end:sm.append(end)
 for card in sm.select('.article-card'):
  grid=card.select_one('.article-grid')
  if grid:
   detail=study.new_tag('details',attrs={'class':'v6-depth'});summary=study.new_tag('summary');summary.string='展开深读 · 经文、圣约、背景与应用';detail.append(summary);grid.replace_with(detail);detail.append(grid)
 for e in study.select('#flashData'):e.decompose()
 study.title.string='37条逐条深读 · 比利时信条 · GTstudy'
 # Home is a reading path, not a second copy of every specialist page.
 main=home.select_one('main')
 for selector in ['.hero','.notice','.reader-note','#articles','#history','#creeds']:
  for e in main.select(selector):e.decompose()
 intro='''<section class="v6-intro" id="top"><p class="eyebrow">THE BELGIC CONFESSION / GTSTUDY</p><h1>一条福音主线，<br>读懂三十七条认信。</h1><p class="v6-lead">神以话语显明自己，在基督里拯救罪人，借圣灵招聚教会，直到万有更新。</p><div class="v6-actions"><a class="button primary" href="#overview">从圣经全景开始</a><a class="button" href="study.html#article-1">直接深读第1条</a></div><div class="v6-thesis"><span>规范 <b>圣经</b></span><span>中心 <b>基督</b></span><span>回应 <b>信靠与感恩</b></span></div></section>'''
 main.insert(0,BeautifulSoup(intro,'html.parser'))
 path=[('book','01','先抓主线','创造、堕落、应许、成全与新创造。看见每项教义在整本圣经中的位置。','#overview'),('pin','02','进入历史','沿时间、城市与语言，理解受压教会为何公开认信。','atlas.html'),('scroll','03','逐条深读','37条按六个主题展开；核心、论证、经文与应用各有位置。','study.html'),('cross','04','认信互证','分清三大普世信经与三项联合信条的任务，回到原文查验。','#compare'),('note','05','化为自己的话','用回忆卡、自测与笔记，把理解变成能解释、能实践的信仰。','#memory')]
 cards='<section class="v6-path" aria-label="五步学习路径">'
 for name,n,t,d,url in path:cards+=f'<a href="{url}"><span class="v6-icon">{named_icon(name)}</span><small>{n}</small><h2>{t}</h2><p>{d}</p><span class="v6-arrow">↗</span></a>'
 main.select_one('.v6-intro').insert_after(BeautifulSoup(cards+'</section>','html.parser'))
 compare=main.select_one('#compare')
 if compare:
  teaser=BeautifulSoup('<section class="chapter" id="creeds"><div class="section-heading"><span class="section-no">04</span><div><p class="eyebrow">CREEDS / COMMON FAITH</p><h2>先认明我们所信的神，再理解改革宗的回答。</h2><p class="lede">三大普世信经守护三一与基督论；三项联合信条在改教处境中教导整全福音。</p></div></div><div class="v6-actions"><a class="button primary" href="creeds.html">三大信经对读</a><a class="button" href="reader.html">使徒信经 · 干净阅读</a><a class="button" href="reader-nicene.html">尼西亚信经</a><a class="button" href="reader-athanasian.html">亚他那修信经</a></div></section>','html.parser');compare.insert_after(teaser)
 # Order the common creeds before the three Reformed documents, with continuous numbering.
 if compare and main.select_one('#creeds'):
  compare.insert_before(main.select_one('#creeds').extract())
 labels={'overview':'圣经全景','covenant':'圣约主线','creeds':'普世信经','compare':'三项联合信条','memory':'记忆与应用','sources':'查考来源'}
 for n,sec in enumerate(main.select('section.chapter'),1):
  number=sec.select_one('.section-no')
  if number:number.string=f'{n:02d}'
 # Remove repeated title maps from the reading flow; keep them available on demand.
 for soup in [home,study]:
  for m in list(soup.select('.memory-map')):
   if m.get('data-mm')=='page':m.decompose();continue
   d=soup.new_tag('details',attrs={'class':'v6-map-fold'});summ=soup.new_tag('summary');summ.string='图标记忆 · 五种视图';d.append(summ);m.replace_with(d);d.append(m)
  for e in soup.select('#v5Outline'):e.decompose()
 def write(soup,name):
  result=str(soup)
  for token,r in saved.items():result=result.replace(token,r)
  (out/name).write_text(result,encoding='utf8',newline='\n')
 write(home,'index.html');write(study,'study.html')
 # A restrained, purpose-based navigation replaces the giant generated heading list.
 for f in out.glob('*.html'):
  h=f.read_text(encoding='utf8'); protected={}
  for i,r in enumerate(raw):
   if r in h:protected[f'GT6_CANON_{i}_END']=r;h=h.replace(r,f'GT6_CANON_{i}_END')
  s=BeautifulSoup(h,'html.parser')
  for m in list(s.select('.memory-map')):
   if m.find_parent(class_='v6-map-fold'):continue
   if m.get('data-mm')=='page':m.decompose();continue
   d=s.new_tag('details',attrs={'class':'v6-map-fold'});summ=s.new_tag('summary');summ.string='图标记忆 · 五种视图';d.append(summ);m.replace_with(d);d.append(m)
  nav=s.select_one('#toc')
  if nav:
   nav.clear();nav.append(BeautifulSoup('<div class="toc-head"><b>学习导航</b><button id="tocClose" aria-label="关闭目录" type="button">×</button></div><p class="v6-nav-label">按问题阅读</p>','html.parser'))
   for title,url in [('学习总览','index.html'),('37条逐条深读','study.html'),('历史与地图','atlas.html'),('历史与圣约联读','connections.html'),('三大信经对读','creeds.html')]:
    a=s.new_tag('a',href=url,attrs={'class':'v6-nav-link'});a.append(BeautifulSoup(named_icon({'学习总览':'book','37条逐条深读':'scroll','历史与地图':'map','历史与圣约联读':'people','三大信经对读':'cross'}[title]),'html.parser'));a.append(title);nav.append(a)
   details=s.new_tag('details',attrs={'class':'v6-nav-originals'});summary=s.new_tag('summary');summary.string='六份认信 · 原文书房';details.append(summary)
   for title,url in [('使徒信经','reader.html'),('尼西亚信经','reader-nicene.html'),('亚他那修信经','reader-athanasian.html'),('比利时信条','reader-belgic.html'),('海德堡要理问答','reader-heidelberg.html'),('多特信经','reader-dort.html')]:
    a=s.new_tag('a',href=url);a.string=title;details.append(a)
   nav.append(details)
   roots=s.select('main > section[id]')
   local=s.new_tag('div',attrs={'class':'v6-local-toc'});local.append(BeautifulSoup('<p class="v6-nav-label">本页目录</p>','html.parser'))
   for sec in roots:
    if sec.get('id') in ['top','v5-endnotes']:continue
    heading=sec.find(['h2','h1']);
    if not heading:continue
    title=heading.get_text(' ',strip=True);d=s.new_tag('details');summary=s.new_tag('summary');a=s.new_tag('a',href='#'+sec['id']);a.string=labels.get(sec['id'],title);summary.append(a);d.append(summary)
    if f.name=='study.html' and sec['id']=='articles':
     d['open']=''
     for lo,hi,label in [(1,7,'启示与圣经'),(8,13,'三一、创造与护理'),(14,17,'罪、拣选与应许'),(18,26,'基督与救恩'),(27,35,'教会与圣礼'),(36,37,'责任与盼望')]:
      group=s.new_tag('details');gs=s.new_tag('summary');gs.string=f'{lo}—{hi} · {label}';group.append(gs)
      for card in sec.select('.article-card'):
       n=int(card['data-n'])
       if lo<=n<=hi:
        a=s.new_tag('a',href='#article-'+str(n));a.string=str(n)+'. '+card.select_one('h3').get_text(' ',strip=True);group.append(a)
      d.append(group)
    else:
     for sub in sec.select('h3[id]'):
      a=s.new_tag('a',href='#'+sub['id']);a.string=sub.get_text(' ',strip=True);d.append(a)
    local.append(d)
   nav.append(local)
  # Preserve legacy deep links while linking new navigation directly to the study desk.
  for a in s.select('a[href]'):
   href=a['href']
   if href.startswith('index.html#article-') or href=='index.html#articles':a['href']=href.replace('index.html','study.html')
   if f.name=='index.html' and href.startswith('#article-'):a['href']='study.html'+href
  for e in s.select('.eyebrow'):
   if e.get_text(strip=True)=='THE BELGIC CONFESSION / STUDY EDITION':e.decompose()
  # Consistent line icons, never emoji inside canonical text.
  for e in s.select('.analysis-field h4 > span'):
   e.clear();e.append(BeautifulSoup(icon(e.parent.get_text()),'html.parser'))
  s.body['data-edition']='6'
  s.head.append(s.new_tag('link',rel='stylesheet',href='edition-v6.css?v=6.0.0'))
  s.body.append(s.new_tag('script',src='edition-v6.js?v=6.0.0',defer=''))
  result=str(s).replace('每条依次看本质、因果、经文、圣约、历史、误区与应用。释义默认完整铺开；原文另设金色阅读区。','先读本质核心，再展开经文、圣约、历史与应用；原文与个人笔记独立保存。').replace('v5.0.0','v6.0.0').replace('v=5.0.0','v=6.0.0').replace('20261201-v5-GTstudy','20261201-v6-GTstudy')
  for token,r in protected.items():result=result.replace(token,r)
  f.write_text(result,encoding='utf8',newline='\n')
