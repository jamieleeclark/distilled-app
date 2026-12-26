"""Checks v1/editions.json before it is published. Prints OK, or every problem found.
Give it an older copy to compare with: python3 check.py old.json"""
import json, os, re, sys
BASE = 'https://jamieleeclark.github.io/distilled-app/v1/'
bad = []
E = json.load(open('v1/editions.json', encoding='utf-8'))
ids = [e.get('id') for e in E]
if len(set(ids)) != len(ids): bad.append('two editions share an id')
for e in E:
    k = e.get('id', '?')
    if not re.fullmatch(r'[a-z0-9-]+', k): bad.append(f'{k}: id')
    for f in ('t', 'sub', 'd', 'idea'):
        if not isinstance(e.get(f), str) or not e[f]: bad.append(f'{k}: {f} is missing')
    if not re.fullmatch(r'\d{4}-\d\d-\d\d', e.get('d', '')): bad.append(f'{k}: date')
    for f in ('tags', 'what', 'IS', 'NOT', 'why', 'steps', 'q'):
        if not isinstance(e.get(f), list): bad.append(f'{k}: {f} is not a list')
    if not e.get('tags') or not e.get('steps'): bad.append(f'{k}: needs tags and steps')
    for s in e.get('steps') or []:
        if not s.get('t') or not isinstance(s.get('p'), str) or not isinstance(s.get('x'), list) or not isinstance(s.get('e'), list): bad.append(f'{k}: a step is incomplete')
    if e.get('img') != f'{BASE}img/{k}.jpg' or not os.path.isfile(f'v1/img/{k}.jpg'): bad.append(f'{k}: picture')
    if not os.path.isfile(f'v1/wid/{k}.jpg'): bad.append(f'{k}: small picture for the widget')
    if e.get('audio') and (e.get('audioUrl') != f'{BASE}audio/{k}.mp3' or not os.path.isfile(f'v1/audio/{k}.mp3')): bad.append(f'{k}: audio')
    if not e.get('audio') and 'audioUrl' in e: bad.append(f'{k}: audioUrl without audio')
    # The short format every edition follows, so people go to the newsletter for the rest.
    words = lambda x: len(re.sub('<[^>]+>', '', x).split())
    if len(e.get('what') or []) != 1 or words(e['what'][0]) > 85: bad.append(f'{k}: what should be one paragraph of about 80 words')
    if (len(e.get('IS') or []), len(e.get('NOT') or [])) not in ((3, 3), (0, 0)): bad.append(f'{k}: IS and NOT should have three points each')
    if any(not x[0].strip() or not x[1].strip() for x in (e.get('IS') or []) + (e.get('NOT') or [])): bad.append(f'{k}: every IS and NOT point needs a heading and a line of text')
    if not 0 < len(e.get('why') or []) <= 3 or sum(words(' '.join(x)) for x in e['why']) > 150: bad.append(f'{k}: why should have at most three headings and 150 words')
    if e.get('off') and e.get('pop'): bad.append(f'{k}: hidden but popular')
if sorted(e['pop'] for e in E if e.get('pop')) != list(range(1, 11)): bad.append('Popular should be 1 to 10')
if len(sys.argv) > 1:
    new = {e['id']: e for e in E}
    for o in json.load(open(sys.argv[1], encoding='utf-8')):
        n = new.get(o['id'])
        if not n: bad.append(f"{o['id']}: has been removed"); continue
        diff = [f for f in set(o) | set(n) if o.get(f) != n.get(f) and f not in ('pop', 'audio', 'audioUrl')]
        if diff: bad.append(f"{o['id']}: changed {diff}")
print('\n'.join(bad) if bad else f'OK, {len(E)} editions')
sys.exit(bool(bad))
