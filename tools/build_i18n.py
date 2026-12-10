"""Build the English and French pages from the Hebrew sources.

Run from the project root:  python3 tools/build_i18n.py
- Hebrew sources: index.html and the inner pages in PAGES (projects, markets, about, club).
- Puts the language switcher and the hreflang links on every Hebrew page (idempotent).
- Writes en/<page> and fr/<page>, translated with the table in tools/i18n_home.py.
- Fails loudly if any Hebrew text is left untranslated, so the three languages never drift apart.
  A table row that no page uses any more is only reported (rows can be cleaned up later).
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from i18n_home import T, HEAD, NB, NN

ROOT = pathlib.Path(__file__).resolve().parent.parent
HE_RE = re.compile('[֐-׿]')
PAGES = ['index.html', 'projects.html', 'markets.html', 'about.html', 'club.html']

LABEL = {'he': 'שפה', 'en': 'Language', 'fr': 'Langue'}
NAMES = [('he', 'עב', 'עברית'), ('en', 'EN', 'English'), ('fr', 'FR', 'Français')]


def href(page, src, target):
    """Relative link from a page in language `src` to the same page in language `target`."""
    up = '' if src == 'he' else '../'
    return f'{up}{page}' if target == 'he' else f'{up}{target}/{page}'


def switcher(page, lang):
    out = []
    for code, short, full in NAMES:
        cur = ' aria-current="true"' if code == lang else ''
        out.append(f'<a href="{href(page, lang, code)}" hreflang="{code}" lang="{code}"{cur}>'
                   f'<span aria-hidden="true">{short}</span><span class="sr">{full}</span></a>')
    return f'<nav class="lang" aria-label="{LABEL[lang]}">' + ''.join(out) + '</nav>'


def alternates(page, lang):
    # Relative for now; switch to absolute URLs once the site has its own domain.
    links = [f'<link rel="alternate" hreflang="{c}" href="{href(page, lang, c)}">' for c, _, _ in NAMES]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{href(page, lang, "he")}">')
    return '\n'.join(links)


def add_chrome(s, page, lang):
    s = re.sub(r'<nav class="lang".*?</nav>', '', s, flags=re.S)
    s = re.sub(r'[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n?', '', s)
    s = s.replace('<div class="nav__actions">', '<div class="nav__actions">\n      ' + switcher(page, lang), 1)
    s = re.sub(r'\n[ \t]*\n(\s*<nav class="lang")', r'\n\1', s)
    s = s.replace('<link rel="icon"', alternates(page, lang) + '\n<link rel="icon"', 1)
    return s


def french_typography(html):
    def text(t):
        t = re.sub(r' ([:])', NB + r'\1', t)
        t = re.sub(r' ([;!?])', NN + r'\1', t)
        t = t.replace('« ', '«' + NB).replace(' »', NB + '»')
        t = re.sub(r'(\d) ([%€₪])', r'\1' + NB + r'\2', t)
        t = re.sub(r'(\d) (\d{3})\b', r'\1' + NN + r'\2', t)
        t = re.sub(r'(\d) h (\d)', r'\1' + NB + 'h' + NB + r'\2', t)
        t = re.sub(r'(\d) (h|min)\b', r'\1' + NB + r'\2', t)
        t = t.replace('Tel-Aviv', '<span class="nowrap">Tel-Aviv</span>')
        return t
    parts = re.split(r'(<[^>]+>)', html)
    in_script = False
    for i, p in enumerate(parts):
        if p.startswith('<'):
            low = p.lower()
            if low.startswith('<script') or low.startswith('<style'):
                in_script = True
            elif low.startswith('</script') or low.startswith('</style'):
                in_script = False
            parts[i] = re.sub(r'((?:alt|aria-label|content|title)=")([^"]*)(")',
                              lambda m: m.group(1) + text(m.group(2)) + m.group(3), p)
        elif not in_script:
            parts[i] = text(p)
    out = ''.join(parts)
    return re.sub(r'\b(\d)e trimestre', r'\1<sup>e</sup> trimestre', out)


def build(page, lang, he, used):
    s = he
    col = 1 if lang == 'en' else 2
    for i, row in enumerate(T):
        if row[0] in s:
            used.add(i)
            s = s.replace(row[0], row[col])
    head = HEAD[lang].get(page)
    if head is None:
        sys.exit(f'[{lang}] no title and description for {page} in HEAD (tools/i18n_home.py)')
    s = s.replace('<html lang="he" dir="rtl"', f'<html lang="{lang}" dir="ltr"', 1)
    s = re.sub(r'<title>[^<]*</title>', lambda m: f'<title>{head["title"]}</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + head['desc'], s, count=1)
    s = re.sub(r'(<meta property="og:locale" content=")[^"]*', lambda m: m.group(1) + HEAD[lang]['locale'], s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + head['title'], s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + head.get('og', head['desc']), s, count=1)
    s = re.sub(r'(?<=["\s,(])assets/', '../assets/', s)
    s = add_chrome(s, page, lang)
    if lang == 'fr':
        s = french_typography(s)
    # Only the language switcher may still carry Hebrew.
    check = re.sub(r'<nav class="lang".*?</nav>', '', s, flags=re.S)
    left = [l.strip()[:90] for l in check.split('\n') if HE_RE.search(l)]
    if left:
        sys.exit(f'[{lang}/{page}] untranslated Hebrew left:\n  ' + '\n  '.join(left))
    out = ROOT / lang / page
    out.parent.mkdir(exist_ok=True)
    out.write_text(s, encoding='utf-8')
    print(f'{lang}: {out.relative_to(ROOT)} written')


used = set()
for page in PAGES:
    path = ROOT / page
    if not path.exists():
        continue
    he = add_chrome(path.read_text(encoding='utf-8'), page, 'he')
    path.write_text(he, encoding='utf-8')
    for lang in ('en', 'fr'):
        build(page, lang, he, used)
unused = len(T) - len(used)
if unused:
    print(f'note: {unused} translation rows are not used by any page')
