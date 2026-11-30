"""V4: a regional history studio, doctrinal connections, and reference reading cards."""
from pathlib import Path
import json,re
from study_v2 import E,icon,enhance_page
VERSION='4.0.0'
DATE='2026-11-30'

CASES=[
 dict(id='language',icon='language',place='低地南部 → 荷兰语教会',era='1561—1619',title='语言能跨越，真理不能走样',pressure='法语告白进入荷兰语群体，怎样共同认信？',mechanism='翻译传递文本，讲台和教会会议查验意义。语言一致不自动带来信仰一致；不同母语也不必造成两种福音。',core='圣经判断认信；认信为教师提供公开可查的边界。',bible='提后1:13—14；多1:9；徒17:11',confession='比利时第3—7、30—32条',memory='跨语言，守同义。'),
 dict(id='print',icon='press',place='安特卫普 · 商业与印刷城市',era='1566',title='文本为何需要公开承担？',pressure='个人写出的告白，怎样成为教会共同的告白？',mechanism='印刷让文本容易复制；教会接纳意味着愿意按圣经教导并接受查验。不能从城市的印刷遗产推断某一印刷商曾印制这份信条。',core='复制解决传播，认信解决责任；二者不能互相取代。',bible='徒15:6—21；提后2:2；彼前5:2—3',confession='比利时第27、30—32条',memory='传得开，更要站得住。'),
 dict(id='school',icon='book',place='普法尔茨 · 海德堡',era='1563',title='共同标准怎样变成个人安慰？',pressure='签署文件之后，家庭、学校、会众怎样学会相信？',mechanism='问答将教义变成可提问、可复述、可复习的路径。罪苦使人认识需要，救赎使人认识基督，感恩使人认识顺服的方向。',core='教导从罪的诊断走到中保的救恩，再走到蒙恩后的生活。',bible='申6:4—9；罗3:19—24；多2:11—14',confession='海德堡第1—2、86问；比利时第22—24条',memory='苦、救、恩：认识，领受，回应。'),
 dict(id='court',icon='shield',place='瓦朗谢讷 · 地上法庭与教会盼望',era='1567',title='公民责任与良心界限怎样并存？',pressure='如果地上权柄逼迫教会，顺服与见证是否矛盾？',mechanism='把罗马书13章、使徒行传5章与启示录13章放在一起：治理有真实职分，也可能背离职分。末日审判使所有掌权者与被审者都面对同一位主。',core='顺服政府的正当职分，不等于把最终敬拜和判断交给政府。',bible='罗13:1—7；徒5:29；启13；启20:11—15',confession='比利时第36—37条；注意第36条版本史',memory='尽地上责任，等基督终审。'),
 dict(id='grace',icon='people',place='多德雷赫特 · 跨地区会议',era='1618—1619',title='恩典为何要辨明，而非只说口号？',pressure='拣选、救赎、归正与坚忍的争议，会怎样影响祷告和确据？',mechanism='多特逐项回应救恩论争点。它澄清救恩出于神，既不取消福音呼召，也不取消神所设立的听道、圣礼与劝勉。',core='救恩的根源、成就与施行都归于神，祂也保守信徒使用蒙恩途径。',bible='弗1:3—14；罗8:28—39；腓2:12—13；来10:23—25',confession='多特第一项、第三／四项第17条、第五项第14条',memory='恩典作根，途径结果。')
]

PAIRS=[
 ('应许与成全','创12:1—3；加3:16、29','应许先临到亚伯拉罕，在基督里向万族展开。读旧约须看真实历史，读新约须看成全，不能把所有阶段抹平。','比利时第17、25、27条'),
 ('称义与更新','罗3:21—28；弗2:8—10','基督的义是被接纳的根据；信心领受祂，更新结出善行。区别根与果，才能同时拒绝靠功德自救和无果子的空话。','比利时第22—24条；海德堡第60、86问'),
 ('记号与所指','创17:7—14；罗4:11；西2:11—12','圣礼以可见记号指向基督和祂的应许。不可轻看神所设立的记号，也不可把外在领受机械等同于内在重生。','比利时第33—35条；海德堡第65—74问'),
 ('大公与地方','弗4:1—6；林前12:12—27','基督只招聚一个身体；这归属在具体教会的圣道、圣礼、纪律与彼此服事中显出。普世身份不能取消地方责任。','比利时第27—29条；海德堡第54—55问')
]

