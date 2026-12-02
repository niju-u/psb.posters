"""Builds the pixel-style posters (promo, open play, court availability and the pixel logo poster).

Design follows the Pickleball Tournaments site (tournament.pikolq.run.place):
dark plum grid hero, Pixelify Sans headlines, square cards with hard shadows,
gold accents, stepped pixel edges, scoreboard stat cards and a gold ticker.
Animations use the site's stepped pixel motion; downloads save a still frame.

Run from the project folder:  python _build/build_pixel.py
"""
import base64, datetime, io, os, random

# Default poster date. The date box above each poster changes it in the browser.
POSTER_DATE = datetime.date(2026, 11, 21)
DATE_LONG = POSTER_DATE.strftime('%A · %B ') + str(POSTER_DATE.day) + POSTER_DATE.strftime(', %Y')
DATE_SHORT = POSTER_DATE.strftime('%a %b ') + str(POSTER_DATE.day)
# Court Availability has its own date
CA_DATE = datetime.date(2026, 12, 1)
CA_LONG = CA_DATE.strftime('%A · %B ') + str(CA_DATE.day) + CA_DATE.strftime(', %Y')
CA_SHORT = CA_DATE.strftime('%a %b ') + str(CA_DATE.day)
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = open(os.path.join(ROOT, '_build', 'fonts.css'), encoding='utf-8').read()


