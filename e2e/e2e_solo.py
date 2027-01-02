# משחק לבד באתר: מבחן עם ציון, שיא, טעויות ותרגול שלהן, בלי חדר ובלי רשת. הרצה: python3 -u e2e/e2e_solo.py <תיקיית הפרויקט>. פורט 3391
import asyncio,subprocess,sys,os
from playwright.async_api import async_playwright as P
ROOT=os.path.abspath(sys.argv[1]);U='http://localhost:3391/'
SPY="window.__rtc=0;const R=window.RTCPeerConnection;window.RTCPeerConnection=class extends R{constructor(...a){super(...a);__rtc++}};window.__ws=0;const W=WebSocket;window.WebSocket=class extends W{constructor(...a){super(...a);__ws++}}"
async def main():
  subprocess.run(['node',ROOT+'/build-demo.js','/tmp/solo.html',U],check=True);h=open('/tmp/solo.html',encoding='utf8').read();assert h.count('const soloRead = ')==1;open('/tmp/solo.html','w',encoding='utf8').write(h.replace('const soloRead = ','window.__solo = { q: () => drill.list[0], voiced: () => voiced(drill.list[0]), reading: () => reading !== null };\nconst soloRead = ')) # חלון לבדיקה בלבד
  srv=subprocess.Popen(['node',ROOT+'/e2e/broker.js','3391','/tmp/solo.html']);await asyncio.sleep(.7);errs=[]
  try:
   async with P() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    async def pg(w=390,h=844):
      c=await b.new_context(viewport={'width':w,'height':h});c.set_default_timeout(10000);x=await c.new_page();x.on('pageerror',lambda e:errs.append(str(e)));await x.add_init_script(SPY);await x.goto(U);return x
    fit=lambda x:x.evaluate('document.documentElement.scrollWidth<=innerWidth')
    async def pick(x,sub,grade=None,n=10,how='test'):
      await x.click('[data-do=train]') if await x.query_selector('[data-do=train]') else None
      await x.click(f'[data-do=soloSubj][data-v="{sub}"]');assert await x.locator('[data-do=soloSubj][aria-pressed=true]').count()==1
      if grade:await x.click(f'[data-do=grade][data-i="{grade}"]')
      await x.click(f'[data-do=soloN][data-v="{n}"]');await x.click(f'[data-do=soloHow][data-v={how}]')
    async def asked(x):
      got=await x.evaluate("()=>[...document.querySelectorAll('.tile')].length");assert got==4,got
      t=await x.evaluate('__solo.q()');shown=' '.join((await x.inner_text('.ask')).split());assert shown and shown.split()[0] in t['text'],(shown,t['text']);return t
    async def run(x,miss,n=10): # miss שאלות ראשונות בטעות
      seen=[]
      for i in range(n):
        q=await asked(x);seen.append(q);assert f'שאלה {i+1} מתוך {n}' in await x.inner_text('header.top');assert await x.is_disabled('[data-do=more]')
        right=q['correct'];await x.click(f'.tile.t{(right+1)%4}') # אפשר להתחרט לפני שממשיכים
        assert not await x.query_selector('.tile.dim') and 'התשובה היא' not in await x.inner_text('#app'),'מבחן לא מגלה את התשובה'
        if i>=miss:await x.click(f'.tile.t{right}')
        assert await x.locator('.tile[aria-pressed=true]').count()==1;await x.click('[data-do=more]')
      assert len({q['text'] for q in seen})==n;await x.wait_for_selector('.solo-score');await x.wait_for_timeout(720);return seen # אחרי ציון לחיצה באותו מקום נחסמת לרגע
    x=await pg()
    await pick(x,'geography',3);assert 'גאוגרפיה' in await x.inner_text('.dock');await x.click('[data-do=drill]');seen=await run(x,3)
    assert all(q['subject']=='geography' and q['grade']==3 for q in seen);t=await x.inner_text('#app');assert '70' in await x.inner_text('.solo-score') and '7 מתוך 10' in t and 'המבחן הראשון' in t,t[:200];assert await x.locator('.solo-wrong .note').count()==3
    for q in seen[:3]:assert q['options'][q['correct']] in await x.inner_text('.solo-wrong')
    # מבחן נוסף: קודם שאלות חדשות, ושיא
    await x.click('[data-do=drill]');two=await run(x,1);assert len({q['text'] for q in two}&{q['text'] for q in seen})<=3;assert 'שיא חדש! הקודם היה 70' in await x.inner_text('#app')
    await x.click('[data-do=drill]');await run(x,5);t=await x.inner_text('#app');assert '50' in await x.inner_text('.solo-score') and 'השיא שלכם: 90' in t
    # מתרגלים את הטעויות: חוזרות עד שיודעים
    await x.click('[data-do=soloFix]');assert 'נשארו 5' in await x.inner_text('header.top');q=await asked(x);await x.click(f".tile.t{(q['correct']+1)%4}");assert 'התשובה היא' in await x.inner_text('#app');await x.click('[data-do=more]');assert 'נשארו 5' in await x.inner_text('header.top')
    for _ in range(5):q=await asked(x);await x.click(f".tile.t{q['correct']}");assert 'נכון!' in await x.inner_text('#app');await x.click('[data-do=more]')
    await x.wait_for_selector('text=4 מתוך 5 בניסיון הראשון');await x.wait_for_timeout(720);await x.click('[data-do=home]');await x.wait_for_selector('.solo-go');assert await x.evaluate('__rtc+__ws')==0,'משחק לבד לא פותח חדר'
    # כל הנושאים, 20 ו-30 שאלות, והשלמה מרמות קרובות. יציאה באמצע מבחן דורשת שתי לחיצות
    for s in('parasha','math','geometry','english','science','media','odd'):
      await pick(x,s,6 if s!='media' else None,30 if s=='geometry' else 20);
      if s=='geometry':assert 'והשאר מהרמות הקרובות' in await x.inner_text('#app')
      await x.click('[data-do=drill]');await run(x,2,30 if s=='geometry' else 20);assert await fit(x),s;await x.screenshot(path=f'/tmp/solo_end_{s}.png',full_page=True);await x.click('[data-do=home]');print('ok',s,flush=True)
    # כל התשובות נכונות: עולים רמה, והרמה נשמרת. ברמה ו' אין לאן לעלות, ובטעות אחת לא עולים
    await pick(x,'math',5);await x.click('[data-do=drill]');await run(x,1);assert 'ועולים לרמה ו' in await x.inner_text('#app') and not await x.query_selector('[data-do=soloUp]')
    await x.click('[data-do=drill]');await run(x,0);assert 'אפשר לעלות לרמה ו' in await x.inner_text('#app');await x.wait_for_timeout(1500);await x.screenshot(path='/tmp/solo_up.png');await x.click('[data-do=soloUp]');seen=await run(x,0);assert all(q['grade']==6 for q in seen)
    assert 'הרמה הגבוהה ביותר' in await x.inner_text('#app') and not await x.query_selector('[data-do=soloUp]');assert await x.evaluate('JSON.parse(localStorage["mi:pick"]).grade')==6;await x.click('[data-do=home]')
    await pick(x,'english',2,how='learn');await x.click('[data-do=drill]')
    for _ in range(10):q=await asked(x);await x.click(f".tile.t{q['correct']}");await x.click('[data-do=more]')
    await x.wait_for_timeout(720);assert 'אפשר לעלות לרמה ג' in await x.inner_text('#app');await x.click('[data-do=soloUp]');assert (await asked(x))['grade']==3;await x.click('[data-do=soloOut]')
    await pick(x,'media');await x.click('[data-do=drill]');await run(x,0);assert not await x.query_selector('[data-do=soloUp],.up');await x.click('[data-do=home]');print('ok level up',flush=True)
    # כל הנושאים יחד, בלי פרשה או סדרה ישנות שנשארו מבחירה קודמת
    await pick(x,'',4,20);await x.click('[data-do=drill]');seen=await run(x,1,20);assert len({q['subject'] for q in seen})>=4,{q['subject'] for q in seen};await x.click('[data-do=home]')
    # לחיצה כפולה בשאלה האחרונה לא מדלגת על הציון, והמקלדת מתחילה מהכותרת
    for w,h in((320,568),(360,640),(390,844),(1280,720)):
      y=await pg(w,h);await pick(y,'math',2);await y.click('[data-do=drill]')
      for i in range(10):
        q=await asked(y);await y.click(f".tile.t{(q['correct']+(i<3))%4}")
        if i<9:await y.click('[data-do=more]')
      r=await (await y.query_selector('[data-do=more]')).bounding_box();X,Y=r['x']+r['width']/2,r['y']+r['height']/2;await y.mouse.click(X,Y);await y.wait_for_timeout(200);assert await y.evaluate("document.activeElement.tagName")=='H1';await y.mouse.click(X,Y);await y.wait_for_timeout(300);assert await y.query_selector('.solo-score'),('לחיצה כפולה',w)
      await y.wait_for_timeout(700);await y.click('[data-do=soloFix]');z=await y.evaluate("[document.activeElement.className,document.activeElement.tagName,document.activeElement.textContent.slice(0,80),document.querySelectorAll('.tile').length]");assert z[0]=='ask' and z[3]==4,z;await y.context.close()
    print('ok double tap',flush=True)
    await pick(x,'math',1);await x.click('[data-do=drill]');await x.click('.tile >> nth=0');await x.click('[data-do=more]');await x.click('[data-do=soloOut]');await x.wait_for_timeout(500);assert await x.query_selector('.tile') and 'לחצו שוב' in await x.inner_text('#toast');await x.click('[data-do=soloOut]');await x.wait_for_selector('.solo-go')
    # הבחירות נשמרות, ובכל מסך אין גלישה הצידה והכפתור נגיש
    await x.reload();await x.click('[data-do=train]');assert await x.get_attribute('[data-do=soloHow][data-v=test]','aria-pressed')=='true'
    for w,h in((320,568),(360,640),(844,390),(768,1024),(1280,720)):
      y=await pg(w,h);await y.wait_for_timeout(300);assert await fit(y);await y.screenshot(path=f'/tmp/solo_home_{w}.png');await y.click('[data-do=train]');assert await fit(y);r=await y.evaluate("()=>{const r=document.querySelector('[data-do=drill]').getBoundingClientRect();return r.bottom<=innerHeight&&r.top>=0}");assert r,w
      await y.click('[data-do=drill]');await y.wait_for_selector('.tile');await y.click('.tile >> nth=0');await y.wait_for_timeout(500);assert await fit(y);await y.screenshot(path=f'/tmp/solo_q_{w}.png');await y.context.close()
    # אנגלית מרמה ד': התשובות מושמעות לבד
    y=await pg();await pick(y,'english',5);await y.click('[data-do=drill]')
    for _ in range(10):
      if await y.evaluate('__solo.voiced()'):
        await y.wait_for_function('__solo.reading()',timeout=4000);print('ok voice');break
      await y.click('.tile >> nth=0');await y.click('[data-do=more]')
    else:raise AssertionError('לא הגיעה שאלה עם השמעה')
    await b.close()
  finally:srv.kill()
  print('errors',errs);sys.exit(1 if errs else 0)
asyncio.run(main())
