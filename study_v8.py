"""A confession-first editorial rebuild, retaining every substantive topic."""
from bs4 import BeautifulSoup
import copy,json,html,re
from study_v7 import GROUPS,WORDS
VERSION='8.0.0'
DATE='2026-12-04'
E=lambda t:html.escape(str(t),quote=True)

P={
'menu':'M4 6h16M4 12h16M4 18h16',
'book':'M12 5v16M3 3c4 0 6 0 9 2 3-2 5-2 9-2v16c-4 0-6 0-9 2-3-2-5-2-9-2V3',
'eye':'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12ZM15 12a3 3 0 11-6 0 3 3 0 016 0',
'pen':'M4 20l4-1 12-12-3-3L5 16l-1 4ZM14 7l3 3M4 21h16',
'library':'M3 4h4v17H3V4M10 4h4v17h-4V4M17 5l3-1 4 16-3 1-4-16',
'seal':'M12 2l3 3 4 1 1 4 2 3-3 3-1 4-4 1-3 2-3-3-4-1-1-4-2-3 3-3 1-4 4-1 3-2ZM8 12l3 3 5-6',
'list':'M9 5h12M9 12h12M9 19h12M3 5h1M3 12h1M3 19h1',
'shield':'M12 2l9 4v6c0 5-4 8-9 10-5-2-9-5-9-10V6l9-4M8 12l3 3 5-6',
'trinity':'M12 3l9 17H3L12 3ZM12 3v11M3 20l9-6 9 6M12 14h0',
'link':'M10 13a5 5 0 007 0l4-4a5 5 0 00-7-7l-2 2M14 11a5 5 0 00-7 0l-4 4a5 5 0 007 7l2-2',
'sun':'M12 7a5 5 0 110 10 5 5 0 010-10M12 1v3M12 20v3M1 12h3M20 12h3M4 4l2 2M18 18l2 2M4 20l2-2M18 6l2-2',
'wind':'M3 7h12a3 3 0 10-3-3M3 12h17a3 3 0 11-3 3M3 17h7a3 3 0 11-3 3',
'globe':'M21 12a9 9 0 11-18 0 9 9 0 0118 0ZM3 12h18M12 3c5 5 5 13 0 18-5-5-5-13 0-18',
'compass':'M21 12a9 9 0 11-18 0 9 9 0 0118 0ZM16 8l-3 5-5 3 3-5 5-3',
'person':'M16 6a4 4 0 11-8 0 4 4 0 018 0M4 22v-3a8 8 0 0116 0v3',
'root':'M12 2v12M5 6l7 8 7-8M12 14v8M12 18l-6 4M12 18l6 4',
'star':'M12 2l3 7 7 3-7 3-3 7-3-7-7-3 7-3 3-7',
'search':'M17 10a7 7 0 11-14 0 7 7 0 0114 0ZM15 15l7 7',
'cross':'M12 2v20M4 9h16',
'union':'M9 4a8 8 0 010 16M15 4a8 8 0 000 16M7 12h10',
'scale':'M12 3v18M5 21h14M3 7h18M5 7l-3 7h6L5 7M19 7l-3 7h6l-3-7',
'altar':'M4 13h16v8H4v-8M7 13V9M17 13V9M12 11c-5-3-2-6 0-9 2 3 5 6 0 9',
'hand':'M4 14l5-3h8a2 2 0 010 4h-5M3 20l4-3 6 2 8-6a2 2 0 00-2-3l-3 2M3 12v9',
'check':'M4 12l5 5L21 5',
'leaf':'M20 3C7 3 2 8 5 16c8 3 13-2 15-13ZM5 19L16 8',
'scroll':'M5 3h14v18H5V3M8 7h8M8 11h8M8 15h5',
'door':'M4 22V3h16v19M4 22l12-3V5L4 3M12 12h1',
'people':'M9 11a4 4 0 110-8 4 4 0 010 8M2 22v-4a7 7 0 0114 0v4M18 4a4 4 0 010 8M22 22v-4a6 6 0 00-4-5',
'house':'M2 11l10-9 10 9M5 9v13h14V9M9 22v-8h6v8',
'marks':'M3 5h18M3 12h10M3 19h10M17 12l2 2 4-5M17 19l2 2 4-5',
'order':'M3 3h6v6H3V3M15 3h6v6h-6V3M3 15h6v6H3v-6M15 15h6v6h-6v-6M9 6h6M6 9v6M18 9v6M9 18h6',
'call':'M3 13V7l13-4v14L3 13ZM16 7h3a3 3 0 010 6h-3M5 14l2 7h4l-2-6',
'ruler':'M3 6h18v12H3V6M7 6v5M11 6v3M15 6v5M19 6v3',
'sign':'M12 3v19M4 5h12l5 4-5 4H4V5',
'drop':'M12 2c3 5 8 9 8 13a8 8 0 01-16 0c0-4 5-8 8-13',
'cup':'M5 3h14v5a7 7 0 01-14 0V3M12 15v7M7 22h10',
'pillar':'M3 6l9-4 9 4H3M5 9v10M10 9v10M15 9v10M20 9v10M3 22h18',
'rise':'M3 21h18M12 19V3M5 10l7-7 7 7',
'map':'M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2V5M9 3v16M15 5v16',
'clock':'M21 12a9 9 0 11-18 0 9 9 0 0118 0ZM12 6v6l4 3',
'brain':'M12 4c-4-4-10 1-7 5-5 2-4 9 1 9 0 5 6 5 6 1V4ZM12 4c4-4 10 1 7 5 5 2 4 9-1 9 0 5-6 5-6 1V4',
'palette':'M12 3a9 9 0 100 18h2a2 2 0 001-4 2 2 0 012-3h3a2 2 0 002-2 9 9 0 00-10-9ZM7 8h0M12 6h0M17 8h0M6 13h0',
'moon':'M20 15A9 9 0 019 3 9 9 0 1020 15',
'font':'M3 21L10 3l7 18M6 14h8M18 8h5M20 8v13',
'arrow':'M3 12h18M15 6l6 6-6 6'}
ARTICLE_ICONS=['eye','book','pen','library','seal','list','shield','trinity','link','sun','wind','globe','compass','person','root','star','search','cross','union','scale','altar','hand','check','leaf','scroll','door','people','house','marks','order','call','ruler','sign','drop','cup','pillar','rise']
def ico(name):return f'<svg class="v8-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{P[name]}"/></svg>'

