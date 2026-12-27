import re, os, shutil, zipfile
SRC = os.path.join(os.path.dirname(__file__), 'src')
OUT = os.path.join(os.path.dirname(__file__), 'out')
raw = open(os.path.join(SRC, 'pages.html'), encoding='utf-8').read()
css = open(os.path.join(SRC, 'styles.css'), encoding='utf-8').read()
js = open(os.path.join(SRC, 'main.js'), encoding='utf-8').read() + '\n' + open(os.path.join(SRC, 'chat.js'), encoding='utf-8').read()

import sys as _sys
_sys.path.insert(0, SRC)
from posts import POSTS, DATE, DATE_LABEL
def _card(p):
    return (f'<a class="post-card" href="@{p["id"]}"><span class="pc-cat">{p["category"]}</span>'
            f'<h3>{p["title"]}</h3><p>{p["excerpt"]}</p><span class="pc-meta">{p["read"]} · Read article {{{{i:arrow}}}}</span></a>')
def _a_list(posts):
    """Articles as a list of rows: home page and blog index."""
    return '<div class="a-list">' + ''.join(f'<a href="@{p["id"]}"><span>{p["category"]}<br>{p["read"]}</span><div><b>{p["title"]}</b><p>{p["excerpt"]}</p></div>{{{{i:arrow}}}}</a>' for p in posts) + '</div>'
_blog_cards = _a_list(reversed(POSTS))  # newest first
_gen = f"""
<!--PAGE:blog-->
<section class="page-hero long">
  <div class="left">
    <div class="crumbs"><a href="@home">Home</a><span>/</span><span>Blog</span></div>
    <h1>Notes on marketing <span class="ghost">in Dubai and Kerala.</span></h1>
  </div>
  <div class="right"><p>What Meta Ads cost, how Google decides who shows up, and what works locally. Written for the person who has to pay for it.</p></div>
</section>
<section class="block flush">{_blog_cards}</section>
<!--/PAGE-->
"""
# Contextual internal links at the end of each article (helps the location and service pages rank)
RELATED = {
  'kochi': ['kannur', 'kozhikode', 'google-business-profile'],
  'malappuram': ['kozhikode', 'kannur', 'services'],
  'thrissur': ['kannur', 'kozhikode', 'services'],
  'google-first-page': ['google-business-profile', 'kannur', 'services'],
  'meta-ads-dubai-real-estate': ['svc-meta-ads', 'freelance-dubai', 'meta-budget-uae'],
  'google-business-profile': ['payyanur', 'kannur', 'google-first-page'],
  'freelancer-vs-agency-dubai': ['freelance-dubai', 'svc-consulting', 'meta-budget-uae'],
  'meta-budget-uae': ['svc-meta-ads', 'google-vs-meta-uae', 'meta-ads-dubai-real-estate'],
  'google-vs-meta-uae': ['svc-google-ads', 'svc-meta-ads', 'meta-budget-uae'],
}
REL_LABEL = {'payyanur': 'Digital marketer in Payyanur', 'kannur': 'Digital marketing specialist in Kannur', 'kozhikode': 'Digital marketing strategist in Kozhikode (Calicut)',
             'services': 'Digital marketing services in Dubai: Meta Ads, content and lead generation', 'clients': 'Brands I’ve helped grow in the UAE and India',
             'about': 'About Abhishek Prakash', 'freelance-dubai': 'Hire a freelance digital marketer in Dubai',
             'svc-meta-ads': 'Meta Ads specialist in Dubai', 'svc-google-ads': 'Google Ads specialist in Dubai', 'svc-consulting': 'Digital marketing consultant in Dubai', **{p['id']: p['title'] for p in POSTS}}
def _related(pid):
    ids = RELATED.get(pid, [])
    if not ids: return ''
    return '<h2>Related reading</h2><ul>' + ''.join(f'<li><a href="@{i}">{REL_LABEL[i]}</a></li>' for i in ids) + '</ul>'
for _p in POSTS:
    _i = POSTS.index(_p); _others = [POSTS[(_i + k) % len(POSTS)] for k in (1, 2, 3)]  # rotate so every article gets inbound links
    _gen += f"""
<!--PAGE:{_p['id']}-->
<section class="page-hero long">
  <div class="left">
    <div class="crumbs"><a href="@home">Home</a><span>/</span><a href="@blog">Blog</a><span>/</span><span>{_p['category']}</span></div>
    <h1>{_p['h1']}</h1>
  </div>
  <div class="right">
    <div class="byline"><span class="me-pic sm">{{{{photo:abhishek-face}}}}</span><div><b>Abhishek Prakash</b><span>{_p.get('date_label', DATE_LABEL)} · {_p['read']}</span></div></div>
    <p>{_p['excerpt']}</p>
  </div>
</section>
<section class="block flush">
  <article class="article">{_p['body']}{_related(_p['id'])}
    <div class="post-cta"><div><b>Want help with your marketing?</b><span>Tell me what you sell. I reply within 24 hours.</span></div><a class="btn btn-hot" href="@contact#project">Discuss a project</a></div>
  </article>
</section>
<section class="block">
  <div class="split-head"><h2>More articles <span class="ghost">you might like.</span></h2><p class="muted"><a class="v link" href="@blog">See all articles</a></p></div>
  <div class="post-grid">{''.join(_card(o) for o in _others)}</div>
</section>
<!--/PAGE-->
"""
# ---- service pages and case studies (data in src/landing.py) ----
from urllib.parse import quote as _q
from landing import SERVICE_PAGES, ROAS_NOTE, KANNUR_PAGES, WEB_PROJECTS, SERVICE_INDEX, SERVICE_GROUPS
from casework import CASE_STUDIES, IMG, TWS_FOLLOWERS, TWS_ARCHIVE, FUNNEL, reels as _reels
from industries import INDUSTRIES
import profile_data as PROFILE
MARKETING_CS = CASE_STUDIES
CASE_STUDIES = CASE_STUDIES + WEB_PROJECTS   # website design case studies share the case-study template and URLs
SERVICE_PAGES = SERVICE_PAGES + KANNUR_PAGES
SVC_BY = {s['id']: s for s in SERVICE_PAGES}
CS_BY = {c['id']: c for c in CASE_STUDIES}
IND_BY = {d['id']: d for d in INDUSTRIES}
MEASURE = {s[0]: s[6] for s in SERVICE_INDEX}
def _faq_html(items):
    return '<div class="faq">' + ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}<span class="pm"></span></summary><div class="ans">{a}</div></details>' for i, (q, a) in enumerate(items)) + '</div>'
def _tws_path():
    """The @TheWorldStories growth line, drawn from the archived counts (0 to 100 in both directions)."""
    n = [int(t[:4]) + (int(t[4:6]) - 1) / 12 for t, _, _ in TWS_FOLLOWERS]
    return 'M' + 'L'.join(f'{(x - n[0]) / (n[-1] - n[0]) * 100:.1f} {100 - f / 3210000 * 100:.1f}' for x, (_, f, _) in zip(n, TWS_FOLLOWERS))
TWS_PATH = _tws_path()
def _tile_cls(c): return 'th-tws' if c['id'] == 'cs-theworldstories' else 'th-tws th-lime'
def _tile(c):
    """Typographic tile for a project without pictures of its own. @TheWorldStories also gets its growth line, drawn from the archive counts."""
    line = f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{TWS_PATH}"/></svg>' if c['id'] == 'cs-theworldstories' else ''
    return f'{line}<b>{c["tile"][0]}</b><small>{c["tile"][1]}</small>'
def _thumb(c):
    """Case-study picture, made only from real material: campaign work, reel covers, website screenshots or the archived follower count."""
    if c.get('tile'): return f'<span class="ph-in {_tile_cls(c)}">{_tile(c)}</span>'
    return f'<span class="ph-in{" site" if c["thumb"].startswith("site-") else ""}">{{{{photo:{c["thumb"]}|lazy}}}}</span>'
def _cs_card(c):
    return (f'<a class="post-card web-card" href="@{c["id"]}">{_thumb(c)}<span class="pc-cat">{c["kind_label"]}, {c["years"]}</span>'
            f'<h3>{c["name"]}</h3><p>{c["excerpt"]}</p></a>')
def _wa_link(text): return 'https://wa.me/971588615423?text=' + _q(text)
for _s in SERVICE_PAGES:
    _cells = ''.join(f'<div class="xcell"><h3>{h}</h3><p>{d}</p></div>' for ic, h, d in _s['incl'])
    _steps = ''.join(f'<div class="step"><h3>{h}</h3><p>{d}</p></div>' for h, d in _s['steps'])
    _for = ''.join(f'<li>{x}</li>' for x in _s['for'])
    _roas = f'<p class="fine"><b>About the ROAS figure:</b> {ROAS_NOTE}</p>' if _s['roas'] else ''
    _rel = ' · '.join(f'<a class="v link" href="@{r}">{SVC_BY[r]["name"]}</a>' for r in _s['related'])
    _kn = _s.get('kannur')
    _crumb_mid = '<a href="@kannur">Kannur</a>' if _kn else '<a href="@services">Services</a>'
    _areas = ('<span class="pill">All of Kannur district</span><a class="pill" href="@payyanur">Payyanur</a><a class="pill" href="@kozhikode">Kozhikode</a><a class="pill" href="@kerala">Anywhere in Kerala</a>'
              if _kn else '<span class="pill">Dubai and the UAE</span><a class="pill" href="@kerala">Anywhere in Kerala</a><a class="pill" href="@freelance-dubai">Freelance and project work</a>')
    _loc_link = '<a class="v link" href="@kannur">Digital marketing in Kannur</a>' if _kn else '<a class="v link" href="@freelance-dubai">Hiring a freelance digital marketer in Dubai</a>'
    _probs = (f'''<section class="block">
  <div class="rows">
    <div class="side"><h2>Sounds familiar?</h2><p>The problems {"Kannur" if _kn else "UAE"} businesses usually come to me with.</p></div>
    <dl>{''.join(f'<div><dt>{h}</dt><dd>{d}</dd></div>' for h, d in _s['problems'])}</dl>
  </div>
</section>
''' if _s.get('problems') else '')
    _local = (f'''<section class="block">
  <div class="story"><h2>{_s['local_h']}</h2>
  <div class="kintro">{''.join(f'<p>{x}</p>' for x in _s['local'])}<p>{_loc_link}</p></div></div>
</section>
''' if _s.get('local') else '')
    _measure = f'<section class="measure bleed"><span>What I measure</span><p>{MEASURE[_s["id"]]}</p></section>' if _s['id'] in MEASURE else ''
    _wa = _wa_link('Hi Abhishek, I found your ' + _s['name'] + ' page and would like to discuss my business.')
    _gen += f"""
<!--PAGE:{_s['id']}-->
<section class="page-hero long">
  <div class="left">
    <div class="crumbs"><a href="@home">Home</a><span>/</span>{_crumb_mid}<span>/</span><span>{_s['crumb']}</span></div>
    <h1>{_s['h1']}</h1>
  </div>
  <div class="right">
    <p>{_s['lead']}</p>
    <div class="btn-row"><a class="btn btn-hot" href="@contact#project">Discuss a project</a><a class="btn btn-wa" href="{_wa}" target="_blank" rel="noopener">{{{{waicon}}}}WhatsApp</a></div>
  </div>
</section>
{_probs}<section class="block">
  <div class="split-head"><h2>How I’d approach it</h2></div>
  <div class="steps">{_steps}</div>
</section>
{_local}<section class="block">
  <div class="split-head"><h2>{_s['incl_h']}</h2><p>{_s['incl_p']}</p></div>
  <div class="xgrid x3">{_cells}</div>
</section>
{_measure}
<section class="block" style="border-top:0">
  <div class="rows">
    <div class="side"><h2>A good fit if you are</h2><p>Not sure? Send a message and I’ll tell you honestly.</p></div>
    <div><ul class="checks">{_for}</ul><div class="areas"><span class="label">Available for</span>{_areas}</div></div>
  </div>
</section>
<section class="block">
  <div class="split-head"><h2>Related work</h2><p><a class="v link" href="@case-studies">All case studies</a></p></div>
  <div class="post-grid">{''.join(_cs_card(CS_BY[c]) for c in _s['proof'])}</div>
  {_roas}
</section>
<section class="block">
  <div class="faq-wrap">
    <div class="side"><h2>Questions people ask</h2><p>Related: {_rel}</p></div>
    {_faq_html(_s['faq'])}
  </div>
</section>
<!--/PAGE-->
"""
def tidy_headings(html):
    """Section headings are titles, so a single phrase loses its full stop. Two real sentences keep theirs."""
    def one(m):
        text = re.sub(r'<.*?>', ' ', m.group(2))
        return m.group(0) if re.search(r'[.?!]\s+\S', text) else m.group(1) + re.sub(r'\.((?:</\w+>|\s)*)$', r'\1', m.group(2)) + '</h2>'
    return re.sub(r'(<h2[^>]*>)(.*?)</h2>', one, html, flags=re.S)
