
# Xiangtao Li · Li Lab

Academic website for **Decoding Cell Function with AI**, led by Xiangtao Li at **Jilin University**. Northeast Normal University is retained as an additional affiliation.

**Website:** https://lixt314.github.io/Li-BioLab-JLU/

## Research program

- Single-cell multiomics & cell states
- Spatial omics & tissue organization
- Epigenomic regulation & 3D genomes
- RNA regulation & molecular recognition

The site provides English pages with a Chinese PhD recruitment notice, four illustrated research narratives, a homepage News section, a searchable bibliography, a Group directory, individual profiles, academic service, resources and contact details. The homepage shows four research summaries, four recent news items immediately above the selected papers, the complete eleven-paper selection with summaries, and a short contact/admissions section; full biographies, resources and admissions details are available on their own pages. It uses static HTML, CSS and JavaScript with no JavaScript library dependencies or third-party font requests. A single compact Stats4U map in the homepage footer provides public visitor geography and recorded-visit statistics.

## Visitor statistics

- **Placement:** one 240 px light vector map at the right of the homepage footer. Subpages, the 404 page and legacy redirects contain no analytics embed. The layout does not use a full-width statistics section or a fixed overlay.
- **Public report:** https://www.stats4u.net/live/1260777466
- **Counter:** `1260777466`, created on 13 December 2026 through the official Stats4U map builder. The selected design is `4507`, a light map with blue markers. The official image-only URL is stored in `VISITOR_MAP_URL` in `scripts/build_academic_site.py`; its `p` parameter identifies `/Li-BioLab-JLU/`.
- **Scope:** only homepage visits are recorded. The image shows approximate visitor locations and today's recorded visits; clicking it opens the provider's detailed statistics. Counts follow the provider's rules and can be affected by image caching, blockers, bots and repeat visits. Initial records include installation checks.
- **Data continuity:** this is a new provider and its records begin at installation. No historical numbers were imported or invented. The previous short-lived Flag Counter report is at https://info.flagcounter.com/fzfF; its embed is no longer loaded by this site.
- **Implementation:** one image request on the homepage, with no third-party analytics JavaScript, additional click tracking, screen-size collection, page-transition tracking or webring enabled. A short report/privacy caption accompanies the map.
- **Privacy:** the provider says the embed sets no cookies, and the public report does not include raw IP addresses. Its daily analytics hash is retained for two days, aggregates for 400 days, and operational access logs containing raw IP addresses for 14 days. Do not describe the service as storing no IP addresses at all.
- **Access:** the public report requires no login. Any private management link grants settings access and must never be committed to this public repository.

