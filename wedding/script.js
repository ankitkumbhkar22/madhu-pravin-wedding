/* ==========================================================================
   Royal Indian Wedding Invitation — script.js
   1) EDIT THE CONFIG BELOW — everything on the site is driven by it.
   2) Artwork lives in /assets (see ASSET_PROMPTS.md). Replace files by name.
   ========================================================================== */

const CONFIG = {
  /* ---- Opening line on the cover (Hindi) ---- */
  coverBlessing: "॥ श्री गणेशाय नमः ॥",

  /* ---- Couple (SAMPLE NAMES — replace) ---- */
  groom: {
    name: "Pravin ",
    fullName: "Pravin Thakur",
    relationHi: "सुपुत्र",                       // "son of"
    parents: "Shri Bharat Thakur &\nSmt. Gayathra Thakur",
  },
  bride: {
    name: "Madhu",
    fullName: "Madhu Thakur",
    relationHi: "सुपुत्री",                      // "daughter of"
    parents: "Shri Kripal Thakur &\nSmt. Mamta Thakur",
  },

  /* ---- Main wedding date & time (ISO, India time). Drives the countdown. ---- */
  weddingDate: "2027-02-22T20:00:00+05:30",

  /* ---- Ganesh Vandana ---- */
  shloka: "वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ ।\nनिर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा ॥",
  shlokaEn: "O Lord with the curved trunk and radiant form,\nremove all obstacles from our path, always.",

  /* ---- Invitation message ---- */
  message: {
    titleHi: "शुभ विवाह निमंत्रण",
    linesHi: [
      "आपके स्नेह और सान्निध्य के बिना",
      "हमारी खुशियाँ अधूरी हैं।",
      "इस पावन अवसर पर आप सपरिवार पधारकर",
      "नव-दम्पति को अपना आशीर्वाद प्रदान करें।",
    ],
    en: "Your presence and blessings will make our\nwedding celebration truly complete.",
  },

  /* ---- Events (images are in /assets; swap files or paths freely) ---- */
  events: [
    { title: "Mata Pujan",    titleHi: "माता पूजन",       date: "2027-02-17", time: "10:00 AM", place: "Guradiya Verma",     note: "Dress code: F-Red Saree & M-White Kurta",      image: "assets/Matapujan.png" },
    { title: "Ganesh Pujan",    titleHi: "गणेश पूजा",       date: "2027-02-17", time: "10:00 AM", place: "Guradiya Verma",     note: "Dress code: F-Red Saree & M-White Kurta",      image: "assets/ganesh_pujan.png" },
    { title: "Haldi",    titleHi: "हल्दी",       date: "2027-02-18", time: "10:00 AM", place: "Guradiya Verma",     note: "Dress code: Yellow",      image: "assets/event-haldi.png" },
    { title: "Mehendi",  titleHi: "मेहंदी",      date: "2027-02-19", time: "4:00 PM",  place: "Guradiya Verma", note: "Dress code: Green",       image: "assets/event-mehendi.png" },
    { title: "Sangeet",  titleHi: "संगीत",       date: "2027-02-20", time: "7:00 PM",  place: "Guradiya Verma",   note: "Dress code: Festive",     image: "assets/event-sangeet.png" },
    { title: "Wedding",  titleHi: "विवाह / फेरे", date: "2027-02-22", time: "8:00 PM",  place: "Vrandavan Garden-Ashta",     note: "Baraat arrives at 7:00 PM", image: "assets/event-wedding.png" },
    { title: "Reception", titleHi: "प्रीतिभोज",   date: "2027-02-22", time: "8:00 PM",  place: "Vrandavan Garden-Ashta",      note: "Dress code: Traditional", image: "assets/event-reception.png" },
  ],

  /* ---- Venue (SAMPLE — replace) ---- */
  venue: {
    name: "The Vrandavan Garden",
    address: "Ashta Chopati, Ashta,\nGram- Guradiya Verma 466118, India",
    note: "Ample parking and guest assistance available",
    mapsUrl: "https://maps.app.goo.gl/544V7KpjLaVVxsqZ7",   // paste your Google Maps share link; if empty a search link is built from name + address
  },

  /* ---- Photo gallery: add/remove/replace freely (any number of photos) ---- */
  gallery: [
    "assets/Gemini_Generated_Image.png",
    "assets/Gemini_Generated_Image (1).png",
    "assets/Gemini_Generated_Image (2).png",
    "assets/Gemini_Generated_Image (3).png",
    "assets/Gemini_Generated_Image (4).png",
    "assets/Gemini_Generated_Image (5).png",
    
  ],

  /* ---- Music (replace the mp3 or change the path) ---- */
  music: { src: "assets/Ae Re Sakhi_320(KoshalWorld.Com)_[cut_119sec].mp3", volume: 0.55 },

  /* ---- RSVP: number with country code, digits only (no + or spaces) ---- */
  rsvp: { whatsapp: "9009136687" },
   googleScriptUrl: 'https://script.google.com/macros/s/AKfycbxLZjF-qMvYuu56PThTNHDQPx2gHwwv9pp2-oMOzC4OxrnVAm32zQGaxSlkFoY525D_/exec',

  /* ---- Grand finale ---- */
  finale: {
    blessingHi: "भेज रहे हैं स्नेह निमंत्रण, प्रियवर तुम्हें बुलाने को,\nहे मानस के राजहंस तुम, भूल न जाना आने को।\nआपके आशीर्वाद की प्रतीक्षा में|",
    blessingEn: "May your blessings shower upon the couple\nas they begin this beautiful journey.",
    hashtag: "#MadhuWedsPravin",
    hashtagtwo: "#Madhu&Pravin ki Sadii",
    familyLine: "With love,\nThakur & Thakur Families",
  },

  /* ---- Effects ---- */
  effects: { petals: true, particles: true, fireworks: true },
};

