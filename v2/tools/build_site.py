#!/usr/bin/env python3
"""UAP 機密資料庫 2.0 — static site generator.

Reads v2/data/*.json and writes the static HTML pages under v2/.
No third-party dependencies. Run from anywhere:

    python3 v2/tools/build_site.py

The generated HTML is committed so GitHub Pages needs no build step.
"""
import html
import json
import os
import posixpath
import re
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(HERE)
DATA = os.path.join(V2, "data")
SITE = "https://fung2222.github.io/uap-investigation/v2/"
TODAY = datetime.date.today().isoformat()
ASSET_VER = "20270101n"

STATUS = {
    "official_record": "官方紀錄",
    "explained": "已解釋",
    "unresolved": "未解",
    "witness_claim": "目擊者聲稱",
    "research_hypothesis": "研究假說",
    "source_pending": "來源待核實",
}
STATUS_EN = {
    "official_record": "Official Record",
    "explained": "Explained",
    "unresolved": "Unresolved",
    "witness_claim": "Witness Claim",
    "research_hypothesis": "Research / Hypothesis",
    "source_pending": "Source Pending",
}
STATUS_DEF = {
    "official_record": "有官方來源可確認該記錄或文件存在。",
    "explained": "有來源支持的合理解釋；會列明由誰提出與證據。",
    "unresolved": "現有資料不足以確定成因；不代表外星來源。",
    "witness_claim": "目擊者或個人提出的說法，尚未獨立證實。",
    "research_hypothesis": "研究假說或推論，會清楚列出限制。",
    "source_pending": "來源仍待核實，不會當作已核實資料展示。",
}
EV_LEVEL = {
    "E0": "單一說法",
    "E1": "公開紀錄",
    "E2": "原始文件或影像",
    "E3": "多來源佐證",
    "E4": "多重證據驗證",
}
EV_LEVEL_EN = {
    "E0": "Single claim",
    "E1": "Public record",
    "E2": "Primary document or imagery",
    "E3": "Corroborated sources",
    "E4": "Multiple-evidence verification",
}
EV_LEVEL_DEF = {
    "E0": "只有單一未經核實的目擊者陳述、傳聞或單張照片；沒有可追溯的公開文件或數據。",
    "E1": "有公開紀錄證明該說法或事件曾被記錄（報道、檔案、聽證），但未經獨立證實。",
    "E2": "有可查閱的原始文件、照片或影像；但未有獨立驗證或官方調查結論。",
    "E3": "多個相對獨立來源支持部分關鍵事實。",
    "E4": "有可檢驗的原始證據（官方文件、原始影像、雷達數據）＋獨立驗證或具體調查；不代表已確認外星來源。",
}
EVIDENCE = {
    "video_flir": "紅外線／FLIR 影片",
    "still_image": "照片或影片截圖",
    "radar": "雷達資料",
    "sensor_data": "感測器數據",
    "official_document": "官方文件",
    "congressional_testimony": "國會證詞",
    "witness_testimony": "目擊者陳述",
    "media_report": "媒體報道",
    "archive_record": "檔案館紀錄",
    "other": "其他",
}
DOC_TYPE = {
    "report": "官方報告",
    "statement": "官方聲明",
    "hearing": "國會聽證",
    "document_library": "文件庫",
    "archive": "檔案指引",
    "webpage": "官方網頁",
    "video_record": "影片檔案頁",
    "audio_record": "錄音檔案頁",
}
REGION = {
    "north_america": "北美洲",
    "south_america": "南美洲",
    "europe": "歐洲",
    "oceania": "大洋洲",
    "asia": "亞洲",
    "space": "太空",
}
LINK_STATE = {
    "ok": "連結正常",
    "blocked_automated": "自動檢查被阻（403）",
    "unreachable_automated": "自動檢查未通",
    "dead": "連結失效",
}
SOURCE_TYPE = {
    "official_report": "官方報告",
    "official_statement": "官方聲明",
    "official_page": "官方網頁",
    "congressional_record": "國會紀錄",
    "archive": "檔案館",
    "reference": "參考資料",
}
MEDIA_ROLE = {
    "event_original_footage": "事件原始影像",
    "official_archive_photo": "官方檔案照片",
    "location_context_photo": "地點／背景照片",
    "document_image": "文件／報告影像",
    "witness_image_unverified": "目擊者影像（未核實）",
    "official_video_still": "官方影片截圖",
}
RIGHTS = {
    "public_domain": "公共領域",
    "licensed": "已授權",
    "permission_required": "需許可",
    "link_only": "只限連結",
    "unknown": "授權未確認",
}

NAV = [
    ("index.html", "首頁", "01"),
    ("cases/index.html", "探索事件", "02"),
    ("media.html", "影像館", "03"),
    ("documents/index.html", "檔案庫", "04"),
    ("map.html", "世界地圖", "05"),
]

DISCLAIMER = (
    "UAP 機密資料庫（UAP Intelligence）為獨立研究及資料整理項目，與美國政府、國防部、AARO、NASA "
    "或其他政府機構並無隸屬或認可關係。本站整理公開資料及研究觀點，不代表原始資料發布機構的立場。"
)

MARK = (
    '<svg class="brand-mark" viewBox="0 0 176 176" aria-hidden="true" focusable="false">'
    '<defs><linearGradient id="bg1" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#56D6E8"/><stop offset="1" stop-color="#78D6B0"/>'
    '</linearGradient></defs>'
    '<g fill="none" stroke="url(#bg1)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="88" cy="88" r="62" opacity=".28"/><circle cx="88" cy="88" r="43" opacity=".55"/>'
    '<path d="M88 26A62 62 0 0 1 150 88"/><path d="M88 45A43 43 0 0 1 131 88"/>'
    '<path d="M88 88L133 49"/><path d="M88 88V35"/><path d="M88 88L41 124" opacity=".7"/>'
    '<path d="M59 131Q88 149 117 131"/>'
    '<circle cx="133" cy="49" r="6" fill="#56D6E8" stroke="none"/>'
    '<circle cx="88" cy="88" r="5" fill="#EAF1F7" stroke="none"/></g></svg>'
)


def esc(s):
    return html.escape("" if s is None else str(s), quote=True)


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def prefix(rel):
    """Relative prefix from a page path back to the v2 root."""
    depth = rel.count("/")
    return "../" * depth


def ctx_src(im, p=""):
    """Use a locally hosted copy when available, else the external URL."""
    f = im.get("file")
    return (p + f) if f else im.get("url", "")


def public_context_images(media):
    """Exclude records explicitly marked Rights review required from public rendering."""
    return [
        im for im in media.get("context_images", [])
        if not str(im.get("license", "")).strip().lower().startswith("rights review required")
    ]


def date_label(ev):
    d = ev.get("date") or ""
    p = ev.get("date_precision")
    if p == "range" and ev.get("date_end"):
        return d + " – " + ev["date_end"]
    return d


def status_badge(status, extra=""):
    label = esc(STATUS.get(status, status))
    tip = esc(STATUS_DEF.get(status, ""))
    tip_attr = f' title="{tip}"' if tip else ""
    return '<span class="status status--%s"%s>%s</span>%s' % (
        esc(status), tip_attr, label, extra)



AD_LABEL = "贊助內容"


def ad_slot(kind):
    """Reserved ad container. Hidden by default; add data-ads="on" to <html> to reveal."""
    return (f'<aside class="ad-slot ad-slot--{kind}" data-ad-slot="ad-{kind}" aria-label="{AD_LABEL}">'
            f'<span class="ad-slot-label">{AD_LABEL}</span></aside>')


def next_reads(e, events, p):
    picks, seen = [], {e["id"]}

    def add(x):
        if x and x["id"] not in seen:
            seen.add(x["id"])
            picks.append(x)

    for rid in e.get("related") or []:
        add(next((x for x in events if x["id"] == rid), None))
    for x in events:
        if len(picks) >= 3:
            break
        if (x.get("date") or "")[:3] == (e.get("date") or "")[:3]:
            add(x)
    for x in events:
        if len(picks) >= 3:
            break
        add(x)
    if not picks:
        return ""
    items = "".join(
        f'<li><a href="{p}cases/{esc(x["slug"])}.html"><span class="next-id">{esc(x["id"])}</span> {esc(x["title"])}</a></li>'
        for x in picks[:3])
    return f'<section class="next-reads" aria-label="下一個值得看"><h2>下一個值得看</h2><ol>{items}</ol></section>'


def head(rel, title, description, extra_head="", og_type="website", og_image=None):
    p = prefix(rel)
    canonical = SITE + rel
    og = og_image or (SITE + "assets/brand/og-image.png")
    return f"""<!DOCTYPE html>
<html lang="zh-Hant" data-theme="dark">
<head>
<script>try{{var _nd=sessionStorage.getItem("uap-nav");if(_nd){{document.documentElement.dataset.nav=_nd;sessionStorage.removeItem("uap-nav");}}}}catch(e){{}}</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="UAP 機密資料庫">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta property="og:image:alt" content="{esc(title)}">
<meta property="og:locale" content="zh_HK">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#070B12">
<meta name="google-site-verification" content="xxySqZ-g3vlW2repsGANC2xe_2G3pORla1YQwPwKmp4">
<link rel="icon" type="image/png" sizes="32x32" href="{p}assets/brand/favicon-32.png">
<link rel="apple-touch-icon" href="{p}assets/brand/apple-touch-icon.png">
<link rel="manifest" href="{p}manifest.webmanifest?v={ASSET_VER}">
<link rel="stylesheet" href="{p}assets/css/main.css?v={ASSET_VER}">{extra_head}
</head>
<body>
<a class="skip-link" href="#main">跳去主要內容</a>
"""


def header(rel, scripts=("assets/js/app.js",)):
    p = prefix(rel)
    items = []
    for href, label, num in NAV:
        cur = ""
        if (href == rel or (href == "index.html" and rel == "home.html")
                or (href == "cases/index.html" and rel.startswith("cases/"))
                or (href == "media.html" and rel.startswith("gallery/"))
                or (href == "documents/index.html" and rel.startswith("documents/"))):
            cur = ' aria-current="page"'
        items.append(
            f'<li><a href="{p}{href}"{cur}><span>{label}</span><span class="nav-num" aria-hidden="true">{num}</span></a></li>')
    s = f"""<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{p}index.html" aria-label="UAP 機密資料庫 首頁">
      <img class="brand-mark" src="{p}assets/brand/icon-192.png" alt="" width="34" height="34">
      <span class="brand-name"><b>UAP 機密資料庫</b><span>UAP INTELLIGENCE · 檔案庫</span></span>
    </a>
    <nav class="nav" id="site-nav" aria-label="主選單">
      <ul>
        {''.join(items)}
      </ul>
      <div class="nav-tools">
        <a class="nav-tool" id="lang-link" href="{p}en/{rel}">English</a>
        <button class="nav-tool" id="theme-toggle" type="button" aria-pressed="false">淺色模式</button>
        <button class="nav-tool" id="research-toggle" type="button" aria-pressed="false">研究者模式</button>
      </div>
    </nav>
    <div class="nav-scrim" id="nav-scrim" aria-hidden="true"></div>
    <div class="header-actions">
      <a class="icon-btn" href="{p}search.html" aria-label="搜尋" title="搜尋">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
      </a>
      <button class="icon-btn menu-btn" id="menu-btn" type="button" aria-label="開啟選單" aria-expanded="false" aria-controls="site-nav">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>
"""
    return s


def footer(rel):
    p = prefix(rel)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p class="disclaimer">{esc(DISCLAIMER)}</p>
    <nav aria-label="頁尾連結">
      <a href="{p}about.html">關於</a>
      <a href="{p}about.html#disclaimer">免責聲明</a>
      <a href="{p}methodology.html">方法論與可信度標籤</a>
      <a href="{p}gallery/images.html">媒體來源及授權</a>
      <a href="{p}privacy.html">私隱政策</a>
      <a href="{p}about.html#contact">聯絡</a>
      <a href="{p}search.html">搜尋</a>
      <a href="https://github.com/fung2222/uap-investigation">GitHub 原始碼</a>
    </nav>
    <div class="footer-bottom">
      <span>© <span data-current-year>2026</span> UAP 機密資料庫 · 獨立研究項目</span>
      <span>網站生成日期：<time datetime="{TODAY}">{TODAY}</time> · 靜態網站版本 2.0</span>
    </div>
  </div>
</footer>
"""


def scripts(rel, list_=("assets/js/app.js",)):
    p = prefix(rel)
    out = []
    for s in list_:
        out.append(f'<script src="{p}{s}?v={ASSET_VER}" defer></script>')
    return "\n".join(out)



BOTTOM_NAV = [
    ("index.html", "首頁",
     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 11l8-7 8 7"/><path d="M6.5 10v9h11v-9"/></svg>'),
    ("cases/index.html", "事件",
     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5h16M4 12h16M4 19h10"/></svg>'),
    ("media.html", "影像館",
     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M10 9.2l5 2.8-5 2.8z"/></svg>'),
    ("documents/index.html", "檔案",
     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/></svg>'),
    ("map.html", "地圖",
     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21s7-5.6 7-11a7 7 0 10-14 0c0 5.4 7 11 7 11z"/><circle cx="12" cy="10" r="2.4"/></svg>'),
]


def bottom_nav(rel):
    p = prefix(rel)
    items = []
    for href, label, icon in BOTTOM_NAV:
        cur = ""
        if (href == rel or (href == "index.html" and rel == "home.html")
                or (href == "cases/index.html" and rel.startswith("cases/"))
                or (href == "media.html" and rel.startswith("gallery/"))
                or (href == "documents/index.html" and rel.startswith("documents/"))):
            cur = ' aria-current="page"'
        items.append(f'<a href="{p}{href}"{cur}>{icon}<span>{label}</span></a>')
    return '<nav class="bottom-nav" aria-label="主要導航">' + "".join(items) + "</nav>"


def page(rel, title, description, body, extra_scripts=(), extra_head="", og_type="website", main_class="", list_extra=(), og_image=None):
    scripts_list = ["assets/js/app.js"] + list(extra_scripts)
    return (head(rel, title, description, extra_head, og_type, og_image)
            + header(rel)
            + f'<main id="main" class="{main_class}">\n{body}\n</main>\n'
            + footer(rel)
            + bottom_nav(rel)
            + "\n" + scripts(rel, scripts_list)
            + "\n</body>\n</html>\n")


# ---------------------------------------------------------------- sources ----
def src_by_id(sources):
    return {s["id"]: s for s in sources}


def source_block(sid, sources, doc_link=""):
    s = src_by_id(sources).get(sid)
    if not s:
        return f'<li><span class="note">來源 {esc(sid)}（未登錄）</span></li>'
    badge = f'<span class="link-state link-state--{esc(s["link_state"])}">{esc(LINK_STATE.get(s["link_state"], s["link_state"]))}</span>'
    pub = esc(s["publisher"])
    date = esc(s.get("published_at") or "日期不詳")
    blocked = s["link_state"] != "ok" and bool(s.get("archive_url"))
    head_href = s["archive_url"] if blocked else s["url"]
    tail = ""
    if blocked:
        tail = (' <span class="src-meta">存檔版本（原站 403）</span>'
                f' · <a class="src-orig" href="{esc(s["url"])}" target="_blank" rel="noopener noreferrer">原始網址 ↗</a>')
    elif s.get("archive_url"):
        tail = f' · <a href="{esc(s["archive_url"])}" target="_blank" rel="noopener noreferrer">存檔版本 ↗</a>'
    return (
        f'<li class="source-item"><div class="source-item-top"><a class="source-title" href="{esc(head_href)}" target="_blank" rel="noopener noreferrer">{esc(s["title"])}</a>{badge}</div>'
        f'<span class="src-meta">{pub} · {esc(SOURCE_TYPE.get(s["source_type"], s["source_type"]))} · {date} · 檢查日期 {esc(s["checked_at"])}</span>'
        + (f'<span class="src-meta src-meta--detail">備註：{esc(s["note"])}</span>' if s.get("note") else "")
        + tail
        + doc_link
        + "</li>"
    )


# ------------------------------------------------------------------ pages ---
def build_console(events, documents, sources, media):
    rel = "index.html"
    p = prefix(rel)

    n_events = len(events)
    n_videos = len(media.get("videos", []))
    n_images = len(media.get("images", [])) + len(public_context_images(media))
    n_docs = len(documents)
    n_timeline = sum(len(e.get("timeline", [])) for e in events)

    located = [e for e in events
               if (e.get("location") or {}).get("lat") is not None
               and (e.get("location") or {}).get("lon") is not None]
    n_located = len(located)

    years = [int(str(e.get("date") or "")[:4]) for e in events
             if re.match(r"^\d{4}", str(e.get("date") or ""))]
    year_min, year_max = (min(years), max(years)) if years else (2000, 2020)

    status_order = ["official_record", "unresolved", "witness_claim", "explained", "research_hypothesis", "source_pending"]
    st = {s: sum(1 for e in events if e.get("status") == s) for s in status_order}
    st_total = max(1, sum(st.values()))
    st_segments = "".join(
        '<span class="cseg cseg--%s" style="width:%.3f%%"></span>' % (esc(s), st[s] / st_total * 100)
        for s in status_order if st[s])
    st_legend = "".join(
        '<a class="clegend" href="%scases/index.html?status=%s"><span class="cdot cseg--%s"></span><span class="clegend-name">%s</span><b>%d</b></a>'
        % (p, esc(s), esc(s), esc(STATUS[s]), st[s])
        for s in status_order if st[s])

    decades = []
    if years:
        lo = year_min // 10 * 10
        hi = year_max // 10 * 10
        for d in range(lo, hi + 1, 10):
            decades.append((d, sum(1 for y in years if d <= y < d + 10)))
    dmax = max([c for _, c in decades] or [1]) or 1
    hist = "".join(
        '<div class="chist-col"><span class="chist-track"><span class="chist-val">%d</span>'
        '<span class="chist-bar" style="height:%.1f%%"></span></span>'
        '<span class="chist-lbl">%ds</span></div>' % (c, c / dmax * 100, d)
        for d, c in decades)

    try:
        with open(os.path.join(HERE, "world_path.txt"), encoding="utf-8") as f:
            world_path = f.read().strip()
    except OSError:
        world_path = ""
    marks = []
    for e in located:
        loc = e["location"]
        x = (float(loc["lon"]) + 180) / 360 * 1000
        y = (90 - float(loc["lat"])) / 180 * 500
        marks.append(
            '<a class="cmark" href="%scases/%s.html"><circle cx="%.1f" cy="%.1f" r="8"><title>%s</title></circle></a>'
            % (p, esc(e["slug"]), x, y, esc(e["id"])))
    map_svg = (
        '<svg class="cworld" viewBox="0 0 1000 500" role="img" aria-label="世界地圖，標示有可靠區域座標的 UAP 事件">'
        '<path class="cworld-land" d="%s"></path>'
        '<g class="cworld-grid"><path d="M0 125H1000M0 250H1000M0 375H1000M250 0V500M500 0V500M750 0V500"/></g>'
        '<g class="cworld-marks">%s</g></svg>') % (world_path, "".join(marks))

    pool = "".join('<a href="%scases/%s.html">%s</a>' % (p, esc(e["slug"]), esc(e["id"])) for e in events)

    hero_links = [
        ("cases/index.html", "事件"),
        ("gallery/images.html", "影像"),
        ("gallery/videos.html", "影片"),
        ("documents/index.html", "文件"),
    ]
    link_html = "".join(f'<a href="{p}{esc(h)}">{esc(l)}</a>' for h, l in hero_links)
    utilities = [
        ("timeline.html", "時間線"),
        ("phenomena.html", "飛行器形態"),
        ("research.html", "研究方法"),
    ]
    utility_html = "".join(f'<a href="{p}{esc(h)}">{esc(l)}</a>' for h, l in utilities)

    cards = []
    _imgs = media.get("images", [])
    _ctxs = public_context_images(media)
    for e in events:
        img = alt = ""
        for im in _imgs:
            if im.get("event_id") == e["id"]:
                img = im.get("file") or ""; alt = im.get("alt") or ""; break
        if not img:
            _prio = {"witness_image_unverified": 1, "official_archive_photo": 2,
                     "location_context_photo": 3, "document_image": 4}
            _best = None
            for c in _ctxs:
                if e["id"] not in (c.get("event_ids") or []):
                    continue
                lic = c.get("license") or ""
                if "Rights review" in lic or not c.get("file"):
                    continue
                pr = _prio.get(c.get("role"), 5)
                if _best is None or pr < _best[0]:
                    _best = (pr, c)
            if _best:
                img = _best[1]["file"]; alt = _best[1].get("alt") or ""
        cards.append({
            "id": e["id"],
            "t": e["title"],
            "d": date_label(e),
            "p": (e.get("location") or {}).get("place", ""),
            "s": STATUS.get(e.get("status"), ""),
            "href": f"{p}cases/{e['slug']}.html",
            "img": (f"{p}{img}" if img else ""),
            "alt": alt,
        })
    os.makedirs(os.path.join(V2, "assets", "data"), exist_ok=True)
    with open(os.path.join(V2, "assets", "data", "random-cards.json"), "w", encoding="utf-8") as fh:
        json.dump(cards, fh, ensure_ascii=False)

    body = f"""
