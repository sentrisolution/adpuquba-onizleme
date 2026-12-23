#!/usr/bin/env python3
"""ADPU Quba filialı | statik ön izləmə generatoru.
İşə salmaq: python3 tools/build.py  (layihə qovluğundan)"""
import json, re, html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = 'https://adpuquba.edu.az/'
E = html.escape
import time
VER = str(int(time.time()))

# ---------- mətn təmizliyi (tire qaydası) ----------
def clean(t):
    t = t.replace('\u00a0', ' ').replace('\u200b', '')
    t = re.sub(r'(\d)\s*[–—]\s*(\d)', r'\1-\2', t)
    t = re.sub(r'\s+[–—]\s+', ', ', t)
    t = re.sub(r'[–—]', '-', t)
    t = re.sub(r'\s+-\s+', ', ', t)
    t = t.replace('pulsuz', 'ödənişsiz')
    return t.strip()

ARTS = json.load(open(os.path.join(ROOT, 'tools/articles.json'), encoding='utf-8'))
TITLE_FIX = {
    8: '“Fətəli” romanı və eyniadlı filmin təqdimatı keçirilib',
    9: 'Heydər Əliyev irsinə sevgi fəaliyyətimizdə yaşayır',
    17: '“Könüllük: Bir dəyər, Min töhfə” mövzusunda tədbir keçirilib',
}
for i, a in enumerate(ARTS, 1):
    a['n'] = i
    a['title'] = clean(TITLE_FIX.get(i, a['title']))
    a['paras'] = [clean(p) for p in a['paras']]
    a['url'] = 'xeber-%02d.html' % i
    a['excerpt'] = a['paras'][0] if a['paras'] else ''

# ---------- ikonlar ----------
ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
EXT = '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 2h6v6M10 2 3 9"/></svg>'
CHEV = '<svg viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m2 3.5 3 3 3-3"/></svg>'
FB = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3Z"/></svg>'
YT = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8ZM10 15V9l5.2 3L10 15Z"/></svg>'

FB_URL = 'https://www.facebook.com/profile.php?id=100057727866858'
YT_URL = 'https://www.youtube.com/@ADPUnunQubafilial'
PHONE = '+994 23 336 20 92'
PHONE_HREF = 'tel:+994233362092'
MAIL = 'adpu-quba@adpu.edu.az'
ADDR = 'Lütfi Zadə küçəsi 4, Quba'

def o(slug):
    return OLD + slug + '/'

# ---------- naviqasiya ----------
NAV = [
    ('Haqqımızda', 'haqqimizda', [
        ('Haqqımızda', 'haqqimizda.html'),
        ('Tarix', 'haqqimizda.html#tarix'),
        ('Təhsil', o('az%c9%99rbaycan-dovl%c9%99t-pedaqoji-universitetinin-quba-filialinda-t%c9%99hsil')),
        ('İxtisaslar', 'ixtisaslar.html'),
        ('Məzunlar üçün vakansiyalar', o('category/m%c9%99zunlar-ucun-vakansiyalar')),
        ('Məzun və tələbə sorğuları', o('category/m%c9%99zun-v%c9%99-t%c9%99l%c9%99b%c9%99l%c9%99rl%c9%99-keciril%c9%99n-sorgular')),
    ]),
    ('Struktur', 'struktur', [
        ('Direktorluq', 'struktur.html'),
        ('Tədris şöbəsi', o('t%c9%99dris-sob%c9%99si-2')),
        ('Maliyə şöbəsi', o('maliy%c9%99-sob%c9%99si')),
        ('İnsan resursları və kargüzarlıq', o('insan-resuslari-v%c9%99-karguzarliq-sob%c9%99si')),
        ('Keyfiyyətin təminatı şöbəsi', o('keyfiyy%c9%99tin-t%c9%99minati-sob%c9%99si-2')),
        ('İnformatika və kommunikasiya texnologiyaları', o('informatika-v%c9%99-kominikasiya-texnologiyalari-sob%c9%99si')),
        ('Kitabxana və elektron resurslar', o('kitabxana-v%c9%99-elektron-resuslar-sob%c9%99si')),
        ('Tələbə, məzunlarla iş və karyera', o('t%c9%99l%c9%99b%c9%99-m%c9%99zunlarla-is-v%c9%99-karyera-sob%c9%99si')),
        ('Beynəlxalq əlaqələr və strateji inkişaf', o('tebiet-elmleri-fakultesi')),
        ('İnzibati təsərrüfat şöbəsi', o('xidmetedici-heyet')),
    ]),
    ('Kafedralar', 'kafedralar', [
        ('Humanitar və təbiət elmləri fakültəsi', o('humanitar-v%c9%99-sosial-elml%c9%99r-fakult%c9%99si')),
        ('Filologiya kafedrası', o('filologiya-kafedrasi')),
        ('Humanitar elmlər kafedrası', o('pedaqoji-v%c9%99-ictimai-f%c9%99nl%c9%99r-kafedrasi')),
        ('Ümumi fənlər və təbiət elmləri kafedrası', o('riyaziyyat-v%c9%99-t%c9%99bi%c9%99t-elml%c9%99ri-fakult%c9%99si-2')),
    ]),
    ('Xəbərlər', 'xeberler', [
        ('Xəbərlər', 'xeberler.html'),
        ('Elanlar', o('category/elanlar')),
        ('Elmi konfranslar', o('elmi-konfranslar')),
        ('Tədbirlər', o('category/t%c9%99dbirl%c9%99r')),
        ('Qalereya', o('qalereya')),
    ]),
    ('Tələbə həyatı', 'telebe', [
        ('İctimai', o('category/ictimai')),
        ('Art klub', o('category/art-klub')),
        ('Kitab klub', o('category/kitab-klub')),
        ('Üz-üzə psixoloji klub', o('category/uz-uz%c9%99-psixaloji-klub')),
        ('Azad Nəbiyev adına “Bilgə ocağı”', o('category/azad-n%c9%99biyev-adina-bilg%c9%99-ocagi')),
        ('Həmkarlar təşkilatı', o('category/h%c9%99mkarlar-t%c9%99skilati')),
        ('TGT', o('category/tgt')),
        ('TEC', o('category/tec')),
        ('THT', o('category/tht')),
    ]),
    ('E-təhsil', 'etehsil', [
        ('Tədris qrafiki', o('category/t%c9%99dris-qrafiki')),
        ('İmtahan cədvəli', o('category/imtahan-c%c9%99dv%c9%99li')),
        ('Məsləhət cədvəli', o('category/m%c9%99sl%c9%99h%c9%99t-c%c9%99dv%c9%99li')),
        ('E-kitabxana', o('kitabxana')),
        ('ATİS', 'http://adpu.unibook.az/#/login'),
        ('E-ADPU', 'https://adpu.edu.az/az/'),
    ]),
    ('Əlaqə', 'elaqe', None),
]

