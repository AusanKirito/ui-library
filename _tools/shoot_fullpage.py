#!/usr/bin/env python3
"""整页截图：python3 shoot_fullpage.py file.html out.png width [scale]（先量高度再截）"""
import sys,subprocess,shutil,re
from pathlib import Path
C=shutil.which("google-chrome") or shutil.which("chromium")
f,out,w=Path(sys.argv[1]).resolve(),sys.argv[2],int(sys.argv[3]); sc=sys.argv[4] if len(sys.argv)>4 else "1"
dom=subprocess.run([C,"--headless=new","--no-sandbox","--disable-gpu",f"--window-size={w},800","--virtual-time-budget=5000","--dump-dom",
 f.as_uri()],capture_output=True,text=True).stdout
# 用 JS 量高度：写临时副本
t=f.with_name(".h.html"); t.write_text(f.read_text().replace("</body>","<script>document.title=document.documentElement.scrollHeight</script></body>"))
d=subprocess.run([C,"--headless=new","--no-sandbox","--disable-gpu",f"--window-size={w},800","--virtual-time-budget=5000","--dump-dom",t.as_uri()],capture_output=True,text=True).stdout
t.unlink(); h=int(re.search(r"<title>(\d+)</title>",d).group(1))
subprocess.run([C,"--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}",f"--force-device-scale-factor={sc}","--virtual-time-budget=5000",f"--screenshot={out}",f.as_uri()],check=True,capture_output=True)
print(out,w,h)