<section class="poster" aria-labelledby="console-title">
  <img class="poster-img" src="{p}assets/images/posters/mcminnville-1950-ai.webp" alt="1950 年 5 月 11 日美國俄勒岡州 McMinnville 拍攝的飛碟狀物體黑白照片（AI 高清化版本）" fetchpriority="high" decoding="async">
  <div class="poster-veil" aria-hidden="true"></div>
  <div class="wrap poster-inner">
    <p class="console-eyebrow">UAP INTELLIGENCE · INDEPENDENT ARCHIVE</p>
    <h1 id="console-title" class="console-title">人類從未停止尋找答案</h1>
    <p class="poster-tag">也許，我們並不孤單。</p>
    <p class="poster-lede">探索全球 UAP 事件、真實影像、官方公開檔案與民間歷史主張。每項資料均保留來源脈絡，不把未解事件簡化成真假判斷。</p>
    <nav class="poster-links" aria-label="主要內容">{link_html}</nav>
    <nav class="poster-tools" aria-label="其他研究工具"><span>更多工具</span>{utility_html}</nav>
    <p class="poster-credit">1950-05-11 · McMinnville, Oregon · 黑白檔案照片（AI 高清化）</p>
  </div>
</section>
<section class="console">
  <div class="wrap console-inner">
    <section class="rcard-wrap" aria-label="隨機 UAP 檔案">
      <div class="rcard-wrap2">
        <a class="rcard" id="random-card" href="{p}cases/index.html" aria-label="隨機挑選一件事件" tabindex="-1">
          <img class="rcard-bg" src="{p}assets/images/posters/phoenix-lights-1997-prescott-ai.webp" alt="1997 年 3 月 13 日鳳凰城上空多個光點排成一列、下方城市燈光的流傳影像（16:9・AI 降噪）" loading="lazy">
          <span class="rcard-credit">1997 Phoenix Lights · 網上流傳影像（allthatsinteresting）· AI 降噪</span>
        </a>
        <button class="rcard-btn" type="button" id="console-random">隨機事件 ↻</button>
      </div>
    </section>
    <details class="console-insights">
      <summary><span><b>資料分析</b><small>可信度分佈、年代分佈、世界地圖</small></span><span class="console-insights-mark" aria-hidden="true">＋</span></summary>
      <div class="console-panels">
      <section class="cpanel" aria-label="可信度分佈">
        <p class="cpanel-kicker">SIGNAL BREAKDOWN</p>
        <h2>可信度分佈</h2>
        <div class="cbar" aria-hidden="true">{st_segments}</div>
        <div class="clegend-row">{st_legend}</div>
      </section>
      <section class="cpanel" aria-label="事件年代分佈">
        <p class="cpanel-kicker">SIGNAL BY DECADE</p>
        <h2>事件年代分佈</h2>
        <div class="chist" aria-hidden="true">{hist}</div>
      </section>
      <section class="cpanel cpanel--map" aria-label="世界訊號">
        <p class="cpanel-kicker">COORDINATE SIGNALS</p>
        <h2>世界訊號 <span class="cpanel-count">{n_located}</span></h2>
        {map_svg}
        <p class="cpanel-note">{n_located} 個有可靠座標的事件；點擊光點開事件頁。</p>
      </section>
      </div>
    </details>
  </div>
</section>
<div class="wrap">{ad_slot("a")}</div>
<script type="application/json" id="random-cards-data">{json.dumps(cards, ensure_ascii=False)}</script>
"""
    return page(rel, "UAP 機密資料庫 — 訊號監察台",
                f"UAP 機密資料庫控制台：{n_events} 個事件、{n_videos} 段官方影片、{n_images} 張影像、{n_docs} 份文件，一按跳去影片、圖片、事件、文件、時間軸與地圖。",
                body, main_class="console-page")


def build_home(events, documents, sources):
    rel = "home.html"
    featured = [e for e in events if e.get("featured")][:6]
    cards = []
    for e in featured:
        p = prefix(rel)
        loc = e["location"]["place"] if e.get("location") else "位置未確認"
        cards.append(f"""<a class="card" href="{p}cases/{esc(e['slug'])}.html">
  <div class="card-top"><span class="card-id">{esc(e['id'])}</span>{status_badge(e['status'])}</div>
  <h3>{esc(e['title'])}</h3>
  <p class="clamp">{esc(e['summary'])}</p>
  <div class="card-meta"><span>{esc(date_label(e))}</span><span>{esc(loc)}</span></div>
</a>""")

    media = load("media.json")
    footage_cards = []
    for v in [x for x in media.get("videos", []) if x.get("event_id") in ("UAP-001", "UAP-002", "UAP-003")][:3]:
        footage_cards.append(f"""<a class="footage-card" href="{prefix(rel)}gallery/videos.html#video-{esc(v['id'])}">
  <div class="footage-poster"><img src="{prefix(rel)}{esc(v['poster'])}" alt="{esc(v['alt'])}" loading="lazy"><span class="footage-play" aria-hidden="true">▶</span><span class="footage-label">OFFICIAL FOOTAGE</span></div>
  <div class="footage-info"><span class="mono">{esc(v['published_at'])} · {esc(v['publisher'])}</span><h3>{esc(v['title'])}</h3><span class="footage-link">查看影片及來源 ↗</span></div>
</a>""")

    # A curated cross-section of event imagery for the homepage. Each item keeps its
    # original role label so context/location photos are never mistaken for evidence.
    home_visual_ids = [
        "ctx-lake-cote-1971", "ctx-mcminnville-1950", "ctx-uss-russell-2019",
        "ctx-uss-omaha-2019", "ctx-alamogordo-1957", "ctx-cecconi-1979",
        "ctx-canary-1976-a", "ctx-canary-1976-b", "ctx-rhodes-1947",
        "ctx-passaic-1952", "ctx-muszyna-1958", "ctx-mcminnville-1950-b",
    ]
    home_visuals = [im for iid in home_visual_ids
                    for im in public_context_images(media) if im.get("id") == iid]
    event_by_id = {e["id"]: e for e in events}
    home_visual_cards = []
    for im in home_visuals:
        event_id = (im.get("event_ids") or [""])[0]
        event = event_by_id.get(event_id)
        if not event:
            continue
        role = MEDIA_ROLE.get(im.get("role", ""), "LOCATION / CONTEXT PHOTO")
        home_visual_cards.append(f"""<a class="home-image-card" href="{prefix(rel)}cases/{esc(event['slug'])}.html">
  <div class="home-image-frame"><img src="{esc(ctx_src(im, prefix(rel)))}" alt="{esc(im['alt'])}" loading="lazy"><span data-role="{esc(im.get("role", ""))}">{esc(role)}</span></div>
  <div class="home-image-copy"><h3>{esc(im['title'])}</h3><p>{esc(im['description'])}</p><small>{esc(im['credit'])} · {esc(im['license'])}</small>
    {f'<small class="home-image-rights">權利說明：{esc(im["rights_note"])}</small>' if im.get("rights_note") else ""}
    <b>閱讀事件 {esc(event_id)} ↗</b></div>
</a>""")
    phoenix_hero = next((im for im in media.get("context_images", [])
                         if im.get("id") == "ctx-phoenix-1997-still"), None)

    docs = []
    for d in sorted(documents, key=lambda x: (x.get("published_at") or ""), reverse=True)[:6]:
        s = src_by_id(sources)[d["source_id"]]
        docs.append(f"""<li class="doc-item" id="{esc(d['id'])}">
  <a href="{esc(s['url'])}" target="_blank" rel="noopener noreferrer">{esc(d['title'])}</a>
  <div class="doc-meta"><span>{esc(d['publisher'])}</span><span>{esc(DOC_TYPE.get(d['document_type'], d['document_type']))}</span><span>{esc(d.get('published_at') or '日期不詳')}</span></div>
  <p class="doc-summary">{esc(d['summary'])}</p>
</li>""")

    explore = [
        ("cases/index.html", "事件資料庫", f"{len(events)} 個個案，可按狀態、地區、證據類型篩選"),
        ("documents/index.html", "官方文件", "AARO、ODNI、NASA、國會與檔案館來源"),
        ("gallery/images.html", "圖片庫", "目擊者影像、官方檔案、會議紀錄及地點背景照片，附來源與授權狀態"),
        ("gallery/videos.html", "影片庫", "三段官方海軍 UAP 影片"),
        ("timeline.html", "時間線", "按年份看事件與文件"),
        ("map.html", "事件地圖", "只標示有可靠區域座標的事件"),
        ("phenomena.html", "現象分類", "按觀測描述分類，另設民間主張專區"),
        ("research.html", "研究方法", "如何閱讀官方報告與感測器數據"),
    ]
    ex = "".join(
        f'<a href="{prefix(rel)}{h}"><span class="n">{i+1:02d}</span><span class="t">{t}</span><span class="d">{d}</span></a>'
        for i, (h, t, d) in enumerate(explore))

    home_title = "UAP 機密資料庫 — 官方 UAP 檔案資料庫與事件探索"
    body = f"""
<section class="hero hero--shot">
  <div class="wrap">
    <a class="hero-shot" href="{prefix(rel)}cases/phoenix-lights-1997.html" aria-label="閱讀 Phoenix Lights 1997 事件；圖片為未經獨立核實的目擊者影像">
      <img src="{esc(ctx_src(phoenix_hero, prefix(rel)) if phoenix_hero else '')}" alt="{esc(phoenix_hero['alt'] if phoenix_hero else 'Phoenix Lights witness image')}" fetchpriority="high">
      <span class="hero-shot-tag"><span>WITNESS IMAGE · UNVERIFIED</span><span>PHOENIX · 1997</span></span>
      <span class="hero-shot-copy">
        <span class="hero-shot-eyebrow"><span class="live-dot"></span>INDEPENDENT UAP EVIDENCE ARCHIVE</span>
        <h1 class="hero-shot-title">鳳凰城之光：多地目擊報告與不同解釋。<em>部分光點被解釋為軍事照明彈；大型 V 形結構的目擊描述仍缺乏足夠資料確認。</em></h1>
        <span class="hero-shot-cta">閱讀 Phoenix Lights 事件 →</span>
      </span>
    </a>
    <form class="search-box hero-search" data-search-form data-target="{prefix(rel)}search.html" role="search">
      <label class="sr-only" for="hero-q">搜尋事件、文件或機構</label>
      <input id="hero-q" type="search" name="q" placeholder="搜尋事件、影片、文件…" autocomplete="off">
      <button class="btn" type="submit">搜尋檔案</button>
    </form>
    <div class="hero-actions">
      <a class="btn" href="{prefix(rel)}gallery/videos.html">觀看官方影片 <span aria-hidden="true">→</span></a>
      <a class="btn btn-ghost" href="{prefix(rel)}gallery/images.html">探索 UFO 影像</a>
      <a class="btn btn-ghost" href="{prefix(rel)}cases/index.html">探索全部事件</a>
    </div>
    <div class="hero-proof"><span>PUBLICLY RELEASED</span><span>•</span><span>SOURCE-REFERENCED</span><span>•</span><span>INDEPENDENT ARCHIVE</span></div>
  </div>
</section>
<div class="wrap">
  <div class="trust" aria-label="資料來源機構">
    <span><b>資料來源</b></span>
    <span>U.S. DoD</span>
    <span>ODNI</span>
    <span>AARO</span>
    <span>NASA</span>
    <span>NARA</span>
    <span>國會紀錄</span>
    <span>獨立整理，非官方網站</span>
  </div>

  <section class="section home-visual-section">
    <div class="section-head">
      <div><p class="kicker">Image records &amp; context</p><h2>影像與歷史照片</h2><p class="section-intro">官方公開影像、目擊者影像及地點背景照片分開標示；每項均附來源與證據限制。</p></div>
      <a href="{prefix(rel)}gallery/images.html">探索全部圖片 →</a>
    </div>
    <div class="home-image-grid">{''.join(home_visual_cards)}</div>
    <p class="home-image-note">影像類型及證據狀態各有不同；「WITNESS IMAGE · UNVERIFIED」表示未經獨立核實。點擊卡片可閱讀事件背景、來源及授權資料。</p>
  </section>

  <section class="section official-footage-section">
    <div class="section-head">
      <div><p class="kicker">Declassified video archive</p><h2>官方公開影像</h2><p class="section-intro">由美國國防部確認為真實海軍影像的三段公開影片。影片真實性與畫面物體身份判斷分開處理。</p></div>
      <a href="{prefix(rel)}gallery/videos.html">全部影片及來源 →</a>
    </div>
    <div class="footage-grid">{''.join(footage_cards)}</div>
  </section>

  <section class="section">
    <div class="section-head">
      <div><p class="kicker">Featured cases</p><h2>精選事件</h2></div>
      <a href="{prefix(rel)}cases/index.html">全部 {len(events)} 個事件 →</a>
    </div>
    <div class="grid grid-3">{''.join(cards)}</div>
  </section>

  <section class="section">
    <div class="section-head">
      <div><p class="kicker">Latest documents</p><h2>最新官方文件</h2></div>
      <a href="{prefix(rel)}documents/index.html">文件索引 →</a>
    </div>
    <ul class="doc-list">{''.join(docs)}</ul>
  </section>

  <section class="section">
    <div class="section-head">
      <div><p class="kicker">Explore</p><h2>探索資料庫</h2></div>
    </div>
    <div class="explore">{ex}</div>
  </section>

  <section class="section">
    <div class="section-head">
      <div><p class="kicker">Methodology</p><h2>官方文件存在 ≠ 成因已確認</h2></div>
    </div>
    <div class="grid grid-2">
      <div class="card">
        <h3>「官方紀錄」代表什麼</h3>
        <p>意思是有政府機構發布或確認過某份文件、某段影片、某個計劃存在。例如國防部 2020 年確認三段海軍影片屬真實影像。</p>
      </div>
      <div class="card">
        <h3>「未解」代表什麼</h3>
        <p>意思是公開資料不足以確定成因——不代表外星來源，亦不代表件東西一定是技術異常。每宗事件都要逐項看來源。</p>
      </div>
    </div>
    <div class="callout" style="margin-top:16px">
      <p>每個事件都有六種可信度標籤之一：官方紀錄、已解釋、未解、目擊者聲稱、研究假說、來源待核實。<a href="{prefix(rel)}methodology.html">看完整定義 →</a></p>
    </div>
  </section>