HINGES=[
 ('话语的权威先于教会的判断','2—7条','book','若圣经的权威最后取决于教会批准，教会就站到神话语之上；若只有个人感觉能确定真理，公共认信又失去可查验的准则。信条既承认教会领受圣经，也坚持权威根于神。','一般启示真实，却不能让罪人从自然观察中推导十字架。圣经充分引导救恩与敬虔，不等于它穷尽每类知识。','徒17:11；提后3:14—17；彼后1:19—21',[2,3,5,7]),
 ('三一与二性守护同一位救主','8—11、18—19条','trinity','救恩是父差子、子成就、圣灵施行的工作。若子不是真神，就不是神亲自施救；若祂不是真人，就没有担当我们真实的人性。一位基督、神人二性，使代赎与相交都不成为空话。','三一不是三神，也不是一个位格轮换角色；二性不是混成第三种性质，也不是两位基督并肩行动。','太28:19；约1:1—18；来2:14—18',[8,10,11,18,19]),
 ('护理不取消受造者的责任','12—13、36—37条','compass','神不是创造以后退出世界的旁观者。祂真实保守、治理，受造者也真实选择、行动并承担责任。人的恶意不能推翻神的旨意，却不因此变成善意；护理的安慰不能成为纵容罪的理由。','神不是罪的作者。我们不能以有限的视角解释每次苦难的具体原因，也不能用神的主权把自己的责任抹去。','创50:20；徒2:23；罗8:28—39',[12,13,36,37]),
 ('拣选的恩典进入历史中的应许','14—17条','star','罪人的盼望不是自救潜力，而是神主动寻找与拯救。永恒拣选说明救恩根源，应许说明神怎样在历史中宣告救恩；二者相关，却不是可互换的词。我们借福音认识基督，不靠猜测隐秘旨意取得确据。','不可把拣选改为神奖励预见的功德，也不可用拣选取消福音呼召、悔改或祷告。','创3:15；弗1:3—14；罗10:14—17',[14,15,16,17,22]),
 ('十字架是公义与怜悯共同显明','20—21、25—26条','altar','赦免不是神暂时放下公义。基督作为中保担当罪的审判，使赦罪有真实根据；祂一次的献上完全充分。旧约祭司与祭物帮助我们理解这工作，礼仪的影儿止息，所指向的救赎在基督里成全。','不是人的诚意使赎罪有效，不是不断增加中保才能靠近神，也不是圣餐把同一献祭重新完成一次。','赛53；罗3:21—26；来9:11—10:18',[20,21,25,26,35]),
 ('称义的根据、领受与果子不能混同','22—24条','scale','根据是基督的顺服与满足，领受是信心，果子是圣灵更新带出的善行。信心不是值得神奖赏的新功德；善行不是与基督共同支付称义的代价。活信心必结果子，所以白白称义与认真成圣并不冲突。','把果子移到根据的位置，就损害恩典；把果子从生命中割掉，就把活信心改成无生命的口号。','罗3:24—28；加2:16；弗2:8—10；雅2:14—26',[22,23,24,37]),
 ('教会是救恩的群体形态','27—32条','people','基督招聚一个圣而公的身体，这归属必须在具体教会的圣道、圣礼、纪律与彼此服事中显出。真教会的标志让判断有公共准则；职分与教规服务建造，不是给人越过圣经辖制良心的权利。','大公性不取消地方责任；加入教会不是把人的组织放在基督之上；教会存在软弱，不等于任何错误都不需要分辨与纠正。','弗4:1—16；徒2:42；提前3:15；来10:24—25',[27,28,29,30,31,32]),
 ('圣礼印证应许，盼望指向圆满','33—37条','cup','神以可见记号坚固对基督的信靠。记号与所指的恩惠相连，却不能机械等同；圣灵使信徒真实有分于升天的主。今天的教会在有限政权下尽责，等候身体复活与基督公开施行公义。','外在领受不保证每个人都已重生；属灵领受不等于想象。末日行为被显明，不表示善行取代基督成为称义根基。','罗4:11；林前10:16—17；林前15；启21—22',[33,34,35,36,37])]

