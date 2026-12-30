"""Pruebas de expresiones Timelion que no requieran ES."""
import sys, requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else 'http://10.80.173.184:5601'
headers = {'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json', 'kbn-xsrf': 'true'}

exprs = [
    '.math(1,2,+)',
    '.show()',
    '.es(*)',
    '.q("*")',
    '.holt(.es(*)*)',
]

for expr in exprs:
    body = {"sheets": [expr], "time": {"from": "now-15m", "to": "now"}}
    try:
        r = requests.post(TARGET + '/api/timelion/run', json=body, timeout=10, headers=headers)
        print(f'  {expr}: HTTP {r.status_code} | {r.text[:200]}')
    except Exception as e:
        print(f'  {expr}: ERROR {e}')
