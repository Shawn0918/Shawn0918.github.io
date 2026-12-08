# Shisen Yue's academic website

A Jekyll site using the official [al-folio](https://github.com/alshedivat/al-folio) v1 runtime (`al_folio_core` 1.0.15), with content migrated from the previous TechFolio website.

## Local preview

Use Ruby 3.3.10 (see `.ruby-version`; macOS's bundled Ruby 2.6 is too old).

```sh
bundle install
bundle exec jekyll serve
```

Open <http://localhost:4000>. To check a production build:

```sh
JEKYLL_ENV=production bundle exec jekyll build
python3 script/check_site.py _site
```

Python 3 is only needed for the offline link/content checker. The site has no Node.js build step, requires no ImageMagick installation, and does not use a remote theme at build time. Ruby gems are resolved by the committed lockfile. Font and icon stylesheets load from the CDNs configured in `_config.yml`.

## Editing content

| Content | Source |
| --- | --- |
| Bio and home page | `_pages/about.md` |
| Current role, advisors, PhD courses, TA courses | `_data/academic.yml` (shared across pages) |
| Publications, including home-page selections and CV | `_bibliography/papers.bib` |
| Research statement | `_pages/research.md` |
| CV | `_pages/cv.md` and `_includes/education.liquid` |
| Teaching | `_pages/teaching.md` and shared academic data |
| Research/course projects | `_projects/` |
| Course essays | `_essays/` |
| News | `_news/` |
| Contact links | `_data/socials.yml` |

The representative PhD courses are Natural Language Processing; **Deep Learning and Cognitive Neuroscience** (one course); and Seminar in Grammar Formalism. TA courses are listed without semesters because no semester information was supplied.

The CV uses al-folio's page layout and the same BibTeX bibliography as the Publications page, so publication details need to be edited in only one place. The older PDF at `resources/Shisen_Yue.pdf` is preserved and labeled as an undergraduate-era archive; it is not the current CV.

## GitHub Pages

The workflow in `.github/workflows/deploy.yml` builds with Jekyll and the required plugins, checks internal links and content, and deploys through the official GitHub Pages Actions. Pull requests build and check without deploying.

For the first deployment, select **Settings → Pages → Build and deployment → Source: GitHub Actions** in this repository. The previous site used a custom action that published a `gh-pages` branch. Then push the reviewed source changes to `main`, or run the workflow manually. This migration does not itself push or publish changes.

`url` is `https://shawn0918.github.io` and `baseurl` is empty because this is a user site. Do not use GitHub Pages' built-in safe-mode Jekyll build: the al-folio and Scholar plugins require the custom workflow.

## Migration notes

- Preserved existing images, project reports, essay downloads, profile photo, and Google Analytics measurement ID.
- Removed unused TechFolio templates and sample biography entries. The old source remains in Git history.
- Preserved old `/about-me.html`, `/miscellaneous.html`, `/resume.html`, and published project/essay URLs with redirects. Home-page `#projects` and `#essays` anchors remain available.
- Updated current affiliation to Johns Hopkins University. The university's [fall 2024 welcome announcement](https://cogsci.jhu.edu/2024/09/16/have-you-met-our-new-f24-grad-students/) confirms the PhD start year.
- The current email, `syue11@jh.edu`, is listed in the [SCiL 2026 paper](https://aclanthology.org/2026.scil-main.38.pdf). Advisors and third-year status follow the supplied update.
- Added the [SCiL 2026 paper](https://aclanthology.org/2026.scil-main.38/), retained prior publications, and corrected outdated dates/statuses using ACL Anthology and the publishers' records. In particular, the left-corner parsing paper was published in *Cognitive Science* in 2024; the EACL paper is from 2024; the ICELA 2021 proceedings paper was published in 2022.
- Retained original and theme licenses in `LICENSE.md` and `LICENSE-al-folio`.

Content was updated in December 2026. Update the year-of-study wording in `_data/academic.yml` and the search description in `_config.yml` as needed.
