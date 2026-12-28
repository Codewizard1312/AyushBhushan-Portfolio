import json, pathlib, urllib.request, concurrent.futures, re, io
from PIL import Image, ImageDraw, ImageFont
p=pathlib.Path(__file__).parent; d=json.loads((p/'projects.json').read_text()); assets=p/'public/assets';assets.mkdir(exist_ok=True)
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
def run(x):
  url=x['candidate']; x['live']=''; x['verification']='No documented public URL'
  if url:
    try:
      r=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=15); r.text=r.read().decode("utf-8",errors="replace"); r.status_code=r.status; r.ok=r.status==200; title=re.search(r'<title[^>]*>(.*?)</title>',r.text,re.I|re.S); x['verification']=f'HTTP {r.status_code} · '+(title[1].strip()[:100] if title else 'response received');
      if r.ok and 'authentication required' not in r.text.lower()[:3000]: x['live']=url
    except Exception as e: x['verification']='Could not verify public response'
  out=assets/(x['id']+'.webp'); im=None
  if x['imagePath']:
    try:
      u=f"https://raw.githubusercontent.com/Codewizard1312/{x['id']}/{x['branch']}/{x['imagePath']}"; rr=urllib.request.urlopen(u,timeout=15); im=Image.open(io.BytesIO(rr.read())).convert('RGB'); im.thumbnail((960,600)); canvas=Image.new('RGB',(960,600),'#111728');canvas.paste(im,((960-im.width)//2,(600-im.height)//2));im=canvas
    except Exception: im=None
  if im is None:
    im=Image.new('RGB',(960,600),'#101727');draw=ImageDraw.Draw(im)
    for i in range(64):
      y=i*10; draw.line((0,y,960,y),fill=(16+i//7,23+i//6,39+i//3))
    for i in range(6): draw.ellipse((650+i*26,100+i*26,900-i*12,350-i*12),outline='#34496d',width=2)
    draw.text((62,75),'AYUSH BHUSHAN  /  PROJECT',font=font(24),fill='#8ae4e1');draw.text((62,235),x['title'][:28],font=font(51),fill='white');draw.text((64,320),x['category'],font=font(30),fill='#b5c3db');draw.text((64,500),'PROJECT COVER · NOT A SCREENSHOT',font=font(22),fill='#8ae4e1');x['imageType']='Original project cover'
  im.save(out,'WEBP',quality=78);x['image']='assets/'+out.name
  return x
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex: d=list(ex.map(run,d))
(p/'public/projects.json').write_text(json.dumps(d,indent=2));print([(x['title'],x['verification'],x['imageType']) for x in d])
