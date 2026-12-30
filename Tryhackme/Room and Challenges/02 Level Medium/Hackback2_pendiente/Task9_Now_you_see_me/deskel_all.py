import requests, re, os, subprocess

base = 'https://deskel.github.io'
r = requests.get(base + '/posts/thm/hackback-2019', timeout=20)
imgs = sorted(set(re.findall(r'/assets/images/THM/2020-08-11-hackback-2019/[^"\']+?\.(?:png|jpg|webp)', r.text)))
out = r'C:\Users\pente\AppData\Local\Temp\opencode\deskel_imgs'
os.makedirs(out, exist_ok=True)
tess = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
for rel in imgs:
    if 'task-11' not in rel:
        continue
    fn = os.path.join(out, rel.split('/')[-1])
    if not os.path.exists(fn):
        rr = requests.get(base + rel, timeout=20)
        open(fn, 'wb').write(rr.content)
    ocr = subprocess.run([tess, fn, 'stdout'], capture_output=True, text=True).stdout.strip()
    print('===', rel, os.path.getsize(fn), 'OCR:', repr(ocr[:600]), flush=True)
