<!--
Sync Impact Report
- Version change: (unratified template) → 1.0.0
- Principles defined (all new):
  I. Hebrew Source, Faithful Translations (RTL + EN/FR LTR)
  II. Accessibility First (WCAG 2.1 AA)
  III. No Build Step, Plain Files
  IV. Privacy by Default (No Third-Party Trackers)
  V. Honest Content
- Added sections: Technical Constraints; Development Workflow & Quality Gates; Governance
- Removed sections: none
- Templates: plan/spec/tasks templates read this file at runtime; no template edits required.
- Deferred TODOs:
  - TODO(GOOGLE_FONTS): pages load fonts from fonts.googleapis.com, a third-party request
    that conflicts with Principle IV. Self-host the fonts in assets/ to comply.
  - User input described the site as "bilingual EN/FR"; the repo is Hebrew-primary with EN/FR
    generated from it. Principle I follows the repo. Confirm with the owner.
-->

# MS Group Global Website Constitution

## Core Principles

### I. Hebrew Source, Faithful Translations

- The Hebrew site (repo root, `lang="he"`, `dir="rtl"`) is the source of truth for all content.
- The English (`/en/`) and French (`/fr/`) sites MUST be full, equal versions: every page,
  section and form that exists in Hebrew MUST exist in both, with `lang` and `dir="ltr"` set.
- EN/FR pages MUST be produced by `tools/build_i18n.py` and `tools/build_legal.py`; both MUST be
  re-run after any Hebrew text change, and a failed string match MUST be fixed, not bypassed.
- Every page MUST link to its counterparts in the other two languages and declare them with
  `hreflang` alternates.

Rationale: the audience reads Hebrew first; translations drift unless generated from one source.

### II. Accessibility First (WCAG 2.1 AA)

- Every page, in all three languages, on phone and desktop, MUST meet WCAG 2.1 Level AA.
- Required at minimum: semantic landmarks and heading order; text alternatives for meaningful
  images; full keyboard operation with visible focus; text contrast ≥ 4.5:1 (≥ 3:1 for large
  text and UI parts); labelled form fields with announced errors; no content lost at 200% zoom
  or 320px width.
- Scroll-driven and animated effects MUST respect `prefers-reduced-motion` and MUST NOT be the
  only way to reach content.
- The accessibility statement pages (`accessibility.html` in each language) MUST stay accurate
  to the site's real state.

Rationale: accessibility is a legal duty in Israel and a mark of the premium standard the brand
promises.

### III. No Build Step, Plain Files

- The published site MUST be plain static HTML, CSS and JavaScript that works when its files are
  served as they are: no bundler, transpiler, framework runtime or server code.
- Deployment MAY only copy files (see `render.yaml`). Local helper scripts in `tools/` MAY
  generate committed HTML (translations, checks), but their output MUST be committed and readable
  as plain files.
- New dependencies loaded by pages MUST be vendored into `assets/`, not pulled from a CDN.

Rationale: the owner edits through Claude, not as a developer; the site must host anywhere for
free and every page must stay editable as a plain file.

### IV. Privacy by Default (No Third-Party Trackers)

- Pages MUST NOT load analytics, ad pixels, session recorders, social widgets or any other
  third-party tracking script, iframe or beacon.
- Pages MUST NOT make requests to third-party hosts at load time; fonts, images and scripts are
  served from the site's own origin.
- The site MUST NOT set non-essential cookies or use browser storage to identify visitors.
- Any personal data collected (the consultation form) MUST go only where the privacy policy says,
  and the privacy pages MUST be updated in the same change that alters data handling.
- Any exception requires a constitution amendment naming the host, the data it receives and why.

Rationale: investors trust a firm that does not sell them out; fewer third parties also means
fewer legal and performance risks.

### V. Honest Content

- The site MUST NOT present invented facts: prices, figures, project details, testimonials,
  contacts and company claims MUST come from the owner or a named source.
- A feature that is not wired up MUST NOT pretend to work (e.g. a form whose destination is
  undecided MUST NOT claim the request was sent).
- AI-generated images MUST follow `docs/policies/ai-images-policy.md`.

Rationale: credibility is the product; one false number undoes the professional first impression.

## Technical Constraints

- Platform: static site on Render (`render.yaml`), domain `global.msgp.co.il`.
- Languages: Hebrew (RTL, root), English (`/en/`), French (`/fr/`).
- Layouts MUST work in both directions; prefer logical CSS properties (`margin-inline-start`, etc.)
  over physical left/right.
- No horizontal page scroll at any width from 320px upward.
- Brand tokens, type and components follow `DESIGN.md`; product facts follow `PRODUCT.md`.

## Development Workflow & Quality Gates

Before a change is published:

1. If Hebrew text changed, `tools/build_i18n.py` and `tools/build_legal.py` have been run and
   their output committed.
2. `node tools/site_check.mjs` passes for all pages × languages × {phone, desktop}: no JS errors,
   no broken local files, no horizontal scroll, working phone menu, and no axe-core violations
   at WCAG AA (axe-core MUST be installed for the gate to count).
3. A network check confirms no request leaves the site's own origin (Principle IV).
4. New claims or figures are traced to a source (Principle V).

Work is tracked in GitHub Issues on `Matanosh/Matan` (see `docs/agents/issue-tracker.md`).

## Governance

- This constitution overrides other practice documents where they conflict; `PRODUCT.md`,
  `DESIGN.md` and `CLAUDE.md` give runtime guidance within it.
- Every spec, plan and review MUST check compliance with the five principles; any deviation MUST
  be written down with its reason in the plan's complexity/deviation section and approved by the
  owner.
- Amendments: edit this file through `/speckit-constitution`, state the reason, get the owner's
  approval, and commit with a message naming the new version.
- Versioning: MAJOR for removing or redefining a principle; MINOR for a new principle or section
  or materially wider guidance; PATCH for wording and clarifications.

**Version**: 1.0.0 | **Ratified**: 2026-12-10 | **Last Amended**: 2026-12-10
