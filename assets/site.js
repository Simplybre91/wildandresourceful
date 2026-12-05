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
  fetch("/posts.json").then(r => r.json()).then(posts => {
    const hits = q ? posts.filter(p => (p.title + " " + p.dek + " " + p.cat + " " + p.text).toLowerCase().includes(q.toLowerCase())) : [];
    document.getElementById("sc").textContent = q ? `${hits.length} result${hits.length === 1 ? "" : "s"}` : "Type a word in the search box above.";
    results.innerHTML = hits.length ? hits.map(p => `<div class="item"><a class="thumb" href="/${p.slug}/" aria-hidden="true" tabindex="-1"><img src="${esc(p.img)}" alt="" loading="lazy"></a>
      <div><span class="label" style="margin-top:0">${esc(p.cat)}</span><h2><a href="/${p.slug}/">${esc(p.title)}</a></h2>
      <p>${esc(p.dek)}</p><small>${p.date} · ${p.read} min read</small></div></div>`).join("")
      : (q ? '<div class="empty">No posts match that yet. Try another word.</div>' : "");
  });
}
