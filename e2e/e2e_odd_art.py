# "מה שונה?" עם איורים: מארח וטלפון מול השרת, משחק לבד, כל האיורים נטענים, ואיור שלא הגיע. הרצה: python3 -u e2e/e2e_odd_art.py <תיקיית הפרויקט>. פורט 3393
import asyncio,subprocess,sys,os,json,tempfile
from playwright.async_api import async_playwright as P
ROOT=os.path.abspath(sys.argv[1]);U='http://localhost:3393/';BANK=[q for q in json.load(open(ROOT+'/bank.json',encoding='utf8')) if '🔎' in q['text']]
PICS=sorted({x for x in json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./bank.json').filter(q=>q.text.includes('🔎')).flatMap(q=>q.options.map(require('./public/memory.js').art))))"],cwd=ROOT))})
FULL="()=>{const l=[...document.querySelectorAll('.visual-odd .odd-pic')];return l.length===4&&l.every(i=>i.complete&&i.naturalWidth===324&&i.getBoundingClientRect().height>60)}"
SEEN="()=>[...document.querySelectorAll('.tile')].every(t=>{const a=t.getBoundingClientRect(),i=t.querySelector('.odd-pic').getBoundingClientRect(),l=t.querySelector('.odd-label').getBoundingClientRect();return a.right<=innerWidth+1&&a.left>=-1&&i.top>=a.top&&l.bottom<=a.bottom+1&&i.bottom<=l.top+1})&&document.documentElement.scrollWidth<=innerWidth"
name=lambda o:o.split(' ',1)[1]
async def main():
  errs=[]
  async with P() as p:
    b=await p.chromium.launch()
    async def pg(w,h):
      c=await b.new_context(viewport={'width':w,'height':h});c.set_default_timeout(12000);x=await c.new_page();x.on('pageerror',lambda e:errs.append(str(e)));await x.add_init_script("window.__said=[];window.speechSynthesis&&(speechSynthesis.speak=u=>{__said.push(u.text);setTimeout(()=>u.onend&&u.onend(),5)})");return x
    async def clean(x):t=await x.evaluate('document.body.innerText');assert not [c for c in '🔎🐾🌿🍎🥕🚗🎵' if c in t],t[:400]
    srv=subprocess.Popen(['node',ROOT+'/server.js'],env={'PATH':os.environ['PATH'],'PORT':'3393','HOST_PASSWORD':'t','DATA_DIR':tempfile.mkdtemp()},stdout=subprocess.DEVNULL);await asyncio.sleep(1)
    try:
      H=await pg(1280,720);await H.goto(U+'#host');await H.fill('#pw','t');await H.click('text=כניסה >> nth=-1');await H.wait_for_selector('text=החידונים שלי')
      bad=await H.evaluate("async l=>{const out=[];for(const u of l){const r=await fetch(u);if(!r.ok||r.headers.get('content-type')!=='image/webp')out.push(u)}return out}",PICS);assert not bad,bad
      qs=[q for g in(1,2,3) for q in BANK if q['grade']==g][::97];quiz={'title':'איורים','questions':[{k:q[k] for k in('type','text','options','correct','seconds','explain')} for q in qs]}
      await H.click('[data-do=paste]');await H.fill('#js',json.dumps(quiz,ensure_ascii=False));await H.click('form .go');await H.click('[data-do=times]');await clean(H);await H.click('text=פתיחת חדר');await H.wait_for_selector('.gate .big');pin=await H.inner_text('.gate .big')
      k=await pg(360,640);await k.goto(f'{U}#{pin}');await k.click('text=זה אני');await H.click('text=אישור >> nth=0');await H.click('text=מתחילים')
      for w,x in(('host',H),('phone',k)):
        await x.wait_for_selector('.ask');assert '🔎' not in await x.inner_text('#app'),'שמות המאגר לא מוצגים'
        await x.wait_for_function(FULL);assert await x.evaluate(SEEN),w;assert '🔎' not in await x.inner_text('#app') and '🐾' not in await x.inner_text('#app');await x.wait_for_timeout(500);await x.screenshot(path=f'/tmp/art_{w}.png')
      q=qs[0];await k.click(f".tile:has-text('{name(q['options'][q['correct']])}')");await H.wait_for_selector('.tile.on');await H.wait_for_function(FULL);await H.wait_for_timeout(600);await H.screenshot(path='/tmp/art_reveal.png');t=await H.inner_text('#app');assert '🔎' not in t
      # עד הסוף: כל מסך בדרך, הסיבוב השני והדוח
      second=False
      for _ in range(60):
        await clean(H);await clean(k);second=second or 'הזדמנות שנייה' in await H.inner_text('#app')
        if await H.query_selector('.fin'):break
        n=H.locator('.bar .go:visible');await n.first.click(no_wait_after=True) if await n.count() and await n.first.is_enabled() else None
        await H.wait_for_timeout(500)
      await H.click('summary:has-text("דוח למארח")');await clean(H);assert second and 'איזה איור אינו בעל חיים?' in await H.inner_text('.fin');print('ok room',flush=True)
    finally:srv.terminate();srv.wait()
    subprocess.run(['node',ROOT+'/build-demo.js','/tmp/art.html',U],check=True);srv=subprocess.Popen(['node',ROOT+'/e2e/broker.js','3393','/tmp/art.html']);await asyncio.sleep(.7)
    try:
      for w,h,block in((390,844,False),(844,390,False),(1280,720,True)):
        x=await pg(w,h)
        if block:await x.route('**/memory/**',lambda r:r.abort())
        await x.goto(U);await x.evaluate('()=>{const b=window.DEMO_BANK;b.splice(0,b.length,...b.filter(q=>q.text.includes("🔎")&&q.grade===2))}')
        if block: # רשימת השאלות אצל המארח
          await x.click('[data-do=setup]');await x.click('[data-do=subject][data-v=odd]');await x.click('[data-do=grade][data-i="2"]');await x.click('summary:has-text("השאלות בבחירה הזאת")');await clean(x);assert await x.locator('.qrow').count()==100
          await x.goto(U);await x.evaluate('()=>{const b=window.DEMO_BANK;b.splice(0,b.length,...b.filter(q=>q.text.includes("🔎")&&q.grade===2))}')
        await x.click('[data-do=train]');await x.click('[data-do=soloSubj][data-v=odd]');await x.click('[data-do=grade][data-i="2"]');await x.click('[data-do=soloN][data-v="10"]');await x.click('[data-do=soloHow][data-v=test]');await x.click('[data-do=drill]')
        for i in range(10):
          await x.wait_for_selector('.visual-odd .tile')
          if block:await x.wait_for_timeout(150);assert await x.locator('.odd-pic:visible').count()==0 and all((await x.locator('.odd-label').all_inner_texts()))
          else:await x.wait_for_function(FULL);assert await x.evaluate(SEEN),(w,i)
          if i==0:await x.screenshot(path=f'/tmp/art_solo{w}.png');await x.click('[data-do=speak]');await x.wait_for_timeout(300);said=await x.evaluate('__said');assert len(said)>1 and not [c for c in '🔎🐾🎵🚗🌿🥕' if c in ''.join(said)],said
          await x.click('.tile >> nth=0');await x.click('[data-do=more]')
        await x.wait_for_selector('.solo-score');t=await x.inner_text('#app');assert '🔎' not in t and '🐾' not in t;await x.wait_for_timeout(500);await x.screenshot(path=f'/tmp/art_end{w}.png')
      # מסך אחד: הכרטיסים וההקראה
      x=await pg(1280,720);await x.goto(U);await x.evaluate('q=>{localStorage["mi:quizzes"]=JSON.stringify([q]);const o=JSON.parse(localStorage["mi:opts"]||"{}");localStorage["mi:opts"]=JSON.stringify({...o,v:31,pace:"fast",time:0,aloud:true})}',{**quiz,'id':'art'});await x.reload();await x.click('[data-do=setup]');await x.click('[data-do=where][data-v=couch]')
      await x.click('[data-do=open]');await x.click('[data-do=couchPick] >> nth=0');await x.wait_for_function(FULL);await clean(x);await x.wait_for_function('__said.length>=5');said=''.join(await x.evaluate('__said'));assert not [c for c in '🔎🐾🌿🍎🥕🚗🎵' if c in said],said
      await x.click('.tile >> nth=0');await x.wait_for_timeout(600);await clean(x);await x.screenshot(path='/tmp/art_couch.png')
      print('ok solo',flush=True)
    finally:srv.terminate()
  print('errors',errs)
asyncio.run(main())
