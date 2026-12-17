#!/usr/bin/env python3
"""Build a dependency-free academic website for the existing GitHub Pages URL.

Usage: python scripts/build_academic_site.py
The generated pages in the repository root are ready for branch-based Pages.
The dist/ copy is for local preview and a clean downloadable deployment bundle.
"""
from pathlib import Path
from html import escape
from datetime import date
import json
import shutil
import re

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_URL = 'https://lixt314.github.io/Li-BioLab-JLU/'
ASSET_VERSION = '20261213-research-program'
PAPERS = json.loads((ROOT / 'assets/data/publications.json').read_text(encoding='utf-8'))
PAPER_MAP = {p['id']: p for p in PAPERS}
RESEARCH = json.loads((ROOT / 'assets/data/research.json').read_text(encoding='utf-8'))
MEMBERS = json.loads((ROOT / 'assets/data/members.json').read_text(encoding='utf-8'))
NEWS = json.loads((ROOT / 'assets/data/news.json').read_text(encoding='utf-8'))
SCHOLAR = 'https://scholar.google.com/citations?hl=en&user=Il0-1BUAAAAJ&view_op=list_works&sortby=pubdate'
ORCID = 'https://orcid.org/0000-0002-8716-9823'
GITHUB = 'https://github.com/lixt314'
RESEARCH_CODE = 'https://github.com/CodeBio-JLU'
VISITOR_STATS_URL = 'https://www.stats4u.net/live/1260777466'
VISITOR_MAP_URL = 'https://www.stats4u.net/c/1260777466-4507.png?p=%2FLi-BioLab-JLU%2F'
DESCRIPTION = 'Decoding cell function with AI. Xiangtao Li’s group at Jilin University studies cell states, tissue organization, chromatin regulation and RNA–protein recognition.'

def t(en, tag='span', attrs=''):
    return f'<{tag}{(" " + attrs) if attrs else ""}>{escape(en)}</{tag}>'

def external(url, label, cls=''):
    attr = f'href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer"' + (f' class="{cls}"' if cls else '')
    return f'<a {attr}>{escape(label)}</a>'

def nav_link(url, en, current=False):
    return t(en, 'a', f'href="{url}"' + (' aria-current="page"' if current else ''))

def visitor_statistics():
    return f'''<figure class="visitor-widget">
  <a class="visitor-map" href="{VISITOR_STATS_URL}" target="_blank" rel="noopener noreferrer" aria-label="View homepage visitor statistics"><img src="{VISITOR_MAP_URL}" alt="Homepage visitor locations and today's recorded visits" width="520" height="283" loading="eager" decoding="async" referrerpolicy="strict-origin-when-cross-origin"></a>
  <figcaption>{external(VISITOR_STATS_URL,'Visitor statistics')}<span aria-hidden="true"> · </span>{external('https://www.stats4u.net/en/privacy','Privacy')}</figcaption>
</figure>'''

def layout(content, title_en, path='', current='', description=DESCRIPTION, person=None):
    depth = len(Path(path).parts) if path.endswith('/') else max(0, len(Path(path).parts)-1)
    base = '../' * depth or './'
    canonical = PUBLIC_URL + path
    css_version = '20261217-news' if not path else ASSET_VERSION
    full_en = title_en + ' | Xiangtao Li · Li Lab' if title_en else 'Li Lab · Jilin University | Decoding Cell Function with AI'
    nav = ''.join([nav_link(base+'research/', 'Research', current=='research'),nav_link(base+'publications_Xiangtao/', 'Publications', current=='publications'),nav_link(base+'group/', 'Group', current=='group'),nav_link(base+'cv/', 'About', current=='about'),nav_link(base+'contact/', 'Contact', current=='contact')])
    schema = json.dumps({'@context':'https://schema.org','@type':'Person','name':'Xiangtao Li','url':PUBLIC_URL,'jobTitle':'Professor','email':'lixt314@jlu.edu.cn','affiliation':[{'@type':'CollegeOrUniversity','name':'Jilin University'},{'@type':'CollegeOrUniversity','name':'Northeast Normal University'}],'sameAs':[SCHOLAR,ORCID,GITHUB]},ensure_ascii=False)
    if person:
        schema = json.dumps({'@context':'https://schema.org','@type':'Person','name':person['name'],'url':canonical,'description':person['focus']},ensure_ascii=False)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description,quote=True)}">
  <meta name="theme-color" content="#183a38">
  <title>{escape(full_en)}</title>
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(full_en,quote=True)}">
  <meta property="og:description" content="{escape(description,quote=True)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{PUBLIC_URL}assets/visuals/research-overview.svg">
  <link rel="icon" type="image/svg+xml" href="{base}assets/visuals/favicon.svg">
  <link rel="stylesheet" href="{base}assets/css/academic.css?v={css_version}">
  <script defer src="{base}assets/js/academic.js?v={ASSET_VERSION}"></script>
  <script type="application/ld+json">{schema}</script>
