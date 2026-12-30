import requests, re

r = requests.get('https://deskel.github.io/thm/', timeout=20)
for m in re.finditer(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', r.text):
    s = m.group(1) + ' | ' + m.group(2)
    if any(k in s.lower() for k in ['hackback', 'stego', 'back']):
        print(s)