</div>
"""
    title = home_title
    desc = f"獨立的 UAP 公開資料庫：整理美國國防部、ODNI、AARO、NASA 等官方文件與 {len(events)} 個事件個案，附來源、可信度標籤、時間線與地圖。"
    return page(rel, title, desc, body)


SHAPE_LABELS = {
    "disc": "圓盤／碟形",
    "oval": "橢圓／膠囊形",
    "v_formation": "V 形／楔形",
    "lights": "發光點／燈光",
    "sphere": "球體／光球",
    "humanoid": "人形／類人生物",
    "cigar": "雪茄／長條形",
    "triangle": "三角形",
    "beam": "光束／光柱",
    "dark_object": "深色不規則物體",
    "smoke": "煙霧狀",
    "geometric": "幾何形",
}


def build_cases_list(events, sources, collection=None):
    rel = "cases/index.html" if collection is None else (
        "cases/official-records.html" if collection == "official_records" else "cases/civilian-lore.html")
    p = prefix(rel)
    collection_meta = {
        "official_records": {
            "title": "官方紀錄",
            "kicker": "OFFICIAL RECORDS",
            "lede": "收錄有政府、軍方、官方調查、公開檔案或正式紀錄可追溯的事件與觀測。官方紀錄證明的是相關事件或文件曾被記錄，不代表外星來源已獲證實。",
            "desc": "有官方文件、調查、軍方觀測、公開檔案或正式紀錄可追溯的 UAP 事件。官方紀錄不等於確認外星來源。",
        },
        "civilian_lore_claims": {
            "title": "民間傳說與主張",
            "kicker": "CIVILIAN LORE & CLAIMS",
            "lede": "收錄目擊者故事、民間研究、歷史傳聞、接觸主張及長期受到 UFO 文化關注的事件。未獲官方確認不代表虛假；每個故事都會保留可追查來源及證據限制。",
            "desc": "UFO 民間傳說、目擊者故事、歷史主張及民間研究；清楚區分來源、記錄與未獲證實的解讀。",
        },
    }
    selected = collection_meta.get(collection)
    listed = [e for e in events if not collection or collection in e.get("collections", [])]
    media = load("media.json")
    video_ids = {v["event_id"] for v in media.get("videos", [])}
    video_ids.add("UAP-004")  # the declassification case links to the three released Navy videos
    image_ids = {im["event_id"] for im in media.get("images", []) if im.get("event_id")}
    for im in public_context_images(media):
        image_ids.update(im.get("event_ids", []))
    video_by_event = {}
    for v in media.get("videos", []):
        video_by_event.setdefault(v["event_id"], v)
    _prio = {"witness_image_unverified": 1, "official_archive_photo": 2,
             "location_context_photo": 3, "document_image": 4}
    img_cands = {}
    for v in media.get("videos", []):
        img_cands.setdefault(v["event_id"], []).append((f'{p}{v["poster"]}', v["alt"], 0))
    for im in sorted(public_context_images(media), key=lambda x: _prio.get(x.get("role"), 5)):
        for eid in im.get("event_ids", []):
            img_cands.setdefault(eid, []).append((ctx_src(im, p), im["alt"], _prio.get(im.get("role"), 5)))
    for k in img_cands:
        img_cands[k].sort(key=lambda t: t[2])
    ctx_by_event = {}
    for im in public_context_images(media):
        for eid in im.get("event_ids", []):
            ctx_by_event.setdefault(eid, im)

    cards = []
    _used_img = set()
    for e in sorted(listed, key=lambda x: x["date"], reverse=True):
        loc = e["location"]["place"] if e.get("location") else "位置未確認"
        evidence = " ".join(e.get("evidence_types") or [])
        video = video_by_event.get(e["id"])
        if e["id"] == "UAP-004" and not video:
            video = media.get("videos", [None])[0]
        img = img_alt = ""
        cands = list(img_cands.get(e["id"], []))
        if video and not cands:
            cands = [(f'{p}{video["poster"]}', video["alt"], 0)]
        for c_img, c_alt, _pr in cands:
            if c_img not in _used_img:
                img = esc(c_img); img_alt = esc(c_alt); _used_img.add(c_img)
                break
        shapes = " ".join(e.get("shape_tags") or [])
        available = " ".join(x for x, ok in (("image", e["id"] in image_ids), ("video", e["id"] in video_ids)) if ok)
        country = e.get("location", {}).get("country_code", "") if e.get("location") else ""
        year = (e.get("date") or "")[:4]
        search = " ".join([e["id"], e["title"], e["summary"], " ".join(e.get("tags", [])), loc, STATUS.get(e["status"], ""), " ".join(e.get("shape_tags") or [])]).lower()
        if not img:
            img = f'{p}assets/images/posters/no-imagery-archive.webp'
            img_alt = "未有影像紀錄的檔案佔位圖"
        img_html = f'<img class="cc2-img" src="{img}" alt="{img_alt}" loading="lazy">'
        cards.append(f"""<details class="case-card case-card2" data-id="{esc(e['id'])}" data-status="{esc(e['status'])}" data-region="{esc(e['location']['region'] if e.get('location') else '')}" data-country="{esc(country)}" data-year="{esc(year)}" data-shapes="{esc(shapes)}" data-media="{esc(available)}" data-evidence="{esc(evidence)}" data-collections="{esc(' '.join(e.get('collections') or []))}" data-sortdate="{esc(e['date'])}" data-updated="{esc(e['last_verified'])}" data-search="{esc(search)}">
  <summary class="cc2-sum">
    {img_html}<span class="cc2-veil" aria-hidden="true"></span>
    <span class="cc2-status">{status_badge(e['status'])}</span>
    <span class="cc2-head">
      <span class="cc2-id">{esc(e['id'])}</span>
      <span class="cc2-title">{esc(e['title'])}</span>
      <span class="cc2-date">{esc(date_label(e))}</span>
    </span>
    <span class="cc2-arrow" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 6l6 6-6 6"/></svg></span>
  </summary>
  <div class="cc2-body">
    <p class="cc2-text">{esc(e['summary'])}</p>
    <div class="card-meta"><span>{esc(loc)}</span></div>
    <a class="cc2-open" href="{p}cases/{esc(e['slug'])}.html">開啟事件檔案 →</a>
  </div>
</details>""")

    status_chips = '<button class="chip" type="button" data-status="" aria-pressed="true">全部</button>' + "".join(
        f'<button class="chip" type="button" data-status="{k}" aria-pressed="false">{STATUS[k]}</button>' for k in STATUS)
    legend_items = "".join(
        f'<li><span class="status status--{k}">{STATUS[k]}</span><span>{STATUS_DEF[k]}</span></li>' for k in STATUS)

    regions = sorted({e["location"]["region"] for e in listed if e.get("location")})
    region_opts = '<option value="">全部地區</option>' + "".join(
        f'<option value="{r}">{REGION.get(r, r)}</option>' for r in regions)
    countries = sorted({(e.get("location") or {}).get("country_code"): (e.get("location") or {}).get("country")
                        for e in listed if (e.get("location") or {}).get("country_code")}.items(), key=lambda x: x[1] or x[0])
    country_opts = '<option value="">全部國家／地區</option>' + "".join(
        f'<option value="{esc(code)}">{esc(name)}</option>' for code, name in countries)
    years = sorted({(e.get("date") or "")[:4] for e in listed if (e.get("date") or "")[:4].isdigit()}, reverse=True)
    year_opts = '<option value="">全部年份</option>' + "".join(f'<option value="{y}">{y}</option>' for y in years)
    shapes = sorted({tag for e in listed for tag in (e.get("shape_tags") or [])})
    shape_opts = '<option value="">全部外觀描述</option>' + "".join(
        f'<option value="{esc(k)}">{esc(SHAPE_LABELS.get(k, k))}</option>' for k in shapes)
    ev_opts = '<option value="">全部證據類型</option>' + "".join(
        f'<option value="{k}">{v}</option>' for k, v in EVIDENCE.items())

    official_n = sum(1 for e in events if "official_records" in e.get("collections", []))
    civilian_n = sum(1 for e in events if "civilian_lore_claims" in e.get("collections", []))
    collection_links = ""
    tabs = [("official_records", "官方紀錄", official_n, "cases/official-records.html"),
            ("civilian_lore_claims", "民間傳說與主張", civilian_n, "cases/civilian-lore.html")]
    parts = []
    for key, label, n, href in tabs:
        if collection is None:
            parts.append(f'<a class="ctab" href="{p}{href}" data-collection="{key}" aria-pressed="false"><span>{label}</span><b>{n}</b></a>')
        else:
            cur = ' aria-current="page" data-active="1"' if key == collection else ""
            parts.append(f'<a class="ctab ct{" ct--on" if key == collection else ""}" href="{p}{href}"{cur}><span>{label}</span><b>{n}</b></a>')
    collection_links = f"""
  <div class="ctabs" role="group" aria-label="事件分類">
    {''.join(parts)}
  </div>"""
    title = selected["title"] if selected else "事件資料庫"
    kicker = selected["kicker"] if selected else f"CASES · {len(listed)}"
    intro = selected["lede"] if selected else "選擇官方紀錄或民間傳說與主張，再按國家、年份、外觀及影像篩選。分類反映資料來源及故事脈絡，並非真偽判定。"
    back = f'<p><a class="text-link" href="{p}cases/index.html">← 返回全部事件</a></p>' if selected else ""
    body = f"""
<header class="cases-hero">
  <img class="cases-hero-img" src="{p}assets/images/hero/gimbal-hero.webp" alt="官方公開 UAP 影片畫面" loading="eager">
  <span class="cases-hero-veil" aria-hidden="true"></span>
  <div class="wrap cases-hero-in">
    <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>{title}</span></nav>
    <p class="kicker">{kicker}</p>
    <h1>{title}</h1>
    <p class="lede">{intro}</p>
    {back}
    <div class="chero-search" role="search">
      <label class="sr-only" for="case-q">搜尋事件</label>
      <input class="input" id="case-q" type="search" placeholder="搜尋事件…" autocomplete="off">
      <details class="cfilters">
        <summary aria-label="篩選條件" title="篩選"><svg class="chero-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary>
        <div class="cfilters-panel">
          <p class="cf-label">排序</p>
          <select class="select" id="case-sort">
            <option value="new">最新</option>
            <option value="old">最舊</option>
            <option value="updated">最近更新</option>
          </select>
          <p class="cf-label">狀態</p>
          <div class="toolbar-row" id="status-chips" role="group" aria-label="按狀態篩選">{status_chips}</div>
          <p class="cf-label">篩選</p>
          <div class="cf-grid">
            <select class="select" id="case-country" aria-label="國家／地區">{country_opts}</select>
            <select class="select" id="case-year" aria-label="年份">{year_opts}</select>
            <select class="select" id="case-region" aria-label="大洲／地區">{region_opts}</select>
            <select class="select" id="case-shape" aria-label="目擊外觀描述">{shape_opts}</select>
            <select class="select" id="case-media" aria-label="影像可用性">
              <option value="">全部影像狀態</option><option value="image">有圖片</option><option value="video">有影片</option><option value="both">有圖片及影片</option><option value="none">暫無圖片／影片</option>
            </select>
            <select class="select" id="case-evidence" aria-label="證據類型">{ev_opts}</select>
          </div>
          <div class="cf-actions">
            <button class="chip" type="button" id="case-fav" aria-pressed="false">只看收藏</button>
            <button class="btn btn-ghost btn-sm" type="button" id="case-reset">清除篩選</button>
          </div>
        </div>
      </details>
    </div>
  </div>
</header>
<div class="wrap cases-body">
  {collection_links}
  <div class="cfolder">
  <div id="case-list" class="grid grid-3">{''.join(cards)}</div>
  <div class="empty hidden" id="case-empty">沒有符合條件的事件。<button class="btn btn-ghost btn-sm" type="button">清除篩選</button></div>
  <noscript><p class="note">搜尋與篩選需要 JavaScript；上面已列出全部 {len(listed)} 個事件，可直接點擊閱讀。</p></noscript>
  </div>
  <details class="status-legend">
    <summary>這六種狀態是甚麼意思？</summary>
    <ul>{legend_items}</ul>
  </details>
  <div class="cc-nav" id="cc-nav" hidden>
    <button type="button" id="cc-prev" aria-label="上一個事件">▲</button>
    <button type="button" id="cc-next" aria-label="下一個事件">▼</button>
  </div>
  {ad_slot("c")}
