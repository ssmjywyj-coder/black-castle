# 그림 전부 다시 만들기: python3 build.py faces jobs fg icons story title icon forge
import sys,os,io,base64
from PIL import Image
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../assets/';R=H+'/../../'
im=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
what=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.set_default_timeout(0);g.on('pageerror',lambda e:print('ERR',e));g.set_content('<body></body>')
    import json;g.evaluate('j=>{window.ENJ0=j}',json.load(open(H+'/rig_base.json')))
    for f in('paint.js','foes.js','people.js','scene.js'):g.add_script_tag(content=open(H+'/'+f).read())
    J=lambda e:im(g.evaluate(e))
    sv=lambda i,n,s=None,q=86:(i.resize(s,Image.LANCZOS) if s else i).save(A+n,quality=q,method=6)
    for w in what:
        if w=='faces': sv(J('faces()'),'faces.webp',(5328,144),88)
        if w=='jobs': sv(J('jobsImg()'),'jobs.webp',(2000,540))
        if w=='fg':
            for n,s in dict(knight=(480,620),berserker=(612,620),archer=(596,620),mage=(620,620),assassin=(620,620)).items(): sv(J(f'fgImg("{n}")'),f'fg_{n}.webp',s)
        if w=='icons':
            for n,s in dict(items=(2560,160),gear=(1008,168),weps=(1300,260),crests=(768,128),chest=(480,190),cape=(256,512)).items(): sv(J(f'ICON.{n}()'),n+'.webp',s,90)
        if w.startswith('story'):
            rg=range(1,51) if w=='story' else [int(w[5:])]
            for i in rg:
                try: sv(J(f'story({i})').convert('RGB'),f'st/{i:02d}.webp',None,80)
                except Exception as e: print('ERR',i,str(e)[:300])
            if w=='story':
                t=Image.new('RGB',(1200,900))
                for i in range(50): t.paste(Image.open(A+f'st/{i+1:02d}.webp').convert('RGB').resize((120,180),Image.LANCZOS),(i%10*120,i//10*180))
                t.save(A+'st/thumbs.webp',quality=82)
        if w=='title':
            sv(J('title(900,1598)').convert('RGB'),'title2.webp',None,82);J('title(1600,1093)').convert('RGB').save(A+'title_w.jpg',quality=80)
        if w=='icon':
            i=J('icon()').convert('RGB')
            for s in(512,192,180): i.resize((s,s),Image.LANCZOS).save(R+f'icon{s}.png',optimize=True)
        if w=='forge':
            sv(J('forge(760,847,0)').convert('RGB'),'forge.webp');sv(J('forge(720,737,1)').convert('RGB'),'forge2.webp')
    b.close()