def data_uri(path, mime, max_w=None):
    if max_w:
        im = Image.open(path)
        if im.width > max_w:
            im = im.resize((max_w, round(max_w * im.height / im.width)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
        raw = b.getvalue()
    else:
        raw = open(path, 'rb').read()
    return 'data:%s;base64,%s' % (mime, base64.b64encode(raw).decode())


LOGO = data_uri(os.path.join(ROOT, 'assets', 'logo.png'), 'image/png', max_w=760)
PHOTO = data_uri(os.path.join(ROOT, 'assets', 'location.jpg'), 'image/jpeg')


# ---------- pixel art helpers ----------
def rects(spec, cls=''):
    c = f' class="{cls}"' if cls else ''
    return ''.join(f'<rect{c} x="{x}" y="{y}" width="{w}" height="{h}"/>' for x, y, w, h in spec)


def icon(spec):
    return f'<svg viewBox="0 0 16 16" shape-rendering="crispEdges" fill="currentColor" aria-hidden="true">{rects(spec)}</svg>'


IC_PLAYERS = icon([(3, 2, 3, 3), (2, 6, 5, 7), (10, 3, 3, 3), (9, 7, 5, 6)])
IC_CLOCK = icon([(4, 1, 8, 2), (2, 3, 2, 2), (12, 3, 2, 2), (1, 5, 2, 6), (13, 5, 2, 6),
                 (2, 11, 2, 2), (12, 11, 2, 2), (4, 13, 8, 2), (7, 4, 2, 5), (9, 7, 3, 2)])
IC_COIN = icon([(5, 1, 6, 2), (3, 3, 2, 2), (11, 3, 2, 2), (1, 5, 2, 6), (13, 5, 2, 6), (3, 11, 2, 2), (11, 11, 2, 2), (5, 13, 6, 2), (7, 5, 2, 6)])
IC_COURT = icon([(1, 3, 14, 1), (1, 12, 14, 1), (1, 3, 1, 10), (14, 3, 1, 10),
                 (7, 2, 2, 12), (5, 3, 1, 10), (10, 3, 1, 10), (1, 7, 4, 1), (11, 7, 3, 1)])
IC_PIN = icon([(5, 1, 6, 1), (4, 2, 8, 1), (3, 3, 3, 5), (10, 3, 3, 5), (6, 3, 4, 1), (6, 7, 4, 1),
               (4, 8, 8, 2), (5, 10, 6, 2), (6, 12, 4, 2), (7, 14, 2, 1)])

# Peso sign drawn on the pixel grid (the pixel font has no ₱ glyph)
_UNUSED_PESO = ('<svg class="peso" viewBox="0 0 8 10" shape-rendering="crispEdges" fill="currentColor" aria-hidden="true">'
        + rects([(1, 0, 5, 1), (0, 1, 8, 1), (1, 2, 2, 1), (6, 2, 2, 1), (0, 3, 8, 1), (1, 4, 6, 1),
                 (1, 5, 2, 5)]) + '</svg>')


def court_svg():
    L = 'pc-line'
    return ('<svg class="px-court" viewBox="0 0 96 64" shape-rendering="crispEdges" aria-hidden="true">'
            + rects([(10, 50, 80, 3)], 'pc-drop') + rects([(8, 14, 80, 36)], 'pc-floor')
            + rects([(35, 14, 26, 36)], 'pc-kitchen')
            + rects([(8, 14, 80, 1), (8, 49, 80, 1), (8, 14, 1, 36), (87, 14, 1, 36), (35, 14, 1, 36),
                     (60, 14, 1, 36), (8, 31, 27, 1), (61, 31, 27, 1)], L)
            + rects([(47, 11, 2, 41)], 'pc-net') + rects([(47, 10, 2, 2), (47, 51, 2, 2)], 'pc-post')
            + '<g class="pc-trophy">'
            + rects([(43, 1, 10, 1), (44, 2, 8, 3), (45, 5, 6, 1), (41, 2, 2, 1), (41, 3, 1, 1), (53, 2, 2, 1), (54, 3, 1, 1)], 'pc-gold')
            + rects([(46, 6, 4, 1), (47, 7, 2, 1), (45, 8, 6, 1)], 'pc-gold-d') + rects([(45, 2, 1, 2)], 'pc-shine') + '</g>'
            + '<g class="pc-shadow">' + rects([(17, 34, 3, 1)], 'pc-drop') + '</g>'
            + '<g class="pc-left">' + rects([(12, 26, 4, 5)], 'pc-paddle-a') + rects([(13, 31, 2, 3)], 'pc-handle') + '</g>'
            + '<g class="pc-right">' + rects([(80, 26, 4, 5)], 'pc-paddle-b') + rects([(81, 31, 2, 3)], 'pc-handle') + '</g>'
            + '<g class="pc-spark pc-spark-l">' + rects([(17, 24, 1, 1), (19, 26, 1, 1), (17, 32, 1, 1), (19, 30, 1, 1)], 'pc-shine') + '</g>'
            + '<g class="pc-spark pc-spark-r">' + rects([(78, 28, 1, 1), (76, 30, 1, 1), (78, 36, 1, 1), (76, 34, 1, 1)], 'pc-shine') + '</g>'
            + '<g class="pc-ball">' + rects([(17, 28, 3, 3)], 'pc-gold') + rects([(17, 28, 1, 1)], 'pc-shine') + '</g>'
            + '</svg>')


PLAYER_SVG = '''<svg class="cp" x="{x}" y="1.71" width="8.47" height="12" viewBox="0 -1 12 17"><g class="pxp-body"><rect class="pxp-hair" x="3" y="0" width="4" height="1"/><rect class="pxp-hair" x="2" y="1" width="1" height="2"/><rect class="pxp-skin" x="3" y="1" width="4" height="3"/><rect class="pxp-eye" x="6" y="2" width="1" height="1"/><rect class="pxp-shirt" x="3" y="4" width="4" height="5"/><rect class="pxp-skin" x="2" y="5" width="1" height="3"/><rect class="pxp-shorts" x="3" y="9" width="4" height="2"/><rect class="pxp-skin" x="3" y="11" width="1" height="3"/><rect class="pxp-skin" x="6" y="11" width="1" height="3"/><rect class="pxp-shoe" x="3" y="14" width="2" height="1"/><rect class="pxp-shoe" x="6" y="14" width="2" height="1"/><g class="pxp-arm"><rect class="pxp-skin" x="7" y="5" width="3" height="1"/><rect class="pxp-handle" x="9" y="3" width="1" height="2"/><rect class="pxp-paddle" x="8" y="0" width="3" height="3"/><rect class="pxp-paddle" x="9" y="-1" width="1" height="1"/><rect class="pxp-paddle-edge" x="8" y="-1" width="1" height="1"/><rect class="pxp-paddle-edge" x="10" y="-1" width="1" height="1"/><rect class="pxp-paddle-hi" x="9" y="0" width="1" height="2"/></g></g><rect class="pxp-floor" x="2" y="15" width="7" height="1"/></svg>'''


def court_rally_svg():
    """The site's rally scene: two players hitting the ball over the net (side view)."""
    return ('<svg class="pxs-svg" viewBox="0 0 40 14" shape-rendering="crispEdges" aria-hidden="true">'
            '<rect class="c-line" x="0" y="13" width="40" height="1"/>'
            '<rect class="c-net" x="19" y="7" width="2" height="7"/><rect class="c-post" x="19" y="6" width="2" height="1"/>'
            '<g class="pxp-team1 cp-l">' + PLAYER_SVG.format(x=4) + '</g>'
            '<g class="pxp-team2 cp-r" transform="translate(36 0) scale(-1 1)">' + PLAYER_SVG.format(x=0) + '</g>'
            '<g class="pr-ball"><svg width="2.4" height="2.4" viewBox="0 0 6 6">'
            '<rect class="b-ball" x="1" y="0" width="4" height="1"/><rect class="b-ball" x="0" y="1" width="6" height="4"/>'
            '<rect class="b-shade" x="1" y="5" width="4" height="1"/>'
            '<rect class="b-hole" x="1" y="2" width="1" height="1"/><rect class="b-hole" x="3" y="1" width="1" height="1"/>'
            '<rect class="b-hole" x="4" y="3" width="1" height="1"/><rect class="b-hole" x="2" y="4" width="1" height="1"/></svg></g>'
            '</svg>')

BALL_SVG = ('<svg class="pxs-svg" viewBox="0 0 6 6" shape-rendering="crispEdges">'
            '<rect class="b-ball" x="1" y="0" width="4" height="1"/><rect class="b-ball" x="0" y="1" width="6" height="4"/>'
            '<rect class="b-shade" x="1" y="5" width="4" height="1"/>'
            '<rect class="b-hole" x="1" y="2" width="1" height="1"/><rect class="b-hole" x="3" y="1" width="1" height="1"/>'
            '<rect class="b-hole" x="4" y="3" width="1" height="1"/><rect class="b-hole" x="2" y="4" width="1" height="1"/></svg>')


def fetch_scene():
    """The site's strip: the house, the dog fetching a ball across the yard, then the players rallying."""
    house = ('<span class="pxs-house"><svg class="pxs-svg" viewBox="0 0 24 20" shape-rendering="crispEdges">'
             + rects([(16, 2, 2, 4), (11, 1, 2, 1), (9, 2, 6, 1), (7, 3, 10, 1), (5, 4, 14, 1), (3, 5, 18, 1), (1, 6, 22, 2)], 'h-roof')
             + rects([(3, 8, 18, 12)], 'h-wall') + rects([(3, 8, 18, 1)], 'h-trim')
             + rects([(5, 11, 4, 4), (15, 11, 4, 4)], 'h-win') + rects([(7, 11, 1, 4), (5, 13, 4, 1), (17, 11, 1, 4), (15, 13, 4, 1)], 'h-pane')
             + rects([(10, 13, 4, 7)], 'h-door') + rects([(13, 16, 1, 1)], 'h-knob')
             + rects([(11, 10, 1, 1), (13, 10, 1, 1), (11, 11, 3, 1), (12, 12, 1, 1)], 'h-heart')
             + '</svg></span>')
    dog = ('<span class="pxf-dog"><span class="pxf-face"><svg class="pxs-svg" viewBox="0 0 20 14" shape-rendering="crispEdges">'
           '<g class="pxf-tail">' + rects([(1, 2, 1, 2), (2, 3, 1, 2)], 'd-shade') + '</g>'
           + rects([(2, 5, 12, 7)], 'd-dark') + rects([(3, 6, 10, 5)], 'd-coat') + rects([(4, 10, 8, 1)], 'd-shade')
           + '<g class="pxf-legs a">' + rects([(3, 12, 2, 1), (10, 12, 2, 1)], 'd-coat') + rects([(3, 13, 2, 1), (10, 13, 2, 1)], 'd-dark') + '</g>'
           + '<g class="pxf-legs b">' + rects([(5, 12, 2, 1), (12, 12, 2, 1)], 'd-coat') + rects([(5, 13, 2, 1), (12, 13, 2, 1)], 'd-dark') + '</g>'
           + rects([(10, 0, 9, 8)], 'd-dark') + rects([(11, 1, 7, 6)], 'd-coat')
           + rects([(18, 3, 2, 4)], 'd-dark') + rects([(18, 4, 1, 2)], 'd-coat') + rects([(19, 4, 1, 1)], 'd-dark')
           + rects([(11, 2, 2, 4)], 'd-shade') + rects([(15, 3, 1, 1)], 'd-dark')
           + rects([(17, 7, 1, 2)], 'd-tongue')
           + rects([(11, 6, 4, 2), (12, 8, 2, 1)], 'd-scarf') + rects([(12, 9, 1, 1)], 'd-scarf2') + rects([(13, 8, 1, 1)], 'd-heart')
           + '</svg></span></span>')
    ball = '<span class="pxf-ball"><span class="pxf-shadow"></span><span class="pxf-bob">' + BALL_SVG + '</span></span>'
    return (house + '<span class="pxf-yard">' + dog + ball + '</span>'
            + '<span class="pxs-court">' + court_rally_svg() + '</span>')

def stars(seed, height):
    rnd = random.Random(seed)
    out = []
    for i in range(26):
        x = rnd.randint(8, 788); y = rnd.randint(8, height - 60)
        if 230 < x < 570 and y < 150:  # keep the logo tile area clear
            continue
        s = i % 5 if i % 5 < 3 else 0
        out.append(f'<i class="px-star" style="left:{x}px;top:{y}px;--s:{s};animation-delay:-{rnd.random()*2.4:.2f}s"></i>')
    return ''.join(out)


def stat(icon_svg, icon_cls, label, value, sub, peso=False):
    pre = 'P' if peso else ''
    return (f'<div class="stat"><div class="stat-top"><span class="stat-icon {icon_cls}">{icon_svg}</span>'
            f'<span class="stat-label">{label}</span></div>'
            f'<div class="stat-value"><span class="num" data-to="{value}" data-pre="{pre}" aria-label="{"₱" if peso else ""}{value}"></span></div>'
            f'<div class="stat-sub">{sub}</div></div>')


def ticker(words, time=False):
    import re as _re
    fix = lambda w: _re.sub(r'(₱?[0-9][0-9:]*)', lambda m: '<b class="d">' + m.group(1) + '</b>', w)
    tag = lambda w: '<em data-date="short">' if w in (DATE_SHORT, CA_SHORT) else '<em>'
    HRS = '4PM – 4AM'
    def body(w):
        if time and HRS in w:   # hours the Time box can rewrite
            a, b = w.split(HRS, 1)
            return fix(a) + '<i data-time="short">' + fix(HRS) + '</i>' + fix(b)
        return fix(w)
    half = ''.join(f'<span>{tag(w)}{body(w)}</em></span>' for w in words * 3)
    return f'<div class="ticker" aria-hidden="true"><div class="ticker-track">{half}{half}</div></div>'


# ---------- shared page CSS ----------
CSS = r"""
:root{
  --W:800px; --H:1000px;
  --primary:#A489B8; --primary-strong:#8F72A5; --plum:#6F527F; --deep:#3B2A47; --deep-2:#2C1F36;
  --lav-50:#F3EDF7; --lav-100:#E5D8ED; --bg:#F7F4FA; --text:#33283B; --text-2:#6E6278;
  --accent:#F7D774; --accent-strong:#E7BB4E; --gold:#D9A93A; --ink:#1E1527;
  --px:"Pixelify Sans","Plus Jakarta Sans",sans-serif; --font:"Manrope",system-ui,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,.flyer,.flyer *{font-variant-ligatures:none;font-feature-settings:"liga" 0,"clig" 0}
body{background:var(--bg);color:var(--text);font-family:var(--font);min-height:100vh;
  display:flex;flex-direction:column;align-items:center;padding:24px 16px 40px;
  background-image:linear-gradient(rgba(59,42,71,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(59,42,71,.05) 1px,transparent 1px);
  background-size:16px 16px}
.toolbar{display:flex;gap:14px;margin-bottom:22px;flex-wrap:wrap;justify-content:center}
.btn{font:700 14px/1.3 var(--px);letter-spacing:.04em;text-transform:uppercase;border:0;cursor:pointer;
  padding:12px 20px;box-shadow:4px 4px 0 var(--ink);
  transition:transform .12s steps(2,end),box-shadow .12s steps(2,end)}
.btn-accent{background:var(--accent);color:var(--deep-2)}
.btn-primary{background:var(--plum);color:#fff}
.btn:hover:not(:disabled){transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--ink)}
.btn:active:not(:disabled){transform:translate(4px,4px);box-shadow:0 0 0 var(--ink)}
.btn[disabled]{opacity:.6;cursor:wait}
.btn:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.datepick{display:inline-flex;align-items:center;gap:10px;background:#fff;color:var(--deep-2);border:3px solid var(--ink);
  box-shadow:4px 4px 0 var(--ink);padding:6px 12px;font:700 14px/1.3 var(--px);letter-spacing:.04em;text-transform:uppercase}
.datepick select{font:600 15px/1.2 var(--font);color:var(--deep-2);border:2px solid var(--lav-100);padding:4px 6px;background:var(--lav-50)}
.datepick input{font:600 15px/1.2 var(--font);color:var(--deep-2);border:2px solid var(--lav-100);padding:4px 6px;background:var(--lav-50)}
.datepick input:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.hint{font:400 13px/1.4 var(--px);letter-spacing:.04em;text-transform:uppercase;color:var(--text-2);margin-top:16px;text-align:center}

.scaler{width:var(--W);height:var(--H);transform-origin:top left}
.stage{width:var(--W);overflow:hidden;border:3px solid var(--ink);box-shadow:8px 8px 0 var(--deep);box-sizing:content-box}

/* ---------- poster ---------- */
.flyer{position:relative;width:var(--W);height:var(--H);overflow:hidden;background:var(--bg);color:var(--text)}
.hero{position:absolute;left:0;right:0;top:0;
  background:
    linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px) 0 0/16px 16px,
    linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px) 0 0/16px 16px,
    linear-gradient(180deg,var(--deep-2) 0%,var(--deep) 60%,#4A3459 100%)}
.hero::after{content:"";position:absolute;left:0;right:0;bottom:0;height:32px;
  background:linear-gradient(var(--bg),var(--bg)) 0 100%/100% 16px no-repeat,
    conic-gradient(var(--bg) 25%,transparent 0 50%,var(--bg) 0 75%,transparent 0) 0 0/32px 32px repeat-x}
.px-star{position:absolute;width:4px;height:4px;background:#fff;opacity:.35}
.px-star[style*="--s:1"]{width:6px;height:6px;background:var(--accent);opacity:.8}
.px-star[style*="--s:2"]{background:var(--primary);opacity:.7}

.logo-tile{position:absolute;top:22px;left:50%;transform:translateX(-50%);display:flex;align-items:center;
  background:#fff;border:3px solid var(--ink);box-shadow:6px 6px 0 var(--accent);padding:8px 22px;white-space:nowrap}
.logo-tile small{font:400 13px/1.2 var(--px);letter-spacing:.08em;text-transform:uppercase;color:var(--text-2)}
.logo-tile img{height:96px;width:auto;display:block}

.eyebrow{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;
  font:400 20px/1 var(--px);letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}
.blink{width:12px;height:12px;background:var(--accent)}
h1{position:absolute;left:0;right:0;text-align:center;font:700 92px/1.04 var(--px);color:#fff;letter-spacing:0;
  text-shadow:6px 6px 0 var(--ink)}
h1 .accent{color:var(--accent)}
h1 .w{display:inline-block}

/* scoreboard cards (site stat cards) */
.stats{position:absolute;display:flex;gap:20px}
.stat{position:relative;flex:1;background:var(--deep-2);color:#fff;border:3px solid var(--ink);
  box-shadow:inset 0 0 0 3px #4A3459,8px 8px 0 var(--ink);padding:18px 20px 30px}
.stat::after{content:"";position:absolute;left:8px;right:8px;bottom:9px;height:7px;transform-origin:left;
  background:repeating-linear-gradient(90deg,var(--accent) 0 9px,transparent 9px 13px)}
.stat-top{display:flex;align-items:center;gap:12px}
.stat-icon{display:inline-grid;place-items:center;width:42px;height:42px;box-shadow:3px 3px 0 var(--ink);flex:none}
.stat-icon svg{width:24px;height:24px}
.ic-lav{background:var(--primary);color:var(--deep-2)}
.ic-light{background:var(--lav-50);color:var(--plum)}
.ic-gold{background:var(--accent);color:#8A5F00}
.stat-label{font:400 17px/1 var(--px);letter-spacing:.08em;text-transform:uppercase;color:rgba(255,255,255,.75)}
.stat-value{margin-top:14px;color:var(--accent);height:var(--dh,60px)}
.stat-value svg{height:100%;width:auto;display:block;filter:drop-shadow(0 0 8px rgba(247,215,116,.35))}
.stat{padding-bottom:34px}
.stat-sub{margin-top:8px;font:600 17px/1.3 var(--font);color:rgba(255,255,255,.82)}

/* light-section pieces */
mark.hl{color:inherit;background-color:transparent;padding:0 .12em;
  background-image:linear-gradient(transparent 55%,var(--accent) 55%,var(--accent) 90%,transparent 90%);
  background-repeat:no-repeat;background-size:100% 100%}
.chip{position:absolute;display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:var(--deep-2);
  border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);padding:8px 16px;
  font:600 17px/1 var(--px);letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
.chip svg{width:18px;height:18px}
.card{position:absolute;background:#fff;border:3px solid var(--deep);box-shadow:8px 8px 0 var(--deep)}
.card::before{content:"";position:absolute;left:0;right:0;top:0;height:8px;transform-origin:left;
  background:repeating-linear-gradient(90deg,var(--plum) 0 10px,var(--accent) 10px 20px)}

/* pixel court art (from the site's hero) */
.px-court{display:block;image-rendering:pixelated}
.px-court .pc-floor{fill:#5C4369}.px-court .pc-kitchen{fill:#6F527F}.px-court .pc-line{fill:#F3EDF7}
.px-court .pc-net{fill:rgba(243,237,247,.55)}.px-court .pc-post{fill:var(--deep-2)}.px-court .pc-drop{fill:#1A1222}
.px-court .pc-gold{fill:var(--accent)}.px-court .pc-gold-d{fill:var(--gold)}.px-court .pc-shine{fill:#fff}
.px-court .pc-paddle-a{fill:var(--primary)}.px-court .pc-paddle-b{fill:#F3EDF7}.px-court .pc-handle{fill:var(--deep-2)}
.px-court .pc-spark{opacity:0}

/* gold scoreboard ticker */
.ticker{position:absolute;left:0;right:0;bottom:0;height:52px;background:var(--accent);border-top:3px solid var(--ink);overflow:visible}
.ticker::before{content:"";position:absolute;left:0;right:0;top:-19px;height:16px;
  background:conic-gradient(var(--accent) 25%,transparent 0 50%,var(--accent) 0 75%,transparent 0) 0 0/32px 32px repeat-x}
.ticker-track{display:flex;width:max-content;height:100%;align-items:center}
.ticker span{display:inline-flex;align-items:center;gap:22px;padding-left:22px;
  font:500 19px/1 var(--px);letter-spacing:.1em;text-transform:uppercase;color:var(--deep-2);white-space:nowrap}
.ticker em,.ticker i{font-style:normal}
.ticker .d{font:800 18px/1 var(--font);letter-spacing:.02em}
.ticker span::after{content:"";width:9px;height:9px;background:var(--plum)}

/* ======================= pixel animations ======================= */

.px-star{animation:px-twinkle 2.4s steps(2,jump-none) infinite}
@keyframes px-twinkle{50%{opacity:.95}}
.blink{animation:px-blink 1s steps(1,end) infinite}
@keyframes px-blink{50%{opacity:0}}
.play h1 .w{opacity:0;transform:translateY(.4em);animation:px-word .36s steps(3,end) forwards;animation-delay:calc(var(--w)*110ms + .1s)}
@keyframes px-word{to{opacity:1;transform:none}}
.play .stat::after{animation:led-fill .6s steps(6,end) both .6s}
@keyframes led-fill{from{transform:scaleX(0)}}
.stat.is-counting .stat-value{color:#fff}
.stat.is-counting .stat-icon{animation:stat-blink .24s steps(2,end) infinite}
@keyframes stat-blink{50%{filter:brightness(1.2) saturate(1.3)}}
.play mark.hl{background-size:0% 100%;animation:hl-sweep .7s steps(8,end) forwards 1s}
@keyframes hl-sweep{to{background-size:100% 100%}}
.play .card::before{animation:led-fill .5s steps(6,end) both .8s}
.ticker-track{animation:ticker 40s linear infinite}
@keyframes ticker{to{transform:translateX(-50%)}}
.logo-tile{animation:tile-hop 3.2s steps(1,end) infinite}
@keyframes tile-hop{0%,6%{transform:translate(-50%,-4px)}7%,100%{transform:translate(-50%,0)}}
.chip{animation:chip-hop 1.6s steps(1,end) infinite}
@keyframes chip-hop{0%,20%{margin-top:-4px}25%,100%{margin-top:0}}

/* rally: one rally = 2.4s (same timing as the site) */
.px-court .pc-ball{animation:pc-ball 2.4s infinite}
.px-court .pc-shadow{animation:pc-shadow 2.4s infinite}
@keyframes pc-ball{0%{transform:translate(0,0);animation-timing-function:steps(7,end)}25%{transform:translate(29px,-13px);animation-timing-function:steps(7,end)}50%{transform:translate(59px,4px);animation-timing-function:steps(7,end)}75%{transform:translate(29px,-14px);animation-timing-function:steps(7,end)}100%{transform:translate(0,0)}}
@keyframes pc-shadow{0%{transform:translate(0,0);animation-timing-function:steps(7,end)}25%{transform:translate(29px,-1px);animation-timing-function:steps(7,end)}50%{transform:translate(59px,4px);animation-timing-function:steps(7,end)}75%{transform:translate(29px,-1px);animation-timing-function:steps(7,end)}100%{transform:translate(0,0)}}
.px-court .pc-right{animation:pc-right 2.4s steps(2,end) infinite}
.px-court .pc-left{animation:pc-left 2.4s steps(2,end) infinite}
@keyframes pc-right{0%,30%,70%,100%{transform:translate(0,0)}42%,56%{transform:translate(-1px,4px)}}
@keyframes pc-left{0%,6%,94%,100%{transform:translate(1px,0)}20%,80%{transform:translate(0,-3px)}}
.px-court .pc-spark-l{animation:pc-spark-l 2.4s steps(1,end) infinite}
.px-court .pc-spark-r{animation:pc-spark-r 2.4s steps(1,end) infinite}
@keyframes pc-spark-l{0%,6%{opacity:1}7%,100%{opacity:0}}
@keyframes pc-spark-r{0%,49%{opacity:0}50%,56%{opacity:1}57%,100%{opacity:0}}
.px-court .pc-trophy{animation:pc-bob 1.6s steps(1,end) infinite}
@keyframes pc-bob{50%{transform:translateY(-1px)}}

/* GIF frames: animations paused, current values pinned inline */
.flyer.frz *,.flyer.frz *::before,.flyer.frz *::after{animation:none!important;transition:none!important}

/* Still frame for downloads: every animation off, everything in its final place,
   ball caught mid-rally over the net. */
.flyer.still *,.flyer.still *::before,.flyer.still *::after{animation:none!important;transition:none!important}
.flyer.still h1 .w{opacity:1;transform:none}
.flyer.still mark.hl{background-size:100% 100%}
.flyer.still .px-star{opacity:.6}
.flyer.still .px-court .pc-ball{transform:translate(29px,-13px)}
.flyer.still .px-court .pc-shadow{transform:translate(29px,-1px)}

@media (prefers-reduced-motion:reduce){
  .flyer *,.flyer *::before,.flyer *::after{animation:none!important;transition:none!important}
  .play h1 .w{opacity:1;transform:none}
  .play mark.hl{background-size:100% 100%}
}
"""

JS = r"""
const stage = document.getElementById('stage');
const scaler = document.getElementById('scaler');
const flyer = document.getElementById('flyer');
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function fit(){
  const s = Math.min(1, (window.innerWidth - 38) / W);
  scaler.style.transform = `scale(${s})`;
  stage.style.width = W * s + 'px';
  stage.style.height = H * s + 'px';
}
window.addEventListener('resize', fit); fit();

/* split headline words for the stepped drop-in */
let wi = 0;
flyer.querySelectorAll('h1 [data-split]').forEach(el => {
  el.innerHTML = el.textContent.split(' ').map(w => `<span class="w" style="--w:${wi++}">${w}</span>`).join(' ');
});


/* Pixel digits: 5x7 bitmap, each pixel doubled sideways for a bold look.
   (The pixel font's own 5 reads like an S at poster size.) */
const GLYPHS = {
  '0':['01110','10001','10001','10001','10001','10001','01110'],
  '1':['00100','01100','00100','00100','00100','00100','01110'],
  '2':['01110','10001','00001','00010','00100','01000','11111'],
  '3':['11111','00010','00100','00010','00001','10001','01110'],
  '4':['00010','00110','01010','10010','11111','00010','00010'],
  '5':['11111','10000','11110','00001','00001','10001','01110'],
  '6':['00110','01000','10000','11110','10001','10001','01110'],
  '7':['11111','00001','00010','00100','01000','01000','01000'],
  '8':['01110','10001','10001','01110','10001','10001','01110'],
  '9':['01110','10001','10001','01111','00001','00010','01100'],
  'P':['0111110','1111111','0110011','1111111','0111110','0110000','0110000'],
  'U':['10001','10001','10001','10001','10001','10001','01110'],
  'N':['10001','11001','10101','10011','10001','10001','10001'],
  'L':['10000','10000','10000','10000','10000','10000','11111'],
  'I':['11111','00100','00100','00100','00100','00100','11111']
};
function pixelText(str){
  let x = 0, r = '';
  for (const ch of str){
    const g = GLYPHS[ch]; if (!g) continue;
    const wide = g[0].length > 5; // the peso is drawn at full width, no doubling
    g.forEach((row, y) => { for (let i = 0; i < row.length; i++) if (row[i] === '1') r += `<rect x="${x+i}" y="${y}" width="${wide ? 1 : 2}" height="1"/>`; });
    x += wide ? 9 : 7;
  }
  return `<svg viewBox="0 0 ${x-1} 7" shape-rendering="crispEdges" fill="currentColor" aria-hidden="true">${r}</svg>`;
}
function setNum(el, n){ el.innerHTML = pixelText((el.dataset.pre || '') + n); }
flyer.querySelectorAll('.num[data-to]').forEach(el => setNum(el, el.dataset.to));

/* stepped count-up on the scoreboard numbers */
const counters = [...flyer.querySelectorAll('.num[data-to]')];
let countTimers = [], countRun = 0;
function countUp(){
  const run = ++countRun;
  counters.forEach((el, i) => {
    const to = +el.dataset.to, steps = 8; let n = 0;
    const card = el.closest('.stat, .cnum');
    if (isNaN(to)) { setNum(el, el.dataset.to); return; }  // words like UNLI don't count up
    setNum(el, 0);
    countTimers.push(setTimeout(() => {
      if (run !== countRun) return;   // a newer run or a download took over
      card.classList.add('is-counting');
      const t = setInterval(() => {
        if (run !== countRun) return clearInterval(t);
        n++; setNum(el, Math.round(to * n / steps));
        if (n >= steps){ clearInterval(t); card.classList.remove('is-counting'); }
      }, 85);
      countTimers.push(t);
    }, 600 + i * 180));
  });
}
function finishCounters(){
  countRun++;
  countTimers.forEach(t => { clearTimeout(t); clearInterval(t); }); countTimers = [];
  counters.forEach(el => { setNum(el, el.dataset.to); el.closest('.stat, .cnum').classList.remove('is-counting'); });
}

function play(){
  flyer.classList.remove('play');
  void flyer.offsetWidth;
  if (reduce) return;
  flyer.classList.add('play');
  countUp();
}
/* play the intro once the poster is on screen */
if (ANIMATED) document.fonts.ready.then(() => {
  if (!('IntersectionObserver' in window)) return play();
  const io = new IntersectionObserver(es => {
    if (flyer.classList.contains('still') || flyer.classList.contains('frz')) return; // mid-download: leave it
    if (es.some(e => e.isIntersecting)) { io.disconnect(); play(); }
  }, {threshold: 0.25});
  io.observe(flyer);
});
const replay = document.getElementById('replay');
if (replay) replay.addEventListener('click', () => { finishCounters(); play(); });

async function render(scale = 3){
  await document.fonts.ready;
  const prev = scaler.style.transform;
  scaler.style.transform = 'none';
  finishCounters();
  flyer.classList.add('still');
  try{
    const opts = {pixelRatio:scale, width:W, height:H, cacheBust:false};
    await htmlToImage.toCanvas(flyer, opts); // first pass warms up fonts and images
    return await htmlToImage.toCanvas(flyer, opts);
  } finally {
    flyer.classList.remove('still');
    scaler.style.transform = prev;
  }
}

/* ---------- GIF: replay the animation, freeze it at each frame time, snapshot, encode ---------- */
const GIF_FPS = 10, GIF_SECONDS = 4.8, GIF_WIDTH = 540;
let frozen = [];
function simulateCounters(t){
  counters.forEach((el, i) => {
    const start = 600 + i * 180, to = +el.dataset.to;
    if (isNaN(to)) { setNum(el, el.dataset.to); return; }
    const n = t < start ? 0 : Math.min(8, Math.floor((t - start) / 85));
    setNum(el, Math.round(to * n / 8));
    el.closest('.stat, .cnum').classList.toggle('is-counting', t >= start && n < 8);
  });
}
function freezeAt(t){
  frozen.forEach(([el, p]) => el.style.removeProperty(p)); frozen = [];
  flyer.classList.remove('frz');
  simulateCounters(t);
  const anims = flyer.getAnimations({subtree: true});
  anims.forEach(a => { a.pause(); a.currentTime = t; });
  const sets = [];
  anims.forEach(a => {
    const ef = a.effect;
    if (!ef || ef.pseudoElement || !ef.target) return;
    const cs = getComputedStyle(ef.target), props = new Set();
    ef.getKeyframes().forEach(k => Object.keys(k).forEach(p => {
      if (!['offset', 'easing', 'composite', 'computedOffset'].includes(p)) props.add(p.replace(/[A-Z]/g, m => '-' + m.toLowerCase()));
    }));
    props.forEach(p => sets.push([ef.target, p, cs.getPropertyValue(p)]));
  });
  sets.forEach(([el, p, v]) => { el.style.setProperty(p, v, 'important'); frozen.push([el, p]); });
  flyer.classList.add('frz');
}
function unfreeze(){
  frozen.forEach(([el, p]) => el.style.removeProperty(p)); frozen = [];
  flyer.classList.remove('frz');
  finishCounters(); play();
}
async function makeGif(btn){
  const { GIFEncoder, quantize, applyPalette } = await import('https://cdn.jsdelivr.net/npm/gifenc@1.0.3/+esm');
  await document.fonts.ready;
  const scale = GIF_WIDTH / W, prev = scaler.style.transform;
  const old = document.getElementById('gif-save');
  if (old) { URL.revokeObjectURL(old.href); old.remove(); }
  finishCounters(); play();            // start the animation from the top
  scaler.style.transform = 'none';
  try{
    const fontEmbedCSS = await htmlToImage.getFontEmbedCSS(flyer);
    const opts = {pixelRatio: scale, width: W, height: H, cacheBust: false, fontEmbedCSS};
    const gif = GIFEncoder(), total = Math.round(GIF_FPS * GIF_SECONDS);
    for (let f = 0; f < total; f++){
      btn.textContent = `Making GIF ${f + 1}/${total}…`;
      freezeAt(f * 1000 / GIF_FPS);
      const c = await htmlToImage.toCanvas(flyer, opts);
      const { data, width, height } = c.getContext('2d').getImageData(0, 0, c.width, c.height);
      const palette = quantize(data, 256);
      gif.writeFrame(applyPalette(data, palette), width, height, {palette, delay: 1000 / GIF_FPS});
    }
    gif.finish();
    const a = document.createElement('a');
    a.download = FILE + '.gif';
    a.href = URL.createObjectURL(new Blob([gif.bytes()], {type: 'image/gif'}));
    a.click();
    /* Browsers may block a download that starts this long after the click, so the finished
       GIF also stays on the toolbar as a link. Its memory is freed when the next one is made. */
    a.id = 'gif-save'; a.className = 'btn btn-accent'; a.textContent = 'GIF ready: Save GIF';
    a.style.textDecoration = 'none';
    btn.after(a);
  } finally {
    scaler.style.transform = prev;
    unfreeze();
  }
}
const gifBtn = document.getElementById('gif');
if (gifBtn) gifBtn.addEventListener('click', async () => {
  const label = gifBtn.textContent;
  gifBtn.disabled = true; gifBtn.textContent = 'Preparing…';
  try { await makeGif(gifBtn); }
  catch (e) { console.error(e); alert('The GIF could not be made. Check your internet connection, reload the page and try again. ' + (e && e.message || e)); }
  finally { gifBtn.disabled = false; gifBtn.textContent = label; window.dispatchEvent(new Event('resize')); }
});

async function withBusy(btn, fn){
  const label = btn.textContent;
  btn.disabled = true; btn.textContent = 'Preparing…';
  try{ await fn(); }
  catch(e){ console.error(e); alert('Could not create the file, opening print dialog instead (choose "Save as PDF").'); window.print(); }
  finally{ btn.disabled = false; btn.textContent = label; }
}

document.getElementById('dl').addEventListener('click', e => withBusy(e.currentTarget, async () => {
  const canvas = await render();
  const { jsPDF } = window.jspdf;
  const pdf = PDF_A4 ? new jsPDF({orientation:'portrait', unit:'mm', format:'a4'})
                     : new jsPDF({orientation:'portrait', unit:'in', format:[PDF_IN[0],PDF_IN[1]]});
  pdf.addImage(canvas.toDataURL('image/jpeg', 0.95), 'JPEG', 0, 0, PDF_A4 ? 210 : PDF_IN[0], PDF_A4 ? 297 : PDF_IN[1]);
  pdf.save(FILE + '.pdf');
}));

document.getElementById('png').addEventListener('click', e => withBusy(e.currentTarget, async () => {
  const canvas = await render(PNG_SCALE); // 1.35 → 1080 x 1350, Facebook portrait size
  const a = document.createElement('a');
  a.download = FILE + '.png';
  a.href = canvas.toDataURL('image/png');
  a.click();
}));
"""


TIME_JS = r"""
/* Time box: rewrites the open-play hours everywhere on the poster. Shared by all posters on this site. */
(function(){

  const KEY = 'pikolq-poster-time', DEF = {from: 960, to: 240};          // 4:00 PM – 4:00 AM
  const lab = (m, short) => {
    if (m === 0) return short ? '12MN' : '12:00 MN';
    if (m === 720) return short ? '12NN' : '12:00 NN';
    const h = Math.floor(m / 60), mm = m % 60, ap = h < 12 ? 'AM' : 'PM', h12 = h % 12 || 12;
    return short ? `${h12}${mm ? ':' + String(mm).padStart(2, '0') : ''}${ap}` : `${h12}:${String(mm).padStart(2, '0')} ${ap}`;
  };
  const OPTS = []; for (let m = 5 * 60; m < 29 * 60; m += 30) OPTS.push(m % 1440);   // 5:00 AM … 4:30 AM
  const fill = sel => { sel.innerHTML = OPTS.map(m => `<option value="${m}">${lab(m)}</option>`).join(''); };
  const read = () => { try { const v = JSON.parse(localStorage.getItem(KEY)); if (v && v.from >= 0 && v.to >= 0) return v; } catch (e) {} return DEF; };

  const from = document.getElementById('t-from'), to = document.getElementById('t-to');
  [from, to].forEach(fill);
  function apply(v, save){
    from.value = v.from; to.value = v.to;
    flyer.querySelectorAll('[data-time="long"]').forEach(el => el.textContent = `${lab(+v.from)} – ${lab(+v.to)}`);
    flyer.querySelectorAll('[data-time="short"]').forEach(el => el.innerHTML =
      `${lab(+v.from, 1)} – ${lab(+v.to, 1)}`.replace(/(\d[\d:]*)/g, '<b class="d">$1</b>'));
    if (save) try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {}
  }
  apply(read(), false);
  [from, to].forEach(s => s.addEventListener('change', () => apply({from: +from.value, to: +to.value}, true)));
  window.addEventListener('storage', e => { if (e.key === KEY) apply(read(), false); });
})();
"""


DATE_JS = r"""
/* Date box: rewrites every date on the poster. The pick is remembered (shared by all posters on this site). */
(function(){
  const input = document.getElementById('poster-date'), KEY = 'pikolq-poster-date';
  const DAYS = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  function apply(iso){
    const [y, m, d] = iso.split('-').map(Number); if (!y || !m || !d) return;
    const day = DAYS[new Date(y, m - 1, d).getDay()], mon = MONTHS[m - 1];
    flyer.querySelectorAll('[data-date="long"]').forEach(el => el.textContent = `${day} · ${mon} ${d}, ${y}`);
    flyer.querySelectorAll('[data-date="short"]').forEach(el => el.innerHTML = `${day.slice(0,3)} ${mon.slice(0,3)} <b class="d">${d}</b>`);
  }
  function pick(iso, save){
    input.value = iso; apply(iso);
    if (save) try{ localStorage.setItem(KEY, iso); }catch(e){}
  }
  let saved = null; try{ saved = localStorage.getItem(KEY); }catch(e){}
  if (saved) pick(saved, false);
  input.addEventListener('change', () => { if (input.value) pick(input.value, true); });
  document.getElementById('date-today').addEventListener('click', () => {
    const t = new Date(), iso = `${t.getFullYear()}-${String(t.getMonth()+1).padStart(2,'0')}-${String(t.getDate()).padStart(2,'0')}`;
    pick(iso, true);
  });
  /* another poster on this page changed the date */
  window.addEventListener('storage', e => { if (e.key === KEY && e.newValue) pick(e.newValue, false); });
})();
"""

STATIC_CSS = """
/* No-animation version: everything holds still in its final place. */
.flyer.static *,.flyer.static *::before,.flyer.static *::after{animation:none!important;transition:none!important}
.flyer.static .px-star{opacity:.6}
.flyer.static .px-court .pc-ball{transform:translate(29px,-13px)}
.flyer.static .px-court .pc-shadow{transform:translate(29px,-1px)}
"""


FB = dict(w=800, h=1000, a4=False, png_scale=1.35,
          png_label='Download for Facebook (1080×1350)', pdf_label='Download PDF',
          size_hint='4:5 for Facebook · PDF 8 × 10 in')
# Facebook story: 9:16, the PNG comes out at 1080 x 1920
STORY = dict(w=810, h=1440, a4=False, png_scale=4/3, pdf_in=(9, 16),
             png_label='Download for Facebook Story (1080×1920)', pdf_label='Download PDF',
             size_hint='9:16 for Facebook Story · PDF 9 × 16 in')
A4 = dict(w=842, h=1190, a4=True, png_scale=2,
          png_label='Download PNG', pdf_label='Download PDF (A4)',
          size_hint='A4 portrait, ready to print and post')


def page(title, file, poster_css, body, animated=True, fmt=FB, more_buttons='', more_js=''):
    if 'data-date=' in body:
        more_buttons += ('\n  <label class="datepick">Poster date <input type="date" id="poster-date" value="'
                         + (CA_DATE if CA_LONG in body else POSTER_DATE).isoformat() + '"></label>'
                         '\n  <button class="btn btn-primary" id="date-today">Today</button>')
        more_js += DATE_JS
    if 'data-time=' in body:
        more_buttons += ('\n  <label class="datepick">Time <select id="t-from" aria-label="Start time"></select>'
                         ' – <select id="t-to" aria-label="End time"></select></label>')
        more_js += TIME_JS
    extra = more_buttons + (('\n  <button class="btn btn-accent" id="gif">Download GIF</button>'
             '\n  <button class="btn btn-primary" id="replay">▶ Replay</button>') if animated else '')
    hint = ('Animated pixel version · PNG/PDF save a still frame, GIF saves the animation' if animated
            else 'Pixel version · no animation') + ' · ' + fmt['size_hint']
    flyer_cls = 'flyer' if animated else 'flyer static'
    static_css = '' if animated else STATIC_CSS
    w, h = fmt['w'], fmt['h']
    if fmt['a4']:
        print_css = ('@media print{@page{size:A4;margin:0}html,body{width:210mm;height:297mm;overflow:hidden;background:none;padding:0;display:block}'
                     '.toolbar,.hint{display:none}.stage{width:210mm!important;height:297mm!important;border:0;box-shadow:none}'
                     '.scaler{transform:scale(.94)!important}.flyer{-webkit-print-color-adjust:exact;print-color-adjust:exact}}')
    else:
        pw, ph = fmt.get('pdf_in', (8, 10))
        print_css = (f'@media print{{@page{{size:{pw}in {ph}in;margin:0}}html,body{{width:{pw}in;height:{ph}in;overflow:hidden;background:none;padding:0;display:block}}'
                     f'.toolbar,.hint{{display:none}}.stage{{width:{pw}in!important;height:{ph}in!important;border:0;box-shadow:none}}'
                     '.scaler{transform:scale(.96)!important}.flyer{-webkit-print-color-adjust:exact;print-color-adjust:exact}}')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style id="fonts">
{FONTS}
</style>
<style>
{CSS}
:root{{--W:{w}px;--H:{h}px}}
{poster_css}
{static_css}
{print_css}
</style>
</head>
<body>

<div class="toolbar">
  <button class="btn btn-accent" id="png">{fmt['png_label']}</button>
  <button class="btn btn-primary" id="dl">{fmt['pdf_label']}</button>{extra}
</div>

<div class="stage" id="stage">
<div class="scaler" id="scaler">
<div class="{flyer_cls}" id="flyer">
{body}
</div>
</div>
</div>

<p class="hint">{hint}</p>

<script src="https://cdn.jsdelivr.net/npm/html-to-image@1.11.11/dist/html-to-image.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script>
const FILE = '{file}';
const ANIMATED = {'true' if animated else 'false'};
const W = {w}, H = {h}, PDF_A4 = {'true' if fmt['a4'] else 'false'}, PNG_SCALE = {fmt['png_scale']}, PDF_IN = [{fmt.get('pdf_in', (8, 10))[0]}, {fmt.get('pdf_in', (8, 10))[1]}];
{JS}
{more_js}
</script>
</body>
</html>
"""


def logo_tile():
    return f'<div class="logo-tile"><img src="{LOGO}" alt="Pickle sa Balay"></div>'


# ---------- Poster 1: No Paint Court Promo ----------
PROMO_CSS = """
.hero{height:478px}
.eyebrow{top:162px}
h1{top:194px;font-size:88px}
.stats{left:40px;right:40px;top:404px}

.tagline{position:absolute;left:0;right:0;top:628px;text-align:center;font:700 38px/1 var(--px);color:var(--deep)}
.photo{position:absolute;left:56px;right:56px;top:690px;height:226px;border:3px solid var(--ink);box-shadow:8px 8px 0 var(--plum);
  background:#2b1736 url(PHOTO) center 40%/cover no-repeat}
.photo .chip{top:-22px;left:50%;transform:translateX(-50%)}
.photo .chip{animation-name:chip-hop-c}
@keyframes chip-hop-c{0%,20%{transform:translate(-50%,-4px)}25%,100%{transform:translate(-50%,0)}}
""".replace('PHOTO', PHOTO)

PROMO_BODY = f"""
  <div class="hero">{stars(7, 478)}</div>
  {logo_tile()}
  <div class="eyebrow"><span class="blink"></span>Pickle sa Balay court promo<span class="blink"></span></div>
  <h1><span data-split>No Paint</span><br><span class="accent" data-split>Court Promo!</span></h1>
  <div class="stats">
    {stat(IC_PLAYERS, 'ic-lav', 'Open Play', 75, 'per person · good for 4 hours', peso=True)}
    {stat(IC_CLOCK, 'ic-gold', 'Court Rental', 200, 'per hour', peso=True)}
  </div>
  <p class="tagline">Grab your paddle. <mark class="hl">Let's play!</mark></p>
  <div class="photo"><span class="chip">{IC_PIN}See you at the court</span></div>
  {ticker(['No paint court promo', 'Open play ₱75', 'Court rental ₱200/hr', 'Grab your paddle', "Let's play"])}
"""

# ---------- Poster 2: Open Play ----------
OPEN_CSS = """
.hero{height:524px}
.eyebrow{top:162px}
h1{top:194px;font-size:92px}
.time{position:absolute;left:0;right:0;top:404px;display:flex;justify-content:center}
.time div{position:relative;display:flex;align-items:center;gap:16px;background:var(--accent);color:var(--deep-2);
  border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);padding:12px 28px;font:700 44px/1 var(--px)}
.time svg{width:34px;height:34px}
.time div::after{content:"";position:absolute;inset:-12px;pointer-events:none;
  background:
    repeating-linear-gradient(90deg,var(--accent) 0 8px,transparent 8px 14px) 0 0/28px 3px repeat-x,
    repeating-linear-gradient(90deg,var(--accent) 0 8px,transparent 8px 14px) 0 100%/28px 3px repeat-x,
    repeating-linear-gradient(180deg,var(--accent) 0 8px,transparent 8px 14px) 0 0/3px 28px repeat-y,
    repeating-linear-gradient(180deg,var(--accent) 0 8px,transparent 8px 14px) 100% 0/3px 28px repeat-y}
.time div::after{animation:march .7s linear infinite}
@keyframes march{to{background-position:28px 0,-28px 100%,0 -28px,100% 28px}}
.stats{left:34px;right:34px;top:540px;gap:16px}
.stat{padding:16px 16px 32px}
.stat-label{font-size:16px}
.stat-value{--dh:52px;margin-top:12px}
.stat-sub{font-size:15px}
.card.info{left:40px;right:40px;top:752px;height:164px;display:flex;align-items:center;gap:22px;padding:22px 24px 14px}
.card.info .px-court{width:204px;height:auto;flex:none}
.card.info h2{font:700 30px/1.1 var(--px);color:var(--deep)}
.card.info p{margin-top:10px;font:600 17px/1.45 var(--font);color:var(--text)}
.card.info p b{font-weight:800;color:var(--deep)}
"""

OPEN_BODY = f"""
  <div class="hero">{stars(11, 524)}</div>
  {logo_tile()}
  <div class="eyebrow"><span class="blink"></span><span data-date="long">{DATE_LONG}</span><span class="blink"></span></div>
  <h1><span data-split>Open Play</span><br><span class="accent" data-split>Today!</span></h1>
  <div class="time"><div>{IC_CLOCK}<span data-time="long">4:00 PM – 4:00 AM</span></div></div>
  <div class="stats">
    {stat(IC_COIN, 'ic-gold', 'Fee', 75, 'per person · 4 hrs', peso=True)}
    {stat(IC_CLOCK, 'ic-lav', 'Play time', 4, 'hours of play')}
    {stat(IC_COURT, 'ic-light', 'Court', 2, 'play on Court 2')}
  </div>
  <div class="card info">
    {court_svg()}
    <div>
      <h2>First come, <mark class="hl">f‌irst served!</mark></h2>
      <p><b>Pickle sa Balay</b> is hosting an Open Play — just <b>₱75 per person</b>! Good for <b>4 hours</b> of play · Open <b data-time="long">4:00 PM – 4:00 AM</b>.</p>
    </div>
  </div>
  {ticker(['Open play today', DATE_SHORT, '4PM – 4AM', '₱75 per person', 'Court 2', 'See you there'], time=True)}
"""

# ---------- Poster 3: Court Availability (Facebook 4:5, 800 x 1000) ----------
IC_ROLLER = icon([(1, 2, 11, 4), (12, 3, 2, 1), (13, 4, 1, 4), (8, 8, 6, 1), (8, 9, 2, 6)])
IC_CAL = icon([(2, 3, 12, 3), (4, 1, 2, 3), (10, 1, 2, 3), (2, 6, 1, 8), (13, 6, 1, 8), (2, 13, 12, 1),
               (4, 8, 2, 2), (7, 8, 2, 2), (10, 8, 2, 2), (4, 11, 2, 1), (7, 11, 2, 1)])

FETCH_CSS = """
/* house + dog fetch (same art and timing as the site) */
.pxs-house{display:block;width:106px;height:88px;flex:none}
.pxs-court{display:block;width:251px;height:88px;flex:none}
.h-roof{fill:#A88FC2}.h-wall{fill:#fff}.h-trim{fill:#C9B5DC}.h-win{fill:var(--plum)}.h-pane{fill:#C9B5DC}
.h-door{fill:#5E4766}.h-knob{fill:var(--accent)}.h-heart{fill:#E9A6B6}
.d-coat{fill:#FEE5AE}.d-shade{fill:#F6C77F}.d-dark{fill:#5E4766}.d-tongue{fill:#F9A39A}
.d-scarf{fill:#C9B5DC}.d-scarf2{fill:#A88FC2}.d-heart{fill:#fff}
.pxf-yard{--dog-w:50px;--dog-h:35px;--ball:15px;--dur:20s;
  --x-dog-a:calc(var(--ball) + 26px);--x-dog-b:calc(100cqw - var(--ball) - var(--dog-w) - 20px);
  --x-ball-ra:calc(var(--x-dog-a) + var(--dog-w) + 20px);--x-ball-rb:calc(var(--x-dog-b) + var(--dog-w) + 20px);
  --x-ball-lb:calc(var(--x-dog-b) - (var(--x-dog-b) - var(--x-dog-a)) / 32 - 20px - var(--ball));
  --x-ball-head:calc(var(--x-dog-b) + var(--dog-w) * .72 - var(--ball) / 2);--y-ball-head:calc(4px - var(--dog-h));
  --x-ball-head-home:calc(var(--x-dog-a) + var(--dog-w) * .28 - var(--ball) / 2);--x-ball-la:calc(var(--x-dog-a) - 20px - var(--ball));
  position:relative;display:block;flex:1 1 auto;height:88px;container-type:inline-size}
.pxf-dog{position:absolute;left:0;bottom:0;width:var(--dog-w);height:var(--dog-h);animation:pxf-dog-x var(--dur) linear infinite}
.pxf-face{display:block;width:100%;height:100%;animation:pxf-face var(--dur) steps(1,end) infinite}
.pxf-legs{animation:pxf-step .3s steps(1,end) infinite}.pxf-legs.b{animation-delay:-.15s}
.pxf-tail{transform-box:view-box;transform-origin:2.5px 5px;animation:pxf-wag .3s steps(2,jump-none) infinite}
.pxf-ball{position:absolute;left:0;bottom:0;width:var(--ball);height:100%;animation:pxf-ball-x var(--dur) linear infinite}
.pxf-bob{position:absolute;left:0;bottom:4px;width:var(--ball);height:var(--ball);animation:pxf-bounce .5s steps(4,end) infinite alternate}
.pxf-shadow{position:absolute;left:2px;bottom:0;width:calc(var(--ball) - 4px);height:2px;background:rgba(59,42,71,.25);animation:pxf-shadow var(--dur) steps(1,end) infinite}
@keyframes pxf-shadow{0%{opacity:1}32.5%{opacity:0}50.5%{opacity:1}82.5%,100%{opacity:0}}
@keyframes pxf-dog-x{0%{transform:translateX(var(--x-dog-a))}32%,50%{transform:translateX(var(--x-dog-b))}82%,100%{transform:translateX(var(--x-dog-a))}}
@keyframes pxf-face{0%{transform:scaleX(1)}50%,100%{transform:scaleX(-1)}}
@keyframes pxf-ball-x{0%{transform:translate(var(--x-ball-ra),0)}32%{transform:translate(var(--x-ball-rb),0)}33%,49.5%{transform:translate(var(--x-ball-head),var(--y-ball-head))}51%{transform:translate(var(--x-ball-lb),0)}82%{transform:translate(var(--x-ball-la),0)}83%,99.9%{transform:translate(var(--x-ball-head-home),var(--y-ball-head))}100%{transform:translate(var(--x-ball-ra),0)}}
@keyframes pxf-bounce{0%{transform:translateY(0)}100%{transform:translateY(-16px)}}
@keyframes pxf-step{0%{opacity:1}50%{opacity:0}}
@keyframes pxf-wag{0%,100%{transform:rotate(-20deg)}50%{transform:rotate(20deg)}}
.flyer.still .pxf-dog,.flyer.static .pxf-dog{transform:translateX(var(--x-dog-a))}
.flyer.still .pxf-ball,.flyer.static .pxf-ball{transform:translateX(var(--x-ball-ra))}
.flyer.still .pxf-legs.b,.flyer.static .pxf-legs.b{display:none}
/* rally scene (same art and timing as the site) */
.pxs-svg{display:block;width:100%;height:100%;overflow:visible;image-rendering:pixelated}
.pxs-svg svg.cp{overflow:visible}
.c-line{fill:#F3EDF7}.c-net{fill:rgba(243,237,247,.6)}.c-post{fill:#F3EDF7}
.b-ball{fill:var(--accent)}.b-shade{fill:var(--gold)}.b-hole{fill:#FFF7E8}
.pxp-hair{fill:#A0714F}.pxp-shorts,.pxp-shoe,.pxp-eye,.pxp-handle{fill:var(--deep)}.pxp-skin{fill:#E8B98A}
.pxp-team1 .pxp-shirt{fill:var(--accent)}.pxp-team2 .pxp-shirt{fill:var(--primary)}
.pxp-paddle{fill:#C9B5DC}.pxp-paddle-edge{fill:#A88FC2}.pxp-paddle-hi{fill:#F3EDF7}.pxp-floor{fill:rgba(59,42,71,.18)}
.pxp-body{animation:pxp-bounce 1.1s steps(2,jump-none) infinite}
.pxp-arm{transform-box:view-box;transform-origin:7px 5px;animation:pxp-swing 2.2s steps(3,jump-none) -1.1s infinite}
.cp-r .pxp-arm{animation-delay:0s}.cp-r .pxp-body{animation-delay:-.55s}
@keyframes pxp-bounce{0%,100%{transform:translateY(0)}50%{transform:translateY(-1px)}}
@keyframes pxp-swing{0%,100%{transform:rotate(0)}50%{transform:rotate(60deg)}}
.pr-ball{transform-box:view-box;animation:pr-rally 2.2s linear infinite}
@keyframes pr-rally{0%,100%{transform:translate(10.5px,2px);animation-timing-function:cubic-bezier(.39,.575,.565,1)}18%{transform:translate(20px,.5px);animation-timing-function:cubic-bezier(.47,0,.745,.715)}34%{transform:translate(24.5px,10.6px);animation-timing-function:cubic-bezier(.39,.575,.565,1)}50%{transform:translate(27.5px,2px);animation-timing-function:cubic-bezier(.39,.575,.565,1)}68%{transform:translate(17.5px,.5px);animation-timing-function:cubic-bezier(.47,0,.745,.715)}84%{transform:translate(13.5px,10.6px);animation-timing-function:cubic-bezier(.39,.575,.565,1)}}
.flyer.still .pr-ball,.flyer.static .pr-ball{transform:translate(19.5px,.5px)}
"""

CA_CSS = """
.hero{height:400px}
.eyebrow{top:150px}
h1{top:178px;font-size:80px}
.crow{position:absolute;left:40px;right:40px;height:136px;display:flex;background:#fff;
  border:3px solid var(--deep);box-shadow:8px 8px 0 var(--deep)}
.crow::before{content:"";position:absolute;left:0;right:0;top:0;height:8px;transform-origin:left;
  background:repeating-linear-gradient(90deg,var(--plum) 0 10px,var(--accent) 10px 20px)}
.play .crow::before{animation:led-fill .5s steps(6,end) both .8s}
.r1{top:368px}.r2{top:520px}.r3{top:672px}
.cnum{flex:none;width:148px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;
  background:var(--deep-2);color:var(--accent);box-shadow:inset 0 0 0 3px #4A3459;padding-top:8px}
.cnum span{font:400 18px/1 var(--px);letter-spacing:.1em;text-transform:uppercase;color:rgba(255,255,255,.75)}
.cnum .num{display:block;height:58px}
.cnum .num svg{height:100%;width:auto;display:block;filter:drop-shadow(0 0 8px rgba(247,215,116,.35))}
.cnum.is-counting{color:#fff}
.cbody{flex:1;display:flex;flex-direction:column;justify-content:center;padding:16px 108px 8px 24px;gap:10px}
.cbody .big{font:700 36px/1.05 var(--px);color:var(--deep)}
.cbody .time{font:700 38px/1 var(--px);color:var(--deep);white-space:nowrap}
.cbody .row{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.cbody .pill{display:inline-block;background:var(--accent);color:var(--deep-2);border:3px solid var(--ink);
  box-shadow:3px 3px 0 var(--ink);padding:7px 14px;font:700 18px/1 var(--px);letter-spacing:.06em;text-transform:uppercase}
.cbody .small{font:800 14px/1.2 var(--font);color:var(--text-2);letter-spacing:.02em;text-transform:uppercase}
.cicon{position:absolute;right:22px;top:50%;margin-top:-34px;width:68px;height:68px;display:grid;place-items:center;
  border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink)}
.cicon svg{width:40px;height:40px}
.r1 .cicon{background:var(--primary);color:var(--deep-2)}
.r2 .cicon{background:var(--accent);color:#8A5F00}
.r3 .cicon{background:var(--lav-50);color:var(--plum)}
.ca-band{position:absolute;left:0;right:0;top:740px;bottom:52px;
  background:
    linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px) 0 0/16px 16px,
    linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px) 0 0/16px 16px,
    linear-gradient(180deg,rgba(247,244,250,0) 0%,var(--lav-100) 24%,var(--primary) 42%,var(--plum) 55%,var(--deep) 68%,var(--deep-2) 100%)}
.ca-court{position:absolute;left:40px;right:40px;top:832px;height:88px;display:flex;align-items:flex-end;gap:14px}
"""

CA_CSS += FETCH_CSS

CA_BODY = f"""
  <div class="hero">{stars(5, 400)}</div>
  {logo_tile()}
  <div class="eyebrow"><span class="blink"></span><span data-date="long">{CA_LONG}</span><span class="blink"></span></div>
  <h1><span data-split>Court</span><br><span class="accent" data-split>Availability</span></h1>

  <div class="ca-band"></div>
  <div class="crow r1">
    <div class="cnum"><span>Court</span><b class="num" data-to="1"></b></div>
    <div class="cbody"><div class="big">Available<br>for booking</div></div>
    <span class="cicon">{IC_CAL}</span>
  </div>
  <div class="crow r2">
    <div class="cnum"><span>Court</span><b class="num" data-to="2"></b></div>
    <div class="cbody">
      <div class="time" data-time="long">4:00 PM – 4:00 AM</div>
      <div class="row"><span class="pill">Open play</span><span class="small">₱75 per person · 4 hours of play</span></div>
    </div>
    <span class="cicon">{IC_CLOCK}</span>
  </div>
  <div class="crow r3">
    <div class="cnum"><span>Court</span><b class="num" data-to="3"></b></div>
    <div class="cbody"><div class="big">Painting<br>in progress</div></div>
    <span class="cicon">{IC_ROLLER}</span>
  </div>

  <div class="ca-court">{fetch_scene()}</div>
  {ticker(['Court availability', CA_SHORT, 'Court 1 available for booking', 'Court 2 open play 4PM – 4AM', 'Court 3 painting'], time=True)}
"""

# ---------- Facebook story versions of the still posters (810 x 1440) ----------
# Top ~140px and bottom ~150px stay clear of anything important: Facebook puts the
# profile name and the reply bar there.
STORY_BASE_CSS = """
.logo-tile{top:140px}
.logo-tile img{height:110px}
"""

PROMO_STORY_CSS = PROMO_CSS + STORY_BASE_CSS + """
.hero{height:720px}
.eyebrow{top:330px}
h1{top:368px;font-size:96px}
.stats{left:40px;right:40px;top:616px}
.tagline{top:880px;font-size:42px}
.photo{top:950px;height:330px}
"""
PROMO_STORY_BODY = PROMO_BODY.replace(stars(7, 478), stars(7, 720))

OPEN_STORY_CSS = OPEN_CSS + STORY_BASE_CSS + """
.hero{height:760px}
.eyebrow{top:330px}
h1{top:368px;font-size:100px}
.time{top:612px}
.stats{left:34px;right:34px;top:800px}
.card.info{top:1056px;height:224px}
.card.info .px-court{width:220px}
.card.info h2{font-size:34px}
.card.info p{font-size:19px}
"""
OPEN_STORY_BODY = OPEN_BODY.replace(stars(11, 524), stars(11, 760))

CA_STORY_CSS = CA_CSS + STORY_BASE_CSS + """
.hero{height:610px}
.eyebrow{top:330px}
h1{top:368px;font-size:88px}
.crow{height:160px}
.r1{top:580px}.r2{top:762px}.r3{top:944px}
.ca-band{top:1050px}
.ca-court{top:1282px}
"""
CA_STORY_BODY = CA_BODY.replace(stars(5, 400), stars(5, 610))

# ---------- Poster 5: Open Play · Unli games ----------
# Facebook story (810 x 1440) as a still picture; Facebook post (800 x 1000) animated, with the GIF.
UNLI_EXTRA_CSS = """
.stat-value{--dh:50px}
/* FIESTA PROMO badge: tilted gold block with pixel flag-dots */
.fiesta{position:absolute;left:0;right:0;display:flex;justify-content:center;z-index:2}
.fiesta span{display:inline-flex;align-items:center;gap:14px;background:var(--accent);color:var(--deep-2);
  border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);padding:10px 22px;
  font:700 34px/1 var(--px);letter-spacing:.08em;text-transform:uppercase;transform:rotate(-3deg)}
.fiesta i{width:12px;height:12px;flex:none}
.fiesta i:nth-of-type(1){background:#E2557A}.fiesta i:nth-of-type(2){background:var(--plum)}
.fiesta i:nth-of-type(3){background:#3FA37A}.fiesta i:nth-of-type(4){background:#E2557A}
.fiesta span{animation:fiesta-hop 1.6s steps(1,end) infinite}
@keyframes fiesta-hop{0%,15%{transform:rotate(-3deg) translateY(-5px)}20%,100%{transform:rotate(-3deg)}}
/* pixel confetti over the hero */
.confetti{position:absolute;width:10px;height:10px;animation:confetti 2.4s steps(10,end) infinite}
.confetti.c1{background:#E2557A}.confetti.c2{background:var(--accent)}.confetti.c3{background:#3FA37A}
.confetti.c4{background:var(--primary)}.confetti.c5{background:#F3EDF7}
.confetti.tall{width:6px;height:14px}
@keyframes confetti{0%{transform:translateY(-26px);opacity:0}15%,85%{opacity:1}100%{transform:translateY(34px);opacity:0}}
.flyer.static .confetti{opacity:1}
.dates{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;
  font:600 26px/1 var(--px);letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.dates svg{width:26px;height:26px}
.dates .d{font:800 26px/1 var(--font);letter-spacing:.02em}
"""
UNLI_STORY_CSS = OPEN_STORY_CSS + UNLI_EXTRA_CSS + """
.card.info h2{font-size:36px}
.hero{height:790px}
.fiesta{top:318px}
h1{top:390px;font-size:92px}
.dates{top:598px;font-size:32px}.dates .d{font-size:32px}.dates svg{width:32px;height:32px}
.time{top:648px}
.stats{top:822px}
.card.info{top:1080px;height:212px}
"""
UNLI_POST_CSS = OPEN_CSS + UNLI_EXTRA_CSS + """
.card.info h2{font-size:30px}.card.info p{font-size:16px}
.logo-tile{top:16px}.logo-tile img{height:84px}
.fiesta{top:136px}.fiesta span{font-size:28px;padding:8px 18px}
h1{top:196px;font-size:78px}
.dates{top:368px;font-size:24px}.dates .d{font-size:24px}.dates svg{width:24px;height:24px}
.time{top:410px}
.time div{font-size:38px;padding:10px 24px}
"""


def confetti(seed, height):
    rnd = random.Random(seed)
    out = []
    for i in range(26):
        x = rnd.randint(10, 790); y = rnd.randint(30, height - 90)
        if 250 < x < 560 and y < 200:  # keep the logo clear
            continue
        cls = f'c{1 + i % 5}' + (' tall' if i % 3 == 0 else '')
        out.append(f'<i class="confetti {cls}" style="left:{x}px;top:{y}px;animation-delay:-{rnd.random()*2.4:.2f}s"></i>')
    return ''.join(out)


def unli_body(hero_h):
    return f"""
  <div class="hero">{stars(23, hero_h)}{confetti(31, hero_h)}</div>
  {logo_tile()}
  <div class="fiesta"><span><i></i><i></i>Fiesta Promo!<i></i><i></i></span></div>
  <h1><span data-split>Open Play</span><br><span class="accent" data-split>Unli Games!</span></h1>
  <div class="dates">{IC_CAL}Nov <b class="d">25 – 29</b></div>
  <div class="time"><div>{IC_CLOCK}4:00 PM – 4:00 AM</div></div>
  <div class="stats">
    {stat(IC_COIN, 'ic-gold', 'Fee', 75, 'per person', peso=True)}
    {stat(IC_PLAYERS, 'ic-lav', 'Games', 'UNLI', 'unlimited games')}
    {stat(IC_COURT, 'ic-light', 'Courts', 2, 'courts open')}
  </div>
  <div class="card info">
    {court_svg()}
    <div>
      <h2>Unli games <mark class="hl">all night!</mark></h2>
      <p>For our <b>Fiesta Promo</b> from <b>Nov 25 – 29</b>, <b>Pickle sa Balay</b> is hosting an Open Play — just <b>₱75 per person</b> with <b>unlimited games</b>! Open <b>4:00 PM – 4:00 AM</b> on <b>2 courts</b>.</p>
    </div>
  </div>
  {ticker(['Fiesta promo', 'Nov 25 – 29', 'Open play', '₱75 per person', 'Unli games', '4PM – 4AM', '2 courts open'])}
"""


UNLI_STORY_BODY = unli_body(790)
UNLI_POST_BODY = unli_body(524)

# ---------- Poster 4: Pixel logo (Facebook 4:5, 800 x 1000) ----------
import pixel_logo as PL

PX_DOG = PL.dog().svg('pl-dog')
PX_ROOF = PL.roof().svg('pl-roof')
PX_BALL = PL.ball().svg('pl-ball')


def pixel_logo():
    """The Pickle sa Balay logo redrawn in pixels: puppy with a paddle, house roof, wordmark and ball."""
    return ('<div class="pxlogo" id="pxlogo" role="img" aria-label="Pickle sa Balay">'
            f'{PX_ROOF}{PX_DOG}'
            '<div class="pl-word pl-pickle">Pickle</div>'
            f'<div class="pl-word pl-line2"><span class="pl-sa">sa</span>Balay{PX_BALL}</div>'
            '</div>')


LOGO_CSS = """
.flyer{background:
  linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px) 0 0/16px 16px,
  linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px) 0 0/16px 16px,
  linear-gradient(180deg,var(--deep-2) 0%,var(--deep) 55%,#4A3459 100%)}
.lg-stars{position:absolute;inset:0}
.eyebrow{top:58px}
.lg-card{position:absolute;left:48px;right:48px;top:110px;height:470px;background:#fff;
  border:3px solid var(--ink);box-shadow:10px 10px 0 var(--accent)}
.lg-card::before{content:"";position:absolute;left:0;right:0;top:0;height:10px;transform-origin:left;
  background:repeating-linear-gradient(90deg,var(--plum) 0 12px,var(--accent) 12px 24px)}
.play .lg-card::before{animation:led-fill .5s steps(6,end) both .3s}
.lg-card .pxlogo{position:absolute;left:50%;top:58px;margin-left:-330px}

/* the logo itself: 660 x 360 */
.pxlogo{position:relative;width:660px;height:360px}
.pxlogo>svg{position:absolute;display:block;image-rendering:pixelated}
.pl-dog{left:0;top:104px;width:228px;height:228px}
.pl-roof{left:218px;top:10px;width:360px;height:120px}
.pl-ball{display:block;width:52px;height:52px;margin-left:12px;align-self:flex-end;margin-bottom:4px;image-rendering:pixelated}
.pl-word{position:absolute;font-family:var(--px);font-weight:700;color:#5E4766;line-height:1;white-space:nowrap;letter-spacing:.01em}
.pl-pickle{left:252px;top:126px;font-size:100px}
.pl-line2{left:222px;top:236px;font-size:100px;display:flex;align-items:baseline}
.pl-sa{font-size:58px;color:#A88FC2;margin-right:14px}

.lg-tag{position:absolute;left:0;right:0;top:628px;text-align:center;font:700 62px/1.08 var(--px);color:#fff;
  text-shadow:5px 5px 0 var(--ink)}
.lg-tag .accent{color:var(--accent)}
.lg-tag .w{display:inline-block}
.play .lg-tag .w{opacity:0;transform:translateY(.4em);animation:px-word .36s steps(3,end) forwards;animation-delay:calc(var(--w)*110ms + .4s)}
.flyer.still .lg-tag .w{opacity:1;transform:none}
.ca-court{position:absolute;left:40px;right:40px;top:832px;height:88px;display:flex;align-items:flex-end;gap:14px}
.c-line{fill:#F3EDF7}.c-net{fill:rgba(243,237,247,.6)}.c-post{fill:#F3EDF7}
.pxp-paddle{fill:#C9B5DC}.pxp-paddle-edge{fill:#A88FC2}.pxp-paddle-hi{fill:#F3EDF7}
.b-ball{fill:var(--accent)}.b-shade{fill:var(--gold)}.b-hole{fill:#FFF7E8}
""" + FETCH_CSS

LOGO_BODY = f"""
  <div class="lg-stars">{stars(9, 1000)}</div>
  <div class="eyebrow"><span class="blink"></span>New look · Pixel edition<span class="blink"></span></div>
  <div class="lg-card">{pixel_logo()}</div>
  <div class="lg-tag"><span data-split>Play pickleball</span><br><span class="accent" data-split>sa balay!</span></div>
  <div class="ca-court">{fetch_scene()}</div>
  {ticker(['Pickle sa Balay', 'Pixel edition', 'Open play', 'Private bookings', 'See you sa balay'])}
"""

LOGO_BTN = '\n  <button class="btn btn-accent" id="logo-png">Download logo only (PNG)</button>'
LOGO_JS = r"""
/* the logo on its own, transparent background, 3x size */
document.querySelectorAll('.lg-tag [data-split]').forEach(el => {
  el.innerHTML = el.textContent.split(' ').map(w => `<span class="w" style="--w:${wi++}">${w}</span>`).join(' ');
});
document.getElementById('logo-png').addEventListener('click', e => withBusy(e.currentTarget, async () => {
  await document.fonts.ready;
  const el = document.getElementById('pxlogo'), prev = scaler.style.transform;
  scaler.style.transform = 'none';
  try{
    const opts = {pixelRatio: 3, width: 660, height: 360, cacheBust: false};
    await htmlToImage.toCanvas(el, opts);
    const c = await htmlToImage.toCanvas(el, opts);
    const a = document.createElement('a');
    a.download = 'pickle-sa-balay-logo-pixel.png';
    a.href = c.toDataURL('image/png');
    a.click();
  } finally { scaler.style.transform = prev; }
}));
"""

for name, title, file, css, body, animated, fmt in [
    ('index-pixel.html', 'No Paint Promo · Pixel', 'pickle-sa-balay-promo-pixel', PROMO_CSS, PROMO_BODY, True, FB),
    ('open-play-pixel.html', 'Open Play · Pixel', 'pickle-sa-balay-open-play-pixel', OPEN_CSS, OPEN_BODY, True, FB),
    ('court-availability-pixel.html', 'Court Availability · Pixel', 'pickle-sa-balay-court-availability-pixel', CA_CSS, CA_BODY, True, FB),
    ('index-pixel-static.html', 'No Paint Promo · Pixel (still)', 'pickle-sa-balay-promo-pixel-story', PROMO_STORY_CSS, PROMO_STORY_BODY, False, STORY),
    ('open-play-pixel-static.html', 'Open Play · Pixel (still)', 'pickle-sa-balay-open-play-pixel-story', OPEN_STORY_CSS, OPEN_STORY_BODY, False, STORY),
    ('court-availability-pixel-static.html', 'Court Availability · Pixel (still)', 'pickle-sa-balay-court-availability-pixel-story', CA_STORY_CSS, CA_STORY_BODY, False, STORY),
    ('open-play-unli-story.html', 'Open Play · Unli Games · Story', 'pickle-sa-balay-open-play-unli-story', UNLI_STORY_CSS, UNLI_STORY_BODY, False, STORY),
    ('open-play-unli-post.html', 'Open Play · Unli Games · Post', 'pickle-sa-balay-open-play-unli', UNLI_POST_CSS, UNLI_POST_BODY, True, FB),
]:
    with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
        f.write(page(title, file, css, body, animated, fmt))
    print('wrote', name)

for name, title, file, animated in [
    ('logo-pixel.html', 'Pixel Logo · Pickle sa Balay', 'pickle-sa-balay-logo-poster-pixel', True),
    ('logo-pixel-static.html', 'Pixel Logo · Pickle sa Balay (still)', 'pickle-sa-balay-logo-poster-pixel-still', False),
]:
    with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
        f.write(page(title, file, LOGO_CSS, LOGO_BODY, animated, FB, LOGO_BTN, LOGO_JS))
    print('wrote', name)