</div>
"""
    desc = selected["desc"] if selected else f"{len(listed)} 個 UAP 事件個案，按官方紀錄、民間傳說與主張、國家、年份、目擊外觀及影像可用性探索。"
    return page(rel, f"{title} — UAP 機密資料庫", desc, body, main_class="cases-page",
                extra_scripts=("assets/js/storage.js", "assets/js/cases.js"))


def build_case_page(e, events, sources, documents=None):
    rel = f"cases/{e['slug']}.html"
    p = prefix(rel)
    ev = e
    media = load("media.json")
    case_videos = [v for v in media.get("videos", []) if v.get("event_id") == ev["id"]]
    if ev["id"] == "UAP-004":
        # UAP-004 is the Pentagon release of the three Navy videos; those
        # videos are filed under UAP-001/002/003, so show exactly those three.
        case_videos = [v for v in media.get("videos", [])
                       if v.get("event_id") in ("UAP-001", "UAP-002", "UAP-003")]
    context_images = [im for im in public_context_images(media) if ev["id"] in im.get("event_ids", [])]
    context_preview = ""
    if len(context_images) > 1:
        context_cards = "".join(
            f'<figure class="case-context-card">'
            f'<img src="{esc(ctx_src(im, p))}" alt="{esc(im["alt"])}" loading="lazy">'
            f'<figcaption><b data-role="{esc(im.get("role", ""))}">{esc(MEDIA_ROLE.get(im.get("role",""), "地點／背景照片"))}</b><strong>{esc(im["title"])}</strong><small>{esc(im["description"])}</small>'
            f'<small class="case-context-meta">{esc(im["credit"])} · {esc(im["license"])}</small>'
            + (f'<details class="case-context-rights"><summary>權利說明／來源鏈（展開）</summary><p>{esc(im["rights_note"])}</p></details>' if im.get("rights_note") else "")
            + f'<a class="ce-src" href="{esc(im["source_url"])}" target="_blank" rel="noopener noreferrer">原始來源 ↗</a>'
            + (f'<a class="ce-src archive-record-link" href="{esc(im["archive_record_url"])}" target="_blank" rel="noopener noreferrer">NARA 館藏紀錄 ↗</a>' if im.get("archive_record_url") else "")
            + f'</figcaption></figure>'
            for im in context_images[1:]
        )
        context_preview = f'<section class="case-evidence-grid" aria-label="檔案及現場背景照片">{context_cards}</section>'
    evidence_preview = ""
    if case_videos:
        evidence_cards = "".join(
            f'<a class="case-evidence-card" href="{p}gallery/videos.html#video-{esc(v["id"])}">'
            f'<img src="{p}{esc(v["poster"])}" alt="{esc(v["alt"])}">'
            f'<span><b>OFFICIAL RELEASED FOOTAGE</b><strong>{esc(v["title"])}</strong><small>觀看影片 ↗</small></span></a>'
            for v in case_videos
        )
        evidence_preview = f'<section class="case-evidence-grid">{evidence_cards}</section>'
    hero_fig = ""
    if context_images:
        h0 = context_images[0]
        hero_fig = (f'<figure class="case-hero"><img src="{esc(ctx_src(h0, p))}" alt="{esc(h0["alt"])}" fetchpriority="high">'
                    f'<figcaption><span class="case-hero-tag" data-role="{esc(h0.get("role", ""))}">{esc(MEDIA_ROLE.get(h0.get("role", ""), "地點／背景照片"))}</span>'
                    f'<strong>{esc(h0["title"])}</strong>'
                    f'<small class="case-context-meta">{esc(h0["credit"])} · {esc(h0["license"])}</small>'
                    + (f'<details class="case-context-rights"><summary>權利說明／來源鏈（展開）</summary><p>{esc(h0["rights_note"])}</p></details>' if h0.get("rights_note") else "")
                    + f'<a class="ce-src" href="{esc(h0["source_url"])}" target="_blank" rel="noopener noreferrer">原始來源 ↗</a>'
                    + (f'<a class="ce-src archive-record-link" href="{esc(h0["archive_record_url"])}" target="_blank" rel="noopener noreferrer">NARA 館藏紀錄 ↗</a>' if h0.get("archive_record_url") else "")
                    + '</figcaption></figure>')
    elif case_videos:
        v0 = case_videos[0]
        hero_fig = (f'<figure class="case-hero"><img src="{p}{esc(v0["poster"])}" alt="{esc(v0["alt"])}" fetchpriority="high">'
                    f'<figcaption><span class="case-hero-tag">OFFICIAL RELEASED FOOTAGE</span>'
                    f'<span>{esc(v0["title"])}</span></figcaption></figure>')
    if not case_videos:
        evidence_preview += '<p class="note no-event-media">NO VERIFIED EVENT IMAGE — 現時未找到可核實的事件原始影像；以下是官方檔案或地點背景照片，不代表事件證據。</p>'
    next_html = next_reads(ev, events, p)
    srcs = ev.get("sources") or []
    loc = ev.get("location")
    loc_txt = loc["place"] if loc else "位置未確認"
    loc_note = (loc.get("note") or "") if loc else ""
    ev_labels = "、".join(EVIDENCE.get(t, t) for t in ev.get("evidence_types") or []) or "—"
    facts = [
        ("日期", date_label(ev), "日期精度：" + {"day": "日", "month": "月", "year": "年", "range": "日期範圍", "unknown": "不詳"}.get(ev["date_precision"], ev["date_precision"])),
        ("地點", loc_txt, loc_note),
        ("狀態", STATUS.get(ev["status"], ev["status"]) + "（" + STATUS_EN.get(ev["status"], "") + "）", ev.get("status_note") or ""),
        ("證據類型", ev_labels, ""),
        ("首次加入", ev["first_added"], "最後核實：" + ev["last_verified"]),
    ]
    facts_html = "".join(
        f'<div class="fact"><dt>{esc(k)}</dt><dd>{esc(v)}'
        + (f'<span class="note" style="display:block">{esc(n)}</span>' if n else "")
        + "</dd></div>"
        for k, v, n in facts)

    timeline = ""
    if ev.get("timeline"):
        timeline = '<div class="callout"><h3>事件時間線</h3><ul>' + "".join(
            f'<li><span class="mono">{esc(t["date"])}</span> — {esc(t["text"])}</li>' for t in ev["timeline"]) + "</ul></div>"
    has_official_collection = "official_records" in (ev.get("collections") or [])
    official_kicker = "OFFICIAL RECORD" if has_official_collection else "RECORDS REVIEW"
    official_heading = "官方調查結果" if has_official_collection else "官方資料檢視"
    official = (f'<section class="case-official-findings"><p class="case-section-kicker">{official_kicker}</p><h2>{official_heading}</h2><p>{esc(ev["official_findings"])}</p></section>'
                if ev.get("official_findings") else f'<section class="case-official-findings case-official-findings--empty"><p class="case-section-kicker">{official_kicker}</p><h2>{official_heading}</h2><p class="note">現時未有公開官方報告就本事件作出結論。</p></section>')
    open_q = "".join(f"<li>{esc(x)}</li>" for x in ev.get("open_questions") or []) or "<li>未記錄</li>"
    alts = "".join(f"<li>{esc(x)}</li>" for x in ev.get("alternative_explanations") or []) or "<li>未記錄</li>"
    smap = src_by_id(sources)
    limits = []
    dp_txt = {
        "month": "日期只精確至月份，未有公開資料確認具體日期。",
        "year": "日期只精確至年份，未有公開資料確認具體日期。",
        "range": "日期為一個範圍，未有公開資料確認具體日期。",
        "unknown": "公開資料未能確認事發日期。",
    }.get(ev.get("date_precision"))
    if dp_txt:
        limits.append(dp_txt)
    if not ev.get("location"):
        limits.append("事發地點未有可靠公開來源確認。")
    elif (ev["location"].get("note") or "").strip():
        limits.append(ev["location"]["note"])
    if not ev.get("official_findings"):
        limits.append("現時未有公開官方報告就本事件作出結論。")
    if any((smap.get(s) or {}).get("link_state", "ok") != "ok" for s in srcs):
        limits.append("部分來源原站阻擋自動存取（403），需以存檔版本查閱。")
    limits.append("本條目只整理可追溯的公開資料；最後核實日期見下方，其後的新資料未包括在內。")
    limits_html = "".join(f"<li>{esc(x)}</li>" for x in limits)
    _loc = ev.get("location") or {}
    _coords = (f'{_loc["lat"]}, {_loc["lon"]}'
               if _loc.get("lat") is not None and _loc.get("lon") is not None else "未標明")
    _rows = [
        ("事件代碼", ev["id"]),
        ("日期精度", str(ev.get("date_precision") or "unknown")),
        ("座標精度", str(_loc.get("precision") or "未標明")),
        ("座標", _coords),
        ("證據等級", str(ev.get("evidence_level") or "")),
        ("證據類型", ", ".join(ev.get("evidence_types") or []) or "—"),
        ("首次加入", ev["first_added"]),
        ("最後核實", ev["last_verified"]),
        ("來源數", str(len(srcs))),
    ]
    _cite_url = f'{SITE}cases/{ev["slug"]}.html'
    research_html = (
        '<section class="research-only" id="research-data">'
        '<h2>研究者資料</h2>'
        '<dl class="research-meta">'
        + "".join(f'<div><dt>{esc(k)}</dt><dd class="mono">{esc(v)}</dd></div>' for k, v in _rows)
        + '</dl>'
        '<p class="research-cite"><b>引用格式</b></p>'
        f'<p class="research-cite-line mono"><span>UAP 機密資料庫</span> · {esc(ev["last_verified"])} · '
        f'<a href="{esc(_cite_url)}">{esc(_cite_url)}</a></p>'
        '</section>'
    )
    tags = "".join(f'<a class="tag" href="{p}cases/index.html?q={esc(t)}">{esc(t)}</a> ' for t in ev.get("tags") or [])
    docs_by_src = {}
    for d in (documents or []):
        docs_by_src.setdefault(d.get("source_id"), []).append(d)

    def doc_link_for(sid):
        ds = docs_by_src.get(sid) or []
        if not ds:
            return ""
        links = "、".join(
            f'<a href="{p}documents/index.html#{esc(d["id"])}">{esc(d["title"])}</a>' for d in ds)
        return f' · <span class="src-related"><span>相關文件</span>：{links}</span>'

    src_list = "".join(source_block(s, sources, doc_link_for(s)) for s in srcs) or '<li class="note">暫時未有可公開查閱的來源；本條目列為「來源待核實」。</li>'
    related = ""
    rel_items = []
    for rid in ev.get("related") or []:
        r = next((x for x in events if x["id"] == rid), None)
        if r:
            rel_items.append(f'<li><a href="{p}cases/{esc(r["slug"])}.html"><span class="card-id">{esc(r["id"])}</span> {esc(r["title"])}</a></li>')
    if rel_items:
        related = '<h2>相關事件</h2><ul class="related-list">' + "".join(rel_items) + "</ul>"

    ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": ev["title"],
        "description": ev["summary"],
        "datePublished": ev["first_added"],
        "dateModified": ev["last_verified"],
        "inLanguage": "zh-Hant",
        "isPartOf": {"@type": "WebSite", "name": "UAP 機密資料庫", "url": SITE},
    }

    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <a href="{p}cases/index.html">事件資料庫</a> / <span>{esc(ev['id'])}</span></nav>
  <article>
    <header class="case-head">
      <div class="card-top"><span class="card-id">{esc(ev['id'])}</span>{status_badge(ev['status'])}</div>
      <h1>{esc(ev['title'])}</h1>
      <p class="case-dek">{esc(ev['summary'])}</p>
      <div class="toolbar-row">
        <button class="btn btn-ghost btn-sm" type="button" id="fav-btn" aria-pressed="false">☆ 收藏</button>
        <span class="note">收藏只會儲存在你部裝置（localStorage），不會上傳。</span>
      </div>
    </header>

    {hero_fig}
    {evidence_preview}
    {context_preview}
    <dl class="case-facts">{facts_html}</dl>

    <div class="ev-rating">
      <p class="ev-line"><span class="mono ev-chip">{esc(ev.get("evidence_level", ""))}</span> <strong>{esc(EV_LEVEL.get(ev.get("evidence_level"), ""))}</strong></p>
      <div class="ev-rating-basis"><span class="ev-rating-label">評級理由：</span><p>{esc(ev.get("evidence_basis", ""))}</p><p class="note">本站評估，不是官方分級；<a href="{p}methodology.html#evidence-levels">評級標準。</a></p></div>
    </div>

    <div class="case-body">
      <h2>已知事實</h2>
      <ul>{''.join(f'<li>{esc(x)}</li>' for x in ev.get('facts') or []) or '<li>未記錄</li>'}</ul>
      {timeline}
      {official}
      <h2>未能確認</h2>
      <ul>{open_q}</ul>
      <h2>其他合理解釋</h2>
      <ul>{alts}</ul>
      <h2>證據限制</h2>
      <ul class="evidence-limits">{limits_html}</ul>
      {research_html}
      <div class="callout callout--amber">
        <h3>編輯分析（獨立觀點）</h3>
        <p>{esc(ev['editorial_analysis'])}</p>
      </div>

      {ad_slot("b")}

      <h2>官方文件及原始來源</h2>
      <ul class="source-list">{src_list}</ul>
      <p class="note"><a href="{p}sources/index.html">查看全部來源索引 →</a></p>

      {related}

      <h2>標籤</h2>
      <div class="pill-row">{tags}</div>
      <p class="note" style="margin-top:24px">首次加入：{esc(ev['first_added'])} · 最後核實：{esc(ev['last_verified'])} · 狀態定義見<a href="{p}methodology.html">方法論</a>。</p>
      {next_html}
    </div>
  </article>
</div>
"""
    extra_head = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    fav_script = f"""
<script>
document.addEventListener('DOMContentLoaded', function(){{
  var btn=document.getElementById('fav-btn'); if(!btn||!window.UAPStore) return;
  var id={json.dumps(ev['id'])};
  function paint(){{ var on=window.UAPStore.isFavourite(id); btn.setAttribute('aria-pressed', on?'true':'false'); btn.textContent=on?'★ 已收藏':'☆ 收藏'; }}
  btn.addEventListener('click', function(){{ window.UAPStore.toggleFavourite(id); paint(); }});
  window.UAPStore.pushRecent(id); paint();
}});
</script>"""
    og_image = None
    if context_images:
        og_image = SITE + "assets/images/og/" + context_images[0]["id"] + ".jpg"
    elif case_videos:
        og_image = SITE + case_videos[0]["poster"]
    out = page(rel, ev["title"] + " — UAP 機密資料庫",
               ev["summary"][:150] + " 狀態：" + STATUS.get(ev["status"], ev["status"]) + "。",
               body, extra_scripts=("assets/js/storage.js",), extra_head=extra_head, og_type="article",
               og_image=og_image)
    return out.replace("</body>", fav_script + "\n</body>")


def build_documents(documents, sources, events=None, report_only=False):
    rel = "reports/index.html" if report_only else "documents/index.html"
    p = prefix(rel)
    smap = src_by_id(sources)
    ev_by_src = {}
    for e in (events or []):
        for sid in e.get("sources") or []:
            ev_by_src.setdefault(sid, []).append(e)
    order = {"report": 0, "statement": 1, "hearing": 2, "document_library": 3, "archive": 4, "video_record": 5, "audio_record": 5, "webpage": 6}
    selected_docs = [d for d in documents if (d.get("document_type") == "report") == report_only]
    docs = sorted(selected_docs, key=lambda d: (d.get("published_at") or "0", d.get("title") or ""), reverse=True)
    items = []
    for d in docs:
        s = smap[d["source_id"]]
        badge = f'<span class="link-state link-state--{esc(s["link_state"])}">{esc(LINK_STATE.get(s["link_state"], s["link_state"]))}</span>'
        if s["link_state"] != "ok" and s.get("archive_url"):
            links = (f'<a href="{esc(s["archive_url"])}" target="_blank" rel="noopener noreferrer">存檔版本 ↗</a>'
                     f' <span class="doc-403-hint">原站 403，建議看存檔版本</span>'
                     f' · <a class="src-orig" href="{esc(s["url"])}" target="_blank" rel="noopener noreferrer">原始來源 ↗</a>')
        else:
            arch = (f' · <a href="{esc(s["archive_url"])}" target="_blank" rel="noopener noreferrer">存檔版本 ↗</a>'
                    if s.get("archive_url") else "")
            links = f'<a href="{esc(s["url"])}" target="_blank" rel="noopener noreferrer">原始來源 ↗</a>{arch}' 
        source_type = s.get("source_type") or "reference"
        source_kind = SOURCE_TYPE.get(source_type, source_type)
        related_evs = ev_by_src.get(d["source_id"], [])
        if related_evs:
            ev_links = ('<p class="doc-related"><span>相關事件</span>：' + "、".join(
                f'<a href="{p}cases/{esc(x["slug"])}.html"><span class="card-id">{esc(x["id"])}</span> {esc(x["title"])}</a>' for x in related_evs) + '</p>')
        else:
            ev_links = '<p class="doc-related note">未有事件引用此文件。</p>'
        items.append(f"""<details class="doc-acc" id="{esc(d['id'])}" data-publisher="{esc(d.get('publisher') or '')}" data-year="{esc(str(d.get('published_at') or '')[:4])}" data-language="{esc(d.get('language') or 'unknown')}">
  <summary>
    <span class="doc-acc-title">{esc(d['title'])}</span>
    <span class="doc-acc-meta">
      <span class="doc-meta-publisher">{esc(d['publisher'])}</span>
      <span class="doc-meta-details">
        <span class="doc-meta-type">{esc(DOC_TYPE.get(d['document_type'], d['document_type']))}</span>
        <span class="doc-source-kind doc-source-kind--{esc(source_type)}">{esc(source_kind)}</span>
        <span>{esc(d.get('published_at') or '日期不詳')}</span>
        <span class="nw">檢查日期 {esc(s['checked_at'])}</span>
      </span>
    </span>
    {badge}
  </summary>
  <div class="doc-acc-body">
    <p class="doc-summary"><span class="doc-summary-label">要點</span>{esc(d['summary'])}</p>
    {doc_facts(d)}
    {ev_links}
    {f'<p class="note">{esc(d["note"])}</p>' if d.get('note') else ''}
    <p class="doc-acc-links">{links}</p>
  </div>
</details>""")
    recent = sorted(docs, key=lambda d: d.get("published_at") or "", reverse=True)[:3]
    next_docs = ('<section class="next-reads" aria-label="下一個值得看"><h2>下一個值得看</h2><ol>'
                 + "".join(f'<li><a href="#{esc(d["id"])}">{esc(d["title"])}</a></li>' for d in recent)
                 + '</ol></section>')
    body = f"""
<header class="page-hero">
  <img class="page-hero-img" src="{p}assets/images/hero/aaro-pr102-hero.webp" alt="官方公開 UAP 檔案影像" loading="eager">
  <span class="page-hero-veil" aria-hidden="true"></span>
  <div class="wrap page-hero-in">
    <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>{'報告庫' if report_only else '官方文件'}</span></nav>
    <p class="kicker">{'REPORT LIBRARY' if report_only else 'DOCUMENT ARCHIVE'} · {len(docs)}</p>
    <h1>{'UAP 報告庫' if report_only else '官方檔案庫'}</h1>
    <p class="lede">{'集中整理所有 report 類文件，保留原發布機構、年份、語言、摘要、來源狀態及相關事件。報告仍以原始文件為準；本站摘要只作導讀。' if report_only else '收錄聲明、聽證會、歷史檔案、文件庫、網頁及音訊／影片紀錄。82 份 report 類文件已獨立整理至報告庫；兩個入口共用同一份文件資料，不會重複建立紀錄。'}</p>
  </div>
</header>
<div class="wrap">
  <p class="archive-switcher"><a href="{p}{'documents/index.html' if report_only else 'reports/index.html'}">{'返回一般檔案庫' if report_only else '前往獨立報告庫'} →</a></p>
  <div class="list-toolbar" role="search"><div class="toolbar-row">
    <label class="sr-only" for="archive-search">搜尋文件</label><input class="input" id="archive-search" type="search" placeholder="搜尋標題、機構或摘要…" autocomplete="off">
    <label class="sr-only" for="archive-year">發布年份</label><select class="input" id="archive-year"><option value="">所有年份</option></select>
    <label class="sr-only" for="archive-publisher">發布機構</label><select class="input" id="archive-publisher"><option value="">所有機構</option></select>
    <label class="sr-only" for="archive-language">文件語言</label><select class="input" id="archive-language"><option value="">所有語言</option></select>
  </div><p class="result-count" id="archive-count" role="status"></p></div>
  <div class="doc-acc-tools">
    <button class="btn btn-ghost" type="button" id="doc-acc-toggle" aria-expanded="false"><span class="lbl-open">展開全部</span><span class="lbl-close">收起全部</span></button>
  </div>
  <div class="doc-acc-list">{''.join(items)}</div>
  {ad_slot("b")}
  {next_docs}
  <div class="callout" style="margin-top:24px"><p>文件內容的解讀屬原發布機構立場；本站摘要只作導讀，不構成官方結論。</p></div>
</div>
"""
    return page(rel, ("UAP 報告庫" if report_only else "官方檔案庫") + " — UAP 機密資料庫",
                ("UAP 官方及研究報告索引，按發布日期整理，附發布機構、摘要、原始來源及相關事件。" if report_only else "UAP 官方聲明、聽證會、歷史檔案及其他非報告文件索引，附原始連結與檢查日期。"),
                body, extra_scripts=("assets/js/reports.js",))


MEDIA_TYPE = {
    "ir": "紅外線（FLIR）",
    "eo": "可見光（EO）",
    "photo": "靜態影像",
    "phone": "手機翻拍（次級影像）",
    "radar": "雷達",
    "unknown": "未標明",
}
EDITED_STATUS = {
    "official_release": "官方發布版本",
    "edited": "提交者曾作數碼處理",
    "secondary": "次級影像（翻拍）",
    "unknown": "未標明",
}
MEDIA_LIMITS = {
    "ir": "紅外線感測器畫面；未附遙測數據，距離、速度與高度無法確定。",
    "phone": "手機翻拍的次級影像，畫質與細節受限。",
    "photo": "靜態影像，未能確認物體形狀。",
    "unknown": "公開資料未標明感測器類型；未附遙測數據。",
}


def media_facts(v):
    """Structured media metadata: type, capture date, release date, edit status, limits."""
    mt = v.get("media_type") or "unknown"
    rows = [
        ("類型", MEDIA_TYPE.get(mt, mt)),
        ("拍攝日期", v.get("original_date") or "未標明"),
        ("發布日期", v.get("published_at") or "未標明"),
        ("剪輯狀態", EDITED_STATUS.get(v.get("edited_status") or "unknown", "未標明")),
        ("限制", MEDIA_LIMITS.get(mt, "")),
    ]
    inner = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(val)}</dd></div>" for k, val in rows if val)
    return f'<dl class="media-facts">{inner}</dl>'


