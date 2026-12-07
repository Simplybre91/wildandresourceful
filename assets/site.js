document.documentElement.classList.add('js');
const menuToggle = document.querySelector('.menu-toggle');
const siteMenu = document.getElementById('site-menu');
if (menuToggle && siteMenu) {
  const closeMenu = () => { menuToggle.setAttribute('aria-expanded', 'false'); siteMenu.classList.remove('is-open'); };
  menuToggle.addEventListener('click', () => {
    const open = menuToggle.getAttribute('aria-expanded') !== 'true';
    menuToggle.setAttribute('aria-expanded', String(open)); siteMenu.classList.toggle('is-open', open);
  });
  document.addEventListener('keydown', event => { if (event.key === 'Escape' && siteMenu.classList.contains('is-open')) { closeMenu(); menuToggle.focus(); } });
  siteMenu.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
  matchMedia('(min-width: 901px)').addEventListener('change', closeMenu);
}
document.querySelectorAll('a[href="#subscribe"]').forEach(a => a.addEventListener("click", ev => {
  const s = document.getElementById("subscribe"); if (!s) return;
  ev.preventDefault(); s.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  const i = s.querySelector("input[type=email]"); if (i) i.focus({ preventScroll: true });
}));

const results = document.getElementById("results");
if (results) {
  const q = (new URLSearchParams(location.search).get("q") || "").trim();
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  document.getElementById("sh").textContent = q ? `Search: "${q}"` : "Search";
  const box = document.querySelector('.search input[name="q"]'); if (box) box.value = q;
  fetch("/posts.json").then(r => { if (!r.ok) throw new Error('Search unavailable'); return r.json(); }).then(posts => {
    const hits = q ? posts.filter(p => (p.title + " " + p.dek + " " + p.cat + " " + p.text).toLowerCase().includes(q.toLowerCase())) : [];
    document.getElementById("sc").textContent = q ? `${hits.length} result${hits.length === 1 ? "" : "s"}` : "Type a word in the search box above.";
    results.innerHTML = hits.length ? hits.map(p => `<div class="item"><a class="thumb" href="${esc(p.url || '/'+p.slug+'/')}" aria-hidden="true" tabindex="-1"><img src="${esc(p.img)}" alt="" loading="lazy"></a>
      <div><span class="label" style="margin-top:0">${esc(p.cat)}</span><h2><a href="${esc(p.url || '/'+p.slug+'/')}">${esc(p.title)}</a></h2>
      <p>${esc(p.dek)}</p><small>${p.cat === 'Free tools' ? 'Free tool · No signup needed' : p.cat === 'Digital products' ? 'Digital product · See listing details' : `${esc(p.date)} · ${p.read} min read`}</small></div></div>`).join("")
      : (q ? '<div class="empty">No posts match that yet. Try another word.</div>' : "");
  }).catch(() => {
    document.getElementById('sc').textContent = 'Search is temporarily unavailable.';
    results.innerHTML = '<div class="empty"><p>You can still browse all the articles and free tools.</p><a class="text-link" href="/blog/">Browse articles →</a> <a class="text-link" href="/tools/">Explore free tools →</a></div>';
  });
}