/* ==========================================================================
   Engine — normally no need to edit below this line
   ========================================================================== */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isMobile = () => window.innerWidth < 700;
  const TZ = 'Asia/Kolkata';

  /* ---------- helpers ---------- */
  const fmtDateLong = (iso) => new Intl.DateTimeFormat('en-IN', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: TZ }).format(new Date(iso));
  const fmtDateShort = (iso) => {
    const d = new Date(/T/.test(iso) ? iso : iso + 'T12:00:00+05:30');
    return new Intl.DateTimeFormat('en-IN', { weekday: 'short', day: 'numeric', month: 'short', timeZone: TZ }).format(d);
  };
  const get = (obj, path) => path.split('.').reduce((o, k) => (o == null ? o : o[k]), obj);
  const derived = { dateLong: () => fmtDateLong(CONFIG.weddingDate) };

  /* ---------- bind config to DOM ---------- */
  function splitLetters(el, text) {
    el.setAttribute('aria-label', text);
    el.textContent = '';
    [...text].forEach((c, i) => {
      if (c === ' ') { el.appendChild(document.createTextNode(' ')); return; }
      const s = document.createElement('span');
      s.className = 'ch'; s.textContent = c; s.style.setProperty('--i', i); s.setAttribute('aria-hidden', 'true');
      el.appendChild(s);
    });
  }
  function bind() {
    $$('[data-cfg]').forEach((el) => {
      const key = el.dataset.cfg;
      const val = derived[key] ? derived[key]() : get(CONFIG, key);
      if (val == null) return;
      if (el.classList.contains('split')) splitLetters(el, String(val));
      else el.textContent = String(val);
    });
    document.title = `${CONFIG.groom.name} weds ${CONFIG.bride.name} — Wedding Invitation`;
    // message lines
    const box = $('#msgLines');
    box.innerHTML = '';
    CONFIG.message.linesHi.forEach((t, i) => {
      const p = document.createElement('p'); p.textContent = t; p.style.setProperty('--d', (0.5 + i * 0.3) + 's'); box.appendChild(p);
    });
    // venue map
    const q = encodeURIComponent(`${CONFIG.venue.name} ${CONFIG.venue.address.replace(/\n/g, ' ')}`);
    $('#mapBtn').href = CONFIG.venue.mapsUrl || `https://www.google.com/maps/search/?api=1&query=${q}`;
  }

  /* ---------- events carousel ---------- */
  function buildEvents() {
    const wrap = $('#events');
    wrap.innerHTML = CONFIG.events.map((e) => `
      <article class="ev-card">
        <div class="ev-art"><img src="${e.image}" alt="${e.title}" loading="lazy" onerror="this.onerror=null;this.src='assets/mandala.png'"></div>
        <h3>${e.title}</h3>
        <p class="ev-hi">${e.titleHi || ''}</p>
        <p class="ev-date">${fmtDateShort(e.date)}</p>
        <p class="ev-time">${e.time}</p>
        <p class="ev-place">${e.place || ''}</p>
        ${e.note ? `<p class="ev-note">${e.note}</p>` : ''}
      </article>`).join('');
    const cards = $$('.ev-card', wrap);
    const mark = () => {
      if (wrap.scrollWidth <= wrap.clientWidth + 4) { cards.forEach((c) => c.classList.remove('active')); return; }
      const mid = wrap.getBoundingClientRect().left + wrap.clientWidth / 2;
      let best = null, bd = 1e9;
      cards.forEach((c) => { const r = c.getBoundingClientRect(); const d = Math.abs(r.left + r.width / 2 - mid); if (d < bd) { bd = d; best = c; } });
      cards.forEach((c) => c.classList.toggle('active', c === best));
    };
    wrap.addEventListener('scroll', () => requestAnimationFrame(mark), { passive: true });
    window.addEventListener('resize', mark);
    $('.ev-arrow.prev').onclick = () => wrap.scrollBy({ left: -(cards[0].offsetWidth + 18), behavior: 'smooth' });
    $('.ev-arrow.next').onclick = () => wrap.scrollBy({ left: cards[0].offsetWidth + 18, behavior: 'smooth' });
    setTimeout(mark, 300);
  }

  /* ---------- gallery ---------- */
  function buildGallery() {
    const stage = $('#galStage'), dots = $('#galDots');
    const list = CONFIG.gallery.length ? CONFIG.gallery : ['assets/gallery-1.jpg'];
    stage.innerHTML = list.map((src, i) => `<img src="${src}" alt="Wedding photo ${i + 1}" ${i > 1 ? 'loading="lazy"' : ''} onerror="this.onerror=null;this.src='assets/gallery-1.jpg'">`).join('');
    dots.innerHTML = list.map((_, i) => `<button aria-label="Photo ${i + 1}"></button>`).join('');
    const imgs = $$('img', stage), dbtn = $$('button', dots);
    let cur = 0, timer = null, visible = false;
    const show = (n) => { cur = (n + imgs.length) % imgs.length; imgs.forEach((im, i) => im.classList.toggle('on', i === cur)); dbtn.forEach((b, i) => b.classList.toggle('on', i === cur)); };
    const play = () => { clearInterval(timer); if (visible && !reduceMotion) timer = setInterval(() => show(cur + 1), 3800); };
    show(0);
    $('.gal-btn.next').onclick = () => { show(cur + 1); play(); };
    $('.gal-btn.prev').onclick = () => { show(cur - 1); play(); };
    dbtn.forEach((b, i) => (b.onclick = () => { show(i); play(); }));
    let sx = 0;
    stage.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener('touchend', (e) => { const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) { show(cur + (dx < 0 ? 1 : -1)); play(); } }, { passive: true });
    new IntersectionObserver((en) => { visible = en[0].isIntersecting; play(); }, { threshold: 0.3 }).observe($('#s-gallery'));
  }

  /* ---------- countdown ---------- */
  function countdown() {
    const target = new Date(CONFIG.weddingDate).getTime();
    const ids = ['cdD', 'cdH', 'cdM', 'cdS'].map((i) => document.getElementById(i));
    const tick = () => {
      let s = Math.max(0, Math.floor((target - Date.now()) / 1000));
      const v = [Math.floor(s / 86400), Math.floor((s % 86400) / 3600), Math.floor((s % 3600) / 60), s % 60];
      v.forEach((n, i) => (ids[i].textContent = String(n).padStart(2, '0')));
    };
    tick(); setInterval(tick, 1000);
  }

  /* ---------- RSVP ---------- */
  /* ---------- RSVP ---------- */
  /* ---------- RSVP ---------- */
  function rsvp() {
    const form = $('#rsvpForm'), cnt = $('#gCount'), err = $('#rsvpErr');
    $$('[data-step]', form).forEach((b) => (b.onclick = () => { cnt.value = Math.min(20, Math.max(1, (parseInt(cnt.value, 10) || 1) + parseInt(b.dataset.step, 10))); }));

    // View state: 'form' | 'accept' | 'decline'. Held in memory only, so a refresh starts at 'form'.
    const MESSAGES = {
      accept: {
        lead: 'Your Presence Makes Our Celebration Special',
        text: 'We are truly delighted that you will be joining us! Your presence will add happiness, warmth and beautiful memories to our special celebration. We eagerly look forward to welcoming you and celebrating together.',
        close: 'With love & warm regards ❤️',
      },
      decline: {
        lead: 'You Will Surely Be Missed',
        text: 'We completely understand and respect your response. Although we will miss having you by our side on this special occasion, your love and blessings will always be cherished. We hope to celebrate together with you very soon.',
        close: 'Sending you love & best wishes ❤️',
      },
    };
    const box = $('#tyBox');
    let state = 'form';
    // Shrinks the message text if needed, so it fits the form's space on small phones
    const fit = () => {
      let size = 100;
      box.style.fontSize = '';
      while (box.scrollHeight > box.clientHeight && size > 70) box.style.fontSize = `${(size -= 5)}%`;
    };
    const setState = (next, name = '', url = '') => {
      state = next;
      const msg = MESSAGES[state];
      $('#rsvpSwap').classList.toggle('done', !!msg);
      box.hidden = !msg;
      $('#tyName').textContent = name;
      $('#tyLead').textContent = msg ? msg.lead : '';
      $('#tyText').textContent = msg ? msg.text : '';
      $('#tyClose').textContent = msg ? msg.close : '';
      if (url) $('#tyWa').href = url; else $('#tyWa').removeAttribute('href');
      if (msg) fit();
    };
    const resetRsvp = () => { form.reset(); err.textContent = ''; setState('form'); };
    resetRsvp(); // fresh page load
    $('#tyAgain').onclick = resetRsvp; // blank form again, same page
    window.addEventListener('pageshow', (e) => { if (e.persisted) resetRsvp(); }); // returning via Back/Forward
    window.addEventListener('resize', () => { if (state !== 'form') fit(); });

    // Saves one row in Google Sheets. Runs in the background and never blocks WhatsApp.
    const saveToSheet = (data) => {
      const endpoint = String(CONFIG.googleScriptUrl || '').trim();
      if (!endpoint) { console.warn('RSVP not saved: CONFIG.googleScriptUrl is empty.'); return; }
      const failed = (error) => console.warn('RSVP not saved to Google Sheets:', error);
      try {
        const id = `${Date.now()}-${Math.random().toString(36).slice(2, 10)}`; // lets the script ignore duplicates
        fetch(endpoint, { method: 'POST', body: new URLSearchParams({ id, ...data }), keepalive: true })
          .then((res) => res.json())
          .then((out) => { if (out.result !== 'success') failed(out.message); })
          .catch(failed);
      } catch (error) { failed(error); }
    };

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = $('#gName').value.trim();
      if (name.length < 2) { err.textContent = 'Please enter your name.'; $('#gName').focus(); return; }
      err.textContent = '';
      const n = Math.min(20, Math.max(1, parseInt(cnt.value, 10) || 1));
      const yes = form.attend.value === 'yes';
      const note = $('#gNote').value.trim();
      const msg = [
        `*Wedding RSVP* — ${CONFIG.bride.name} & ${CONFIG.groom.name}`,
        `*Name:* ${name}`,
        `*Attendance:* ${yes ? 'Joyfully accepts' : 'Regretfully declines'}`,
        yes ? `*Guests:* ${n}` : null,
        note ? `*Blessing:* ${note}` : null,
        `*Date:* ${fmtDateLong(CONFIG.weddingDate)}`,
      ].filter(Boolean).join('\n');
      const url = `https://wa.me/91${9009136687}?text=${encodeURIComponent(msg)}`; // 91 = India country code
      saveToSheet({ name, attendance: yes ? 'Accept' : 'Decline', guests: yes ? n : 0, note });
      const w = window.open(url, '_blank');
      if (w) w.opener = null;

      // Show the matching message inside the same frame
      setState(yes ? 'accept' : 'decline', name, url);
      $('#tyTitle').focus({ preventScroll: true });
    });
  }
  /* ---------- music ---------- */
  const audio = $('#bgm'), musicBtn = $('#musicBtn');
  let wantMusic = false;
  function setMusicUI(on) { musicBtn.classList.toggle('paused', !on); musicBtn.setAttribute('aria-label', on ? 'Pause music' : 'Play music'); }
  function playMusic() {
    wantMusic = true;
    audio.volume = 0;
    const p = audio.play();
    const fade = () => { let v = 0; const f = setInterval(() => { v = Math.min(CONFIG.music.volume, v + 0.04); audio.volume = v; if (v >= CONFIG.music.volume) clearInterval(f); }, 120); };
    if (p && p.then) p.then(() => { setMusicUI(true); fade(); }).catch(() => { wantMusic = false; setMusicUI(false); });
    else { setMusicUI(true); fade(); }
  }
  function pauseMusic() { wantMusic = false; audio.pause(); setMusicUI(false); }
  function initMusic() {
    audio.src = CONFIG.music.src;
    audio.addEventListener('error', () => { musicBtn.hidden = true; });
    musicBtn.addEventListener('click', () => (audio.paused ? playMusic() : pauseMusic()));
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) audio.pause();
      else if (wantMusic) audio.play().catch(() => {});
    });
  }

  /* ---------- ambient: petals + gold particles ---------- */
  function petals() {
    if (!CONFIG.effects.petals || reduceMotion) return;
    const box = $('#petals'); if (box.children.length) return;
    const n = isMobile() ? 11 : 20;
    for (let i = 0; i < n; i++) {
      const p = document.createElement('i'); p.className = 'petal';
      const size = 16 + Math.random() * 20;
      const marigold = Math.random() < 0.3;
      p.style.setProperty('--x', Math.random() * 100 + 'vw');
      p.style.setProperty('--s', (marigold ? size * 0.9 : size) + 'px');
      p.style.setProperty('--t', 10 + Math.random() * 10 + 's');
      p.style.setProperty('--dl', -Math.random() * 16 + 's');
      p.style.setProperty('--dx', (Math.random() * 160 - 80) + 'px');
      p.style.setProperty('--img', `url("assets/${marigold ? 'marigold' : 'petal'}.png")`);
      box.appendChild(p);
    }
  }
  function particles() {
    if (!CONFIG.effects.particles || reduceMotion) return;
    const cv = $('#particles'), ctx = cv.getContext('2d');
    let W, H, dpr, list = [];
    const size = () => { dpr = Math.min(window.devicePixelRatio || 1, 2); W = cv.width = innerWidth * dpr; H = cv.height = innerHeight * dpr; };
    const mk = (init) => ({ x: Math.random() * W, y: init ? Math.random() * H : H + 10, r: (0.8 + Math.random() * 2.2) * dpr, vy: (0.12 + Math.random() * 0.45) * dpr, vx: (Math.random() - 0.5) * 0.25 * dpr, ph: Math.random() * 6.28, sp: 0.01 + Math.random() * 0.03 });
    size(); window.addEventListener('resize', () => { size(); });
    const N = isMobile() ? 34 : 64;
    for (let i = 0; i < N; i++) list.push(mk(true));
    (function loop() {
      if (!document.hidden) {
        ctx.clearRect(0, 0, W, H);
        for (const p of list) {
          p.y -= p.vy; p.x += p.vx + Math.sin(p.ph) * 0.2 * dpr; p.ph += p.sp;
          if (p.y < -10) Object.assign(p, mk(false));
          const a = 0.35 + 0.55 * Math.abs(Math.sin(p.ph * 1.7));
          ctx.fillStyle = `rgba(255,214,120,${a * 0.18})`; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 3.2, 0, 6.283); ctx.fill();
          ctx.fillStyle = `rgba(255,236,170,${a})`; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
        }
      }
      requestAnimationFrame(loop);
    })();
  }

  /* ---------- fireworks (finale) ---------- */
  function fireworks() {
    if (!CONFIG.effects.fireworks || reduceMotion) return;
    const scene = $('#s-finale'), cv = $('#fireworks'), ctx = cv.getContext('2d');
    let W, H, dpr, rockets = [], sparks = [], running = false, last = 0, nextLaunch = 0;
    const size = () => { dpr = Math.min(devicePixelRatio || 1, 2); W = cv.width = scene.clientWidth * dpr; H = cv.height = scene.clientHeight * dpr; };
    size(); window.addEventListener('resize', size);
    const palette = [[255, 214, 120], [255, 240, 190], [255, 150, 90], [255, 110, 150], [255, 255, 255], [240, 190, 70]];
    const launch = () => { rockets.push({ x: W * (0.15 + Math.random() * 0.7), y: H, ty: H * (0.12 + Math.random() * 0.38), vy: -(7 + Math.random() * 3) * dpr, col: palette[(Math.random() * palette.length) | 0] }); };
    const burst = (r) => {
      const n = isMobile() ? 46 : 70, base = r.col, ring = Math.random() < 0.4;
      for (let i = 0; i < n; i++) {
        const a = (i / n) * 6.283, sp = (ring ? 3.2 : (1.2 + Math.random() * 3.6)) * dpr;
        sparks.push({ x: r.x, y: r.y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, life: 1, dec: 0.008 + Math.random() * 0.01, col: Math.random() < 0.25 ? palette[(Math.random() * palette.length) | 0] : base });
      }
    };
    const frame = (t) => {
      if (!running) return;
      const dt = Math.min(2, (t - last) / 16.67 || 1); last = t;
      ctx.globalCompositeOperation = 'destination-out'; ctx.fillStyle = 'rgba(0,0,0,.22)'; ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = 'lighter';
      if (t > nextLaunch) { launch(); if (Math.random() < 0.4) launch(); nextLaunch = t + 700 + Math.random() * 900; }
      rockets = rockets.filter((r) => {
        r.y += r.vy * dt; r.vy += 0.06 * dpr * dt;
        ctx.fillStyle = `rgb(${r.col})`; ctx.beginPath(); ctx.arc(r.x, r.y, 2.2 * dpr, 0, 6.283); ctx.fill();
        if (r.vy >= -1.2 * dpr || r.y <= r.ty) { burst(r); return false; } return true;
      });
      sparks = sparks.filter((s) => {
        s.x += s.vx * dt; s.y += s.vy * dt; s.vy += 0.045 * dpr * dt; s.vx *= 0.985; s.life -= s.dec * dt;
        if (s.life <= 0) return false;
        ctx.fillStyle = `rgba(${s.col[0]},${s.col[1]},${s.col[2]},${s.life})`; ctx.beginPath(); ctx.arc(s.x, s.y, (1.1 + s.life * 1.4) * dpr, 0, 6.283); ctx.fill(); return true;
      });
      requestAnimationFrame(frame);
    };
    new IntersectionObserver((en) => {
      const on = en[0].isIntersecting;
      if (on && !running) { size(); running = true; last = performance.now(); nextLaunch = last + 500; requestAnimationFrame(frame); }
      else if (!on) { running = false; rockets = []; sparks = []; ctx.clearRect(0, 0, W, H); }
    }, { threshold: 0.25 }).observe(scene);
  }

  /* ---------- scene reveal, rail, parallax ---------- */
  function scenes() {
    const list = $$('.scene');
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.intersectionRatio >= 0.18) e.target.classList.add('in');
        else if (e.intersectionRatio === 0) e.target.classList.remove('in');
      });
    }, { threshold: [0, 0.18] });
    list.forEach((s) => io.observe(s));

    const rail = $('#rail');
    rail.innerHTML = list.map((s, i) => `<button aria-label="${s.dataset.title || 'Scene ' + (i + 1)}"></button>`).join('');
    const rb = $$('button', rail);
    rb.forEach((b, i) => (b.onclick = () => list[i].scrollIntoView({ behavior: 'smooth' })));

    const par = $$('[data-parallax]');
    let tick = false;
    const update = () => {
      tick = false;
      const mid = innerHeight / 2;
      let bestI = 0, bd = 1e9;
      list.forEach((s, i) => { const r = s.getBoundingClientRect(); const d = Math.abs(r.top + r.height / 2 - mid); if (d < bd) { bd = d; bestI = i; } });
      rb.forEach((b, i) => b.classList.toggle('on', i === bestI));
      if (reduceMotion) return;
      par.forEach((el) => {
        const r = el.parentElement.getBoundingClientRect();
        if (r.bottom < -100 || r.top > innerHeight + 100) return;
        const off = (r.top + r.height / 2 - mid) * parseFloat(el.dataset.parallax);
        el.style.translate = `0 ${off.toFixed(1)}px`;
      });
    };
    addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
    addEventListener('resize', update);
    update();
  }

  /* ---------- cover / open ---------- */
  const cover = $('#cover'), openBtn = $('#openBtn');
  let opened = false;
  function openInvitation() {
    if (opened) return; opened = true;
    initAudioOnce();
    playMusic();                           // inside the tap = allowed by mobile browsers
    musicBtn.hidden = false; $('#rail').hidden = false;
    cover.classList.add('opening');
    petals();
    const first = $('#s-ganesh');
    first.classList.remove('in');           // so its entrance plays as the gates open
    setTimeout(() => { document.body.classList.remove('locked'); window.scrollTo({ top: 0, behavior: 'auto' }); }, 1300);
    setTimeout(() => first.classList.add('in'), 1500);
    setTimeout(() => { cover.classList.add('done'); }, 2800);
  }
  let audioReady = false;
  function initAudioOnce() { if (!audioReady) { initMusic(); audioReady = true; } }
  function replay() {
    window.scrollTo({ top: 0, behavior: 'auto' });
    document.body.classList.add('locked');
    cover.className = 'cover';
    void cover.offsetWidth;
    cover.classList.add('in');
    opened = false;
  }

  /* ---------- boot ---------- */
  function boot() {
    bind(); buildEvents(); buildGallery(); countdown(); rsvp(); scenes(); particles(); fireworks();
    openBtn.addEventListener('click', openInvitation);
    $('#replayBtn').addEventListener('click', replay);
    const start = () => cover.classList.add('in');
    (document.fonts && document.fonts.ready ? Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 1200))]) : Promise.resolve()).then(() => requestAnimationFrame(start));
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