def ext_attrs(href):
    return ' target="_blank" rel="noopener"' if href.startswith('http') else ''

def nav_html(cur):
    items = []
    for i, (label, key, sub) in enumerate(NAV):
        curc = ' is-current' if key == cur else ''
        if sub is None:
            items.append(f'<li class="nav__item"><a class="nav__link{curc}" href="elaqe.html">{label}</a></li>')
            continue
        wide = ' dd--wide' if len(sub) > 7 else ''
        right = ' nav__item--right' if i >= 4 else ''
        links = ''.join(f'<a href="{E(h)}"{ext_attrs(h)}>{E(t)}</a>' for t, h in sub)
        items.append(
            f'<li class="nav__item{right}"><button class="nav__link{curc}" type="button" aria-haspopup="true">{label}{CHEV}</button>'
            f'<div class="dd{wide}">{links}</div></li>')
    return '<nav class="nav" aria-label="Əsas menyu"><ul class="nav__list">' + ''.join(items) + '</ul></nav>'

def mnav_html():
    out = []
    for label, key, sub in NAV:
        if sub is None:
            out.append(f'<a class="mnav__single" href="elaqe.html">{label}</a>')
            continue
        links = ''.join(f'<a href="{E(h)}"{ext_attrs(h)}>{E(t)}</a>' for t, h in sub)
        out.append(f'<details><summary>{label}{CHEV}</summary><div>{links}</div></details>')
    return out

BRAND = ('<a class="brand" href="index.html" aria-label="ADPU Quba filialı, ana səhifə">'
         '<img class="brand__mark" src="assets/img/adpu-logo.png" alt="" width="52" height="52">'
         '<span class="brand__text"><span class="brand__name">Azərbaycan Dövlət Pedaqoji Universiteti</span>'
         '<span class="brand__sub">Quba filialı</span></span></a>')

def layout(title, body, cur='', desc=''):
    desc = desc or 'Azərbaycan Dövlət Pedaqoji Universitetinin Quba filialı: xəbərlər, ixtisaslar, struktur, tələbə resursları və əlaqə.'
    full = f'{title} | ADPU Quba filialı' if title else 'ADPU Quba filialı | Azərbaycan Dövlət Pedaqoji Universiteti'
    return f'''<!DOCTYPE html>
<html lang="az">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css?v={VER}">
</head>
<body>
<a class="skip" href="#main">Məzmuna keç</a>
<div class="topbar"><div class="wrap">
  <div class="topbar__info"><a href="{PHONE_HREF}">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a><span class="hide-s">{ADDR}</span></div>
  <div class="topbar__links"><a href="http://adpu.unibook.az/#/login" target="_blank" rel="noopener">ATİS {EXT}</a><a href="https://adpu.edu.az/az/" target="_blank" rel="noopener">E-ADPU {EXT}</a><a href="{o('kitabxana')}">E-kitabxana</a></div>
</div></div>
<header class="header"><div class="wrap">
  {BRAND}
  {nav_html(cur)}
  <button class="burger" type="button" aria-label="Menyunu aç" aria-expanded="false"><span></span></button>
</div></header>
<div class="mnav" role="dialog" aria-modal="true" aria-label="Menyu">
  <div class="mnav__head">{BRAND}<button class="mnav__close" type="button">Bağla</button></div>
  <div class="mnav__body">
    <a class="mnav__single" href="index.html">Ana səhifə</a>
    {''.join(mnav_html())}
    <div class="mnav__foot"><a href="{PHONE_HREF}">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a><span>{ADDR}</span></div>
  </div>
</div>
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/site.js?v={VER}"></script>
</body>
</html>
'''