def regional_chart():
 return '''<figure class="region-chart"><svg viewBox="0 0 960 310" role="img" aria-label="低地法语教会、安特卫普、海德堡和多特的功能关系示意，不表示疆界或精确路线"><defs><marker id="r4Arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="currentColor"/></marker></defs><path class="region-river" d="M70 245Q160 200 190 110T380 90Q480 170 600 100T895 70"/><g class="region-links" marker-end="url(#r4Arrow)"><path d="M165 170H360"/><path d="M480 170H680"/></g><g class="region-node" transform="translate(145 155)"><circle r="59"/><text y="-5">法语告白</text><text y="24">1561 · 图尔奈</text></g><g class="region-node second" transform="translate(425 155)"><circle r="66"/><text y="-5">翻译与查验</text><text y="24">城市 · 教会</text></g><g class="region-node third" transform="translate(745 155)"><circle r="70"/><text y="-5">教导与联合</text><text y="24">1563 → 1619</text></g><text class="region-note" x="30" y="295">文化提供传播条件；圣经提供真理的规范。河流形线条仅为教学装饰。</text></svg><figcaption>关系示意 · 非疆界、非精确行程 · 各城市经纬度见历史地图馆</figcaption></figure>'''

def connections(head,topbar,cities):
 p=head('认信的五个现场 · 历史文化与圣经联结 · GTstudy')+topbar(True)+'''<main id="main" class="atlas-main connections"><section class="atlas-section" id="top"><p class="eyebrow">CONNECTIONS · 从处境走到教义</p><h1>先问处境，<br><em>再抓住不可失去的真理。</em></h1><p>同一福音面对不同问题：传得准确，教得明白，活得诚实，盼望到底。</p><details class="reader-index"><summary>显示本页目录</summary><nav><a href="#regional">文化关系图</a><a href="#cases">五个现场</a><a href="#connections-bible">四组经文联读</a><a href="#recall-path">复述与应用</a><a href="#reading-rules">经文卡片说明</a></nav></details></section><section class="atlas-section" id="regional"><h2>一条传播链，三种责任</h2>'''+regional_chart()+'''<div class="question-path" aria-label="从历史到应用的研读流程"><span>① 谁在面对什么压力</span><b>→</b><span>② 圣经给出什么回答</span><b>→</b><span>③ 认信怎样排除误读</span><b>→</b><span>④ 今天怎样回应</span></div></section><section class="atlas-section" id="cases"><h2>五个真实现场，五个核心问题</h2><p>处境解释问题为何紧迫；处境本身不能决定真理。以下是教学归纳，不是信条逐字引文。</p><div class="case-grid">'''
 for i,c in enumerate(CASES,1):
  p+=f'<article class="history-case tone-{i%3}" id="case-{c["id"]}"><div class="case-caption">{icon(c["icon"])}<span>{E(c["era"])}</span></div><small>{E(c["place"])}</small><h3>{E(c["title"])}</h3><p class="case-question">{E(c["pressure"])}</p><p data-note-block="v4-case-{c["id"]}">{E(c["mechanism"])}</p><div class="case-core"><b>核心</b><p>{E(c["core"])}</p></div><p class="refs">联读：{E(c["bible"])}</p><p class="refs">互证：{E(c["confession"])}</p><details><summary>遮住正文后，记一句</summary><p>{E(c["memory"])}</p></details></article>'
 p+='</div></section><section class="atlas-section" id="connections-bible"><h2>从整本圣经，辨清四组关系</h2><div class="case-grid">'
 for i,(title,refs,body,confession) in enumerate(PAIRS):
  p+=f'<article class="history-case"><h3>{E(title)}</h3><p data-note-block="v4-pair-{i}">{E(body)}</p><p class="refs">{E(refs)}</p><p class="refs">{E(confession)}</p></article>'
 p+='''</div></section><section class="atlas-section" id="recall-path"><h2>用三十秒，复述一条真理</h2><div class="recall-grid"><article><b>10秒 · 是什么</b><p>只说一个命题，不把整段标题再念一次。</p></article><article><b>10秒 · 凭什么</b><p>点开经文，在上下文中说明理由；不把索引数量当成论证。</p></article><article><b>10秒 · 改变什么</b><p>指出一个误区、一项回应。再用个人笔记写下自己的话。</p></article></div><p>例如：称义的根据是基督，不是善行；罗3:24—28与弗2:8—10同时说明白白领受与善行目的；因此停止拿顺服购买接纳，同时认真以善行回应恩典。</p></section><section class="atlas-section" id="reading-rules"><h2>点经文，就在阅读处查考</h2><p>点击罗9:11或一段经文索引，右侧卡片打开《和合本修订版2010》授权原站阅读器；再次点击相同索引或卡片标题、按 Esc 或点击关闭即可收起。跨章与分组索引可从卡片切换章节。手机上卡片贴近屏幕底部，原文仍在背后。</p><p>本功能联网按需嵌入信望爱阅读页，不在本站另存整部译本。信经原文和其附经索引保持原样；查经时由阅读器提供2010译文，不把原信经译句自动改写为另一版本。所打开的信望爱页面可浏览该章上下文。</p><p class="refs">版本与授权：<a href="https://www.fhl.net/main/fhl/fhl8.html">信望爱版权说明</a> · <a href="https://www.bible.com/versions/2625">香港圣经公会译本介绍</a>。网络不可达时请使用卡片的原站入口。</p></section><section class="atlas-section"><h2>历史依据与解释边界</h2><p>历史框架依据<a href="https://threeforms.org/introduction-to-the-creeds-and-confessions/">URCNA认信导言</a>、CCI所载认信导言及<a href="https://whc.unesco.org/en/list/1185/">UNESCO安特卫普印刷遗产介绍</a>。地域与文化归纳不等于每位居民持有相同信仰，也不替代具体文献证据。</p><a class="button" href="atlas.html">历史地图与五幕短片 ↗</a> <a class="button" href="index.html#covenant">回到圣约总览 ↗</a></section></main></body></html>'''
 return enhance_page(p,cities)

