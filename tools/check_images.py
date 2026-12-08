#!/usr/bin/env python3
"""Checks that the site's images and videos stay organized.

Run from the project root:  python3 tools/check_images.py
Exits 1 if it finds a problem. It reports:
  - a page that points to an image or video file that does not exist
  - an image or video file that no page or tool uses
  - two files with exactly the same content
  - a project image whose name breaks the naming rules (see docs/wiki/site-conventions.md)
"""
import hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA = re.compile(r'\.(webp|png|jpe?g|gif|svg|ico|mp4|pdf|vtt)$', re.I)
TEXT = re.compile(r'\.(html|css|js|mjs|py|md|ya?ml|json)$')
SKIP = ('.claude/', '.impeccable/')
# Allowed names inside assets/img/projects/<slug>/
PROJECT_NAME = re.compile(
    r'^(?P<slug>[a-z0-9-]+)-(?:'
    r'\d+-(?:800|900|1600|full)'   # photo N in one width (800 = old single-size photos)
    r'|film'                        # film or video poster
    r'|hero-\d+'                    # large hero image, by width
    r')\.webp$')

files = subprocess.check_output(['git', 'ls-files'], cwd=ROOT, text=True).split('\n')
media = [f for f in files if MEDIA.search(f) and not f.startswith(SKIP)]
texts = [f for f in files if TEXT.search(f) and not f.startswith(SKIP)]
corpus = {f: open(os.path.join(ROOT, f), encoding='utf-8', errors='ignore').read() for f in texts}
everything = '\n'.join(corpus.values())
problems = []

for f, t in corpus.items():
    for p in set(re.findall(r'(?:assets|marketing)/[\w\-./]+\.(?:webp|png|jpe?g|gif|svg|ico|mp4|pdf|vtt)', t)):
        if not os.path.exists(os.path.join(ROOT, p)):
            problems.append(f'missing file: {p} (used in {f})')

for m in media:
    if os.path.basename(m) not in everything:
        problems.append(f'not used anywhere: {m}')

seen = {}
for m in media:
    digest = hashlib.md5(open(os.path.join(ROOT, m), 'rb').read()).hexdigest()
    if digest in seen:
        problems.append(f'same content: {m} and {seen[digest]}')
    seen.setdefault(digest, m)

for m in media:
    parts = m.split('/')
    if parts[:3] == ['assets', 'img', 'projects'] and len(parts) == 5:
        match = PROJECT_NAME.match(parts[4])
        if not match or match['slug'] != parts[3]:
            problems.append(f'bad name: {m} (expected {parts[3]}-N-900.webp, {parts[3]}-N-1600.webp or {parts[3]}-film.webp)')
    elif parts[:3] == ['assets', 'img', 'projects']:
        problems.append(f'file outside a project folder: {m}')

for p in problems:
    print(p)
print(f'{len(media)} media files checked, {len(problems)} problem(s).')
sys.exit(1 if problems else 0)
