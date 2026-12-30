"""Pruebas de formato del endpoint /api/timelion/run de Kibana 6.4.2."""
import sys, requests, json

TARGET = sys.argv[1] if len(sys.argv) > 1 else 'http://10.80.173.184:5601'

tests = [
    # Expresión simple
    ({"sheets": [".es(*)"], "time": {"from": "now-15m", "to": "now"}}, "simple .es(*)"),
    # Con label
    ({"sheets": [".es(*).label('test')"], "time": {"from": "now-15m", "to": "now"}}, "con label"),
    # Sin time
    ({"sheets": [".es(*)"]}, "sin time"),
    # sheets como array de objetos
    ({"sheets": [{"expression": ".es(*)"}], "time": {"from": "now-15m", "to": "now"}}, "sheets como objetos"),
]

headers_base = {'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json', 'kbn-xsrf': 'true'}

for body, desc in tests:
    print(f'\n=== {desc} ===')
    for use_xsrf in [True, False]:
        h = dict(headers_base)
        if not use_xsrf:
            h.pop('kbn-xsrf', None)
        try:
            r = requests.post(TARGET + '/api/timelion/run', json=body, timeout=15, headers=h)
            print(f'  xsrf={use_xsrf}: HTTP {r.status_code} | {r.text[:200]}')
        except Exception as e:
            print(f'  xsrf={use_xsrf}: ERROR {e}')
