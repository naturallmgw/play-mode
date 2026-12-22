// Play Mode: small scripts for every page. No libraries.
// theme toggle, progress (localStorage 'pm-done'), world map and progress bars, copy buttons,
// quizzes, click-to-load YouTube videos, and the little editor in the home page hero.
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  // theme
  var tg = $('#theme');
  function setLabel() {
    var dark = document.documentElement.dataset.theme === 'dark';
    if (tg) tg.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
  }
  setLabel();
  if (tg) tg.addEventListener('click', function () {
    var t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = t;
    store.set('pm-theme', t);
    var m = $('meta[name=theme-color]'); if (m) m.content = t === 'dark' ? '#1c1d21' : '#eceef2';
    setLabel();
  });

  // progress
  function done() { try { return JSON.parse(store.get('pm-done', '[]')) || []; } catch (e) { return []; } }
  function saveDone(a) { store.set('pm-done', JSON.stringify(a)); }
  function paint() {
    var d = done();
    var tot = $('#tot');
    if (tot) tot.textContent = d.length + ' / ' + tot.dataset.total + ' done';
    $$('.mod').forEach(function (el) { el.classList.toggle('done', d.indexOf(el.id.slice(2)) >= 0); });
    $$('.map .mn').forEach(function (el) { el.classList.toggle('done', d.indexOf(el.dataset.m) >= 0); });
    $$('.world').forEach(function (w) {
      var mods = $$('.mod', w), n = mods.filter(function (m) { return m.classList.contains('done'); }).length;
      var bar = $('.prog .bar i', w), cnt = $('.prog .cnt', w);
      if (bar) bar.style.width = (mods.length ? 100 * n / mods.length : 0) + '%';
      if (cnt) cnt.textContent = n + ' of ' + mods.length + ' complete';
    });
    $$('.done[data-m]').forEach(function (b) {
      var on = d.indexOf(b.dataset.m) >= 0;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? 'Level complete ✓' : 'Mark level complete';
    });
  }
  $$('.done[data-m]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = done(), i = d.indexOf(b.dataset.m);
      if (i >= 0) d.splice(i, 1); else d.push(b.dataset.m);
      saveDone(d); paint();
    });
  });
  paint();
  // repaint when progress changes in another tab or arrives from the learner's account
  window.addEventListener('storage', function (e) { if (e.key === 'pm-done') paint(); });

  // search: every word typed must appear in a module's title, topics, intro, headings or script names
  var find = $('#find'), out = $('#findResults'), fc = $('#findCount');
  if (find && out) {
    var mods = $$('.mod[data-find]');
    var run = function () {
      var words = find.value.toLowerCase().split(/\s+/).filter(Boolean);
      out.innerHTML = '';
      if (!words.length) { out.hidden = true; fc.textContent = ''; return; }
      var hits = mods.filter(function (m) {
        var h = m.dataset.find;
        return words.every(function (w) { return h.indexOf(w) >= 0; });
      });
      // lessons whose title has the words come first
      var inTitle = function (m) { var t = m.dataset.title.toLowerCase(); return words.every(function (w) { return t.indexOf(w) >= 0; }) ? 0 : 1; };
      hits.sort(function (a, b) { return inTitle(a) - inTitle(b); });
      hits.slice(0, 12).forEach(function (m) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = m.dataset.href;
        a.textContent = m.dataset.title;
        var p = $('.topics', m);
        if (p) { var s = document.createElement('span'); s.textContent = p.textContent; a.appendChild(s); }
        li.appendChild(a); out.appendChild(li);
      });
      out.hidden = hits.length === 0;
      fc.textContent = hits.length === 0 ? 'No lessons match' : hits.length === 1 ? '1 lesson' : (hits.length > 12 ? 'Showing 12 of ' : '') + hits.length + ' lessons';
    };
    find.addEventListener('input', run);
    find.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { var a = $('a', out); if (a) { e.preventDefault(); location.href = a.href; } }
      if (e.key === 'Escape') { find.value = ''; run(); }
    });
  }

  // copy buttons on code blocks
  $$('pre.astro-code').forEach(function (pre) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'cpy'; b.textContent = 'Copy';
    b.addEventListener('click', function () {
      var text = pre.querySelector('code') ? pre.querySelector('code').innerText : pre.innerText;
      var ok = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1400); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(ok, function () { b.textContent = 'Select and copy'; });
      else b.textContent = 'Select and copy';
    });
    pre.appendChild(b);
  });

  // quizzes: <div class="quiz" data-json='[{"q":..,"o":[..],"a":1,"w":".."}]'>
  $$('.quiz').forEach(function (el) {
    var qs; try { qs = JSON.parse(el.dataset.json || '[]'); } catch (e) { return; }
    var right = 0, answered = 0;
    var score = document.createElement('p'); score.className = 'qscore';
    function upd() { score.textContent = answered < qs.length ? answered + ' of ' + qs.length + ' answered' : 'Score: ' + right + ' of ' + qs.length; }
    qs.forEach(function (q, qi) {
      var box = document.createElement('div'); box.className = 'qq';
      var p = document.createElement('p'); p.textContent = (qi + 1) + '. ' + q.q; box.appendChild(p);
      var opts = document.createElement('div'); opts.className = 'qo'; box.appendChild(opts);
      var why = document.createElement('p'); why.className = 'qw'; why.hidden = true;
      q.o.forEach(function (o, oi) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = o;
        b.addEventListener('click', function () {
          $$('button', opts).forEach(function (x, xi) { x.disabled = true; if (xi === q.a) x.classList.add('right'); });
          if (oi !== q.a) b.classList.add('wrong'); else right++;
          answered++;
          why.textContent = (oi === q.a ? 'Right. ' : 'Not quite. ') + q.w; why.hidden = false; upd();
        });
        opts.appendChild(b);
      });
      box.appendChild(why); el.appendChild(box);
    });
    upd(); el.appendChild(score);
  });

  // YouTube: load the player only when asked
  $$('.video[data-yt]').forEach(function (v) {
    var btn = $('.yt-face', v); if (!btn) return;
    btn.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube.com/embed/' + encodeURIComponent(v.dataset.yt) + '?autoplay=1&rel=0';
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.title = btn.getAttribute('aria-label').replace(/^Play the video: /, '');
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen = true;
      btn.replaceWith(f);
    });
  });

  // the little editor in the hero
  var scene = $('#edScene');
  if (scene) {
    var NS = 'http://www.w3.org/2000/svg';
    var grid = $('#edGrid'), player = $('#edPlayer'), enemy = $('#edEnemy'), bullets = $('#edBullets');
    var HOR = 70, CX = 210, F = 430, CAMY = 2.4, CAMZ = -4.5;
    function proj(x, z) { var dz = z - CAMZ; return [CX + F * x / dz, HOR + F * CAMY / dz, 11 / dz]; }
    for (var i = -7; i <= 7; i++) {
      var a = proj(i, -1.5), b = proj(i, 16), l = document.createElementNS(NS, 'line');
      l.setAttribute('x1', a[0]); l.setAttribute('y1', a[1]); l.setAttribute('x2', b[0]); l.setAttribute('y2', b[1]); grid.appendChild(l);
    }
    for (var j = -1; j <= 16; j++) {
      var c = proj(-7, j), d = proj(7, j), m = document.createElementNS(NS, 'line');
      m.setAttribute('x1', c[0]); m.setAttribute('y1', c[1]); m.setAttribute('x2', d[0]); m.setAttribute('y2', d[1]); grid.appendChild(m);
    }
    var playBtn = $('#edPlay'), st = $('#edSt'), log = $('#edLog'), px = $('#px'), pz = $('#pz'), ammoEl = $('#ammo'), hpEl = $('#hp');
    var playing = false, t = 0, last = 0, shotT = 0, ammo = 30, hp = 100, shots = [], reload = 0;
    var E = { x: 2.4, z: 7 };
    function place(g, x, z) { var p = proj(x, z); g.setAttribute('transform', 'translate(' + p[0].toFixed(1) + ' ' + p[1].toFixed(1) + ') scale(' + p[2].toFixed(3) + ')'); return p; }
    function ppos(tt) { return { x: -1.6 + Math.cos(tt * 0.7) * 1.8, z: 2.6 + Math.sin(tt * 0.7) * 1.6 }; }
    function draw() {
      var P = ppos(t); place(player, P.x, P.z); place(enemy, E.x, E.z);
      // draw the nearer object last
      if (P.z < E.z) scene.appendChild(player); else scene.insertBefore(player, bullets);
      px.textContent = P.x.toFixed(2); pz.textContent = P.z.toFixed(2);
      ammoEl.textContent = ammo; hpEl.style.width = hp + '%';
      hpEl.style.background = hp > 50 ? 'var(--ok)' : hp > 25 ? 'var(--warn)' : 'var(--bad)';
    }
    function frame(now) {
      if (!playing) return;
      var dt = Math.min(0.05, (now - (last || now)) / 1000); last = now; t += dt;
      shotT -= dt;
      if (reload > 0) { reload -= dt; if (reload <= 0) { ammo = 30; log.textContent = 'Gun: reloaded, 30 rounds.'; } }
      else if (shotT <= 0) {
        shotT = 0.28; ammo--;
        var P = ppos(t); shots.push({ x: P.x, z: P.z, k: 0, x0: P.x, z0: P.z });
        if (ammo <= 0) { reload = 1.2; log.textContent = 'Gun: out of ammo, reloading...'; }
      }
      shots = shots.filter(function (s) {
        s.k += dt * 3.2;
        if (s.k >= 1) {
          hp -= 25;
          if (hp <= 0) { hp = 100; log.textContent = 'Enemy: died, respawning. Debug.Log("Hit for 25 damage");'; }
          else log.textContent = 'Enemy took 25 damage, ' + hp + ' health left.';
          return false;
        }
        return true;
      });
      while (bullets.firstChild) bullets.removeChild(bullets.firstChild);
      shots.forEach(function (s) {
        var x = s.x0 + (E.x - s.x0) * s.k, z = s.z0 + (E.z - s.z0) * s.k, p = proj(x, z);
        var dot = document.createElementNS(NS, 'circle');
        dot.setAttribute('cx', p[0]); dot.setAttribute('cy', p[1] - 28 * p[2]); dot.setAttribute('r', Math.max(1.5, 3 * p[2])); dot.setAttribute('class', 'bullet');
        bullets.appendChild(dot);
      });
      draw();
      requestAnimationFrame(frame);
    }
    function setPlay(on) {
      playing = on; last = 0;
      playBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
      playBtn.setAttribute('aria-label', on ? 'Stop' : 'Play');
      st.textContent = on ? 'Play mode' : 'Edit mode';
      document.body.classList.toggle('playing', on);
      if (on) { log.textContent = 'Entered Play mode. Update() now runs every frame.'; requestAnimationFrame(frame); }
      else { t = 0; ammo = 30; hp = 100; shots = []; reload = 0; while (bullets.firstChild) bullets.removeChild(bullets.firstChild); draw(); log.textContent = 'Back in Edit mode: changes made while playing are thrown away.'; }
    }
    var mode = 'edit';
    playBtn.addEventListener('click', function () { if (mode === 'edit') { mode = 'play'; setPlay(true); } else { mode = 'edit'; setPlay(false); } });
    $('#edPause').addEventListener('click', function () {
      if (mode === 'play') { mode = 'pause'; playing = false; st.textContent = 'Paused'; log.textContent = 'Paused. Press pause again to carry on, or play to stop.'; }
      else if (mode === 'pause') { mode = 'play'; playing = true; last = 0; st.textContent = 'Play mode'; requestAnimationFrame(frame); }
    });
    draw();
  }
})();
