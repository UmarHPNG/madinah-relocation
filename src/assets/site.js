/* Madinah Relocation — interaction layer. No dependencies. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const ar = document.documentElement.lang === 'ar';
  const T = (en, a) => (ar ? a : en);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const store = {
    get(k) { try { return JSON.parse(sessionStorage.getItem('mr:' + k)); } catch { return null; } },
    set(k, v) { try { sessionStorage.setItem('mr:' + k, JSON.stringify(v)); } catch {} },
  };

  /* ---------- Mega menus ---------- */
  const megaBtns = $$('[data-mega]');
  const closeMegas = (except) => megaBtns.forEach((b) => {
    if (b === except) return;
    b.setAttribute('aria-expanded', 'false');
    $('#' + b.getAttribute('aria-controls'))?.classList.remove('is-open');
  });
  megaBtns.forEach((b) => b.addEventListener('click', (e) => {
    e.stopPropagation();
    const open = b.getAttribute('aria-expanded') === 'true';
    closeMegas(b);
    b.setAttribute('aria-expanded', String(!open));
    $('#' + b.getAttribute('aria-controls')).classList.toggle('is-open', !open);
  }));
  $$('.mega').forEach((m) => m.addEventListener('click', (e) => e.stopPropagation()));
  document.addEventListener('click', () => closeMegas());
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const openBtn = megaBtns.find((b) => b.getAttribute('aria-expanded') === 'true');
    if (openBtn) { closeMegas(); openBtn.focus(); }
  });

  /* ---------- Mobile drawer (dialog) ---------- */
  const drawer = $('#drawer');
  $('[data-drawer-open]')?.addEventListener('click', () => drawer.showModal());
  $('[data-drawer-close]')?.addEventListener('click', () => drawer.close());
  drawer?.addEventListener('click', (e) => { if (e.target === drawer) drawer.close(); });

  /* ---------- Map hero ---------- */
  const hero = $('[data-module="map-hero"]');
  if (hero) {
    const REASONS = {
      faith: { cats: ['mosque', 'home', 'study'], to: 'h5' },
      study: { cats: ['uni', 'study', 'home'], to: 'h3' },
      family: { cats: ['school', 'park', 'health', 'home'], to: 'h2' },
      career: { cats: ['work', 'home', 'airport'], to: 'h4' },
      business: { cats: ['work', 'airport', 'cafe'], to: 'w1' },
      lifestyle: { cats: ['cafe', 'park', 'heritage'], to: 'p1' },
    };
    const pins = $$('.pin', hero);
    const route = $('[data-route]', hero);
    const panelWrap = $('.map-panel', hero);
    const plan = $('[data-plan-link]', hero);
    const airport = pins.find((p) => p.dataset.id === 'airport');
    const pos = (g) => g.getAttribute('transform').match(/[-\d.]+/g).map(Number);
    const drawRoute = (toId) => {
      const [x1, y1] = pos(airport);
      const [x2, y2] = pos(pins.find((p) => p.dataset.id === toId));
      const cx = (x1 + x2) / 2 + (y2 - y1) * 0.35, cy = (y1 + y2) / 2 - (x2 - x1) * 0.25;
      route.setAttribute('d', `M${x1} ${y1} Q${cx.toFixed(1)} ${cy.toFixed(1)} ${x2} ${y2}`);
      const len = route.getTotalLength();
      route.style.setProperty('--len', len.toFixed(0));
      route.classList.remove('is-drawing');
      if (!reduce) { void route.getBoundingClientRect(); route.classList.add('is-drawing'); }
    };
    const select = (id, first) => {
      const r = REASONS[id];
      $$('.chip', hero).forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.reason === id)));
      pins.forEach((p) => {
        const on = r.cats.includes(p.dataset.cat) || p.dataset.id === r.to;
        const always = ['airport'].includes(p.dataset.cat);
        p.classList.toggle('is-on', on);
        p.classList.toggle('is-dim', !on && !always);
      });
      drawRoute(r.to);
      const swap = () => $$('[data-panel]', panelWrap).forEach((d) => (d.hidden = d.dataset.panel !== id));
      if (first || reduce) swap();
      else { panelWrap.classList.add('is-swapping'); setTimeout(() => { swap(); panelWrap.classList.remove('is-swapping'); }, 160); }
      store.set('reason', id);
      if (plan) plan.href = plan.getAttribute('href').split('#')[0] + '#' + id;
    };
    $$('.chip', hero).forEach((c) => c.addEventListener('click', () => select(c.dataset.reason)));
    select(store.get('reason') || 'faith', true);
  }

  /* ---------- 8-step tabs ---------- */
  $$('[data-module="journey-steps"]').forEach((root) => {
    const tabs = $$('[role="tab"]', root);
    const prog = $('.prog', root);
    const show = (i, focus) => {
      tabs.forEach((t, k) => {
        const on = k === i;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        t.classList.toggle('done', k < i);
        $('#' + t.getAttribute('aria-controls')).hidden = !on;
      });
      prog?.style.setProperty('--p', (i / (tabs.length - 1)).toFixed(3));
      if (focus) tabs[i].focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(i));
      t.addEventListener('keydown', (e) => {
        const fwd = ar ? 'ArrowLeft' : 'ArrowRight', back = ar ? 'ArrowRight' : 'ArrowLeft';
        if (e.key === fwd) { e.preventDefault(); show((i + 1) % tabs.length, true); }
        if (e.key === back) { e.preventDefault(); show((i - 1 + tabs.length) % tabs.length, true); }
        if (e.key === 'Home') { e.preventDefault(); show(0, true); }
        if (e.key === 'End') { e.preventDefault(); show(tabs.length - 1, true); }
      });
    });
    show(0);
  });

  /* ---------- Mini planner -> full plan ---------- */
  $$('[data-module="mini-planner"] form').forEach((f) => {
    const saved = store.get('mini');
    if (saved) Object.entries(saved).forEach(([k, v]) => { if (f.elements[k]) f.elements[k].value = v; });
    else if (store.get('reason') && f.elements.reason) f.elements.reason.value = store.get('reason');
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      const data = Object.fromEntries(new FormData(f));
      store.set('mini', data);
      location.href = f.dataset.to + '#' + (data.reason || 'from-planner');
    });
  });

  /* ---------- Full wizard ---------- */
  const wiz = $('[data-module="wizard"]');
  if (wiz) {
    const steps = $$('.wiz-step', wiz);
    const navItems = $$('.wiz-nav li', wiz);
    const bar = $('.wiz-progress i', wiz);
    const back = $('[data-back]', wiz), next = $('[data-next]', wiz), send = $('[data-send]', wiz);
    let i = 0;
    const form = $('form', wiz);
    // prefill from homepage
    const mini = store.get('mini');
    const reason = (location.hash || '').slice(1);
    const preReason = (mini && mini.reason) || (REASONS_OK(reason) ? reason : store.get('reason'));
    function REASONS_OK(r) { return ['faith', 'study', 'family', 'career', 'business', 'lifestyle', 'investment', 'other'].includes(r); }
    if (preReason) { const r = form.querySelector(`input[name="reason"][value="${preReason}"]`); if (r) r.checked = true; }
    if (reason.startsWith('svc-')) { const c = form.querySelector('#' + CSS.escape(reason)); if (c) c.checked = true; }
    if (mini) {
      if (mini.country && form.elements.country) form.elements.country.value = mini.country;
      if (mini.timeline && form.elements.when) form.elements.when.value = mini.timeline;
    }
    const valid = () => {
      const fields = $$('input, select, textarea', steps[i]).filter((el) => !el.closest('[hidden]'));
      let ok = true;
      fields.forEach((el) => {
        const group = el.closest('.field');
        let bad = !el.checkValidity();
        if (el.type === 'radio') bad = !!el.required && !form.querySelector(`input[name="${el.name}"]:checked`);
        group?.classList.toggle('is-invalid', bad);
        if (bad) ok = false;
      });
      const reqGroups = $$('[data-require-one]', steps[i]);
      reqGroups.forEach((g) => { const bad = !$$('input:checked', g).length; g.classList.toggle('is-invalid', bad); if (bad) ok = false; });
      if (!ok) $('.is-invalid input, .is-invalid select, .is-invalid textarea', steps[i])?.focus();
      return ok;
    };
    const render = () => {
      steps.forEach((s, k) => (s.hidden = k !== i));
      navItems.forEach((n, k) => { n.classList.toggle('done', k < i); if (k === i) n.setAttribute('aria-current', 'step'); else n.removeAttribute('aria-current'); });
      bar.style.setProperty('--p', ((i + 1) / steps.length).toFixed(3));
      back.hidden = i === 0;
      next.hidden = i === steps.length - 1;
      send.hidden = i !== steps.length - 1;
      if (i === steps.length - 1) review();
      if (!render.first) { $('h2', steps[i]).focus({ preventScroll: true }); wiz.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
      render.first = false;
    };
    render.first = true;
    const review = () => {
      const out = $('[data-review]', wiz);
      const fd = new FormData(form);
      const rows = [];
      $$('[data-label]', form).forEach((el) => {
        const name = el.dataset.label;
        const vals = fd.getAll(el.dataset.name || el.name).filter(Boolean);
        const labels = vals.map((v) => {
          const opt = form.querySelector(`[name="${el.dataset.name || el.name}"][value="${CSS.escape(v)}"]`);
          return opt?.closest('label')?.innerText.trim() || (el.tagName === 'SELECT' ? el.selectedOptions[0]?.text : v);
        });
        if (labels.length) rows.push([name, labels.join(', ')]);
      });
      out.innerHTML = rows.map(([k, v]) => `<div><dt>${k}</dt><dd></dd></div>`).join('');
      $$('dd', out).forEach((dd, k) => (dd.textContent = rows[k][1]));
    };
    // conditional field: family members
    const house = form.elements.household;
    const famBox = $('[data-if-family]', form);
    const syncFam = () => { if (famBox) famBox.hidden = !(house && ['3', '4'].includes(house.value)); };
    house?.addEventListener('change', syncFam); syncFam();
    next.addEventListener('click', () => { if (valid()) { i++; render(); } });
    back.addEventListener('click', () => { i--; render(); });
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!valid()) return;
      const ref = 'MR-' + new Date().toISOString().slice(2, 10).replace(/-/g, '') + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
      $('[data-ref]', wiz).textContent = ref;
      $('.wiz-body form', wiz).hidden = true;
      $('[data-done]', wiz).hidden = false;
      $('[data-done] h2', wiz).focus();
      navItems.forEach((n) => { n.classList.add('done'); n.removeAttribute('aria-current'); });
      // personalise the first checklist from the answers
      const fd = new FormData(form);
      const facts = new Set();
      for (const [k, v] of fd.entries()) facts.add(k + ':' + v);
      $$('[data-when]', wiz).forEach((li) => {
        const w = li.dataset.when.split(' ');
        li.hidden = !(w.includes('all') || w.some((c) => facts.has(c)));
      });
      store.set('mini', null);
    });
    render();
  }

  /* ---------- Live filter: services, FAQ ---------- */
  $$('[data-filter]').forEach((root) => {
    const input = $('input[type="search"]', root);
    const chips = $$('[data-cat-chip]', root);
    const items = $$('[data-item]', root);
    const empty = $('[data-empty]', root);
    const count = $('[data-count]', root);
    let cat = 'all';
    const run = () => {
      const q = (input?.value || '').trim().toLowerCase();
      let n = 0;
      items.forEach((it) => {
        const ok = (cat === 'all' || it.dataset.cat === cat) && (!q || it.textContent.toLowerCase().includes(q));
        it.hidden = !ok; if (ok) n++;
      });
      $$('[data-group]', root).forEach((g) => (g.hidden = !$$('[data-item]:not([hidden])', g).length));
      if (empty) empty.hidden = n > 0;
      if (count) count.textContent = n;
    };
    input?.addEventListener('input', run);
    chips.forEach((c) => c.addEventListener('click', () => {
      cat = c.dataset.catChip;
      chips.forEach((x) => x.setAttribute('aria-pressed', String(x === c)));
      run();
    }));
    run();
  });

  /* ---------- Simple validated forms (contact, partner, newsletter, quote, login) ---------- */
  $$('form[data-module="simple-form"]').forEach((f) => {
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      let ok = true;
      $$('input, select, textarea', f).forEach((el) => {
        const bad = !el.checkValidity();
        el.closest('.field')?.classList.toggle('is-invalid', bad);
        if (bad && ok) { el.focus(); ok = false; }
      });
      if (!ok) return;
      const msg = $('[data-msg]', f);
      msg.hidden = false;
      msg.focus?.();
      if (f.dataset.reset !== 'no') f.reset();
    });
  });
  $$('form[data-module="newsletter"]').forEach((f) => f.addEventListener('submit', (e) => {
    e.preventDefault();
    const inp = $('input', f), m = $('.nl-msg', f);
    m.textContent = inp.checkValidity()
      ? T('Thanks. Sign-up opens when the mailing list is connected; we have not stored your address.', 'شكرًا. يُفتح الاشتراك عند ربط القائمة البريدية؛ لم نحفظ عنوانك.')
      : T('Enter an email address like name@example.com.', 'أدخل بريدًا إلكترونيًا مثل name@example.com.');
  }));

  /* ---------- Quote builder (pricing) ---------- */
  const quote = $('[data-module="quote"]');
  if (quote) {
    const out = $('[data-quote-out]', quote);
    const upd = () => {
      const fd = new FormData($('form', quote));
      const lines = [];
      $$('[data-q]', quote).forEach((el) => {
        const v = el.tagName === 'SELECT' ? el.selectedOptions[0]?.text : (el.type === 'checkbox' ? (el.checked ? el.dataset.q : '') : el.value);
        if (v) lines.push(el.type === 'checkbox' ? v : `${el.dataset.q}: ${v}`);
      });
      out.innerHTML = '';
      lines.forEach((l) => { const li = document.createElement('li'); li.textContent = l; out.append(li); });
    };
    quote.addEventListener('input', upd); quote.addEventListener('change', upd); upd();
  }

  /* ---------- Portal preview tabs ---------- */
  $$('[data-module="portal"]').forEach((p) => {
    const links = $$('aside a', p);
    links.forEach((a) => a.addEventListener('click', (e) => {
      e.preventDefault();
      links.forEach((x) => x.setAttribute('aria-current', String(x === a)));
      $$('[data-view]', p).forEach((v) => (v.hidden = v.dataset.view !== a.dataset.go));
    }));
  });
})();

