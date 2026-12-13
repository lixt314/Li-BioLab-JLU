#!/usr/bin/env python3
"""Build a dependency-free academic website for the existing GitHub Pages URL.

Usage: python scripts/build_academic_site.py
The generated pages in the repository root are ready for branch-based Pages.
The dist/ copy is for local preview and a clean downloadable deployment bundle.
"""
from pathlib import Path
from html import escape
import json
import shutil
import re

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_URL = 'https://lixt314.github.io/Li-BioLab-JLU/'
PAPERS = json.loads((ROOT / 'assets/data/publications.json').read_text(encoding='utf-8'))
PAPER_MAP = {p['id']: p for p in PAPERS}
SCHOLAR = 'https://scholar.google.com/citations?hl=en&user=Il0-1BUAAAAJ&view_op=list_works&sortby=pubdate'
ORCID = 'https://orcid.org/0000-0002-8716-9823'
GITHUB = 'https://github.com/lixt314'
DESCRIPTION = 'Xiangtao Li’s research group develops interpretable AI for single-cell and spatial multiomics, epigenomic regulation, 3D genomes, and RNA–protein interactions.'

def t(en, zh, tag='span', attrs=''):
    return f'<{tag} data-en="{escape(en, quote=True)}" data-zh="{escape(zh, quote=True)}"{(" " + attrs) if attrs else ""}>{escape(en)}</{tag}>'

def external(url, label, zh=None, cls=''):
    attr = f'href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer"' + (f' class="{cls}"' if cls else '')
    return t(label, zh, 'a', attr) if zh else f'<a {attr}>{escape(label)}</a>'

def nav_link(url, en, zh, current=False):
    return t(en, zh, 'a', f'href="{url}"' + (' aria-current="page"' if current else ''))

def layout(content, title_en, title_zh, path='', current=''):
    base = '../' if '/' in path.strip('/') or path.endswith('/') else './'
    if not path: base = './'
    canonical = PUBLIC_URL + path
    full_en = title_en + ' | Xiangtao Li · Li Lab' if title_en else 'Xiangtao Li · Li Lab | Computational Biology & AI'
    full_zh = title_zh + ' | 李向涛课题组' if title_zh else '李向涛课题组 | 计算生物学与人工智能'
    nav = ''.join([nav_link(base+'#research', 'Research', '研究方向', current=='research'),nav_link(base+'publications_Xiangtao/', 'Publications', '学术论文', current=='publications'),nav_link(base+'#about', 'About', '关于我们', current=='about'),nav_link(base+'contact/', 'Contact', '联系我们', current=='contact')])
    schema = json.dumps({'@context':'https://schema.org','@type':'Person','name':'Xiangtao Li','alternateName':'李向涛','url':PUBLIC_URL,'jobTitle':'Professor','email':'lixt314@jlu.edu.cn','affiliation':[{'@type':'CollegeOrUniversity','name':'Northeast Normal University'},{'@type':'CollegeOrUniversity','name':'Jilin University'}],'sameAs':[SCHOLAR,ORCID,GITHUB]},ensure_ascii=False)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(DESCRIPTION,quote=True)}">
  <meta name="theme-color" content="#183a38">
  <title>{escape(full_en)}</title>
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(full_en,quote=True)}">
  <meta property="og:description" content="{escape(DESCRIPTION,quote=True)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{PUBLIC_URL}assets/visuals/research-overview.svg">
  <link rel="icon" type="image/svg+xml" href="{base}assets/visuals/favicon.svg">
  <link rel="stylesheet" href="{base}assets/css/academic.css">
  <script defer src="{base}assets/js/academic.js"></script>
  <script type="application/ld+json">{schema}</script>
</head>
<body data-title-en="{escape(full_en,quote=True)}" data-title-zh="{escape(full_zh,quote=True)}">
{t('Skip to content','跳转到正文','a','class="skip-link" href="#main"')}
<header class="site-header"><div class="container header-inner">
  <a class="brand" href="{base}" aria-label="Li Lab home"><span class="brand-mark" aria-hidden="true">L</span><span><span class="brand-name">LI LAB</span>{t('Computational Biology & AI','计算生物学与人工智能','span','class="brand-desc"')}</span></a>
  <div class="nav-wrap"><nav class="main-nav" id="main-nav" aria-label="Main navigation">{nav}</nav><button type="button" class="language-toggle" data-language-toggle aria-label="切换到中文">中文</button><button type="button" class="menu-toggle" data-menu-toggle aria-label="Toggle navigation" aria-expanded="false" aria-controls="main-nav"><span></span><span></span></button></div>
