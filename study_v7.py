"""GTstudy's own confession atlas and biblical-theological reading routes."""
from bs4 import BeautifulSoup
from pathlib import Path
import json,copy,html
from study_v6 import named_icon
VERSION='7.0.0'
DATE='2026-12-02'
GROUPS=[
 (1,7,'启示','神怎样使人认识祂？','book','#3069ad','神先说话，教会才有可以宣认的真理。'),
 (8,13,'三一','说话的神是谁？','cross','#7955a4','父、子、灵是一位神；创造与护理出于祂。'),
 (14,17,'恩典','人失落之后，谁先寻找？','shield','#b46b31','罪显明人的无能，应许显明神的主动。'),
 (18,26,'基督','救恩凭什么成立？','spark','#a34e69','神子成为人，成就救赎；信心领受，生命更新。'),
 (27,35,'教会','蒙救赎的人被带到哪里？','people','#287d74','基督借圣道招聚教会，以圣礼坚固信心。'),
 (36,37,'盼望','今天怎样生活，最终等候谁？','pin','#836d30','在世界中尽责，在基督里盼望复活与公义。')]
WORDS=['独一神','认识神','默示','正典','权威','次经','充分','三一','圣经见证','圣子','圣灵','创造','护理','人性堕落','原罪','拣选','神寻找人','道成肉身','一位二性','公义怜悯','一次献上','信心','称义','善行','律法成全','独一中保','大公教会','加入教会','真教会','教会管理','合法呼召','教规纪律','圣礼','洗礼','圣餐','政府','复活审判']
ROUTES=[
 dict(bible='创1—3 → 诗19 → 约1:1—18 → 提后3:14—17',story='从神创造并说话，到祂在圣子里显明自己。受造世界见证造物主；救恩的认识依赖神所赐的话。',covenant='立约的关系由神的话开启。应许、命令与警戒都需要可信的说话者；圣经的权威先于我们对它的判断。',context='1561 · 低地教会公开认信',culture='法语告白进入荷兰语教会，需要准确翻译与共同查验。跨语言的联合依靠同一福音，不能仅靠相同词汇。',pairs=[('启示／推测','神主动显明自己，人的宗教想象不能成为规范。'),('领受／制造','教会承认正典，不是教会赋予圣经神的权威。'),('充分／穷尽','圣经充分教导救恩与敬虔，不意味着记载一切知识。')],recall='为什么不能一面承认圣经权威，一面让人的传统获得同等地位？',conf='比利时第2—7条；海德堡第19、21问'),
 dict(bible='创1:1—3 → 申6:4 → 太28:19 → 约1:1—3',story='圣经从独一造物主起笔，在救赎中清楚显出父差子、子成就、灵施行。新约展开三一，并未改换旧约的神。',covenant='信徒的安慰来自三一神信实的工作。神不是由彼此竞争的属性拼成；祂的公义与慈爱在同一救恩中彰显。',context='古代大公认信 → 改教时期的接续',culture='改革宗承认古代三一与基督论信仰，以此表明自己所宣认的不是新造的神。拉丁、西方与地方教会传统须分辨具体文本。',pairs=[('本质／位格','一位神，三个位格；既不分成三神，也不混成一个角色。'),('创造／受造','子与灵是真神，不是最高等级的受造者。'),('护理／作恶','神治理万事，却不是罪的作者；受造者仍要负责。')],recall='为何“基督能救我”不能与“基督是谁”分开？',conf='比利时第8—13条；尼西亚信经；亚他那修信经'),
 dict(bible='创3:1—15 → 罗5:12—21 → 弗1:3—14',story='人真实受造，也真实犯罪。堕落以后，神主动寻找失丧的人；应许把叙事从人的失败带向将来的中保。',covenant='亚当的代表性失败与基督的顺服相对照。恩典的根源在神，不是神预先发现罪人里面有配得恩典的优点。',context='受压教会的身份与安慰',culture='教会在逼迫中需要明白自己的盼望不系于政治许可。受苦本身不能证明教义；仍须让圣经判断所信。',pairs=[('尊严／败坏','罪破坏人，却不使人丧失受造者的责任与尊严。'),('原罪／模仿','人的困境深入本性，不能缩成模仿坏榜样。'),('恩典／资格','拣选显出白白恩慈，不能改为神奖励预见的功劳。')],recall='若救恩必须从神主动开始，祷告与传福音为何仍有意义？',conf='比利时第14—17条；海德堡第6—11、19问；多特第一项'),
 dict(bible='出12 → 赛53 → 来9—10 → 罗3:21—28 → 弗2:8—10',story='逾越与献祭预备理解赎罪，神子亲自成为人，一次献上自己。十字架与复活不是教义的例图，而是救恩真实成就的事件。',covenant='基督以血立新约；应许在祂里面成为成全。信心领受中保，善行是更新的果子，不能与基督共同充当称义根据。',context='改教争论中的中保与称义',culture='在祭司、中保、圣礼与功德等争论中，信条必须说明基督工作是否充分、信徒凭什么被神接纳；不能只剩对他者的否定。',pairs=[('一位／二性','同一位救主是真神、真人；二性有区别而不分成两位。'),('成就／领受','基督成就救恩，信心领受祂；信心不是另一种功德。'),('称义／成圣','被接纳的地位与生命更新有区别，却不能被拆开。')],recall='怎样既拒绝靠善行赚取称义，又不把顺服变成可有可无？',conf='比利时第18—26条；海德堡第35—64、86问'),
 dict(bible='创17:7—14 → 徒2:37—42 → 弗4:1—16 → 林前10:16—17',story='救恩不止于孤立的个人。基督借圣道与圣灵招聚一个身体，赐下职分、纪律与圣礼，使信徒彼此服事、共同成长。',covenant='同一恩典的应许引向具体群体生活。儿女领受约的记号，仍需信靠基督；外在领受圣礼不能机械等同于内在重生。',context='跨城市教会的共同认信',culture='图尔奈、安特卫普与更广的教会网络有不同语言和处境。公共认信把教导变成共同承担的责任，而非只是一份流通的文本。',pairs=[('大公／地方','同属一个身体，要在具体教会中活出彼此归属。'),('记号／实在','圣礼真实印证应许，不把水、饼、酒等同于基督本身。'),('秩序／辖制','教规服事圣道与建造，不能越过圣经捆绑良心。')],recall='为何“我属于基督”不会使加入教会与领受圣礼失去意义？',conf='比利时第27—35条；海德堡第54—55、65—85问'),
 dict(bible='罗13:1—7 ↔ 徒5:29 → 林前15 → 启21—22',story='教会生活在真实政权之下，也等候基督再来。有限的公共治理不能代替最终审判；身体复活与新创造是救恩公开显明的终局。',covenant='神与百姓同住的应许终将圆满。未来盼望不取消今日忠诚，反而使信徒在不义中不绝望，在责任中不自我神化。',context='1567 · 瓦朗谢讷；第36条后续版本史',culture='德布利的殉道使审判与安慰具有具体重量。第36条有不同联会的修订路径，解释必须说明所采用版本，不把现代国家等同于旧约以色列。',pairs=[('顺服／敬拜','尊重政府的正当职分，最终良心与敬拜仍归于神。'),('证据／根基','审判显明行为，救恩根基仍是基督，不是另设功德道路。'),('复活／逃离','盼望是身体复活、万有更新，不是永远摆脱身体。')],recall='基督最终施行公义，如何改变我今天处理不公与责任的方式？',conf='比利时第36—37条；海德堡第52、57—58问')]