/* share button on articles: native share sheet where available, otherwise copy link */
document.querySelectorAll('[data-share]').forEach((btn) => {
  btn.addEventListener('click', async () => {
    const data = { title: document.title, url: location.href };
    try {
      if (navigator.share) { await navigator.share(data); return; }
      await navigator.clipboard.writeText(location.href);
      const label = btn.lastChild; const prev = label.textContent;
      label.textContent = btn.dataset.done;
      setTimeout(() => { label.textContent = prev; }, 2000);
    } catch (e) { /* user cancelled the share sheet */ }
  });
});

/* site search: loads a small per-language index on first open */
(() => {
  const dlg = document.querySelector('[data-index]');
  if (!dlg) return;
  const input = dlg.querySelector('[data-search-input]');
  const list = dlg.querySelector('[data-search-results]');
  const empty = dlg.querySelector('[data-search-empty]');
  const hints = dlg.querySelector('[data-search-hints]');
  let index = null;
  const norm = (s) => (s || '').toLowerCase().normalize('NFKD').replace(/[ً-ٰٟ]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي');
  const load = async () => { if (!index) { try { index = await (await fetch(dlg.dataset.index)).json(); } catch (e) { index = []; } } };
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const run = () => {
    const q = norm(input.value.trim());
    hints.hidden = !!q;
    if (!q || !index) { list.innerHTML = ''; empty.hidden = true; return; }
    const words = q.split(/\s+/);
    const hits = index.map((p) => {
      const t = norm(p.t), d = norm(p.d);
      let score = 0;
      for (const w of words) { if (t.includes(w)) score += 3; else if (d.includes(w)) score += 1; else return null; }
      return { p, score };
    }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 12);
    list.innerHTML = hits.map(({ p }) => `<li><a href="${p.u}">${p.k ? `<small>${esc(p.k)}</small>` : ''}<b>${esc(p.t)}</b><span>${esc(p.d)}</span></a></li>`).join('');
    empty.hidden = hits.length > 0;
  };
  document.querySelectorAll('[data-search-open]').forEach((b) => b.addEventListener('click', async () => {
    document.getElementById('drawer')?.open && document.getElementById('drawer').close();
    dlg.showModal(); input.focus(); await load(); run();
  }));
  dlg.querySelector('[data-search-close]').addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
  input.addEventListener('input', run);
  dlg.querySelectorAll('[data-search-q]').forEach((c) => c.addEventListener('click', () => { input.value = c.dataset.searchQ; run(); input.focus(); }));
  input.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); list.querySelector('a')?.click(); } });
  document.addEventListener('keydown', (e) => {
    if ((e.key === '/' || (e.key === 'k' && (e.metaKey || e.ctrlKey))) && !dlg.open && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
      e.preventDefault(); document.querySelector('[data-search-open]').click();
    }
  });
})();

