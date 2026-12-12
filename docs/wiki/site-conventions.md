# Site conventions

As of Matanosh/Matan@3fb2178 (2026-11-16):
- Hebrew index.html is the source; tools/build_i18n.py builds en/ and fr/ from the table in tools/i18n_home.py and fails on any missing string. tools/build_legal.py does the legal pages.
- Project presentation apps live in present/<name>/index.html (Hebrew source), styled by assets/css/present.css and driven by assets/js/present.js; tools/build_projects.py builds their en/fr versions too (PAGES table) (2026-11-21).
- Project landing pages live in projects/<name>.html (Hebrew source). tools/build_projects.py builds en/projects/ and fr/projects/ from tools/i18n_projects.py plus the home table; run it after tools/build_i18n.py and after any Hebrew change to a project page (2026-11-21).
- Prices use a `.project__price` line under the status; currencies as given by the owner (EUR, USD, AED shown as "דירהם").
- After each change: axe check, Playwright pass at phone and desktop sizes in all three languages, commit, push, trigger the Render deploy, republish the Claude artifact copy.
- 2026-11-15: Lesson: test the phone menu after scrolling, not only at the top (bug fixed in commit 55ec011).

## Images and videos (2026-12-08)

Where each kind of file lives:
- `assets/img/projects/<slug>/`: one folder per project. Photos are `<slug>-N-900.webp` and `<slug>-N-1600.webp`. The film or video poster is `<slug>-film.webp`. The large opening images are `<slug>-N-full.webp` and `<slug>-hero-<width>.webp`. Older single-size photos (GALE, E11EVEN) are `<slug>-N-800.webp`.
- `assets/img/team/`: one photo per person, `<first-name>.webp`.
- `assets/img/press/`: press clippings and TV thumbnails.
- `assets/img/club/`: VIP club video posters (`club-poster-<lang>.webp`, `club-presenter-poster.webp`).
- `assets/img/` itself holds only site-wide files: `favicon.png`, `og.jpg` (share preview), `msgroup-logo.png`.
- `assets/video/`: the site's videos. `assets/press/`: press PDFs. `marketing/`: material made for outside the site.

Before each commit, run `python3 tools/check_images.py`. It finds missing files, unused files, duplicates and badly named project images.

Related: [hosting-and-domain](hosting-and-domain.md).

## Claude tooling (2026-12-12)

- Merged into main from earlier session branches: israeli-social-content (PR 8), israeli-telegram-business-bot, algorithm-mode and tools/docx-review-writer-generic (PR 4), Kapso WhatsApp skills (PR 3; real files in `.agents/skills/`, symlinked from `.claude/skills/`), spec-kit skills with `.specify/` and the project constitution, the claude-seo plugin, and the craft design skills (skills only).
- Not merged: the Azure presentation pages and homepage changes on ccr-d459e5b6-0oxm02 (site content, needs the owner's review), and hebrew-document-generator (already installed for the owner as a plugin; a second copy would duplicate it).
- `.mcp.json` combines three Israeli data servers (data-gov-il, boi-exchange, israel-statistics), versions pinned, `-y` so npx never waits for input. Each needs one approval on first use.
- Every skill has a valid SKILL.md whose `name` matches its folder; the three hooks were run against sample input and work.
- 2026-12-12: Live-tested: boi-exchange and data-gov-il answer. israel-statistics needs host api.cbs.gov.il (added to the cloud environment's allowlist) and `NODE_USE_ENV_PROXY=1`, because it uses Node's built-in fetch, which ignores the proxy otherwise; the flag does nothing where there is no proxy.