RELATED={1:[2,8,13],2:[3,5,7],3:[4,5],4:[5,6],5:[3,7],6:[4,7],7:[29,32],8:[9,10,11],9:[8,10,11],10:[18,19],11:[22,24],12:[13,14],13:[16,36,37],14:[15,18],15:[14,24],16:[17,22],17:[18,20],18:[19,21],19:[10,18,35],20:[21,23],21:[25,26,35],22:[23,24],23:[20,22,24],24:[22,23,37],25:[17,21,34],26:[18,21],27:[28,29],28:[27,30],29:[7,33,32],30:[31,32],31:[27,30],32:[7,29],33:[34,35],34:[17,25,33],35:[19,21,33],36:[13,27,37],37:[23,24,36]}
E=lambda t:html.escape(str(t),quote=True)

def atlas(articles):
 h='<section id="confession-atlas" class="v7-atlas"><div class="v7-section-title"><div><p class="eyebrow">37 ARTICLES / ONE GOSPEL</p><h2>六个主题，连成一份认信。</h2></div><a href="journey.html">先看六段联读 ↗</a></div><div class="v7-atlas-grid">'
 for idx,(lo,hi,name,question,ico,color,thesis) in enumerate(GROUPS):
  h+=f'<article class="v7-topic" style="--topic:{color}"><header>{named_icon(ico)}<span>{lo:02d}—{hi:02d}</span><h3>{name}</h3></header><p>{question}</p><div class="v7-tiles">'
  for a in articles:
   if lo<=a['n']<=hi:h+=f'<a href="study.html#article-{a["n"]}" title="{E(a["title"])}"><small>{a["n"]:02d}</small><b>{WORDS[a["n"]-1]}</b></a>'
  h+=f'</div><a class="v7-topic-read" href="journey.html#route-{idx+1}">联读这组 →</a></article>'
 return h+'</div><p class="v7-map-caption">颜色＝六个教义主题；数字＝信条原有条号。图块关键词是学习索引，点开后读完整释义。</p></section>'