NAV=[('index.html','总图','order'),('study.html','37条深读','scroll'),('foundations.html','论证骨架','link'),('journey.html','圣经联读','book'),('atlas.html','历史地图','map'),('confessions.html','认信对照','trinity'),('creeds.html','三大信经','seal'),('practice.html','记忆背诵','brain')]
TITLES={'index.html':'比利时信条','study.html':'37条逐条深读','foundations.html':'比利时信条的论证骨架','journey.html':'六段圣经与圣约联读','atlas.html':'认信的历史、地图与文化','connections.html':'历史处境与教义联读','confessions.html':'三项联合信条对照','creeds.html':'三大普世信经对读','practice.html':'记忆与背诵','sources.html':'来源与版本','source-report.html':'原文核对报告'}
MOVES={'overview':'foundations.html','covenant':'foundations.html','compare':'confessions.html','creeds':'confessions.html','memory':'practice.html','sources':'sources.html'}

def intro(title,desc):return f'<section class="v8-page-intro" id="top"><h1>{title}</h1><p>{desc}</p></section>'
def hinges():
 h='<section class="v8-section" id="hinges"><h2>'+ico('link')+'八处承重关系</h2><div class="v8-hinges">'
 for i,(title,range_,symbol,body,boundary,refs,nums) in enumerate(HINGES,1):
  h+=f'<article id="hinge-{i}" class="v8-hinge"><header><span>{ico(symbol)}</span><div><small>{i:02d} · {range_}</small><h3>{title}</h3></div></header><p data-note-block="v8-hinge-{i}">{body}</p><div class="v8-boundary"><b>{ico("shield")} 分清界限</b><p>{boundary}</p></div><p class="refs">{refs}</p><div class="v8-tags">'+''.join(f'<a href="study.html#article-{n}">{n:02d} · {WORDS[n-1]}</a>' for n in nums)+'</div></article>'
 return h+'</div></section>'

