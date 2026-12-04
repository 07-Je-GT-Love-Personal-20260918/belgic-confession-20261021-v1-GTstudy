# 比利时信条 · 20261204 · v8.0.0 · GTstudy

**主题—时间—版本：比利时信条—20261204—v8.0.0—GTstudy**

| 平台 | 本版公开入口 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261204-v8-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261204-v8-gtstudy.vercel.app/ |
| 原仓库 | https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy |

## v8：以《比利时信条》为中心的整体重构

在原 GTstudy 仓库 v7 基础上重构，没有复制 GROK 项目，也没有将本站改为整本圣经门户。两份参考站点111个已发现页面于2026-12-03重新读取，全部成功，与前次快照一致；按其结构、目录、版式与可视化取舍，记录见 qa/v8-reference-review.json。读取覆盖不等于对参考站点每一论断作事实背书。

### 新结构

- 首页改为紧凑37条认信总图、问题入口、认信历史与六份原文入口。37条均配有对应语义图标。
- study.html：37条原有深读改成可直接展开的条目，标题栏含已学标记；支持搜索、主题筛选、逐条/全部展开、原文与笔记。旧深链接继续自动打开对应条目。
- foundations.html：新增八处教义承重关系及称义关系图，说明启示、三一与二性、护理、拣选、中保、称义、教会和圣礼怎样彼此关联；保留完整圣经总览与圣约主题。
- confessions.html：保留并集中呈现三项联合信条比较、普世信经与改革宗认信的关系。
- practice.html：保留37张回忆卡、自测、复习计划、学习进度与笔记导入导出。
- sources.html：保留原有来源与版本主题。历史地图、文化、联读、三信经对读、六份干净原文页面均保留。

### 新界面

左上角移除品牌图标及文字，仅保留低透明度目录图标；主页入口由顶部栏目与右下角导航提供。目录改成覆盖式抽屉，主阅读区全宽，无永久侧栏缩进。替换v6/v7视觉样式为暖纸色与铜色强调的新主题，统一语义线性图标、标题、卡片、表格及手机栏目条。删除重复标题、装饰性英文标签、无效导航提示；来源说明移至底部，不删主题正文。

### 内容、原文与验收

- 37条原有解读的296个字段（核心、论证、圣经、圣约、处境、辨析、应用、记忆）全部保留；六个迁移主题的实质段落完整。见 qa/v8-preservation.json 与 qa/v8-content-migration.json。
- 232个规范文本单元保持原有文字与HTML；2026-12-03实时读取155个CCI来源，232/232匹配，仅忽略排版空白，见 qa/v8-source-check.json。
- 17页 × 4种屏宽（320/375/768/1440），68组最终浏览器检查无横向溢出、重复主标题、品牌残留或正文侧栏缩进。实际验证深链接、深读/原文/笔记展开、筛选与重置、目录搜索、37张回忆卡。见 qa/v8-browser.json。
- 静态完整性与经文解析检查：qa/static-check.json、qa/v8-reference-check.json。三站公开比对记录：qa/v8-public-check.json。

### 恢复与维护

上一版固定标签 v7.0.0-20261202；本版固定标签 v8.0.0-20261204。离线包保留在 releases/ 与 GitHub Releases。原有个人学习与笔记存储键保持不变，跨域请导出再导入。在线地图和授权2010经文阅读器仍需联网。

构建：安装 requirements-build.txt 后运行 python build.py。检查：python scripts/check_static.py、node scripts/check_references.cjs。GitHub Pages随main发布；Surge及Vercel使用原有账户、原有Vercel项目。GROK仓库未修改。

---

## v7 及以前版本记录

# 比利时信条 · 20261202 · v7.0.0 · GTstudy

**主题—时间—版本：比利时信条—20261202—v7.0.0—GTstudy**

| 平台 | 本版公开入口 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261202-v7-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261202-v7-gtstudy.vercel.app/ |
| 原仓库 | https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy |

## v7：参考研读与独立特色