DOC_COPYRIGHT = {
    "us_gov": "美國政府作品（公共領域）",
    "third_party": "版權屬原發布者（見原始來源）",
    "unknown": "未標明",
}
DOC_REDACTION = {
    "unknown": "未標明",
    "partial": "部分內容經遮蔽",
    "redacted": "全篇遮蔽",
    "none": "未見遮蔽",
}


def doc_facts(d):
    """Structured document metadata: version, pages, redaction, copyright, limits."""
    rows = [
        ("版本", d.get("version") or "未標明"),
        ("頁數", str(d["pages"]) if d.get("pages") else "未標明"),
        ("塗黑狀態", DOC_REDACTION.get(d.get("redaction_status") or "unknown", "未標明")),
        ("版權狀態", DOC_COPYRIGHT.get(d.get("copyright_status") or "unknown", "未標明")),
    ]
    lims = []
    if "403" in (d.get("note") or ""):
        lims.append("原站阻擋自動檢查（403）；需以瀏覽器開啟，或看存檔版本。")
    if d.get("published_at") and len(str(d["published_at"])) == 4:
        lims.append("發布日期只確定為年份。")
    if not lims:
        lims.append("只整理公開版本；內容以原文件為準。")
    inner = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in rows)
    lim_html = " ".join(f"<span>{esc(x)}</span>" for x in lims)
    inner += f"<div><dt>{esc('限制')}</dt><dd>{lim_html}</dd></div>"
    return f'<dl class="media-facts doc-facts">{inner}</dl>'


def video_badge_label(video):
    """Return a precise media class; not every government-hosted clip is Navy footage."""
    video_id = video.get("id", "").lower()
    event_id = video.get("event_id", "")
    if "pursue" in video_id:
        return "PURSUE RELEASE VIDEO"
    if "aaro" in video_id:
        return "AARO RELEASED UAP VIDEO"
    if event_id in ("UAP-001", "UAP-002", "UAP-003"):
        return "OFFICIAL NAVY FOOTAGE"
    if event_id in ("UAP-007", "UAP-023"):
        return "OFFICIAL HEARING / MEETING CLIP"
    return "OFFICIAL RELEASED VIDEO"

def video_detail_badge(video):
    """Distinguish secondary recordings and processed still-image clips at card level."""
    if video.get("edited_status") == "secondary" or video.get("media_type") == "phone":
        return "SECONDARY PHONE RECORDING"
    if video.get("edited_status") == "edited" or video.get("media_type") == "photo":
        return "DIGITALLY PROCESSED STILL"
    if video.get("media_type") == "ir":
        return "INFRARED SENSOR VIDEO"
    if video.get("media_type") == "unknown":
        return "OFFICIAL VIDEO · TYPE UNSPECIFIED"
    return video_badge_label(video)


def build_videos(media, sources):
    rel = "gallery/videos.html"
    p = prefix(rel)
    cards = []
    slug_by_id = {x["id"]: x["slug"] for x in EVENTS}
    group_info = {
        "OFFICIAL NAVY FOOTAGE": ("U.S. NAVY · 美國海軍公開影像", "美國海軍公開的 FLIR1、GIMBAL 與 GOFAST 感測器影片。"),
        "AARO RELEASED UAP VIDEO": ("AARO · 美國國防部 UAP 公開影像", "按 AARO 公開報告編號整理；部分片段為手機翻拍或經數碼處理的次級影像。"),
        "OFFICIAL HEARING / MEETING CLIP": ("HEARINGS & NASA · 國會／NASA 會議片段", "曾於美國國會聽證會或 NASA 正式公開會議播放的影片。"),
        "PURSUE RELEASE VIDEO": ("PURSUE · 美國國防部公開影片", "美國國防部 PURSUE 公開批次中的感測器影片；畫面不一定能辨認目標形狀。"),
    }
    group_ids = {
        "OFFICIAL NAVY FOOTAGE": "navy-footage",
        "AARO RELEASED UAP VIDEO": "aaro-releases",
        "OFFICIAL HEARING / MEETING CLIP": "hearing-meeting-clips",
        "PURSUE RELEASE VIDEO": "pursue-releases",
    }
    group_counts = {}
    for item in media["videos"]:
        key = video_badge_label(item)
        group_counts[key] = group_counts.get(key, 0) + 1
    group_links = "".join(
        f'<a class="video-group-jump" href="#{group_ids[key]}">{esc(label)} <span>{group_counts.get(key, 0)}</span></a>'
        for key, label in [
            ("OFFICIAL NAVY FOOTAGE", "美國海軍"),
            ("AARO RELEASED UAP VIDEO", "AARO"),
            ("OFFICIAL HEARING / MEETING CLIP", "國會／NASA 會議"),
            ("PURSUE RELEASE VIDEO", "PURSUE"),
        ] if group_counts.get(key)
    )
    current_group = None
    for v in media["videos"]:
        s = src_by_id(sources).get(v["source_id"], {})
        ext = os.path.splitext(v["video"])[1].lower()
        mime_type = {".mp4": "video/mp4", ".webm": "video/webm"}.get(ext, "application/octet-stream")
        badge = video_badge_label(v)
        if badge != current_group:
            current_group = badge
            group_title, group_desc = group_info.get(badge, ("OTHER OFFICIAL RELEASES · 其他官方公開影片", "其他可追溯來源的官方公開影片。"))
            group_id = group_ids.get(badge, "other-releases")
            cards.append(f'<header class="video-group-heading" id="{group_id}"><p class="kicker">{esc(badge)} · {group_counts.get(badge, 0)} 段</p><h2>{esc(group_title)}</h2><p>{esc(group_desc)}</p></header>')
        cards.append(f"""<article class="card media-video-card" id="video-{esc(v['id'])}">
  <div class="card-top"><span class="card-id">{esc(v['id'])}</span><span class="tag">{esc(video_detail_badge(v))}</span><span class="tag">{esc(RIGHTS.get(v['rights_status'], v['rights_status']))}</span></div>
  <h3>{esc(v['title'])}</h3>
  <div class="video-frame"><video controls preload="none" playsinline poster="{p}{esc(v['poster'])}" width="640" height="360" aria-label="{esc(v['alt'])}">
    <source src="{p}{esc(v['video'])}" type="{mime_type}">
    你的瀏覽器不支援內嵌影片，請用下面的原始來源連結。
  </video></div>
  <p>{esc(v['description'])}</p>
  {media_facts(v)}
  <div class="card-meta"><span>{esc(v['publisher'])}</span><span>{esc(v['published_at'])}</span><span>{esc(v['duration_seconds'])} 秒</span></div>
  <p class="note">{esc(v['rights_note'])}</p>
  <p><a href="{esc(v['source_url'])}" target="_blank" rel="noopener noreferrer">原始來源 ↗</a> · <a href="{p}cases/{esc(slug_by_id.get(v['event_id'], ''))}.html">對應事件 {esc(v['event_id'])}</a></p>
</article>""")
    body = f"""
<header class="page-hero">
  <img class="page-hero-img" src="{p}assets/images/hero/gofast-hero.webp" alt="官方公開 UAP 影片畫面" loading="eager">
  <span class="page-hero-veil" aria-hidden="true"></span>
  <div class="wrap page-hero-in">
    <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>影片庫</span></nav>
    <p class="kicker">Videos · {len(media['videos'])}</p>
    <h1>官方影片</h1>
    <p class="lede">影片庫收錄由美國海軍、AARO 及其他美國政府部門公開，或曾於國會／NASA 正式會議播放的 UAP 相關影片。每段影片均標示發布機構、來源、片長及授權資訊；影片屬官方紀錄不代表畫面中物體身份或成因已獲確認。全部不會自動播放。</p>
  </div>
</header>
<div class="wrap">
  <div class="video-library-guide" role="note"><span class="video-library-guide__count">{len(media['videos'])} 段公開影片</span><span>選擇影片後按播放；所有影片均不會自動播放。</span><span>官方發布只確認影片來源，不代表畫面中物體身份或成因已獲證實。</span></div>
  <nav class="video-group-nav" aria-label="影片分類快速跳轉">{group_links}</nav>
  <div class="grid grid-2 video-library-grid" style="margin-top:24px">{''.join(cards)}</div>
  <div class="callout callout--amber" style="margin-top:24px">
    <p><strong>注意：</strong>影片顯示的是感測器畫面；「影片屬真實海軍影像」不等於「物體是外星飛行器」。距離與速度需要未公開的遙測數據才能計算。</p>
  </div>
  {ad_slot("c")}
</div>
"""
    return page(rel, "官方影片 — UAP 機密資料庫",
                "UAP 相關官方公開影片及正式會議播放片段，附發布機構、原始來源、片長及授權狀態。",
                body)


def build_images(media, sources):
    rel = "gallery/images.html"
    p = prefix(rel)
    slug_by_id = {x["id"]: x["slug"] for x in EVENTS}

    still_cards = []
    for im in media["images"]:
        slug = slug_by_id.get(im["event_id"], "")
        related_video = next((v for v in media.get("videos", [])
                              if v.get("source_id") and v.get("source_id") == im.get("source_id")), None)
        related_video_link = (
            f'<a href="{p}gallery/videos.html#video-{esc(related_video["id"])}">觀看對應影片 ↗</a>'
            if related_video else "")
        still_cards.append(
            f'<figure class="gcard" id="img-{esc(im["id"])}" data-gallery-role="{esc(im.get("role", ""))}" data-gallery-search="{esc(im["title"] + " " + im["description"] + " " + im["event_id"] + " " + im.get("rights_status", ""))}">'
            f'<a class="gcard-media gallery-lightbox-trigger" href="{p}{esc(im["file"])}" data-lightbox-title="{esc(im["title"])}"><img src="{p}{esc(im["file"])}" alt="{esc(im["alt"])}" loading="lazy">'
            f'<span class="gcard-tag" data-role="{esc(im.get("role", ""))}">{esc(MEDIA_ROLE.get(im.get("role", ""), "官方影片截圖"))}</span></a>'
            f'<figcaption><h3>{esc(im["title"])}</h3><p class="gcard-desc">{esc(im["description"])}</p>'
            f'<p class="gcard-meta">{esc(RIGHTS.get(im["rights_status"], im["rights_status"]))} · 檢查日期 {esc(im["checked_at"])}</p>'
            f'{media_facts(im)}'
            f'<p class="gcard-links"><a href="{esc(im["source_url"])}" target="_blank" rel="noopener noreferrer">原始來源 ↗</a>{related_video_link}<a href="{p}cases/{esc(slug)}.html">事件 {esc(im["event_id"])}</a></p></figcaption></figure>')

    def ctx_card(im):
        event_ids = [eid for eid in im.get("event_ids", []) if eid in slug_by_id]
        first_eid = event_ids[0] if event_ids else ""
        first_slug = slug_by_id.get(first_eid, "")
        event_links = "".join(
            f'<a href="{p}cases/{esc(slug_by_id[eid])}.html">{esc(eid)}</a>'
            for eid in event_ids
        )
        license_url = im.get("license_url", "")
        source_label = "原始來源／權利資料 ↗" if license_url and license_url == im.get("source_url", "") else "原始來源 ↗"
        license_link = ""
        if license_url and license_url != im.get("source_url", ""):
            license_link = (f'<a class="rights-info-link" href="{esc(license_url)}" '
                            f'target="_blank" rel="noopener noreferrer">權利資料 ↗</a>')
        return (
            f'<figure class="gcard" id="img-{esc(im["id"])}" data-gallery-role="{esc(im.get("role", ""))}" data-gallery-search="{esc(im["title"] + " " + im["description"] + " " + im.get("credit", "") + " " + " ".join(im.get("event_ids", [])) + " " + im.get("rights_note", "") + " " + im.get("license", ""))}">'
            f'<a class="gcard-media gallery-lightbox-trigger" href="{esc(ctx_src(im, p))}" data-lightbox-title="{esc(im["title"])}"><img src="{esc(ctx_src(im, p))}" alt="{esc(im["alt"])}" loading="lazy">'
            f'<span class="gcard-tag" data-role="{esc(im.get("role", ""))}">{esc(MEDIA_ROLE.get(im.get("role", ""), "地點／背景照片"))}</span></a>'
            f'<figcaption><h3>{esc(im["title"])}</h3><p class="gcard-desc">{esc(im["description"])}</p>'
            f'<p class="gcard-meta">{esc(im["credit"])} · {esc(im["license"])}</p>'
            + (f'<details class="gcard-rights-note"><summary>權利說明／來源鏈（展開）</summary><p>{esc(im["rights_note"])}</p></details>' if im.get("rights_note") else "")
            + f'<p class="gcard-links"><a href="{esc(im["source_url"])}" target="_blank" rel="noopener noreferrer">{source_label}</a>'
            + license_link
            + (f'<a class="archive-record-link" href="{esc(im["archive_record_url"])}" target="_blank" rel="noopener noreferrer">NARA 館藏紀錄 ↗</a>' if im.get("archive_record_url") else "")
            + (f'<span class="gcard-link-label">相關事件：</span>{event_links}' if event_links else "")
            + '</p></figcaption></figure>')

    ctx = public_context_images(media)
    ctx_stills = [im for im in ctx if im.get("role") == "official_video_still"]
    ufo_roles = {"official_archive_photo", "witness_image_unverified", "document_image"}
    ufo_imgs = [im for im in ctx if im.get("role") in ufo_roles]
    loc_imgs = [im for im in ctx if im.get("role") == "location_context_photo"]
    ctx_still_cards = "".join(ctx_card(im) for im in ctx_stills)
    ufo_cards = "".join(ctx_card(im) for im in ufo_imgs)
    loc_cards = "".join(ctx_card(im) for im in loc_imgs)
    total_video_stills = len(media["images"]) + len(ctx_stills)

    legacy_rows = "".join(
        f'<tr><td class="mono">{esc(x["file"])}</td><td>{esc(x["note"])}</td><td>{esc("不採用" if x["disposition"]=="not_used" else x["disposition"])}</td><td>{esc(x["reason"])}</td></tr>'
        for x in media["legacy_images"])

    total = len(media["images"]) + len(ctx)
    withheld_count = len(media.get("context_images", [])) - len(ctx)
    body = f"""
<header class="page-hero">
  <img class="page-hero-img" src="{p}assets/images/hero/usg-sa1-hero.webp" alt="官方公開 UAP 影像" loading="eager">
  <span class="page-hero-veil" aria-hidden="true"></span>
  <div class="wrap page-hero-in">
    <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>圖片庫</span></nav>
    <p class="kicker">Images · {total}</p>
    <h1>圖片庫</h1>
    <p class="lede">每一張圖都標明角色標籤、來源、署名與授權。背景照片不代表事件證據；舊站來源不明或屬插畫的圖片一律不採用（見下表）。</p>
  </div>
</header>
<div class="wrap">
  {f'<div class="callout callout--amber" role="note"><p>{withheld_count} 張圖片因權利資料仍待覆核，暫不公開載入；相關核查紀錄保留於專案研究文件，待權利狀態釐清後再評估展示。</p></div>' if withheld_count else ""}

  <section class="gallery-filter" data-gallery-filter aria-label="圖片篩選">
    <div class="gallery-filter-fields">
      <label for="gallery-filter-q">搜尋圖片</label>
      <input id="gallery-filter-q" type="search" placeholder="輸入事件、地點或圖片關鍵字" autocomplete="off">
      <label for="gallery-filter-role">影像類型</label>
      <select id="gallery-filter-role">
        <option value="">全部類型</option>
        <option value="official_archive_photo">官方檔案照片</option>
        <option value="official_video_still">官方影片截圖</option>
        <option value="document_image">文件／報告影像</option>
        <option value="witness_image_unverified">未核實目擊者影像</option>
        <option value="location_context_photo">地點背景照片</option>
      </select>
    </div>
    <p id="gallery-filter-status" class="gallery-filter-status" role="status" aria-live="polite">顯示全部 {total} 張圖片</p>
    <p class="gallery-filter-empty" data-gallery-empty hidden>找不到符合條件的圖片。</p>
  </section>

  <section class="section gallery-section" data-gallery-section>
    <div class="section-head"><div><p class="kicker">Official video stills</p><h2>官方影片截圖 <span class="count-pill">{total_video_stills}</span></h2></div></div>
    <div class="gallery-grid">{''.join(still_cards)}{ctx_still_cards}</div>
  </section>

  <section class="section gallery-section" data-gallery-section>
    <div class="section-head"><div><p class="kicker">UFO imagery &amp; archive photos</p><h2>UFO 影像與檔案照片 <span class="count-pill">{len(ufo_imgs)}</span></h2><p class="section-intro">包括官方檔案照片、文件／報告影像及未核實的目擊者影像；每張均以標籤說明來源類型，未核實影像不代表已證實 UAP。</p></div></div>
    <div class="gallery-grid">{ufo_cards}</div>
  </section>

  <section class="section gallery-section" data-gallery-section>
    <div class="section-head"><div><p class="kicker">Location / context</p><h2>地點與背景照片 <span class="count-pill">{len(loc_imgs)}</span></h2><p class="section-intro">只用來交代事發地點或背景，不當作事件證據。</p></div></div>
    <div class="gallery-grid">{loc_cards}</div>
  </section>

  <section class="section">
    <h2>舊站圖片處置</h2>
    <p class="note">以下是舊站圖片的審核結果；他們沒有被搬入新站，原檔仍然留在舊站目錄。</p>
    <div class="prose" style="max-width:none">
    <table>
      <thead><tr><th>檔案</th><th>內容</th><th>處置</th><th>原因</th></tr></thead>
      <tbody>{legacy_rows}</tbody>
    </table>
    </div>
  </section>
  {ad_slot("c")}
</div>
"""
    return page(rel, "圖片庫 — UAP 機密資料庫",
                "UAP 機密資料庫 圖片庫：官方影片截圖、UFO 影像與檔案照片，附角色標籤、來源、授權狀態與說明。",
                body, extra_scripts=('assets/js/gallery.js',))