def _scope(c): return f'<div class="scope"><p class="scope-h">My responsibilities</p><ul>{"".join(f"<li>{x}</li>" for x in c["scope"])}</ul></div>' if c.get('scope') else ''
def _result(c): return f'<p class="res-n"><b>{c["verdict"]}</b><span>{c["verdict_label"]}</span></p>' if c.get('verdict') else ''
def _feature(cid, media, cls='', name=None, extra=''):
    """A large case study on the home page: pictures first, then what it was, what Abhishek was responsible for, and the result."""
    c = CS_BY[cid]
    return (f'<article class="feat {cls}"><div class="feat-vis">{media}</div><div class="feat-copy"><div class="feat-main"><p class="feat-meta">{c["kind_label"]}, {c["where"].replace(", UAE", "")}, {c["years"].replace(" – ", " to ")}</p>'
            f'<h3><a href="@{cid}">{name or c["name"]}</a></h3><p>{c["summary"]}</p>{extra}<a class="more" href="@{cid}">Read the case study {{{{i:arrow}}}}</a></div>{_scope(c)}{_result(c)}</div></article>')
def _case_item(c, h='h2'):
    """One case study on the index page: picture and copy, sides alternate in CSS."""
    pic = f'<a href="@{c["id"]}" tabindex="-1" aria-hidden="true" class="ph-in{" " + _tile_cls(c) if c.get("tile") else ""}">'
    if c.get('tile'): pic += _tile(c) + '</a>'
    elif c['id'] == 'cs-zee-real-estate': pic = pic.replace('ph-in', 'ph-in trio') + ''.join('{{photo:%s|lazy}}' % n for n in ('reel-zee-20-70-plan', 'reel-zee-sharjah-villa', 'reel-zee-golden-visa')) + '</a>'
    elif c['id'] == 'cs-content-planning': pic = pic.replace('ph-in', 'ph-in trio') + ''.join('{{photo:%s|lazy}}' % n for n in ('reel-district-kitchen', 'reel-district-desk', 'reel-wrapshap-exact-model')) + '</a>'
    else: pic += '{{photo:%s|lazy}}</a>' % ('unicorn-shop-front' if c['id'] == 'cs-unicorn-bakes' else c['thumb'])
    return (f'<article class="cs-item">{pic}<div class="feat-copy"><p class="feat-meta">{c["kind_label"]}, {c["years"]}</p><{h}><a href="@{c["id"]}">{c["name"]}</a></{h}>'
            f'<p>{c["summary"]}</p>{"" if c.get("tile") else _result(c)}{_scope(c)}<a class="more" href="@{c["id"]}">Read the case study {{{{i:arrow}}}}</a></div></article>')
_cs_hub = ''.join(_case_item(c) for c in MARKETING_CS)
_web_grid = ''.join(_cs_card(c) for c in WEB_PROJECTS)
_gen += f"""
<!--PAGE:case-studies-->
<section class="page-hero">
  <div class="left">
    <div class="crumbs"><a href="@home">Home</a><span>/</span><span>Work</span></div>
    <h1>The work, <span class="ghost">and my part in it.</span></h1>
  </div>
  <div class="right">
    <p>Digital marketing case studies from Dubai, Kerala and beyond. Each one says what I did, what other people did, and only gives a number when I can say exactly where it comes from.</p>
    <div class="btn-row"><a class="btn btn-line" href="#websites">Jump to websites</a><a class="btn btn-line" href="@clients">All clients</a></div>
  </div>
</section>
<section class="block flush cs-index" id="marketing">{_cs_hub}</section>
<section class="block" id="websites">
  <div class="split-head"><h2>Websites I’ve designed and built</h2><p>Three live sites, each with a short case study. A fourth, for Dr. Sara Hashemi, is above.</p></div>
  <div class="post-grid web-grid">{_web_grid}</div>
</section>
<!--/PAGE-->
"""
# ---- @TheWorldStories follower chart (numbers in src/casework.py, each linked to the capture it was read from) ----
from datetime import date as _date
def _tws_chart(full=True):
    t0, t1, top = _date(2013, 7, 1).toordinal(), _date(2017, 10, 1).toordinal(), 3500000
    X = lambda d: (d - t0) / (t1 - t0) * 100
    Y = lambda v: 100 - v / top * 100
    pts = [(_date(int(ts[:4]), int(ts[4:6]), int(ts[6:8])), ts, n, ex) for ts, n, ex in TWS_FOLLOWERS]
    num = lambda n, ex: f'{n:,}' if ex else f'{n / 1e6:.2f}M'
    path = lambda ps: 'M' + 'L'.join(f'{X(d.toordinal()):.2f} {Y(n):.2f}' for d, _, n, _ in ps)
    # captures sit close together until January 2015; the stretch after that is one straight dashed line, because no counts were read in between
    solid, gap = pts[:-1], pts[-2:]
    grid = ''.join(f'<div class="grid-y" style="top:{Y(v):.2f}%"><i>{l}</i></div>' for v, l in ((0, '0'), (1000000, '1M'), (2000000, '2M'), (3000000, '3M')))
    ticks = ''.join(f'<span class="tick-x" style="left:{X(_date(y, 1, 1).toordinal()):.2f}%">{y}</span>' for y in (2014, 2015, 2016, 2017))
    dots = ''.join(f'<button type="button" class="dot{" l" if X(d.toordinal()) > 70 else ""}" style="left:{X(d.toordinal()):.2f}%;top:{Y(n):.2f}%" aria-label="{num(n, ex)} followers on {d.day} {d:%B %Y}"><span><b>{num(n, ex)}</b>{d.day} {d:%B %Y}</span></button>' for d, _, n, ex in pts)
    if not full:  # home: points are a hover extra only; the case study has the keyboard version and the table
        dots = re.sub(r' aria-label="[^"]*"', ' aria-hidden="true"', dots.replace('<button type="button"', '<span').replace('</button>', '</span>'))
    first, last = pts[0], pts[-1]
    labels = (f'<span class="pt-label" style="left:{X(first[0].toordinal()):.2f}%;top:{Y(first[2]):.2f}%;transform:translate(-8px,14px)">478K</span>'
              f'<span class="pt-label end" style="left:{X(last[0].toordinal()):.2f}%;top:{Y(last[2]):.2f}%">3.21M</span>')
    rows = ''.join(f'<tr><td><a href="https://web.archive.org/web/{ts}/twitter.com/theworldstories" target="_blank" rel="noopener">{d.day} {d:%B %Y}</a></td><td>{num(n, ex)}</td></tr>' for d, ts, n, ex in pts)
    table = f'<details><summary>See the numbers and their sources</summary><table><thead><tr><th scope="col">Archived on</th><th scope="col">Followers</th></tr></thead><tbody>{rows}</tbody></table></details>' if full else ''
    src = ('Follower counts read from copies of the profile saved by the Internet Archive. The dashed stretch joins two captures 30 months apart.' if full else
           f'Follower counts from the Internet Archive; the dashed stretch joins two captures 30 months apart. <a href="{TWS_ARCHIVE}" target="_blank" rel="noopener">See the 2017 capture</a>.')
    return (f'<div class="chart" role="group" aria-label="Followers of @TheWorldStories, October 2013 to July 2017"><div class="chart-h"><b>Followers of @TheWorldStories</b><span>2013 to 2017</span></div>'
            f'<div class="plot">{grid}<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="{path(solid)}"/><path class="gap" d="{path(gap)}"/></svg>{ticks}{dots}{labels}</div>'
            f'<p class="src">{src}</p>{table}</div>')
def _cs_cover(c):
    if c['id'] == 'cs-unicorn-bakes': return '<section class="cs-cover"><span class="ph-in">{{photo:unicorn-shop-front}}</span></section>'
    if c.get('shot'):
        return (f'<section class="cs-cover"><a class="ph-in site" href="{c["url"]}" target="_blank" rel="noopener" aria-label="Visit {c["domain"]}">{{{{photo:{c["shot"]}}}}}</a>'
                f'<p style="margin-top:14px"><a class="more" href="{c["url"]}" target="_blank" rel="noopener">Visit {c["domain"]} {{{{i:arrowur}}}}</a></p></section>')
    return ''
def _cs_parts(c):
    out = ''
    for kind, h, html in c['parts']:
        if kind == 'text': out += f'<section class="part text"><h2>{h}</h2><div class="article">{html}</div></section>'
        elif kind == 'duo': out += f'<section class="part duo-p"><h2>{h}</h2><div>{html}</div></section>'
        else: out += f'<section class="part full"><h2>{h}</h2>{html}</section>'
    return out