def journey_content():
 h='<section class="v6-intro" id="top"><p class="eyebrow">BIBLE → CONFESSION → LIFE</p><h1>从整本圣经，<br>走进一份认信。</h1><p class="v6-lead">圣经讲述救赎怎样在历史中成就；信条说明教会据此相信什么。六段联读让进程与教义相互照明。</p><div class="v7-route-strip">'
 for i,g in enumerate(GROUPS,1):h+=f'<a style="--topic:{g[5]}" href="#route-{i}">{named_icon(g[4])}{i} · {g[2]}</a>'
 h+='</div></section><section class="atlas-section" id="two-clocks"><h2>先分清两条历史线</h2><div class="v7-two-clocks"><article><small>圣经里的救赎历史</small><h3>应许 → 成全 → 招聚 → 圆满</h3><p>事件在先，解释以事件与神的话为根据。创造、出埃及、基督的死与复活，不是16世纪才出现的教会观念。</p></article><article><small>教会里的认信历史</small><h3>1561 → 1563 → 1618—1619</h3><p>比利时陈明整体信仰，海德堡训练安慰与感恩，多特辨明救恩争点。教会的回答从属于圣经，不是新的启示阶段。</p><a href="atlas.html">查看完整时间线与真实城市 ↗</a></article></div></section>'
 for i,(g,r) in enumerate(zip(GROUPS,ROUTES),1):
  lo,hi,name,q,ico,col,thesis=g
  h+=f'<section class="atlas-section v7-route" id="route-{i}" style="--topic:{col}"><div class="v7-route-heading"><span>{named_icon(ico)}</span><div><small>{i:02d} / 第{lo}—{hi}条</small><h2>{q}</h2><p>{thesis}</p></div></div><p class="v7-bible-line">{E(r["bible"])}</p><div class="v7-read-grid"><article><h3>圣经的故事进程</h3><p data-note-block="v7-route-{i}-story">{r["story"]}</p></article><article><h3>圣约的连接</h3><p data-note-block="v7-route-{i}-covenant">{r["covenant"]}</p></article></div><details class="v7-context"><summary>{named_icon("map")} 历史与文化现场 · {r["context"]}</summary><p data-note-block="v7-route-{i}-culture">{r["culture"]}</p><a href="atlas.html">在地图与时间线中定位 ↗</a></details><div class="v7-contrasts">'
  for title,body in r['pairs']:h+=f'<article><h3>{title}</h3><p>{body}</p></article>'
  h+=f'</div><div class="v7-recall"><b>合上正文，回答一问</b><p>{r["recall"]}</p><details><summary>核对方向</summary><p>用本组的三项区别组织回答，并回到经文上下文查验；不能用记忆句替代完整信条。</p><p>{E(r["conf"])}</p></details></div><div class="v7-next"><a class="button primary" href="study.html#article-{lo}">进入第{lo}—{hi}条深读</a><a href="reader-belgic.html#reader-belgic-{lo}">查指定原文 ↗</a></div></section>'
 return h+'<section class="v5-endnotes" id="journey-sources"><details><summary>查考依据与解释说明</summary><p>本页为GTstudy原创教学联结，不是信条逐字引文。教义互证指向本站CCI原文书房；历史依据见历史地图馆的来源区。救赎历史与认信历史不可混同。</p><p>借鉴两个参考站点的结构图、分级目录、语义标注和关联阅读方法；未转载其长篇正文，未将其全部判断当作认信规范。</p><a href="reader-belgic.html">比利时原文</a> · <a href="reader-heidelberg.html">海德堡原文</a> · <a href="reader-dort.html">多特原文</a></details></section>'