def footer():
    return f'''<footer class="footer">
  <div class="wrap footer__top">
    <div class="footer__about">
      {BRAND}
      <p>Azərbaycan Dövlət Pedaqoji Universitetinin Quba filialı. Şimal bölgəsi üçün müəllim hazırlığı.</p>
      <div class="social"><a href="{FB_URL}" target="_blank" rel="noopener" aria-label="Facebook">{FB}</a><a href="{YT_URL}" target="_blank" rel="noopener" aria-label="YouTube">{YT}</a></div>
    </div>
    <div>
      <h3>Filial</h3>
      <ul><li><a href="haqqimizda.html">Haqqımızda</a></li><li><a href="ixtisaslar.html">İxtisaslar</a></li><li><a href="struktur.html">Struktur</a></li><li><a href="xeberler.html">Xəbərlər</a></li><li><a href="{o('qalereya')}">Qalereya</a></li></ul>
    </div>
    <div>
      <h3>Tələbələr üçün</h3>
      <ul><li><a href="{o('category/t%c9%99dris-qrafiki')}">Tədris qrafiki</a></li><li><a href="{o('category/imtahan-c%c9%99dv%c9%99li')}">İmtahan cədvəli</a></li><li><a href="{o('category/m%c9%99sl%c9%99h%c9%99t-c%c9%99dv%c9%99li')}">Məsləhət cədvəli</a></li><li><a href="http://adpu.unibook.az/#/login" target="_blank" rel="noopener">ATİS</a></li><li><a href="https://adpu.edu.az/az/" target="_blank" rel="noopener">E-ADPU</a></li></ul>
    </div>
    <div>
      <h3>Əlaqə</h3>
      <ul class="footer__contact">
        <li><b>Ünvan</b><span>{ADDR}</span></li>
        <li><b>Telefon</b><a href="{PHONE_HREF}">{PHONE}</a></li>
        <li><b>E-poçt</b><a href="mailto:{MAIL}">{MAIL}</a></li>
      </ul>
    </div>
  </div>
  <div class="footer__bar"><div class="wrap">
    <div class="footer__bar-l"><span>© 2026 ADPU Quba filialı</span><span class="sby">website by <a href="https://sentri.az/" target="_blank" rel="noopener"><i aria-hidden="true"></i>Sentri</a></span></div>
    <a href="elaqe.html">Rəy və təkliflər</a>
  </div></div>
</footer>'''

def crumbs(items):
    parts = ['<a href="index.html">Ana səhifə</a>']
    for t, h in items:
        parts.append('<span aria-hidden="true">/</span>')
        parts.append(f'<a href="{h}">{E(t)}</a>' if h else f'<span>{E(t)}</span>')
    return '<nav class="crumbs" aria-label="Naviqasiya yolu">' + ''.join(parts) + '</nav>'

def phead(title, items, lead=''):
    lead_html = f'<p class="phead__lead">{lead}</p>' if lead else ''
    return f'<section class="phead"><div class="wrap">{crumbs(items)}<h1>{E(title)}</h1>{lead_html}</div></section>'

def news_rows(arts, with_img=True):
    lis = []
    for a in arts:
        img = f'<img src="assets/img/news/{a["img"]}" alt="" loading="lazy" width="96" height="64">' if with_img else ''
        lis.append(f'<li><a href="{a["url"]}"><time datetime="{iso(a["date"])}">{a["date"]}</time><h3>{E(a["title"])}</h3>{img}</a></li>')
    return '<ul class="rows">' + ''.join(lis) + '</ul>'

def iso(d):
    dd, mm, yy = d.split('.')
    return f'{yy}-{mm}-{dd}'

# ---------- məzmun ----------
PROGRAMS = [
    ('Azərbaycan dili müəllimliyi', 4), ('Xarici dil (İngilis dili) müəllimliyi', 4),
    ('İbtidai sinif müəllimliyi', 4), ('Məktəbəqədər təlim və tərbiyə', 4),
    ('Riyaziyyat və informatika müəllimliyi', 5), ('Riyaziyyat müəllimliyi', 4),
    ('Tarix və coğrafiya müəllimliyi', 5), ('Tarix müəllimliyi', 4), ('Coğrafiya müəllimliyi', 4),
    ('Təhsildə sosial-psixoloji xidmət', 4), ('Sosial iş', 4),
]