def salvation_diagram():
 return '''<section class="v8-section" id="justification"><h2>'''+ico('scale')+'''称义与更新：一张图分清位置</h2><div class="v8-salvation" role="img" aria-label="基督的顺服与满足是称义根据，信心领受基督，善行是生命更新的果子，不能逆向变为称义代价"><article><small>根据 · 第20—21、23条</small><h3>基督的顺服与满足</h3><p>救恩在祂里面成就。</p></article><b>→</b><article><small>领受 · 第22条</small><h3>信心领受基督</h3><p>空手领受，不是立功。</p></article><b>→</b><article><small>果子 · 第24条</small><h3>更新与善行</h3><p>感恩回应，不是付款。</p></article></div><p class="v8-diagram-note">箭头表示解释上的关系，不是把称义与成圣拆成互不相关的生命阶段。对应经文：罗3:21—28；弗2:8—10。</p></section>'''

def home_content():
 h=intro('《比利时信条》','37条认信：从神与祂的话，到基督的救恩、教会生活与复活盼望。')
 h+='<section class="v8-section v8-confession-map" id="confession-atlas"><div class="v8-section-head"><h2>'+ico('order')+'一眼看清37条</h2><a href="foundations.html">看论证如何连接 '+ico('arrow')+'</a></div><div class="v8-topic-rows">'
 for i,(lo,hi,name,q,symbol,color,thesis) in enumerate(GROUPS,1):
  h+=f'<section class="v8-topic-row" style="--topic:{color}"><div class="v8-topic-name">{ico(ARTICLE_ICONS[lo-1])}<div><b>{name}</b><small>{lo:02d}—{hi:02d}</small></div></div><div class="v8-topic-body"><p>{thesis}</p><div class="v8-map-tiles">'
  for n in range(lo,hi+1):h+=f'<a href="study.html#article-{n}" title="第{n}条 · {WORDS[n-1]}">{ico(ARTICLE_ICONS[n-1])}<small>{n:02d}</small><span>{WORDS[n-1]}</span></a>'
  h+=f'</div></div><a class="v8-topic-enter" href="journey.html#route-{i}" aria-label="{name}主题圣经联读">{ico("arrow")}</a></section>'
 h+='</div></section><section class="v8-section" id="study-doors"><h2>'+ico('compass')+'按问题进入</h2><div class="v8-doors">'
 for symbol,title,desc,url in [('link','为什么这样相信？','八处承重关系，把启示、三一、中保、称义、教会与圣礼连接起来。','foundations.html'),('clock','为什么在1561年写下？','时间、图尔奈、逼迫与跨语言教会；故事不脱离真实场景。','atlas.html'),('trinity','为什么需要三份认信？','整体告白、牧养教导与争议澄清：比较共同真理和各自任务。','confessions.html'),('brain','怎样把理解留在心里？','37条回忆卡、核心区别、自测与原有笔记，学完就能复述。','practice.html')]:
  h+=f'<a href="{url}"><span>{ico(symbol)}</span><div><h3>{title}</h3><p>{desc}</p></div>{ico("arrow")}</a>'
 h+='</div></section><section class="v8-section" id="confession-story"><h2>'+ico('clock')+'一份认信，进入真实历史</h2><div class="v8-history-strip">'
 for year,place,event in [('1561','图尔奈 / 低地','德布利以法文陈明信仰'),('1563','海德堡','教理进入教会、学校与家庭'),('1566','安特卫普','比利时信条经历教会修订'),('1567','瓦朗谢讷','德布利殉道，认信继续流传'),('1618—1619','多德雷赫特','大会审订认信，并形成多特信经')]:
  h+=f'<a href="atlas.html"><time>{year}</time><b>{ico("map")}{place}</b><span>{event}</span></a>'
 h+='</div></section><section class="v8-section" id="original-room"><h2>'+ico('library')+'回到原文</h2><div class="v8-original-links">'
 for title,url,symbol in [('比利时37条','reader-belgic.html','scroll'),('海德堡129问','reader-heidelberg.html','book'),('多特信经','reader-dort.html','shield'),('使徒信经','reader.html','cross'),('尼西亚信经','reader-nicene.html','trinity'),('亚他那修信经','reader-athanasian.html','union')]:h+=f'<a href="{url}">{ico(symbol)}{title}</a>'
 return h+'</div></section>'