def build_timeline(events, documents):
    rel = "timeline.html"
    p = prefix(rel)
    # build entries
    entries = []
    for e in events:
        entries.append({"date": e["date"], "end": e.get("date_end") or "", "type": "event",
                        "title": e["title"], "text": e["summary"][:120], "href": f"cases/{e['slug']}.html",
                        "status": e["status"]})
    for d in documents:
        if d.get("published_at"):
            is_report = d.get("document_type") == "report"
            entries.append({"date": d["published_at"], "end": "", "type": "report" if is_report else "document",
                            "title": d["title"], "text": d["publisher"], "href": f"{'reports' if is_report else 'documents'}/index.html#{d['id']}",
                            "status": ""})
    # normalise year
    def year_of(d):
        return d[:4]
    entries.sort(key=lambda x: x["date"])
    by_year = {}
    for en in entries:
        by_year.setdefault(year_of(en["date"]), []).append(en)

    groups = []
    for y in sorted(by_year.keys(), reverse=True):
        items = []
        for en in by_year[y]:
            search = (en["title"] + " " + en["text"] + " " + STATUS.get(en["status"], "")).lower()
            badge = f' {status_badge(en["status"])}' if en.get("status") else ' <span class="tag">文件</span>'
            _d = en["date"] or ""
            dshort = _d[5:] if len(_d) >= 10 else (_d[5:] if len(_d) == 7 else "—")
            items.append(f"""<div class="tl-item" data-type="{en['type']}" data-year="{esc(y)}" data-search="{esc(search)}">
  <div class="tl-date">{esc(dshort)}</div>
  <a href="{p}{esc(en['href'])}">{esc(en['title'])}</a>{badge}
  <p>{esc(en['text'])}</p>
</div>""")
        groups.append(f"""<section class="tl-year" data-year="{esc(y)}">
  <div class="y">{esc(y)}</div>
  <div class="tl-items">{''.join(items)}</div>
</section>""")

    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>時間線</span></nav>
  <header class="stack">
    <p class="kicker">Timeline</p>
    <h1>時間線</h1>
    <p class="lede">按日期排列事件與官方文件。日期不確定的條目會沿用事件頁的日期標示（例如只知年份／日期範圍）。</p>
  </header>
  <div class="list-toolbar" role="search">
    <div class="toolbar-row">
      <label class="sr-only" for="tl-q">搜尋時間線</label>
      <input class="input" id="tl-q" type="search" placeholder="搜尋事件或文件…" autocomplete="off">
      <div class="pill-row" id="tl-type" role="group" aria-label="類型">
        <button class="chip" type="button" data-type="event" aria-pressed="false">事件</button>
        <button class="chip" type="button" data-type="report" aria-pressed="false">報告</button>
        <button class="chip" type="button" data-type="document" aria-pressed="false">其他文件</button>
        <label class="sr-only" for="tl-year">年份</label><select class="input" id="tl-year"><option value="">所有年份</option></select>
      </div>
    </div>
    <p class="result-count" id="tl-count" role="status"></p>
  </div>
  <div id="timeline">{''.join(groups)}</div>
  <div class="empty hidden" id="tl-empty">沒有符合條件的項目。</div>
</div>
"""
    return page(rel, "時間線 — UAP 機密資料庫",
                "按年份看 UAP 事件與官方文件：由 1947 Roswell 到 2024 AARO 歷史記錄報告。",
                body, extra_scripts=("assets/js/timeline.js",))


def build_map(events):
    rel = "map.html"
    p = prefix(rel)
    try:
        with open(os.path.join(HERE, "world_path.txt"), encoding="utf-8") as f:
            world_path = f.read().strip()
    except OSError:
        world_path = ""
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>事件地圖</span></nav>
  <header class="stack">
    <p class="kicker">Map</p>
    <h1>事件地圖</h1>
    <p class="lede">只標示有可靠區域座標的事件。座標代表城市、海域或機組所在地等近似區域，不是精確事發位置；位置未確認的事件不會硬加座標。地圖空白不代表當地沒有相關傳聞或事件，只代表目前沒有可用的可靠座標。</p>
  </header>
  <div class="map-wrap" style="margin-top:24px">
    <svg id="map-svg" viewBox="0 0 1000 500" role="img" aria-label="世界地圖，標示有可靠區域座標的 UAP 事件">
      <rect width="1000" height="500" fill="none"/>
      <path class="map-land" d="{world_path}"></path>
      <g class="map-graticule">
        <path d="M0 125 H1000 M0 250 H1000 M0 375 H1000 M250 0 V500 M500 0 V500 M750 0 V500"/>
      </g>
      <g id="map-markers"></g>
    </svg>
  </div>
  <div class="map-legend">
    <span>● 事件（區域近似位置）</span><span>點擊標記或下面清單開事件頁</span><span>底圖：Natural Earth（公共領域）</span>
  </div>
  <div class="list-toolbar map-toolbar" role="search">
    <div class="toolbar-row">
      <label class="sr-only" for="map-region">地區</label><select class="input" id="map-region"><option value="">所有地區</option></select>
      <label class="sr-only" for="map-country">國家／地區</label><select class="input" id="map-country"><option value="">所有國家／地區</option></select>
      <label class="sr-only" for="map-year">年份</label><select class="input" id="map-year"><option value="">所有年份</option></select>
      <label class="sr-only" for="map-collection">資料類別</label><select class="input" id="map-collection"><option value="">所有資料類別</option><option value="official_records">官方紀錄</option><option value="civilian_lore_claims">民間傳說與主張</option></select>
    </div>
  </div>
  <p class="result-count" id="map-count" role="status" style="margin-top:12px"></p>
  <div id="map-list" class="map-list"></div>
  <div class="empty hidden" id="map-empty">未能載入地圖資料。</div>
  <div class="callout" style="margin-top:24px"><p>部分事件涉及私人目擊者或敏感設施；本站不會提供非公開的精確位置。已知區域的近似座標只作探索用途。</p></div>
</div>
"""
    return page(rel, "事件地圖 — UAP 機密資料庫",
                "有可靠區域座標的 UAP 事件世界地圖：Nimitz 外海、東岸訓練區、Roswell、Rendlesham、Westall 等。",
                body, extra_scripts=("assets/js/map.js",))


def build_phenomena(events):
    rel = "phenomena.html"
    p = prefix(rel)
    shape_defs = [
        ("lights", "光點／多個光點", "目擊者描述為單一或多個發光點；不代表已確認為固體物體。"),
        ("sphere", "球形", "描述為球體或近似球形的外觀。"),
        ("disc", "圓盤形", "描述為圓盤或扁平圓形外觀；不代表飛行器類型。"),
        ("oval", "橢圓形", "描述為橢圓、蛋形或 Tic Tac 式外觀。"),
        ("v_formation", "V 形編隊", "多個光點或物體呈 V 形排列；不等同單一大型飛行器。"),
        ("triangle", "三角形", "描述為三角形輪廓或三角形燈光排列。"),
        ("cigar", "雪茄／長條形", "描述為細長、圓柱或雪茄狀外觀。"),
        ("humanoid", "類人形", "敘述中出現類人形象；屬目擊者／傳聞描述。"),
        ("beam", "光束", "報告中提及光束或定向光線現象。"),
        ("dark_object", "深色物體", "描述為深色或輪廓不清的物體。"),
        ("smoke", "煙霧狀", "描述為煙霧、雲團或霧狀外觀。"),
        ("geometric", "幾何形", "其他幾何形狀描述；只在資料有明確標籤時顯示。"),
    ]
    cards = []
    for tag, name, desc in shape_defs:
        items = [e for e in events if tag in (e.get("shape_tags") or [])]
        if not items: continue
        links = "".join(f'<li><a href="{p}cases/{esc(e["slug"])}.html"><span class="card-id">{esc(e["id"])}</span> · {esc(e.get("date") or "")}</a></li>' for e in sorted(items, key=lambda x: (x.get("date") or "", x["id"]), reverse=True))
        cards.append(f'<article class="card shape-card" data-shape="{esc(tag)}"><h3>{esc(name)} <span class="tag">{len(items)}</span></h3><p>{esc(desc)}</p><ul class="related-list">{links}</ul></article>')
    unclassified = [e for e in events if not (e.get("shape_tags") or [])]
    unclassified_links = "".join(f'<li><a href="{p}cases/{esc(e["slug"])}.html"><span class="card-id">{esc(e["id"])}</span> · {esc(e.get("date") or "")}</a></li>' for e in sorted(unclassified, key=lambda x: (x.get("date") or "", x["id"]), reverse=True))
    unclassified_card = f'<article class="card"><h3>未作形態分類 <span class="tag">{len(unclassified)}</span></h3><p>現有公開資料未提供足夠清晰或一致的外觀描述，因此保留未分類，不作推測。</p><ul class="related-list">{unclassified_links}</ul></article>'
    lore = [e for e in events if "civilian_lore_claims" in (e.get("collections") or [])]
    lore_links = "".join(f'<li><a href="{p}cases/{esc(e["slug"])}.html"><span class="card-id">{esc(e["id"])}</span> · {esc(e.get("date") or "")}</a></li>' for e in sorted(lore, key=lambda x: (x.get("date") or "", x["id"]), reverse=True))
    folk = [("Greys（灰人）", "民間傳說中的小型灰色類人生物；屬接觸者敘述及流行文化脈絡，並非已驗證生物分類。"), ("Nordics（北歐型）", "民間傳說中高瘦、淺色頭髮的類人形象，常見於部分接觸者敘述。"), ("Reptilians（爬蟲類）", "流行文化及陰謀論敘事中的爬蟲類人形象，缺乏可驗證證據。"), ("Hybrids（混血型）", "接觸者敘述中的人類與外星混種主張，未有可驗證證據。"), ("Tall Whites（高白型）", "源自個別接觸者著作的高瘦白色類人描述。"), ("影子實體（Shadow Entities）", "部分民間超自然敘述中的人形影子描述，不能與 UAP 目擊紀錄混為一談。")]
    folk_html = "".join(f'<article class="card"><h3>{esc(n)}</h3><p>{esc(d)}</p></article>' for n, d in folk)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>形態與現象</span></nav>
  <header class="stack"><p class="kicker">Reported Shapes &amp; Phenomena</p><h1>形態與現象圖鑑</h1>
    <p class="lede">以下分類只根據事件資料中記錄的目擊者／公開資料外觀描述整理，不代表飛行器種類、物體身份或成因已獲確認。同一事件可同時出現在多個分類；資料不足時保留未分類。</p>
  </header>
  <div class="grid grid-2" style="margin-top:24px">{''.join(cards)}{unclassified_card}</div>
  <section class="section"><div class="section-head"><div><p class="kicker">Civilian Lore &amp; Claims</p><h2>民間傳說與主張事件</h2></div></div>
    <div class="callout"><p>此集合表示事件包含民間報告、目擊者主張或歷史傳說脈絡，不代表事件真偽或來源已獲確認。部分事件同時有官方文件記錄；官方文件確認記錄存在，不等於確認目擊者的解釋。</p></div>
    <p class="result-count">現有收錄：<span>{len(lore)}</span> 宗事件</p><ul class="related-list lore-event-list">{lore_links}</ul>
  </section>
  <section class="section"><div class="section-head"><div><p class="kicker">Folklore &amp; Popular Culture</p><h2>文化史中的生物與形象傳說（非事件分類）</h2></div></div>
    <div class="callout callout--amber"><p><strong>注意：</strong>以下是文化史／民間敘事類別，不是本站確認的生物、物種或官方 UAP 分類。此處不將傳說描述當成事實。</p></div><div class="grid grid-3">{folk_html}</div>
  </section>
</div>
"""
    return page(rel, "形態與現象圖鑑 — UAP 機密資料庫", "按公開事件資料中的目擊外觀描述整理形態圖鑑，並分開列出民間傳說與文化史。", body)

def build_research(documents):
    rel = "research.html"
    p = prefix(rel)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>研究方法</span></nav>
  <header class="stack">
    <p class="kicker">Research</p>
    <h1>研究方法與閱讀指南</h1>
    <p class="lede">同樣一段影片、同一份報告，可以得出完全不同的結論。這頁整理幾個閱讀官方 UAP 資料時的關鍵限制。</p>
  </header>
  <div class="case-body research-guide" style="margin-top:24px">
    <h2>1. 釐清「確認了些什麼」</h2>
    <p>官方確認可以是：影片屬真實海軍影像、某份報告存在、某個計劃存在。這些都不等於官方確認了「物體是外星科技」，亦不等於官方為事件成因下了結論。每宗事件頁都會分開列：官方調查結果（原文摘要）與編輯分析。</p>

    <h2>2. 感測器畫面的限制</h2>
    <p>紅外線／FLIR 影片只記錄熱輻射與瞄準吊艙的畫面。沒有距離與角度數據，就計不到物體速度、大小與高度。GOFAST 與 GIMBAL 的「高速」說法就是卡在這裡：遙測數據未公開，公開估算不一致。</p>

    <h2>3. 日期與地點的精度</h2>
    <p>UAP 事件的日期有時只知年份或者範圍（例如「1982–1986」）。本站每個事件都有 <code>date_precision</code>：日、月、年、範圍或不詳；地點沒有可靠資料就不填座標。</p>

    <h2>4. 官方計劃與報告</h2>
    <ul>
      <li><a href="documents/index.html#doc-odni-2021">ODNI 2021 初步評估</a>：整理 2004–2021 年間 144 宗 UAP 報告。</li>
      <li><a href="documents/index.html#doc-nasa-2023">NASA 2023 獨立研究小組報告</a>：重點是數據質素、感測器限制與航空安全。</li>
      <li><a href="documents/index.html#doc-aaro-hrr-2024">AARO 2024 歷史記錄報告（第一卷）</a>：回顧 1945 年以來個案，結論為未發現外星科技證據。</li>
      <li><a href="documents/index.html#doc-house-hearing-2023">2023-07-26 眾議院監督委員會聽證會</a>：三名證人的證詞（Grusch、Graves、Fravor）。</li>
    </ul>

    <h2>5. 常見誤讀</h2>
    <div class="callout">
      <p>「官方承認了 UFO 存在」→ 官方說的是「未識別現象」的存在，不是外星來源。</p>
    </div>
    <div class="callout">
      <p>「宣誓證詞＝已證實」→ 證詞是一項有待核實的聲稱；宣誓代表法律責任，不代表事實已獨立驗證。</p>
    </div>
    <div class="callout">
      <p>「看落好快」→ 需要距離與角度數據；單靠畫面不可以換算速度。</p>
    </div>

    <h2>6. 我們如何核實</h2>
    <p>每個事件至少一個可開啟的原始來源；來源失效會標明，不會自行補一個新網址。詳細流程與六種狀態標籤見<a href="{p}methodology.html">方法論</a>。</p>
  </div>
</div>
"""
    return page(rel, "研究方法與閱讀指南 — UAP 機密資料庫",
                "如何閱讀官方 UAP 報告與感測器畫面：確認了些什麼、感測器限制、日期精度與常見誤讀。",
                body)


def build_methodology(events):
    rel = "methodology.html"
    p = prefix(rel)
    counts = {}
    for e in events:
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    lcounts = {}
    for e in events:
        lv = e.get("evidence_level")
        lcounts[lv] = lcounts.get(lv, 0) + 1
    ev_rows = "".join(
        f'<li><span class="mono ev-chip">{lvl}</span> <strong>{EV_LEVEL[lvl]}</strong> '
        f'<span class="note"><span>事件數：</span><span>{lcounts.get(lvl, 0)}</span></span>'
        f'<p>{EV_LEVEL_DEF[lvl]}</p></li>'
        for lvl in ["E0", "E1", "E2", "E3", "E4"])
    rows = "".join(
        f'<tr><td><span class="status status--{k}">{STATUS[k]}</span></td><td class="mono">{STATUS_EN[k]}</td><td>{STATUS_DEF[k]}</td><td>{counts.get(k, 0)}</td></tr>'
        for k in STATUS)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>方法論</span></nav>
  <header class="stack">
    <p class="kicker">Methodology</p>
    <h1>方法論與可信度標籤</h1>
    <p class="lede">本站用六種標籤分開不同可信度的資料；他們不可以混用，亦不會互相取代。</p>
  </header>
  <div class="prose" style="max-width:none">
    <h2>六種狀態標籤</h2>
    <table>
      <thead><tr><th>標籤</th><th>English</th><th>定義</th><th>事件數</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>

    <h2 id="evidence-levels">證據評級（E0–E4）</h2>
    <p>本站由 2026 年 12 月起為每個事件加上 E0–E4 證據評級。評級只看可追溯的公開證據強度，屬本站評估，不代表任何政府機構的官方分級，亦不等於確認外星來源。</p>
    <ul class="ev-legend">{ev_rows}</ul>

    <h2>日期精度</h2>
    <p>每個事件都有 <code>date_precision</code>：<code>day</code>、<code>month</code>、<code>year</code>、<code>range</code>、<code>unknown</code>。例如「2015-01」代表只確定到月份；「1982–1986」代表日期範圍。</p>

    <h2>地點與座標</h2>
    <p>只有可靠來源支持的地點才會記錄。<code>precision</code> 分 <code>exact</code>、<code>area</code>、<code>unknown</code>；目前所有地圖標記都是 <code>area</code>（區域近似值），不會當成精確事發位置。沒有可靠資料時座標留空。</p>

    <h2>來源與連結狀態</h2>
    <p>每條來源記錄：標題、發布機構、發布日期、網址、類型、檢查日期。自動檢查結果分四種：<span class="link-state link-state--ok">連結正常</span> <span class="link-state link-state--blocked_automated">自動檢查被阻（403）</span> <span class="link-state link-state--unreachable_automated">自動檢查未通</span> <span class="link-state link-state--dead">連結失效</span>。連結失效會標明，不會自己補新網址。</p>

    <h2>授權狀態（rights_status）</h2>
    <p>統一用五個值：<code>public_domain</code>、<code>licensed</code>、<code>permission_required</code>、<code>link_only</code>、<code>unknown</code>。未知一律當 <code>unknown</code>，不會當成可以自由複製。</p>

    <h2>編輯分析與官方結論分開</h2>
    <p>事件頁的「官方調查結果」只摘錄官方文件說了什麼；「編輯分析」是本站觀點，會清楚標明。兩者不會混為一談。</p>

    <h2>更正政策</h2>
    <p>如果發現錯誤或者有新來源，會更新事件頁並改 <code>last_verified</code>。可以經 <a href="https://github.com/fung2222/uap-investigation/issues">GitHub Issues</a> 提出更正。</p>
  </div>