def ptable(rows):
    trs = ''.join(f'<tr><td>{E(n)}</td><td><span class="dur{" dur--5" if y == 5 else ""}">{y} il</span></td></tr>' for n, y in rows)
    return f'<table class="ptable"><thead><tr><th scope="col">İxtisas</th><th scope="col">Müddət</th></tr></thead><tbody>{trs}</tbody></table>'

TIMELINE = [
    ('1991', 'Nazirlər Kabinetinin 25 mart 1991-ci il tarixli 70 №-li qərarı ilə Quba şəhərində Azərbaycan Dövlət İncəsənət Universitetinin Quba filialı yaradılır.'),
    ('2000', 'Ümummilli Lider Heydər Əliyevin 349 №-li Fərmanı ilə filialın bazasında Azərbaycan Müəllimlər İnstitutunun Quba filialı təsis edilir.'),
    ('2007', '“Azərbaycan dili və ədəbiyyatı”, “Tarix və coğrafiya” ixtisasları üzrə qəbul başlayır.'),
    ('2011', '“Təhsildə sosial-psixoloji xidmət” ixtisası açılır.'),
    ('2013', '“Riyaziyyat və informatika müəllimliyi” ixtisası açılır, “Məktəbəqədər təlim və tərbiyə” bərpa olunur.'),
    ('2015', 'Ölkə başçısının 26 noyabr 2015-ci il tarixli sərəncamı ilə Azərbaycan Müəllimlər İnstitutu ADPU-ya qoşulur, filial ADPU-nun Quba filialı olur.'),
]

def timeline(cls='tl'):
    return f'<ol class="{cls}">' + ''.join(f'<li><b>{y}</b><p>{E(t)}</p></li>' for y, t in TIMELINE) + '</ol>'

CLUBS = [
    ('Art klub', o('category/art-klub')), ('Kitab klub', o('category/kitab-klub')),
    ('Üz-üzə psixoloji klub', o('category/uz-uz%c9%99-psixaloji-klub')),
    ('Azad Nəbiyev adına “Bilgə ocağı”', o('category/azad-n%c9%99biyev-adina-bilg%c9%99-ocagi')),
    ('İctimai', o('category/ictimai')),
]
ORGS = [('Həmkarlar təşkilatı', o('category/h%c9%99mkarlar-t%c9%99skilati')), ('TGT', o('category/tgt')), ('TEC', o('category/tec')), ('THT', o('category/tht'))]

def chips(items):
    return '<div class="chips">' + ''.join(f'<a href="{E(h)}">{E(t)}</a>' for t, h in items) + '</div>'

BOARD = [
    ('Tədris qrafiki', 'Semestr üzrə dərs təqvimi', o('category/t%c9%99dris-qrafiki')),
    ('İmtahan cədvəli', 'Sessiya imtahanlarının vaxtı', o('category/imtahan-c%c9%99dv%c9%99li')),
    ('Məsləhət cədvəli', 'Müəllimlərlə məsləhət saatları', o('category/m%c9%99sl%c9%99h%c9%99t-c%c9%99dv%c9%99li')),
    ('ATİS', 'Akademik tələbə informasiya sistemi', 'http://adpu.unibook.az/#/login'),
    ('E-ADPU', 'Universitetin əsas portalı', 'https://adpu.edu.az/az/'),
    ('E-kitabxana', 'Elektron resurslar və kitablar', o('kitabxana')),
]

TEAM = [
    ('t1.jpg', 'Alıyev Yusif İmrayıl oğlu', 'Direktor', 'Fizika elmləri doktoru, professor'),
    ('t2.jpg', 'Rzayeva Pərvanə Hacbala qızı', 'Direktor müavini', 'Pedaqogika üzrə fəlsəfə doktoru'),
    ('t3.jpg', 'Şeydayeva Aysel Balasoltan qızı', 'Direktor müavini', 'Pedaqogika üzrə fəlsəfə doktoru'),
    ('t4.jpg', 'Mahmudov İsmayıl Şamil oğlu', 'Direktorun müşaviri', 'Tarix üzrə fəlsəfə doktoru'),
    ('t5.jpg', 'Yarməmmədov Emin Vəlməmməd oğlu', 'Direktor müavini', ''),
    ('t6.jpg', 'Əlikişiyeva Zümrüd Akif qızı', 'Operator', ''),
]

