import os,io,base64,json,re
from PIL import Image
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../assets/'
im=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
t=open(H+'/../../index.html').read();CH=json.loads(re.search(r'const CHT=(\[.*?\])',t)[1]);CAP=eval(re.search(r"CAP=(\[.*?\])",open(A+'cine.js').read())[1]);F=base64.b64encode(open(A+'serif.woff2','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.set_default_timeout(0);g.on('pageerror',lambda e:print('ERR',e));g.set_content('<body></body>');g.evaluate('j=>{window.ENJ0=j}',json.load(open(H+'/rig_base.json')))
    for f in('paint.js','foes.js','people.js','scene.js','extra.js'):g.add_script_tag(content=open(H+'/'+f).read())
    for n in('parch','wood','road','wall','wallglow'): im(g.evaluate(f'TEX.{n}()')).convert('RGB').save(A+n+'.jpg',quality=86)
    for i in range(10):
        k=im(g.evaluate('a=>chap(...a)',[CH[i],i,CAP[i],F]));k.save(A+f'ch/t{i+1:02d}.webp',quality=90)
        s=Image.open(A+f'st/{i*5+1:02d}.webp').convert('RGB');s=s.resize((320,480),Image.LANCZOS).crop((25,0,295,480)).convert('RGBA');sh=Image.new('RGBA',(270,480));px=sh.load()
        for y in range(480):
            a=int(max(0,min(1,(y-230)/130))*235)
            for x in range(270): px[x,y]=(18,10,8,a)
        s.alpha_composite(sh);s.convert('RGB').save(A+f'ch/c{i+1:02d}.webp',quality=84)
    for k in('k','b','a','m','d','p','foe','orc','ske','zom'): im(g.evaluate(f'lite("{k}")')).resize((1152,512),Image.LANCZOS).save(A+f'lite/{k}.webp',quality=88)
    b.close()
S='/tmp/claude-0/-home-claude/7c4a8727-862f-5635-b545-05be9d8f1070/scratchpad/';o=Image.new('RGB',(1700,1100),(90,90,110));
for i,k in enumerate(('k','b','m','zom')): l=Image.open(A+f'lite/{k}.webp').convert('RGBA').resize((850,378));o.paste(l,(i%2*850,i//2*380),l)
for i in range(4): c=Image.open(A+f'ch/c{i*3+1:02d}.webp').resize((185,330));o.paste(c,(i*190,765))
l=Image.open(A+'ch/t01.webp').convert('RGBA');o.paste(l.resize((560,332)),(780,765),l.resize((560,332)));o.paste(Image.open(A+'parch.jpg').resize((330,330)),(1360,765));o.save(S+'ex.png')
