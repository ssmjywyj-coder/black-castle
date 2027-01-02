import sys,io,base64,json
from PIL import Image
from playwright.sync_api import sync_playwright
import os
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../assets/'
SZ=dict(town=(1000,1777),night=(900,1350))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);g=b.new_page();g.set_default_timeout(0);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print(m.text))
    g.goto('http://localhost:8123/tools/art/ground.html');g.wait_for_function('window.ready')
    for n in sys.argv[1:] or ['town','gate','forest','pass','swamp','ruins','night']:
        try:u=g.evaluate('n=>makeBg(n)',n)
        except Exception as e: print('ERR',n,str(e)[:500]);continue
        Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize(SZ.get(n,(1000,1500)),Image.LANCZOS).save(A+f'bg_{n}.webp',quality=84,method=6)
    b.close()
fs=['town','gate','forest','pass','swamp','ruins','night'];s=Image.new('RGB',(7*285,500))
for i,n in enumerate(fs): s.paste(Image.open(A+f'bg_{n}.webp').convert('RGB').resize((281,500 if n=='town' else 422)),(i*285,0))
s.save('/tmp/claude-0/-home-claude/7c4a8727-862f-5635-b545-05be9d8f1070/scratchpad/bg.png')
