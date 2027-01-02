/* משחק הזיכרון: הקלפים והחוקים, בלי מסך ובלי שעון. רץ גם בבדיקות ב-Node.
   כל קלף: מזהה ושם, והתמונה שלו היא memory/<נושא>/<מזהה>.webp.
   הסמל (icon) של הנושא מסמן תשובה מאוירת ב"מה שונה?": "🐾 קיפוד" מוצג כתמונה של הקיפוד (ראו art ו-bank/odd_art.js) */
(function (root, make) { const M = make(); if (typeof module === 'object' && module.exports) module.exports = M; else root.Memory = M; })(typeof self === 'undefined' ? this : self, () => {
  const list = s => s.trim().split(/\s*\n\s*/).map(l => { const [id, name] = l.split('|'); return { id, name }; });
  const TOPICS = {
    animals: { name: 'בעלי חיים', icon: '🐾', items: list(`
      goldfish|דג זהב
      peacock|טווס
      cat|חתול
      rooster|תרנגול
      horse|סוס
      cow|פרה
      snake|נחש
      fox|שועל
      dog|כלב
      lion|אריה
      sea-turtle|צב ים
      penguin|פינגווין
      butterfly|פרפר
      frog|צפרדע
      rabbit|ארנב
      owl|ינשוף
      dolphin|דולפין
      panda|פנדה
      giraffe|ג'ירפה
      elephant|פיל
      chameleon|זיקית
      polar-bear|דוב קוטב
      whale|לווייתן
      squirrel|סנאי
      hedgehog|קיפוד
      flamingo|פלמינגו
      monkey|קוף
      zebra|זברה
      octopus|תמנון
      koala|קואלה
      parrot|תוכי
      red-panda|פנדה אדומה
      dragonfly|שפירית
      ladybug|פרת משה רבנו
      bee|דבורה
      starfish|כוכב ים
      seal|כלב ים
      shark|כריש
      crab|סרטן
      jellyfish|מדוזה
      seahorse|סוסון ים
      ostrich|יען
      dove|יונה
      hummingbird|יונק דבש
      swan|ברבור
      eagle|עיט
      duckling|ברווזון
      goose|אווז
      goat|עז
      donkey|חמור
      sheep|כבשה
      camel|גמל
      sloth|עצלן
      crocodile|תנין
      rhino|קרנף
      hippo|היפופוטם
      kangaroo|קנגורו
      deer|אייל
      tiger|טיגריס
      wolf|זאב
      bear|דוב
      chick|אפרוח
      firefly|גחלילית
      bat|עטלף
      ant|נמלה
      snail|חילזון
      walrus|ניבתן
      clam|צדפה
      lobster|לובסטר
      squid|דיונון
      manta|טריגון
      grasshopper|חגב
      gecko|שממית
      iguana|איגואנה
      axolotl|אקסולוטל
      kiwi-bird|קיווי
      stork|חסידה
      crow|עורב
      woodpecker|נקר
      pelican|שקנאי
      toucan|טוקאן
      falcon|בז
      meerkat|סוריקטה
      anteater|דוב נמלים
      jaguar|יגואר
      wildebeest|גנו
      orangutan|אורנגאוטן
      gorilla|גורילה
      lemur|למור
      cheetah|ברדלס
      bison|ביזון
      alpaca|אלפקה
      mouse|עכבר
      hamster|אוגר
      beaver|בונה
      otter|לוטרה
      badger|גירית
      skunk|בואש
      raccoon|דביבון`) },
    plants: { name: 'צומח', icon: '🌿', items: list(`
      rose|ורד
      sunflower|חמנייה
      tulip|צבעוני
      daisy|מרגנית
      lily|שושן צחור
      lavender|לבנדר
      orchid|סחלב
      narcissus|נרקיס
      anemone|כלנית
      poppy|פרג
      lotus|לוטוס
      hibiscus|היביסקוס
      bird-of-paradise|ציפור גן עדן
      hydrangea|הורטנזיה
      iris|אירוס
      carnation|ציפורן
      cyclamen|רקפת
      squill|חצב
      lupine|תורמוס
      jasmine|יסמין
      gladiolus|סייפן
      dandelion|שן הארי
      cactus|קקטוס
      aloe|אלוורה
      prickly-pear-cactus|צבר
      monstera|מונסטרה
      fern|שרך
      oak|אלון
      maple|אדר
      cypress|ברוש
      willow|ערבה בוכייה
      cedar|ארז
      snowy-fir|אשוח מושלג
      olive-tree|עץ זית
      cherry-blossom|דובדבן פורח
      baobab|באובב
      coconut-palm|דקל קוקוס
      date-palm|דקל תמרים
      bamboo|במבוק
      reeds|קני סוף
      moss|טחב
      basil|בזיליקום
      bonsai|בונסאי
      flytrap|צמח טורף
      ivy|קיסוס
      bougainvillea|בוגנוויליה
      clover|תלתן`) },
    fruits: { name: 'פירות', icon: '🍎', items: list(`
      red-apple|תפוח אדום
      green-apple|תפוח ירוק
      pear|אגס
      orange|תפוז
      lemon|לימון
      lime|ליים
      banana|בננה
      watermelon|אבטיח
      purple-grapes|ענבים סגולים
      green-grapes|ענבים ירוקים
      strawberry|תות
      blueberries|אוכמניות
      melon|מלון
      cherries|דובדבנים
      peach|אפרסק
      mango|מנגו
      pineapple|אננס
      coconut|קוקוס
      kiwi|קיווי
      olives|זיתים
      pomegranate|רימון
      fig|תאנה
      dates|תמרים
      plum|שזיף
      grapefruit|אשכולית
      clementine|קלמנטינה
      papaya|פפאיה
      lychee|ליצ'י
      prickly-pear|סברס
      raspberry|פטל
      blackberry|פטל שחור
      quince|חבוש
      persimmon|אפרסמון
      passionfruit|פסיפלורה
      dragonfruit|פיטאיה
      carambola|קרמבולה
      guava|גויאבה
      loquat|שסק
      annona|אנונה`) },
    vegetables: { name: 'ירקות', icon: '🥕', items: list(`
      tomato|עגבנייה
      cherry-tomatoes|עגבניות שרי
      eggplant|חציל
      avocado|אבוקדו
      broccoli|ברוקולי
      cauliflower|כרובית
      lettuce|חסה
      cabbage|כרוב
      purple-cabbage|כרוב סגול
      cucumber|מלפפון
      chili|פלפל חריף
      red-pepper|גמבה
      yellow-pepper|פלפל צהוב
      corn|תירס
      carrot|גזר
      garlic|שום
      onion|בצל
      purple-onion|בצל סגול
      potato|תפוח אדמה
      sweet-potato|בטטה
      peas|אפונה
      ginger|ג'ינג'ר
      pumpkin|דלעת
      butternut|דלורית
      mushroom|פטרייה
      turnip|לפת
      radishes|צנוניות
      daikon|צנון לבן
      kohlrabi|קולרבי
      beet|סלק
      spinach|תרד
      artichoke|ארטישוק
      asparagus|אספרגוס
      fennel|שומר
      celery|סלרי
      leek|כרישה
      green-beans|שעועית ירוקה
      green-onion|בצל ירוק
      okra|במיה
      kale|קייל
      chard|מנגולד
      brussels-sprouts|כרוב ניצנים`) },
    vehicles: { name: 'כלי תחבורה', icon: '🚗', items: list(`
      car|מכונית
      sports-car|מכונית ספורט
      jeep|ג'יפ
      taxi|מונית
      limousine|לימוזינה
      pickup|טנדר
      fire-truck|כבאית
      ambulance|אמבולנס
      police-car|ניידת משטרה
      tow-truck|גרר
      garbage-truck|משאית אשפה
      school-bus|אוטובוס תלמידים
      double-decker|אוטובוס קומותיים
      bus|אוטובוס
      tram|חשמלית
      subway|רכבת תחתית
      fast-train|רכבת מהירה
      steam-train|רכבת קיטור
      cable-car|רכבל
      tuk-tuk|טוק טוק
      bicycle|אופניים
      motorcycle|אופנוע
      scooter|קטנוע
      kick-scooter|קורקינט
      quad-bike|טרקטורון
      snowmobile|אופנוע שלג
      semi-trailer|סמיטריילר
      cement-mixer|מערבל בטון
      bulldozer|דחפור
      excavator|מחפר
      crane-truck|משאית מנוף
      forklift|מלגזה
      road-roller|מכבש
      tractor|טרקטור
      combine|קומביין
      sailboat|מפרשית
      cruise-ship|אוניית נוסעים
      container-ship|אוניית מכולות
      speedboat|סירת מנוע
      kayak|קיאק
      submarine|צוללת
      galleon|ספינת מפרשים
      gondola|גונדולה
      jet-ski|אופנוע ים
      raft|רפסודה
      rowboat|סירת משוטים
      airplane|מטוס נוסעים
      helicopter|מסוק
      biplane|מטוס דו כנפי
      glider|דאון
      hot-air-balloon|כדור פורח
      airship|ספינת אוויר
      rocket|רקטה
      space-shuttle|מעבורת חלל
      drone|רחפן
      race-car|מכונית מרוץ
      camper|קרוואן
      carriage|כרכרה
      ice-cream-truck|רכב גלידה
      unicycle|חד אופן`) },
    music: { name: 'כלי נגינה', icon: '🎵', items: list(`
      guitar|גיטרה
      electric-guitar|גיטרה חשמלית
      bass-guitar|גיטרת בס
      oud|עוד
      mandolin|מנדולינה
      balalaika|בלליקה
      lyre|לירה
      grand-piano|פסנתר כנף
      piano|פסנתר
      synthesizer|סינתיסייזר
      organ|עוגב
      melodica|מלודיקה
      accordion|אקורדיון
      harmonica|מפוחית
      saxophone|סקסופון
      trumpet|חצוצרה
      trombone|טרומבון
      tuba|טובה
      french-horn|קרן יער
      clarinet|קלרינט
      flute|חליל צד
      recorder|חלילית
      pan-flute|חליל פאן
      ocarina|אוקרינה
      bagpipes|חמת חלילים
      shofar|שופר
      vuvuzela|וובוזלה
      drum-kit|מערכת תופים
      snare-drum|תוף
      bass-drum|תוף בס
      darbuka|דרבוקה
      djembe|ג'מבה
      tambourine|תוף מרים
      cymbals|מצלתיים
      gong|גונג
      triangle|משולש
      xylophone|קסילופון
      maracas|מראקס
      castanets|קסטנייטות
      bells|פעמונים
      kalimba|קלימבה`) },
  };
  const LEVELS = [6, 12, 18, 24, 36], PEEKS = [0, 5, 10, 15, 20, -1], MAX_PLAYERS = 8, MAX_MISS = 20;
  /* כתובת האיור של תשובה כמו "🐾 קיפוד", או ריק כשאין לה איור */
  const art = o => { const [icon, ...rest] = String(o).split(' '), name = rest.join(' '); for (const [k, t] of Object.entries(TOPICS)) if (t.icon === icon) { const x = t.items.find(x => x.name === name); return x ? `memory/${k}/${x.id}.webp` : ''; } return ''; };
  const ready = topic => TOPICS[topic].items;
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
    const c = clean(cfg), s = { ...c, cards: mix(ready(c.topic), rand).slice(0, c.size).map(x => ({ ...x, open: false })), players: c.names.map((n, i) => ({ name: n.trim() || `שחקן ${i + 1}`, score: 0, miss: 0, out: false })), turn: 0, target: null, flash: null, phase: c.peek ? 'peek' : 'play' };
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
  return { TOPICS, LEVELS, PEEKS, MAX_PLAYERS, MAX_MISS, art, ready, fits, clean, start, draw, guess, settle, rank };
});