</div>
"""
    return page(rel, "方法論與可信度標籤 — UAP 機密資料庫",
                "UAP 機密資料庫 六種可信度標籤、日期精度、地點精度、來源連結狀態與授權狀態的完整定義。",
                body)


def build_sources_index(events, documents, sources):
    rel = "sources/index.html"
    p = prefix(rel)
    by_ev = {}
    for e in events:
        for sid in e.get("sources") or []:
            by_ev.setdefault(sid, []).append(e)
    by_doc = {}
    for d in (documents or []):
        sid = d.get("source_id")
        if sid:
            by_doc.setdefault(sid, []).append(d)

    def sort_key(s):
        return (-(len(by_ev.get(s["id"], [])) + len(by_doc.get(s["id"], []))),
                (s.get("title") or "").lower())

    items = []
    for s in sorted(sources, key=sort_key):
        sid = s["id"]
        badge = f'<span class="link-state link-state--{esc(s["link_state"])}">{esc(LINK_STATE.get(s["link_state"], s["link_state"]))}</span>'
        blocked = s.get("link_state") != "ok" and bool(s.get("archive_url"))
        href = s["archive_url"] if blocked else s["url"]
        evs = by_ev.get(sid) or []
        docs = by_doc.get(sid) or []
        ev_links = "、".join(
            f'<a href="{p}cases/{esc(e["slug"])}.html"><span class="mono">{esc(e["id"])}</span> <span>{esc(e["title"])}</span></a>' for e in evs
        ) or '<span class="note">未有事件或文件引用</span>'
        rows = [f'<span class="src-meta"><span>引用事件</span>：{ev_links}</span>']
        if docs:
            dlinks = "、".join(
                f'<a href="{p}documents/index.html#{esc(d["id"])}">{esc(d["title"])}</a>' for d in docs)
            rows.append(f'<span class="src-meta"><span>相關文件</span>：{dlinks}</span>')
        source_type = s.get("source_type") or "reference"
        source_label = SOURCE_TYPE.get(source_type, source_type)
        items.append(
            f'<li class="src-index-item" data-source-type="{esc(source_type)}" id="{esc(sid)}">'
            f'<div class="src-index-head"><a class="src-index-title" href="{esc(href)}" target="_blank" rel="noopener noreferrer">{esc(s["title"])}</a> {badge}</div>'
            f'<span class="src-index-kind">{esc(source_label)}</span>'
            f'<span class="src-meta src-index-meta"><span class="src-index-publisher">{esc(s["publisher"])}</span><span>{esc(s.get("published_at") or "日期不詳")}</span><span><span>檢查日期</span> <span class="mono">{esc(s["checked_at"])}</span></span></span>'
            + "".join(rows) + '</li>')

    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <a href="{p}explore.html">探索</a> / <span>來源索引</span></nav>
  <header class="stack">
    <p class="kicker">Sources</p>
    <h1>來源索引</h1>
    <p class="lede">本站引用的全部公開來源；每條列出引用佢嘅事件同相關文件。</p>
    <p class="src-index-count"><b>{len(sources)}</b> <span>來源</span></p>
  </header>
  <ul class="source-list">{''.join(items)}</ul>
</div>
"""
    return page(rel, "來源索引 — UAP 機密資料庫",
                "本站引用的全部公開來源，列出每個來源引用佢嘅事件同相關文件。", body)


def build_media_hub(media):
    rel = "media.html"
    p = prefix(rel)
    n_v = len(media.get("videos", []))
    n_i = len(media.get("images", [])) + len(public_context_images(media))
    body = f"""
<header class="page-hero">
  <img class="page-hero-img" src="{p}assets/images/hero/aguadilla-hero.webp" alt="官方公開 UAP 影片畫面" loading="eager">
  <span class="page-hero-veil" aria-hidden="true"></span>
  <div class="wrap page-hero-in">
    <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>影像館</span></nav>
    <p class="kicker">MEDIA LIBRARY · {n_v + n_i} ITEMS</p>
    <h1>影像館</h1>
    <p class="lede">集中瀏覽可追溯來源的公開影片與圖片。官方影片截圖、檔案照片、文件影像、未核實目擊者影像及地點背景照片會分開標示；背景照片不會當作事件證據，官方發布亦不代表畫面物體身份已獲確認。</p>
  </div>
</header>
<div class="wrap">
  <section class="console-tiles media-hub-tiles" aria-label="影像分類">
    <a class="ctile" href="{p}gallery/videos.html"><span class="ctile-top"><span class="ctile-idx">01</span><span class="ctile-count">{n_v} 段</span></span><span class="ctile-lbl">影片庫</span><span class="ctile-desc">美國海軍、AARO、國會／NASA 會議及其他可追溯官方公開影片。每段均附來源與資料限制。</span><span class="ctile-arrow">瀏覽全部影片 →</span></a>
    <a class="ctile" href="{p}gallery/images.html"><span class="ctile-top"><span class="ctile-idx">02</span><span class="ctile-count">{n_i} 張</span></span><span class="ctile-lbl">圖片庫</span><span class="ctile-desc">官方影片截圖、官方檔案照片、文件影像、未核實目擊影像及地點背景照片。</span><span class="ctile-arrow">瀏覽全部圖片 →</span></a>
  </section>
  <p class="media-hub-note">所有媒體項目均保留來源、角色及權利狀態；公開可瀏覽不等於可自由再使用。</p>
</div>
"""
    return page(rel, "影像館 — UAP 機密資料庫",
                "UAP 影像館：瀏覽官方公開影片與多類型圖片，逐項查看來源、影像角色、限制及授權狀態。", body)


def build_explore():
    rel = "explore.html"
    p = prefix(rel)
    tiles = [
        ("timeline.html", "01", "時間線", "按年份瀏覽事件與文件發布紀錄", "打開時間線 →"),
        ("map.html", "02", "世界地圖", "按有可靠區域座標的事件探索地理分布", "打開地圖 →"),
        ("phenomena.html", "03", "形態與現象", "按目擊者描述的外觀及現象瀏覽", "查看圖鑑 →"),
        ("reports/index.html", "04", "報告庫", "集中查閱 82 份 report 類文件", "瀏覽報告 →"),
        ("documents/index.html", "05", "一般檔案庫", "聲明、聽證會、歷史檔案及其他文件", "瀏覽檔案 →"),
        ("research.html", "06", "研究指南", "閱讀資料限制、研究方法及常見誤讀", "查看指南 →"),
        ("methodology.html", "07", "方法論", "可信度標籤與證據評級定義", "查看方法論 →"),
        ("sources/index.html", "08", "來源索引", "查看來源及引用它的事件／文件", "打開來源索引 →"),
    ]
    tile_html = "".join(
        f'<a class="ctile" href="{p}{href}"><span class="ctile-top"><span class="ctile-idx">{idx}</span></span>'
        f'<span class="ctile-lbl">{lbl}</span><span class="ctile-desc">{desc}</span>'
        f'<span class="ctile-arrow">{arrow}</span></a>'
        for href, idx, lbl, desc, arrow in tiles)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>探索</span></nav>
  <header class="stack">
    <p class="kicker">Explore</p>
    <h1>探索</h1>
    <p class="lede">從時間、地理、目擊外觀、官方報告及原始來源等不同角度探索資料。分類只協助導覽，不代表成因已獲確認。</p>
  </header>
  <div class="console-tiles">{tile_html}</div>
</div>
"""
    return page(rel, "探索 — UAP 機密資料庫",
                "探索頁：時間線、地圖、現象分類、研究與方法論。", body)


def build_about():
    rel = "about.html"
    p = prefix(rel)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>關於</span></nav>
  <header class="stack">
    <p class="kicker">About</p>
    <h1>關於 UAP 機密資料庫</h1>
    <p class="lede">一個獨立、以繁體中文為先的 UAP 公開資料整理項目。</p>
  </header>
  <div class="case-body" style="margin-top:24px">
    <h2>我們做什麼</h2>
    <p>整理政府公開文件、官方影片與公開報道，將每個事件的日期、地點、證據類型、官方說法、未解問題與來源分開列清楚，方便讀者自己判斷。</p>
    <h2>我們不做什麼</h2>
    <ul>
      <li>不會捏造官方事件、日期、文件編號、證詞或座標。</li>
      <li>不會將「官方確認影片存在」誤寫成「外星飛船已被確認」。</li>
      <li>不會將未解事件、目擊者聲稱與研究假說混為同一可信度。</li>
      <li>不會用 AI 生成圖像扮成真實 UAP 證據。</li>
    </ul>
    <h2 id="disclaimer">獨立聲明</h2>
    <div class="callout"><p>{esc(DISCLAIMER)}</p></div>
    <h2>授權</h2>
    <p>本站原創文字與版面以 <a href="https://creativecommons.org/licenses/by/4.0/deed.zh-hant" target="_blank" rel="noopener noreferrer">CC BY 4.0</a> 授權；引用的第三方文件、影片與圖片依其原始授權（每項都有標明）。</p>
    <h2>技術</h2>
    <p>純靜態網站（HTML、CSS、JavaScript），無追蹤器、無第三方廣告、無伺服器。資料以 JSON 儲存，經 <a href="https://github.com/fung2222/uap-investigation">GitHub</a> 公開。設計上預留未來以 Capacitor 封裝成 Android app。</p>
    <h2 id="support">支持本站</h2>
    <p>本站免費、無廣告、無追蹤，由一人維護。如果你覺得有用，以下是不需要付費的支持方法：</p>
    <ul>
      <li>把感興趣的事件頁分享給朋友，或轉給對 UAP 題材有興趣的人。</li>
      <li>發現錯處、缺失來源或新公開文件：<a href="https://github.com/fung2222/uap-investigation/issues" style="white-space:nowrap">GitHub Issues</a></li>
      <li>在 GitHub 為專案加星，或留意更新。</li>
    </ul>
    <p>想用付款支持？<a href="{p}support.html">用 Google Play 一次性支持（HK$18）</a></p>
    <p>付款只限 Android app 內進行；瀏覽器版不支援。支持不會解鎖額外內容。</p>
    <h2 id="contact">聯絡</h2>
    <p>更正、補充來源或程式問題：<a href="https://github.com/fung2222/uap-investigation/issues">GitHub Issues</a>。</p>
  </div>
</div>
"""
    return page(rel, "關於 — UAP 機密資料庫",
                "關於 UAP 機密資料庫：獨立研究項目的定位、編輯原則、獨立聲明、授權與聯絡方法。",
                body)


def build_support():
    rel = "support.html"
    p = prefix(rel)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <a href="{p}about.html">關於</a> / <span>支持本站</span></nav>
  <header class="stack">
    <p class="kicker">Support</p>
    <h1>支持本站</h1>
    <p class="lede">本站免費、無廣告、無追蹤，由一人維護。如果你覺得有用，可以在 Android app 內一次性支持（HK$18，經 Google Play 付款）。</p>
  </header>
  <div class="case-body" style="margin-top:24px">
    <div class="callout">
      <p><button class="btn" id="support-buy" type="button" hidden>支持 HK$18</button></p>
      <p class="note" id="support-status" role="status"></p>
    </div>
    <h2>買到什麼</h2>
    <p>沒有額外內容。所有事件、文件、影片與圖片維持免費開放；這是一次性、不自動續期的支持，不會解鎖或限制任何內容。</p>
    <h2>不用付費的支持方法</h2>
    <ul>
      <li>把感興趣的事件頁分享給朋友，或轉給對 UAP 題材有興趣的人。</li>
      <li>發現錯處、缺失來源或新公開文件：<a href="https://github.com/fung2222/uap-investigation/issues" style="white-space:nowrap">GitHub Issues</a></li>
      <li>在 GitHub 為專案加星，或留意更新。</li>
    </ul>
    <h2>退款與查詢</h2>
    <p>付款由 Google Play 處理；退款、帳單問題請經 Google Play 的訂單記錄申請。其他問題可到 <a href="https://github.com/fung2222/uap-investigation/issues">GitHub Issues</a>。</p>
    <p class="note"><a href="{p}about.html">返回關於</a></p>
  </div>
</div>
"""
    return page(rel, "支持本站 — UAP 機密資料庫",
                "支持 UAP 機密資料庫：在 Android app 內經 Google Play 一次性支持，或以免費方式支持本站。",
                body, extra_scripts=("assets/js/support.js",))


def build_privacy():
    rel = "privacy.html"
    p = prefix(rel)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>私隱政策</span></nav>
  <header class="stack">
    <p class="kicker">Privacy</p>
    <h1>私隱政策</h1>
    <p class="lede">最後更新：<time datetime="{TODAY}">{TODAY}</time></p>
  </header>
  <div class="case-body" style="margin-top:24px">
    <h2>我們收集什麼資料</h2>
    <p>網站本身<strong>沒有帳戶、沒有登入、沒有分析追蹤</strong>。目前沒有顯示任何第三方廣告，亦不設追蹤 Cookie。我們不會收集你的個人資料。</p>
    <h2>廣告與 Cookie（如將來啟用）</h2>
    <p>本站已預留廣告版位。如將來啟用第三方廣告（例如 Google AdSense），Google 等第三方供應商可能會使用 Cookie，根據你過往瀏覽本網站及其他網站的紀錄顯示廣告；Google 的廣告 Cookie 會讀取 DoubleClick Cookie。你可以在 <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener noreferrer">Google 廣告設定</a> 停用個人化廣告，或到 <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer">aboutads.info</a> 停用第三方供應商 Cookie。實際啟用時，本政策會再更新並在此列明。</p>
    <h2>儲存在你部裝置的資料</h2>
    <p>你的主題選擇、收藏與最近閱讀紀錄只會儲存在你部裝置的 localStorage，不會上傳到任何伺服器。清除瀏覽器資料就可以刪除。</p>
    <h2>第三方服務</h2>
    <p>網站由 GitHub Pages 提供，GitHub 可能會按它的私隱政策記錄基本伺服器日誌（例如 IP、瀏覽器類型）。本站沒有嵌入第三方追蹤或社交外掛。</p>
    <h2>外部連結</h2>
    <p>文件、影片與報道連結會帶你去第三方網站（例如 defense.gov、nasa.gov、wikimedia.org）；他們的私隱政策由該網站負責。</p>
    <h2>未來 Android 版本</h2>
    <p>將來的 Android app 版本可能會加入 Google AdMob 廣告。屆時本政策會更新，列明廣告 SDK 收集的資料與你的選擇。</p>
    <h2>聯絡</h2>
    <p>私隱相關問題：<a href="https://github.com/fung2222/uap-investigation/issues">GitHub Issues</a>。</p>
  </div>
</div>
"""
    return page(rel, "私隱政策 — UAP 機密資料庫",
                "UAP 機密資料庫 私隱政策：無帳戶、無追蹤；未來廣告與 Cookie 說明；主題與收藏只儲存在你部裝置。",
                body)


def build_search():
    rel = "search.html"
    p = prefix(rel)
    body = f"""
<div class="wrap">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>搜尋</span></nav>
  <header class="stack">
    <p class="kicker">Search</p>
    <h1>全站搜尋</h1>
    <p class="lede">搜尋事件名稱、摘要、文件標題、機構與標籤。</p>
  </header>
  <form class="search-box" id="search-page-form" role="search">
    <label class="sr-only" for="search-q">搜尋</label>
    <input id="search-q" type="search" name="q" placeholder="例如：Nimitz、NASA、雷達、AARO…" autocomplete="off">
    <button class="btn" type="submit">搜尋</button>
  </form>
  <div class="pill-row" id="search-type" role="group" aria-label="結果類型" style="margin-bottom:12px">
    <button class="chip" type="button" data-type="" aria-pressed="true">全部</button>
    <button class="chip" type="button" data-type="event" aria-pressed="false">事件</button>
    <button class="chip" type="button" data-type="document" aria-pressed="false">文件</button>
    <button class="chip" type="button" data-type="media" aria-pressed="false">媒體</button>
  </div>
  <p class="result-count" id="search-count" role="status"></p>
  <div id="search-results" class="grid grid-2" style="margin-top:12px"></div>
  <div class="empty hidden" id="search-empty">沒有符合條件的結果。請嘗試其他關鍵字，或者<a href="{p}cases/index.html">瀏覽事件資料庫</a>。</div>
  <p class="empty hidden" id="search-error">無法載入搜尋資料（請檢查網絡連線後再試）。</p>
  <noscript><p class="note">搜尋需要 JavaScript；你可以直接去<a href="{p}cases/index.html">事件資料庫</a>或<a href="{p}documents/index.html">文件索引</a>。</p></noscript>
</div>
"""
    return page(rel, "搜尋 — UAP 機密資料庫",
                "搜尋 UAP 機密資料庫 的事件、文件與媒體資料。",
                body, extra_scripts=("assets/js/search.js",))