研读用户指定CCstudy与GROKstudy的站点栏目、目录、动态逐卷资料、可视化和阅读方式。清单覆盖CCstudy 10个页面、66卷动态资料及相关脚本样式；GROKstudy 101个内部页面。qa/v7-reference-study.json 记录覆盖与取舍；取得页面不等于已经验证其中每一个历史、释经或年代判断。未把参考站点的长篇正文或实现代码复制到本项目。

- 首页新增37条认信总图：六个主题有固定颜色，每个图块直接进入原有逐条深读。
- 新增 journey.html 六段全景联读：每段整合圣经故事进程、圣约连接、历史文化现场、三组关键区别及主动回忆。首先区分救赎历史与认信历史，避免将信条当成新的启示阶段。
- 37条新增关联阅读、组内联读与上下条导航；目录可按关键词筛选、按层级展开，并可直达条目内部的论证、圣约、历史、误区和应用。
- 新增四种阅读强调色、专注模式、上次阅读入口和学习路径上下页。保留暗色主题、字号、原有八种笔记样式与导入导出。
- 保留离线及多源在线地图、时间线、文化模块与五幕短片。页面按需渲染，未增加持续滚动动画或外部字体依赖。

## 最新原文核验 · 2026-12-02

实时读取155个CCI来源页，232/232原文单元匹配，差异0；仅忽略排版空白，不替换正文用字、标点或脚注。qa/v7-source-check.json 保存本次独立记录。旧版核验记录按原日期保留。此核验并非宣称已遍读CCI网站的所有内容，也不是重新完成PDF逐字审计。

## 验收与恢复

13页 × 4种屏宽（320/375/768/1440），52组检查无横向溢出、重复主标题或版本混用；实际检查目录筛选、层级、配色、专注模式、手机历史文化展开，以及联读→第18条→深读与原文的路径。详见 qa/v7-browser.json；原文及本地链接检查见 qa/static-check.json；经文解析检查见 qa/v7-reference-check.json。公开三站114/114项资源与本地发布内容一致（2026-12-02），见 qa/v7-public-check.json。

上一版恢复点 v6.0.0-20261201；本版固定标签 v7.0.0-20261202。离线包在 releases/ 与 GitHub Releases；在线地图和2010经文阅读器仍需联网。个人笔记跨域需导出再导入，旧存储格式保持兼容。

构建：安装 requirements-build.txt 后运行 python build.py。核验：python scripts/check_static.py、node scripts/check_references.cjs。持续发布：GitHub Pages随main更新，Surge及Vercel使用既有项目与已登录工具部署。GROK仓库保持未改动。

---

## v6 及以前版本记录

# 比利时信条 · 20261201 · v6.0.0 · GTstudy

**主题—时间—版本：比利时信条—20261201—v6.0.0—GTstudy**

| 平台 | 本版公开入口 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261201-v6-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261201-v6-gtstudy.vercel.app/ |
| 原仓库 | https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy |

## v6：重整阅读，而非堆叠模块

- 首页按圣经主线、圣约、普世信经、三项联合信条、记忆应用组织；五步路径指向专门页面。
- 37条完整解读移入 study.html。默认先读核心、互证与记忆句；经文论证、圣约、历史、误区与应用按需展开。未删减原有37条释义内容。
- 目录分为全站入口、原文书房与本页章节；逐条深读按六个教义主题分组，独立展开。旧的 index.html#article-N 链接仍可进入对应条目。
- 重新设计蓝灰主题、系统无衬线字体、线性SVG图标、卡片与深色主题。图标记忆图改为可选工具，正文不再反复出现同级大标题。
- 性能措施：拆分首页与长篇深读；长章节和条目在接近视口时渲染；不使用滚动时持续运动的装饰；缩小模糊效果范围，减少绘制。保留原有按需地图与经文加载，尊重减少动画设置。未声称所有设备达到相同帧率。

## 验收与恢复

12页 × 4种屏宽（320/375/768/1440），48组检查未见横向溢出或重复主标题；反复点击深读、原文、笔记展开/收起；检查深色主题、目录、五种记忆视图与聚焦模式。见 qa/v6-browser.json。