# ---------- səhifələr ----------
ICONS = {
 'cal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h2M14 14h2M8 17h2"/></svg>',
 'clip': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="4.5" width="14" height="16" rx="2"/><path d="M9 4.5V3h6v1.5M8.5 10.5l1.5 1.5 3-3M8.5 16h7"/></svg>',
 'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5h16v10H10l-4 3.5v-3.5H4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>',
 'id': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M5.8 16c.6-1.6 1.8-2.4 3.2-2.4s2.6.8 3.2 2.4M14.5 10h4M14.5 13h3"/></svg>',
 'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.5 3.5 5.4 3.5 8.5s-1.1 6-3.5 8.5c-2.4-2.5-3.5-5.4-3.5-8.5s1.1-6 3.5-8.5Z"/></svg>',
 'book': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 6.5C10.3 5.2 7.8 4.5 4 4.5v13c3.8 0 6.3.7 8 2 1.7-1.3 4.2-2 8-2v-13c-3.8 0-6.3.7-8 2ZM12 6.5v13"/></svg>',
}
BOARD_ICONS = ['cal', 'clip', 'chat', 'id', 'globe', 'book']

def page_home():
    s_arts = [ARTS[0], ARTS[2], ARTS[12]]
    slides = [('ADPU Quba filialı', 'Azərbaycan Dövlət Pedaqoji Universitetinin Quba filialı Şimal bölgəsinin məktəbləri və bağçaları üçün pedaqoji kadr hazırlayır.', 'haqqimizda.html', 'about1.jpg', 'ADPU Quba filialının binası', '')]
    for a in s_arts:
        slides.append((a['title'], a['excerpt'], a['url'], 'news/' + a['img'], '', a['date']))
    sl, dots = [], []
    for k, (t, p, h, img, alt, d) in enumerate(slides):
        tag = f'<time datetime="{iso(d)}">{d}</time>' if d else '<span>Haqqımızda</span>'
        load = 'fetchpriority="high"' if k == 0 else 'loading="lazy"'
        sl.append(f'''<article class="hs__slide{' is-active' if k == 0 else ''}" aria-roledescription="slide" aria-label="{k+1} / {len(slides)}"{'' if k == 0 else ' aria-hidden="true"'}>
      <img class="hs__bg" src="assets/img/{img}" alt="{alt}" {load}>
      <div class="wrap hs__text"><p class="hs__tag">{tag}</p><h2 class="hs__title">{E(t)}</h2><p class="hs__lead">{E(p)}</p><a class="btn btn--white" href="{h}"{'' if k == 0 else ' tabindex="-1"'}>Ətraflı {ARROW}</a></div>
    </article>''')
        dots.append(f'<button type="button"{" class=\"is-active\"" if k == 0 else ""} aria-label="{k+1}. slayd"></button>')
    quick = ''.join(f'<a class="qk" href="{E(h)}"{ext_attrs(h) if "adpuquba" not in h else ""}><span class="qk__ic">{ICONS[BOARD_ICONS[n]]}</span><span class="qk__t"><strong>{t}</strong><span>{d}</span></span>{ARROW}</a>' for n, (t, d, h) in enumerate(BOARD))
    cards = ''.join(f'''<a class="nc" href="{a['url']}"><div class="nc__img"><img src="assets/img/news/{a['img']}" alt="" loading="lazy"></div><div class="nc__body"><time datetime="{iso(a['date'])}">{a['date']}</time><h3>{E(a['title'])}</h3></div></a>''' for a in [ARTS[i] for i in (1, 3, 4, 5, 6, 7)])
    progs = ''.join(f'<a class="pc" href="ixtisaslar.html"><span class="pc__t"><strong>{E(n)}</strong><span>Bakalavriat, {y} il</span></span>{ARROW}</a>' for n, y in PROGRAMS)
    gal = ''.join(f'<a href="{o("qalereya")}"><img src="assets/img/{p}" alt="" loading="lazy"></a>' for p in
                  ['news/n03.jpg', 'news/n11.jpg', 'news/n13.jpg', 'news/n02.jpg', 'news/n15.jpg', 'news/n17.jpg'])
    body = f'''
<h1 class="sr">ADPU Quba filialı</h1>
<section class="hs" aria-roledescription="carousel" aria-label="Manşet">
    {''.join(sl)}
  <div class="wrap hs__navwrap">
    <div class="hs__nav">
      <div class="hs__dots">{''.join(dots)}</div>
      <div class="hs__arrows"><button type="button" class="hs__prev" aria-label="Əvvəlki">{ARROW}</button><button type="button" class="hs__next" aria-label="Növbəti">{ARROW}</button></div>
    </div>
  </div>
</section>

<section class="hsec hsec--tight"><div class="wrap">
  <div class="hsec__head"><h2>Tələbələr üçün</h2></div>
  <div class="qgrid">{quick}</div>
</div></section>

<section class="hsec hsec--tint"><div class="wrap">
  <div class="hsec__head"><h2>Xəbərlər</h2><a class="btn btn--line btn--sm" href="xeberler.html">Bütün xəbərlər {ARROW}</a></div>
  <div class="ngrid">{cards}</div>
</div></section>

<section class="hsec"><div class="wrap">
  <div class="hsec__head"><h2>İxtisaslar</h2><a class="btn btn--line btn--sm" href="ixtisaslar.html">Ətraflı {ARROW}</a></div>
  <div class="pgrid">{progs}</div>
</div></section>

<section class="hsec hsec--tint"><div class="wrap welcome">
  <div class="welcome__img"><img src="assets/img/team/t1.jpg" alt="Professor Yusif Alıyev" loading="lazy" width="350" height="350"></div>
  <div class="welcome__text">
    <p class="hs__tag"><span>Rəhbərlik</span></p>
    <h2>Yusif Alıyev</h2>
    <p class="welcome__role">Direktor, fizika elmləri doktoru, professor</p>
    <p>2019-cu ildən filiala rəhbərlik edir. Ondan əvvəl filiala professor Məmməd Əliyev (1991-2012) və professor Əli Allahverdiyev (2012-2019) rəhbərlik etmişlər.</p>
    <a class="btn btn--solid" href="struktur.html">Struktur {ARROW}</a>
  </div>
</div></section>

<section class="hsec hsec--ink"><div class="wrap">
  <div class="hsec__head"><h2>Tarix</h2><a class="btn btn--light btn--sm" href="haqqimizda.html#tarix">Filialın tarixi {ARROW}</a></div>
  {timeline('tl tl--h')}
</div></section>

<section class="hsec"><div class="wrap">
  <div class="hsec__head"><h2>Tələbə həyatı</h2></div>
  <div class="life">
    <div class="life__box"><h3>Klublar</h3>{chips(CLUBS)}</div>
    <div class="life__box"><h3>Təşkilatlar</h3>{chips(ORGS)}</div>
  </div>
</div></section>

<section class="hsec hsec--tint"><div class="wrap">
  <div class="hsec__head"><h2>Qalereya</h2><a class="btn btn--line btn--sm" href="{o('qalereya')}">Qalereyaya keç {ARROW}</a></div>
  <div class="gal">{gal}</div>
</div></section>
'''
    return layout('', body)