def apply(root):
 out=root/'dist';baseline=BeautifulSoup((out/'index.html').read_text(encoding='utf8'),'html.parser')
 retained={}
 for filename,ids,title,desc in [
 ('foundations.html',['overview','covenant'],'比利时信条的论证骨架','先看37条如何彼此承重，再把各条放回整本圣经与圣约历史。'),
 ('confessions.html',['creeds','compare'],'同一福音，不同认信任务','先认明大公信仰，再比较比利时、海德堡与多特怎样共同服事教会。'),
 ('practice.html',['memory'],'把37条变成能复述的理解','先回忆核心，再回到经文与原文校正；用自己的话说明一个区别、一项应用。'),
 ('sources.html',['sources'],'来源与版本','指定原文、原创释义、历史资料和核验记录分层查考。')]:
  s=copy.deepcopy(baseline);main=s.select_one('main');pieces=[]
  for id_ in ids:
   el=main.select_one('#'+id_)
   if el:retained[id_]=filename;pieces.append(el.extract())
  end=main.select_one('#v5-endnotes');end=end.extract() if end else None;main.clear();main.append(BeautifulSoup(intro(title,desc),'html.parser'))
  if filename=='foundations.html':main.append(BeautifulSoup(hinges()+salvation_diagram(),'html.parser'))
  for el in pieces:main.append(el)
  if end:main.append(end)
  if filename!='practice.html':
   for el in s.select('#flashData'):el.decompose()
  s.title.string=title+' · GTstudy';(out/filename).write_text(str(s),encoding='utf8',newline='\n')
 originals=json.loads((out/'originals.json').read_text(encoding='utf8'));raw=[x['html'] for d in originals['documents'] for x in d['sections']]
 inventory=[]
 for f in sorted(out.glob('*.html')):
  h=f.read_text(encoding='utf8');saved={}
  for i,r in enumerate(raw):
   if r in h:saved[f'GT8_CANON_{i}_END']=r;h=h.replace(r,f'GT8_CANON_{i}_END')
  s=BeautifulSoup(h,'html.parser');main=s.select_one('main')
  if f.name=='source-report.html':
   latest=s.select_one('#v7-source-check h2')
   if latest:latest.string='2026年12月3日 · 原文在线核验'
  if f.name=='index.html':
   main.clear();main.append(BeautifulSoup(home_content(),'html.parser'))
   for el in s.select('#flashData'):el.decompose()
  if f.name=='study.html':
   top=main.select_one('#top');top.clear();top.append(BeautifulSoup('<h1>37条深读</h1>','html.parser'))
   heading=main.select_one('#articles > .section-heading')
   if heading:heading.decompose()
   for card in main.select('.article-card'):
    n=int(card['data-n']);wrap=s.new_tag('details',attrs={'class':'v8-article','data-article-number':str(n)});summary=s.new_tag('summary',attrs={'class':'v8-article-summary'})
    title=card.select_one('.article-heading h3').get_text(' ',strip=True);summary.append(BeautifulSoup(f'<span class="v8-article-icon">{ico(ARTICLE_ICONS[n-1])}</span><b>{n:02d}</b><h3>{E(title)}</h3><span class="v8-expand-mark">＋</span>','html.parser'));card.replace_with(wrap);wrap.append(summary);wrap.append(card)
    done=card.select_one('.mark-done')
    if done:
     done.clear();done.append(BeautifulSoup(ico('check'),'html.parser'));summary.select_one('.v8-expand-mark').insert_before(done.extract())
   control=s.new_tag('button',id='v8ExpandArticles',type='button');control.string='展开条目';toolbar=main.select_one('.article-tools') or main.select_one('#articles');toolbar.append(control)
   mapfold=main.select_one('#articles > .v6-map-fold')
   if mapfold:toolbar.append(mapfold.extract())
   counter=main.select_one('#searchCount')
   if counter:toolbar.append(counter.extract())
  # Replace the brand/header altogether. The top-left control is icon-only.
  old=s.select_one('.topbar')
  if not old:
   old=s.new_tag('header',attrs={'class':'topbar'});s.body.insert(0,old)
   for redundant in s.select('#tocToggle'):redundant.decompose()
  if old:
   bar=s.new_tag('header',attrs={'class':'topbar v8-topbar'});button=s.new_tag('button',id='tocToggle',type='button',attrs={'aria-controls':'toc','aria-expanded':'false','aria-label':'显示或隐藏目录','title':'目录'});button.append(BeautifulSoup(ico('menu'),'html.parser'));bar.append(button)
   nav=s.new_tag('nav',attrs={'class':'v8-primary-nav','aria-label':'比利时信条学习栏目'})
   for url,label,symbol in NAV:
    a=s.new_tag('a',href=url,attrs={'aria-current':'page'} if f.name==url else {});a.append(BeautifulSoup(ico(symbol),'html.parser'));a.append(label);nav.append(a)
   bar.append(nav);controls=s.new_tag('div',attrs={'class':'header-right'})
   for id_,symbol,label in [('theme','moon','切换明暗主题'),('font','font','调整正文字号'),('v7Settings','palette','阅读外观与专注')]:
    b=s.new_tag('button',id=id_,type='button',attrs={'aria-label':label,'title':label});b.append(BeautifulSoup(ico(symbol),'html.parser'));controls.append(b)
   bar.append(controls);old.replace_with(bar)
  for el in s.select('.v5-toc-toggle'):
   if el.get('id')!='tocToggle':el.decompose()
  # Remove obsolete visual skins, retaining only the original functional base.
  for link in list(s.select('link[rel=stylesheet]')):
   if any(x in link.get('href','') for x in ['edition-v6.css','edition-v7.css']):link.decompose()
  nav=s.select_one('#toc')
  if nav:
   # Keep original local outline, but regenerate the newly organized pages.
   if f.name in ['index.html','foundations.html','confessions.html','practice.html','sources.html']:
    local=nav.select_one('.v6-local-toc')
    if local:
     tools=local.select_one('.v7-toc-tools');tools=tools.extract() if tools else None;local.clear()
     if tools:local.append(tools)
     for sec in main.select('section[id]'):
      head=sec.find('h2')
      if not head:continue
      d=s.new_tag('details');sm=s.new_tag('summary');a=s.new_tag('a',href='#'+sec['id']);a.string=head.get_text(' ',strip=True);sm.append(a);d.append(sm)
      for sub in sec.select('h3[id],article[id]'):
       title=sub.find('h3') if sub.name=='article' else sub
       if title:
        a=s.new_tag('a',href='#'+sub['id']);a.string=title.get_text(' ',strip=True);d.append(a)
      local.append(d)
   for el in list(nav.select(':scope > .v6-nav-link')):el.decompose()
   anchor=nav.select_one('.v6-nav-originals')
   for url,label,symbol in NAV+[('connections.html','历史与教义联读','link'),('sources.html','来源与版本','library')]:
    a=s.new_tag('a',href=url,attrs={'class':'v6-nav-link'});a.append(BeautifulSoup(ico(symbol),'html.parser'));a.append(label)
    if anchor:anchor.insert_before(a)
    else:nav.append(a)
  # Source/provenance explanations stay below the substantive reading content.
  end=main.select_one('#v5-endnotes') or main.select_one('#journey-sources')
  if not end:
   end=s.new_tag('section',id='v8-endnotes',attrs={'class':'v5-endnotes'});end.append(BeautifulSoup('<details><summary>来源与阅读说明</summary><div class="endnote-body"></div></details>','html.parser'));main.append(end)
  for el in list(main.select('.source-caption,.reader-version,.mark-hint,.v7-setting-note')):
   if not el.find_parent(class_='original-text') and not el.find_parent(class_='v5-endnotes'):
    (end.select_one('.endnote-body') or end).append(el.extract())
  # Empty section headers and repeated navigation slogans add no teaching content.
  for el in list(main.select('.v7-page-nav,.v7-map-caption,.v7-resume,.v8-diagram-unused')):el.decompose()
  for el in list(main.select('.eyebrow')):el.decompose()
  for el in list(main.select('footer')):el.decompose()
  for section in list(main.select('section')):
   if section.get('class')==['atlas-section'] and section.find('h2') and section.find('h2').get_text(strip=True)=='历史依据与解释边界':
    end.append(section.extract())
  # Retain every moved topic and make all old links resolve to its new page.
  for a in s.select('a[href]'):
   href=a['href'];target,sep,fragment=href.partition('#')
   if fragment in MOVES and ((target=='index.html') or (not target and f.name=='index.html')):a['href']=MOVES[fragment]+'#'+fragment
   if fragment in MOVES and not target and fragment not in [x.get('id') for x in s.select('[id]')]:a['href']=MOVES[fragment]+'#'+fragment
  # Stronger icons and stable reading labels inside existing sections.
  roles={'logic':('order','论证'),'biblical':('book','圣经'),'covenant':('link','圣约'),'context':('map','处境'),'error':('shield','辨析'),'application':('leaf','应用')}
  for field in s.select('.analysis-field'):
   role=next((k for k in roles if k in field.get('class',[])),None)
   if role:
    title=field.select_one('h4');title.clear();title.append(BeautifulSoup(ico(roles[role][0]),'html.parser'));title.append(roles[role][1])
  for sec in s.select('main > section.chapter,main > section.atlas-section'):
   for number in sec.select(':scope > .section-heading .section-no'):number.decompose()
  s.body['data-edition']='8';s.head.append(s.new_tag('link',rel='stylesheet',href='edition-v8.css?v=8.0.0'));s.body.append(s.new_tag('script',src='edition-v8.js?v=8.0.0',defer=''))
  result=str(s).replace('v7.0.0','v8.0.0').replace('v=7.0.0','v=8.0.0').replace('20261202-v7-GTstudy','20261204-v8-GTstudy').replace('2026.12.02','2026.12.04')
  for token,r in saved.items():result=result.replace(token,r)
  f.write_text(result,encoding='utf8',newline='\n');inventory.append({'page':f.name,'sections':[x.get('id') for x in main.select('section[id]')],'original_blocks':len(s.select('[data-original]'))})
 (root/'qa/v8-content-migration.json').write_text(json.dumps({'date':DATE,'moved_topics':retained,'canonical_units':sum(len(d['sections']) for d in originals['documents']),'pages':inventory},ensure_ascii=False,indent=2),encoding='utf8',newline='\n')