</head>
<body>
{t('Skip to content','a','class="skip-link" href="#main"')}
<header class="site-header"><div class="container header-inner">
  <a class="brand" href="{base}" aria-label="Li Lab home"><span class="brand-mark" aria-hidden="true">L</span><span><span class="brand-name">LI LAB</span>{t('Jilin University · Computational Biology & AI','span','class="brand-desc"')}</span></a>
  <div class="nav-wrap"><nav class="main-nav" id="main-nav" aria-label="Main navigation">{nav}</nav><button type="button" class="menu-toggle" data-menu-toggle aria-label="Toggle navigation" aria-expanded="false" aria-controls="main-nav"><span></span><span></span></button></div>
</div></header>
<main id="main"{' class="home-main"' if not path else ''}>{content}</main>
<footer class="site-footer"><div class="container footer-inner{' home-footer' if not path else ''}"><div>© 2026 Xiangtao Li · Jilin University<br>{t('Decoding Cell Function with AI')}</div><nav class="footer-links" aria-label="Footer">{nav_link(base+'Professional/','Academic service')}{nav_link(base+'Link/','Resources')}{external(GITHUB,'GitHub')}</nav>{visitor_statistics() if not path else ''}</div></footer>
</body></html>'''

ICONS = {
 'single-cell':'<circle cx="13" cy="14" r="5"/><circle cx="31" cy="12" r="4"/><circle cx="25" cy="31" r="6"/><path d="m17 15 10-2m-12 5 7 9m6-11-2 9"/>',
 'spatial':'<path d="M6 13 19 5l18 6 3 17-11 11L9 33Z"/><circle cx="15" cy="16" r="3"/><circle cx="28" cy="14" r="3"/><circle cx="23" cy="27" r="3"/><circle cx="34" cy="25" r="2"/><circle cx="12" cy="28" r="2"/>',
 'epigenomics':'<path d="M4 33c5-28 12-28 13-7s9 15 10-7 13-12 10 12M5 31c10 13 17-17 22-14s10 20 13 16"/><circle cx="16" cy="28" r="2"/><circle cx="29" cy="28" r="2"/>',
 'rna':'<path d="M8 38 16 30V17c-13-17 24-21 13-1v14l7 8M16 20h12m-12 5h12"/><path d="M26 6c9-8 20 5 10 12" stroke="#a46740"/>'}

DIRECTIONS = [
 {'id':'single-cell','en':'Single-cell multiomics & cell states','question_en':'How do distinct molecular layers define a cell’s state?','en_text':'We integrate transcriptomic, chromatin accessibility and protein measurements to resolve cellular heterogeneity. Our methods distinguish shared and modality-specific signals in development and disease.','methods':['OmiDos','scMAGCA','scMGCA']},
 {'id':'spatial','en':'Spatial omics & tissue organization','question_en':'Where do molecular processes shape tissue function?','en_text':'We place molecular variation in its tissue context. Our spatial methods and atlas resources localize rare disease-associated populations and characterize biological change across space and time.','methods':['GARDEN','stDCL','4D-atlas']},
 {'id':'epigenomics','en':'Epigenomic regulation & 3D genomes','question_en':'How does chromatin organization regulate cell identity?','en_text':'We study gene regulation through chromatin accessibility and spatial genome organization. Our models extract information from sparse single-cell epigenomic and Hi-C data to characterize regulatory elements and chromatin architecture.','methods':['scAGDE','DeepNanoHi-C','scCAFE']},
 {'id':'rna','en':'RNA regulation & molecular recognition','question_en':'How do RNA sequence and structure guide protein recognition?','en_text':'We investigate RNA–protein interactions and post-transcriptional regulation. Interpretable sequence models connect recognition motifs, cellular context and the potential functional effects of genetic variation.','methods':['BRIDGE','HDRNet','3UTRBERT']},
]

def direction_cards(base='./', compact=False):
    cards=[]
    for d in DIRECTIONS:
        methods=[]
        for method in d['methods']:
            paper = next((p for p in PAPERS if p['method'].lower()==method.lower()),None)
            url = base+'publications_Xiangtao/#'+paper['id'] if paper else base+'publications_Xiangtao/?area='+d['id']
            methods.append(f'<a href="{url}">{escape(method)}</a>')
        direction_url = base+'research/'+d['id']+'/'
        detail = '' if compact else t(d['en_text'],'p')+'<div class="research-methods">'+''.join(methods)+'</div>'
        cards.append(f'''<article class="research-card" id="{d['id']}"><div class="research-top"><svg class="research-icon" viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{ICONS[d['id']]}</svg><h3><a href="{direction_url}">{escape(d['en'])}</a></h3></div>{t(d['question_en'],'p','class="research-question"')}{detail}<a class="direction-link" href="{direction_url}" aria-label="Explore {escape(d['en'],quote=True)}">Explore this direction</a></article>''')
    return '<div class="research-grid">'+''.join(cards)+'</div>'

def home_research():
    directions=[]
    for number,direction in enumerate(DIRECTIONS,1):
        title_id='program-'+direction['id']+'-title'
        question_id='program-'+direction['id']+'-question'
        directions.append(f'''<a class="program-direction" id="{direction['id']}" href="./research/{direction['id']}/" aria-labelledby="{title_id}" aria-describedby="{question_id}"><span class="program-number" aria-hidden="true">{number:02d}</span><div class="program-direction-copy"><h3 id="{title_id}">{escape(direction['en'])}</h3><p id="{question_id}">{escape(direction['question_en'])}</p></div><span class="program-arrow" aria-hidden="true">↗</span></a>''')
    return f'''<section class="section home-research" id="research" aria-labelledby="research-heading"><div class="container program-layout"><div class="program-intro"><p class="eyebrow">Research program</p><h2 id="research-heading">From molecular regulation to <em>tissue function.</em></h2><p class="program-summary">We connect molecular measurements with cell states and tissue organization.</p><a class="program-overview" href="./research/">Explore our research<span aria-hidden="true">↗</span></a></div><nav class="program-directions" aria-label="Research directions">{''.join(directions)}</nav></div></section>'''

def selected_papers(paper_ids=None, summaries=True):
    rows=[]
    chosen=paper_ids if paper_ids is not None else ['mental-health-review','omidos','scmagca','bridge','garden','scagde','hdrnet','scmgca','4d-atlas','scsuperannotator','deepnanohic']
    venues={'Nature Mental Health','PNAS','Nature Communications','Nucleic Acids Research'}
    featured=[PAPER_MAP[x] for x in chosen if x in PAPER_MAP and PAPER_MAP[x]['venue'] in venues]
    for p in PAPERS:
        if p['featured'] and p['venue'] in venues and p not in featured and len(featured)<len(chosen): featured.append(p)
    for p in featured:
        label = p['method'] or p.get('display_label','Research')
        summary = t(p['summary_en'],'p') if summaries else ''
        rows.append(f'''<article class="selected-paper"><div class="paper-meta"><strong>{escape(label)}</strong><span class="venue">{escape(p['venue'])} · {p['year']}</span></div><div class="paper-main"><h3>{external(p['url'],p['title'])}</h3>{summary}</div><div class="paper-action">{external(p['url'],'Paper','text-link')}</div></article>''')
    return '<div class="selected-list">'+''.join(rows)+'</div>'

def news_items(items):
    rows=[]
    for item in items:
        published=date.fromisoformat(item['date'])
        date_label=f'{published.day} {published.strftime("%b")} {published.year}'
        paper=PAPER_MAP.get(item.get('paper_id'))
        url=paper['url'] if paper else item.get('source_url')
        title=external(url,item['title']) if url else escape(item['title'])
        if not url and item.get('journal'):
            journal=escape(item['journal'])
            title=title.replace(journal, f'<em>{journal}</em>', 1)
        if item.get('message'):
            icon=t(item['icon'],'span','class="news-celebration" aria-hidden="true"') if item.get('icon') else ''
            stop='' if item['title'].endswith(('.', '!', '?')) else '.'
            headline=f'{title}{stop} {icon}{escape(item["message"])}'
        else:
            headline=f'<strong>{title}</strong>'
        rows.append(f'<li class="news-item" id="{escape(item["id"],quote=True)}">'
                    f'<time class="news-meta" datetime="{published.isoformat()}">{date_label}</time>'
                    f'<h3 class="news-copy">{headline}</h3></li>')
    return '<ol class="news-list">'+''.join(rows)+'</ol>'

def recent_news():
    items=sorted(NEWS,key=lambda item:item['date'],reverse=True)
    visible=5
    earlier='<details class="news-more"><summary>Earlier news</summary>'+news_items(items[visible:])+'</details>' if len(items)>visible else ''
    return '<section class="section home-news" id="news" aria-labelledby="news-heading"><div class="container"><div class="section-heading"><h2 id="news-heading">News</h2></div>'+news_items(items[:visible])+earlier+'</div></section>'

def admissions():
    return '''<aside class="admissions">
