"""Enumeración de Elasticsearch sin autenticación (HackBack2 Task 11)."""
import json, sys, requests

HOST = sys.argv[1] if len(sys.argv) > 1 else 'http://10.80.173.184:9200'
S = requests.Session()
S.headers.update({'User-Agent': 'Mozilla/5.0'})

def get(path, **kw):
    r = S.get(HOST + path, timeout=30, **kw)
    r.raise_for_status()
    return r.text if 'json' not in r.headers.get('content-type', '') else r.json()

print('=== ROOT ===')
print(json.dumps(get('/'), indent=2))
print('=== INDICES ===')
print(get('/_cat/indices?v'))

for idx in ['.kibana', 'messages']:
    print(f'=== MAPPING {idx} ===')
    print(json.dumps(get(f'/{idx}/_mapping'), indent=2))
    print(f'=== DOCS {idx} ===')
    data = get(f'/{idx}/_search?size=1000&pretty=true')
    hits = data.get('hits', {}).get('hits', [])
    print('total', data.get('hits', {}).get('total'), 'returned', len(hits))
    for h in hits:
        print(h['_id'], json.dumps(h['_source'], ensure_ascii=False))