232个原文单元保持原字、标点及原始HTML；37条解读保留。见 qa/static-check.json；经文索引与2010版参数检查见 qa/v6-reference-check.json。

恢复上一版：从 v5.0.0-20261201 标签建立恢复分支；本版标签 v6.0.0-20261201。离线包保留在 releases/ 和 GitHub Releases。地图与外部经文仍需联网。所有改动仅在原 GTstudy 仓库，未改动 GROK。

构建和检查：先安装 requirements-build.txt，再运行 python build.py、python scripts/check_static.py、node scripts/check_references.cjs。三个站点105/105项资源与本地发布一致（2026-12-01），见 qa/v6-public-check.json。首页HTML从431637字节减至88088字节，减少79.6%；此为体积对比，不是帧率承诺。

---

## v5 与以前版本记录

# 比利时信条 · 20261201 · v5.0.0 · GTstudy

**主题—时间—版本：比利时信条—20261201—v5.0.0—GTstudy**

| 平台 | 本版公开入口 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261201-v5-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261201-v5-gtstudy.vercel.app/ |
| 原仓库 | https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy |

## v5 更新与来源

本版从原 GTstudy v4（bd67033）继续开发；没有复制 GROKstudy 的站点代码或内容。GROK 仓库未推送、未部署，本地准备改动已撤销，核对记录见 qa/grok-restoration.json。

- 20余个五视图图标记忆索引：图块、全题、结构、路径、词谱；支持键盘切换与聚焦阅读。同一组节点复用，不重复加载正文。
- 新增历史文化六次深读：告白、翻译、城市传播、教理安慰、蒙恩途径、终末责任。每项包含认信互证、三步流程和复述练习。
- 全站真实标题生成三级目录，可分级展开；右下角快捷导航改为默认可见的半透明单列。
- 扩展横向阅读空间；将版本、原文来源、阅读器说明移到页尾折叠区。保留规范文本原字、原标点和原文 HTML，不以样式修改文字。
- 保留 GTstudy v4 的八种笔记标记、批注、导入导出、地图多源选择、离线地图、五幕短片与2010版经文阅读卡片；动画遵循减少动画偏好。

## 检查与恢复

44组真实浏览器页面检查（11页 × 320/375/768/1440）无横向溢出；五种视图、聚焦、分级目录与指定版本经文卡片已实际点击检查。记录：qa/v5-browser.json。232个原文单元、37条解读和本地链接由静态检查核验。

上一版固定标签：v4.0.0-20261130。本版标签：v5.0.0-20261201。恢复时从对应标签建立分支，再按同样流程部署，避免覆盖历史。离线发布包保留在 releases/ 与 GitHub Releases；在线地图、外部经文仍需联网。

构建：先 `python -m pip install -r requirements-build.txt`，再 `python build.py`。检查：`python scripts/check_static.py`、`node scripts/check_references.cjs`。公开三站逐资源核验：96/96项与本地发布内容一致（2026-12-01）；记录：qa/v5-public-check.json。

不同域名的个人笔记不会自动迁移；请从旧站导出后在新站导入。GitHub Pages原地址保持不变。

---

## v4 及以前记录

# 比利时信条 · 20261130 · v4.0.0 · GTstudy

**主题—时间—版本：比利时信条—20261130—v4.0.0—GTstudy**

| 平台 | 本版公开入口 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261130-v4-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261130-v4-gtstudy.vercel.app/ |
| 原仓库 | https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy |

## v4 更新