</div></header>
<main id="main">{content}</main>
<footer class="site-footer"><div class="container footer-inner"><div>© 2026 Xiangtao Li · 李向涛<br>{t('Computational Biology & Artificial Intelligence','计算生物学与人工智能')}</div><nav class="footer-links" aria-label="Footer">{nav_link(base+'Professional/','Academic service','学术服务')}{nav_link(base+'Link/','Resources','学术资源')}{external(GITHUB,'GitHub')}</nav></div></footer>
</body></html>'''

ICONS = {
 'single-cell':'<circle cx="13" cy="14" r="5"/><circle cx="31" cy="12" r="4"/><circle cx="25" cy="31" r="6"/><path d="m17 15 10-2m-12 5 7 9m6-11-2 9"/>',
 'spatial':'<path d="M6 13 19 5l18 6 3 17-11 11L9 33Z"/><circle cx="15" cy="16" r="3"/><circle cx="28" cy="14" r="3"/><circle cx="23" cy="27" r="3"/><circle cx="34" cy="25" r="2"/><circle cx="12" cy="28" r="2"/>',
 'epigenomics':'<path d="M4 33c5-28 12-28 13-7s9 15 10-7 13-12 10 12M5 31c10 13 17-17 22-14s10 20 13 16"/><circle cx="16" cy="28" r="2"/><circle cx="29" cy="28" r="2"/>',
 'rna':'<path d="M8 38 16 30V17c-13-17 24-21 13-1v14l7 8M16 20h12m-12 5h12"/><path d="M26 6c9-8 20 5 10 12" stroke="#a46740"/>'}

DIRECTIONS = [
 {'id':'single-cell','en':'Single-cell multiomics & cell states','zh':'单细胞多组学与细胞状态','question_en':'How do distinct molecular layers define a cell’s state?','question_zh':'不同分子层面的信息，如何共同定义细胞状态？','en_text':'We integrate transcriptomic, chromatin accessibility and protein measurements to resolve cellular heterogeneity. Our methods distinguish shared and modality-specific signals in development and disease.','zh_text':'整合转录、染色质可及性与蛋白等分子信息，解析细胞异质性。我们关注跨模态共有信号与特异信号的区分，以及发育和疾病过程中细胞状态的变化。','methods':['OmiDos','scMAGCA','scMGCA']},
 {'id':'spatial','en':'Spatial omics & tissue organization','zh':'空间组学与组织结构','question_en':'Where do molecular processes shape tissue function?','question_zh':'关键分子过程发生在哪里，如何联系组织功能？','en_text':'We place molecular variation in its tissue context. Our spatial methods and atlas resources localize rare disease-associated populations and characterize biological change across space and time.','zh_text':'将分子变化放回组织的空间环境，研究细胞状态与组织结构之间的联系。我们发展空间分析方法和图谱资源，定位疾病相关稀有细胞群，解析生物过程的时空变化。','methods':['GARDEN','stDCL','4D-atlas']},
 {'id':'epigenomics','en':'Epigenomic regulation & 3D genomes','zh':'表观遗传调控与三维基因组','question_en':'How does chromatin organization regulate cell identity?','question_zh':'染色质的开放状态与三维组织如何参与细胞调控？','en_text':'We study gene regulation through chromatin accessibility and spatial genome organization. Our models extract information from sparse single-cell epigenomic and Hi-C data to characterize regulatory elements and chromatin architecture.','zh_text':'从染色质可及性与基因组的空间组织中研究基因调控。针对稀疏的单细胞表观组和 Hi-C 数据发展计算模型，解析调控元件与细胞特异性的染色质结构。','methods':['scAGDE','DeepNanoHi-C','scCAFE']},
 {'id':'rna','en':'RNA regulation & molecular recognition','zh':'RNA 调控与分子识别','question_en':'How do RNA sequence and structure guide protein recognition?','question_zh':'RNA 序列、结构与细胞环境如何共同影响蛋白识别？','en_text':'We investigate RNA–protein interactions and post-transcriptional regulation. Interpretable sequence models connect recognition motifs, cellular context and the potential functional effects of genetic variation.','zh_text':'研究 RNA–蛋白质互作与转录后调控。通过可解释的序列模型，关联分子识别基序、细胞环境与遗传变异的潜在功能影响。','methods':['BRIDGE','HDRNet','3UTRBERT']},
]

def direction_cards(base='./'):
    cards=[]
    for d in DIRECTIONS:
        methods=[]
        for method in d['methods']:
            paper = next((p for p in PAPERS if p['method'].lower()==method.lower()),None)
            url = base+'publications_Xiangtao/#'+paper['id'] if paper else base+'publications_Xiangtao/?area='+d['id']
            methods.append(f'<a href="{url}">{escape(method)}</a>')
        cards.append(f'''<article class="research-card" id="{d['id']}"><div class="research-top"><svg class="research-icon" viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{ICONS[d['id']]}</svg>{t(d['en'],d['zh'],'h3')}</div>{t(d['question_en'],d['question_zh'],'p','class="research-question"')}{t(d['en_text'],d['zh_text'],'p')}<div class="research-methods">{''.join(methods)}</div></article>''')
    return '<div class="research-grid">'+''.join(cards)+'</div>'

def selected_papers():
    rows=[]
    chosen=['garden','omidos','scmagca','bridge','scagde','deepnanohic']
    featured=[PAPER_MAP[x] for x in chosen if x in PAPER_MAP]
    for p in PAPERS:
        if p['featured'] and p not in featured: featured.append(p)
    for p in featured:
        rows.append(f'''<article class="selected-paper"><div class="paper-meta"><strong>{escape(p['method'])}</strong><span class="venue">{escape(p['venue'])} · {p['year']}</span></div><div class="paper-main"><h3>{external(p['url'],p['title'])}</h3>{t(p['summary_en'],p['summary_zh'],'p')}</div><div class="paper-action">{external(p['url'],'Paper','阅读论文','text-link')}</div></article>''')
    return '<div class="selected-list">'+''.join(rows)+'</div>'

def admissions():
    return f'''<aside class="admissions">{t('Prospective students','研究生招生','p','class="eyebrow"')}{t('September 2027 entry','2027 年 9 月入学','h3')}<dl class="admissions-status"><div>{t('PhD','博士生','dt')}{t('Places filled','名额已满','dd')}</div><div>{t('Master’s','硕士生','dt')}{t('Recommendation-track places available','仍有推免名额','dd')}</div></dl>{t('Interested applicants are welcome to email a CV and a brief description of their research interests. Please contact us for the latest availability.','有意申请的同学，请通过邮件发送个人简历与简要研究兴趣。具体招生安排及最新名额请邮件联系确认。','p')}</aside>'''

def resources(base='./'):
    return f'''<div class="resources"><article class="resource"><h3>4D-atlas</h3>{t('A collaborative resource for exploring spatiotemporal transcriptomics across development, regeneration and disease.','汇集发育、再生与疾病时空转录组数据的合作图谱资源。','p')}{external('https://bio-bigdata.hrbmu.edu.cn/4D-Atlas','Explore the atlas','访问图谱','text-link')}</article><article class="resource"><h3>scSuperAnnotator</h3>{t('A web platform for comparing and visualizing automated cell annotation methods for single-cell RNA-seq.','用于比较与可视化单细胞转录组自动细胞注释方法的在线平台。','p')}{external('https://doi.org/10.1093/nar/gkaf1470','Read resource paper','阅读资源论文','text-link')}</article><article class="resource"><h3>{t('Research code','研究代码')}</h3>{t('Explore computational tools and project repositories accompanying our research.','浏览团队的计算方法、研究工具及相关项目代码。','p')}{external(GITHUB+'?tab=repositories','Browse GitHub repositories','浏览 GitHub 仓库','text-link')}</article></div>'''

def home():
    return f'''
