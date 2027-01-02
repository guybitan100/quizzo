/* משחק הזיכרון: הקלפים והחוקים, בלי מסך ובלי שעון. רץ גם בבדיקות ב-Node.
   כל קלף: [מזהה, שם, אימוג'י]. קלף בלי אימוג'י מחכה לתמונה, ונכנס למשחק רק כשהמזהה שלו ברשימת התמונות (PICS) */
(function (root, make) { const M = make(); if (typeof module === 'object' && module.exports) module.exports = M; else root.Memory = M; })(typeof self === 'undefined' ? this : self, () => {
  const PICS = {}; // תמונות אמיתיות: { 'animals/dog': 'webp' }, והקובץ ב-memory/animals/dog.webp
  const list = s => s.trim().split(/\s*\n\s*/).map(l => { const [id, name, e] = l.split('|'); return { id, name, e: e || '' }; });
  const TOPICS = {
    animals: { name: 'בעלי חיים', items: list(`
      dog|כלב|🐶
      cat|חתול|🐱
      mouse|עכבר|🐭
      rabbit|ארנב|🐰
      fox|שועל|🦊
      bear|דוב|🐻
      panda|פנדה|🐼
      koala|קואלה|🐨
      tiger|טיגריס|🐯
      lion|אריה|🦁
      cow|פרה|🐮
      frog|צפרדע|🐸
      monkey|קוף|🐵
      chicken|תרנגולת|🐔
      penguin|פינגווין|🐧
      duck|ברווז|🦆
      eagle|נשר|🦅
      owl|ינשוף|🦉
      horse|סוס|🐴
      bee|דבורה|🐝
      butterfly|פרפר|🦋
      snail|חילזון|🐌
      ladybug|חיפושית|🐞
      turtle|צב|🐢
      snake|נחש|🐍
      octopus|תמנון|🐙
      crab|סרטן|🦀
      dolphin|דולפין|🐬
      shark|כריש|🦈
      crocodile|תנין|🐊
      zebra|זברה|🦓
      elephant|פיל|🐘
      giraffe|ג'ירפה|🦒
      camel|גמל|🐪
      sheep|כבשה|🐑
      parrot|תוכי|🦜`) },
    plants: { name: 'צומח', items: list(`
      cactus|קקטוס|🌵
      fir|אשוח|🌲
      tree|עץ|🌳
      palm|דקל|🌴
      sprout|נבט|🌱
      clover|תלתן|🍀
      maple|עלה אדר|🍁
      leaves|עלי שלכת|🍂
      hibiscus|היביסקוס|🌺
      sunflower|חמנייה|🌻
      rose|ורד|🌹
      tulip|צבעוני|🌷
      cherry-blossom|פריחת הדובדבן|🌸
      daisy|מרגנית|🌼
      wheat|שיבולים|🌾
      pot|עציץ|🪴
      bouquet|זר פרחים|💐
      chestnut|ערמון|🌰
      anemone|כלנית
      cyclamen|רקפת
      narcissus|נרקיס
      squill|חצב
      orchid|סחלב
      lavender|לבנדר
      iris|אירוס
      poppy|פרג
      chrysanthemum|חרצית
      dandelion|שן הארי
      olive-tree|עץ זית
      cypress|ברוש
      fern|שרך
      aloe|אלוורה
      ivy|קיסוס
      vine|גפן
      jasmine|יסמין
      eucalyptus|אקליפטוס`) },
    fruits: { name: 'פירות', items: list(`
      red-apple|תפוח אדום|🍎
      green-apple|תפוח ירוק|🍏
      pear|אגס|🍐
      orange|תפוז|🍊
      lemon|לימון|🍋
      banana|בננה|🍌
      watermelon|אבטיח|🍉
      grapes|ענבים|🍇
      strawberry|תות|🍓
      blueberries|אוכמניות|🫐
      melon|מלון|🍈
      cherries|דובדבנים|🍒
      peach|אפרסק|🍑
      mango|מנגו|🥭
      pineapple|אננס|🍍
      coconut|קוקוס|🥥
      kiwi|קיווי|🥝
      olive|זית|🫒
      pomegranate|רימון
      fig|תאנה
      dates|תמרים
      plum|שזיף
      apricot|משמש
      grapefruit|אשכולית
      clementine|קלמנטינה
      papaya|פפאיה
      lychee|ליצ'י
      prickly-pear|סברס
      pomelo|פומלה
      raspberry|פטל
      quince|חבוש
      persimmon|אפרסמון
      passionfruit|פסיפלורה
      dragonfruit|פיטאיה
      guava|גויאבה
      loquat|שסק`) },
    vegetables: { name: 'ירקות', items: list(`
      tomato|עגבנייה|🍅
      eggplant|חציל|🍆
      avocado|אבוקדו|🥑
      broccoli|ברוקולי|🥦
      lettuce|חסה|🥬
      cucumber|מלפפון|🥒
      chili|פלפל חריף|🌶️
      pepper|גמבה|🫑
      corn|תירס|🌽
      carrot|גזר|🥕
      garlic|שום|🧄
      onion|בצל|🧅
      potato|תפוח אדמה|🥔
      sweet-potato|בטטה|🍠
      peas|אפונה|🫛
      ginger|ג'ינג'ר|🫚
      pumpkin|דלעת|🎃
      mushroom|פטרייה|🍄
      cauliflower|כרובית
      cabbage|כרוב
      radish|צנון
      small-radish|צנונית
      kohlrabi|קולרבי
      beet|סלק
      zucchini|קישוא
      spinach|תרד
      artichoke|ארטישוק
      asparagus|אספרגוס
      fennel|שומר
      celery|סלרי
      leek|כרישה
      green-beans|שעועית ירוקה
      green-onion|בצל ירוק
      turnip|לפת
      okra|במיה
      parsley|פטרוזיליה`) },
    vehicles: { name: 'כלי תחבורה', items: list(`
      car|מכונית|🚗
      taxi|מונית|🚕
      jeep|ג'יפ|🚙
      bus|אוטובוס|🚌
      race-car|מכונית מרוץ|🏎️
      police-car|ניידת משטרה|🚓
      ambulance|אמבולנס|🚑
      fire-truck|כבאית|🚒
      minibus|מיניבוס|🚐
      pickup|טנדר|🛻
      truck|משאית|🚚
      semi-trailer|סמיטריילר|🚛
      tractor|טרקטור|🚜
      motorcycle|אופנוע|🏍️
      scooter|קטנוע|🛵
      bicycle|אופניים|🚲
      kick-scooter|קורקינט|🛴
      skateboard|סקייטבורד|🛹
      rickshaw|ריקשה|🛺
      locomotive|קטר|🚂
      fast-train|רכבת מהירה|🚄
      subway|רכבת תחתית|🚇
      tram|רכבת קלה|🚋
      monorail|מונורייל|🚝
      cable-car|רכבל|🚠
      helicopter|מסוק|🚁
      small-plane|מטוס קל|🛩️
      airplane|מטוס נוסעים|✈️
      rocket|חללית|🚀
      ufo|צלחת מעופפת|🛸
      sailboat|מפרשית|⛵
      speedboat|סירת מנוע|🚤
      ship|ספינה|🛳️
      canoe|קאנו|🛶
      wheelchair|כיסא גלגלים|🦽
      sled|מזחלת|🛷`) },
  };
  const LEVELS = [6, 12, 18, 24, 36], PEEKS = [0, 5, 10, 15, 20, -1], MAX_PLAYERS = 8, MAX_MISS = 20;
  const pic = (topic, id) => PICS[`${topic}/${id}`], ready = topic => TOPICS[topic].items.filter(x => x.e || pic(topic, x.id));
  const fits = (topic, n) => ready(topic).length >= n;
  const mix = (l, rand) => { l = [...l]; for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };
  /* הגדרות שנשמרו בדפדפן יכולות להיות ישנות או פגומות */
  const clean = (c = {}) => {
    c = c && typeof c === 'object' ? c : {}; const topic = Object.hasOwn(TOPICS, c.topic) ? c.topic : 'animals', size = LEVELS.includes(c.size) ? c.size : 12, names = (Array.isArray(c.names) ? c.names : []).filter(n => typeof n === 'string').slice(0, MAX_PLAYERS).map(n => n.slice(0, 14));
    return { topic, size: fits(topic, size) ? size : LEVELS.filter(n => fits(topic, n)).at(-1), max: Number.isInteger(c.max) && c.max >= 1 && c.max <= MAX_MISS ? c.max : 3, peek: PEEKS.includes(c.peek) ? c.peek : 10, extra: c.extra === true, names: names.length ? names : ['', ''] };
  };
  const hidden = s => s.cards.filter(c => !c.open), alive = s => s.players.filter(p => !p.out);
  /* תמונה חדשה לחפש, ואם אפשר לא זו שכבר מחפשים */
  const draw = (s, rand = Math.random) => { const l = hidden(s), other = l.filter(c => c.id !== s.target), from = other.length ? other : l; s.target = from.length ? from[Math.floor(rand() * from.length)].id : null; };
  const start = (cfg, rand = Math.random) => {
    const c = clean(cfg), s = { ...c, cards: mix(ready(c.topic), rand).slice(0, c.size).map(x => ({ ...x, pic: pic(c.topic, x.id) || '', open: false })), players: c.names.map((n, i) => ({ name: n.trim() || `שחקן ${i + 1}`, score: 0, miss: 0, out: false })), turn: 0, target: null, flash: null, phase: c.peek ? 'peek' : 'play' };
    draw(s, rand); return s;
  };
  /* בזמן שקלף מתהפך (busy) ניחוש נוסף לא נספר */
  const guess = (s, i) => {
    const c = s.cards[i]; if (s.phase !== 'play' || !c || c.open) return null;
    const p = s.players[s.turn], ok = c.id === s.target; if (ok) { c.open = true; p.score++; } else if (++p.miss >= s.max) p.out = true;
    s.flash = { i, ok, out: p.out }; s.phase = 'busy'; return s.flash;
  };
  /* אחרי שהקלף נראה: סוף המשחק, או התור הבא */
  const settle = (s, rand = Math.random) => {
    if (s.phase !== 'busy') return; const { ok } = s.flash; s.flash = null;
    if (!hidden(s).length || !alive(s).length) { s.phase = 'over'; s.won = !hidden(s).length; s.target = null; return; }
    if (ok) draw(s, rand); s.phase = 'play';
    if (!(ok && s.extra)) do s.turn = (s.turn + 1) % s.players.length; while (s.players[s.turn].out);
  };
  const rank = s => { const l = [...s.players].sort((a, b) => b.score - a.score || a.miss - b.miss); return l.map(p => ({ ...p, place: 1 + l.findIndex(q => q.score === p.score && q.miss === p.miss) })); };
  return { TOPICS, LEVELS, PEEKS, PICS, MAX_PLAYERS, MAX_MISS, ready, fits, clean, start, draw, guess, settle, rank };
});