for _c in CASE_STUDIES:
    _i = CASE_STUDIES.index(_c); _others = [CASE_STUDIES[(_i + k) % len(CASE_STUDIES)] for k in (1, 2, 3)]
    _nq, _na = _c.get('next', ('Need a website that brings enquiries?', 'See <a class="v link" href="@svc-web">website optimisation</a>, or tell me what your current site isn’t doing.'))
    _facts = [('Industry', _c['industry']), ('My role', _c['role']), ('When', _c['years']), ('Where', _c['where']), (_c.get('facts_label', 'Channels'), _c['channels']), ('Type', _c['kind_label'])]
    if _c['industry'] == 'Website': _facts = _facts[1:]
    if _c.get('scope'): _facts.insert(2, ('I handled', ', '.join(x if i == 0 or x.startswith('Meta') else x[0].lower() + x[1:] for i, x in enumerate(_c['scope'])) + '.'))
    _verdict = f'<section class="verdict bleed"><b>{_c["verdict"]}</b><span>{_c["verdict_label"]}</span></section>' if _c.get('verdict') else ''
    _gen += f"""
<!--PAGE:{_c['id']}-->
<section class="cs-hero">
  <div class="crumbs"><a href="@home">Home</a><span>/</span><a href="@case-studies">Work</a><span>/</span><span>{_c['crumb']}</span></div>
  <h1>{_c['h1']}</h1>
  <div class="cs-hero-g"><p class="lede">{_c['lead']}</p><dl class="cs-facts">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in _facts)}</dl></div>
</section>
{_cs_cover(_c)}{_verdict}
<div class="parts">{_cs_parts(_c)}</div>
<section class="block cs-next bleed">
  <div class="cs-next-g"><div><h2>{_nq}</h2><p>{_na}</p></div>
  <div class="btn-row"><a class="btn btn-hot" href="@contact#project">Discuss a project</a><a class="btn btn-line" href="@contact#career">Arrange an interview</a></div></div>
</section>
<section class="block" style="border-top:0">
  <div class="split-head"><h2>More work</h2><p><a class="v link" href="@case-studies">All case studies</a></p></div>
  <div class="post-grid">{''.join(_cs_card(o) for o in _others)}</div>
</section>
<!--/PAGE-->
"""
# ---- Dubai industry pages (data in src/industries.py) ----
def _ind_list(skip=None):
    return ('<div class="ind-list">' + ''.join(f'<a class="ind" href="@{d["id"]}">{{{{i:{d["icon"]}}}}}<b>{d["card"]}</b><span>{d["card_p"]}</span>{{{{i:arrow}}}}</a>' for d in INDUSTRIES if d['id'] != skip) + '</div>')
_gen += f"""
<!--PAGE:industries-->
<section class="page-hero long">
  <div class="left">
    <div class="crumbs"><a href="@home">Home</a><span>/</span><span>Industries</span></div>
    <h1>Marketing by industry <span class="ghost">for Dubai businesses.</span></h1>
  </div>
  <div class="right">
    <p>A villa, a brunch, a hair colour and a phone case are not sold the same way. These pages show what I’d look at first for each kind of business, with examples from my own work where I have them.</p>
    <div class="btn-row"><a class="btn btn-hot" href="@contact#project">Discuss a project</a><a class="btn btn-line" href="@services">All services</a></div>
  </div>
</section>
<section class="block flush">{_ind_list()}
  <div class="also">{{{{i:chat}}}}<span><b>Your industry isn’t here?</b> I have also worked with co-working, kitchens, auto parts and design businesses. <a class="v link" href="@contact#project">Tell me what you sell</a> and I’ll say honestly whether I can help.</span></div>
</section>
<!--/PAGE-->
"""
for _d in INDUSTRIES:
    _wa = _wa_link(_d['wa'])
    _ch = ''.join(f'<div><dt>{h}</dt><dd>{t}</dd></div>' for h, t in _d['challenges'])
    _pl = ''.join(f'<div class="svc-detail"><div><h3>{h}</h3><p>{t}</p></div><div><ul class="checks">{"".join(f"<li>{x}</li>" for x in li)}</ul></div></div>' for i, (h, t, li) in enumerate(_d['plan']))
    _sv = ''.join(f'<a class="xcell" href="@{sid}"><h3>{SVC_BY[sid]["crumb"]}</h3><p>{t}</p></a>' for sid, t in _d['services'])
    _lg = ('<div class="ind-logos">' + ''.join(f'<span class="lw">{{{{logo:{l}}}}}</span>' for l, dk in _d['logos']) + '</div>') if _d['logos'] else ''
    _gen += f"""
<!--PAGE:{_d['id']}-->
<section class="page-hero long">
  <div class="left">
    <div class="crumbs"><a href="@home">Home</a><span>/</span><a href="@industries">Industries</a><span>/</span><span>{_d['crumb']}</span></div>
    <h1>{_d['h1']}</h1>
  </div>
  <div class="right">
    <p>{_d['lead']}</p>
    <div class="btn-row"><a class="btn btn-hot" href="@contact#project">Discuss a project</a><a class="btn btn-wa" href="{_wa}" target="_blank" rel="noopener">{{{{waicon}}}}WhatsApp</a></div>
  </div>
</section>
<section class="block">
  <div class="rows"><div class="side"><h2>{_d['ch_h']}</h2></div><dl>{_ch}</dl></div>
</section>
<section class="block">
  <div class="split-head"><h2>{_d['plan_h']}</h2></div>
  {_pl}
</section>
<section class="block">
  <div class="split-head"><h2>{_d['special_h']}</h2><p class="muted">{_d['special_p']}</p></div>
  {_d['special']}
</section>
<section class="block">
  <div class="split-head"><h2>Services <span class="ghost">that fit.</span></h2><p class="muted">Take one, or have me run them together. <a class="v link" href="@services">All services</a></p></div>
  <div class="xgrid">{_sv}</div>
</section>
<section class="block">
  <div class="split-head"><h2>Related work, <span class="ghost">and how close it is.</span></h2><p class="muted">{_d['proof_p']}</p></div>
  {_lg}
  <div class="post-grid">{''.join(_cs_card(CS_BY[c]) for c in _d['proof'])}</div>
  <div class="also">{{{{i:check}}}}<span>{_d['note']}</span></div>
</section>
<section class="block">
  <div class="faq-wrap">
    <div class="side"><h2>Questions I get</h2><p>{_d['more']}</p>
      <div class="btn-row"><a class="btn btn-wa" href="{_wa}" target="_blank" rel="noopener">{{{{waicon}}}}Ask on WhatsApp</a></div></div>
    {_faq_html(_d['faq'])}
  </div>
</section>
<section class="block">
  <div class="split-head"><h2>Other industries.</h2></div>
  {_ind_list(_d['id'])}
</section>
<!--/PAGE-->
"""
# ---- recruiter blocks (facts in src/profile_data.py) ----
def _dl(rows): return '<dl class="rec-table">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + '</dl>'
_edu_rows = '<br>'.join(f'{n}, {w} ({y})' for n, w, y in PROFILE.EDUCATION)
_cert_rows = '<br>'.join(f'<a class="v link" href="{u}" target="_blank" rel="noopener">{n}</a>, {b} ({y})' for n, b, y, u in PROFILE.CERTIFICATIONS)
def _cv_row(when, org, title, pid, line): return f'<div class="cv-row"><span>{when}</span><div><b>{title}</b><p><a class="link" href="@{pid}">{org}</a>. {line}</p></div></div>'
_cv_rows = '<div>' + ''.join(_cv_row(e[0], e[3], e[2], e[4], e[5]) for e in PROFILE.EXPERIENCE[:3] + [PROFILE.CREATOR]) + (
    '<div class="cv-row"><span>Education</span><div><b>' + PROFILE.EDUCATION[0][0] + '</b><p>' + PROFILE.EDUCATION[0][1] + ', ' + PROFILE.EDUCATION[0][2] + '. Also a BBM from Kannur University.</p></div></div>') + '</div>'
def _job(e):
    when, _, title, org, pid, _, duties, res = e
    return (f'<article class="job"><p class="job-when">{when}</p><div><h3>{title}</h3><p class="org">{org}</p><ul>' + ''.join(f'<li>{d}</li>' for d in duties) + f'</ul><p class="res">{res}</p><a class="more" href="@{pid}">{"See the brands" if pid == "clients" else "Case study"} {{{{i:arrow}}}}</a></div></article>')
_jobs = '<div class="jobs">' + ''.join(_job(e) for e in PROFILE.EXPERIENCE + [PROFILE.CREATOR]) + '</div>'
_glance = _dl([('Looking for', ', '.join(PROFILE.ROLES)), ('Location', 'Dubai, UAE'), ('Availability', 'Open to full-time roles. Interviews in person in Dubai or online.')]
    + list(PROFILE.RECRUITER_FACTS)
    + [('Tools', ', '.join(PROFILE.TOOLS)), ('Languages', ', '.join(PROFILE.LANGUAGES))])
_svc_list = '<div class="svc-list">' + ''.join(f'<a href="@{s[0]}"><b>{s[1]}</b><span>{s[2]}</span>{{{{i:arrow}}}}</a>' for s in SERVICE_INDEX) + '</div>'
SVC_IDX = {x[0]: x for x in SERVICE_INDEX}
assert sorted(SVC_IDX) == sorted(i for g in SERVICE_GROUPS for i in g[4]), 'SERVICE_GROUPS must list every service once'
_svc_groups = '<div class="svc-groups">' + ''.join(
    f'<section class="sg"><h3><a href="@services#{g[0]}">{g[1]}</a></h3><p class="sg-p">{g[2]}</p><ul>' + ''.join(f'<li><a href="@{i}">{SVC_IDX[i][1]}{{{{i:arrow}}}}</a></li>' for i in g[4])
    + (f'<li><a href="@freelance-dubai">Freelance, by project or month{{{{i:arrow}}}}</a></li><li><a href="@industries">Marketing by industry{{{{i:arrow}}}}</a></li>' if len(g[4]) == 1 else '')
    + f'</ul><p class="sg-proof">Seen in: <a class="link" href="@{g[5][1]}">{g[5][0]}</a></p></section>' for g in SERVICE_GROUPS) + '</div>'
_svc_jump = ''.join(f'<a href="#{g[0]}">{g[1]}</a>' for g in SERVICE_GROUPS)
def _svc_block(x):
    get = ', '.join(t if i == 0 else t[0].lower() + t[1:] for i, t in enumerate(x[5]))
    return (f'''<article class="svc-one" id="{x[0][4:]}"><div><h3><a href="@{x[0]}">{x[1]}</a></h3><p class="value">{x[2]}</p><a class="more" href="@{x[0]}">How it works {{{{i:arrow}}}}</a></div>
<dl><div><dt>The problem</dt><dd>{x[3]}</dd></div><div><dt>My approach</dt><dd>{x[4]}</dd></div><div><dt>You get</dt><dd>{get}.</dd></div><div><dt>I measure</dt><dd class="m">{x[6]}</dd></div></dl></article>''')
_svc_full = ''.join(f'''<section class="svc-cat" id="{g[0]}"><header><h2>{g[1]}</h2><p>{g[3]}</p><p class="sg-proof">Seen in: <a class="link" href="@{g[5][1]}">{g[5][0]}</a></p></header>
<div>{"".join(_svc_block(SVC_IDX[i]) for i in g[4])}</div></section>''' for g in SERVICE_GROUPS)
_home_list = ''.join(f'<a class="w-row" href="@{c["id"]}"><span class="ph-in">{{{{photo:{"reel-wrapshap-exact-model" if c["id"] == "cs-content-planning" else c["thumb"]}|lazy}}}}</span><b>{n}<small>{k}</small></b><span>{t}</span>{{{{i:arrow}}}}</a>' for c, n, k, t in (
    (CS_BY['cs-theglodoc'], 'THEGLODOC', 'Website, Kannur', 'A site for a doctor who also teaches health on social media.'),
    (CS_BY['cs-thudakkam-website'], 'Thudakkam Matrimony', 'Website, Kerala', 'A matrimony site where safety comes before features.'),
    (CS_BY['cs-brandvo-website'], 'Brandvo Digital', 'Website, Payyanur', 'An agency site with a page for each service and town.'),
    (CS_BY['cs-content-planning'], 'The District and WrapShap', 'Reel planning, Pakistan', 'Making a desk and a screen protector worth watching.')))