/* =====================================================================
   MOTION + REACTIONS
   ===================================================================== */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* --- reveal on scroll: tag meaningful blocks, stagger siblings --- */
  if (!reduce && 'IntersectionObserver' in window) {
    const sel = [
      'main .section-head', 'main .grid > *', 'main .split > *', 'main .az > li', 'main .statement-h', 'main .statement-steps > li',
      'main .article-body > *', 'main .guide-text > article', 'main .guide-toc', 'main .steps', 'main .faq-list > *', 'main .acc > *',
      'main .frame--photo', 'main .chips', 'main .photo-band .wrap > *', 'main .plan-result', 'main .now-strip', 'main .checklist-stage',
    ].join(',');
    const els = [...document.querySelectorAll(sel)].filter((el) => !el.closest('.page-hero, .map-hero, dialog, [hidden], .portal, .wiz'));
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target;
      el.classList.add('in'); io.unobserve(el);
      // once arrived, hand back to normal hover transitions
      setTimeout(() => el.removeAttribute('data-reveal'), 1500 + (+el.style.getPropertyValue('--d') || 0) * 70);
    }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach((el) => {
      if (el.parentElement.closest('[data-reveal]') && !el.classList.contains('frame--photo')) return; // avoid double-animating nested blocks
      const sibs = [...el.parentElement.children].filter((c) => els.includes(c));
      el.style.setProperty('--d', Math.min(sibs.indexOf(el), 6));
      el.setAttribute('data-reveal', '');
      io.observe(el);
    });
  }

  /* --- header: shadow once scrolled, hides on the way down, returns on the way up --- */
  const header = document.querySelector('.site-header');
  const prog = document.querySelector('.read-progress');
  const top = document.querySelector('[data-to-top]');
  let lastY = scrollY, ticking = false;
  const onScroll = () => {
    const y = scrollY;
    header?.classList.toggle('is-scrolled', y > 8);
    const megaOpen = document.querySelector('.mega.is-open');
    if (header && !megaOpen) {
      if (y > 420 && y > lastY + 6) header.classList.add('is-hidden');
      else if (y < lastY - 6 || y < 420) header.classList.remove('is-hidden');
    }
    if (prog) {
      const h = document.documentElement.scrollHeight - innerHeight;
      prog.style.setProperty('--rp', h > 0 ? Math.min(y / h, 1).toFixed(4) : 0);
    }
    if (top) { const show = y > innerHeight * 1.4; top.classList.toggle('show', show); top.tabIndex = show ? 0 : -1; }
    lastY = y; ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  header?.addEventListener('focusin', () => header.classList.remove('is-hidden'));
  top?.addEventListener('click', () => { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); document.querySelector('.skip')?.focus({ preventScroll: true }); });

  /* --- pointer-follow light on cards and buttons --- */
  if (fine && !reduce) {
    document.addEventListener('pointermove', (e) => {
      const el = e.target.closest?.('.card, .btn');
      if (!el) return;
      const r = el.getBoundingClientRect();
      el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      el.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }
})();