def build_404():
    rel = "404.html"
    p = ""
    body = f"""
<div class="wrap">
  <header class="stack" style="padding:48px 0">
    <p class="kicker">404</p>
    <h1>找不到這一頁</h1>
    <p class="lede">條連結可能已經更新或者打錯。</p>
    <p><a class="btn" href="{p}index.html">返回首頁</a> <a class="btn btn-ghost" href="{p}cases/index.html">事件資料庫</a></p>
  </header>
</div>
"""
    return page(rel, "找不到頁面 — UAP 機密資料庫", "404 — 頁面不存在。", body)


# ------------------------------------------------------------- manifest/etc
def build_manifest():
    return json.dumps({
        "name": "UAP 機密資料庫",
        "short_name": "UAP Intel",
        "description": "官方 UAP 檔案 × 全球事件探索 × 科學調查",
        "lang": "zh-Hant",
        "start_url": "./index.html",
        "scope": "./",
        "display": "standalone",
        "orientation": "portrait-primary",
        "background_color": "#070B12",
        "theme_color": "#070B12",
        "categories": ["education", "reference"],
        "related_applications": [
            {"platform": "play", "id": "com.fung2222.uapintel",
             "url": "https://play.google.com/store/apps/details?id=com.fung2222.uapintel"}
        ],
        "prefer_related_applications": False,
        "icons": [
            {"src": "assets/brand/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "assets/brand/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "assets/brand/icon-512-maskable.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
        "shortcuts": [
            {"name": "事件資料庫", "url": "cases/index.html"},
            {"name": "搜尋", "url": "search.html"},
            {"name": "時間線", "url": "timeline.html"},
        ],
    }, ensure_ascii=False, indent=2)


def build_sw():
    return """/* UAP 機密資料庫 2.0 service worker
   Shell cache only: HTML is network-first so official data never goes stale;
   CSS/JS/brand assets are stale-while-revalidate. */
const VERSION = "uap-v2-20270101-home-cases-refresh-14";
const SHELL = [
  "./", "./index.html", "./search.html", "./404.html",
  "./assets/css/main.css",
  "./assets/js/app.js", "./assets/js/storage.js", "./assets/js/cases.js",
  "./assets/js/timeline.js", "./assets/js/map.js", "./assets/js/search.js",
  "./assets/brand/icon-192.png", "./assets/brand/icon-512.png",
  "./assets/brand/favicon-32.png", "./assets/brand/apple-touch-icon.png",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(VERSION).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // 2026-12-29：所有本機檔案 network-first（cache: "no-cache" 順便略過 GitHub Pages 10 分鐘 HTTP cache）
  // → 站主 push 完，正常刷新一次就見到新版本；離線先用 cache。
  event.respondWith(
    fetch(req, { cache: "no-cache" }).then((res) => {
      if (res && res.ok) {
        const copy = res.clone();
        caches.open(VERSION).then((c) => c.put(req, copy)).catch(() => {});
      }
      return res;
    }).catch(() =>
      caches.match(req).then((hit) => hit || (req.mode === "navigate" ? caches.match("./index.html") : null))
        .then((hit) => hit || Response.error())
    )
  );
});
"""


def build_robots():
    return "User-agent: *\nAllow: /\n\nSitemap: " + SITE + "sitemap.xml\n"


def build_sitemap(pages, media=None):
    media = media or {}
    ctx = public_context_images(media)
    stills = media.get("images", [])
    videos = media.get("videos", [])
    ev_imgs = {}
    for im in ctx:
        for eid in im.get("event_ids", []):
            ev_imgs.setdefault(eid, []).append(SITE + im["file"])
    for im in stills:
        ev_imgs.setdefault(im.get("event_id"), []).append(SITE + im["file"])
    slug_by_id = {e["id"]: e["slug"] for e in EVENTS}
    gallery = [SITE + im["file"] for im in ctx + stills if im.get("file")]
    posters = [SITE + v["poster"] for v in videos if v.get("poster")]
    def images_block(locs):
        if not locs:
            return ""
        return "".join(f"<image:image><image:loc>{esc(l)}</image:loc></image:image>" for l in locs)

    items = []
    for p in pages:
        extra = ""
        if p == "gallery/images.html":
            extra = images_block(gallery)
        elif p == "gallery/videos.html":
            extra = images_block(posters)
        elif p.startswith("cases/") and p.endswith(".html"):
            slug = p[6:-5]
            eid = next((k for k, v in slug_by_id.items() if v == slug), None)
            extra = images_block(ev_imgs.get(eid, []))
        items.append(f"  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod>{extra}</url>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
            + "".join(items) + "</urlset>\n")


# -------------------------------------------------------------------- main ---
EVENTS = []


def write(rel, content):
    path = os.path.join(V2, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


BC_NAV_RE = re.compile(r'<nav class="breadcrumb"[^>]*>(.*?)</nav>', re.S)
BC_SEG_RE = re.compile(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>|<span[^>]*>(.*?)</span>', re.S)


def _abs_from(rel, href):
    """Resolve a relative href on page `rel` to an absolute site URL."""
    if href.startswith(("http://", "https://")):
        return href
    href = href.split("#", 1)[0].split("?", 1)[0]
    target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), href))
    if target.endswith("/"):
        target += "index.html"
    return SITE + target


def _strip_tags(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def inject_structured_data():
    """Add BreadcrumbList JSON-LD (from the visible breadcrumb nav) and the
    WebSite + SearchAction block on the console page. Idempotent."""
    for dp, _, fs in os.walk(V2):
        rel_dp = os.path.relpath(dp, V2).replace(os.sep, "/")
        if rel_dp.startswith(("en", "tools", "data", "assets")):
            continue
        for f in sorted(fs):
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(dp, f), V2).replace(os.sep, "/")
            s = open(os.path.join(dp, f), encoding="utf-8").read()
            add = []
            if '"@type": "BreadcrumbList"' not in s:
                m = BC_NAV_RE.search(s)
                if m:
                    items = []
                    for seg in BC_SEG_RE.finditer(m.group(1)):
                        if seg.group(1) is not None:
                            name = _strip_tags(seg.group(2))
                            url = _abs_from(rel, seg.group(1))
                        else:
                            name = _strip_tags(seg.group(3))
                            url = SITE + rel
                        if name:
                            items.append({"@type": "ListItem", "position": len(items) + 1,
                                          "name": name, "item": url})
                    if items:
                        ld = {"@context": "https://schema.org", "@type": "BreadcrumbList",
                              "itemListElement": items}
                        add.append('<script type="application/ld+json">'
                                   + json.dumps(ld, ensure_ascii=False) + "</script>")
            if rel == "index.html" and '"@type": "WebSite"' not in s:
                ws = {"@context": "https://schema.org", "@type": "WebSite",
                      "name": "UAP 機密資料庫", "alternateName": "UAP Intelligence",
                      "url": SITE, "inLanguage": ["zh-Hant", "en"],
                      "potentialAction": {"@type": "SearchAction",
                                          "target": {"@type": "EntryPoint",
                                                     "urlTemplate": SITE + "search.html?q={search_term_string}"},
                                          "query-input": "required name=search_term_string"}}
                add.append('<script type="application/ld+json">'
                           + json.dumps(ws, ensure_ascii=False) + "</script>")
            if add:
                write(rel, s.replace("</head>", "\n".join(add) + "\n</head>", 1))



def build_black_knight_claim_page():
    rel = "claims/black-knight-satellite.html"
    p = prefix(rel)
    body = f"""
<div class="wrap claim-page">
  <nav class="breadcrumb" aria-label="路徑"><a href="{p}index.html">首頁</a> / <span>爭議主張檔案</span> / <span>Black Knight Satellite</span></nav>
  <article>
    <header class="case-head">
      <div class="card-top"><span class="card-id">CLAIM FILE · BK-001</span><span class="status status--witness_claim">民間主張／未證實</span></div>
      <h1>Black Knight Satellite：黑騎士衛星傳說</h1>
      <p class="case-dek">一個流傳多年的「古老外星衛星」故事，常以 1998 年 NASA STS-88 太空梭任務拍攝的照片作為視覺證據。本頁將照片的原始紀錄、任務背景及民間解讀分開整理。</p>
    </header>

    <figure class="claim-hero">
      <a href="https://eol.jsc.nasa.gov/DatabaseImages/ISD/highres/STS088/STS088-724-65.JPG" target="_blank" rel="noopener noreferrer">
        <img src="https://eol.jsc.nasa.gov/DatabaseImages/ISD/highres/STS088/STS088-724-65.JPG" alt="NASA STS088-724-65 太空人攝影影像，地球地平線及海面上方可見一個深色不規則物體" loading="lazy">
      </a>
      <figcaption><b>NASA 原始任務照片 · STS088-724-65</b><span>1998-12-11 · NASA Johnson Space Center · 目錄特徵標記：SPACE DEBRIS</span><a href="https://eol.jsc.nasa.gov/SearchPhotos/photo.pl?frame=65&amp;mission=STS088&amp;roll=724" target="_blank" rel="noopener noreferrer">NASA 原始照片目錄及高解像度版本 ↗</a></figcaption>
    </figure>

    <section class="case-body">
      <div class="callout callout--amber">
        <h2>先看結論</h2>
        <p>照片是真實的 NASA 太空攝影；「它是一顆古老外星衛星」則是後來附加的民間解讀，並非 NASA 對照片的確認。NASA 目錄將該影像的特徵列為「SPACE DEBRIS」。</p>
      </div>

      <h2>可核實的原始紀錄</h2>
      <ul>
        <li>NASA 照片編號為 STS088-724-65，拍攝日期為 1998 年 12 月 11 日，使用 Hasselblad 相機及 250mm 鏡頭。</li>
        <li>NASA 目錄的地理欄位為 OCEAN，特徵欄位列出 PAN-SNGLNT. 及 SPACE DEBRIS；目錄沒有將物體命名為 Black Knight。</li>
        <li>STS-88 是國際太空站第一個組裝任務。NASA 任務紀錄列明，任務期間有數件施工物件飄離太空梭，其中包括一件 trunnion pin cover（連接構件隔熱蓋）。</li>
      </ul>

      <h2>民間主張是甚麼？</h2>
      <p>流傳版本通常把這張深色、不規則物體照片，解讀成長期在地球軌道活動的未知衛星，並將它與其他年代、來源不同的無線電訊號及衛星傳聞串連。這些故事並非同一份連續的觀測紀錄，不能因為後來被合併講述，就視為同一物體的證據。</p>

      <h2>目前較有根據的解釋</h2>
      <p>STS-88 任務紀錄確實提及一件 trunnion pin cover 在太空行走期間飄離。前 NASA 工程師 James Oberg 等研究者曾將照片中的物體解讀為這件遺失的隔熱蓋。這是一個與任務紀錄相符的解釋，但 NASA 照片目錄本身只標示「SPACE DEBRIS」，並沒有在該照片條目中直接辨認物件。</p>

      <h2>證據狀態與限制</h2>
      <ul>
        <li><b>已確認：</b>NASA 照片及其任務編號、拍攝資料和目錄標籤均可查。</li>
        <li><b>已確認：</b>NASA 的 STS-88 任務資料記錄有施工物件（包括 trunnion pin cover）飄離。</li>
        <li><b>合理解釋：</b>照片中的物件可能與 STS-88 遺失的隔熱蓋有關；此辨認屬研究者的影像／任務資料比對，不應寫成 NASA 目錄的直接結論。</li>
        <li><b>未獲證實：</b>該物體是古代衛星、外星探測器，或在地球軌道活動數千年。</li>
      </ul>

      <h2>原始資料與延伸閱讀</h2>
      <ul class="claim-sources">
        <li><a href="https://eol.jsc.nasa.gov/SearchPhotos/photo.pl?frame=65&amp;mission=STS088&amp;roll=724" target="_blank" rel="noopener noreferrer">NASA：STS088-724-65 原始照片目錄</a> — 照片資料及 SPACE DEBRIS 標籤。</li>
        <li><a href="https://www.nasa.gov/mission/sts-88/" target="_blank" rel="noopener noreferrer">NASA：STS-88 任務紀錄</a> — ISS 組裝任務及施工物件飄離紀錄。</li>
        <li><a href="https://www.jamesoberg.com/sts88_and_black-knight.pdf" target="_blank" rel="noopener noreferrer">James Oberg：STS-88 and the Black Knight</a> — 前 NASA 工程師對照片及任務背景的研究解讀；屬獨立分析，並非 NASA 官方鑑定。</li>
      </ul>
      <p class="note">編輯原則：收錄這個傳說是因為它具有廣泛網絡討論及 UFO 文化影響力，不代表本站認定傳說為真。照片的真實性、物體的辨認及外星衛星主張是三個不同層次。</p>
    </section>
  </article>
</div>
"""
    return page(rel, "Black Knight Satellite — 爭議主張檔案 — UAP 機密資料庫",
                "Black Knight Satellite 民間傳說及 NASA STS-88 原始照片紀錄；區分可查證事實、合理解釋及未證實主張。",
                body)



HERO_PAGES = {
    "timeline.html": ("flir1-hero.webp", "官方公開 UAP 影片畫面"),
    "map.html": ("usg-sa1-hero.webp", "官方公開 UAP 影像"),
    "phenomena.html": ("gofast-hero.webp", "官方公開 UAP 影片畫面"),
    "research.html": ("aaro-pr102-hero.webp", "官方公開 UAP 檔案影像"),
    "methodology.html": ("aaro-pr102-hero.webp", "官方公開 UAP 檔案影像"),
    "about.html": ("aguadilla-hero.webp", "官方公開 UAP 影片畫面"),
    "explore.html": ("gimbal-hero.webp", "官方公開 UAP 影片畫面"),
    "sources/index.html": ("gimbal-hero.webp", "官方公開 UAP 影片畫面"),
}


def apply_hero_pages():
    """Move each page's breadcrumb + <header class="stack"> into a shared image hero."""
    pat = re.compile(r'<div class="wrap">\s*<nav class="breadcrumb"([^>]*)>(.*?)</nav>\s*<header class="stack">(.*?)</header>', re.S)
    for rel, (img, alt) in HERO_PAGES.items():
        path = os.path.join(V2, rel)
        if not os.path.exists(path):
            continue
        src = open(path, encoding="utf-8").read()
        pfx = prefix(rel)
        m = pat.search(src)
        if not m:
            continue
        attrs, crumb_inner, head_inner = m.group(1), m.group(2), m.group(3)
        hero = (
            f'<header class="page-hero">'
            f'<img class="page-hero-img" src="{pfx}assets/images/hero/{img}" alt="{esc(alt)}" loading="eager">'
            f'<span class="page-hero-veil" aria-hidden="true"></span>'
            f'<div class="wrap page-hero-in">'
            f'<nav class="breadcrumb"{attrs}>{crumb_inner}</nav>'
            f'{head_inner.strip()}'
            f'</div></header>\n<div class="wrap">'
        )
        src = src[:m.start()] + hero + src[m.end():]
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(src)


def main():
    global EVENTS
    events = load("events.json")
    sources = load("sources.json")
    documents = load("documents.json")
    media = load("media.json")
    EVENTS = events

    write("index.html", build_console(events, documents, sources, media))
    write("home.html", build_home(events, documents, sources))
    write("cases/index.html", build_cases_list(events, sources))
    write("cases/official-records.html", build_cases_list(events, sources, "official_records"))
    write("cases/civilian-lore.html", build_cases_list(events, sources, "civilian_lore_claims"))
    for e in events:
        write(f"cases/{e['slug']}.html", build_case_page(e, events, sources, documents))
    write("documents/index.html", build_documents(documents, sources, events))
    write("reports/index.html", build_documents(documents, sources, events, report_only=True))
    write("gallery/videos.html", build_videos(media, sources))
    write("gallery/images.html", build_images(media, sources))
    write("timeline.html", build_timeline(events, documents))
    write("map.html", build_map(events))
    write("phenomena.html", build_phenomena(events))
    write("research.html", build_research(documents))
    write("methodology.html", build_methodology(events))
    write("about.html", build_about())
    write("support.html", build_support())
    write("media.html", build_media_hub(media))
    write("explore.html", build_explore())
    write("claims/black-knight-satellite.html", build_black_knight_claim_page())
    write("sources/index.html", build_sources_index(events, documents, sources))
    write("privacy.html", build_privacy())
    write("search.html", build_search())
    write("404.html", build_404())
    apply_hero_pages()

    write("manifest.webmanifest", build_manifest())
    write("sw.js", build_sw())
    write("robots.txt", build_robots())

    pages = ["index.html", "home.html", "cases/index.html", "cases/official-records.html", "cases/civilian-lore.html", "documents/index.html",
             "reports/index.html", "gallery/images.html", "gallery/videos.html", "timeline.html",
             "map.html", "phenomena.html", "research.html", "about.html",
             "methodology.html", "privacy.html", "search.html", "media.html", "explore.html", "sources/index.html",
             "support.html", "claims/black-knight-satellite.html"]
    pages += [f"cases/{e['slug']}.html" for e in events]
    write("sitemap.xml", build_sitemap(pages, media))
    inject_structured_data()
    print("wrote %d pages (+manifest, sw, robots, sitemap)" % len(pages))


if __name__ == "__main__":
    main()