Provider documentation: [Map builder](https://www.stats4u.net/en/maps) · [Privacy policy](https://www.stats4u.net/en/privacy). Removing the homepage `visitor_statistics()` call stops new collection by this site.

The **Research code** cards link to the group's organization: https://github.com/CodeBio-JLU.

## Update the content

- **News:** edit `assets/data/news.json`. News appears only on the homepage, immediately before Recent & selected work, with no top navigation link or standalone page. The four newest entries are visible; any earlier entries can be expanded inline. See the News section below for the entry format.
- **Publications:** edit `assets/data/publications.json`. A paper has a stable `id`, year, title, authors, venue, DOI or discovery URL, research area, optional method name and optional English summary.
- **Research stories and figure captions:** edit `assets/data/research.json`. Each direction contains the scientific question, two source-backed research stories, original figures and related publication IDs.
- **Group and member profiles:** edit `assets/data/members.json`. Each member has a stable ID, name, research overview, publication IDs and optional photo and `website` URL. The personal website link appears on the member's Group card and profile. A profile is generated at `/group/<id>/`; the PI retains the existing `/cv/` URL. Do not infer current positions or degrees from paper authorship.
- **Homepage, biography, recruitment and contact text:** edit `scripts/build_academic_site.py`.
- **Selected publications:** the homepage calls `selected_papers()` to show all eleven original selections with their summaries: one Nature Mental Health paper, one PNAS paper, all six Nature Communications papers and three Nucleic Acids Research papers. These include both scMGCA (2023) and 4D-atlas. The full bibliography remains on the Publications page.
- **Paper figures:** original assets and license notes are in `assets/figures/`. Source URLs, attribution, license and modification status are retained in `research.json` and displayed beside each figure.
- **Appearance:** edit `assets/css/academic.css`.
- **Navigation and publication filters:** edit `assets/js/academic.js`.
- **Research illustration:** edit `assets/visuals/research-overview.svg`. This is a conceptual illustration, not experimental data.

Run from the repository root:

```bash
python3 scripts/build_academic_site.py
```

The script refreshes the production HTML files in the repository root and generates an ignored `dist/` directory containing only the deployable website. Python 3.10 or later is sufficient; no additional packages are required. Commit the updated source and generated production HTML together.

## News

Each entry in `assets/data/news.json` has a stable URL-safe `id`, a `date` in `YYYY-MM-DD` format, a short `category`, `title` and `message`. An optional `icon` adds a small decorative celebration symbol before the message. Publication announcements also have a `paper_id` from `publications.json`; the news title links directly to the paper DOI. For other updates, such as awards or talks, omit `paper_id` and optionally provide `source_url` to link the news title to a supporting page. Write all public text in English.

The first entries celebrate the first authors of the group's 2026 Nature Communications and PNAS papers: scMAGCA, BRIDGE, OmiDos and GARDEN. Each message congratulates only the first-listed author, as requested by the site owner, with a small confetti or fireworks icon. Dates use the publishers' first online publication dates, not acceptance dates, issue dates or later version-of-record dates. Supporting publisher URLs are retained in each entry. No unconfirmed award announcements are included.

After adding or editing entries, run `python3 scripts/build_academic_site.py` and commit the source plus generated HTML. The date ordering and the four visible items are computed during the build. Any earlier items remain on the homepage under an expandable Earlier news section. The former `/news/` URL redirects to `/#news` and is excluded from the sitemap. Software and data resources are available on `/Link/`; their former homepage section is not displayed. News is part of the existing static GitHub Pages site and requires no extra service or publishing workflow.

## Publication data

The initial redesigned bibliography retains the 46 distinct entries from the previous public website and links to Google Scholar for the complete publication record. It does not imply that these are all of the group's publications. Corresponding authors are marked with `*`.

Selected recent entries link to verified publisher DOI records. Entries without a verified DOI use an exact-title Google Scholar search and are labeled **Find paper**. The list removes one duplicated 2021 Briefings in Bioinformatics entry and corrects the published year of scSuperAnnotator (2026) and the two AAAI entries (2023 and 2022). The scMAGCA, GARDEN and scMGCA author lists follow their publication records.

Useful primary records:

- [scMAGCA](https://doi.org/10.1038/s41467-026-73055-7)
- [GARDEN](https://doi.org/10.1038/s41467-026-68500-6)
- [BRIDGE](https://doi.org/10.1038/s41467-026-73086-0)
- [OmiDos](https://doi.org/10.1073/pnas.2519870123)
- [scAGDE](https://doi.org/10.1038/s41467-025-57027-x)
- [DeepNanoHi-C](https://doi.org/10.1093/nar/gkaf640)
- [4D-atlas](https://doi.org/10.1093/nar/gkag1039)
- [scSuperAnnotator](https://doi.org/10.1093/nar/gkaf1470)

## GitHub Pages and existing URLs

Keep the current repository name and Pages URL. The empty `.nojekyll` file makes the new production pages deploy as static files. The static pages and `.nojekyll` must be deployed together in the existing Pages publishing source.

The redesign keeps these entry points:

| URL path | Content |
| --- | --- |
| `/` | Homepage |
| `/news/` | Compatibility redirect to `/#news` |
| `/research/` | Research directions |
| `/research/single-cell/` | Single-cell multiomics story |
| `/research/spatial/` | Spatial omics story |
| `/research/epigenomics/` | Epigenomic regulation story |
| `/research/rna/` | RNA regulation story |
| `/group/` | Group directory |
| `/group/yunhe-wang/`, `/group/zhuohan-yu/`, `/group/yuning-yang/` | Member profiles |
| `/publications_Xiangtao/` | Searchable publication list |
| `/cv/` | Academic biography |
| `/Professional/` | Academic service |
| `/contact/` | Contact and admissions |
| `/Link/` | Research resources |
| `/about/`, `/about.html` | Redirect to homepage |
| `/resume/` | Redirect to biography |
| `/publications/` | Redirect to publication list |

`404.html` and `sitemap.xml` are provided directly. Internal links and resource paths retain the `/Li-BioLab-JLU/` project context; subpages use relative paths.

Original Jekyll template sources remain in the repository for reference and rollback. They are not used to render the redesigned site. The former template CV is replaced at its public `/cv/` URL with the actual academic biography.

## Validation and rollback

The site is checked in a browser for desktop and mobile layouts, mobile navigation, keyword search and research-area/year filters. Research and member links are checked at both directory depths. The latest content update has 21 HTML pages, 8 original paper figures, 11 homepage paper selections, 4 news entries and 46 bibliography records. Static validation checks the production pages, internal links, anchors, unique IDs and required image/input labels.

To restore the previous website, revert the complete redesign commit, including `.nojekyll` and the new static entry points, and let GitHub Pages deploy the resulting commit. Do not remove `.nojekyll` alone while leaving conflicting static pages in place.

## PhD recruitment

The shared recruitment notice on the homepage and contact page remains in Chinese. For September 2027 entry, it states that Jilin University has two PhD places each year and Northeast Normal University currently has one PhD place. Enquiries can be sent to lixt314@jlu.edu.cn or lixt314@nenu.edu.cn. All other public page content and controls are in English.

## Group profiles

The directory includes Xiangtao Li, Yunhe Wang, Zhuohan Yu and Yuning Yang, as supplied by the site owner. Xiangtao Li uses the existing `Xiangtao.png` portrait. The other profiles use name initials until individual photos are supplied. Research summaries and publication associations were checked against the full author names in primary publication records; no unconfirmed position, degree, contact address or enrollment year is displayed.

Yunhe Wang's personal homepage, supplied by the site owner, is linked from his Group card and profile: https://wangyh082.github.io/.

## Reproduced figures

Eight complete published figures illustrate the four research directions. All figures preserve the original pixel content and are displayed proportionally without cropping, relabeling or overlays. Four images are stored locally with their original bytes. Four larger figures are displayed directly from their verified official publisher image URLs. Each page provides a short explanation, source link, attribution, license link and full-size image link. See `assets/figures/README.md` for the source index. The homepage illustration is a separate conceptual SVG and is labeled accordingly.