ABOUT_P = [
    'XX yüzilin 70-ci illərindən başlayaraq ulu öndər Heydər Əliyevin uzaqgörən və düzgün siyasəti nəticəsində Azərbaycanda təhsil, elm və mədəniyyət sahəsində çox böyük islahatlar həyata keçirilmişdir. Azərbaycan xalqı müstəqilliyə doğru addım atdıqca təhsil quruculuğu sahəsində də böyük işlər görülürdü.',
    'Ali təhsilin ərazi əlçatanlığının həllinə kömək etmək, həmçinin Respublikamızın şimal regionunda yaşayan etnik xalqların (ləzgi, xınalıq, yəhudi, qırız, əlik, haput, buduq, cek və s.) çoxluğunu, qonşu Dağıstan Respublikasında yaşayan azərbaycanlıların tarixi kültürünü inkişaf etdirmək sahəsində ali təhsilli təşkilatçı, mədəniyyət və incəsənət işçilərinə ehtiyac nəzərə alınaraq Azərbaycan Respublikası Nazirlər Kabinetinin 25 mart 1991-ci il tarixli 70 №-li qərarı ilə Quba şəhərində Azərbaycan Dövlət İncəsənət Universitetinin (ADİU) Quba filialı yaradılmışdır.',
    'Azərbaycan Xalq Təhsil Nazirliyinin 27 iyun 1991-ci il tarixli əmrinə əsasən yeni yaradılmış filiala 1991/1992-ci tədris ili üçün 4 ixtisas üzrə qəbul planı verilmişdir: Pedaqoq-təşkilatçı, Dram və kino aktyorluğu, Xalçaçılıq və Bədii çini şüşə.',
    'Dövlət müstəqilliyi bərpa edildikdən sonra bölgələrdəki təhsil müəssisələrində ciddi kadr qıtlığı yaşanırdı. Ulu öndər Heydər Əliyevin 13 iyun 2000-ci il tarixli 349 №-li Fərmanı ilə Azərbaycan Müəllimlər İnstitutunun yaradılması və ADİU-nun Quba filialının bazasında AMİ-nin Quba filialının təsis edilməsindən sonra Şimal bölgəsində məktəbəqədər təhsil müəssisələri və orta məktəblərin ibtidai sinifləri üçün müəllim kadrların hazırlanmasına başlanıldı. Pedaqoji kadrların təkmilləşdirilməsi və yenidənhazırlanması üçün Pedaqoji fakültə ilə yanaşı mərkəz də fəaliyyət göstərmişdir.',
]
HIST_P = [
    'Filial 2,5 ha ərazidə 2 və 3 mərtəbəli 2 binada yerləşir. Fəaliyyətinin ilk dövrlərində filiala “İbtidai təhsilin pedaqogikası və metodikası” və “Məktəbəqədər təhsilin pedaqogikası və metodikası” olmaqla 2 ixtisas üzrə qəbul planı təsdiq edilmişdir.',
    'Azərbaycan Dövlət Pedaqoji Universitetinin Quba filialı ötən illərdə zəruri ehtiyac olan ixtisaslar üzrə 2 mindən artıq ilkin kadr hazırlığı həyata keçirmiş, elmi-pedaqoji kadr potensialı formalaşdırmışdır.',
    'ADPU-da həyata keçirilən islahatlar digər filiallar kimi Quba filialında da eyni prinsiplərlə aparılır. Bölgənin perspektiv iqtisadi inkişaf istiqamətlərinə və əmək bazarının tələblərinə uyğun yeni ixtisasların yaradılması daim gündəmdədir.',
]