_testi = ('<section class="block"><div class="sec-head"><h2>In their words</h2></div><div class="testi">'
          + ''.join(f'<figure><blockquote>{t["quote"]}</blockquote><figcaption><b>{t["name"]}</b><span>{t["role"]}</span>' + (f'<a class="v link" href="{t["link"]}" target="_blank" rel="noopener">LinkedIn</a>' if t.get('link') else '') + '</figcaption></figure>' for t in PROFILE.TESTIMONIALS)
          + '</div></section>') if PROFILE.TESTIMONIALS else ''
_slots = max(0, PROFILE.TESTIMONIAL_PLACEHOLDERS - len(PROFILE.TESTIMONIALS)) if PROFILE.TESTIMONIALS or PROFILE.TESTIMONIAL_PLACEHOLDERS else 0
_testi_home = ('<section class="block" id="testimonials"><div class="sec-head"><h2>What clients say</h2><p>'
    + ('' if PROFILE.TESTIMONIALS else 'I’m collecting written feedback from people I’ve worked with. Nothing goes here until they’ve approved it.') + '</p></div><div class="testi">'
    + ''.join(f'<figure><blockquote>{t["quote"]}</blockquote><figcaption><b>{t["name"]}</b><span>{t["role"]}</span>' + (f'<a class="v link" href="{t["link"]}" target="_blank" rel="noopener">LinkedIn</a>' if t.get('link') else '') + '</figcaption></figure>' for t in PROFILE.TESTIMONIALS)
    + '<div class="t-slot"><b>Client testimonial to be added</b><span>Name, role and company</span></div>' * _slots + '</div>'
    + '<div class="verify"><p><b>Until then, check the work yourself</b></p><ul><li><a class="link" href="{{tws-archive}}" target="_blank" rel="noopener">The 3.21M follower page, saved by the Internet Archive</a></li>'
      '<li><a class="link" href="https://drsarahashemi.com/" target="_blank" rel="noopener">drsarahashemi.com, a site I made</a></li><li><a class="link" href="@cs-zee-real-estate">Reels I scripted, on Instagram</a></li></ul></div></section>') if PROFILE.TESTIMONIALS or _slots else ''
_T0, _T1 = 2011, 2027
def _bar(a, b): return f'<i style="left:{(a - _T0) / (_T1 - _T0) * 100:.2f}%;width:{(b - a) / (_T1 - _T0) * 100:.2f}%"></i>'
_timeline = ('<div class="tl"><div class="tl-ax" aria-hidden="true">' + ''.join(f'<span style="left:{(y - _T0) / (_T1 - _T0) * 100:.2f}%">{y}</span>' for y in (2011, 2014, 2017, 2020, 2023, 2026)) + '</div><ul>'
    + ''.join(f'<li class="{k}"><a href="@{pid}"><span class="tl-l"><b>{n}</b><small>{d}</small></span><span class="tl-t" aria-hidden="true">{"".join(_bar(*x) for x in (a if isinstance(a, list) else [(a, b)]))}</span></a></li>' for n, d, a, b, k, pid in PROFILE.TIMELINE)
    + '</ul></div>')
def _phr(*names): return ''.join('<span class="ph-in">{{photo:%s|lazy}}</span>' % n for n in names)
_home_cases = (
    _feature('cs-unicorn-bakes', '<a class="uni-mo" href="@cs-unicorn-bakes" aria-label="Unicorn Bakes case study">' + _phr('unicorn-2024-04-anniversary', 'unicorn-shop-front', 'unicorn-2023-08-dream-onam', 'unicorn-2023-11-lunch-box', 'unicorn-2023-08-zomato') + '</a>', 'uni')
    + _feature('cs-zee-real-estate', '{{zee-reels}}', 'side', 'Zee Real Estate and Modus D3', '<p>These are three of the reels I scripted. There are more.</p>')
    + _feature('cs-theworldstories', '{{tws-chart-short}}', 'tws bleed on-dark')
    + _feature('cs-consultancy', FUNNEL, 'cons', 'A business consultancy in Dubai')
    + _feature('cs-dr-sara', '<a class="sara-v" href="@cs-dr-sara" aria-label="Dr. Sara Hashemi case study"><span class="ph-in">{{photo:site-dr-sara|lazy}}</span><span class="ph-in phone">{{photo:site-dr-sara-mobile|lazy}}</span></a>', 'side flip'))
_picks = ''.join(f'<label><input type="checkbox" name="services[]" value="{v}"><span>{v}</span></label>' for v in ('Meta Ads', 'Google Ads', 'Lead generation', 'Social media marketing', 'Content and scripts', 'Influencer marketing', 'SEO', 'Website or landing page', 'Consulting', 'Not sure yet'))
GENERATED = {
    'home-cases': _home_cases, 'svc-groups': _svc_groups, 'svc-jump': _svc_jump, 'testimonials-home': _testi_home, 'timeline': _timeline,
    'ind-list': _ind_list(), 'glance': _glance, 'jobs': _jobs, 'cv-rows': _cv_rows, 'svc-list': _svc_list, 'svc-full': _svc_full, 'home-list': _home_list, 'testimonials': _testi, 'picks': _picks,
    'zee-reels': _reels(['reel-zee-20-70-plan', 'reel-zee-sharjah-villa', 'reel-zee-golden-visa']),
    'skills': '<div class="skill-list">' + ''.join(f'<div><h3>{n}</h3><p>{d}</p></div>' for _, n, d in PROFILE.SKILLS) + '</div>',
    'edu-items': '<div class="edu-items">' + ''.join(f'<div class="edu-item"><h3>{n}</h3><p class="muted">{w}, {y}</p></div>' for n, w, y in PROFILE.EDUCATION) + '</div>',
    'certs': f'<div class="areas"><span class="label">Certifications</span><p>{_cert_rows}</p></div>' if _cert_rows else '',
    'hire-cases': ''.join(_cs_card(CS_BY[c]) for c in ('cs-zee-real-estate', 'cs-consultancy', 'cs-unicorn-bakes')),
}
GENERATED['home-blog'] = _a_list(list(reversed(POSTS))[:3])   # three newest
for _k, _v in GENERATED.items(): raw = raw.replace('{{%s}}' % _k, _v)
raw = raw.replace('\n<!--PAGE:thanks-->', _gen + '\n<!--PAGE:thanks-->', 1)
raw = (raw.replace('{{tws-chart-short}}', _tws_chart(False)).replace('{{tws-chart}}', _tws_chart()).replace('{{tws-archive}}', TWS_ARCHIVE).replace('{{tws-path}}', TWS_PATH)
       .replace('{{wa-business}}', _wa_link('Hi Abhishek, I found your website and would like to discuss marketing for my business.').replace('&', '&amp;'))
       .replace('{{wa-career}}', _wa_link('Hi Abhishek, I saw your website and would like to talk about a job opportunity.')))

