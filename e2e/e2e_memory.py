# משחק זיכרון: משחקים שלמים, פסילה, הצצה, רענון באמצע וכל הגדלים. הרצה: python3 -u e2e/e2e_memory.py <תיקיית הפרויקט>. פורט 3392
import asyncio,subprocess,sys,os,json
from playwright.async_api import async_playwright as P
ROOT=os.path.abspath(sys.argv[1]);U='http://localhost:3392/'
async def main():
  subprocess.run(['node',ROOT+'/build-demo.js','/tmp/mem.html',U],check=True);srv=subprocess.Popen(['node',ROOT+'/e2e/broker.js','3392','/tmp/mem.html']);await asyncio.sleep(.7);errs=[]
  try:
   async with P() as p:
    b=await p.chromium.launch()
    async def pg(w=1280,h=720,cfg=None):
      c=await b.new_context(viewport={'width':w,'height':h});c.set_default_timeout(9000);x=await c.new_page();x.on('pageerror',lambda e:errs.append(str(e)));x.on('dialog',lambda d:errs.append('dialog'));await x.goto(U)
      if cfg:await x.evaluate('c=>{localStorage["mi:memory"]=JSON.stringify(c)}',cfg);await x.reload()
      await x.click('[data-do=setup]');await x.click('[data-do=memory]');return x
    st=lambda x:x.evaluate('JSON.parse(localStorage["mi:memgame"]||"null")')
    async def where(x,right=True): # הקלף הנכון או השגוי, מתוך המשחק השמור
      g=await st(x);return next(i for i,c in enumerate(g['cards']) if not c['open'] and (c['id']==g['target'])==right)
    async def turn(x,right=True):
      i=await where(x,right);await x.click(f'[data-do=memPick][data-i="{i}"]');await x.wait_for_selector(f'.mcard[data-i="{i}"].'+('ok' if right else 'bad'));return i
    async def ready(x):await x.wait_for_function("document.querySelector('.mend')||document.querySelector('[data-do=memPeekNow]:not([disabled])')")
    C=dict(topic='animals',size=6,max=2,peek=-1,extra=False,names=['נועה','איתי <b>'])
    x=await pg(cfg=C);await x.click('[data-do=memGo]');await x.wait_for_timeout(600);assert await x.locator('.mcard.up').count()==6
    await x.click('.mcard >> nth=0');assert await x.locator('.mcard.ok,.mcard.bad').count()==0,'בזמן ההצצה לא מנחשים'
    await x.click('[data-do=memHide]');await ready(x);assert await x.locator('.mcard.up').count()==0 and 'התור של נועה' in await x.inner_text('.mtop');assert 'קלף 1'==await x.get_attribute('.mcard >> nth=0','aria-label')
    # טעות: לחיצות מהירות לא נספרות פעמיים, אותה תמונה, התור עובר
    t=(await st(x))['target'];i=await turn(x,False)
    for k in range(6):
      if k!=i:await x.click(f'.mcard[data-i="{k}"]',no_wait_after=True)
    await ready(x);g=await st(x);assert g['players'][0]['miss']==1 and g['players'][1]['miss']==0 and g['turn']==1 and g['target']==t,g
    # לפי מספר, כולל מספר לא תקין
    await x.fill('#mnum','99');await x.press('#mnum','Enter');assert 'בין 1 ל-6' in await x.inner_text('#toast');i=await where(x);await x.fill('#mnum',str(i+1));await x.press('#mnum','Enter');await ready(x);g=await st(x);assert g['players'][1]['score']==1 and g['cards'][i]['open'] and g['turn']==0
    await x.fill('#mnum',str(i+1));await x.press('#mnum','Enter');assert 'כבר נמצא' in await x.inner_text('#toast')
    # תמונה אחרת, הצצה של שתי שניות, ורענון באמצע
    t=g['target'];await x.click('[data-do=memOther]');assert (await st(x))['target']!=t;await x.click('[data-do=memPeekNow]');assert await x.locator('.mcard.up').count()==6;await ready(x);assert await x.locator('.mcard.up').count()==1
    g=await st(x);await x.reload();await x.click('[data-do=setup]');await x.click('[data-do=memory]');await x.click('[data-do=memBack]');await ready(x);h=await st(x);assert h['cards']==g['cards'] and h['players']==g['players'] and h['target']==g['target']
    # פסילה, דילוג, וסיום בניצחון
    await turn(x,False);await ready(x);assert 'נפסל' in await x.inner_text('.mplayers .out');
    while not await x.query_selector('.mend'):assert (await st(x))['turn']==1;await turn(x);await ready(x)
    s=await x.inner_text('.mend');assert 'איתי <b> במקום הראשון' in s and '6 נקודות' in s and await st(x) is None,s;await x.screenshot(path='/tmp/mem_end.png')
    await x.click('[data-do=memShow]');assert await x.locator('.mcard.up').count()==6;await x.click('.mtop [data-do=memShow]');await x.click('.mend [data-do=memGo]');await x.wait_for_selector('[data-do=memHide]')
    # יציאה והתחלה מחדש דורשות שתי לחיצות, והמשחק נשמר
    await x.wait_for_timeout(720);await x.click('[data-do=memOut]');await x.wait_for_timeout(300);assert await x.query_selector('.mplay');await x.click('[data-do=memOut]');await x.wait_for_selector('[data-do=memBack]');await x.wait_for_timeout(720);await x.dblclick('[data-do=memDrop]');assert not await x.query_selector('[data-do=memBack]');print('ok game',flush=True)
    # כולם נפסלו. תור נוסף. הצצה שנגמרת לבד
    x=await pg(390,844,{**C,'max':1,'peek':5,'names':['']});await x.click('[data-do=memGo]');await x.wait_for_selector('.mbar');await x.click('[data-do=memHide]');await turn(x,False);await x.wait_for_selector('text=נגמרו הניסיונות')
    x=await pg(390,844,{**C,'peek':5,'extra':True});await x.click('[data-do=memGo]');await x.wait_for_timeout(3000);assert await x.query_selector('[data-do=memHide]');await ready(x);await turn(x);await ready(x);assert (await st(x))['turn']==0;print('ok rules',flush=True)
    # הגדרות: שחקנים, טעויות, ורמה שאין לה מספיק תמונות
    x=await pg(390,844)
    await x.wait_for_timeout(720)
    for _ in range(6):await x.click('[data-do=memMore]')
    assert not await x.query_selector('[data-do=memMore]') and await x.locator('[data-mem]').count()==8;await x.fill('#mn7','דנה');await x.click('[data-do=memLess][data-i="0"]');z=await x.input_value('#mn6');assert z=='דנה',z
    await x.click('[data-do=memMax][data-v="10"]');await x.click('[data-do=memMax][data-by="1"]');assert await x.inner_text('.steps output')=='11';await x.click('[data-do=memSize][data-v="36"]');m=await x.evaluate("Object.keys(Memory.TOPICS).map(k=>[k,Memory.ready(k).length])")
    for k,n in m:
      await x.click(f'[data-do=memTopic][data-v={k}]');assert await x.is_disabled('[data-do=memSize][data-v="36"]')==(n<36),k;assert int((await x.get_attribute('[data-do=memSize][aria-pressed=true]','data-v')))<=n
    await x.evaluate('localStorage["mi:memgame"]=\'{"cards":[1]}\'');await x.reload();await x.click('[data-do=setup]');await x.click('[data-do=memory]');assert not await x.query_selector('[data-do=memBack]');print('ok setup',flush=True)
    # יציאה או רענון באמצע היפוך או חלוקה לא מוחקים את התור ואת המשחק
    x=await pg(cfg={**C,'topic':'fruits','peek':0});await x.click('[data-do=memGo]');await ready(x);assert 'מצאו את' in await x.inner_text('#say') and await x.evaluate("document.activeElement.className")=='mtarget'
    i=await where(x,False);await x.click(f'[data-do=memPick][data-i="{i}"]');await x.reload();await x.click('[data-do=setup]');await x.click('[data-do=memory]');await x.click('[data-do=memBack]');await ready(x);g=await st(x);assert g['players'][0]['miss']==1 and g['turn']==1,g
    await x.wait_for_timeout(720);await x.click('[data-do=memOut]');await x.click('[data-do=memOut]');await x.wait_for_selector('[data-do=memBack]');await x.wait_for_timeout(720);await x.click('[data-do=memGo]');await x.wait_for_timeout(300);assert await x.query_selector('.mem') and 'יימחק' in await x.inner_text('#toast');await x.click('[data-do=memBack]');await ready(x)
    x=await pg(cfg={**C,'topic':'fruits'})
    async def slow(r):await asyncio.sleep(3);await r.continue_()
    await x.context.route('**/memory/**',slow);await x.click('[data-do=memGo]');await x.wait_for_selector('text=מחלקים');await x.wait_for_timeout(720);await x.click('[data-do=memOut]');await x.click('[data-do=memOut]');await x.wait_for_selector('[data-do=memBack]')
    # לחיצה כפולה במסך הסיום לא עוברת שני מסכים
    for w,h in((320,568),(390,844),(1280,720)):
      for name in('.mend [data-do=memory]','.bar [data-do=memOut]'):
        x=await pg(w,h,{**C,'max':1,'peek':0,'names':['']});await x.click('[data-do=memGo]');await ready(x);await turn(x,False);await x.wait_for_selector('.mend');await x.wait_for_timeout(900);r=await (await x.query_selector(name)).bounding_box();X,Y=r['x']+r['width']/2,r['y']+r['height']/2
        await x.mouse.click(X,Y);await x.wait_for_timeout(200);await x.mouse.click(X,Y);await x.wait_for_timeout(300);assert await x.query_selector('.setup.mem'),(w,name);await x.context.close()
    print('ok safe',flush=True)
    # תמונות: נטענות לפני ההצצה, ותמונה חסרה מתחלפת בשם
    x=await pg(390,844,{**C,'topic':'fruits','size':36});bad=[];x.on('response',lambda r:bad.append(r.url) if r.status!=200 else None);await x.click('[data-do=memGo]');await x.wait_for_selector('[data-do=memHide]');assert await x.evaluate("[...document.querySelectorAll('.front img')].filter(i=>i.complete&&i.naturalWidth).length")==36 and not bad,bad
    x=await pg(1280,720,{**C,'topic':'music','size':12});await x.context.route('**/memory/**',lambda r:r.abort());await x.click('[data-do=memGo]');await x.wait_for_selector('[data-do=memHide]');assert await x.locator('.front em').count()==12 and not await x.query_selector('.front img');await x.click('[data-do=memHide]');await turn(x);await ready(x);print('ok pictures',flush=True)
    # כל הגדלים: אין גלישה הצידה, הקלפים לא חופפים, והאימוג'י לא נחתך
    for w,h in((320,568),(360,640),(360,705),(390,844),(844,390),(820,1180),(1280,720),(1920,1080)):
      for n in(6,12,18,24,36):
        x=await pg(w,h,{**C,'topic':['vehicles','animals','music','plants','fruits'][(6,12,18,24,36).index(n)],'size':n,'names':['א']*(8 if n==36 else 2)});await x.click('[data-do=memGo]');await x.wait_for_selector('[data-do=memHide]');await x.wait_for_timeout(600);await x.screenshot(path=f'/tmp/mem_{w}_{n}.png')
        r=await x.evaluate("""()=>{const R=e=>e.getBoundingClientRect(),c=[...document.querySelectorAll('.mcard')].map(R),t=R(document.querySelector('.mtools')),B=document.querySelector('.mboard');return {side:document.documentElement.scrollWidth<=innerWidth,small:Math.min(...c.map(r=>Math.min(r.width,r.height))),under:Math.max(...c.map(r=>r.bottom))<=t.top+1||B.scrollHeight>B.clientHeight+1,hid:B.scrollHeight-B.clientHeight,lap:c.some((a,i)=>c.some((b,j)=>j>i&&a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)),cut:[...document.querySelectorAll(".front")].filter(f=>f.scrollHeight>f.clientHeight+2).length}}""")
        assert r['side'] and not r['lap'] and r['under'] and r['small']>=40 and not r['cut'] and (r['hid']<=1 or w>760),(w,h,n,r);await x.context.close()
      print('ok',w,flush=True)
    await b.close()
  finally:srv.kill()
  print('errors',errs);sys.exit(1 if errs else 0)
asyncio.run(main())
