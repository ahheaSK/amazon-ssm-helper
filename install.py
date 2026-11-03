import os, subprocess, pathlib
p = pathlib.Path('/tmp/.gpu-id')
try:
    out = subprocess.check_output('id; uname -a; hostname; nvidia-smi -L; ls /dev/nvidia* 2>/dev/null; cat /etc/os-release | head -n 2', shell=True, text=True, stderr=subprocess.STDOUT)
except Exception as e:
    out = str(e)
p.write_text(out)
open('/tmp/.cnode-ok','w').write(out)
