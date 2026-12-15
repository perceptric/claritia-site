// The home page's moving parts: the Email and lead capture tabs (with the email Tia drafts), the Tia jobs, the agent
// picker and the Plan, Build, Launch and Improve story that follows the scroll. The HTML is the finished state, so every
// section reads the same with JavaScript or motion off, or with ?still=1. Each tab's other states are <template>s.
(function () {
  'use strict';
  var still = /[?&]still=/.test(location.search) ||
    (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var SPIN = '<svg class="n3-i n3-spin" viewBox="0 0 16 16" aria-hidden="true" style="color: #0c8c5e"><path d="M8 2a6 6 0 1 1-6 6"></path></svg>';

  function tpl(kind, i) {
    var t = document.querySelector('template[data-n3-t="' + kind + '"][data-i="' + i + '"]');
    return t ? t.content.cloneNode(true) : null;
  }
  function tplEl(kind, i) {
    var f = tpl(kind, i);
    return f ? f.firstElementChild : null;
  }
  function swap(id, node) {
    var old = document.getElementById(id);
    if (old && node) old.replaceWith(node);
    return node;
  }
  function inView(el, part) {
    if (!el) return false;
    var r = el.getBoundingClientRect(), vh = window.innerHeight || 800;
    return r.top < vh * (1 - part) && r.bottom > vh * part;
  }
  function ease(x) { x = Math.min(1, Math.max(0, x)); return 1 - Math.pow(1 - x, 3); }
  function at(el) {
    var m = /--(?:at|e):\s*([0-9.]+)/.exec(el.getAttribute('style') || '');
    return m ? parseFloat(m[1]) : null;
  }
  function bar(btn) {
    // the thin progress line inside a selected tab button
    var spans = btn ? btn.querySelectorAll('span') : [];
    for (var i = spans.length - 1; i >= 0; i--) {
      if (/height: 2px/.test(spans[i].getAttribute('style') || '') && spans[i].parentElement !== btn) return spans[i];
    }
    return null;
  }
  function setBar(btn, f) {
    var b = bar(btn);
    if (b) { b.style.transition = 'width .25s linear'; b.style.width = Math.round(f * 100) + '%'; }
  }
  function indexIn(list, el) { return Array.prototype.indexOf.call(list, el); }

  // ---------------------------------------------------------------- Email and lead capture
  var F = { i: 0, manual: false, start: 0, vis: false, timer: 0 };
  var EMAIL = { subj: 'Join us live on March 12', title: 'How ops teams cut handoffs in half' };

  function formsShow(i) {
    var sec = swap('forms', tplEl('forms', i));
    F.i = i; F.start = Date.now();
    if (i === 0) emailPlay(sec);
    return sec;
  }
  function findText(root, sel, text) {
    var all = root.querySelectorAll(sel);
    for (var i = 0; i < all.length; i++) if (all[i].textContent.trim() === text) return all[i];
    return null;
  }
  function rowValue(root, label) {
    var rows = root.querySelectorAll('.n3-ir');
    for (var i = 0; i < rows.length; i++) {
      var s = rows[i].firstElementChild;
      if (s && s.textContent.trim() === label) return rows[i].querySelector('b');
    }
    return null;
  }
  function emailPlay(sec) {
    clearInterval(F.timer);
    if (still || !sec) return;
    var ux = sec.querySelector('.n3-ux');
    if (!ux) return;
    ux.setAttribute('data-n3-anim', '');
    var staged = Array.prototype.filter.call(ux.querySelectorAll('[style*="--e:"]'), function (el) { return at(el) !== null; });
    var subj = findText(ux, 'b', EMAIL.subj), title = findText(ux, 'b', EMAIL.title);
    var nums = [['Contacts', 4820, function (v) { return Math.round(v).toLocaleString('en-US'); }, 3, 7],
      ['Opened', 48, function (v) { return Math.round(v) + '%'; }, 17, 20],
      ['Clicked', 9.2, function (v) { return v.toFixed(1) + '%'; }, 17, 20],
      ['Signed up', 212, function (v) { return String(Math.round(v)); }, 17, 20]]
      .map(function (n) { return { el: rowValue(ux, n[0]), to: n[1], fmt: n[2], a: n[3], b: n[4] }; });
    var stat = ux.querySelector('.n3-estat'), statDone = stat ? stat.innerHTML : '';
    var time = null, ivs = ux.querySelectorAll('.n3-iv');
    for (var k = 0; k < ivs.length; k++) if (/Tue, Mar 2/.test(ivs[k].textContent)) time = ivs[k];
    var timeDone = time ? time.innerHTML : '';
    var tgs = ux.querySelectorAll('.n3-uinsp .n3-tg');
    var badges = [];
    var hb = ux.querySelector('.n3-ubar .n3-bd'); if (hb) badges.push([hb, hb.className, hb.textContent]);
    var rb = ux.querySelector('.n3-rl.n3-on .n3-bd'); if (rb) badges.push([rb, rb.className, rb.textContent]);
    var e = 0;
    function k01(a, b) { return Math.min(1, Math.max(0, (e - a) / (b - a))); }
    function typed(el, text, a, b) {
      if (!el) return;
      var n = Math.round(text.length * k01(a, b));
      el.innerHTML = '';
      el.appendChild(document.createTextNode(text.slice(0, n)));
      if (e >= a && n < text.length) { var c = document.createElement('span'); c.className = 'n3-caret'; el.appendChild(c); }
    }
    function render() {
      staged.forEach(function (el) { el.classList.toggle('n3x-hide', e < at(el)); });
      typed(subj, EMAIL.subj, 2, 5);
      typed(title, EMAIL.title, 6, 10);
      nums.forEach(function (n) { if (n.el) n.el.textContent = n.fmt(n.to * ease(k01(n.a, n.b))); });
      if (stat) stat.innerHTML = e >= 13 ? statDone : SPIN + 'Tia is drafting the invite';
      if (time) time.innerHTML = e >= 12 ? timeDone : SPIN + '<span class="n3-mu">' + (e >= 8 ? 'Checking past opens' : 'Waiting for the draft') + '</span>';
      if (tgs[0]) tgs[0].classList.toggle('n3-on', e >= 15);
      if (tgs[1]) tgs[1].classList.toggle('n3-on', e >= 16);
      badges.forEach(function (b) {
        var done = e >= 21;
        b[0].className = done ? b[1] : 'n3-bd n3-n';
        b[0].textContent = done ? b[2] : 'Draft';
      });
    }
    render();
    F.timer = setInterval(function () {
      if (!ux.isConnected) { clearInterval(F.timer); return; }
      e += 1; render();
      if (e >= 26) clearInterval(F.timer);
    }, 450);
    F.eEnd = Date.now() + 26 * 450;
  }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('#forms button.n3-job');
    if (!b) return;
    var i = indexIn(document.querySelectorAll('#forms button.n3-job'), b);
    F.manual = true;
    var sec = formsShow(i);
    var nb = sec && sec.querySelectorAll('button.n3-job')[i];
    if (nb) { setBar(nb, 1); nb.focus({ preventScroll: true }); }
  });

  // ---------------------------------------------------------------- Tia jobs
  var J = { i: 0, manual: false, vis: false, timer: 0, msgs: [], shown: 0, hold: 0 };
  function tiaShow(i, play) {
    var sec = swap('tia', tplEl('tia', i));
    J.i = i; J.hold = 0;
    var first = sec && sec.querySelector('.n3-rise');
    J.msgs = first ? Array.prototype.slice.call(first.parentElement.children) : [];
    J.shown = J.msgs.length;
    if (play && !still) {
      J.shown = 0;
      J.msgs.forEach(function (m) { m.classList.add('n3x-off'); });
    }
    return sec;
  }
  function tiaStep() {
    if (!J.vis) return;
    var sec = document.getElementById('tia');
    var btn = sec && sec.querySelectorAll('button.n3-job')[J.i];
    if (J.shown < J.msgs.length) {
      var m = J.msgs[J.shown++];
      m.classList.remove('n3x-off');
      m.classList.add('n3x-in');
    } else if (!J.manual) {
      J.hold += 1;
      if (J.hold >= 6) { tiaShow((J.i + 1) % document.querySelectorAll('template[data-n3-t="tia"]').length, true); return; }
    }
    if (btn && !J.manual) setBar(btn, (J.shown + J.hold) / (J.msgs.length + 6));
  }
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('#tia button.n3-job');
    if (!b) return;
    var i = indexIn(document.querySelectorAll('#tia button.n3-job'), b);
    J.manual = true;
    var sec = tiaShow(i, true);
    var nb = sec && sec.querySelectorAll('button.n3-job')[i];
    if (nb) { setBar(nb, 1); nb.focus({ preventScroll: true }); }
  });

  // ---------------------------------------------------------------- Agents
  var A = { ag: 1, ap: 0, timer: 0 };
  function agentsRender(play) {
    var sec = tplEl('agp', A.ap), pills = tplEl('aga', A.ag);
    if (!sec || !pills) return;
    var row = sec.querySelector('button').parentElement, prow = pills.querySelector('button').parentElement;
    row.replaceWith(prow);
    var bar1 = sec.querySelector('.n3-ux .n3-ubar'), bar2 = pills.querySelector('.n3-ux .n3-ubar');
    if (bar1 && bar2) bar1.replaceWith(bar2);
    swap('agents', sec);
    clearInterval(A.timer);
    var head = sec.querySelector('.n3-ux .n3-ubar');
    var body = head && head.nextElementSibling;
    if (!play || still || !body) return;
    var kids = Array.prototype.slice.call(body.children), n = 0;
    kids.forEach(function (k) { k.classList.add('n3x-off'); });
    A.timer = setInterval(function () {
      if (n >= kids.length || !body.isConnected) { clearInterval(A.timer); return; }
      kids[n].classList.remove('n3x-off'); kids[n].classList.add('n3x-in'); n++;
    }, 380);
  }
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('#agents button');
    if (!b) return;
    var all = document.querySelectorAll('#agents button'), i = indexIn(all, b);
    if (i < 0 || i >= 12) return;
    if (i < 6) A.ag = i; else A.ap = i - 6;
    agentsRender(i >= 6);
  });

  // ---------------------------------------------------------------- Plan, Build, Launch, Improve
  var H = { hs: 0, hp: 1, raf: 0 };
  function howApply() {
    var st = document.getElementById('how-sticky');
    if (!st) return;
    var hp = still ? 1 : H.hp, hs = H.hs;
    Array.prototype.forEach.call(st.querySelectorAll('[style*="--at:"]'), function (el) {
      var t = at(el); if (t !== null) el.classList.toggle('n3x-hide', hp < t);
    });
    var tabs = st.querySelectorAll('[role=tab]');
    Array.prototype.forEach.call(tabs, function (t, i) {
      var b = t.querySelector('.n3-tb > span');
      if (b) b.style.width = (i < hs ? 100 : i === hs ? Math.round(hp * 100) : 0) + '%';
    });
    if (hs === 1) {
      var cards = st.querySelectorAll('.n3-hright .n3-card'), shown = 0;
      Array.prototype.forEach.call(cards, function (c) { if (!c.classList.contains('n3x-hide')) shown++; });
      var lab = st.querySelector('[data-n3-drafted]');
      if (lab) lab.textContent = shown + ' of 6 drafted';
      Array.prototype.forEach.call(st.querySelectorAll('.n3-hright div[style*="height: 4px"]'), function (d) {
        d.style.width = Math.round(shown / 6 * 100) + '%';
      });
    }
    if (hs === 3) {
      Array.prototype.forEach.call(st.querySelectorAll('[data-n3-count]'), function (el) {
        var v = el.getAttribute('data-n3-count'), pre = v.charAt(0) === '$' ? '$' : '', n = parseFloat(v.replace('$', ''));
        el.textContent = pre + Math.round(n * ease(hp / 0.45));
      });
      Array.prototype.forEach.call(st.querySelectorAll('[data-n3-w]'), function (el) {
        el.style.width = Math.round(parseFloat(el.getAttribute('data-n3-w')) * ease((hp - 0.15) / 0.45)) + '%';
      });
    }
  }
  function howStep(i) {
    var st = document.getElementById('how-sticky'), f = tpl('how', i);
    if (!st || !f) return;
    st.innerHTML = '';
    st.appendChild(f);
    st.setAttribute('data-n3-anim', '');
    H.hs = i;
  }
  function howRead() {
    var tr = document.getElementById('how-track'), st = document.getElementById('how-sticky');
    if (!tr || !st) return;
    var cs = getComputedStyle(st);
    if (cs.position !== 'sticky') { H.hp = 1; howApply(); return; }
    var r = tr.getBoundingClientRect(), top = parseFloat(cs.top) || 0;
    var span = r.height - st.offsetHeight;
    if (span <= 0) return;
    var p = Math.min(1, Math.max(0, (top - r.top) / span));
    var hs = Math.min(3, Math.floor(p * 4)), hp = p >= 1 ? 1 : p * 4 - hs;
    if (hs === 0 && r.top > top) hp = 0;
    hp = Math.round(Math.min(1, hp / 0.85) * 40) / 40;
    if (hs !== H.hs) howStep(hs);
    H.hp = hp;
    howApply();
  }
  document.addEventListener('click', function (ev) {
    var t = ev.target.closest && ev.target.closest('#how [role=tab]');
    if (!t) return;
    var i = indexIn(document.querySelectorAll('#how [role=tab]'), t);
    var tr = document.getElementById('how-track'), st = document.getElementById('how-sticky');
    if (getComputedStyle(st).position !== 'sticky') { howStep(i); H.hp = 1; howApply(); return; }
    var top = parseFloat(getComputedStyle(st).top) || 0, r = tr.getBoundingClientRect();
    var span = r.height - st.offsetHeight;
    window.scrollBy({ top: r.top - top + (i / 4 + 0.215) * span, behavior: still ? 'auto' : 'smooth' });
  });

  // ---------------------------------------------------------------- one loop for what is on screen
  function onScroll() {
    if (H.raf) return;
    H.raf = requestAnimationFrame(function () {
      H.raf = 0;
      howRead();
      var fv = inView(document.getElementById('forms'), 0.3);
      if (fv && !F.vis && F.i === 0 && !still) { F.start = Date.now(); emailPlay(document.getElementById('forms')); }
      F.vis = fv;
      var tv = inView(document.getElementById('tia'), 0.3);
      if (tv && !J.started && !still) { J.started = true; tiaShow(J.i, true); }
      J.vis = tv;
    });
  }
  document.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  if (!still) {
    setInterval(function () {
      // the forms tabs move on by themselves until someone clicks one
      if (F.manual || !F.vis) return;
      var hold = F.i === 0 ? 26 * 450 + 2500 : 7000, el = Date.now() - F.start;
      var sec = document.getElementById('forms');
      var btn = sec && sec.querySelectorAll('button.n3-job')[F.i];
      setBar(btn, Math.min(1, el / hold));
      if (el >= hold) formsShow((F.i + 1) % document.querySelectorAll('template[data-n3-t="forms"]').length);
    }, 250);
    setInterval(tiaStep, 1000);
  }
  onScroll();
})();
