"""Build schedule.json: one ready-to-schedule entry per approved post. usage: schedule.py <media-ids.txt>"""
import json, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
posts = {p['id'][:2]: p for p in json.loads((root / 'src/posts.json').read_text())['posts']}
media = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    n, *ids = line.split()
    kind = 'video' if ids[0] == 'video' else 'image'
    media[n] = [{'type': kind, 'id': i} for i in ids if i != 'video']
days = [('2026-12-30', '15 14 13 12 11 10'), ('2026-12-31', '09 08 07 06 05 04'), ('2027-01-01', '03 02 01')]
shows_model = {'01', '04', '06', '07', '13'}  # looks AI-made: request Instagram's AI info label
hours = [11, 13, 15, 17, 19, 21]
out = []
for day, nums in days:
    for h, n in zip(hours, nums.split()):
        p = posts[n]
        text = '\n\n'.join([p['en'], p['he'], p['tags']])
        assert len(text) <= 2200 and text.count('#') <= 30, n
        out.append({'post': p['id'], 'publishAt': f'{day}T{h:02d}:00:00+02:00', 'media': media[n], 'text': text,
                    'isAiGenerated': n in shows_model})
assert len(out) == len(posts) == 15
(root / 'schedule.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
for e in out: print(e['publishAt'], e['post'], len(e['media']), e['media'][0]['type'], len(e['text']))