- 新增 `connections.html`：五个历史现场、四组圣经与圣约联读、文化关系图、研读流程、30秒复述路径。地图、地名、史实和原创释义分开说明。
- 全站经文索引增加按需卡片。支持简繁体书名、逗号分节、连续章与跨章、单章书引用；按可见段落渐进扫描，避免一次改写整套阅读页。
- 经文卡片按需嵌入获授权的信望爱读经页，固定初始参数 `VERSION2=rcuv`，即《和合本修订版2010》（神版、繁体）。本站没有复制该译本数据库，不把普通和合本当作2010版，也不自动转换经文字形。第三方阅读器有自身布局、上下文和内部滚动，必须联网。
- 再点原索引或卡片标题、点击关闭按钮或在主页面按Esc可收起。手机卡片不越过屏幕边界。网络失败时保留指定版本原站入口。
- 原信经、信条中文全文及附经索引保持原样；阅读按钮在浏览器渐进添加，不改动232个规范文本单元。打印和复制仍使用规范文本。
- 动画只在可见区域运行，并尊重减少动画设置。沿用v3的五种底图、离线地理图和字幕短片；在线地图不保证所有网络可达。

## 验收与恢复

公开验收：三站90项资源全部与本地发布内容一致；2026-11-30完成，2026-12-01交付。记录见 `qa/v4-public-check.json`。

`qa/v4-browser.json`：Edge实际检查11页 × 4种实际视口（320/375/768/1440），44组页面无横向溢出；实际加载授权2010阅读器、经节切换和手机标题收起。
`qa/v4-reference-check.json`：解析与版本参数检查；`qa/static-check.json`：232单元、37条及本地链接完整性。

恢复上一版：`git switch -c restore-v3 v3.0.0-20261114`。本版恢复标签：`v4.0.0-20261130`。离线包见 Releases；外部地图与经文阅读器仍需联网。跨域迁移学习数据请从旧站导出再导入，数据不会自动跨域同步。

构建：`python build.py`；检查：`python scripts/check_static.py`、`node scripts/check_references.cjs`。

