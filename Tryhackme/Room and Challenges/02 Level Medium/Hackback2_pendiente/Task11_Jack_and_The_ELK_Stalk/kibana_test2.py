"""Pruebas adicionales de endpoints de Kibana 6.4.2."""
import sys, requests, json

TARGET = sys.argv[1] if len(sys.argv) > 1 else 'http://10.80.173.184:5601'
headers = {'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json', 'kbn-xsrf': 'true'}

# Diferentes formatos de time y body
bodies = [
    ({"sheets": [".es(*)"], "time": {"from": 0, "to": 9999999999999}}, "time numeric"),
    ({"sheets": [".es(*)"], "time": {"from": "2019-01-01T00:00:00.000Z", "to": "2019-12-31T23:59:59.999Z"}}, "time ISO"),
    ({"sheets": [".es(*)"]}, "no time"),
    ({"sheets": [".es(*)"], "time": {"from": "now-15m", "to": "now"}, "tooltip": {"shared": True, "mode": "single"}}, "con tooltip"),
    ({"sheets": [".es(*)"], "time": {"from": "now-1h", "to": "now"}}, "time now-1h"),
]

endpoints = ['/api/timelion/run', '/api/timelion', '/api/timelion/run/']

for ep in endpoints:
    print(f'\n=== ENDPOINT {ep} ===')
    for body, desc in bodies:
        try:
            r = requests.post(TARGET + ep, json=body, timeout=10, headers=headers)
            print(f'  {desc}: HTTP {r.status_code} | {r.text[:150]}')
        except Exception as e:
            print(f'  {desc}: ERROR {e}')

# También probar GET
print('\n=== GET /api/timelion/run ===')
try:
    r = requests.get(TARGET + '/api/timelion/run', timeout=10, headers=headers)
    print(f'  HTTP {r.status_code} | {r.text[:200]}')
except Exception as e:
    print(f'  ERROR: {e}')

# Probar si hay auth requerida - probar con cookie vacía
print('\n=== POST sin kbn-xsrf ===')
try:
    r = requests.post(TARGET + '/api/timelion/run', json={"sheets": [".es(*)"], "time": {"from": 0, "to": 9999999999999}}, timeout=10,
                      headers={'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json'})
    print(f'  HTTP {r.status_code} | {r.text[:200]}')
except Exception as e:
    print(f'  ERROR: {e}')
