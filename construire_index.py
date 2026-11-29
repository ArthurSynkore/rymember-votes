"""Rassemble lots/*/lot.json et votes/*.json en un seul index.json lu par la page (lancé tout seul par GitHub Actions à chaque push)."""
import json, os, glob
R = os.path.dirname(os.path.abspath(__file__))
lots = []
for f in sorted(glob.glob(os.path.join(R, 'lots', '*', 'lot.json'))):
    try: L = json.load(open(f))
    except Exception: continue
    lid = os.path.basename(os.path.dirname(f))
    L['id'] = lid
    for it in L.get('items', []): it['video'] = f"lots/{lid}/{os.path.basename(it['video'])}"
    pm = os.path.join(os.path.dirname(f), 'propositions.md')
    L['propositions'] = [l.strip()[2:] for l in open(pm)] if os.path.exists(pm) else []
    lots.append(L)
lots.sort(key=lambda m: m.get('cree', ''), reverse=True)
votes = {}
for f in glob.glob(os.path.join(R, 'votes', '*.json')):
    try: v = json.load(open(f))
    except Exception: continue
    k = f"{v.get('lot')}__{int(v.get('num', 0)):03d}"
    if k not in votes or v.get('at', 0) > votes[k].get('at', 0): votes[k] = v
json.dump({'lots': lots, 'votes': votes}, open(os.path.join(R, 'index.json'), 'w'), ensure_ascii=False)
print(len(lots), 'lots,', len(votes), 'plans votés')
