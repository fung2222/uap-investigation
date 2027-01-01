#!/usr/bin/env python3
"""Build English mirrors of the UAP archive under v2/en/.

Reads the generated Traditional-Chinese HTML pages plus the translation map
(v2/data/i18n/en.json: { "zh string": "English" }) and writes English versions
with the same directory structure, correct lang/hreflang/canonical, translated
text nodes/attributes, and internal links that stay inside /en/.
"""
import json
import os
import posixpath
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(HERE)
SITE = "https://fung2222.github.io/uap-investigation/v2/"
BRAND = "UAP 機密資料庫"

CJK = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")


def load_dict():
    path = os.path.join(V2, "data", "i18n", "en.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def tr(text, d, missing):
    """Translate one text node keeping surrounding whitespace."""
    lead = text[: len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    core = text.strip()
    if not core or not CJK.search(core):
        return text
    if core.startswith("1947 年 7 月，Roswell 陸軍航空基地先發出回收"):
        return lead + "In July 1947, Roswell Army Air Field announced the recovery of a “flying disc”; the military described it as a balloon with a radar reflector the next day. The U.S. Air Force later identified Project Mogul as the most likely source of the debris. The documented event and the extraterrestrial interpretation must be kept separate." + trail
    if core.startswith("1980 年 12 月下旬，RAF Woodbridge／Bentwaters 附近"):
        translated = "In late December 1980, U.S. personnel near RAF Woodbridge/Bentwaters reported unusual lights and objects in Rendlesham Forest. Deputy base commander Charles Halt later submitted a memorandum; The National Archives holds the related Ministry of Defence file DEFE 24/1948/1. The UK Ministry of Defence considered the incident to have no defence significance; the file does not confirm an extraterrestrial craft."
        if "狀態：未解。" in core:
            translated += " Status: Unresolved."
        return lead + translated + trail
    if core.startswith("1966 年 4 月 6 日，澳洲墨爾本 Westall High School"):
        translated = "On 6 April 1966, students and staff at Westall High School in Melbourne, Australia, reported a silver object near the school. State Library Victoria preserves leads to contemporary Dandenong Journal coverage, while local-history research records press and television interviews and gaps in surviving investigation material. Contemporary reports and witness accounts exist, but no original craft imagery or official conclusion is available for independent verification."
        if "狀態：目擊者聲稱。" in core:
            translated += " Status: Witness claim."
        return lead + translated + trail
    if core.startswith("Westall 的價值在於同期地方報紙、師生證詞及地方歷史資料留下可追查的來源線索。"):
        return lead + "Westall is significant because contemporary local newspapers, student and staff testimony, and local-history records leave traceable research leads. State Library Victoria’s work on the 1966 newspapers is closer to the contemporary record than later online retellings; however, the original television news footage and some investigation photographs and notes have not been located. The number of witnesses is worth documenting, but does not by itself establish the object’s identity." + trail
    if core.startswith("1967 年 10 月 4 日，加拿大新斯科舍省 Shag Harbour 有居民報稱一列燈光下降並進入海面。"):
        translated = "On 4 October 1967, residents of Shag Harbour, Nova Scotia, reported a row of lights descending into the water. The RCMP and Coast Guard responded on the assumption of a possible aircraft crash; a 2025 Canadian government Sky Canada report says no wreckage was found. Official records document a response but do not identify the object."
        if "狀態：未解。" in core:
            translated += " Status: Unresolved."
        return lead + translated + trail
    if core.startswith("1994 年 9 月 16 日，津巴布韋 Ruwa 的 Ariel Primary School 多名學生報稱在操場外灌木地看到銀色物體及一至數個人形身影。"):
        translated = "On 16 September 1994, several pupils at Ariel Primary School in Ruwa, Zimbabwe, reported seeing silvery objects and one or more figures in the bush beyond the playground. The BBC later interviewed pupils, and Cynthia Hind published an early account that year. Witness counts, object descriptions, and details of the figures differ between sources; there is no physical evidence or official conclusion."
        if "狀態：目擊者聲稱。" in core:
            translated += " Status: Witness claim."
        return lead + translated + trail
    if "個有可靠座標的事件；點擊光點開事件頁。" in core:
        count = re.search(r"\d+", core)
        return lead + (count.group(0) + " events with reliable coordinates; select a map point to open its case.") + trail
    if core.startswith("獨立的 UAP 公開資料庫：整理美國國防部、ODNI、AARO、NASA 等官方文件與"):
        count = re.search(r"(\d+) 個事件個案", core)
        n = count.group(1) if count else "46"
        return lead + "An independent public UAP archive of official records from the U.S. Department of Defense, ODNI, AARO, NASA and more, with " + n + " case files, sources, evidence labels, timelines and maps." + trail
    # Dynamic case-card summaries use the first 150 Python characters plus a status suffix.
    if core.startswith("1989 至 1990 年，比利時多地出現三角形或幾何燈光目擊。"):
        return lead + "Between 1989 and 1990, reports of triangular or geometric lights emerged from several parts of Belgium. On 30 March 1990, the Belgian Air Force scrambled two F-16s in response to visual and radar reports. Official correspondence confirms the scramble, but does not establish the objects' identity. Status: Unresolved." + trail
    if core.startswith("1976 年 9 月 19 日凌晨，德黑蘭居民向伊朗空軍通報天空出現明亮物體。"):
        return lead + "In the early hours of 19 September 1976, Tehran residents reported a bright object to the Iranian Air Force. A U.S. defence attaché cable later released by DIA records F-4 investigations and crew reports of radar, instrument, and communications anomalies. The cable is not an independent identification of the object. Status: Unresolved." + trail
    if core.startswith("1977 至 1978 年，巴西 Pará 州 Colares 等地居民報稱夜間光源及光束現象"):
        return lead + "Between 1977 and 1978, residents of Colares and other locations in Pará, Brazil, reported lights and beam-like phenomena; some said they suffered burns or illness. The Brazilian Air Force launched Operation Prato, and the National Archives preserves mission reports and 130 observation entries. These records document an investigation, not an extraterrestrial origin. Status: Unresolved." + trail
    # Source metadata is generated from structured records; translate its type label while retaining dates.
    if "公共領域" in core and "檢查日期" in core:
        return lead + core.replace("公共領域", "Public domain").replace("檢查日期", "Checked") + trail
    if " · " in core and ("檢查日期" in core or "檢查日" in core):
        parts = core.split(" · ")
        type_map = {"archive": "Archive", "official_archive": "Official archive", "official_statement": "Official statement", "official_report": "Official report", "official_page": "Official page", "congressional_record": "Congressional record", "reference": "Reference", "檔案館": "Archive", "官方檔案": "Official archive", "官方聲明": "Official statement", "官方報告": "Official report", "官方網頁": "Official page", "國會紀錄": "Congressional record", "參考資料": "Reference"}
        parts = [x.replace("公共領域", "Public domain") for x in parts]
        publisher = parts[0]
        kind = type_map.get(parts[1], parts[1]) if len(parts) > 1 else ""
        date = parts[2] if len(parts) > 2 else ""
        if date == "日期不詳":
            date = "Date unknown"
        checked = parts[3].replace("檢查日期", "Checked") if len(parts) > 3 else "Checked 30 Dec 2026"
        return lead + " · ".join(x for x in (publisher, kind, date, checked) if x) + trail
    if core.startswith("備註："):
        note = core[len("備註："):]
        if note in d:
            return lead + "Note: " + d[note] + trail
    if core.startswith("— ") and core[2:] in d:
        return lead + "— " + d[core[2:]] + trail
    if core.startswith("Colares 光束目擊及巴西空軍 Operation Prato — 1977–1978 —"):
        return lead + "Colares light-beam reports and Brazilian Air Force Operation Prato — 1977–1978 — UAP Intelligence" + trail
    if core.startswith("德黑蘭夜間目擊及伊朗空軍 F-4 截查 — 1976 —"):
        return lead + "Tehran night sighting and Iranian Air Force F-4 intercept — 1976 — UAP Intelligence" + trail
    # Phoenix Lights case-card summary is clipped by the site builder; translate by its stable opening.
    if core.startswith("1997 年 3 月 13 日亞利桑那州的「Phoenix Lights」"):
        return lead + "On 13 March 1997, reports later grouped as the Phoenix Lights included an early V-shaped or wedge-shaped formation reported from the Paulden and Prescott area, followed by later low lights south-west of Phoenix. The Maryland Air National Guard acknowledged flare training that night, which may explain some later lights but not necessarily the earlier or more distant reports. Status: Unresolved." + trail
    # Translate the four Phoenix source notes even when their full text is not a dictionary key.
    if core.startswith("備註：AP 於 1997-07-26 報道 Maryland Air National Guard"):
        return lead + "Note: The Associated Press reported that eight A-10s trained at the Barry M. Goldwater Range using flares; the report noted this might not explain more distant north-western Arizona sightings." + trail
    if core.startswith("備註：Luke AFB 第 56 戰鬥機聯隊"):
        return lead + "Note: The 56th Fighter Wing's 1 May 1997 FOIA response concerns Luke AFB aircraft and records only; it does not speak for every military unit." + trail
    if core.startswith("備註：NUFORC 1997-08-13 初步摘要"):
        return lead + "Note: NUFORC's preliminary telephone-report summary warned that it might be revised and said the alleged F-15 interception could not be independently verified." + trail
    if core.startswith("備註：《Arizona Republic》首次地方報道之一"):
        return lead + "Note: This contemporary Arizona Republic report by Susie Steckner was published on 18 March 1997 and recorded differing reports from several Arizona communities." + trail
    if core.startswith("美國國防情報局（DIA）於 2009 年設立 Advanced Aerospace Weapons System Application Program（AAWSAP）"):
        return lead + "The Defense Intelligence Agency (DIA) established the Advanced Aerospace Weapons System Application Program (AAWSAP) in 2009 to study 12 areas of advanced aerospace technology. Official documents sometimes used AATIP as an interchangeable name; AARO says AATIP was not a separate official DoD program, and AAWSAP ended in 2012. Status: Official record." + trail
    # New case-card summaries are clipped by the site builder; translate by stable case prefix.
    if core.startswith("1986 年 11 月 17 日，日本航空 1628 號貨機機組"):
        return lead + "On 17 November 1986, the crew of Japan Air Lines Flight 1628 reported unidentified lights and air traffic over Alaska. The FAA later investigated and released controller communications, crew interviews, radar material and personnel statements. The FAA said it could not confirm an unreported aircraft. The records document an official inquiry but do not identify the reported objects. Status: Unresolved." + trail
    if core.startswith("1996 年 1 月，巴西 Minas Gerais 州 Varginha 出現"):
        return lead + "In January 1996, reports of an unusual creature and military activity circulated in Varginha, Minas Gerais, Brazil. Three young women later said they had seen a strange being, while popular accounts alleged a military capture. Brazilian military-justice records reject claims of military involvement; no public physical evidence establishes an extraterrestrial capture. Status: Witness claim." + trail
    # Dynamic case-card summaries for the 1961 Betty and Barney Hill and 1964 Socorro records.
    if core.startswith("1961 年 9 月，Betty 與 Barney Hill 報稱在新罕布什爾州 White Mountains"):
        return lead + "In September 1961, Betty and Barney Hill reported seeing a bright light that appeared to follow their car in New Hampshire's White Mountains. They later described missing time and, during hypnotic interviews, claimed they had been taken aboard a craft by non-human beings. University and public-library archives preserve records of the story, but do not independently verify an abduction. Status: Witness claim." + trail
    if core.startswith("1964 年 4 月 24 日，Socorro 警員 Lonnie Zamora 報稱在城鎮南郊"):
        return lead + "On 24 April 1964, Socorro police officer Lonnie Zamora reported an oval object and nearby figures south of town. The FBI recorded the report and site investigation, while Project Blue Book classified the case as “Other: Unidentified.” The records document an investigation but do not establish an extraterrestrial origin. Status: Unresolved." + trail
    # Dynamic case-card summaries are truncated to 150 characters by the site builder.
    # Match them against the full translated summary and preserve the case status suffix.
    for zh_summary, en_summary in d.items():
        if len(zh_summary) > 150 and core.startswith(zh_summary[:150]):
            suffix = core[len(zh_summary[:150]):]
            translated_suffix = ""
            if "狀態：未解" in suffix:
                translated_suffix = " Status: Unresolved."
            elif "狀態：目擊者聲稱" in suffix:
                translated_suffix = " Status: Witness claim."
            elif "狀態：官方紀錄" in suffix:
                translated_suffix = " Status: Official record."
            elif "狀態：已解釋" in suffix:
                translated_suffix = " Status: Explained."
            return lead + en_summary + translated_suffix + trail
    m = re.fullmatch(r"搜尋與篩選需要 JavaScript；上面已列出全部 (\d+) 個事件，可直接點擊閱讀。", core)
    if m:
        return lead + "Search and filters require JavaScript; all " + m.group(1) + " cases are listed above." + trail
    m = re.fullmatch(r"(\d+) 個收錄項目 →", core)
    if m:
        return lead + m.group(1) + " entries →" + trail
    if core in d:
        return lead + d[core] + trail
    # brand-only fragment
    if BRAND in core:
        missing.add(core)
    else:
        missing.add(core)
    return text


def rewrite_url(v, rel, d):
    """Rewrite a relative URL from the zh page context to the /en/ context."""
    if not v or v.startswith(("http://", "https://", "mailto:", "#", "data:", "javascript:", "tel:")):
        return v
    path, sep, suffix = v.partition("#")
    q = ""
    if "?" in path:
        path, q = path.split("?", 1)
        q = "?" + q
    if not path:
        return v
    zh_dir = posixpath.dirname(rel)
    target = posixpath.normpath(posixpath.join(zh_dir, path)) if not path.startswith("/") else path.lstrip("/")
    en_dir = posixpath.dirname("en/" + rel)
    is_page = target.endswith(".html") or target.endswith("/")
    if is_page:
        if target.endswith("/"):
            target = target + "index.html"
        en_target = posixpath.join("en", target)
        new = posixpath.relpath(en_target, en_dir or ".")
    else:
        new = posixpath.relpath(target, en_dir or ".")
    return new + q + (("#" + suffix) if sep else "")


ATTR_RE = re.compile(r'(href|src|poster|aria-label|alt|placeholder|title|content|aria-current|data-target)="([^"]*)"')


def translate_page(html_text, rel, d, missing):
    # split into tags and text
    parts = re.split(r"(<[^>]+>)", html_text)
    out = []
    in_script = False
    is_ld = False
    for part in parts:
        if not part:
            continue
        if part.startswith("<"):
            low = part.lower()
            if low.startswith("<script"):
                in_script = True
                is_ld = "application/ld+json" in low
                m = re.search(r'src="([^"]*)"', part)
                if m:
                    part = part.replace('src="%s"' % m.group(1), 'src="%s"' % rewrite_url(m.group(1), rel, d), 1)
                out.append(part)
                continue
            if low.startswith("</script"):
                in_script = False
                is_ld = False
                out.append(part)
                continue
            if in_script:
                out.append(part)
                continue
            if low.startswith("<html"):
                part = re.sub(r'lang="[^"]*"', 'lang="en"', part)
            if low.startswith("<link") and 'rel="canonical"' in part:
                part = re.sub(r'href="[^"]*"', 'href="%sen/%s"' % (SITE, rel), part)
            if low.startswith("<meta") and 'property="og:url"' in part:
                part = re.sub(r'content="[^"]*"', 'content="%sen/%s"' % (SITE, rel), part)
            if low.startswith("<meta") and 'property="og:locale"' in part:
                part = re.sub(r'content="[^"]*"', 'content="en_US"', part)
            if low.startswith("<meta") and 'property="og:site_name"' in part:
                part = re.sub(r'content="[^"]*"', 'content="UAP INTELLIGENCE"', part)
            if 'id="lang-link"' in low:
                back = posixpath.relpath(rel, posixpath.dirname("en/" + rel) or ".")
                part = re.sub(r'href="[^"]*"', 'href="%s"' % back, part)
                part = re.sub(r'aria-label="[^"]*"', 'aria-label="切換至中文"', part)
                part = part.replace(">EN<", ">中文<")
            if low.startswith("<link") or low.startswith("<script") or low.startswith("<form"):
                m = re.search(r'(href|src|data-target)="([^"]*)"', part)
                if m:
                    v = m.group(2)
                    nv = rewrite_url(v, rel, d)
                    part = part.replace('%s="%s"' % (m.group(1), v), '%s="%s"' % (m.group(1), nv), 1)
                out.append(part)
                continue
            if low.startswith("<a "):
                m = re.search(r'href="([^"]*)"', part)
                if m:
                    newv = rewrite_url(m.group(1), rel, d)
                    part = part.replace('href="%s"' % m.group(1), 'href="%s"' % newv, 1)
                # translate translatable attributes on anchors
                part = ATTR_RE.sub(lambda mm: '%s="%s"' % (
                    mm.group(1), tr(mm.group(2), d, missing) if mm.group(1) in ("aria-label", "title") else mm.group(2)), part)
            elif low.startswith(("<img", "<input", "<meta", "<source", "<video", "<select", "<button")):
                def repl(mm):
                    k, v = mm.group(1), mm.group(2)
                    if k in ("src", "poster"):
                        v = rewrite_url(v, rel, d)
                    elif k in ("alt", "placeholder", "title", "content", "aria-label"):
                        v = tr(v, d, missing)
                    return '%s="%s"' % (k, v)
                part = ATTR_RE.sub(repl, part)
            elif low.startswith("<option"):
                m = re.search(r'>([^<]*)<', part)
            out.append(part)
            continue
        # text node
        if in_script:
            if is_ld:
                try:
                    ld = json.loads(part)

                    def tr_ld(node):
                        if isinstance(node, dict):
                            for k, v in node.items():
                                if k in ("headline", "description", "name") and isinstance(v, str):
                                    node[k] = d.get(v, v)
                                else:
                                    tr_ld(v)
                        elif isinstance(node, list):
                            for x in node:
                                tr_ld(x)

                    tr_ld(ld)
                    if isinstance(ld, dict):
                        ld["inLanguage"] = "en"
                    part = json.dumps(ld, ensure_ascii=False)
                except Exception:
                    pass
            out.append(part)
            continue
        out.append(tr(part, d, missing))
    return "".join(out)


def main():
    d = load_dict()
    missing = set()
    written = 0
    # EN homepage random-file cards (inline JSON inside index.html)
    rc_path = os.path.join(V2, "assets", "data", "random-cards.json")
    en_cards_json = None
    if os.path.exists(rc_path):
        with open(rc_path, encoding="utf-8") as fh:
            zcards = json.load(fh)
        eout = []
        for c in zcards:
            eout.append({
                "id": c.get("id", ""),
                "t": tr(c.get("t", ""), d, missing).strip(),
                "d": tr(c.get("d", ""), d, missing).strip(),
                "p": tr(c.get("p", ""), d, missing).strip(),
                "s": tr(c.get("s", ""), d, missing).strip(),
                "href": c.get("href", ""),
                "img": c.get("img", ""),
                "alt": tr(c.get("alt", ""), d, missing).strip(),
            })
        en_cards_json = json.dumps(eout, ensure_ascii=False)

    for dp, _, fs in os.walk(V2):
        rel_dp = os.path.relpath(dp, V2)
        if rel_dp.startswith(("en", "tools", "data")) or "/tools" in dp:
            continue
        for f in fs:
            if not f.endswith(".html"):
                continue
            src = os.path.join(dp, f)
            rel = os.path.relpath(src, V2).replace(os.sep, "/")
            if rel.startswith("en/"):
                continue
            html_text = open(src, encoding="utf-8").read()
            en_html = translate_page(html_text, rel, d, missing)
            # brand wordmark: English pages show the English brand title
            en_html = re.sub(r'<span class="brand-name"><b>[^<]*</b><span>[^<]*</span></span>',
                             '<span class="brand-name"><b>UAP INTELLIGENCE</b><span>INDEPENDENT ARCHIVE</span></span>',
                             en_html, count=1)
            # language switch label on English pages: 中文
            en_html = re.sub(r'(<a[^>]*id="lang-link"[^>]*>)[^<]*(</a>)', r'\1中文\2', en_html, count=1)
            # swap the inline random-cards JSON with the English version
            if en_cards_json is not None:
                en_html = re.sub(r'(<script type="application/json" id="random-cards-data">).*?(</script>)',
                                 lambda m: m.group(1) + en_cards_json + m.group(2), en_html, flags=re.S)
            # insert hreflang alternates for both languages
            alt = ('<link rel="alternate" hreflang="zh-Hant" href="%s%s">\n'
                   '<link rel="alternate" hreflang="en" href="%sen/%s">\n'
                   '<link rel="alternate" hreflang="x-default" href="%s%s">\n') % (SITE, rel, SITE, rel, SITE, rel)
            out_path = os.path.join(V2, "en", rel)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            if "</head>" in en_html and 'hreflang="en"' not in en_html:
                en_html = en_html.replace("</head>", alt + "</head>", 1)
            # add same hreflang block to zh page once
            if 'hreflang="en"' not in html_text:
                html_text = html_text.replace("</head>", alt + "</head>", 1)
                with open(src, "w", encoding="utf-8") as fh:
                    fh.write(html_text)
            with open(out_path, "w", encoding="utf-8") as fh:
                fh.write(en_html)
            written += 1

    # add EN URLs to sitemap
    sm_path = os.path.join(V2, "sitemap.xml")
    if os.path.exists(sm_path):
        sm = open(sm_path, encoding="utf-8").read()
        add = []
        for dp, _, fs in os.walk(os.path.join(V2, "en")):
            for f in fs:
                if f.endswith(".html") and f != "404.html":
                    relp = os.path.relpath(os.path.join(dp, f), V2).replace(os.sep, "/")
                    if "<loc>%s%s</loc>" % (SITE, relp) not in sm:
                        add.append('  <url><loc>%s%s</loc></url>\n' % (SITE, relp))
        if add:
            sm = sm.replace("</urlset>", "".join(add) + "</urlset>")
            open(sm_path, "w", encoding="utf-8").write(sm)

    if missing:
        print("missing translations: %d" % len(missing))
        for m in sorted(missing)[:40]:
            print("  MISS:", m[:90])
        return 1
    print("wrote %d English pages" % written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
