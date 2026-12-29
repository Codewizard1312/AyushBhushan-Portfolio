# Ayush Bhushan — AI/ML Engineer & Data Analyst
**Live portfolio:** https://ayushbhushan-portfolio.vercel.app

![Portfolio banner](public/assets/Ayush-Bhushan-GitHub-Banner.png)

A responsive professional portfolio built around a curated snapshot of 16 public GitHub project repositories, with seamless two-row motion, accessible browsing, project case studies, technical skills, 12 interactive flip cards and downloadable resume. No photograph or avatar. Version 2 includes an interactive headline name reveal, 28 original technology logos in two animated lanes, direct LinkedIn and email links, and 12 experience/research/education cards. The four user-excluded repositories are not listed or bundled. Logo sources are listed in public/tools.json.

## Previous desktop preview (v1)
![Actual deployed homepage](docs/screenshots/AyushBhushan-Portfolio-Desktop.jpg)

![Actual project showcase](docs/screenshots/AyushBhushan-Portfolio-Projects.jpg)

## Local setup
```sh
python -m http.server 8080 --directory public
# open http://localhost:8080
python test.py
node --check public/script.js
```
The Vercel Node function `api/github.js` uses the public GitHub REST API to refresh the public repository count and repository metadata on request with shared CDN caching. The 16-project catalogue and project covers are checked-in snapshots; new eligibility must be reviewed before changing curation. No API keys are required. A failed upstream request does not break the catalogue.

## Project selection
Newest repository IDs used as creation-order proxy. Exclude private, empty, profile and boilerplate-only repositories. NewsLens and AgroVision were empty at selection, and MoneyWise is private. No unrelated repositories were modified. See `verification.md` for results and limitations.

## Deployment
Deploy on Vercel Hobby; framework preset Other, output directory public. The source uses dependency-light HTML/CSS/JavaScript plus a single serverless function rather than the requested Next.js stack, because the local dependency/browser environment was limited. No commercial service is required.

## Assets
- Project visual source provenance is documented in projects.json; otherwise an explicit original project cover.
- Resume in ATS-readable text-based PDF; review details before applying.
- Professional LinkedIn and GitHub banners are included in public/assets.

## Security
No secrets, private repositories, personal address, phone number, personal photograph or unverified contact details are included. Links use public HTTPS destinations. No database, form or paid model calls are required.


## Portfolio v3
- Click an animated technology logo or a project-card technology badge to jump to a filtered project grid; no duplicate technology-button strip.
- Career journey separates experience, internships and five selected certifications with accessible click-to-flip cards.
- The four supplied thumbnails are retained at their original 160-pixel width; other existing images remain unchanged.
- Logo sources: public/tools.json and public/brand-sources.json. Unbranded methods remain text badges. The five user-selected certifications show issuer logos without dates or links, as requested.

## Portfolio v4
Direct section headings, two branded expertise flip cards, scroll-animated career roadmap, separate certification section. Gallery and existing projects unchanged.

## Career roadmap refinements
Separate experience and internship lanes share an animated scroll-driven path. Locally stored organization marks are documented in brand-sources.json.