经文版权与可用范围说明：[信望爱](https://www.fhl.net/main/fhl/fhl8.html)；[2010译本说明](https://www.bible.com/versions/2625)。本版未宣称遍读CCI全站；已有155来源、232单元的2026-11-14核验记录保留。

---

## v3及以前发布记录

# 比利时信条 · belgic-confession-20261114-v3-GTstudy

**主题—时间—版本：比利时信条—20261114—v3.0.0—GTstudy**

| 平台 | v3 入口 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261114-v3-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261114-v3-gtstudy.vercel.app/ |

版本日期为 2026-11-14，交付验收于 2026-11-16。沿用已有仓库。GitHub Pages 路径保持稳定；Surge、Vercel 新入口含发布日期和版本。浏览器笔记按域名保存，换域名请先从旧站导出、到新站导入。

- 地图馆增加两张离线经纬度示意、五幕时间线与30秒字幕短片；五种在线底图按需加载，失败时尝试其他来源。卫星底图不代表实时拍摄；近期观测另可打开 NASA Worldview。
- 三经独立对读页比较五个维度，连到圣经神学、圣约神学和三份原文背诵页。原文与教学释义分开。
- 标记支持修改八种样式、写自己的理解、检索、筛选与分批回看。原笔记键兼容；视频不预加载，滚动进度不再逐帧重算布局宽度。
- 恢复：`git switch -c restore-v2 v2.0.0-20261024`；v3 发布标签 `v3.0.0-20261114`。`python build.py` 构建；`python scripts/check_static.py` 检查原文和链接。离线包见 Releases。
- `qa/v3-browser.json` 记录多尺寸和断网交互检查；`qa/v3-creed-source-check.json` 记录三经正文复核；`qa/v3-source-check.json` 记录全部155页、232个原文单元在线复核一致（忽略版面空白）。历史资料参照 URCNA 与 CCI 指定文本，未宣称已遍读 CCI 全站。

公开验收：三个公开站点共 75 项文件与入口全部核对通过，见 `qa/v3-public-check.json`。

---

## 历版文档（v2 与 v1）

# 比利时信条37条全景深读 · GTstudy

**主题—时间—版本：比利时信条—20261024—v2.0.0—GTstudy**

项目创建于2026-10-21，首版完成与发布于2026-10-22（Asia/Taipei）。仓库和域名保留创建日期`20261021`，以便稳定访问及持续更新；不因跨午夜改名。

## v2.0.0 · 2026-10-24 更新

- 新增 `atlas.html` 历史地图馆：六个历史场景、九城市定位、四个文化因素、因果流程与来源。
- 本地SVG关系示意始终可读；真实地图按需加载本地Leaflet 1.9.4，默认Esri街道图，可选卫星影像与OpenStreetMap备用。图层失败自动备用并提供外部地图入口；现代底图不代表历史疆界或实时直播。没有下载缓存地图瓦片。
- 右下角折叠导航提供前后、主页、历史地图、顶底和重点笔记。
- 八种文字标记：加粗、蓝字、玫红字、金底、绿底、实线、虚线、区块；刷新恢复、回到原段、删除、撤销及导入导出。跨历史场景定位会打开对应场景。
- 旧笔记继续使用原键；重点另存 `gtstudy-belgic-marks-v2`。旧备份仍可导入，统一备份包含重点。数据只存当前浏览器、当前站点，三个域名之间不自动同步，请使用备份迁移。
- 六份认信改为六个完整阅读页，入口 `reader.html`，兼容旧的 `?doc=` 链接。入口HTML从1,081,159字节降至约14KB；正文与附经完整保存，不承诺所有设备固定帧率。
- 动画仅对屏幕内装饰运行，尊重减少动画偏好，减轻模糊与滚动处理。保留真实内容高度，避免长页定位漂移。
- 本版恢复标签 `v2.0.0-20261024`；首版 `v1.0.0-20261022` 保留。域名沿用以保留同一来源的笔记数据。

## 公开站点

| 平台 | 地址 |
| --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/belgic-confession-20261021-v1-GTstudy/ |
| Surge | https://belgic-confession-20261021-v1-gtstudy.surge.sh/ |
| Vercel | https://belgic-confession-20261021-v1-gtstudy.vercel.app/ |
| 源码仓库 | https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy |

最终可访问性与部署标识记录在`deployment.json`、`qa/public-check.json`。域名采用小写，以符合主机名规范。

## 内容与阅读

- 全景：整本圣经的创造、堕落、应许、成全、教会、新创造。
- 全部37条：本质、因果、经文、圣约联结、真实处境、难点、应用、记忆句及认信互证。
- 历史时间线与六城市地图；现代地理轮廓和16世纪背景严格区分。
- 三项联合信条的结构、问题、用途、异同与互补，附普世信经的三一论、基督论联结。
- `reader.html`：三份普世信经及三项联合信条的完整指定中文译文，含遮盖背诵、打印、复制、设备朗读。
- 37张回忆卡、六组理解自测、学习进度、本地笔记和备份导入导出。
- 可隐藏目录、全文关键词筛选、明暗主题、字号切换、减少动画偏好与响应式阅读。

圣经是最高规范；原文与原创释义分开。不同欧陆改革宗联会存在的具体分歧不被掩盖；不把单一联会解释称为所有改革宗一致立场。

## 文本来源与核验范围

指定中文译文来自 https://ccifellowship.org 的《敬拜手册》2015版体系，版权归原出版委员会；不据此声称整个译本为公有领域。用户提供的同名PDF为参考输入，整本PDF未上传至仓库或网站。

`dist/originals.json`保存三经各1节、比利时37条、海德堡129问、多特63单元（59条正面教义、四组完整驳谬），共232单元。未将指定版本缺载的多特独立结语以其他译本补入。

`qa/source-baseline.json`复用本项目2026-10-21成功实时核验记录：155页、232单元相符。本版重新计算232段规范化文字摘要，与该记录全部相符，并检查232份保留HTML均实际进入阅读页。本次再次批量访问155页全部连接超时，另保存在`qa/source-recheck.json`；不将失败误称为文字变更或新的实时核验成功。三经、目录、比利时第1与36条及相关导言另作网页检索抽查。详见网站`source-report.html`。

网页与PDF存在少量排字及措辞差异，本站以保存的CCI网页中文译文为规范，保留标点、段号、上标与附经；不自动繁简转换或静默纠错。PDF当前输入245页，文件摘要记录在`qa/pdf-input-check.json`。

没有声称逐篇吸收CCI或其他参考网站的全部内容。具体已使用资料与继续阅读入口分开标示。地图使用公有领域Natural Earth数据；书卷插画是原创教学示意，不是历史手稿图像。

## 本地恢复与修改

本项目为静态网站，构建仅需Python 3标准库，无需安装前端依赖。

```sh
git clone https://github.com/07-Je-GT-Love-Personal-20260918/belgic-confession-20261021-v1-GTstudy.git
cd belgic-confession-20261021-v1-GTstudy
python build.py
python scripts/check_static.py
node --check dist/app.js
python -m http.server 8769 --directory dist
```

修改`research/articles-1-19.json`与`research/articles-20-37.json`更新释义，`research/overview.json`更新总论与历史；修改`build.py`更新页面结构；样式和交互分别在`dist/style.css`、`dist/app.js`。原文数据独立保存在`dist/originals.json`，不要用释义覆盖。

`scripts/prepare.py`、`verify_baseline.py`是首版整理的来源操作记录，依赖原始项目镜像，不是普通构建的前置步骤。PDF核对与网络原文检查分别另需pypdf／requests／beautifulsoup4，不影响离线重建。若要重新实时核验，运行`python scripts/source_check.py`，保留既有基线与新记录，不能用连接失败结果覆盖成功基线的含义。

## 持续部署

GitHub Pages由`.github/workflows/pages.yml`在main更新后重新构建、检查并发布。Vercel项目配置在`vercel.json`；Surge可用已登录的官方CLI发布：

```sh
npx --yes surge@0.44.6 ./dist belgic-confession-20261021-v1-gtstudy.surge.sh
vercel deploy --prod
```

CLI登录由操作者在本机完成；密码和令牌不在源码、文档或页面中保存。Pages自动更新，Surge/Vercel的首次发布与连接状态以`deployment.json`为准；不虚报未配置的自动化。

## 版本与回滚

| 版本 | 时间 | 说明 |
| --- | --- | --- |
| v2.0.0 | 2026-10-24 | 历史地图馆、地图备用、快捷导航、八种重点与分卷性能优化。 |
| v1.0.0 | 2026-10-22 | 首版：37条完整深读、六份认信阅读、历史地理、圣约与对照、背诵自测及三平台发布。 |

恢复首版使用标签`v1.0.0-20261022`。先保留当前工作，再创建恢复分支：

```sh
git switch -c restore-v1 v1.0.0-20261022
python build.py
python scripts/check_static.py
```

验证后按上述发布命令恢复线上内容。不要在未保存工作时使用破坏性重置；每次内容更新新增版本说明和标签，旧标签保留。

## 验证

`qa/static-check.json`记录37条与232段原文、重复ID和本地链接检查；`qa/browser-check.json`记录实际浏览器交互及不同屏宽结果；`qa/public-check.json`记录公开站点HTTP与文件摘要检查。朗读依赖设备中文语音，音色和支持情况由设备决定。笔记与进度仅存在当前浏览器，可手动导出；网站无账号、数据库或分析追踪。

首版发布验收：三个公开站点27项资源全部返回HTTP 200，且仅忽略跨平台换行后与本地发布文件一致。Vercel指定域名已登记为项目域名并验证，保留预览部署访问保护。Vercel Git自动连接未成功，更新可使用已登录CLI；GitHub Pages自动部署已成功。离线包见Releases。


v2发布验收：三个公开站点60项资源均与本地一致（只忽略换行差异）。GitHub Pages样式文件的Python连接超时，改用公开HTTPS及页面实际版本查询参数复核通过；记录保留在qa/public-check.json。历史地图馆实际显示、街道/卫星/OSM图层、重点保存与定位均已浏览器检查。


### v8 发布验收（2026-12-04）

三个站点126/126项公开资源核对通过。17页在320、375、768、1440宽度共68组布局检查无横向溢出，逐条展开、筛选、目录及回忆卡交互通过。上线版首页与第23条深链接已在浏览器复核。版本标签：`v8.0.0-20261204`；上一版恢复标签：`v7.0.0-20261202`。详细记录见 `qa/v8-release-notes.md`。
