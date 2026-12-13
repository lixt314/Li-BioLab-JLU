
# Xiangtao Li · Li Lab

Academic website for computational biology and interpretable artificial intelligence.

**Website:** https://lixt314.github.io/Li-BioLab-JLU/

## Research program

- Single-cell multiomics & cell states / 单细胞多组学与细胞状态
- Spatial omics & tissue organization / 空间组学与组织结构
- Epigenomic regulation & 3D genomes / 表观遗传调控与三维基因组
- RNA regulation & molecular recognition / RNA 调控与分子识别

The site provides English and Chinese versions, a searchable bibliography, selected research, academic biography, service, resources and contact details. It uses static HTML, CSS and JavaScript with no client-side dependencies, third-party font requests or analytics.

## Update the content

- **Publications:** edit `assets/data/publications.json`. A paper has a stable `id`, year, title, authors, venue, DOI or discovery URL, research area, optional method name and optional bilingual summary.
- **Research, biography, recruitment and contact text:** edit the bilingual strings in `scripts/build_academic_site.py`.
- **Appearance:** edit `assets/css/academic.css`.
- **Navigation, language switching and publication filters:** edit `assets/js/academic.js`.
- **Research illustration:** edit `assets/visuals/research-overview.svg`. This is a conceptual illustration, not experimental data.

Run from the repository root:

```bash
python3 scripts/build_academic_site.py
```

The script refreshes the production HTML files in the repository root and generates an ignored `dist/` directory containing only the deployable website. Python 3.10 or later is sufficient; no additional packages are required. Commit the updated source and generated production HTML together.

## Publication data

The initial redesigned bibliography retains the 46 distinct entries from the previous public website and links to Google Scholar for the complete publication record. It does not imply that these are all of the group's publications. Corresponding authors are marked with `*`.

Selected recent entries link to verified publisher DOI records. Entries without a verified DOI use an exact-title Google Scholar search and are labeled **Find paper / 检索论文**. The list removes one duplicated 2021 Briefings in Bioinformatics entry and corrects the published year of scSuperAnnotator (2026) and the two AAAI entries (2023 and 2022). The scMAGCA, GARDEN and scMGCA author lists follow their publication records.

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
| `/research/` | Research directions |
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

The redesign was checked in a browser for desktop layout, a 390 px mobile layout, English/Chinese switching, mobile navigation, keyword search and combined research-area/year filters. Static validation checks the production pages, internal links, anchors, unique IDs and required image/input labels.

To restore the previous website, revert the complete redesign commit, including `.nojekyll` and the new static entry points, and let GitHub Pages deploy the resulting commit. Do not remove `.nojekyll` alone while leaving conflicting static pages in place.
