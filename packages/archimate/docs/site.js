(function () {
  // Filter tabs
  const filterBtns = document.querySelectorAll('.filter-btn');
  const cards = document.querySelectorAll('.gallery-card');
  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const cat = btn.getAttribute('data-filter');
      cards.forEach(c => {
        const cats = (c.getAttribute('data-cat') || '').split(' ');
        if (cat === 'all' || cats.includes(cat)) {
          c.classList.remove('hidden');
        } else {
          c.classList.add('hidden');
        }
      });
    });
  });

  // Lightbox
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lightbox-img');
  const lbCap = document.getElementById('lightbox-cap');
  const lbClose = document.getElementById('lightbox-close');
  if (lb && lbImg) {
    document.querySelectorAll('.fig-wrap').forEach(wrap => {
      wrap.addEventListener('click', () => {
        const img = wrap.querySelector('img');
        if (!img) return;
        lbImg.src = img.src;
        lbImg.alt = img.alt;
        if (lbCap) lbCap.textContent = wrap.getAttribute('data-caption') || img.alt || '';
        lb.classList.add('open');
      });
    });
    const closeLb = () => lb.classList.remove('open');
    if (lbClose) lbClose.addEventListener('click', closeLb);
    lb.addEventListener('click', e => { if (e.target === lb) closeLb(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') closeLb(); });
  }

  // Copy buttons
  document.querySelectorAll('.copy-btn').forEach(btn => {
    btn.addEventListener('click', async () => {
      const code = btn.parentElement.querySelector('code');
      if (!code) return;
      const orig = btn.textContent;
      try {
        await navigator.clipboard.writeText(code.textContent);
        btn.textContent = btn.getAttribute('data-copied') || 'Copied!';
        setTimeout(() => { btn.textContent = orig; }, 1600);
      } catch (_) {}
    });
  });
})();