def finish_pages(root):
 books=(root/'dist/bible-books.json').read_text(encoding='utf8')
 card='''<aside id="passageCard" class="passage-card" role="region" aria-labelledby="passageTitle" hidden data-no-reference><div class="passage-heading"><div><small>中文 · 和合本修订版2010 · 神版</small><h2><button id="passageTitle" type="button" title="再次点击经文收起卡片"></button></h2></div><button id="passageClose" type="button" aria-label="关闭经文卡片">×</button></div><label class="passage-chapters">引用章节<select id="passagePart" aria-label="切换引用章节"></select></label><p id="passageState" role="status">按需打开授权原站阅读器</p><iframe id="passageFrame" title="信望爱 · 和合本2010经文与上下文" referrerpolicy="strict-origin-when-cross-origin" sandbox="allow-scripts allow-same-origin allow-forms allow-popups" hidden></iframe><div class="passage-footer"><a id="passageSource" target="_blank" rel="noopener noreferrer">原站阅读 ↗</a><span>©2010 香港圣经公会 · 信望爱获授权使用</span></div></aside>'''
 for file in (root/'dist').glob('*.html'):
  p=file.read_text(encoding='utf8')
  p=re.sub(r'<aside id="passageCard"[\s\S]*?</aside>','',p)
  p=re.sub(r'<script type="application/json" id="bibleBookData">[\s\S]*?</script>','',p)
  p=re.sub(r'<script src="(?:reference-core|passages)\.js[^"]*" defer></script>','',p)
  p=re.sub(r'<link rel="stylesheet" href="reading\.css[^"]*">','',p)
  p=p.replace('v=3.0.0','v=4.0.0').replace('v3.0.0','v4.0.0').replace('2026.11.14','2026.11.30')
  p=p.replace('</head>','<link rel="stylesheet" href="reading.css?v=4.0.0-r3"></head>')
  p=p.replace('</body>',card+'<script type="application/json" id="bibleBookData">'+books+'</script><script src="reference-core.js?v=4.0.0-r2" defer></script><script src="passages.js?v=4.0.0-r3" defer></script></body>')
  if file.name=='index.html': p=p.replace('<p class="toc-title">','<a class="atlas-toc-link" href="connections.html">✧ 历史 · 文化 · 经文联读 ↗</a><p class="toc-title">',1)
  if file.name=='atlas.html':p=p.replace('<div class="toolbar"><a class="button" href="#story">','<div class="toolbar"><a class="button primary" href="connections.html">五个现场 · 核心联读 ↗</a><a class="button" href="#story">',1)
  file.write_text(p,encoding='utf8',newline='\n')