def page_about():
    ps = ''.join(f'<p>{E(p)}</p>' for p in ABOUT_P)
    hs = ''.join(f'<p>{E(p)}</p>' for p in HIST_P)
    body = phead('Haqqımızda', [('Haqqımızda', None)], 'Azərbaycan Dövlət Pedaqoji Universitetinin (ADPU) Quba filialı')
    body += f'''
<section class="sec sec--white"><div class="wrap sec__grid">
  <div class="sec__head"><h2>Filial</h2><p>Yaranma səbəbləri və ilk illər.</p></div>
  <div class="sec__body about">
    <div class="prose">{ps}</div>
    <figure class="about__fig"><img src="assets/img/decree.jpg" alt="Quba filialının yaradılması ilə bağlı Nazirlər Kabinetinin qərarı" loading="lazy" width="634" height="860"><figcaption>Quba filialının yaradılması ilə bağlı Nazirlər Kabinetinin qərarı</figcaption></figure>
  </div>
</div></section>
<section class="sec" id="tarix"><div class="wrap sec__grid">
  <div class="sec__head"><h2>Tarix</h2><p>Əsas mərhələlər.</p></div>
  <div class="sec__body">{timeline()}<div class="prose" style="margin-top:36px">{hs}</div></div>
</div></section>
<section class="sec sec--white"><div class="wrap sec__grid">
  <div class="sec__head"><h2>Rəhbərlər</h2><p>Filiala rəhbərlik etmiş şəxslər.</p></div>
  <div class="sec__body"><ol class="tl">
    <li><b>1991-2012</b><p>Filologiya elmləri doktoru, professor <strong>Məmməd İrac oğlu Əliyev</strong></p></li>
    <li><b>2012-2019</b><p>İqtisad elmləri doktoru, professor <strong>Əli Qulu oğlu Allahverdiyev</strong></p></li>
    <li><b>2019-cu ildən</b><p>Fizika elmləri doktoru, professor <strong>Yusif İmrayıl oğlu Alıyev</strong></p></li>
  </ol></div>
</div></section>
'''
    return layout('Haqqımızda', body, 'haqqimizda')

def page_programs():
    body = phead('İxtisaslar', [('Haqqımızda', 'haqqimizda.html'), ('İxtisaslar', None)],
                 'Filialda bakalavriat səviyyəsində tədris olunan ixtisaslar və təhsil müddəti.')
    groups = [
        ('Dil və ibtidai təhsil', PROGRAMS[0:4]),
        ('Riyaziyyat', PROGRAMS[4:6]),
        ('Tarix və coğrafiya', PROGRAMS[6:9]),
        ('Sosial sahə', PROGRAMS[9:11]),
    ]
    inner = ''.join(f'<div class="pgroup"><h3 class="sub-h">{g}</h3>{ptable(rows)}</div>' for g, rows in groups)
    body += f'<section class="sec sec--white"><div class="wrap sec__grid"><div class="sec__head"><h2>Bakalavriat</h2><p>Təhsil müddəti ixtisasa görə 4 və ya 5 ildir.</p></div><div class="sec__body">{inner}</div></div></section>'
    return layout('İxtisaslar', body, 'haqqimizda')

def page_structure():
    lead = TEAM[0]
    people = ''.join(
        f'<article class="person"><img src="assets/img/team/{p}" alt="{E(n)}" loading="lazy"><h3>{E(n)}</h3><p class="person__role">{E(r)}</p>{f"<p>{E(d)}</p>" if d else ""}</article>'
        for p, n, r, d in TEAM[1:])
    units = ''.join(f'<li><a href="{E(h)}">{E(t)}{ARROW}</a></li>' for t, h in NAV[1][2][1:])
    deps = ''.join(f'<li><a href="{E(h)}">{E(t)}{ARROW}</a></li>' for t, h in NAV[2][2])
    body = phead('Struktur', [('Struktur', None)], 'Direktorluq, şöbələr və kafedralar.')
    body += f'''
<section class="sec sec--white"><div class="wrap sec__grid">
  <div class="sec__head"><h2>Direktorluq</h2></div>
  <div class="sec__body"><div class="team">
    <article class="person person--lead"><img src="assets/img/team/{lead[0]}" alt="{E(lead[1])}"><div><p class="person__role">{lead[2]}</p><h3>{E(lead[1])}</h3><p>{lead[3]}</p></div></article>
    {people}
  </div></div>
</div></section>
<section class="sec"><div class="wrap sec__grid">
  <div class="sec__head"><h2>Şöbələr</h2></div>
  <div class="sec__body"><ul class="units">{units}</ul></div>
</div></section>
<section class="sec sec--white"><div class="wrap sec__grid">
  <div class="sec__head"><h2>Fakültə və kafedralar</h2></div>
  <div class="sec__body"><ul class="units">{deps}</ul></div>
</div></section>
'''
    return layout('Struktur', body, 'struktur')