/* ---------- Madinah right now: clock, prayer times, weather ---------- */
(() => {
  const box = document.querySelector('[data-now]');
  if (!box) return;
  const ar = document.documentElement.lang === 'ar';
  const loc = ar ? 'ar-SA-u-nu-latn' : 'en-GB';
  const i18n = JSON.parse(box.dataset.i18n);
  const TZ = 'Asia/Riyadh';
  const q = (s) => box.querySelector(s);
  const parts = (d) => Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: TZ, hour: '2-digit', minute: '2-digit', hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(d).map((p) => [p.type, p.value]));
  const minsNow = () => { const p = parts(new Date()); return +p.hour * 60 + +p.minute; };
  let times = null;

  // time difference vs the visitor (Madinah is UTC+3 all year)
  const diffMin = 180 + new Date().getTimezoneOffset();
  const fmtSpan = (m) => { const h = Math.floor(Math.abs(m) / 60), mm = Math.abs(m) % 60; return (h ? h + ' ' + i18n.hr : '') + (h && mm ? ' ' : '') + (mm ? mm + ' ' + i18n.min : ''); };
  q('[data-now-diff]').textContent = diffMin === 0 ? i18n.same : (diffMin > 0 ? i18n.ahead : i18n.behind).replace('{h}', fmtSpan(diffMin));

  const tick = () => {
    const now = new Date();
    const hm = new Intl.DateTimeFormat(loc, { timeZone: TZ, hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(now);
    const t = q('[data-now-time]');
    const html = hm.replace(':', '<span class="colon">:</span>');
    if (t.innerHTML !== html) t.innerHTML = html;
    q('[data-now-date]').textContent = new Intl.DateTimeFormat(ar ? 'ar-SA-u-ca-gregory-nu-latn' : 'en-GB', { timeZone: TZ, weekday: 'long', day: 'numeric', month: 'long' }).format(now);
    if (times) {
      const m = minsNow();
      const order = ['Fajr', 'Dhuhr', 'Asr', 'Maghrib', 'Isha'];
      const toMin = (s) => { const [h, mm] = s.split(':'); return +h * 60 + +mm; };
      let next = order.find((k) => toMin(times[k]) > m) || 'Fajr';
      box.querySelectorAll('[data-p]').forEach((li) => {
        li.classList.toggle('is-next', li.dataset.p === next);
        li.classList.toggle('is-past', toMin(times[li.dataset.p]) <= m && li.dataset.p !== next);
      });
      let left = toMin(times[next]) - m; if (left < 0) left += 1440;
      q('[data-now-next]').textContent = box.querySelector(`[data-p="${next}"] span`).textContent;
      q('[data-now-count]').textContent = left <= 0 ? i18n.now : i18n.in.replace('{x}', fmtSpan(left));
    }
  };
  tick(); setInterval(tick, 1000);

  const cache = (k, ttl, fn) => {
    try { const c = JSON.parse(sessionStorage.getItem(k)); if (c && Date.now() - c.t < ttl) return Promise.resolve(c.v); } catch (e) {}
    return fn().then((v) => { try { sessionStorage.setItem(k, JSON.stringify({ t: Date.now(), v })); } catch (e) {} return v; });
  };
  const p = parts(new Date());
  cache('mr-prayer-' + p.year + p.month + p.day, 6 * 3600e3, () => fetch(`https://api.aladhan.com/v1/timings/${p.day}-${p.month}-${p.year}?latitude=24.4672&longitude=39.6111&method=4`).then((r) => r.json()).then((j) => ({ t: j.data.timings, h: j.data.date.hijri })))
    .then(({ t, h }) => {
      times = t;
      box.querySelectorAll('[data-p]').forEach((li) => (li.querySelector('time').textContent = t[li.dataset.p].slice(0, 5)));
      q('[data-now-hijri]').textContent = `${+h.day} ${ar ? h.month.ar : h.month.en} ${h.year} ${ar ? 'هـ' : 'AH'}`;
      q('[data-now-prayers]').hidden = false; tick();
    }).catch(() => {});
  cache('mr-wx', 20 * 60e3, () => fetch('https://api.open-meteo.com/v1/forecast?latitude=24.47&longitude=39.61&current=temperature_2m,weather_code&timezone=Asia%2FRiyadh').then((r) => r.json()).then((j) => j.current))
    .then((c) => {
      const code = c.weather_code;
      const k = code === 0 ? 0 : code === 1 ? 1 : code === 2 ? 2 : code === 3 ? 3 : code <= 48 ? 4 : code <= 57 ? 5 : code <= 67 ? 6 : code <= 82 ? 7 : 8;
      q('[data-now-temp]').textContent = Math.round(c.temperature_2m);
      q('[data-now-wx]').textContent = i18n.wx[k];
      q('[data-now-weather]').hidden = false;
    }).catch(() => {});
})();

/* ---------- moving checklist (saved on this device) ---------- */
(() => {
  const root = document.querySelector('[data-checklist]');
  if (!root) return;
  const KEY = 'mr-checklist-v1';
  const ar = document.documentElement.lang === 'ar';
  let state = {};
  try { state = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };
  const boxes = [...root.querySelectorAll('[data-item]')];
  const hideFam = root.querySelector('[data-hide-family]');
  const update = () => {
    const visible = boxes.filter((b) => !(root.classList.contains('hide-family') && b.closest('[data-family]')));
    const done = visible.filter((b) => b.checked).length;
    const pct = visible.length ? Math.round((done / visible.length) * 100) : 0;
    root.style.setProperty('--pct', pct);
    root.querySelector('[data-pct]').textContent = pct + '%';
    root.querySelector('[data-count]').textContent = ar ? `أنجزت ${done} من ${visible.length} خطوة` : `${done} of ${visible.length} steps done`;
    root.querySelectorAll('.checklist-stage').forEach((st) => {
      const bs = [...st.querySelectorAll('[data-item]')].filter((b) => visible.includes(b));
      const d = bs.filter((b) => b.checked).length;
      st.classList.toggle('stage-done', bs.length > 0 && d === bs.length);
      const c = root.querySelector(`[data-stage-count="${st.id}"]`); if (c) c.textContent = `${d}/${bs.length}`;
    });
  };
  boxes.forEach((b) => { b.checked = !!state[b.dataset.item]; b.addEventListener('change', () => { state[b.dataset.item] = b.checked; save(); update(); }); });
  hideFam.checked = !!state._hideFamily; root.classList.toggle('hide-family', hideFam.checked);
  hideFam.addEventListener('change', () => { state._hideFamily = hideFam.checked; root.classList.toggle('hide-family', hideFam.checked); save(); update(); });
  root.querySelector('[data-print]').addEventListener('click', () => print());
  root.querySelector('[data-reset]').addEventListener('click', () => { boxes.forEach((b) => (b.checked = false)); state = { _hideFamily: hideFam.checked }; save(); update(); });
  update();
})();
