"""Adds the pixel posters to open-play.html and builds the page around all the posters.

Each pixel poster is embedded whole (iframe srcdoc), so its styles and scripts stay
separate from the rest of the page and its Download buttons work as on its own page.
The block between the PIXEL-POSTERS markers also holds the page shell: a sidebar of
posters on PC, a dropdown on phones, one poster per page (#link per poster), and the
styling of the toolbars. The posters themselves are never touched by this script.
Re-running replaces only the block between the markers.

Run from the project folder:
  python _build/build_pixel.py && python _build/add_pixel_sections.py
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(ROOT, 'open-play.html')
START, END = '<!-- PIXEL-POSTERS:START -->', '<!-- PIXEL-POSTERS:END -->'

POST, STORY = 'Facebook post · 4:5', 'Facebook story · 9:16'
GIF, STILL = 'animated + GIF', 'still'

# (section title — also gives the #link, menu label, size/type tags, file)
POSTERS = [
    ('Open Play · Unli Games · Facebook Post (animated + GIF)', 'Unli Games · post', f'{POST} · {GIF}', 'open-play-unli-post.html'),
    ('Open Play · Unli Games · Facebook Story (still)', 'Unli Games · story', f'{STORY} · {STILL}', 'open-play-unli-story.html'),
    ('Open Play · Pixel Version', 'Open Play', f'{POST} · {GIF}', 'open-play-pixel.html'),
    ('No Paint Court Promo · Pixel Version', 'No Paint Court Promo', f'{POST} · {GIF}', 'index-pixel.html'),
    ('Court Availability · Pixel Version', 'Court Availability', f'{POST} · {GIF}', 'court-availability-pixel.html'),
    ('Open Play · Pixel Version (No Animation)', 'Open Play · story', f'{STORY} · {STILL}', 'open-play-pixel-static.html'),
    ('No Paint Court Promo · Pixel Version (No Animation)', 'No Paint Court Promo · story', f'{STORY} · {STILL}', 'index-pixel-static.html'),
    ('Court Availability · Pixel Version (No Animation)', 'Court Availability · story', f'{STORY} · {STILL}', 'court-availability-pixel-static.html'),
    ('Pixel Logo · Pickle sa Balay', 'Pixel Logo', f'{POST} · {GIF}', 'logo-pixel.html'),
    ('Pixel Logo · Pickle sa Balay (No Animation)', 'Pixel Logo · still', f'{POST} · {STILL}', 'logo-pixel-static.html'),
]

# Inside each pixel-poster frame: only the controls around the poster are restyled
# to match the page. Nothing inside the poster (#flyer) is changed.
FRAME_CSS = r"""<style>
html,body{background:transparent!important}
body{min-height:0!important;padding:0 0 12px!important}
.toolbar{width:min(100%,880px);margin:0 0 18px!important;padding:14px;gap:10px!important;justify-content:flex-start!important;
  background:#241830;border:1px solid rgba(255,255,255,.09);border-radius:14px}
.toolbar .btn{font:700 14px/1.2 "Manrope",system-ui,sans-serif!important;letter-spacing:0!important;text-transform:none!important;
  border-radius:10px!important;padding:11px 16px!important;min-height:42px;box-shadow:none!important;transform:none!important;
  background:rgba(255,255,255,.07)!important;color:#F3EDF7!important;border:1px solid rgba(255,255,255,.16)!important;
  transition:background .15s,border-color .15s!important}
.toolbar .btn:hover:not(:disabled){background:rgba(255,255,255,.13)!important;border-color:rgba(255,255,255,.3)!important}
.toolbar .btn:active:not(:disabled){transform:translateY(1px)!important}
.toolbar .btn:first-child{background:#F7D774!important;color:#2C1F36!important;border-color:#F7D774!important}
.toolbar .btn:first-child:hover{background:#FBE39A!important}
.toolbar #gif{background:#F7D774!important;color:#2C1F36!important;border-color:#F7D774!important}
.toolbar #gif-save{background:#7FD1AE!important;color:#173326!important;border-color:#7FD1AE!important}
.toolbar .datepick{font:700 12px/1 "Manrope",system-ui,sans-serif!important;letter-spacing:.06em!important;text-transform:uppercase!important;
  color:#B9A9C7!important;background:rgba(255,255,255,.04)!important;border:1px solid rgba(255,255,255,.12)!important;
  border-radius:10px!important;box-shadow:none!important;padding:6px 8px 6px 12px!important;gap:8px!important;min-height:42px}
.toolbar .datepick input,.toolbar .datepick select{font:600 14px/1.2 "Manrope",system-ui,sans-serif!important;color:#F3EDF7!important;
  background:#170f1d!important;border:1px solid rgba(255,255,255,.14)!important;border-radius:8px!important;padding:6px 8px!important;
  color-scheme:dark;text-transform:none!important;letter-spacing:0!important}
.hint{color:#9D8DAB!important;font:500 12px/1.5 "Manrope",system-ui,sans-serif!important;letter-spacing:0!important;text-transform:none!important}
@media (max-width:600px){
  .toolbar{display:flex!important;flex-wrap:wrap;padding:10px}
  .toolbar .btn{flex:1 1 calc(50% - 5px);padding:11px 8px!important}
  .toolbar .btn:first-child,.toolbar .datepick{flex:1 1 100%;justify-content:space-between}
}
</style>"""


def srcdoc(name):
    s = open(os.path.join(ROOT, name), encoding='utf-8').read()
    return html.escape(s.replace('</head>', FRAME_CSS + '</head>', 1), quote=True)


parts = [START]
for title, label, meta, name in POSTERS:
    parts.append(f"""
<!-- ================= {title.upper()} ================= -->
<h2 class="section-title" data-label="{label}" data-meta="{meta}">{title}</h2>
<div class="sign-section px-section" style="display:flex;flex-direction:column;align-items:center;width:100%">
  <iframe class="px-frame" style="width:min(880px,100%)" title="{title}" srcdoc="{srcdoc(name)}"></iframe>
</div>""")

parts.append(r"""
<style>
  .px-frame{display:block;width:100%;max-width:880px;height:1150px;border:0;background:transparent}
</style>
<script>
  /* Size each pixel-poster frame to its content, also when the window changes width. */
  (function(){
    const frames = [...document.querySelectorAll('.px-frame')];
    const size = f => { try { f.style.height = f.contentDocument.documentElement.scrollHeight + 'px'; } catch (e) {} };
    frames.forEach(f => f.addEventListener('load', () => {
      size(f); setTimeout(() => size(f), 800);
      try { f.contentWindow.addEventListener('resize', () => size(f)); } catch (e) {}
    }));
    window.addEventListener('resize', () => frames.forEach(size));
  })();
</script>

<style>
  /* =================== Page shell (everything around the posters) =================== */
  :root{--ui-bg:#160f1c;--ui-side:#1d1426;--ui-card:#241830;--ui-line:rgba(255,255,255,.09);--ui-text:#F3EDF7;
    --ui-muted:#A897B7;--ui-gold:#F7D774;--ui-gold-2:#FBE39A;--ui-ink:#2C1F36}
  html,body{overflow-x:clip}
  body{display:block!important;padding:0!important;margin:0;background:var(--ui-bg)!important;color:var(--ui-text);
    background-image:radial-gradient(circle at 80% -10%,rgba(164,137,184,.16),transparent 45%)!important}
  .ps-app{display:grid;grid-template-columns:288px minmax(0,1fr);min-height:100vh}

  /* sidebar (PC) */
  .ps-side{position:sticky;top:0;height:100vh;overflow-y:auto;background:var(--ui-side);border-right:1px solid var(--ui-line);
    padding:22px 16px 28px;display:flex;flex-direction:column;gap:22px}
  .ps-brand{display:flex;align-items:center;gap:12px;padding:4px 6px 0;text-decoration:none;color:inherit}
  .ps-brand img{width:64px;height:auto;background:#fff;border-radius:10px;padding:5px 6px}
  .ps-brand b{display:block;font:800 16px/1.2 "Poppins",sans-serif}
  .ps-brand small{display:block;font:600 12px/1.3 "Poppins",sans-serif;color:var(--ui-muted)}
  .ps-group h3{font:700 11px/1 "Poppins",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--ui-gold);margin:0 8px 8px}
  .ps-group a{display:block;text-decoration:none;color:var(--ui-text);border-radius:10px;padding:9px 10px;margin:2px 0;
    border:1px solid transparent;transition:background .15s,border-color .15s}
  .ps-group a:hover{background:rgba(255,255,255,.05)}
  .ps-group a b{display:block;font:600 14px/1.25 "Poppins",sans-serif}
  .ps-group a small{display:block;font:500 11.5px/1.3 "Poppins",sans-serif;color:var(--ui-muted);margin-top:2px}
  .ps-group a.on{background:rgba(247,215,116,.12);border-color:rgba(247,215,116,.45)}
  .ps-group a.on b{color:var(--ui-gold)}
  .ps-side-foot{margin-top:auto;font:500 11.5px/1.5 "Poppins",sans-serif;color:var(--ui-muted);padding:0 8px}
  .ps-side-foot kbd{font:700 11px/1 "Poppins",sans-serif;background:rgba(255,255,255,.08);border:1px solid var(--ui-line);border-radius:5px;padding:2px 5px}

  /* top bar (phones) */
  .ps-bar{display:none}

  /* main column */
  .ps-main{min-width:0;padding:26px 36px 48px}
  .ps-head{display:flex;align-items:flex-end;gap:16px;max-width:880px;margin:0 auto 18px}
  .ps-head-text{min-width:0;flex:1}
  .ps-crumb{font:600 12px/1 "Poppins",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ui-gold);margin-bottom:8px}
  .ps-head h1{font:800 28px/1.15 "Poppins",sans-serif;color:var(--ui-text);margin:0}
  .ps-tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
  .ps-tags span{font:600 12px/1 "Poppins",sans-serif;color:var(--ui-text);background:rgba(255,255,255,.07);border:1px solid var(--ui-line);
    border-radius:999px;padding:6px 10px}
  .ps-tags span.gif{background:rgba(247,215,116,.14);border-color:rgba(247,215,116,.4);color:var(--ui-gold)}
  .ps-step{display:flex;gap:8px;flex:none}
  .ps-step button,.ps-bar button{font:700 15px/1 "Poppins",sans-serif;color:var(--ui-text);background:rgba(255,255,255,.07);
    border:1px solid var(--ui-line);border-radius:10px;min-width:44px;min-height:44px;cursor:pointer;transition:background .15s}
  .ps-step button:hover,.ps-bar button:hover{background:rgba(255,255,255,.14)}
  .ps-page{display:flex;flex-direction:column;align-items:center;max-width:880px;margin:0 auto}
  .ps-page .section-title{display:none!important}
  .ps-page > .sign-section{width:100%}

  /* controls of the original posters, styled like the pixel ones */
  .ps-page .toolbar{width:100%;justify-content:flex-start!important;gap:10px!important;margin:0 0 18px!important;padding:14px;
    background:var(--ui-card);border:1px solid var(--ui-line);border-radius:14px}
  .ps-page .toolbar .btn{font:600 14px/1.2 "Poppins",sans-serif!important;border-radius:10px!important;padding:11px 16px!important;
    min-height:42px;box-shadow:none!important;transform:none!important;background:rgba(255,255,255,.07)!important;
    color:var(--ui-text)!important;border:1px solid rgba(255,255,255,.16)!important;transition:background .15s,border-color .15s}
  .ps-page .toolbar .btn:hover:not(:disabled){background:rgba(255,255,255,.13)!important;border-color:rgba(255,255,255,.3)!important}
  .ps-page .toolbar .btn:active:not(:disabled){transform:translateY(1px)!important}
  .ps-page .toolbar .btn:first-child{background:var(--ui-gold)!important;color:var(--ui-ink)!important;border-color:var(--ui-gold)!important}
  .ps-page .toolbar .btn:first-child:hover{background:var(--ui-gold-2)!important}
  .ps-page .toolbar .datepick{font:600 12px/1 "Poppins",sans-serif!important;letter-spacing:.06em;text-transform:uppercase;color:var(--ui-muted)!important;
    background:rgba(255,255,255,.04)!important;border:1px solid rgba(255,255,255,.12)!important;border-radius:10px!important;
    padding:6px 8px 6px 12px!important;min-height:42px;gap:8px!important}
  .ps-page .toolbar .datepick input,.ps-page .toolbar .datepick select{font:600 14px/1.2 "Poppins",sans-serif!important;
    color:var(--ui-text)!important;background:#170f1d!important;border:1px solid rgba(255,255,255,.14)!important;border-radius:8px!important;
    padding:6px 8px!important;color-scheme:dark;text-transform:none;letter-spacing:0}
  .ps-page .hint{color:#9D8DAB!important;font:500 12px/1.5 "Poppins",sans-serif!important;margin-top:14px!important}
  .ps-page .stage{border-radius:4px;box-shadow:0 18px 50px rgba(0,0,0,.45)}
  .pg-off{display:none!important}

  @media (max-width:900px){
    .ps-app{display:block}
    .ps-side{display:none}
    .ps-bar{display:flex;position:sticky;top:0;z-index:100;align-items:center;gap:8px;padding:10px 12px;
      background:rgba(29,20,38,.96);border-bottom:1px solid var(--ui-line);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
    .ps-bar img{width:44px;height:auto;background:#fff;border-radius:8px;padding:3px 4px;flex:none}
    .ps-bar select{flex:1;min-width:0;font:600 15px/1.2 "Poppins",sans-serif;color:var(--ui-ink);background:var(--ui-gold);
      border:0;border-radius:10px;padding:11px 10px;min-height:44px}
    .ps-main{padding:18px 16px 36px}
    .ps-step{display:none}
    .ps-head{margin-bottom:14px}
    .ps-head h1{font-size:22px}
  }
  @media (max-width:600px){
    .ps-page .toolbar{display:flex!important;flex-wrap:wrap;padding:10px}
    .ps-page .toolbar .btn{flex:1 1 calc(50% - 5px);padding:11px 8px!important}
    .ps-page .toolbar .btn:first-child,.ps-page .toolbar .datepick{flex:1 1 100%;justify-content:space-between}
  }
  @media print{
    .ps-side,.ps-bar,.ps-head{display:none!important}
    .ps-app{display:block}.ps-main{padding:0}
    body{background:none!important}
  }
</style>
<script>
  /* Page shell: one poster per page. The address keeps the poster (#court-availability …),
     so every poster has its own link. Only moves and labels page parts; posters are untouched. */
  (function(){
    const titles = [...document.querySelectorAll('h2.section-title')];
    const skip = el => ['SCRIPT', 'STYLE'].includes(el.tagName);
    const ORIGINAL = {'Open Play': ['Open Play', 'Facebook post · 4:5'], 'Restroom Sign': ['Restroom Sign', 'A4 landscape · print'],
                      'CCTV Sign': ['CCTV Sign', 'A4 landscape · print'], 'Court Availability': ['Court Availability', 'A4 portrait · print']};
    const pages = [{title: 'Open Play', els: []}];
    for (let n = document.body.firstElementChild; n && n !== titles[0]; n = n.nextElementSibling)
      if (!skip(n)) pages[0].els.push(n);
    titles.forEach(h => {
      const els = [h];
      for (let n = h.nextElementSibling; n && !n.matches('h2.section-title'); n = n.nextElementSibling)
        if (!skip(n)) els.push(n);
      pages.push({title: h.textContent.trim(), els, label: h.dataset.label, meta: h.dataset.meta});
    });
    const slug = t => t.toLowerCase().replace(/\(no animation\)/, 'still').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    pages.forEach(p => {
      p.id = slug(p.title);
      p.group = p.label ? 'Pixel design' : 'Original design';
      if (!p.label) [p.label, p.meta] = ORIGINAL[p.title] || [p.title, ''];
    });
    const GROUPS = ['Original design', 'Pixel design'];

    /* build the shell and move each poster into its own page */
    const logo = (document.querySelector('#flyer .logo img') || {}).src || '';
    const app = document.createElement('div'); app.className = 'ps-app';
    app.innerHTML = `
      <aside class="ps-side" aria-label="Posters">
        <a class="ps-brand" href="#open-play"><img src="${logo}" alt=""><span><b>Pickle sa Balay</b><small>Poster studio</small></span></a>
        ${GROUPS.map(g => `<nav class="ps-group" aria-label="${g}"><h3>${g}</h3>${pages.filter(p => p.group === g).map(p =>
          `<a href="#${p.id}"><b>${p.label}</b><small>${p.meta}</small></a>`).join('')}</nav>`).join('')}
        <p class="ps-side-foot">Tip: use <kbd>←</kbd> <kbd>→</kbd> to flip through posters.</p>
      </aside>
      <main class="ps-main">
        <div class="ps-bar">
          <img src="${logo}" alt="Pickle sa Balay">
          <button type="button" data-step="-1" aria-label="Previous poster">◀</button>
          <select aria-label="Choose a poster">${GROUPS.map(g => `<optgroup label="${g}">${pages.filter(p => p.group === g).map(p =>
            `<option value="${p.id}">${p.label}</option>`).join('')}</optgroup>`).join('')}</select>
          <button type="button" data-step="1" aria-label="Next poster">▶</button>
        </div>
        <header class="ps-head">
          <div class="ps-head-text"><div class="ps-crumb"></div><h1></h1><div class="ps-tags"></div></div>
          <div class="ps-step"><button type="button" data-step="-1" aria-label="Previous poster">◀</button><button type="button" data-step="1" aria-label="Next poster">▶</button></div>
        </header>
        <div class="ps-content"></div>
      </main>`;
    const content = app.querySelector('.ps-content');
    pages.forEach(p => {
      p.box = document.createElement('section'); p.box.className = 'ps-page'; p.box.dataset.id = p.id;
      p.els.forEach(el => p.box.appendChild(el));
      content.appendChild(p.box);
    });
    document.body.prepend(app);

    /* the original posters size themselves to this column instead of the whole window */
    window.PSB_AVAIL = () => Math.max(240, Math.min(880, content.clientWidth) - 2);

    const sel = app.querySelector('.ps-bar select');
    const head = {crumb: app.querySelector('.ps-crumb'), h1: app.querySelector('.ps-head h1'), tags: app.querySelector('.ps-tags')};
    function show(id){
      const cur = pages.find(p => p.id === id) || pages[0];
      pages.forEach(p => p.box.classList.toggle('pg-off', p !== cur));
      app.querySelectorAll('.ps-group a').forEach(a => {
        const on = a.getAttribute('href') === '#' + cur.id;
        a.classList.toggle('on', on);
        if (on) a.scrollIntoView({block: 'nearest'});
      });
      sel.value = cur.id;
      head.crumb.textContent = cur.group;
      head.h1.textContent = cur.label;
      head.tags.innerHTML = (cur.meta || '').split(' · ').filter(Boolean)
        .map(t => `<span${/gif/i.test(t) ? ' class="gif"' : ''}>${t}</span>`).join('');
      document.title = cur.label + ' · Pickle sa Balay Posters';
      window.scrollTo(0, 0);
      requestAnimationFrame(() => {   // a poster that was hidden re-measures itself once on screen
        cur.box.querySelectorAll('iframe').forEach(f => { try { f.contentWindow.dispatchEvent(new Event('resize')); } catch (e) {} });
        window.dispatchEvent(new Event('resize'));
      });
    }
    const step = d => {
      const i = pages.findIndex(p => p.id === location.hash.slice(1));
      location.hash = pages[(Math.max(i, 0) + d + pages.length) % pages.length].id;
    };
    app.addEventListener('click', e => { const b = e.target.closest('button[data-step]'); if (b) step(+b.dataset.step); });
    sel.addEventListener('change', () => { location.hash = sel.value; });
    document.addEventListener('keydown', e => {
      if (e.altKey || e.ctrlKey || e.metaKey || /^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName)) return;
      if (e.key === 'ArrowLeft') step(-1); else if (e.key === 'ArrowRight') step(1);
    });
    window.addEventListener('hashchange', () => show(location.hash.slice(1)));
    show(location.hash.slice(1));
    window.PSB_PAGES = pages.map(p => p.id);
  })();
</script>
""" + END)
block = '\n'.join(parts)

page = open(TARGET, encoding='utf-8').read()
if START in page:
    page = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: block, page, flags=re.S)
else:
    anchor = '<script src="https://cdn.jsdelivr.net/npm/html-to-image@1.11.11/dist/html-to-image.js"></script>'
    assert anchor in page, 'could not find where to insert'
    page = page.replace(anchor, block + '\n\n' + anchor, 1)

# The original posters' fit-to-screen code measures the poster column (PSB_AVAIL) instead of the window.
page = page.replace('Math.min(1, (window.innerWidth - 32) /', 'Math.min(1, (window.PSB_AVAIL ? PSB_AVAIL() : window.innerWidth - 32) /')
open(TARGET, 'w', encoding='utf-8').write(page)
print('updated open-play.html', len(page))