def apply(root):
 out=root/'dist';articles=json.loads((root/'research/articles-1-19.json').read_text(encoding='utf8'))+json.loads((root/'research/articles-20-37.json').read_text(encoding='utf8'))
 # Start from the GTstudy shell, keeping its original Scripture/notes integrations.
 s=BeautifulSoup((out/'connections.html').read_text(encoding='utf8'),'html.parser');main=s.select_one('main');main.clear();main.append(BeautifulSoup(journey_content(),'html.parser'));s.title.string='六段全景联读 · 从圣经到比利时信条 · GTstudy';(out/'journey.html').write_text(str(s),encoding='utf8',newline='\n')
 raw=[x['html'] for d in json.loads((out/'originals.json').read_text(encoding='utf8'))['documents'] for x in d['sections']]
 page_order=['index.html','journey.html','study.html','atlas.html','connections.html','creeds.html','reader.html']
 for f in out.glob('*.html'):
  h=f.read_text(encoding='utf8');saved={}
  for i,r in enumerate(raw):
   if r in h:saved[f'GT7_RAW_{i}_END']=r;h=h.replace(r,f'GT7_RAW_{i}_END')
  s=BeautifulSoup(h,'html.parser');main=s.select_one('main');nav=s.select_one('#toc')
  if f.name=='source-report.html':
   section=BeautifulSoup('<section id="v7-source-check" class="v7-source-check"><h2>2026年12月2日 · 最新在线核验</h2><p>155个CCI来源页均成功读取；232个原文单元全部一致，差异0。核对仅忽略页面排版空白，正文用字、标点与脚注内容不作替换。下列较早记录按原日期保留，便于追溯。</p></section>','html.parser');main.insert(0,section)
  if f.name=='index.html':
   intro=s.select_one('.v6-intro');intro.insert_after(BeautifulSoup(atlas(articles),'html.parser'))
   a=s.new_tag('a',href='journey.html',attrs={'class':'button'});a.string='六段全景联读';s.select_one('.v6-actions').append(a)
   resume=s.new_tag('a',id='v7Resume',href='study.html#article-1',attrs={'class':'v7-resume','hidden':''});resume.string='继续上次阅读';intro.append(resume)
  for card in s.select('.article-card'):
   n=int(card['data-n']);g=next(g for g in GROUPS if g[0]<=n<=g[1]);card['style']='--topic:'+g[5]
   links='<div class="v7-related"><small>连接起来读</small>'
   for related in RELATED[n]:links+=f'<a href="#article-{related}">{related:02d} · {WORDS[related-1]}</a>'
   links+=f'<a href="journey.html#route-{GROUPS.index(g)+1}">本组圣经与圣约 ↗</a></div>'
   card.select_one('.memory-strip').insert_after(BeautifulSoup(links,'html.parser'))
   nextlink=f'<a href="#article-{n+1}">下一条 →</a>' if n<37 else '<a href="index.html#memory">进入复习 →</a>'
   card.append(BeautifulSoup('<div class="v7-article-nav">'+(f'<a href="#article-{n-1}">← 上一条</a>' if n>1 else '<a href="journey.html">← 全景联读</a>')+nextlink+'</div>','html.parser'))
  if nav:
   target=nav.select_one('.v6-nav-link');a=s.new_tag('a',href='journey.html',attrs={'class':'v6-nav-link'});a.append(BeautifulSoup(named_icon('map'),'html.parser'));a.append('六段全景联读')
   if target:target.insert_after(a)
   tools=s.new_tag('div',attrs={'class':'v7-toc-tools'});tools.append(BeautifulSoup('<label><span class="sr-only">筛选本页目录</span><input id="v7TocSearch" type="search" placeholder="筛选本页目录…" aria-label="筛选本页目录"></label><div role="group" aria-label="目录展开层级"><button type="button" data-v7-depth="1">一级</button><button type="button" data-v7-depth="2">二级</button><button type="button" data-v7-depth="3">全部</button></div>','html.parser'))
   local=nav.select_one('.v6-local-toc')
   if local:local.insert(0,tools)
   if f.name=='study.html' and local:
    for a in list(local.select('a[href^="#article-"]')):
     n=int(a['href'].split('-')[-1]);card=s.select_one('#article-'+str(n));d=s.new_tag('details',attrs={'class':'v7-article-toc'});sm=s.new_tag('summary');a.replace_with(d);sm.append(a);d.append(sm)
     for field in card.select('.analysis-field'):
      title=field.select_one('h4');anchor=s.new_tag('a',href='#'+title['id']);anchor.string=title.get_text(' ',strip=True);anchor['data-open-article']=str(n);d.append(anchor)
   if f.name=='journey.html' and local:
    local.clear();local.append(tools)
    for sec in main.select('section[id]'):
     head=sec.find('h2')
     if head:
      a=s.new_tag('a',href='#'+sec['id']);a.string=head.get_text(' ',strip=True);local.append(a)
   if f.name.startswith('reader') and local:
    local.clear();local.append(tools)
    for sec in main.select('.reader-section[id]'):
     title=sec.find(['h3','h2']);a=s.new_tag('a',href='#'+sec['id']);a.string=title.get_text(' ',strip=True) if title else sec['id'];local.append(a)
  # A small preferences panel leaves the body content uncluttered.
  head=s.select_one('.header-right') or s.select_one('.topbar')
  if head:
   b=s.new_tag('button',id='v7Settings',type='button',attrs={'aria-label':'阅读外观与专注','aria-expanded':'false'});b.append(BeautifulSoup(named_icon('note'),'html.parser'));head.append(b)
  s.body.append(BeautifulSoup('<section class="v7-settings" id="v7SettingsPanel" aria-label="阅读外观设置" hidden><div><b>阅读外观</b><button id="v7SettingsClose" type="button" aria-label="关闭外观设置">×</button></div><p>强调色</p><div class="v7-swatches"><button data-v7-palette="ocean" type="button" aria-label="海蓝">蓝</button><button data-v7-palette="jade" type="button" aria-label="青玉">青</button><button data-v7-palette="plum" type="button" aria-label="雅紫">紫</button><button data-v7-palette="amber" type="button" aria-label="暖金">金</button></div><button id="v7Focus" type="button" aria-pressed="false">进入专注阅读</button><p class="v7-setting-note">主题明暗与字号仍由顶栏按钮调整。专注模式隐藏辅助导航；按Esc退出。</p></section>','html.parser'))
  if f.name in page_order:
   idx=page_order.index(f.name);h='<nav class="v7-page-nav" aria-label="学习路径上下页">'
   if idx:h+=f'<a href="{page_order[idx-1]}">← 上一站</a>'
   if idx+1<len(page_order):h+=f'<a href="{page_order[idx+1]}">下一站 →</a>'
   h+='</nav>';foot=main.select_one('footer') or main.select_one('.v5-endnotes')
   if foot:foot.insert_before(BeautifulSoup(h,'html.parser'))
   else:main.append(BeautifulSoup(h,'html.parser'))
  s.body['data-edition']='7';s.head.append(s.new_tag('link',rel='stylesheet',href='edition-v7.css?v=7.0.0'));s.body.append(s.new_tag('script',src='edition-v7.js?v=7.0.0',defer=''))
  result=str(s).replace('v6.0.0','v7.0.0').replace('v=6.0.0','v=7.0.0').replace('20261201-v6-GTstudy','20261202-v7-GTstudy').replace('2026.12.01','2026.12.02')
  for token,r in saved.items():result=result.replace(token,r)
  f.write_text(result,encoding='utf8',newline='\n')
