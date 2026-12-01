"""GTstudy v5: original v4 pages, five-view memory maps, nested outline, endnotes."""
from bs4 import BeautifulSoup
import re,json,html
from pathlib import Path
VERSION='5.0.0'
DATE='2026-12-01'
COLORS=['#397b87','#aa7137','#7566a4','#49764e','#b65e72','#367b9b']
SHORTS=['启示','三一','创造','堕落','拣选','基督','称义','更新','教会','洗礼','圣餐','盼望']
ICONS={'启示':'book','圣经':'book','原文':'book','信经':'cross','三一':'cross','基督':'cross','救赎':'cross','中保':'cross','圣约':'scroll','律法':'scroll','应许':'scroll','历史':'pin','时间':'pin','地理':'map','地图':'map','文化':'language','教会':'people','职分':'people','拣选':'shield','称义':'shield','难点':'shield','末日':'flame','盼望':'spark','复活':'spark','记忆':'note','笔记':'note','来源':'book','目录':'menu','图块':'map','全题':'book','结构':'scroll','路径':'map','词谱':'language'}
PATHS={
'book':'M12 5v16M3 3c4 0 6 0 9 2 3-2 5-2 9-2v16c-4 0-6 0-9 2-3-2-5-2-9-2V3',
'cross':'M12 3v18M5 9h14',
'scroll':'M5 3h14v18H5V3M8 7h8M8 11h8M8 15h5',
'pin':'M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1116 0ZM15 10a3 3 0 11-6 0 3 3 0 016 0',
'map':'M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2V5M9 3v16M15 5v16',
'language':'M3 5h12M9 2v3M5 5c1 5 4 8 8 10M13 5c-1 5-4 8-9 10M14 21l4-10 4 10M16 18h4',
'people':'M16 21v-3a4 4 0 00-4-4H6a4 4 0 00-4 4v3M19 8a3 3 0 010 6M22 21v-3a4 4 0 00-3-4M13 7a4 4 0 11-8 0 4 4 0 018 0',
'shield':'M12 2l9 4v6c0 5-4 8-9 10-5-2-9-5-9-10V6l9-4M8 12l3 3 5-6',
'flame':'M12 2c2 6 8 7 8 13a8 8 0 01-16 0c0-3 2-6 5-8-1 5 1 6 2 6 3-2 2-6 1-11Z',
'spark':'M12 2l3 7 7 3-7 3-3 7-3-7-7-3 7-3 3-7',
'note':'M4 3h16v18H4V3M8 7h8M8 11h8M8 15h5','menu':'M5 7h14M5 12h14M5 17h14'}

def icon(label):
 key=next((v for k,v in ICONS.items() if k in label),'spark')
 return f'<svg class="v5-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{PATHS[key]}"/></svg>'

def plain(e):return re.sub(r'\s+',' ',e.get_text(' ',strip=True)).strip()
def short(t):
 t=re.sub(r'^第[一二三四五六七八九十百零\d]+[条问章部分]\s*','',t)
 t=re.split(r'[：:·，,？?／/（(]',t)[0].strip()
 if len(t)>12:
  keys=[k for k in ICONS if k in t]
  return ' · '.join(keys[:2]) if keys else t
 return t