P = {
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'arrowur':'<path d="M7 17L17 7M9 7h8v8"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'megaphone':'<path d="M3 11v2a1 1 0 001 1h2l5 4V6L6 10H4a1 1 0 00-1 1z"/><path d="M15 9a4 4 0 010 6M18 6a8 8 0 010 12"/>',
 'search':'<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 'code':'<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
 'target':'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/>',
 'pen':'<path d="M4 20l4-1 11-11-3-3L5 16l-1 4z"/><path d="M14 6l3 3"/>',
 'cal':'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 'playf':'<path d="M8 5l11 7-11 7z"/>',
 'play':'<rect x="3" y="6" width="18" height="12" rx="3"/><path d="M10 9.5v5l4.5-2.5z"/>',
 'cake':'<path d="M4 20h16v-7a2 2 0 00-2-2H6a2 2 0 00-2 2v7z"/><path d="M4 15c2 1.5 4 1.5 6 0s4-1.5 6 0 3 1 4 0M12 11V7"/>',
 'cap':'<path d="M2 9l10-5 10 5-10 5-10-5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'device':'<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
 'building':'<path d="M4 21V5l8-2v18M12 9h8v12M8 8v.01M8 12v.01M8 16v.01M16 13v.01M16 17v.01M2 21h20"/>',
 'grid':'<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',
 'bolt':'<path d="M13 3L5 14h6l-1 7 8-11h-6l1-7z"/>',
 'chart':'<path d="M5 20v-8M11 20V5M17 20v-5M3 20h18"/>',
 'video':'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>',
 'funnel':'<path d="M3 5h18l-7 8v6l-4 2v-8z"/>',
 'sliders':'<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 'star':'<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
 'share':'<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/>',
 'team':'<circle cx="12" cy="7" r="3"/><circle cx="5" cy="10" r="2"/><circle cx="19" cy="10" r="2"/><path d="M7 20a5 5 0 0110 0M2 19a3.5 3.5 0 015-3M22 19a3.5 3.5 0 00-5-3"/>',
 'check':'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'chat':'<path d="M4 5h16v11H9l-5 4z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/>',
 'users':'<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0112 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0121 19"/>',
}
BRANDMARK = open(os.path.join(SRC, 'brand', 'inline.svg'), encoding='utf-8').read()
import base64 as _b64w
WA_SPA = 'data:image/svg+xml;base64,' + _b64w.b64encode(open(os.path.join(SRC, 'brand', 'wa-glyph-white.svg'), 'rb').read()).decode()
def icons(s):
    s = s.replace('{{brandmark}}', BRANDMARK)
    return re.sub(r'\{\{i:(\w+)\}\}', lambda m: f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{P[m.group(1)]}</svg>', s)

def grab(tag, name):
    m = re.search(rf'<!--{tag}:{name}-->(.*?)<!--/(?:PAGE|PART)-->', raw, re.S)
    return m.group(1)
header = re.search(r'<!--HEADER-->(.*?)<!--/HEADER-->', raw, re.S).group(1)
footer = re.search(r'<!--FOOTER-->(.*?)<!--/FOOTER-->', raw, re.S).group(1)
parts = {k: grab('PART', k) for k in re.findall(r'<!--PART:([\w-]+)-->', raw)}
pages = (['home', 'about', 'services'] + [s['id'] for s in SERVICE_PAGES] + ['case-studies'] + [c['id'] for c in CASE_STUDIES] +
         ['industries'] + [d['id'] for d in INDUSTRIES] + ['clients', 'hire', 'contact', 'kerala', 'kannur', 'payyanur', 'kozhikode', 'freelance-dubai', 'blog'] + [p['id'] for p in POSTS])
FILE_NAMES = {'home': 'index', 'hire': 'hire-me', **{d['id']: d['slug'] for d in INDUSTRIES}, 'kerala': 'digital-marketing-expert-kerala', 'kannur': 'digital-marketing-kannur', 'payyanur': 'digital-marketing-payyanur', 'kozhikode': 'digital-marketing-kozhikode',
              'freelance-dubai': 'freelance-digital-marketer-dubai', 'blog': 'blog', **{p['id']: p['slug'] for p in POSTS},
              **{s['id']: s['slug'] for s in SERVICE_PAGES}, **{c['id']: c['slug'] for c in CASE_STUDIES}}
# Main-menu item highlighted on each page (sub-pages light up their section)
NAV_KEY = {'clients': 'work', 'freelance-dubai': 'services', **{s['id']: 'services' for s in SERVICE_PAGES}, 'industries': 'services', **{d['id']: 'services' for d in INDUSTRIES}, 'case-studies': 'work', **{c['id']: 'work' for c in CASE_STUDIES}, **{p['id']: 'blog' for p in POSTS}}

def fill(s):
    for _ in range(2):
        for k, v in parts.items():
            s = s.replace('{{%s}}' % k, v)
    return icons(s)

import base64, struct
def imgsize(path):
    """(width, height) of a PNG, JPEG or WebP file, standard library only. Used for width/height attributes (prevents layout shift)."""
    d = open(path, 'rb').read()
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', d[16:24])
    if d[:4] == b'RIFF' and d[8:12] == b'WEBP':
        k = d[12:16]
        if k == b'VP8X':
            return 1 + int.from_bytes(d[24:27], 'little'), 1 + int.from_bytes(d[27:30], 'little')
        if k == b'VP8L':
            b = int.from_bytes(d[21:25], 'little'); return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        return struct.unpack('<HH', d[26:30])[0] & 0x3FFF, struct.unpack('<HH', d[26:30])[1] & 0x3FFF
    i = 2
    while i < len(d):
        if d[i] != 0xFF: i += 1; continue
        mk = d[i + 1]; ln = struct.unpack('>H', d[i + 2:i + 4])[0]
        if mk in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            h, w = struct.unpack('>HH', d[i + 5:i + 9]); return w, h
        i += 2 + ln
    raise ValueError(path)

LOGO_DIR = os.path.join(SRC, 'logos')
LOGO_NAMES = {'saj-realty': 'SAJ Realty', 'wrapshap': 'WrapShap', 'ruyah-by-naas': 'Ruyah by Naas', 'k1-kitchen-gallery': 'K1 Kitchen Gallery',
              'land4sale-payyanur': 'Land4Sale Payyanur', 'modus-d3': 'Modus D3', 'the-district': 'The District', 'auto-jota': 'Auto Jota',
              'brandvo-digital': 'Brandvo Digital', 'zee-real-estate': 'Zee Real Estate', 'unicorn-bakes': 'Unicorn Bakes', 'ethra': 'Ethra'}
# How each logo is turned into one dark ink on a light ground (CSS filters; the files stay untouched):
# ink = flat silhouette, neg = made for dark grounds, so inverted, pos = greys of the original colours
LOGO_TONE = {'zee-real-estate': 'neg', 'modus-d3': 'pos', 'unicorn-bakes': 'pos tall', 'wrapshap': 'pos dim', 'ruyah-by-naas': 'ink tall', 'saj-realty': 'ink tall', 'land4sale-payyanur': 'ink'}
def logos(s, mode):
    def rep(m):
        slug = m.group(1); alt = LOGO_NAMES.get(slug, slug.replace('-', ' ').title()) + ' logo'
        f = os.path.join(LOGO_DIR, slug + '.png'); w, h = imgsize(f)
        if mode == 'spa':
            src = 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
        else:
            src = '/img/logos/%s.png' % slug
        return '<img class="lg %s" src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">' % (LOGO_TONE.get(slug, 'ink'), src, alt, w, h)
    return re.sub(r'\{\{logo:([\w-]+)\}\}', rep, s)

PHOTO_DIR = os.path.join(SRC, 'photos')
MIME = {'.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp'}
HERO_SRCSET = '/img/abhishek-bw-400.webp 400w, /img/abhishek-bw.webp 571w'
HERO_SIZES = '(max-width: 760px) 60vw, (max-width: 1020px) 50vw, 400px'
def photos(s, mode):
    def rep(m):
        name = m.group(1)
        f = next(x for x in os.listdir(PHOTO_DIR) if x.startswith(name + '.'))
        ext = os.path.splitext(f)[1]
        if mode == 'spa':
            src = 'data:%s;base64,%s' % (MIME[ext], base64.b64encode(open(os.path.join(PHOTO_DIR, f), 'rb').read()).decode())
        else:
            src = '/img/' + f
        alt = IMG[name][0] if name in IMG else 'Abhishek Prakash, digital marketing specialist in Dubai'
        w, h = imgsize(os.path.join(PHOTO_DIR, f))
        extra = ' fetchpriority="high"' if name == 'abhishek-bw' else ' decoding="async"'
        if m.group(2): extra += ' loading="lazy"'   # {{photo:name|lazy}} = below the fold
        if name == 'abhishek-bw' and mode != 'spa':   # portrait: smaller file for phones (performance, LCP)
            extra += ' srcset="%s" sizes="%s"' % (HERO_SRCSET, HERO_SIZES)
        elif mode != 'spa' and os.path.exists(os.path.join(PHOTO_DIR, 'sizes', name + '-480.webp')):
            # smaller copies from tools/make_sizes.py. Lazy images take their size from the layout (sizes=auto), older browsers use the rough guess
            sizes = ('auto, ' if m.group(2) else '') + ('(max-width: 1020px) 30vw, 220px' if not m.group(2) else '(max-width: 760px) 92vw, 50vw')
            extra += ' srcset="/img/%s-480.webp 480w, %s %dw" sizes="%s"' % (name, src, w, sizes)
        return '<img src="%s" alt="%s" width="%d" height="%d"%s>' % (src, alt, w, h, extra)
    s = re.sub(r'\{\{photo:([\w-]+)(\|lazy)?\}\}', rep, s)
    return re.sub(r'\{\{src:([\w-]+)\}\}', lambda m: '#' if mode == 'spa' else '/img/' + m[1] + '.webp', s)   # link target of gallery images

def url_for(p):
    """Clean, root-relative URL for a page id. Matches the canonical URLs and the sitemap (Netlify serves about.html at /about)."""
    f = FILE_NAMES.get(p, p)
    return '/' if f == 'index' else '/' + f

def links(s, mode):
    s = photos(logos(s, mode), mode)
    s = s.replace('{{cv}}', 'href="%s/%s" download data-cv' % ('https://abhishekreally.com' if mode == 'spa' else '', PROFILE.CV_FILE))
    s = s.replace('{{waicon}}', '<img class="wa-ico" src="%s" alt="" width="18" height="18">' % (WA_SPA if mode == 'spa' else '/img/brand/wa-glyph-white.svg'))
    def rep(m):
        p = m.group(1)
        if p not in FILE_NAMES and p not in pages:
            raise SystemExit('Unknown page link @%s' % p)
        if mode == 'spa':
            return f'href="#{p}"'
        return 'href="%s%s"' % (url_for(p), m.group(2) or '')
    return re.sub(r'href="@([\w-]+)(#[\w-]+)?"', rep, s)

GA_ID = 'G-3WZ931YKTM'   # GA4 measurement ID (G-XXXXXXXXXX). Empty = no tracking tag.
# GA4: the gtag config is queued at once (so page views and events are never lost), but Google's ~150 KB library is
# fetched only after the page has loaded and gone idle, or on the visitor's first scroll/tap/key, whichever comes first.
# This keeps the third-party script off the critical path (faster first paint and LCP, less main-thread blocking on phones).
GA_TAG = (f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}",{{"anonymize_ip":true}});'
          f'(function(w,d){{var done=0;function go(){{if(done)return;done=1;var s=d.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id={GA_ID}";d.head.appendChild(s)}}'
          f'w.addEventListener("load",function(){{w.requestIdleCallback?requestIdleCallback(go,{{timeout:2000}}):setTimeout(go,200)}});'
          f'["scroll","pointerdown","keydown","touchstart"].forEach(function(e){{w.addEventListener(e,go,{{once:true,passive:true}})}})}})(window,document);</script>' if GA_ID else '')
# Fonts are self-hosted (src/fonts, SIL Open Font License): Newsreader in its large optical size for headings, numbers and quotes,
# Archivo (variable) for everything else. Latin only; the site is in English. Archivo Display is kept for the CV.
_LATIN = 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'
FONT_FACE = ''.join("@font-face{font-family:'%s';font-style:%s;font-weight:%s;font-display:swap;src:url(/fonts/%s.woff2) format('woff2');unicode-range:%s}" % (fam, st, wg, f, _LATIN) for fam, st, wg, f in (
    ('Newsreader Display', 'normal', '430', 'newsreader-display-latin'), ('Archivo', 'normal', '400 700', 'archivo-latin')))
FONT_HOSTED = ''.join(f'<link rel="preload" as="font" type="font/woff2" href="/fonts/{f}.woff2" crossorigin>' for f in ('newsreader-display-latin', 'archivo-latin'))
# The single-file preview loads the same families from Google Fonts
_FONT_URL = 'https://fonts.googleapis.com/css2?family=Archivo:wght@400..700&family=Newsreader:opsz,wght@72,430&display=swap'
FONT = f'<link rel="stylesheet" href="{_FONT_URL}">'

def minify_css(c):
    """Safe CSS minifier: drops comments and layout whitespace, keeps every rule (styles.css relies on rule order)."""
    c = re.sub(r'/\*.*?\*/', '', c, flags=re.S)
    c = re.sub(r'\s+', ' ', c)
    c = re.sub(r'\s*([{};,>])\s*', r'\1', c)      # spaces around these never matter in this stylesheet (no '+' or '~' touched: calc() needs them)
    c = c.replace(';}', '}')
    return c.strip()

import hashlib as _hl
def fingerprint(name, data):
    """assets/name.<hash>.ext: a new file name whenever the content changes, so browsers can cache it for a year."""
    stem, ext = os.path.splitext(name)
    return 'assets/%s.%s%s' % (stem, _hl.sha256(data.encode()).hexdigest()[:10], ext)
DESC = 'Abhishek Prakash, Dubai-based digital marketing specialist with 5+ years across India and the UAE: Meta Ads, performance marketing and content.'
os.makedirs(OUT, exist_ok=True)

# ---- artifact: one file, hash-routed pages ----
TITLES = {'thanks': 'Thank you | Abhishek Prakash', 'notfound': 'Page not found | Abhishek Prakash',
  'home': 'Digital Marketing Specialist in Dubai | Abhishek Prakash',
  'hire': 'Hire a Digital Marketing Executive in Dubai | Abhishek Prakash',
  'industries': 'Marketing by Industry in Dubai | Abhishek Prakash',
  'about': 'About Abhishek Prakash, Digital Marketing Strategist, Dubai',
  'services': 'Digital Marketing Services in Dubai | Abhishek Prakash',
  'clients': 'Clients & Brands | Abhishek Prakash, Digital Marketer Dubai',
  'kannur': 'Digital Marketing Specialist in Kannur | Abhishek Prakash',
  'kozhikode': 'Digital Marketing Strategist in Kozhikode & Calicut',
  'blog': 'Digital Marketing Blog | Abhishek Prakash',
  'contact': 'Contact Abhishek Prakash | Digital Marketing Specialist, Dubai'}
