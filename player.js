// Player mínimo: escala 1920x1080, navegação, fragments, notas (N), tela cheia (F), #/n na URL.
(() => {
  const deck = document.getElementById('deck');
  const slides = [...deck.children];
  const notes = document.getElementById('notes');
  const count = document.getElementById('count');
  let cur = 0, step = 0, countTimer;

  // grupos de fragments por slide: mesmo data-fragment-index aparece no mesmo clique
  const groups = slides.map(s => {
    let auto = 0;
    const byIdx = new Map();
    s.querySelectorAll('.fragment').forEach(el => {
      const i = el.dataset.fragmentIndex !== undefined ? +el.dataset.fragmentIndex : 1000 + auto++;
      if (!byIdx.has(i)) byIdx.set(i, []);
      byIdx.get(i).push(el);
    });
    return [...byIdx.keys()].sort((a, b) => a - b).map(k => byIdx.get(k));
  });

  function fit() {
    const k = Math.min(innerWidth / 1920, innerHeight / 1080);
    deck.style.transform = `scale(${k})`;
  }

  function render() {
    slides.forEach((s, i) => s.classList.toggle('cur', i === cur));
    groups[cur].forEach((g, i) => g.forEach(el => el.classList.toggle('visible', i < step)));
    slides.forEach((s, i) => s.querySelectorAll('video').forEach(v => i === cur ? v.play().catch(() => {}) : v.pause()));
    const aside = slides[cur].querySelector('aside');
    notes.textContent = aside ? aside.textContent : '';
    history.replaceState(null, '', `#/${cur + 1}`);
    count.textContent = `${cur + 1} / ${slides.length}`;
    count.classList.add('show');
    clearTimeout(countTimer);
    countTimer = setTimeout(() => count.classList.remove('show'), 1500);
  }

  function go(i, allShown = false) {
    if (i < 0 || i >= slides.length) return;
    cur = i;
    step = allShown ? groups[i].length : 0;
    render();
  }
  function next() { if (step < groups[cur].length) { step++; render(); } else go(cur + 1); }
  function prev() { if (step > 0) { step--; render(); } else go(cur - 1, true); }

  addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.key;
    if (['ArrowRight', 'ArrowDown', ' ', 'PageDown', 'Enter'].includes(k)) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
    else if (k === 'Home') go(0);
    else if (k === 'End') go(slides.length - 1);
    else if (k === 'n' || k === 'N') notes.hidden = !notes.hidden;
    else if (k === 'f' || k === 'F') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
  });
  deck.addEventListener('click', e => {
    if (e.target.closest('a,video')) return;
    (e.clientX < innerWidth / 3 ? prev : next)();
  });
  let tx = null;
  addEventListener('touchstart', e => { tx = e.touches[0].clientX; }, { passive: true });
  addEventListener('touchend', e => {
    if (tx === null) return;
    const dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 40) (dx < 0 ? next : prev)();
  });
  addEventListener('resize', fit);

  const m = location.hash.match(/^#\/(\d+)/);
  fit();
  go(m ? Math.min(Math.max(+m[1] - 1, 0), slides.length - 1) : 0);
})();
