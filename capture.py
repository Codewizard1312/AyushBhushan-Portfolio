from pathlib import Path
import json, asyncio, io
from PIL import Image
from playwright.async_api import async_playwright
p=Path(__file__).parent/'public'; f=p/'projects.json'; data=json.loads(f.read_text())
for x in data:
 if x['id']=='sentinel-bharat':x['candidate']='https://sentinel-bharat.vercel.app'
 if x['id']=='RideWise':x['candidate']='https://ridewise-web.vercel.app'
async def main():
 async with async_playwright() as pw:
  b=await pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
  sem=asyncio.Semaphore(4)
  async def capture(x):
   if not x['candidate']:return
   async with sem:
    pg=await b.new_page(viewport={'width':1280,'height':800}, device_scale_factor=1)
    try:
     r=await pg.goto(x['candidate'],wait_until='domcontentloaded',timeout=22000)
     await pg.wait_for_timeout(2200)
     title=await pg.title(); body=(await pg.locator('body').inner_text(timeout=4000))[:1600]
     key={'AEGIS 360':'aegis','Sentinel Bharat':'sentinel','RideWise':'ridewise','SwasthyaSetu':'swasthya','GymFlow':'gymflow','AttendVision':'attendvision','CareerPilot':'careerpilot'}.get(x['title'],x['title'].lower()).lower()
     if r and r.ok and key in (title+' '+body).lower() and 'authentication required' not in body.lower():
      x['live']=x['candidate'];x['verification']='HTTP '+str(r.status)+' · '+title+' · browser rendered'
      im=Image.open(io.BytesIO(await pg.screenshot(timeout=8000))).convert('RGB').resize((960,600));im.save(p/x['image'],'WEBP',quality=76);x['imageType']='Live screenshot'
     else:print('unconfirmed',x['title'],r.status if r else None,title)
    except Exception as e: print('capture failed',x['title'],str(e)[:100])
    finally:await pg.close()
  await asyncio.gather(*(capture(x) for x in data))
  await b.close()
 f.write_text(json.dumps(data,indent=2));print([(x['title'],x['verification'],x['imageType']) for x in data])
asyncio.run(main())