<p class="eyebrow">Graduate opportunities</p>
<section class="phd-recruitment" id="phd-admissions" lang="zh-CN" aria-labelledby="phd-heading">
<h3 id="phd-heading">博士招生｜2027 年 9 月入学</h3>
<p class="phd-opening">吉林大学每年有 <strong>2 个博士招生名额</strong>。</p>
<p class="phd-opening">东北师范大学现有 <strong>1 个博士招生名额</strong>。</p>
<p>欢迎对计算生物学、生物信息学与人工智能交叉研究感兴趣的同学申请。请将个人简历与简要研究兴趣发送至 <a href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a>、<a href="mailto:lixt314@nenu.edu.cn">lixt314@nenu.edu.cn</a>。</p>
</section>
<div class="masters-recruitment"><h3>Master’s opportunities</h3><p>Recommendation-track places remain available for September 2027 entry. Please email a CV and a brief description of your research interests to <a href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a> for the latest availability.</p></div>
</aside>'''

def resources(base='./'):
    return f'''<div class="resources"><article class="resource"><h3>4D-atlas</h3>{t('A collaborative resource for exploring spatiotemporal transcriptomics across development, regeneration and disease.','p')}{external('https://bio-bigdata.hrbmu.edu.cn/4D-Atlas','Explore the atlas','text-link')}</article><article class="resource"><h3>scSuperAnnotator</h3>{t('A web platform for comparing and visualizing automated cell annotation methods for single-cell RNA-seq.','p')}{external('https://doi.org/10.1093/nar/gkaf1470','Read resource paper','text-link')}</article><article class="resource"><h3>{t('Research code')}</h3>{t('Explore computational tools and project repositories accompanying our research.','p')}{external(RESEARCH_CODE,'Browse GitHub repositories','text-link')}</article></div>'''

def home():
    return f'''
