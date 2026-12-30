#!/usr/bin/env python3
"""UAP Intelligence 2.0 — data + static-site validation.

Usage: python3 v2/tools/validate.py
Exit code 0 = all checks passed, 1 = failures (printed).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(HERE)
DATA = os.path.join(V2, "data")
SITE_PREFIX = "/uap-investigation/v2/"

STATUSES = {"official_record", "explained", "unresolved", "witness_claim", "research_hypothesis", "source_pending"}
COLLECTIONS = {"official_records", "civilian_lore_claims"}
SHAPE_TAGS = {"disc", "oval", "v_formation", "lights", "sphere", "humanoid", "cigar", "triangle", "beam", "dark_object", "smoke", "geometric"}
PRECISIONS = {"day", "month", "year", "range", "unknown"}
EVIDENCE = {"video_flir", "still_image", "radar", "sensor_data", "official_document",
            "congressional_testimony", "witness_testimony", "media_report", "archive_record", "other"}
RIGHTS = {"public_domain", "licensed", "permission_required", "link_only", "unknown"}

# Every image shown on the site must carry one of these role labels, so no
# image is ever displayed unlabelled (or silently mislabelled as context).
# Values map to display labels in build_site.py MEDIA_ROLE.
IMAGE_ROLES = {"event_original_footage", "official_archive_photo",
               "location_context_photo", "document_image",
               "witness_image_unverified", "official_video_still"}

BANNED = [
    "TS//SCI", "TS // SCI", "NOFORN", "已被證實", "外星人種族",
    "官方確認外星", "confirmed extraterrestrial",
]

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def validate_events(events, sources):
    known = {s["id"] for s in sources}
    ids = set()
    slugs = set()
    for e in events:
        for k in ["id", "slug", "title", "date", "date_precision", "location", "status", "status_note",
                  "summary", "facts", "evidence_types", "timeline", "sources", "official_findings",
                  "open_questions", "alternative_explanations", "editorial_analysis", "tags",
                  "first_added", "last_verified", "related", "featured"]:
            if k not in e:
                err("event %s missing field %s" % (e.get("id"), k))
        if not re.match(r"^UAP-\d{3}$", e["id"]):
            err("event id pattern: %s" % e["id"])
        if e["id"] in ids:
            err("duplicate event id %s" % e["id"])
        ids.add(e["id"])
        if e["slug"] in slugs:
            err("duplicate slug %s" % e["slug"])
        slugs.add(e["slug"])
        if e["status"] not in STATUSES:
            err("event %s bad status %s" % (e["id"], e["status"]))
        if not isinstance(e.get("collections"), list) or not e["collections"]:
            err("event %s must belong to at least one collection" % e["id"])
        elif not set(e["collections"]).issubset(COLLECTIONS):
            err("event %s has invalid collection value(s)" % e["id"])
        if not isinstance(e.get("shape_tags"), list) or not set(e.get("shape_tags", [])).issubset(SHAPE_TAGS):
            err("event %s has invalid shape_tags" % e["id"])
        if e["date_precision"] not in PRECISIONS:
            err("event %s bad date_precision" % e["id"])
        if e["date_precision"] == "range" and not e.get("date_end"):
            err("event %s range without date_end" % e["id"])
        if not re.match(r"^\d{4}(-\d{2}){0,2}$", e["date"]):
            err("event %s date format %s" % (e["id"], e["date"]))
        if e["status"] == "unresolved" and not e["sources"]:
            err("event %s unresolved without sources" % e["id"])
        if e["status"] in ("official_record", "explained") and not e["sources"]:
            err("event %s claims %s without sources" % (e["id"], e["status"]))
        for s in e["sources"]:
            if s not in known:
                err("event %s unknown source %s" % (e["id"], s))
        for r in e["related"]:
            if r not in ids and r not in {x["id"] for x in events}:
                err("event %s related id missing %s" % (e["id"], r))
        for t in e["evidence_types"]:
            if t not in EVIDENCE:
                err("event %s bad evidence type %s" % (e["id"], t))
        loc = e["location"]
        if loc:
            lat, lon = loc.get("lat"), loc.get("lon")
            if (lat is None) != (lon is None):
                err("event %s lat/lon half-set" % e["id"])
            if lat is not None and (not (-90 <= lat <= 90) or not (-180 <= lon <= 180)):
                err("event %s coords out of range" % e["id"])
            if lat is not None and loc.get("precision") == "unknown":
                err("event %s has coords but precision unknown" % e["id"])
        if re.search(r"\b\d{1,2}\.\d{3,}\b", e["summary"]):
            warnings.append("event %s summary looks like it embeds precise coordinates" % e["id"])
    return ids, slugs


def validate_sources(sources):
    ids = set()
    for s in sources:
        for k in ["id", "title", "publisher", "url", "source_type", "published_at", "language",
                  "checked_at", "http_status", "link_state", "note"]:
            if k not in s:
                err("source %s missing field %s" % (s.get("id"), k))
        if s["id"] in ids:
            err("duplicate source id %s" % s["id"])
        ids.add(s["id"])
        if not s["url"].startswith("http"):
            err("source %s bad url" % s["id"])
        if s["link_state"] == "ok" and s["http_status"] != 200:
            err("source %s link_state ok but status %s" % (s["id"], s["http_status"]))


def validate_documents(documents, sources):
    known = {s["id"] for s in sources}
    ids = set()
    for d in documents:
        for k in ["id", "source_id", "title", "publisher", "document_type", "published_at", "language", "summary", "note"]:
            if k not in d:
                err("document %s missing %s" % (d.get("id"), k))
        if d["source_id"] not in known:
            err("document %s unknown source_id %s" % (d["id"], d["source_id"]))
        if d["id"] in ids:
            err("duplicate document id %s" % d["id"])
        ids.add(d["id"])


def validate_media(media, sources, event_ids):
    known = {s["id"] for s in sources}
    for v in media["videos"]:
        if v["rights_status"] not in RIGHTS:
            err("video %s bad rights_status" % v["id"])
        if v["source_id"] not in known:
            err("video %s unknown source" % v["id"])
        if v["event_id"] not in event_ids:
            err("video %s unknown event" % v["id"])
        for k in ("source_url", "publisher", "alt", "description", "duration_seconds"):
            if k not in v or v[k] in ("", None):
                err("video %s missing field %s" % (v["id"], k))
        ext = os.path.splitext(v.get("video", ""))[1].lower()
        if ext not in (".mp4", ".webm"):
            err("video %s unsupported file extension %s" % (v["id"], ext))
        for p in ("video", "poster"):
            fp = os.path.normpath(os.path.join(V2, v[p]))
            if not os.path.exists(fp):
                err("video %s missing file %s" % (v["id"], v[p]))
    for im in media["images"]:
        if im["rights_status"] not in RIGHTS:
            err("image %s bad rights" % im["id"])
        if not os.path.exists(os.path.join(V2, im["file"])):
            err("image %s missing file" % im["id"])
        if im.get("role") not in IMAGE_ROLES:
            err("image %s bad/missing role %r" % (im["id"], im.get("role")))
        if im.get("event_id") not in event_ids:
            err("image %s unknown event %s" % (im["id"], im.get("event_id")))
        if im.get("source_id") not in known:
            err("image %s unknown source %s" % (im["id"], im.get("source_id")))
    seen_ctx = set()
    for im in media.get("context_images", []):
        for k in ["id", "event_ids", "title", "url", "alt", "description", "credit",
                  "license", "license_url", "source_url", "rights_note"]:
            if k not in im or im[k] in ("", [], None):
                err("context image %s missing field %s" % (im.get("id"), k))
        if im["id"] in seen_ctx:
            err("duplicate context image id %s" % im["id"])
        seen_ctx.add(im["id"])
        for eid in im.get("event_ids", []):
            if eid not in event_ids:
                err("context image %s unknown event %s" % (im["id"], eid))
        for k in ("url", "source_url", "license_url"):
            if not str(im.get(k, "")).startswith("https://"):
                err("context image %s %s must be https" % (im["id"], k))
        if len(im.get("alt", "")) < 8:
            err("context image %s alt too short" % im["id"])
        if im.get("role") not in IMAGE_ROLES:
            err("context image %s bad/missing role" % im["id"])
        if "unknown" in str(im.get("license", "")).lower() and "commons" not in str(im.get("source_url", "")):
            err("context image %s license unknown but no source page" % im["id"])
        if im.get("id") == "ctx-passaic-1952":
            if "Getty" not in im.get("rights_note", "") or "review required" not in im.get("license", "").lower():
                err("ctx-passaic-1952 must retain its Getty rights conflict warning")
            if im.get("license_url") != im.get("source_url"):
                err("ctx-passaic-1952 rights link must point to its Commons file record")
        if im.get("archive_record_url"):
            if not str(im["archive_record_url"]).startswith("https://"):
                err("context image %s archive_record_url must be https" % im["id"])
            if not im.get("archive_identifier"):
                err("context image %s archive_record_url missing archive_identifier" % im["id"])


def check_event_image_roles(events, media):
    """Per event: every image attached to the event page must carry a valid
    role label, and an event with no official video and no context image must
    show the NO VERIFIED EVENT IMAGE fallback in its generated case page
    (mirrors build_site.build_case_page, incl. the UAP-004 special case)."""
    video_events = {v["event_id"] for v in media.get("videos", [])}
    video_events.add("UAP-004")  # shows the three Navy videos filed under 001/002/003
    ctx_by_event = {}
    for im in media.get("context_images", []):
        for eid in im.get("event_ids", []):
            ctx_by_event.setdefault(eid, []).append(im)
    still_by_event = {}
    for im in media.get("images", []):
        still_by_event.setdefault(im.get("event_id"), []).append(im)
    for e in events:
        attached = ctx_by_event.get(e["id"], []) + still_by_event.get(e["id"], [])
        for im in attached:
            if im.get("role") not in IMAGE_ROLES:
                err("event %s image %s lacks a valid role label" % (e["id"], im.get("id")))
        if e["id"] not in video_events and e["id"] not in ctx_by_event:
            page = os.path.join(V2, "cases", "%s.html" % e["slug"])
            if not os.path.exists(page):
                warnings.append("event %s case page not generated; cannot verify NO VERIFIED EVENT IMAGE fallback" % e["id"])
            elif "NO VERIFIED EVENT IMAGE" not in open(page, encoding="utf-8").read():
                err("event %s has no video/image but its case page lacks the NO VERIFIED EVENT IMAGE fallback" % e["id"])


def validate_html():
    """Every internal link/asset must exist; banned words must be absent; each page
    needs title/description/canonical/h1; no external <script>."""
    htmls = []
    for dp, _, fs in os.walk(V2):
        if os.sep + "tools" in dp:
            continue
        for f in fs:
            if f.endswith(".html"):
                htmls.append(os.path.join(dp, f))
    checked = 0
    for h in sorted(htmls):
        s = open(h, encoding="utf-8").read()
        rel = os.path.relpath(h, V2).replace(os.sep, "/")
        if "<title>" not in s:
            err("%s: no <title>" % rel)
        if 'name="description"' not in s:
            err("%s: no meta description" % rel)
        if 'rel="canonical"' not in s:
            err("%s: no canonical" % rel)
        if rel.startswith("en/"):
            expected_url = "https://fung2222.github.io/uap-investigation/v2/" + rel
            if '<link rel="canonical" href="%s">' % expected_url not in s:
                err("%s: English canonical does not match its page URL" % rel)
            if '<meta property="og:url" content="%s">' % expected_url not in s:
                err("%s: English Open Graph URL does not match its page URL" % rel)
            if '<meta property="og:locale" content="en_US">' not in s:
                err("%s: English Open Graph locale must be en_US" % rel)
            if '<meta property="og:site_name" content="UAP INTELLIGENCE">' not in s:
                err("%s: English Open Graph site name must be UAP INTELLIGENCE" % rel)
        if s.count("<h1") != 1:
            err("%s: expected exactly one <h1>, got %d" % (rel, s.count("<h1")))
        for banned in BANNED:
            if banned in s:
                err("%s: contains banned phrase %r" % (rel, banned))
        if re.search(r'<script[^>]+src="https?://', s):
            err("%s: external script" % rel)
        for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
            u = m.group(1)
            if u.startswith(("http://", "https://", "mailto:", "#", "data:", "javascript:", "tel:")):
                continue
            if "${" in u or "{" in u:
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(h), u.split("#")[0].split("?")[0]))
            checked += 1
            if not os.path.exists(target):
                err("%s: broken internal link %s" % (rel, u))
    video_page = os.path.join(V2, "gallery", "videos.html")
    if os.path.exists(video_page):
        video_html = open(video_page, encoding="utf-8").read()
        for item in load("media.json").get("videos", []):
            ext = os.path.splitext(item.get("video", ""))[1].lower()
            mime = {".mp4": "video/mp4", ".webm": "video/webm"}.get(ext)
            expected = '<source src="../%s" type="%s">' % (item.get("video", ""), mime)
            if mime and expected not in video_html:
                err("video %s generated source MIME/path mismatch" % item.get("id"))

    gallery_page = os.path.join(V2, "gallery", "images.html")
    if os.path.exists(gallery_page):
        gallery_html = open(gallery_page, encoding="utf-8").read()
        for token in ("data-gallery-filter", "gallery-filter-q", "gallery-filter-role", "gallery-filter-status", "data-gallery-section"):
            if token not in gallery_html:
                err("image gallery missing filter element %s" % token)
        all_gallery_items = load("media.json").get("context_images", []) + load("media.json").get("images", [])
        for item in all_gallery_items:
            if str(item.get("license", "")).strip().lower().startswith("rights review required"):
                if ("img-" + item["id"]) in gallery_html:
                    err("rights-review image %s must not appear in public gallery" % item["id"])
                continue
            if ("img-" + item["id"]) not in gallery_html or ("data-gallery-role=" + chr(34) + item.get("role", "") + chr(34)) not in gallery_html:
                err("image gallery card %s missing searchable role metadata" % item["id"])
    return len(htmls), checked


def check_bilingual():
    """Every zh page needs an /en/ mirror, and EN pages must not leak Chinese
    text (brand name allowed)."""
    zh_pages = []
    for dp, _, fs in os.walk(V2):
        rel_dp = os.path.relpath(dp, V2).replace(os.sep, "/")
        if rel_dp.startswith(("en", "tools", "data")):
            continue
        for f in fs:
            if f.endswith(".html"):
                zh_pages.append(os.path.relpath(os.path.join(dp, f), V2).replace(os.sep, "/"))
    cjk = re.compile(r"[\u3400-\u9fff]+")
    for rel in zh_pages:
        en = os.path.join(V2, "en", rel)
        if not os.path.exists(en):
            err("missing EN mirror for %s" % rel)
            continue
        s = open(en, encoding="utf-8").read()
        s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
        s = re.sub(r'<[^>]+>', " ", s)
        for m in cjk.finditer(s):
            txt = m.group(0)
            if txt == "中文":
                continue
            err("EN page %s contains Chinese text: %r" % (rel, s[max(0, m.start()-15):m.end()+15].strip()))
            break


def check_structured_data():
    """Guard: SEO structured data must exist and stay parseable, and the EN
    dictionary must not smuggle Chinese brand text into English metadata."""
    cjk = re.compile(r"[\u3400-\u9fff]")
    en = load("i18n/en.json")
    for k, v in en.items():
        if isinstance(v, str) and cjk.search(v) and v != "中文":
            err("en.json value still has Chinese: %r => %r" % (k[:40], v[:60]))
    zh_pages = []
    for dp, _, fs in os.walk(V2):
        rel_dp = os.path.relpath(dp, V2).replace(os.sep, "/")
        if rel_dp.startswith(("en", "tools", "data", "assets")):
            continue
        for f in fs:
            if f.endswith(".html"):
                zh_pages.append(os.path.relpath(os.path.join(dp, f), V2).replace(os.sep, "/"))
    for rel in zh_pages:
        s = open(os.path.join(V2, rel), encoding="utf-8").read()
        if 'hreflang="en"' not in s or 'hreflang="zh-Hant"' not in s:
            err("%s is missing hreflang alternate links (run build_site.py AND build_en.py)" % rel)
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        for b in blocks:
            try:
                json.loads(b)
            except Exception as exc:
                err("invalid JSON-LD on %s: %s" % (rel, exc))
        if 'class="breadcrumb"' in s and '"BreadcrumbList"' not in s:
            err("%s has a breadcrumb nav but no BreadcrumbList JSON-LD" % rel)
    idx = open(os.path.join(V2, "index.html"), encoding="utf-8").read()
    if '"SearchAction"' not in idx or '"WebSite"' not in idx:
        err("index.html missing WebSite/SearchAction JSON-LD")
    if 'name="google-site-verification"' not in idx:
        err("index.html missing google-site-verification meta (Search Console)")
    for dp, _, fs in os.walk(os.path.join(V2, "en")):
        for f in fs:
            if not f.endswith(".html"):
                continue
            s = open(os.path.join(dp, f), encoding="utf-8").read()
            for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
                if cjk.search(b):
                    err("EN JSON-LD still contains Chinese: %s" % os.path.relpath(os.path.join(dp, f), V2))
                    break


def check_css_vars():
    css = open(os.path.join(V2, "assets/css/main.css"), encoding="utf-8").read()
    for tok in ["--bg", "--panel", "--cyan", "--mint", "--amber", "--fg", "--muted"]:
        if tok + ":" not in css:
            err("css missing token %s" % tok)


def check_media_fields(media):
    """Guard: videos/images carry media_type, original_date, edited_status and show them."""
    types = {"ir", "eo", "photo", "phone", "radar", "unknown"}
    edited = {"official_release", "edited", "secondary", "unknown"}
    for kind in ("videos", "images"):
        for it in media.get(kind, []):
            if it.get("media_type") not in types:
                err("%s %s: media_type missing/invalid (%r)" % (kind[:-1], it.get("id"), it.get("media_type")))
            if "original_date" not in it:
                err("%s %s: original_date missing" % (kind[:-1], it.get("id")))
            if it.get("edited_status") not in edited:
                err("%s %s: edited_status missing/invalid" % (kind[:-1], it.get("id")))
    vp_ = os.path.join(V2, "gallery", "videos.html")
    if os.path.exists(vp_):
        n = open(vp_, encoding="utf-8").read().count('class="media-facts"')
        if n != len(media.get("videos", [])):
            err("gallery/videos.html: media-facts blocks %d != videos %d" % (n, len(media.get("videos", []))))
    ip_ = os.path.join(V2, "gallery", "images.html")
    if os.path.exists(ip_):
        n = open(ip_, encoding="utf-8").read().count('class="media-facts"')
        if n < len(media.get("images", [])):
            err("gallery/images.html: media-facts blocks %d < images %d" % (n, len(media.get("images", []))))



def check_context_image_gallery_links(media, events):
    """Guard: gallery cards link every related event and expose a direct
    Creative Commons licence URL separately from the image source."""
    fp = os.path.join(V2, "gallery", "images.html")
    if not os.path.exists(fp):
        err("gallery/images.html missing")
        return
    html = open(fp, encoding="utf-8").read()
    slug_by_id = {e["id"]: e["slug"] for e in events}
    for im in media.get("context_images", []):
        event_ids = im.get("event_ids", [])
        if len(event_ids) != len(set(event_ids)):
            err("context image %s has duplicate event_ids" % im.get("id"))
        if str(im.get("license", "")).strip().lower().startswith("rights review required"):
            # This record remains in research data but is intentionally absent from public output.
            continue
        for eid in event_ids:
            slug = slug_by_id.get(eid)
            if slug and ('<a href="../cases/%s.html">%s</a>' % (slug, eid)) not in html:
                err("context image %s gallery card missing related event link %s" % (im.get("id"), eid))
            if slug:
                case_path = os.path.join(V2, "cases", slug + ".html")
                if not os.path.exists(case_path):
                    err("context image %s missing generated case page %s" % (im.get("id"), slug))
                else:
                    case_html = open(case_path, encoding="utf-8").read()
                    if im.get("rights_note") and 'class="case-context-rights"' not in case_html:
                        err("context image %s case page missing visible rights note" % im.get("id"))
                    if 'class="case-context-meta"' not in case_html:
                        err("context image %s case page missing credit / licence metadata" % im.get("id"))
        license_url = im.get("license_url", "")
        if im.get("rights_note") and 'class="gcard-rights-note"' not in html:
            err("context image %s gallery card missing visible rights note" % im.get("id"))
        if license_url and license_url != im.get("source_url", ""):
            if ('class="rights-info-link" href="%s"' % license_url) not in html:
                err("context image %s gallery card missing rights information link" % im.get("id"))
        elif license_url and '原始來源／權利資料' not in html:
            err("context image %s gallery card missing combined source / rights link label" % im.get("id"))


def check_doc_fields(documents):
    """Guard: documents carry version / pages / redaction_status / copyright_status and show doc-facts."""
    for d in documents:
        for k in ("version", "pages", "redaction_status", "copyright_status"):
            if k not in d:
                err("doc %s: missing %s" % (d.get("id"), k))
        if d.get("redaction_status") not in ("unknown", "partial", "redacted", "none"):
            err("doc %s: bad redaction_status %r" % (d.get("id"), d.get("redaction_status")))
        if d.get("copyright_status") not in ("us_gov", "third_party", "unknown"):
            err("doc %s: bad copyright_status %r" % (d.get("id"), d.get("copyright_status")))
    fp = os.path.join(V2, "documents", "index.html")
    non_reports = [d for d in documents if d.get("document_type") != "report"]
    reports = [d for d in documents if d.get("document_type") == "report"]
    if os.path.exists(fp):
        n = open(fp, encoding="utf-8").read().count('class="media-facts doc-facts"')
        if n != len(non_reports):
            err("documents/index.html: doc-facts %d != non-report documents %d" % (n, len(non_reports)))
    else:
        err("documents/index.html missing")
    rp = os.path.join(V2, "reports", "index.html")
    if not os.path.exists(rp):
        err("reports/index.html missing")
    else:
        report_html = open(rp, encoding="utf-8").read()
        rn = report_html.count('class="media-facts doc-facts"')
        if rn != len(reports):
            err("reports/index.html: doc-facts %d != report documents %d" % (rn, len(reports)))
        report_ids = {d["id"] for d in reports}
        actual_ids = set(re.findall(r'<details class="doc-acc" id="([^"]+)"', report_html))
        if actual_ids != report_ids:
            err("reports/index.html: report record anchors differ from canonical documents")
        if "UAP 報告庫" not in report_html:
            err("reports/index.html: missing report library heading")
        if "documents/index.html" not in report_html:
            err("reports/index.html: missing return link to document archive")


def check_sources_index(sources):
    """Guard: sources/index.html lists every source with usage rows."""
    fp = os.path.join(V2, "sources", "index.html")
    if not os.path.exists(fp):
        err("sources/index.html missing")
        return
    t = open(fp, encoding="utf-8").read()
    n = t.count('class="src-index-item"')
    if n != len(sources):
        err("sources/index.html: %d source items != %d sources" % (n, len(sources)))
    if t.count("引用事件") < len(sources):
        err("sources/index.html: usage rows missing")
    event_pages = {e["slug"] + ".html" for e in load("events.json")}
    for f in os.listdir(os.path.join(V2, "cases")):
        if f in event_pages:
            c = open(os.path.join(V2, "cases", f), encoding="utf-8").read()
            if "sources/index.html" not in c:
                err("cases/%s: missing link to sources index" % f)


def check_research_mode(events):
    """Guard: research-mode toggle on every page + research data block on every case page."""
    for dp, _, fs in os.walk(V2):
        if os.sep + "tools" in dp:
            continue
        for f in fs:
            if not f.endswith(".html"):
                continue
            t = open(os.path.join(dp, f), encoding="utf-8").read()
            if 'id="research-toggle"' not in t:
                err("%s: missing research-toggle" % os.path.relpath(os.path.join(dp, f), V2))
    n = 0
    event_pages = {e["slug"] + ".html" for e in events}
    for f in os.listdir(os.path.join(V2, "cases")):
        if f in event_pages:
            t = open(os.path.join(V2, "cases", f), encoding="utf-8").read()
            if 'id="research-data"' not in t:
                err("cases/%s: missing research-data" % f)
            else:
                n += 1
    if n != len(events):
        err("research-data blocks %d != events %d" % (n, len(events)))


def check_bottom_nav():
    """Guard: every zh page (and en mirror) carries the 5-item bottom nav."""
    missing = 0
    for dp, _, fs in os.walk(V2):
        if os.sep + "tools" in dp:
            continue
        for f in fs:
            if not f.endswith(".html"):
                continue
            fp = os.path.join(dp, f)
            t = open(fp, encoding="utf-8").read()
            rel = os.path.relpath(fp, V2).replace(os.sep, "/")
            if 'class="bottom-nav"' not in t:
                err("%s: missing bottom-nav" % rel)
                continue
            seg = t.split('class="bottom-nav"', 1)[1].split("</nav>", 1)[0]
            if seg.count("<a ") != 5:
                err("%s: bottom-nav should have 5 links, got %d" % (rel, seg.count("<a ")))
    for extra in ("media.html", "explore.html"):
        if not os.path.exists(os.path.join(V2, extra)):
            err("missing page %s" % extra)


def check_rights_review_images_hidden(media):
    """Explicit rights-review records must not leak into public HTML or image sitemap."""
    hidden = [
        im for im in media.get("context_images", [])
        if str(im.get("license", "")).strip().lower().startswith("rights review required")
    ]
    public_files = []
    for dp, _, fs in os.walk(V2):
        for name in fs:
            if name.endswith(".html") or name == "sitemap.xml":
                fp = os.path.join(dp, name)
                try:
                    public_files.append((os.path.relpath(fp, V2).replace(os.sep, "/"),
                                         open(fp, encoding="utf-8").read()))
                except OSError:
                    continue
    for im in hidden:
        candidates = [im.get("file", ""), im.get("url", "")]
        for rel, content in public_files:
            for candidate in candidates:
                if candidate and candidate in content:
                    err("%s: rights-review image %s is still publicly referenced" % (rel, im["id"]))
                    break


def check_event_collections(events):
    """Guard: both primary collections are generated from the same canonical event records."""
    specs = [
        ("official_records", "cases/official-records.html", "官方紀錄", "Official Records"),
        ("civilian_lore_claims", "cases/civilian-lore.html", "民間傳說與主張", "Civilian Lore & Claims"),
    ]
    for key, rel, zh_title, en_title in specs:
        expected = {e["id"] for e in events if key in e.get("collections", [])}
        fp = os.path.join(V2, rel)
        if not os.path.exists(fp):
            err("%s: missing collection page" % rel)
            continue
        html = open(fp, encoding="utf-8").read()
        actual = set(re.findall(r'data-id="(UAP-\d{3})"', html))
        if actual != expected:
            err("%s: event card set differs from canonical collection (%d != %d)" % (rel, len(actual), len(expected)))
        for control in ("case-country", "case-year", "case-region", "case-shape", "case-media", "case-evidence"):
            if 'id="%s"' % control not in html:
                err("%s: missing discovery filter %s" % (rel, control))
        en_fp = os.path.join(V2, "en", rel)
        if not os.path.exists(en_fp):
            err("en/%s: missing English collection mirror" % rel)
        else:
            en_html = open(en_fp, encoding="utf-8").read()
            if en_title not in en_html:
                err("en/%s: missing translated collection heading" % rel)

    index = open(os.path.join(V2, "cases", "index.html"), encoding="utf-8").read()
    for href in ("official-records.html", "civilian-lore.html"):
        if href not in index:
            err("cases/index.html: missing collection entry link %s" % href)
    if index.count('class="collection-entry ') != 2:
        err("cases/index.html: expected two primary collection entry cards")


def check_p4_integrated_exploration(events, documents):
    """P4 guardrails for dynamic shape, lore, map, timeline and archive pages."""
    shape_page = open(os.path.join(V2, "phenomena.html"), encoding="utf-8").read()
    for e in events:
        for tag in e.get("shape_tags", []):
            if 'data-shape="%s"' % tag not in shape_page:
                err("phenomena.html: missing shape group %s" % tag)
    if "民間傳說與主張事件" not in shape_page:
        err("phenomena.html: missing civilian claims collection")
    timeline = open(os.path.join(V2, "timeline.html"), encoding="utf-8").read()
    for d in documents:
        if not d.get("published_at"): continue
        folder = "reports" if d.get("document_type") == "report" else "documents"
        if "%s/index.html#%s" % (folder, d["id"]) not in timeline:
            err("timeline.html: wrong document destination %s" % d["id"])
    map_page = open(os.path.join(V2, "map.html"), encoding="utf-8").read()
    for control in ("map-region", "map-country", "map-year", "map-collection"):
        if 'id="%s"' % control not in map_page: err("map.html: missing filter %s" % control)
    for rel in ("reports/index.html", "documents/index.html"):
        page = open(os.path.join(V2, rel), encoding="utf-8").read()
        for control in ("archive-search", "archive-year", "archive-publisher", "archive-language"):
            if 'id="%s"' % control not in page: err("%s missing filter %s" % (rel, control))
        for d in documents:
            if (d.get("document_type") == "report") != rel.startswith("reports/"): continue
            if 'id="%s" data-publisher=' % d["id"] not in page:
                err("%s missing metadata for %s" % (rel, d["id"]))
    for rel in ("map.html", "timeline.html", "phenomena.html", "reports/index.html", "documents/index.html"):
        if not os.path.exists(os.path.join(V2, "en", rel)): err("en/%s missing" % rel)


def check_evidence_levels(events):
    """Guard: every event has an E0-E4 level and a basis; the case page shows it."""
    levels = {"E0", "E1", "E2", "E3", "E4"}
    for e in events:
        lv = e.get("evidence_level")
        if lv not in levels:
            err("%s: evidence_level missing or invalid (%r)" % (e["id"], lv))
        if not (e.get("evidence_basis") or "").strip():
            err("%s: evidence_basis missing" % e["id"])
        h = os.path.join(V2, "cases", e["slug"] + ".html")
        if os.path.exists(h):
            t = open(h, encoding="utf-8").read()
            if 'class="ev-rating"' not in t:
                err("cases/%s.html: missing evidence rating block" % e["slug"])
    mh = os.path.join(V2, "methodology.html")
    if 'id="evidence-levels"' not in open(mh, encoding="utf-8").read():
        err("methodology.html: missing evidence-levels section")


def check_case_blocks(events, documents):
    """Guard: case pages show the four evidence blocks in order; the status
    legend lists all six statuses; every document links to related events."""
    req = ["已知事實", "未能確認", "其他合理解釋", "證據限制"]
    req_en = ["Known facts", "Unconfirmed", "Other plausible explanations", "Evidence limitations"]
    for e in events:
        h = os.path.join(V2, "cases", e["slug"] + ".html")
        if not os.path.exists(h):
            continue
        s = open(h, encoding="utf-8").read()
        pos = [s.find("<h2>%s</h2>" % t) for t in req]
        if any(p < 0 for p in pos):
            err("cases/%s.html: missing one of the four evidence blocks" % e["slug"])
        elif pos != sorted(pos):
            err("cases/%s.html: evidence blocks out of order" % e["slug"])
        if '<ul class="evidence-limits">' not in s:
            err("cases/%s.html: missing evidence-limits list" % e["slug"])
        en = os.path.join(V2, "en", "cases", e["slug"] + ".html")
        if os.path.exists(en):
            es = open(en, encoding="utf-8").read()
            for t in req_en:
                if "<h2>%s</h2>" % t not in es:
                    err("en/cases/%s.html: missing heading %s" % (e["slug"], t))
    cs = open(os.path.join(V2, "cases", "index.html"), encoding="utf-8").read()
    if cs.count('class="status-legend"') != 1:
        err("cases/index.html: status legend missing")
    else:
        seg = cs.split('<details class="status-legend">', 1)[1].split("</details>", 1)[0]
        if seg.count("<li>") != 6:
            err("cases/index.html: status legend should list 6 statuses, got %d" % seg.count("<li>"))
    ds = open(os.path.join(V2, "documents", "index.html"), encoding="utf-8").read()
    non_reports = [d for d in documents if d.get("document_type") != "report"]
    n = ds.count('class="doc-related')
    if n != len(non_reports):
        err("documents/index.html: doc-related blocks %d != non-report documents %d" % (n, len(non_reports)))
    report_html = open(os.path.join(V2, "reports", "index.html"), encoding="utf-8").read()
    rn = report_html.count('class="doc-related')
    reports = [d for d in documents if d.get("document_type") == "report"]
    if rn != len(reports):
        err("reports/index.html: doc-related blocks %d != reports %d" % (rn, len(reports)))


def main():
    events = load("events.json")
    sources = load("sources.json")
    documents = load("documents.json")
    media = load("media.json")

    ids, slugs = validate_events(events, sources)
    validate_sources(sources)
    validate_documents(documents, sources)
    validate_media(media, sources, ids)
    check_event_image_roles(events, media)
    n_pages, n_links = validate_html()
    check_bilingual()
    check_css_vars()
    check_case_blocks(events, documents)
    check_event_collections(events)
    check_evidence_levels(events)
    check_p4_integrated_exploration(events, documents)
    check_bottom_nav()
    check_media_fields(media)
    check_context_image_gallery_links(media, events)
    check_rights_review_images_hidden(media)
    check_research_mode(events)
    check_sources_index(sources)
    check_doc_fields(documents)
    check_structured_data()

    # sitemap coverage
    sm = open(os.path.join(V2, "sitemap.xml"), encoding="utf-8").read()
    if "404.html" in sm:
        err("sitemap must not list 404.html")
    for rel in ("cases/official-records.html", "cases/civilian-lore.html"):
        if rel not in sm:
            err("sitemap missing collection page %s" % rel)
    for e in events:
        if "cases/%s.html" % e["slug"] not in sm:
            err("sitemap missing case %s" % e["slug"])

    print("events=%d sources=%d documents=%d videos=%d images=%d html=%d internal_refs=%d"
          % (len(events), len(sources), len(documents), len(media["videos"]), len(media["images"]), n_pages, n_links))
    for w in warnings:
        print("WARN:", w)
    if errors:
        for e in errors:
            print("FAIL:", e)
        print("%d error(s)" % len(errors))
        return 1
    print("OK — all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