def page_news():
    cards = []
    for i, a in enumerate(ARTS):
        wide = ' ncard--wide' if i == 0 else ''
        cards.append(f'<a class="ncard{wide}" href="{a["url"]}"><div class="ncard__img"><img src="assets/img/news/{a["img"]}" alt="" loading="lazy"></div><time datetime="{iso(a["date"])}">{a["date"]}</time><h3>{E(a["title"])}</h3></a>')
    filt = ''.join(f'<a href="{E(h)}"{" class=\"is-on\"" if t == "Xəbərlər" else ""}>{t}</a>' for t, h in NAV[3][2][:4])
    body = phead('Xəbərlər', [('Xəbərlər', None)])
    body += f'<section class="sec"><div class="wrap"><div class="filters">{filt}</div><div class="ngrid">{"".join(cards)}</div></div></section>'
    return layout('Xəbərlər', body, 'xeberler')

def page_article(a):
    ps = ''.join(f'<p>{E(p)}</p>' for p in a['paras'])
    others = [x for x in ARTS if x['n'] != a['n']][:6]
    body = f'''<section class="phead"><div class="wrap">{crumbs([('Xəbərlər', 'xeberler.html'), (a['title'][:48] + ('…' if len(a['title']) > 48 else ''), None)])}
<h1>{E(a['title'])}</h1><div class="article__meta"><time datetime="{iso(a['date'])}">{a['date']}</time><span>Xəbərlər</span></div></div></section>
<section class="sec sec--white"><div class="wrap article">
  <article><figure class="article__img"><img src="assets/img/news/{a['img']}" alt="{E(a['title'])}"></figure><div class="prose">{ps}</div>
  <p style="margin-top:40px"><a class="more" href="xeberler.html">Bütün xəbərlər {ARROW}</a></p></article>
  <aside class="aside"><div class="aside__box"><h2>Digər xəbərlər</h2>{news_rows(others, with_img=False)}</div></aside>
</div></section>'''
    return layout(a['title'], body, 'xeberler', a['excerpt'][:155])

def page_contact():
    body = phead('Əlaqə', [('Əlaqə', None)], 'Sual, rəy və təklifləriniz üçün bizə yazın və ya zəng edin.')
    body += f'''
<section class="sec"><div class="wrap contact">
  <div>
    <ul class="cinfo">
      <li><b>Ünvan</b><span>{ADDR}</span></li>
      <li><b>Telefon</b><a href="{PHONE_HREF}">{PHONE}</a></li>
      <li><b>E-poçt</b><a href="mailto:{MAIL}">{MAIL}</a></li>
      <li><b>Sosial şəbəkə</b><span><a href="{FB_URL}" target="_blank" rel="noopener">Facebook</a> &nbsp;|&nbsp; <a href="{YT_URL}" target="_blank" rel="noopener">YouTube</a></span></li>
    </ul>
    <div class="map"><iframe title="Xəritədə ADPU Quba filialı" loading="lazy" src="https://maps.google.com/maps?q=41.35980,48.49576&amp;z=16&amp;output=embed"></iframe></div>
  </div>
  <form class="form" novalidate>
    <h2>Rəy və təklifləriniz</h2>
    <p>Müraciətiniz filialın müvafiq şöbəsinə yönləndiriləcək.</p>
    <div class="field--row">
      <div class="field"><label for="f-name">Ad, soyad</label><input id="f-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="f-mail">E-poçt</label><input id="f-mail" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field"><label for="f-topic">Mövzu</label><select id="f-topic" name="topic"><option>Ümumi sual</option><option>Qəbul və ixtisaslar</option><option>Tədris prosesi</option><option>Rəy və təklif</option></select></div>
    <div class="field"><label for="f-msg">Mesaj</label><textarea id="f-msg" name="message" required></textarea></div>
    <button class="btn btn--solid" type="submit">Göndər {ARROW}</button>
    <p class="form__ok" role="status">Mesajınız qəbul edildi. Təşəkkür edirik.</p>
    <p class="form__note">Ön izləmə: forma hələ serverə qoşulmayıb.</p>
  </form>
</div></section>'''
    return layout('Əlaqə', body, 'elaqe')

def write(name, content):
    with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
        f.write(content)

write('index.html', page_home())
write('haqqimizda.html', page_about())
write('ixtisaslar.html', page_programs())
write('struktur.html', page_structure())
write('xeberler.html', page_news())
write('elaqe.html', page_contact())
for a in ARTS:
    write(a['url'], page_article(a))
print('ok', 6 + len(ARTS), 'səhifə')
