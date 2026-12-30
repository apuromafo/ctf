import requests

qs = ['alwaysThinkoutsideTheBox', 'key=hey iv=seed', 'Think outside the box hackback2']
for q in qs:
    try:
        r = requests.get('https://sourcegraph.com/.api/search/stream',
                         params={'q': 'context:global ' + q},
                         timeout=25, headers={'User-Agent': 'Mozilla/5.0'})
        print('==', q, r.status_code, len(r.content), flush=True)
        for line in r.text.splitlines()[:20]:
            if any(k in line.lower() for k in ['match', 'repository', 'error']):
                print(' ', line[:300], flush=True)
    except Exception as e:
        print('ERR', q, e, flush=True)