DESCS = {
  'home': 'Abhishek Prakash, digital marketing specialist in Dubai: performance marketing, SEO, content and lead generation. Open to full-time roles and freelance work.',
  'hire': 'Digital marketing specialist and executive in Dubai, open to full-time roles. See experience, skills and education, download the CV or arrange an interview.',
  'industries': 'How Abhishek Prakash markets Dubai real estate companies, restaurants and cafés, beauty salons, online stores and small businesses, with real examples.',
  'about': 'Abhishek Prakash built a 3.2M-follower travel page, then learned to sell with it. His story from creator in Kerala to digital marketer in Dubai.',
  'services': 'Digital marketing services in Dubai from a freelance specialist: Meta Ads, performance marketing, lead generation, Google Ads, SEO, social media and content.',
  'clients': 'The brands Abhishek Prakash has worked with in Dubai, Kerala and beyond, and his part in each: marketing he ran, in-house work, websites and content.',
  'kannur': 'Digital marketing specialist for Kannur businesses: Meta Ads, social media, SEO and lead generation. Payyanur brands grown since 2020. Case studies and FAQs.',
  'kozhikode': 'Digital marketing strategist for Kozhikode (Calicut) businesses: Meta Ads, social media, content, SEO and lead generation, with 5+ years across Kerala and UAE.',
  'contact': 'Contact Abhishek Prakash in Dubai about a full-time marketing role or a freelance project. Separate forms for recruiters and businesses, plus WhatsApp.',
}
DESCS['blog'] = 'Practical digital marketing guides on Meta Ads, SEO, social media and local marketing for businesses in Dubai, Kannur, Kozhikode and across Kerala.'
for _p in POSTS + SERVICE_PAGES + CASE_STUDIES + INDUSTRIES:
    TITLES[_p['id']] = _p['seo_title']
    DESCS[_p['id']] = _p['desc']
TITLES['kerala'] = 'Digital Marketing Expert in Kerala | Abhishek Prakash'
DESCS['kerala'] = 'Digital marketing anywhere in Kerala: Meta Ads, social media, content and lead generation, from a strategist with Kannur roots and Dubai experience.'
TITLES['freelance-dubai'] = 'Hire a Freelance Digital Marketer in Dubai | Abhishek'
DESCS['freelance-dubai'] = 'How hiring a freelance digital marketer in Dubai works: services, pricing models, the first 90 days, freelancer vs agency, and the questions to ask.'
TITLES['payyanur'] = 'Digital Marketer in Payyanur, Kannur | Abhishek Prakash'
DESCS['payyanur'] = 'Digital marketer for Payyanur businesses: Meta Ads, Instagram, content and lead generation. Worked with Unicorn Bakes, Brandvo Digital and Land4Sale Payyanur.'
TITLES['case-studies'] = 'Digital Marketing Portfolio & Case Studies | Abhishek'
DESCS['case-studies'] = 'Digital marketing case studies by Abhishek Prakash: Unicorn Bakes, @TheWorldStories, a business consultancy, Zee Real Estate, Dr. Sara Hashemi and four websites.'

body = ''.join(f'<div data-page="{p}" data-title="{TITLES.get(p, "Abhishek Prakash")}">{fill(grab("PAGE", p))}</div>' for p in pages)
import base64 as _b64
SPA_ICON = '<link rel="icon" href="data:image/svg+xml;base64,' + _b64.b64encode(open(os.path.join(SRC, 'brand', 'mark.svg'), 'rb').read()).decode() + '">'
spa = f'''<title>Abhishek Prakash</title>
<script>document.documentElement.classList.add('rv-js')</script>
{SPA_ICON}
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{DESC}">
{FONT}
<style>{css}</style>
{links(fill(header), 'spa')}
<div class="wrap"><div class="frame">
{links(body, 'spa')}
{links(fill(footer), 'spa')}
<script>document.body.setAttribute('data-mode','spa');</script>
<script>{js}</script>
'''
open(os.path.join(OUT, 'abhishek-really.html'), 'w', encoding='utf-8').write(spa)

# ---- hosted: real multi-page site ----
H = os.path.join(OUT, 'abhishek-really-site')
shutil.rmtree(H, ignore_errors=True); os.makedirs(H)
CSS_INLINE = minify_css(FONT_FACE + css)       # inlined in every page: no render-blocking stylesheet request
open(os.path.join(H, 'styles.css'), 'w', encoding='utf-8').write(CSS_INLINE)   # kept for anything that still links it
open(os.path.join(H, 'main.js'), 'w', encoding='utf-8').write(js)
JS_FILE = fingerprint('main.js', js)
os.makedirs(os.path.join(H, 'assets'))
open(os.path.join(H, JS_FILE), 'w', encoding='utf-8').write(js)
shutil.copytree(os.path.join(SRC, 'fonts'), os.path.join(H, 'fonts'), ignore=shutil.ignore_patterns('archivo-display*'))   # Archivo Display is only for the CV
os.makedirs(os.path.join(H, 'img', 'logos'))
for f in os.listdir(os.path.join(PHOTO_DIR, 'sizes')):
    shutil.copy(os.path.join(PHOTO_DIR, 'sizes', f), os.path.join(H, 'img', f))
for f in (x for x in os.listdir(PHOTO_DIR) if x != 'sizes'):
    shutil.copy(os.path.join(PHOTO_DIR, f), os.path.join(H, 'img', f))
for f in os.listdir(LOGO_DIR):
    shutil.copy(os.path.join(LOGO_DIR, f), os.path.join(H, 'img', 'logos', f))

FORM_SUBJECT = {'career-enquiry': 'Career enquiry from abhishekreally.com', 'freelance-enquiry': 'Freelance enquiry from abhishekreally.com'}
def netlify_forms(s):
    """Turn <form data-form="name"> into a Netlify form: works without JavaScript (posts to /thanks), main.js upgrades it to an inline message.
    'subject' sets the subject line of the notification email, 'page' records where the visitor came from."""
    return re.sub(r'<form class="form" data-form="([\w-]+)" novalidate>', lambda m: (
        f'<form class="form" data-form="{m[1]}" name="{m[1]}" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">'
        f'<input type="hidden" name="form-name" value="{m[1]}"><input type="hidden" name="subject" value="{FORM_SUBJECT[m[1]]}"><input type="hidden" name="page" value="">'
        f'<p hidden><label>Leave this empty: <input name="bot-field"></label></p>'), s)

# ---- structured data (JSON-LD) for search engines ----
import json as _json, html as _html
_faq = re.findall(r'<summary>(.*?)<span class="pm"></span></summary><div class="ans">(.*?)</div>', parts['faq'], re.S)
_faq = [(_html.unescape(re.sub('<[^>]+>', '', q)).strip(), _html.unescape(re.sub('<[^>]+>', '', a)).strip()) for q, a in _faq]
PERSON = {"@type": "Person", "@id": "https://abhishekreally.com/#person", "name": "Abhishek Prakash",
  "jobTitle": "Digital Marketing Specialist", "description": "Dubai-based digital marketing specialist, performance marketer and content strategist with 5+ years of experience across India and the UAE.",
  "url": "https://abhishekreally.com/", "image": {"@type": "ImageObject", "url": "https://abhishekreally.com/img/abhishek-headshot.webp", "width": 579, "height": 640},
  "alumniOf": [{"@type": "EducationalOrganization", "name": "Digital Academy 360"}, {"@type": "CollegeOrUniversity", "name": "Kannur University"}], "knowsLanguage": ["en", "ml", "hi"], "nationality": {"@type": "Country", "name": "India"}, "email": "mailto:abhisheksayyy@gmail.com", "telephone": "+971588615423",
  "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
  "hasOccupation": {"@type": "Occupation", "name": "Digital Marketing Specialist", "occupationLocation": [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}],
                    "skills": "Meta Ads, performance marketing, lead generation, Google Ads, SEO, social media marketing, content strategy"},
  "sameAs": ["https://www.linkedin.com/in/prakashabhishek", "https://www.instagram.com/abhishekdigitalasia/", "https://g.page/r/Ccn8e79FhoryEBM"],
  "knowsAbout": ["Digital Marketing", "Performance Marketing", "Meta Ads", "Facebook Ads", "Instagram Ads", "Social Media Marketing", "Content Strategy", "Lead Generation", "Influencer Marketing", "Brand Positioning", "Video Content Direction", "Google Ads", "SEO", "Real Estate Marketing"]}
LLMS_INTRO = """# Abhishek Prakash

> Abhishek Prakash is a digital marketing specialist, performance marketer and content strategist with 5+ years of experience across India and the UAE. He is based in Dubai and works with businesses in Dubai, the UAE and across Kerala, India (including Payyanur, Kannur and Kozhikode). Website: https://abhishekreally.com

## Key facts

- Open to full-time digital marketing roles in Dubai and available for interviews there: https://abhishekreally.com/hire-me
- Also works as a freelance digital marketer (by project, monthly or as a consultant) for businesses in Dubai, the wider UAE and Kerala.
- Services: Meta Ads (Facebook and Instagram ads), performance marketing, Google Ads, SEO, social media marketing, content strategy and video scripts, influencer marketing, lead generation, website design and optimisation, Google Business Profile and local SEO, marketing consulting.
- Results: 10-15X return on ad spend on the Meta Ads campaigns he ran for Unicorn Bakes, a cake shop in Payyanur, Kerala (2020-2024), and 13X for a business consultancy in Dubai (2025-2026). These are campaign results for two businesses, not an average or a forecast. Has worked with 12+ brands in the UAE, India and Pakistan.
- Built @TheWorldStories, a travel page on Twitter he created in 2011 that grew to 3.2M+ followers without ads and was among the most-followed travel pages in its category in 2016 (archived: https://web.archive.org/web/20170726141138/twitter.com/theworldstories).
- Experience: Digital Marketing and Social Media Lead at Unicorn Bakes, Payyanur (2020-2024); digital marketing, Meta Ads and lead generation for a business consultancy in Dubai (2025-2026); Head of Marketing at Zee Real Estate and Modus D3, Dubai (Aug-Oct 2026).
- Clients include Zee Real Estate, Modus D3, Brandvo Digital, Ethra, SAJ Realty, Ruyah by Naas, Unicorn Bakes, K1 Kitchen Gallery, WrapShap, Auto Jota, The District and Land4Sale Payyanur.
- Education: Post Graduate Program in Digital Marketing, Digital Academy 360 (2023); Diploma in Digital Marketing, Practix, Kozhikode (2018); Bachelor of Business Management (BBM), Kannur University, 2014-2017.
- Google Business Profile: Abhishek Prakash | Digital Marketer in Payyanur (Edat, Payyanur, Kerala 670327): https://g.page/r/Ccn8e79FhoryEBM
- Contact: abhisheksayyy@gmail.com, +971 58 861 5423 (phone and WhatsApp), https://abhishekreally.com/contact
- Profiles: https://www.linkedin.com/in/prakashabhishek, https://www.instagram.com/abhishekdigitalasia/
"""
OG_V = '2027a'   # part of every share card's file name: /img is cached for a year, so change it whenever tools/make_og.js is run again
SITE_UPDATED = '2026-12-27'   # bump when page content changes (sitemap lastmod, article dateModified)
WEBSITE = {"@type": "WebSite", "@id": "https://abhishekreally.com/#website", "url": "https://abhishekreally.com/", "name": "Abhishek Prakash",
  "alternateName": "abhishekreally.com", "inLanguage": "en", "publisher": {"@id": "https://abhishekreally.com/#person"}}
def _ld(*nodes):
    nodes = [n for n in nodes if n]
    if not any(n.get("@type") == "WebSite" for n in nodes):
        nodes.append(WEBSITE)
    return '<script type="application/ld+json">' + _json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False) + '</script>'
