import sys,glob,html,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); M=__import__(sys.argv[1] if len(sys.argv)>1 else 'textos')
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/robisonsouza/'; ex=[e for e in glob.glob('/root/.cache/**/chrome-headless-shell',recursive=True)+glob.glob('/opt/**/chrome-headless-shell',recursive=True)+glob.glob('/opt/**/chrome',recursive=True) if os.path.isfile(e)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=ex[0] if ex else None,args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1200,'height':630})
    for s,a in M.A.items():
        v=f'/mnt/user-data/outputs/{M.PASTA if hasattr(M,"PASTA") else "jovens-31-12"}/{a["video"]}.jpg'
        im=Image.open(v if os.path.exists(v) else R+'assets/social/videos-2027/'+a['video']+'.jpg'); w,h=im.size; im.crop((0,int(h*.335),w,int(h*.75))).save('/tmp/arte.jpg',quality=94)
        t=a['h1']; f=56 if len(t)<62 else 50
        open('/tmp/capa.html','w').write(f'''<meta charset=utf-8><style>@font-face{{font-family:F;src:url(file://{R}assets/fonts/fraunces.woff2)}}@font-face{{font-family:M;src:url(file://{R}assets/fonts/montserrat.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#f3eee8;position:relative;overflow:hidden;border-top:12px solid #a96f43;border-bottom:12px solid #22313d}}img.a{{position:absolute;right:0;top:0;height:606px;width:560px;object-fit:cover}}.g{{position:absolute;right:440px;top:0;width:130px;height:606px;background:linear-gradient(90deg,#f3eee8 8%,#f3eee800)}}.k{{position:absolute;left:60px;top:112px;font:700 22px M;color:#a96f43;letter-spacing:.5px}}h1{{position:absolute;left:60px;top:152px;width:570px;font:600 {f}px/1.14 F;color:#1c2536}}.u{{position:absolute;left:60px;bottom:34px;font:600 22px M;color:#4a4f58}}.l{{position:absolute;left:58px;top:24px;height:50px}}</style><img class=a src="file:///tmp/arte.jpg?{s}"><div class=g></div><img class=l src="file://{R}assets/logo-horizontal.png"><div class=k>JOVENS E JUSTIÇA</div><h1>{html.escape(t)}</h1><div class=u>robisonsouza.com.br</div>''')
        g.goto('file:///tmp/capa.html'); g.wait_for_timeout(500); g.screenshot(path='/tmp/capa.png'); Image.open('/tmp/capa.png').convert('RGB').save(f'{R}assets/capas/{s}.webp',quality=84); Image.open('/tmp/capa.png').convert('RGB').resize((600,315)).save(f'/tmp/cj_{s[:12]}.jpg')