def map_html(key,title,items):
 if not items:return ''
 tabs=[('tiles','图块'),('full','全题'),('groups','结构'),('route','路径'),('words','词谱')]
 t='<section class="memory-map" data-mm="'+key+'" data-view="tiles"><div class="mm-head"><b>'+icon(title)+html.escape(title)+'</b><div class="mm-tabs" role="tablist" aria-label="图标记忆视图">'
 for i,(mode,label) in enumerate(tabs):t+=f'<button type="button" role="tab" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-mm-view="{mode}">{icon(label)}{label}</button>'
 t+='<button type="button" class="mm-focus" aria-pressed="false">聚焦</button></div></div><div class="mm-group-label" hidden>同级主题 · 按正文顺序</div><div class="mm-nodes" role="tabpanel">'
 for i,(label,href) in enumerate(items):
  brief=short(label);col=COLORS[i%len(COLORS)];group=min(2,(i*3)//max(1,len(items)))
  t+=f'<a class="mm-node" href="{html.escape(href,quote=True)}" style="--node-color:{col}" data-group="{group}" title="{html.escape(label,quote=True)}">{icon(label)}<small>{i+1:02d}</small><span class="mm-short">{html.escape(brief)}</span><span class="mm-full">{html.escape(label)}</span></a>'
 return t+'</div></section>'


def apply(root):
 originals=json.loads((root/'dist/originals.json').read_text(encoding='utf8'))
 raws=[s['html'] for d in originals['documents'] for s in d['sections']]
 stats=[]
 for f in sorted((root/'dist').glob('*.html')):
  h=f.read_text(encoding='utf8')
  if 'data-layout-v5=' in h:continue
  saved={}
  for i,raw in enumerate(raws):
   if raw in h:
    token=f'GTSTUDY_V5_RAW_{i}_END';saved[token]=raw;h=h.replace(raw,token)
  if f.name=='connections.html':
   cases=[('见证为何写成告白','1561 · 低地','受压的教会公开说明自己相信什么，以圣经申明其信仰，也向掌权者表明并非煽动叛乱。受苦不是教义正确的充分证明；真理的尺度仍是圣经。','比利时第2—7、27、36条','圣经规范 → 公开认信 → 邻舍见证'),('语言为何需要翻译','法语与荷兰语教会','共同认信跨越语言，要求准确翻译、共同查验和持续教导。大公性并非抹去地域特色，而是不同群体同属基督、共同顺服祂的话。','比利时第27—29条；海德堡第54—55问','不同语言 → 同一福音 → 彼此服事'),('城市为何连接教会','低地与莱茵地区','商贸、书籍与迁徙提供传播路径；传播的速度不保证内容的可靠。教会必须以圣道、圣礼与纪律辨认自身，而非以城市声望或印刷数量证明自己。','比利时第29—32条','传播条件 → 教义查验 → 教会责任'),('安慰为何需要教理','1563 · 海德堡','教理从属于基督的安慰开始，以罪、救赎、感恩组织学习。真实安慰既揭露罪，也指向基督，并带出祷告与顺服；不能缩成情绪调适。','海德堡第1—2、60、86、116问','认识需要 → 领受基督 → 感恩回应'),('恩典为何使用途径','1618—1619 · 多特','神的主权与人的回应不是互相抵消。神借福音呼召、圣礼与劝勉保守祂的百姓；拣选不能成为轻看听道、祷告和劝戒的理由。','多特第三／四项第17条、第五项第14条','恩典根源 → 蒙恩途径 → 信心坚忍'),('盼望为何改变今天','从受压教会到今日','最后审判不是逃离现实的借口。基督必显明公义，使信徒能在有限政权下忠诚尽责，同时拒绝把任何地上国度当作救恩本身。','比利时第36—37条','终末盼望 → 忍耐尽责 → 爱人行善')]
   extra='<section class="atlas-section" id="history-lab"><h2>历史、文化与教义：六次深读</h2><div class="case-grid">'
   for j,(title,place,body,ref,flow) in enumerate(cases,1):
    extra+=f'<article class="history-case" id="lab-{j}"><small>{place}</small><h3>{title}</h3><p data-note-block="v5-lab-{j}">{body}</p><p class="refs">互证：{ref}</p><div class="v5-flow">'+''.join('<span>'+html.escape(x.strip())+'</span>' for x in flow.split('→'))+'</div><details><summary>用自己的话复述</summary><p>先指出处境，再说圣经尺度，最后说明一个今日责任；不要把历史环境当作教义的来源。</p></details></article>'
   h=h.replace('</main>',extra+'</div></section></main>',1)
  s=BeautifulSoup(h,'html.parser');main=s.select_one('main') or s.body
  if not main:continue
  s.body['data-layout-v5']='1'
  legacy=[]
  for p in main.select('p'):
   candidate=any(a.has_attr('class') and any(c in a['class'] for c in ['callout','overview-card','timeline-item','culture']) for a in p.parents)
   if candidate and not ('refs' in p.get('class',[]) and p.find_parent(class_='overview-card')) and not ('eyebrow' in p.get('class',[]) and p.find_parent(class_='timeline-item')):legacy.append(p)
  for i,p in enumerate(legacy):
   if not p.get('data-note-block') and not p.find_parent(attrs={'data-note-block':True}):p['data-note-block']='reading:'+('' if f.name=='index.html' else f.name)+':'+str(i)
  end=s.new_tag('section',id='v5-endnotes',attrs={'class':'v5-endnotes','data-no-reference':''})
  end.append(BeautifulSoup('<details><summary>'+icon('来源')+' 来源 · 版本 · 阅读说明</summary><div class="endnote-body"></div></details>','html.parser'))
  box=end.select_one('.endnote-body');moved=0
  # Move provenance, not theological content or normative quotations.
  for el in list(main.select('.reader-version,.mark-hint,.passage-source,.document-header p,.reader-intro p:last-child,.atlas-main #atlas-sources,#reading-rules')):
   if el.find_parent(id='v5-endnotes') or 'GTSTUDY_V5_RAW_' in str(el):continue
   box.append(el.extract());moved+=1
  principle=main.select_one('.notice')
  if principle:box.append(principle.extract());moved+=1
  for el in list(main.select('p,div.callout')):
   if el.find_parent(id='v5-endnotes') or el.find_parent(class_='original-text') or 'GTSTUDY_V5_RAW_' in str(el):continue
   text=plain(el)
   if len(text)<550 and any(k in text for k in ['以下是教学归纳','历史框架依据','原文不混入释义','原文层：','用户提供的','本次批量访问','232个原文单元','中文译文 ©','保存的进度与笔记仅留在当前浏览器']):
    box.append(el.extract());moved+=1
  if moved:main.append(end)
  # Stable local anchors and a three-level outline from actual GT headings.
  outline=[];groups=[];cur=None;last=None
  for i,head in enumerate(main.select('h2,h3,h4')):
   if head.find_parent(class_='original-text') or head.find_parent(id='v5-endnotes') or head.find_parent(class_='marks-drawer'):continue
   host=head.find_parent(['section','article'])
   hid=head.get('id') or (host.get('id') if host and head==host.find(['h2','h3','h4']) else None)
   if not hid:hid='v5-heading-'+str(i);head['id']=hid
   label=plain(head)
   if not label:continue
   if head.name=='h2':cur={'id':hid,'t':label,'children':[]};outline.append(cur);last=None
   else:
    if cur is None:cur={'id':hid,'t':'本页研读','children':[]};outline.append(cur)
    item={'id':hid,'t':label,'children':[]}
    if head.name=='h3' or last is None:cur['children'].append(item);last=item
    else:last['children'].append(item)
  sectionlist=[x for x in main.select('section.chapter,section.atlas-section') if x.get('id') not in ['sources','atlas-sources','reading-rules','v5-endnotes']]
  for sec in sectionlist:
   heading=sec.find(['h2','h3']);
   if not heading:continue
   title=plain(heading);items=[]
   for sub in sec.select('h3,h4'):
    if sub is heading or sub.find_parent(class_='original-text'):continue
    sh=sub.get('id') or (sub.find_parent(['section','article']).get('id') if sub.find_parent(['section','article']) else None)
    if sh and sh!=sec.get('id'):items.append((plain(sub),'#'+sh))
   if sec.get('id')=='articles':items=[(a['title'],'#article-'+str(a['n'])) for a in json.loads((root/'research/articles-1-19.json').read_text(encoding='utf8'))+json.loads((root/'research/articles-20-37.json').read_text(encoding='utf8'))]
   if len(items)>1:
    insert=sec.find(class_='section-heading') or heading
    insert.insert_after(BeautifulSoup(map_html(sec.get('id','local'),title,items),'html.parser'))
  if f.name.startswith('reader'):
   doc=next((d for d in originals['documents'] if 'doc-'+d['key'] in h),None)
   if doc:
    items=[(x['title'],'#reader-'+doc['key']+'-'+str(i)) for i,x in enumerate(doc['sections'],1)]
    if doc['key']=='heidelberg':
     grouped={}
     for i,x in enumerate(doc['sections'],1):
      if x.get('group'):grouped.setdefault(x['group'],(x['group'],'#reader-heidelberg-'+str(i)))
     if grouped:items=list(grouped.values())
    if len(items)<2:items=[('使徒信经','reader.html'),('尼西亚信经','reader-nicene.html'),('亚他那修信经','reader-athanasian.html')]
    intro=main.select_one('.reader-intro')
    if intro:intro.insert_after(BeautifulSoup(map_html('reader',doc['title']+' · 记忆索引',items),'html.parser'))
  # A compact whole-page map. Reader pages already have their dedicated index.
  if not f.name.startswith('reader') and len(outline)>1:
   first=main.find(['section','h1'],recursive=False)
   block=BeautifulSoup(map_html('page','本页图标地图',[(o['t'],'#'+o['id']) for o in outline]),'html.parser')
   if first:first.insert_after(block)
  # Replace the old flat sidebar with an actual nested outline; same toggle IDs stay compatible.
  toc=s.select_one('#toc')
  if not toc:
   toc=s.new_tag('aside',id='toc',attrs={'class':'toc','aria-label':'学习目录'});s.body.insert(0,toc)
   if not s.select_one('#tocToggle'):
    toggle=s.new_tag('button',id='tocToggle',attrs={'type':'button','class':'v5-toc-toggle','aria-controls':'toc','aria-expanded':'false'});toggle.string='☷';toggle['aria-label']='显示或隐藏目录';header=s.select_one('.topbar');(header or s.body).append(toggle)
  if not s.select_one('#tocBackdrop'):
   backdrop=s.new_tag('button',id='tocBackdrop',attrs={'class':'toc-backdrop','aria-label':'关闭目录','type':'button'});s.body.append(backdrop)
  toc.clear();toc.append(BeautifulSoup('<div class="toc-head"><b>阅读目录</b><button id="tocClose" type="button" aria-label="关闭目录">×</button></div><div class="v5-depth"><button type="button" data-depth="1">一级</button><button type="button" data-depth="2">二级</button><button type="button" data-depth="3">三级</button></div><nav><a href="index.html">⌂ 主页</a><a href="atlas.html">⌖ 历史地图馆</a><a href="connections.html">✧ 核心联读</a></nav>','html.parser'))
  def branch(nodes,depth=1):
   out=''
   for o in nodes:
    link=f'<a href="#{o["id"]}">{html.escape(o["t"])}</a>'
    out+=f'<details data-toc-depth="{depth}"'+(' open' if depth==1 else '')+'><summary>'+link+'</summary>'+branch(o['children'],depth+1)+'</details>' if o['children'] else '<div class="toc-leaf">'+link+'</div>'
   return out
  if outline:toc.append(BeautifulSoup(branch(outline),'html.parser'))
  payload=s.new_tag('script',id='v5Outline',type='application/json');payload.string=json.dumps(outline,ensure_ascii=False).replace('</','<\\/');s.body.append(payload)
  css=s.new_tag('link',rel='stylesheet',href='memory-v5.css?v=5.0.0');s.head.append(css)
  js=s.new_tag('script',src='memory-v5.js?v=5.0.0',defer='');s.body.append(js)
  result=str(s).replace('v4.0.0','v5.0.0').replace('v=4.0.0','v=5.0.0').replace('2026.11.30','2026.12.01').replace('belgic-confession-20261130-v4-GTstudy','belgic-confession-20261201-v5-GTstudy')
  for token,raw in saved.items():result=result.replace(token,raw)
  f.write_text(result,encoding='utf8',newline='\n');stats.append({'page':f.name,'maps':result.count('class="memory-map"'),'moved_notices':moved})
 return stats