def _crumbs(*items):
    trail = [("Home", "https://abhishekreally.com/")] + list(items)
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trail)]}
FAQNODE = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq]}
# Dubai service pages (not the Kannur ones) as an ItemList that links each Service to its page
SERVICES = [(s_['name'], 'https://abhishekreally.com/' + s_['slug']) for s_ in SERVICE_PAGES if not s_.get('kannur')]
SERVNODE = {"@type": "ItemList", "@id": "https://abhishekreally.com/services#list", "name": "Digital marketing services in Dubai", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": n, "serviceType": n, "url": u, "provider": {"@id": "https://abhishekreally.com/#person"}, "areaServed": [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}, {"@type": "State", "name": "Kerala"}]}} for i, (n, u) in enumerate(SERVICES)]}
CATALOG = {"@type": "OfferCatalog", "@id": "https://abhishekreally.com/services#catalog", "name": "Digital marketing services", "url": "https://abhishekreally.com/services", "itemListElement": [
    {"@type": "OfferCatalog", "name": g[1], "url": "https://abhishekreally.com/services#" + g[0], "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": SVC_BY[i]['name'], "url": "https://abhishekreally.com/" + SVC_BY[i]['slug']}} for i in g[4]]} for g in SERVICE_GROUPS]}
BUSINESS = {"@type": "ProfessionalService", "@id": "https://abhishekreally.com/#business", "name": "Abhishek Prakash | Digital Marketer in Payyanur",
  "description": "Freelance digital marketing: Meta Ads, Google Ads, SEO, social media, content strategy and lead generation for businesses in Kerala and Dubai.",
  "url": "https://abhishekreally.com/digital-marketing-payyanur", "telephone": "+971588615423", "email": "abhisheksayyy@gmail.com",
  "image": "https://abhishekreally.com/img/brand/logo-mark-1024.png", "logo": "https://abhishekreally.com/img/brand/logo-mark-1024.png",
  "address": {"@type": "PostalAddress", "streetAddress": "Edat", "addressLocality": "Payyanur", "addressRegion": "Kerala", "postalCode": "670327", "addressCountry": "IN"},
  "hasMap": "https://g.page/r/Ccn8e79FhoryEBM", "sameAs": ["https://g.page/r/Ccn8e79FhoryEBM"], "founder": {"@id": "https://abhishekreally.com/#person"}, "hasOfferCatalog": {"@id": "https://abhishekreally.com/services#catalog"},
  "areaServed": [{"@type": "City", "name": n} for n in ["Payyanur", "Kannur", "Kozhikode", "Kasaragod"]] + [{"@type": "State", "name": "Kerala"}, {"@type": "City", "name": "Dubai"}],
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "19:00"}]}
LD = {
  'home': _ld(WEBSITE, PERSON, BUSINESS, SERVNODE),
  'about': _ld({"@type": "ProfilePage", "url": "https://abhishekreally.com/about", "name": "About Abhishek Prakash", "mainEntity": {"@id": "https://abhishekreally.com/#person"}, "dateModified": SITE_UPDATED},
               PERSON, _crumbs(("About", "https://abhishekreally.com/about"))),
  'services': _ld(PERSON, SERVNODE, CATALOG, FAQNODE, _crumbs(("Services", "https://abhishekreally.com/services"))),
  'contact': _ld({"@type": "ContactPage", "url": "https://abhishekreally.com/contact", "name": "Contact Abhishek Prakash", "about": {"@id": "https://abhishekreally.com/#person"}},
                 PERSON, _crumbs(("Contact", "https://abhishekreally.com/contact"))),
  'clients': _ld({"@type": "CollectionPage", "url": "https://abhishekreally.com/clients", "name": "Clients and brands", "about": {"@id": "https://abhishekreally.com/#person"}},
                 PERSON, _crumbs(("Clients", "https://abhishekreally.com/clients"))),
  'kannur': None,
}

_kp = grab('PAGE', 'kannur')
_kfaq = [(_html.unescape(re.sub('<[^>]+>', '', q)).strip(), _html.unescape(re.sub('<[^>]+>', '', a)).strip()) for q, a in re.findall(r'<summary>(.*?)<span class="pm"></span></summary><div class="ans">(.*?)</div>', _kp, re.S)]
LD['kannur'] = _ld(
  {"@type": "Service", "name": "Digital marketing in Kannur", "serviceType": "Digital Marketing", "provider": {"@id": "https://abhishekreally.com/#person"},
   "areaServed": [{"@type": "City", "name": n} for n in ["Kannur", "Payyanur", "Kozhikode"]] + [{"@type": "State", "name": "Kerala"}],
   "description": DESCS['kannur']},
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://abhishekreally.com/"}, {"@type": "ListItem", "position": 2, "name": "Digital Marketing in Kannur", "item": "https://abhishekreally.com/digital-marketing-kannur"}]},
  PERSON,
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _kfaq]})
_zp = grab('PAGE', 'kozhikode')
_zfaq = [(_html.unescape(re.sub('<[^>]+>', '', q)).strip(), _html.unescape(re.sub('<[^>]+>', '', a)).strip()) for q, a in re.findall(r'<summary>(.*?)<span class="pm"></span></summary><div class="ans">(.*?)</div>', _zp, re.S)]
LD['kozhikode'] = _ld(
  {"@type": "Service", "name": "Digital marketing in Kozhikode (Calicut)", "serviceType": "Digital Marketing", "provider": {"@id": "https://abhishekreally.com/#person"},
   "areaServed": [{"@type": "City", "name": "Kozhikode", "alternateName": "Calicut"}, {"@type": "State", "name": "Kerala"}], "description": DESCS['kozhikode']},
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://abhishekreally.com/"}, {"@type": "ListItem", "position": 2, "name": "Digital Marketing in Kozhikode", "item": "https://abhishekreally.com/digital-marketing-kozhikode"}]},
  PERSON,
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _zfaq]})
LD['blog'] = _ld({"@type": "Blog", "name": "Abhishek Prakash – Digital Marketing Blog", "url": "https://abhishekreally.com/blog", "author": {"@id": "https://abhishekreally.com/#person"},
  "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": "https://abhishekreally.com/" + p['slug']} for p in POSTS]}, PERSON,
  _crumbs(("Blog", "https://abhishekreally.com/blog")))
for _p in POSTS:
    _u = "https://abhishekreally.com/" + _p['slug']
    LD[_p['id']] = _ld({"@type": "BlogPosting", "headline": _p['title'], "description": _p['desc'], "datePublished": _p.get('date', DATE), "dateModified": SITE_UPDATED,
        "author": {"@type": "Person", "@id": "https://abhishekreally.com/#person", "name": "Abhishek Prakash", "url": "https://abhishekreally.com/about"}, "publisher": {"@id": "https://abhishekreally.com/#person"},
        "mainEntityOfPage": _u, "url": _u, "image": f"https://abhishekreally.com/img/og-home-{OG_V}.jpg", "articleSection": _p['category'], "inLanguage": "en"},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://abhishekreally.com/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://abhishekreally.com/blog"}, {"@type": "ListItem", "position": 3, "name": _p['title'], "item": _u}]},
      PERSON)
SITE = 'https://abhishekreally.com'
# ---- structured data for service pages, case studies, Kerala and freelance pages ----
def _strip(x): return _html.unescape(re.sub('<[^>]+>', '', x)).strip()
def _faqnode(items): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": _strip(q), "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in items]}
def _page_faq(pid): return re.findall(r'<summary>(.*?)<span class="pm"></span></summary><div class="ans">(.*?)</div>', grab('PAGE', pid), re.S)
AREAS = [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}, {"@type": "State", "name": "Kerala"}]
for _s in SERVICE_PAGES:
    _u = SITE + '/' + _s['slug']
    LD[_s['id']] = _ld({"@type": "Service", "name": _s['name'], "serviceType": _s['name'], "url": _u, "description": _s['desc'],
                        "provider": {"@id": "https://abhishekreally.com/#person"},
                        "areaServed": [{"@type": "City", "name": "Kannur"}, {"@type": "City", "name": "Payyanur"}, {"@type": "State", "name": "Kerala"}] if _s.get('kannur') else AREAS},
                       PERSON, _faqnode(_s['faq']),
                       _crumbs(("Digital marketing in Kannur", SITE + "/digital-marketing-kannur"), (_s['crumb'], _u)) if _s.get('kannur') else _crumbs(("Services", SITE + "/services"), (_s['crumb'], _u)))
LD['case-studies'] = _ld({"@type": "CollectionPage", "url": SITE + "/case-studies", "name": "Case studies", "about": {"@id": "https://abhishekreally.com/#person"},
    "hasPart": [{"@type": "Article", "headline": _strip(c['h1']), "url": SITE + '/' + c['slug']} for c in CASE_STUDIES]}, PERSON, _crumbs(("Case studies", SITE + "/case-studies")))
CS_PUBLISHED = {'cs-unicorn-bakes': '2026-11-16', 'cs-theworldstories': '2026-11-16', 'cs-zee-real-estate': '2026-11-16', 'cs-consultancy': '2026-12-25', 'cs-dr-sara': '2026-12-25',
                'cs-content-planning': '2026-12-25', 'cs-theglodoc': '2026-12-12', 'cs-brandvo-website': '2026-12-12', 'cs-thudakkam-website': '2026-12-12'}   # add a date for every new study
for _c in CASE_STUDIES:
    _u = SITE + '/' + _c['slug']
    LD[_c['id']] = _ld({"@type": "Article", "headline": _strip(_c['h1']), "description": _c['desc'], "url": _u, "mainEntityOfPage": _u,
                        "author": {"@type": "Person", "@id": "https://abhishekreally.com/#person", "name": "Abhishek Prakash", "url": SITE + "/about"},
                        "publisher": {"@id": "https://abhishekreally.com/#person"}, "datePublished": CS_PUBLISHED[_c['id']], "dateModified": SITE_UPDATED,
                        "image": SITE + ("/img/" + _c['thumb'] + ".webp" if _c.get('thumb') else f"/img/{_c['id']}-{OG_V}.jpg"),
                        "about": {"@type": "WebSite", "name": _c['name'], "url": _c['url']} if _c.get('url') else _c['name'], "inLanguage": "en"},
                       PERSON, _crumbs(("Case studies", SITE + "/case-studies"), (_c['crumb'], _u)))
LD['hire'] = _ld({"@type": "WebPage", "@id": SITE + "/hire-me", "url": SITE + "/hire-me", "name": TITLES['hire'], "description": DESCS['hire'], "about": {"@id": SITE + "/#person"}, "mainEntity": {"@id": SITE + "/#person"}},
    PERSON, _faqnode(_page_faq('hire')), _crumbs(("Hire me", SITE + "/hire-me")))
LD['industries'] = _ld({"@type": "CollectionPage", "url": SITE + "/industries", "name": "Marketing by industry in Dubai", "about": {"@id": SITE + "/#person"},
    "hasPart": [{"@type": "WebPage", "name": d['name'], "url": SITE + '/' + d['slug']} for d in INDUSTRIES]}, PERSON, _crumbs(("Industries", SITE + "/industries")))