<section class="hero"><div class="container hero-grid"><div class="hero-copy">{t('Xiangtao Li · Computational biology','李向涛课题组 · 计算生物学','p','class="eyebrow"')}<h1>{t('Interpretable AI for','以可解释人工智能，')} <em>{t('biological discovery.','理解生命调控。')}</em></h1>{t('We develop computational methods to understand how molecular regulation shapes cell states and tissue organization. Our research connects single-cell and spatial multiomics, chromatin architecture, and RNA–protein interactions.','我们发展可解释的人工智能方法，研究分子调控如何塑造细胞状态与组织结构，连接单细胞与空间多组学、染色质空间组织以及 RNA–蛋白质互作。','p')}<div class="actions">{nav_link('#research','Explore our research','探索研究方向') .replace('<a ','<a class="button" ',1)}{nav_link('./publications_Xiangtao/','View publications','查看学术论文').replace('<a ','<a class="button secondary" ',1)}</div></div><figure class="hero-figure"><img src="./assets/visuals/research-overview.svg" width="640" height="560" alt="Conceptual illustration connecting cell states, tissue organization, chromatin architecture and RNA recognition."></figure></div></section>
<div class="identity-strip"><div class="container identity-inner"><div><div class="identity-name"><strong>Xiangtao Li</strong><span>李向涛</span></div>{t('Northeast Normal University · Jilin University','东北师范大学 · 吉林大学','div','class="identity-affiliation"')}</div><div class="academic-links">{external(SCHOLAR,'Google Scholar')}{external(ORCID,'ORCID')}{external(GITHUB,'GitHub')}</div></div></div>
<section class="section" id="research"><div class="container"><div class="section-heading"><div>{t('Research program','研究方向','p','class="eyebrow"')}{t('Biological regulation,\nacross scales.','跨尺度解析生命调控','h2')}</div>{t('Four connected directions. A common goal: extracting biological insight from complex molecular measurements.','围绕四个相互联系的科学方向，从复杂分子观测中提取可解释的生物学规律。','p','class="section-intro"')}</div>{direction_cards()}</div></section>
<section class="section selected-section" id="publications"><div class="container"><div class="section-heading"><div>{t('Selected publications','代表性成果','p','class="eyebrow"')}{t('Recent & selected work','近期与代表性研究','h2')}</div>{nav_link('./publications_Xiangtao/','Browse publications','浏览论文目录').replace('<a ','<a class="text-link" ',1)}</div>{selected_papers()}</div></section>
<section class="section" id="resources"><div class="container"><div class="section-heading"><div>{t('Tools & resources','研究工具与资源','p','class="eyebrow"')}{t('Resources for discovery','面向研究的开放资源','h2')}</div></div>{resources()}</div></section>
<section class="section about-section" id="about"><div class="container about-grid"><div>{t('Principal investigator','课题组负责人','p','class="eyebrow"')}<h2>Xiangtao Li <span class="about-name-cn">李向涛</span></h2>{t('Professor · Computational Biology & Artificial Intelligence','教授 · 计算生物学与人工智能','p','class="about-role"')}{t('My research lies at the intersection of artificial intelligence and computational biology. I develop interpretable learning methods to investigate cellular heterogeneity, gene regulation and tissue organization, with an emphasis on connecting computational predictions to biological questions.','我的研究处于人工智能与计算生物学的交叉领域，致力于发展可解释的学习方法，解析细胞异质性、基因调控与组织结构，并将计算预测与具体生物学问题相联系。','p','class="about-bio"')}{nav_link('./cv/','Biography & academic background','个人简介与学术经历').replace('<a ','<a class="text-link" ',1)}</div><div><div class="affiliations"><div class="affiliation">{t('Dean','院长','p','class="role"')}{t('Northeast Normal University','东北师范大学','h3')}{t('School of Information Science and Technology','信息科学与技术学院','p')}</div><div class="affiliation">{t('Professor','教授','p','class="role"')}{t('Jilin University','吉林大学','h3')}{t('School of Artificial Intelligence','人工智能学院','p')}</div><div class="affiliation">{t('Editorial service','期刊编委','p','class="role"')}<ul class="editorial"><li>Genome Biology</li><li>Communications Biology</li><li>BMC Biology</li></ul></div></div></div></div></section>
<section class="section" id="contact"><div class="container contact-grid"><div>{t('Contact & opportunities','学术交流与招生','p','class="eyebrow"')}{t('Let’s explore biological\nquestions together.','共同探索生命科学问题','h2')}<a class="email-link" href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a>{t('We welcome research discussions and enquiries from students interested in computational biology, bioinformatics and interpretable machine learning.','欢迎围绕计算生物学、生物信息学与可解释机器学习开展学术交流，也欢迎有志于交叉研究的同学来信咨询。','p','class="contact-copy"')}{nav_link('./contact/','Contact information','完整联系方式').replace('<a ','<a class="text-link" ',1)}</div>{admissions()}</div></section>'''

def page_hero(eyebrow_en,eyebrow_zh,title_en,title_zh,intro_en,intro_zh,actions=''):
    return f'<section class="page-hero"><div class="container">{t(eyebrow_en,eyebrow_zh,"p","class=\"eyebrow\"")}{t(title_en,title_zh,"h1")}{t(intro_en,intro_zh,"p","class=\"lede\"")}{actions}</div></section>'

def publications_page():
    title=page_hero('Research output','学术成果','Publications','学术论文','A curated bibliography spanning single-cell and spatial omics, genome regulation, RNA biology and computational methods.','涵盖单细胞与空间组学、基因组调控、RNA 生物学及计算方法的论文目录。',f'<div class="actions">{external(SCHOLAR,"Full profile on Google Scholar","Google Scholar 完整主页","text-link")}{external(ORCID,"ORCID","ORCID","text-link")}</div>')
    years=sorted({p['year'] for p in PAPERS},reverse=True)
    options=t('All years','全部年份','option','value="all"')+''.join(f'<option value="{y}">{y}</option>' for y in years)
    areas=[('all','All research','全部方向'),('single-cell','Single-cell multiomics','单细胞多组学'),('spatial','Spatial omics','空间组学'),('epigenomics','Epigenomics & 3D genomes','表观遗传与三维基因组'),('rna','RNA regulation','RNA 调控'),('ai','AI & other applications','AI 与其他应用')]
    chips=''.join(t(en,zh,'button',f'type="button" class="filter-chip" data-area-filter="{key}" aria-pressed="{str(key=="all").lower()}"') for key,en,zh in areas)
    rows=[]
    for p in sorted(PAPERS,key=lambda p:-p['year']):
        authors=escape(p['authors'])
        authors=re.sub(r'X\. Li(\*?)',r'<strong>X. Li\1</strong>',authors)
        search=escape(' '.join([p['title'],p['authors'],p['venue'],p['method'],str(p['year']),p['area']]).lower(),quote=True)
        paper_link=external(p['url'],'Read paper' if p['doi'] else 'Find paper','阅读论文' if p['doi'] else '检索论文','publication-link')
        method=f'<span class="method-tag">{escape(p["method"])}</span>' if p['method'] else ''
        rows.append(f'<article class="publication" id="{p["id"]}" data-area="{p["area"]}" data-year="{p["year"]}" data-search="{search}"><div class="publication-year">{p["year"]}</div><div><h2>{external(p["url"],p["title"])}</h2><p class="authors">{authors}</p><div class="publication-details"><span class="publication-venue">{escape(p["venue"])}</span>{method}{paper_link}</div></div></article>')
    return title+f'''<section class="page-content"><div class="container"><div class="filters"><div class="filter-top"><div>{t('Search publications','检索论文','label','for="publication-search" class="field-label"')}<input class="search-field" id="publication-search" type="search" autocomplete="off" placeholder="Title, method, author or journal" data-placeholder-en="Title, method, author or journal" data-placeholder-zh="论文题目、方法、作者或期刊"></div><div>{t('Publication year','发表年份','label','for="publication-year" class="field-label"')}<select class="year-select" id="publication-year">{options}</select></div></div><div class="filter-chips" role="group" aria-label="Research area filters">{chips}</div></div><div class="results-line"><p><span data-result-count aria-live="polite">Showing {len(PAPERS)} publications</span><br>{t('* Corresponding author. Full publication record on Google Scholar.','* 通讯作者。完整发表记录请见 Google Scholar。')}</p>{t('Clear filters','清除筛选','button','type="button" class="reset-filters" data-reset-filters')}</div><div class="publication-list">{''.join(rows)}</div>{t('No publications match these filters. Try another keyword or clear the filters.','没有符合当前条件的论文，请更换关键词或清除筛选。','p','class="no-results" data-no-results hidden')}<noscript><p class="note">All publications are listed below. Search and filters require JavaScript.</p></noscript></div></section>'''

def biography_page():
    intro=page_hero('Principal investigator','课题组负责人','Xiangtao Li · 李向涛','李向涛 · Xiangtao Li','Professor working at the intersection of artificial intelligence and computational biology.','从事人工智能与计算生物学交叉研究。')
    milestones=[('2020–present','Professor & Principal Investigator','教授、课题组负责人','Jilin University','吉林大学'),('2017–2019','Senior Research Associate','高级研究助理','City University of Hong Kong','香港城市大学'),('2015–2016','Academic Visitor','访问学者','University of Surrey, United Kingdom','英国萨里大学'),('2015','Ph.D. in Computer Science','计算机科学博士','Northeast Normal University','东北师范大学'),('2012','M.Eng. in Computer Science','计算机科学硕士','Northeast Normal University','东北师范大学')]
    timeline=''.join(f'<li><time>{year}</time><div>{t(en,zh,"strong")}{t(inst,instzh)}</div></li>' for year,en,zh,inst,instzh in milestones)
    return intro+f'''<section class="page-content"><div class="container reading-layout"><aside class="page-aside"><strong>Xiangtao Li 李向涛</strong>{t('Changchun, China','中国 · 长春')}<a href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a>{external(SCHOLAR,'Google Scholar')}{external(ORCID,'ORCID')}</aside><div class="prose">{t('Current appointments','现任职务','h2')}<p>{t('Dean, School of Information Science and Technology, Northeast Normal University.','东北师范大学信息科学与技术学院院长。')}<br>{t('Professor, School of Artificial Intelligence, Jilin University.','吉林大学人工智能学院教授。')}</p>{t('Research','研究工作','h2')}{t('I develop computational methods for understanding molecular regulation across cellular and tissue scales. My group studies single-cell and spatial multiomics, epigenomic regulation and three-dimensional genomes, and RNA–protein interactions. Interpretable machine learning provides a common methodological foundation for connecting these measurements to biological questions.','围绕细胞与组织尺度的分子调控问题，发展计算分析方法。课题组主要研究单细胞与空间多组学、表观遗传调控与三维基因组，以及 RNA–蛋白质互作，以可解释机器学习为方法基础，连接分子观测与生物学问题。','p')}{t('Education & academic experience','教育与学术经历','h2')}<ol class="timeline">{timeline}</ol>{t('Selected honors','主要荣誉','h2')}<ul><li>{t('National high-level young talent program','国家级高层次青年人才计划')}</li><li>{t('MIT Technology Review China: Innovators in Intelligent Computing','MIT Technology Review 中国智能计算科技创新人物')}</li><li>{t('Jilin Provincial Innovative and Top-notch Talent','吉林省创新拔尖人才')}</li><li>{t('World’s Top 2% Scientists, 2020–2024','全球前 2% 顶尖科学家榜单（2020–2024）')}</li></ul>{t('Academic service','学术服务','h2')}<p>{t('Editorial board member of Genome Biology, Communications Biology and BMC Biology.','担任 Genome Biology、Communications Biology 和 BMC Biology 期刊编委。')}</p>{nav_link('../Professional/','View academic service','查看学术服务').replace('<a ','<a class="text-link" ',1)}</div></div></section>'''

def service_page():
    journals=['Nature Computational Science','Nature Communications','PNAS','American Journal of Human Genetics','Cell Genomics','Cell Reports Methods','Cell Reports Physical Science','Genome Biology','Bioinformatics','Briefings in Bioinformatics','PLOS Computational Biology','IEEE Transactions on Evolutionary Computation','IEEE Transactions on Engineering Management','IEEE Transactions on Vehicular Technology']
    return page_hero('Community','学术共同体','Academic service','学术服务','Editorial and peer-review contributions to computational biology and artificial intelligence.','参与计算生物学与人工智能领域的期刊编辑及同行评议工作。')+f'''<section class="page-content"><div class="container reading-layout"><aside class="page-aside"><strong>Xiangtao Li 李向涛</strong>{nav_link('../cv/','Academic biography','个人简介')}{nav_link('../publications_Xiangtao/','Publications','学术论文')}</aside><div class="prose">{t('Editorial boards','期刊编委','h2')}<ul class="service-list"><li>Genome Biology</li><li>Communications Biology</li><li>BMC Biology</li></ul>{t('Selected reviewing service','主要审稿服务','h2')}<ul class="service-list">{''.join('<li>'+j+'</li>' for j in journals)}</ul></div></div></section>'''

def contact_page():
    return page_hero('Get in touch','联系课题组','Contact & opportunities','学术联系与招生','For research discussions, collaboration enquiries and prospective student applications.','欢迎学术交流、合作咨询与研究生申请。')+f'''<section class="section"><div class="container contact-grid"><div class="contact-details"><div class="contact-detail">{t('Email','电子邮箱','h3')}<a class="email-link" href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a><p>{t('Preferred contact address','首选联系邮箱')}</p></div><div class="contact-detail">{t('Additional email addresses','其他联系邮箱','h3')}<a href="mailto:lixt314@nenu.edu.cn">lixt314@nenu.edu.cn</a><br><a href="mailto:lixt314@gmail.com">lixt314@gmail.com</a></div><div class="contact-detail">{t('Affiliations','所在单位','h3')}<p>{t('School of Information Science and Technology, Northeast Normal University','东北师范大学信息科学与技术学院')}<br>{t('School of Artificial Intelligence, Jilin University','吉林大学人工智能学院')}<br>{t('Changchun, China','中国 · 长春')}</p></div><div class="academic-links">{external(SCHOLAR,'Google Scholar')}{external(ORCID,'ORCID')}{external(GITHUB,'GitHub')}</div></div>{admissions()}</div></section>'''

def resources_page():
    return page_hero('Open science','开放研究','Tools & resources','工具与学术资源','Research software, data resources and academic profiles.','研究软件、数据资源与学术主页。')+f'<section class="section"><div class="container">{resources("../")}<div class="actions" style="margin-top:45px">{external(SCHOLAR,"Google Scholar","Google Scholar","text-link")}{external(ORCID,"ORCID","ORCID","text-link")}</div></div></section>'

def redirect(target,title):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url={target}"><title>{title} | Xiangtao Li</title><link rel="canonical" href="{PUBLIC_URL+target.replace("../","").replace("./","")}"></head><body><p>This page has moved. <a href="{target}">Continue to {title}</a>.</p></body></html>'

def main():
    pages={
        'index.html':layout(home(),'',''),
        'publications_Xiangtao/index.html':layout(publications_page(),'Publications','学术论文','publications_Xiangtao/','publications'),
        'cv/index.html':layout(biography_page(),'Biography','个人简介','cv/','about'),
        'Professional/index.html':layout(service_page(),'Academic service','学术服务','Professional/'),
        'contact/index.html':layout(contact_page(),'Contact','联系我们','contact/','contact'),
        'Link/index.html':layout(resources_page(),'Resources','学术资源','Link/'),
        'research/index.html':layout(page_hero('Research program','研究方向','Biological regulation across scales','跨尺度解析生命调控','Four connected research directions, supported by interpretable artificial intelligence.','以可解释人工智能为方法基础，围绕四个相互联系的方向开展研究。')+'<section class="section"><div class="container">'+direction_cards('../')+'</div></section>','Research','研究方向','research/','research'),
        'about/index.html':redirect('../','the homepage'),
        'about.html':redirect('./','the homepage'),
        'resume/index.html':redirect('../cv/','the biography'),
        'publications/index.html':redirect('../publications_Xiangtao/','publications'),
    }
    error=page_hero('Page not found','页面未找到','This page has moved.','这个页面已迁移。','Explore the research, publications and contact information on the current website.','请通过导航浏览研究方向、学术论文及联系方式。',f'<div class="actions">{nav_link(PUBLIC_URL,"Return to the homepage","返回首页").replace("<a ","<a class=\"button\" ",1)}</div>')
    pages['404.html']=layout(error,'Page not found','页面未找到','404.html').replace('href="./','href="/Li-BioLab-JLU/').replace('src="./','src="/Li-BioLab-JLU/')
    for name,html in pages.items():
        dest=ROOT/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
    (ROOT/'.nojekyll').touch()
    favicon='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#183a38"/><path d="M20 14h7v34h21v6H20Z" fill="#f0f6f4"/></svg>'
    (ROOT/'assets/visuals/favicon.svg').write_text(favicon)
    sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+PUBLIC_URL+path+'</loc></url>' for path in ['', 'research/','publications_Xiangtao/','cv/','Professional/','contact/','Link/'])+'</urlset>'
    (ROOT/'sitemap.xml').write_text(sitemap)
    dist=ROOT/'dist'
    if dist.exists(): shutil.rmtree(dist)
    dist.mkdir()
    for name in list(pages)+['.nojekyll','sitemap.xml']:
        target=dist/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,target)
    for name in ['assets/css/academic.css','assets/js/academic.js','assets/data/publications.json','assets/visuals/research-overview.svg','assets/visuals/favicon.svg']:
        target=dist/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,target)
    print(f'Built {len(pages)} HTML pages, {len(PAPERS)} publications; preview output: {dist}')

if __name__=='__main__':main()