<section class="hero"><div class="container hero-grid"><div class="hero-copy">{t('Xiangtao Li · Jilin University','p','class="eyebrow"')}<h1>{t('Decoding cell function')} <em>{t('with AI.')}</em></h1>{t('We study how molecular regulation shapes cell states and tissue function. Our group develops computational methods for single-cell and spatial omics, chromatin organization and RNA regulation.','p')}<div class="actions">{nav_link('#research','Research') .replace('<a ','<a class="button" ',1)}{nav_link('./publications_Xiangtao/','View publications').replace('<a ','<a class="button secondary" ',1)}</div></div><figure class="hero-figure"><img src="./assets/visuals/research-overview.svg" width="640" height="560" alt="Conceptual illustration connecting cell states, tissue organization, chromatin architecture and RNA recognition."></figure></div></section>
{home_research()}
{recent_news()}
<section class="section selected-section" id="publications"><div class="container"><div class="section-heading"><div>{t('Selected publications','p','class="eyebrow"')}{t('Recent & selected work','h2')}</div>{nav_link('./publications_Xiangtao/','All publications').replace('<a ','<a class="text-link" ',1)}</div>{selected_papers()}</div></section>
<section class="section home-contact" id="contact"><div class="container home-contact-grid"><div><h2>Contact & opportunities</h2><a class="email-link" href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a><p class="home-quick-links"><a href="./group/">Meet the group</a><a href="./cv/">About Xiangtao Li</a></p></div><aside class="home-admissions" lang="zh-CN" aria-labelledby="home-phd-heading"><h3 id="home-phd-heading">博士招生｜2027 年 9 月入学</h3><p>吉林大学每年有 <strong>2 个博士招生名额</strong>；东北师范大学现有 <strong>1 个博士招生名额</strong>。</p><a class="text-link" href="./contact/#phd-admissions">招生与联系方式</a></aside></div></section>'''

def page_hero(eyebrow_en,title_en,intro_en,actions=''):
    return f'<section class="page-hero"><div class="container">{t(eyebrow_en,"p","class=\"eyebrow\"")}{t(title_en,"h1")}{t(intro_en,"p","class=\"lede\"")}{actions}</div></section>'

def paper_references(paper_ids):
    links = []
    for paper_id in paper_ids:
        p = PAPER_MAP[paper_id]
        label = (p['method'] or p.get('display_label',p['venue'])) + ' · ' + str(p['year'])
        links.append(f'<a href="#paper-{p["id"]}">{escape(label)}</a>')
    return '<p class="story-references">Related work: '+', '.join(links)+'</p>' if links else ''

def related_publications(paper_ids, title='Related publications'):
    rows=[]
    for paper_id in paper_ids:
        p=PAPER_MAP[paper_id]
        rows.append(f'<article class="related-paper" id="paper-{p["id"]}"><p class="related-meta">{escape(p["venue"])} · {p["year"]}</p><h3>{external(p["url"],p["title"])}</h3><p class="authors">{escape(p["authors"])}</p>{external(p["url"],"Read paper" if p["doi"] else "Find paper","text-link")}</article>')
    return f'<section class="related-publications" id="related-publications"><p class="eyebrow">Publications</p><h2>{escape(title)}</h2><div class="related-paper-list">'+''.join(rows)+'</div></section>'

def research_figure(fig, base='../../'):
    p=PAPER_MAP[fig['paper_id']]
    src=fig.get('external_url') or base+fig['path']
    dimensions = f' width="{fig["width"]}" height="{fig["height"]}"' if fig.get('width') and fig.get('height') else ''
    author_credit = fig.get('credit',p['authors'].split(',')[0]+' et al., '+p['venue']+' ('+str(p['year'])+'). © The Author(s).')
    return f'''<figure class="paper-figure"><a class="figure-image-link" href="{src}" target="_blank" rel="noopener" aria-label="View {escape(p['method'],quote=True)} {escape(fig['figure_label'],quote=True)} at full size"><img src="{src}" alt="{escape(fig['alt'],quote=True)}"{dimensions} loading="lazy" decoding="async"></a><figcaption><p><strong>{escape(p['method'])} · {escape(fig['figure_label'])}.</strong> {escape(fig['caption'])}</p><p class="figure-credit">{escape(author_credit)} {external(fig['source_url'],'Original figure')} · {external(fig['license_url'],fig['license'])}. Figure content reproduced without modification.</p><div class="figure-actions">{external(src,'View full-size image','text-link')}{external(p['url'],'Read the paper','text-link')}</div></figcaption></figure>'''

def research_page(item):
    d=next(d for d in DIRECTIONS if d['id']==item['id'])
    number=next(i for i,d in enumerate(DIRECTIONS,1) if d['id']==item['id'])
    breadcrumb=f'<nav class="breadcrumbs" aria-label="Breadcrumb">{nav_link("../../","Home")}<span aria-hidden="true">/</span>{nav_link("../","Research")}<span aria-hidden="true">/</span><span>{escape(d["en"].split(" & ")[0])}</span></nav>'
    hero=f'<section class="page-hero research-hero"><div class="container">{breadcrumb}<p class="eyebrow">Decoding cell function with AI · {number:02d}</p><h1>{escape(d["en"])}</h1><p class="lede">{escape(item["standfirst"])}</p></div></section>'
    menu=''.join(nav_link('../'+other['id']+'/',other['en'],other['id']==item['id']) for other in DIRECTIONS)
    opening='<section class="research-opening"><p class="eyebrow">The scientific question</p><h2>'+escape(item['headline'])+'</h2><p class="core-question">'+escape(item['question'])+'</p>'+''.join(t(p,'p') for p in item['motivation'])+'</section>'
    stories=[]
    for i,story in enumerate(item['stories'],1):
        text=''.join(t(p,'p') for p in story['paragraphs'])
        stories.append(f'<section class="research-story"><p class="eyebrow">Selected work {i:02d}</p><h2>{escape(story["title"])}</h2>{text}{paper_references(story["paper_ids"])}{research_figure(story["figure"])}</section>')
    outlook=item['outlook']
    closing='<section class="research-outlook"><p class="eyebrow">Current questions</p><h2>'+escape(outlook['title'])+'</h2>'+''.join(t(p,'p') for p in outlook['paragraphs'])+'</section>'
    sidebar=f'<aside class="research-aside"><p class="eyebrow">Research directions</p><nav aria-label="Research directions">{menu}</nav><a class="text-link" href="#related-publications">Related publications</a></aside>'
    return hero+f'<section class="page-content"><div class="container research-reading">{sidebar}<div class="research-narrative">{opening}{"".join(stories)}{closing}{related_publications(item["paper_ids"])}<p class="back-link">{nav_link("../","← All research directions")}</p></div></div></section>'

def member_avatar(member, base='../', css_class='member-avatar'):
    if member.get('photo'):
        return f'<img class="{css_class}" src="{base+member["photo"]}" alt="{escape(member["name"],quote=True)}" width="1800" height="1800" loading="lazy">'
    initials=''.join(part[0] for part in member['name'].split())
    return f'<span class="{css_class} member-initials" aria-hidden="true">{initials}</span>'

def group_page():
    intro=page_hero('People','Group','The Li Lab at Jilin University.')
    leader=next(m for m in MEMBERS if m.get('principal_investigator'))
    pi=f'''<section class="group-lead"><a class="group-lead-photo" href="../cv/" aria-label="View Xiangtao Li’s profile">{member_avatar(leader)}</a><div><p class="eyebrow">Principal Investigator</p><h2>{nav_link('../cv/',leader['name'])}</h2><p class="group-affiliation">Professor · School of Artificial Intelligence<br><strong>Jilin University</strong></p><p>{escape(leader['summary'])}</p>{nav_link('../cv/','Profile & biography').replace('<a ','<a class="text-link" ',1)}</div></section>'''
    cards=[]
    for m in MEMBERS:
        if m.get('principal_investigator'):continue
        url='./'+m['id']+'/'
        links=nav_link(url,'View profile →').replace('<a ','<a class="text-link" ',1)
        if m.get('website'):links+=external(m['website'],'Personal website','text-link')
        cards.append(f'<article class="member-card"><a class="member-portrait-link" href="{url}" aria-label="View {escape(m["name"],quote=True)}’s profile">{member_avatar(m)}</a><h3>{nav_link(url,m["name"])}</h3><p>{escape(m["focus"])}</p><div class="member-links">{links}</div></article>')
    people='<section class="group-people"><p class="eyebrow">People</p><h2>Group members</h2><div class="member-grid">'+''.join(cards)+'</div></section>' if cards else ''
    join='<section class="group-join"><div><p class="eyebrow">Opportunities</p><h2>Join the group</h2><p>We welcome students interested in computational biology, bioinformatics and artificial intelligence.</p></div>'+nav_link('../contact/','Contact & opportunities').replace('<a ','<a class="button" ',1)+'</section>'
    return intro+f'<section class="page-content"><div class="container">{pi}{people}{join}</div></section>'

def member_page(member):
    breadcrumb=f'<nav class="breadcrumbs" aria-label="Breadcrumb">{nav_link("../../","Home")}<span aria-hidden="true">/</span>{nav_link("../","Group")}<span aria-hidden="true">/</span><span>{escape(member["name"])}</span></nav>'
    website=f'<div class="actions">{external(member["website"],"Personal website","text-link")}</div>' if member.get('website') else ''
    hero=f'<section class="page-hero member-hero"><div class="container">{breadcrumb}<div class="member-hero-inner">{member_avatar(member,"../../")}<div><p class="eyebrow">Li Lab · Group</p><h1>{escape(member["name"])}</h1><p class="lede">{escape(member["focus"])}</p>{website}</div></div></div></section>'
    overview=''.join(t(p,'p') for p in member['bio'])
    directions=''.join(nav_link('../../research/'+area+'/',next(d['en'] for d in DIRECTIONS if d['id']==area)) for area in member['areas'])
    return hero+f'<section class="page-content"><div class="container member-reading"><section class="member-bio"><p class="eyebrow">Research</p><h2>Research contributions</h2>{overview}{paper_references(member["paper_ids"])}<nav class="member-directions" aria-label="Related research directions">{directions}</nav></section>{related_publications(member["paper_ids"],"Selected publications")}<p class="back-link">{nav_link("../","← Back to the group")}</p></div></section>'

def publications_page():
    title=page_hero('Research output','Publications','A curated bibliography spanning single-cell and spatial omics, genome regulation, RNA biology and computational methods.',f'<div class="actions">{external(SCHOLAR,"Full profile on Google Scholar","text-link")}{external(ORCID,"ORCID","text-link")}</div>')
    years=sorted({p['year'] for p in PAPERS},reverse=True)
    options=t('All years','option','value="all"')+''.join(f'<option value="{y}">{y}</option>' for y in years)
    areas=[('all','All research'),('single-cell','Single-cell multiomics'),('spatial','Spatial omics'),('epigenomics','Epigenomics & 3D genomes'),('rna','RNA regulation'),('ai','AI & other applications')]
    chips=''.join(t(en,'button',f'type="button" class="filter-chip" data-area-filter="{key}" aria-pressed="{str(key=="all").lower()}"') for key,en in areas)
    rows=[]
    for p in sorted(PAPERS,key=lambda p:-p['year']):
        authors=escape(p['authors'])
        authors=re.sub(r'X\. Li(\*?)',r'<strong>X. Li\1</strong>',authors)
        search=escape(' '.join([p['title'],p['authors'],p['venue'],p['method'],str(p['year']),p['area']]).lower(),quote=True)
        paper_link=external(p['url'],'Read paper' if p['doi'] else 'Find paper','publication-link')
        method=f'<span class="method-tag">{escape(p["method"])}</span>' if p['method'] else ''
        rows.append(f'<article class="publication" id="{p["id"]}" data-area="{p["area"]}" data-year="{p["year"]}" data-search="{search}"><div class="publication-year">{p["year"]}</div><div><h2>{external(p["url"],p["title"])}</h2><p class="authors">{authors}</p><div class="publication-details"><span class="publication-venue">{escape(p["venue"])}</span>{method}{paper_link}</div></div></article>')
    return title+f'''<section class="page-content"><div class="container"><div class="filters"><div class="filter-top"><div>{t('Search publications','label','for="publication-search" class="field-label"')}<input class="search-field" id="publication-search" type="search" autocomplete="off" placeholder="Title, method, author or journal"></div><div>{t('Publication year','label','for="publication-year" class="field-label"')}<select class="year-select" id="publication-year">{options}</select></div></div><div class="filter-chips" role="group" aria-label="Research area filters">{chips}</div></div><div class="results-line"><p><span data-result-count aria-live="polite">Showing {len(PAPERS)} publications</span><br>{t('* Corresponding author. Full publication record on Google Scholar.')}</p>{t('Clear filters','button','type="button" class="reset-filters" data-reset-filters')}</div><div class="publication-list">{''.join(rows)}</div>{t('No publications match these filters. Try another keyword or clear the filters.','p','class="no-results" data-no-results hidden')}<noscript><p class="note">All publications are listed below. Search and filters require JavaScript.</p></noscript></div></section>'''

def biography_page():
    intro=page_hero('Principal investigator','Xiangtao Li','Professor at Jilin University, working on artificial intelligence for decoding cell function.')
    milestones=[('2020–present','Professor & Principal Investigator','Jilin University'),('2017–2019','Senior Research Associate','City University of Hong Kong'),('2015–2016','Academic Visitor','University of Surrey, United Kingdom'),('2015','Ph.D. in Computer Science','Northeast Normal University'),('2012','M.Eng. in Computer Science','Northeast Normal University')]
    timeline=''.join(f'<li><time>{year}</time><div>{t(en,"strong")}{t(inst)}</div></li>' for year,en,inst in milestones)
    return intro+f'''<section class="page-content"><div class="container reading-layout"><aside class="page-aside profile-aside"><img class="profile-portrait" src="../Xiangtao.png" width="1800" height="1800" alt="Portrait of Xiangtao Li"><strong>Xiangtao Li</strong><span class="profile-affiliation">School of Artificial Intelligence<br><strong>Jilin University</strong></span>{t('Changchun, China')}<a href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a>{external(SCHOLAR,'Google Scholar')}{external(ORCID,'ORCID')}</aside><div class="prose">{t('Current appointments','h2')}<p><strong>{t('Professor, School of Artificial Intelligence, Jilin University.')}</strong></p><p>{t('Dean, School of Information Science and Technology, Northeast Normal University.')}</p>{t('Research','h2')}{t('My research focuses on decoding cell function with artificial intelligence. We study how molecular regulation gives rise to cellular identities and tissue organization, bringing together single-cell and spatial multiomics, epigenomic regulation and three-dimensional genomes, and RNA–protein recognition. Interpretable machine learning connects these measurements to questions about development and disease.','p')}{t('Education & academic experience','h2')}<ol class="timeline">{timeline}</ol>{t('Selected honors','h2')}<ul><li>{t('National high-level young talent program')}</li><li>{t('MIT Technology Review China: Innovators in Intelligent Computing')}</li><li>{t('Jilin Provincial Innovative and Top-notch Talent')}</li><li>{t('World’s Top 2% Scientists, 2020–2024')}</li></ul>{t('Academic service','h2')}<p>{t('I am an Academic Editor for PLOS Computational Biology and serve on the editorial boards of Genome Biology, Communications Biology and BMC Biology.')}</p>{nav_link('../Professional/','View academic service').replace('<a ','<a class="text-link" ',1)}</div></div></section>'''

def service_page():
    journals=['Nature Computational Science','Nature Communications','PNAS','American Journal of Human Genetics','Cell Genomics','Cell Reports Methods','Cell Reports Physical Science','Genome Biology','Bioinformatics','Briefings in Bioinformatics','IEEE Transactions on Evolutionary Computation','IEEE Transactions on Engineering Management','IEEE Transactions on Vehicular Technology']
    return page_hero('Community','Academic service','Editorial and peer-review contributions to computational biology and artificial intelligence.')+f'''<section class="page-content"><div class="container reading-layout"><aside class="page-aside"><strong>Xiangtao Li</strong>{nav_link('../cv/','Academic biography')}{nav_link('../publications_Xiangtao/','Publications')}</aside><div class="prose">{t('Editorial boards','h2')}<ul class="service-list"><li>Genome Biology</li><li>Communications Biology</li><li>BMC Biology</li><li>PLOS Computational Biology (Academic Editor)</li></ul>{t('Selected reviewing service','h2')}<ul class="service-list">{''.join('<li>'+j+'</li>' for j in journals)}</ul></div></div></section>'''

def contact_page():
    return page_hero('Contact','Contact & opportunities','For research discussions, collaboration enquiries and prospective student applications.')+f'''<section class="section"><div class="container contact-grid"><div class="contact-details"><div class="contact-detail">{t('Email','h3')}<a class="email-link" href="mailto:lixt314@jlu.edu.cn">lixt314@jlu.edu.cn</a><p>{t('Preferred contact address')}</p></div><div class="contact-detail">{t('Additional email addresses','h3')}<a href="mailto:lixt314@nenu.edu.cn">lixt314@nenu.edu.cn</a><br><a href="mailto:lixt314@gmail.com">lixt314@gmail.com</a></div><div class="contact-detail">{t('Affiliations','h3')}<p><strong>{t('School of Artificial Intelligence, Jilin University')}</strong><br>{t('School of Information Science and Technology, Northeast Normal University')}<br>{t('Changchun, China')}</p></div><div class="academic-links">{external(SCHOLAR,'Google Scholar')}{external(ORCID,'ORCID')}{external(GITHUB,'GitHub')}</div></div>{admissions()}</div></section>'''

def resources_page():
    return page_hero('Open science','Tools & resources','Research software, data resources and academic profiles.')+f'<section class="section"><div class="container">{resources("../")}<div class="actions" style="margin-top:45px">{external(SCHOLAR,"Google Scholar","text-link")}{external(ORCID,"ORCID","text-link")}</div></div></section>'

def redirect(target,title):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url={target}"><title>{title} | Xiangtao Li</title><link rel="canonical" href="{PUBLIC_URL+target.replace("../","").replace("./","")}"></head><body><p>This page has moved. <a href="{target}">Continue to {title}</a>.</p></body></html>'

def main():
    pages={
        'index.html':layout(home(),''),
        'news/index.html':redirect('../#news','homepage news').replace('<title>','<meta name="robots" content="noindex"><title>',1),
        'publications_Xiangtao/index.html':layout(publications_page(),'Publications','publications_Xiangtao/','publications'),
        'cv/index.html':layout(biography_page(),'Biography','cv/','about'),
        'Professional/index.html':layout(service_page(),'Academic service','Professional/'),
        'contact/index.html':layout(contact_page(),'Contact','contact/','contact'),
        'Link/index.html':layout(resources_page(),'Resources','Link/'),
        'research/index.html':layout(page_hero('Research program','Decoding cell function with AI','From molecular regulation to tissue function: explore the scientific questions, published evidence and tools behind our four connected research directions.')+'<section class="section"><div class="container">'+direction_cards('../')+'</div></section>','Research','research/','research'),
        'group/index.html':layout(group_page(),'Group','group/','group'),
        'about/index.html':redirect('../','the homepage'),
        'about.html':redirect('./','the homepage'),
        'resume/index.html':redirect('../cv/','the biography'),
        'publications/index.html':redirect('../publications_Xiangtao/','publications'),
    }
    for item in RESEARCH:
        path='research/'+item['id']+'/'
        title=next(d['en'] for d in DIRECTIONS if d['id']==item['id'])
        pages[path+'index.html']=layout(research_page(item),title,path,'research',item['standfirst'])
    for member in MEMBERS:
        if member.get('principal_investigator'):continue
        path='group/'+member['id']+'/'
        pages[path+'index.html']=layout(member_page(member),member['name'],path,'group',member['focus']+' · Li Lab',person=member)
    error=page_hero('Page not found','This page has moved.','Explore the research, publications and contact information on the current website.',f'<div class="actions">{nav_link(PUBLIC_URL,"Return to the homepage").replace("<a ","<a class=\"button\" ",1)}</div>')
    pages['404.html']=layout(error,'Page not found','404.html').replace('href="./','href="/Li-BioLab-JLU/').replace('src="./','src="/Li-BioLab-JLU/')
    for name,html in pages.items():
        dest=ROOT/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
    (ROOT/'.nojekyll').touch()
    favicon='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#183a38"/><path d="M20 14h7v34h21v6H20Z" fill="#f0f6f4"/></svg>'
    (ROOT/'assets/visuals/favicon.svg').write_text(favicon)
    sitemap_paths=['','research/','publications_Xiangtao/','cv/','Professional/','contact/','Link/','group/']+['research/'+item['id']+'/' for item in RESEARCH]+['group/'+member['id']+'/' for member in MEMBERS if not member.get('principal_investigator')]
    sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+PUBLIC_URL+path+'</loc></url>' for path in sitemap_paths)+'</urlset>'
    (ROOT/'sitemap.xml').write_text(sitemap)
    dist=ROOT/'dist'
    if dist.exists(): shutil.rmtree(dist)
    dist.mkdir()
    for name in list(pages)+['.nojekyll','sitemap.xml']:
        target=dist/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,target)
    asset_files=['assets/css/academic.css','assets/js/academic.js','assets/data/publications.json','assets/data/research.json','assets/data/members.json','assets/data/news.json','assets/visuals/research-overview.svg','assets/visuals/favicon.svg','Xiangtao.png']
    asset_files += [str(path.relative_to(ROOT)) for path in sorted((ROOT/'assets/figures').rglob('*')) if path.is_file()]
    for name in asset_files:
        target=dist/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,target)
    print(f'Built {len(pages)} HTML pages, {len(PAPERS)} publications; preview output: {dist}')

if __name__=='__main__':main()