for _d in INDUSTRIES:
    _u = SITE + '/' + _d['slug']
    LD[_d['id']] = _ld({"@type": "Service", "name": _d['name'], "serviceType": "Digital Marketing", "url": _u, "description": _d['desc'], "provider": {"@id": SITE + "/#person"},
                        "audience": {"@type": "BusinessAudience", "audienceType": _d['card']}, "areaServed": AREAS[:2]},
                       PERSON, _faqnode(_d['faq']), _crumbs(("Industries", SITE + "/industries"), (_d['crumb'], _u)))
LD['kerala'] = _ld({"@type": "Service", "name": "Digital marketing in Kerala", "serviceType": "Digital Marketing", "url": SITE + "/digital-marketing-expert-kerala",
    "provider": {"@id": "https://abhishekreally.com/#person"}, "areaServed": [{"@type": "State", "name": "Kerala"}] + [{"@type": "City", "name": n} for n in ["Kannur", "Kozhikode", "Kochi", "Thrissur", "Malappuram", "Thiruvananthapuram"]],
    "description": DESCS['kerala']}, PERSON, _faqnode(_page_faq('kerala')), _crumbs(("Digital marketing in Kerala", SITE + "/digital-marketing-expert-kerala")))
LD['payyanur'] = _ld({"@type": "Service", "name": "Digital marketing in Payyanur", "serviceType": "Digital Marketing", "url": SITE + "/digital-marketing-payyanur",
    "provider": {"@id": "https://abhishekreally.com/#person"}, "areaServed": [{"@type": "City", "name": n} for n in ["Payyanur", "Kannur", "Kasaragod"]] + [{"@type": "State", "name": "Kerala"}],
    "description": DESCS['payyanur']}, PERSON, BUSINESS, _faqnode(_page_faq('payyanur')), _crumbs(("Digital marketing in Kerala", SITE + "/digital-marketing-expert-kerala"), ("Payyanur", SITE + "/digital-marketing-payyanur")))
LD['freelance-dubai'] = _ld({"@type": "Service", "name": "Freelance digital marketing in Dubai", "serviceType": "Digital Marketing", "url": SITE + "/freelance-digital-marketer-dubai",
    "provider": {"@id": "https://abhishekreally.com/#person"}, "areaServed": [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}],
    "description": DESCS['freelance-dubai']}, PERSON, _faqnode(_page_faq('freelance-dubai')), _crumbs(("Freelance digital marketer in Dubai", SITE + "/freelance-digital-marketer-dubai")))
# Two journeys: someone who opens the career profile (or the career form) sees "Arrange an interview" in the header and the phone bar for the
# rest of the visit, everyone else "Discuss a project". Runs in the head so the right button is there at first paint. Nothing leaves the browser.
JOURNEY = ("(function(d,p){d.classList.add('rv-js');try{var s=sessionStorage;if(p.indexOf('/hire-me')===0||location.hash==='#career')s.journey='hire';"
           "else if(/^\\/(services|industries|freelance)/.test(p)||location.hash==='#project')s.journey='business';if(s.journey==='hire')d.classList.add('path-hire')}catch(e){}})(document.documentElement,location.pathname)")
FAVICON = '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon-96.png" sizes="96x96" type="image/png"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#fbfbf9">'
OG_CARD = {'hire': 'og-hire', 'services': 'og-services', **{c['id']: c['id'] for c in CASE_STUDIES}}   # share picture per page (src/brand/og/, tools/make_og.js); all others use og-home
CLASS_BAR = ' class="has-bar"'   # pages with the phone action bar (not the contact page, which is the form itself)
FILES = {'thanks': 'thanks', 'notfound': '404'}
POST_IDS = {x['id'] for x in POSTS}
POST_CAT = {x['id']: x['category'] for x in POSTS}
POST_DATE = {x['id']: x.get('date', DATE) for x in POSTS}
for p in pages + ['thanks', 'notfound']:
    fname = FILES.get(p, FILE_NAMES.get(p, p))
    canon = SITE + '/' + ('' if fname == 'index' else fname)
    _t, _d = _html.escape(TITLES[p]), _html.escape(DESCS.get(p, DESC))
    is_post = p in POST_IDS
    _og = OG_CARD.get(p, 'og-home')
    og = (f'<link rel="canonical" href="{canon}"><meta name="robots" content="index, follow, max-image-preview:large">'
          f'<meta property="og:type" content="{"article" if is_post else ("profile" if p == "about" else "website")}">'
          f'<meta property="og:title" content="{_t}"><meta property="og:description" content="{_d}"><meta property="og:locale" content="en_AE">'
          f'<meta property="og:site_name" content="Abhishek Prakash"><meta property="og:url" content="{canon}">'
          f'<meta property="og:image" content="{SITE}/img/{_og}-{OG_V}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
          f'<meta property="og:image:alt" content="{_t}">'
          f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{_t}"><meta name="twitter:description" content="{_d}">'
          f'<meta name="twitter:image" content="{SITE}/img/{_og}-{OG_V}.jpg"><meta name="author" content="Abhishek Prakash">')
    if is_post:
        og += (f'<meta property="article:published_time" content="{POST_DATE[p]}"><meta property="article:modified_time" content="{SITE_UPDATED}">'
               f'<meta property="article:author" content="{SITE}/about"><meta property="article:section" content="{POST_CAT[p]}">')
    if p == 'about':
        og += '<meta property="profile:first_name" content="Abhishek"><meta property="profile:last_name" content="Prakash">'
    if p in ('home', 'about', 'hire'):
        og += f'<link rel="preload" as="image" href="/img/abhishek-bw.webp" imagesrcset="{HERO_SRCSET}" imagesizes="{HERO_SIZES}" fetchpriority="high">'
    if p in ('thanks', 'notfound'):
        og = '<meta name="robots" content="noindex">'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLES[p]}</title>
<script>{JOURNEY}</script>
{GA_TAG}
<meta name="description" content="{DESCS.get(p, DESC)}">
{FONT_HOSTED}
<style>{CSS_INLINE}</style>
{FAVICON}
{og}
{LD.get(p, "")}
</head>
<body data-current="{NAV_KEY.get(p, p)}"{"" if p == "contact" else CLASS_BAR}>
{links(fill(header), 'mpa')}
<main class="wrap" id="main"><div class="frame">
{netlify_forms(links(fill(grab("PAGE", p)), 'mpa'))}
{links(fill(footer), 'mpa').replace('</div></div>\n<footer', '</div></main>\n<footer', 1)}
<script src="/{JS_FILE}" defer></script>
</body>
</html>
'''
    html = tidy_headings(html)
    os.makedirs(os.path.dirname(os.path.join(H, fname + '.html')), exist_ok=True)
    open(os.path.join(H, fname + '.html'), 'w', encoding='utf-8').write(html)
for f in ['favicon.ico', 'favicon-32.png', 'favicon-48.png', 'favicon-96.png', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png']:
    shutil.copy(os.path.join(SRC, 'brand', f), os.path.join(H, f))
os.makedirs(os.path.join(H, 'img', 'brand'), exist_ok=True)
for f in ['mark.svg', 'mark-lime.svg', 'logo-mark-1024.png', 'wa-glyph-white.svg', 'wa-glyph-green.svg']:
    shutil.copy(os.path.join(SRC, 'brand', f), os.path.join(H, 'img', 'brand', f))
shutil.copy(os.path.join(SRC, 'cv', PROFILE.CV_FILE), os.path.join(H, PROFILE.CV_FILE))
for f in os.listdir(os.path.join(SRC, 'brand', 'og')):
    shutil.copy(os.path.join(SRC, 'brand', 'og', f), os.path.join(H, 'img', f'{f[:-4]}-{OG_V}.jpg'))
for _old in ('og-image.jpg', 'og-image-2026-12.jpg', 'og-image-2026-12b.jpg'):  # old addresses, still used by past shares
    shutil.copy(os.path.join(SRC, 'brand', 'og', 'og-home.jpg'), os.path.join(H, 'img', _old))
open(os.path.join(H, 'site.webmanifest'), 'w', encoding='utf-8').write('{"name":"Abhishek Prakash","short_name":"Abhishek","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}],"theme_color":"#fbfbf9","background_color":"#fbfbf9","display":"standalone","start_url":"/"}')
shutil.copy(os.path.join(SRC, 'brand', 'mark.svg'), os.path.join(H, 'favicon.svg'))
open(os.path.join(H, 'netlify.toml'), 'w', encoding='utf-8').write('''[build]
  publish = "."

# Old WordPress URLs keep working (and keep their search ranking)
[[redirects]]
  from = "/about/"
  to = "/about.html"
  status = 301
[[redirects]]
  from = "/services/"
  to = "/services.html"
  status = 301
# /services and /case-studies are pages AND folders (services.html + services/meta-ads.html).
# Force the bare paths to the hub pages so Netlify never looks for a folder index.
[[redirects]]
  from = "/services"
  to = "/services.html"
  status = 200
  force = true
[[redirects]]
  from = "/case-studies"
  to = "/case-studies.html"
  status = 200
  force = true
[[redirects]]
  from = "/industries"
  to = "/industries.html"
  status = 200
  force = true
# old case study address, retired
[[redirects]]
  from = "/case-studies/fairmont"
  to = "/case-studies"
  status = 301
[[redirects]]
  from = "/case-studies/fairmont.html"
  to = "/case-studies"
  status = 301
[[redirects]]
  from = "/work"
  to = "/case-studies"
  status = 301
[[redirects]]
  from = "/work.html"
  to = "/clients.html"
  status = 301
[[redirects]]
  from = "/contact/"
  to = "/contact.html"
  status = 301

[[headers]]
  for = "/img/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
[[headers]]
  for = "/fonts/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
# assets/ file names carry a content hash (main.<hash>.js), so they can be cached for a year
[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    X-Frame-Options = "SAMEORIGIN"
    Referrer-Policy = "strict-origin-when-cross-origin"
''')
AI_BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User',
           'Google-Extended', 'Applebot', 'Applebot-Extended', 'Bingbot', 'Amazonbot', 'meta-externalagent', 'DuckAssistBot', 'MistralAI-User', 'CCBot']
open(os.path.join(H, 'robots.txt'), 'w', encoding='utf-8').write(
    '# Search engines and AI assistants are welcome to crawl and cite this site.\nUser-agent: *\nAllow: /\n\n'
    + ''.join(f'User-agent: {b}\n' for b in AI_BOTS) + 'Allow: /\n\nSitemap: https://abhishekreally.com/sitemap.xml\n')
# llms.txt: plain-language summary for AI assistants (llmstxt.org format)
_llms_pages = '\n'.join(f'- [{_html.unescape(TITLES.get(u, u)).split(" | ")[0]}]({SITE}{url_for(u)}): {_html.unescape(DESCS.get(u, ""))}' for u in pages if u in DESCS)
open(os.path.join(H, 'llms.txt'), 'w', encoding='utf-8').write(LLMS_INTRO + '\n## Pages\n\n' + _llms_pages + '\n')
open(os.path.join(H, 'sitemap.xml'), 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{url_for(u)}</loc><lastmod>{SITE_UPDATED}</lastmod></url>' for u in pages) + '</urlset>\n')
z = os.path.join(OUT, 'abhishek-really-netlify.zip')
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(H):
        for f in sorted(files):
            full = os.path.join(root, f)
            zf.write(full, os.path.relpath(full, H))
print('ok', os.path.getsize(os.path.join(OUT, 'abhishek-really.html')))
