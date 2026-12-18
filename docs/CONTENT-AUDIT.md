> **歷史文件（已被現行交接取代）**：本檔只保留當時審核／設計背景；數量、待辦及指示可能過時。現行狀態請讀 [PROJECT-HANDOVER.md](PROJECT-HANDOVER.md)。

# UAP Intelligence 2.0 — Phase 0 Repository 內容審核

> 審核日期：2026-12-18
> 審核對象：`fung2222/uap-investigation`，分支 `uap-intelligence-2.0-handover`（commit `c3b9c5e`）
> 對照規格：`docs/UAP-INTELLIGENCE-2.0-HANDOVER.md`
> 方法：逐個 HTML／CSS／JS／JSON／圖片／影片檔案掃描；全部內部連結及資產路徑以程式驗證存在；57 條外部連結逐條 HTTP 檢查（2026-12-18，curl、10 秒 timeout）。

---

## 1. Repository 現況

| 項目 | 數字 |
|---|---|
| 檔案總數（不含 `.git`） | 81 |
| 總大小 | 111 MB（`.git` 54 MB、`assets` 57 MB） |
| HTML 頁面 | 29（首頁 + 20 事件頁 + 8 其他） |
| CSS | 2（`base.css` 15.7 KB、`ufo-styles.css` 4.5 KB） |
| JS | 1（`event-pager.js` 1.6 KB） |
| JSON | 2（`events.json` 11 KB、`event.schema.json` 2.4 KB） |
| 圖片 | 37 個檔（16 MB），21 個被頁面引用 |
| 影片 | 3 個 WebM（41 MB） |
| 文件 | README、BRAND-GUIDE、HANDOVER |

分支狀態：`uap-intelligence-2.0-handover` 有 3 個交接 commit（handover 文件、logo、brand guide、schema、events 欄擴充），**未有任何新網站程式碼**。`main` 仍為舊站（最新 `05c0b8b`），GitHub Pages 由 main 提供：<https://fung2222.github.io/uap-investigation/>。

## 2. 現有網站技術及入口

- 純靜態 HTML + CSS + 少量 vanilla JS；無 build step、無框架、無 PWA manifest、無 service worker。
- 入口：`index.html`；子頁在 `pages/`。所有頁面共用 `assets/css/base.css` + `assets/css/ufo-styles.css`。
- `pages/database.html` 以 inline `<script>` 由 `data/events.json` 動態砌出 20 張事件卡；`assets/js/event-pager.js` 只在首頁用（動態卡片）。
- 事件頁 `event-01.html`～`event-20.html` 為**手寫靜態 HTML**，內容同 `events.json` 欄位唔完全同步。
- CSS 有 `hero-bg-stars` 星空動畫；字體用系統字體。

## 3. 頁面清單

| 類別 | 頁面 |
|---|---|
| 首頁 | `index.html` |
| 資料庫 | `pages/database.html` |
| 事件詳情 | `pages/event-01.html` ～ `event-20.html` |
| 圖庫 | `pages/gallery-photos.html`、`pages/gallery-videos.html` |
| 分類 | `pages/species.html`（外星人種族）、`pages/ufo-types.html`（UFO 形態） |
| 探索 | `pages/star-map.html`（星際地圖）、`pages/opinion.html`（編輯部意見） |
| 專欄 | `pages/extraterrestrial.html`（外星生命專欄，12 篇文章） |

## 4. 資料盤點

### `data/events.json`（20 條）
- 欄位：`id`（**數字** 1–20）、`title`、`date`、`location`（字串）、`summary`、`tags`、`source`（單一字串）、`evidence`。
- **不符合** `data/event.schema.json` 新格式（新 schema 要 `id` 字串、`status` 六種列舉、`sources[]` 陣列、`last_verified`、`date_precision`、`location` 物件等）。舊檔 0 項有 `status`／`sources`／`last_verified`。
- 日期格式唔一致：`2015-`、`2007-2012`、`1982-1986`、`1996-至今`、`1980s-2000s` 等（新 schema 要 `date_precision`）。
- 20 條事件：Tic Tac、Go Fast、Gimbal、Pentagon 三段解密、Grusch、Ryan Graves、NASA UAP 報告、Roswell、Phoenix Lights、Rendlesham、AATIP/AAWSAP、Malmstrom、STS-48、O'Hare、USS Kidd、AARO 2024、Skinwalker Ranch、Westall、Hudson Valley、Pine Bush。

### 可信度問題（規格 §4、§2 明確禁止沿用）
1. 首頁寫「**TOP 20 已被證實事件**」、事件頁寫「**確認狀態：官方確認**」——但當中包括 Roswell 1947、Phoenix Lights、Skinwalker Ranch、Pine Bush、Hudson Valley、Westall 等**冇官方「已確認」結論**嘅個案；Grusch 爆料屬 **witness claim**，唔係官方確認。
2. 首頁 hero 有 `分類等級：TS//SCI//NOFORN` 假機密印章（spec §3 明文禁止）；事件頁用 `<span class="classified-stamp">TS // SCI // NOFORN</span>`。
3. 站名「**UAP 機密資料庫**」、文案「我們並不孤獨」「美國政府已公開承認：天空上存在不明空中現象」都偏向戲劇化，同「獨立、冷靜、可查證」定位相反。
4. `species.html`「外星人種族分類」（Greys／Nordics／Reptilians／Hybrids／Tall Whites／Shadow Entities）以分類目錄呈現——規格 §2 講明唔可以作為官方資料庫分類，要搬去「民間主張與文化史」並標示非官方。
5. 冇任何事件有「來源、核實日期、證據類型、限制、未解問題、編輯分析分開」；全部只有一句「資料來源」字串 + 3 條 link。

## 5. 圖片審核

- 37 個圖片檔，只 21 個被頁面引用；`assets/images/events/` 7 張、`species/` 6 個 SVG、`ufo-types/` 8 個 SVG、`pages/images/ufo-hero.jpg` 1 張。
- **重複**：6 個不同檔名係**同一張相**（md5 一樣，503 KB）：`hero-bg-classic.jpg`、`hero-ufo-photo.jpg`、`hero-bg-ufo3.jpg`、`tic-tac.jpg`、`events/04-pentagon-release.jpg`、`events/01-tic-tac.jpg`——即係話「#01 Tic Tac」同「#04 Pentagon 解密」用同一張圖。
- **佔位圖**：5 個 SVG（`placeholder`、`roswell`、`ohare`、`go-fast`、`gimbal`）內容完全一樣（472 bytes 嘅通用 placeholder），唔係真正事件圖。
- 大量 `*.jpg` 只有 2 KB（`hero-bg-ufo.jpg` 2005 bytes 等）——懷疑係損壞 / 得個 header 嘅假圖。
- **完全冇來源／授權／拍攝日期欄位**；alt 有描述但無授權紀錄。未有一張圖有 rights_status。
- 冇 `srcset`、`width/height`（除少數）、大圖未轉 WebP。

## 6. 影片審核

- 3 個本地 WebM（合共 41 MB）：`FLIR1.webm` 4.9 MB、`GIMBAL.webm` 16.9 MB、`GOFAST.webm` 19.4 MB——係美國國防部 2020 年公開嘅官方片段（下載自 Wikimedia Commons，屬美國聯邦政府作品／公有領域，但**repo 未記錄授權依據**）。
- `pages/gallery-videos.html` 有 6 個項目：3 個本地 `<video>` + 3 個 YouTube 連結（Grusch 聽證、NASA 記者會、Phoenix Lights）。本地檔 41 MB 直接打包入 repo／GitHub Pages，違反「避免大影片打包」同手機流量考慮；亦冇 poster、preload="none"、來源說明。
- 影片冇 rights_status、publisher、日期、原始網址紀錄。

## 7. 連結審核

- **內部連結／資產**：368 個內部引用，**0 個真正死鏈**（唯一「缺失」係 `database.html` 內 JS 模板字串，誤報）。
- **外部連結**：57 條 unique；實測 40 條 200、7 條 403（多數係 bot 攔截：defense.gov、nytimes、intel.gov）、**6 條 404（真死鏈）**、4 條 timeout／DNS 失敗。
- 真死鏈（要喺 Phase 2 更新或移除）：
  - `commons.wikimedia.org/wiki/File:Roswell_Daily_Record_1947.jpg`
  - `en.wikipedia.org/wiki/O%27Hare_International_Airport_UFO_sighting`
  - `www.chicagotribune.com/2006/11/16/ufo-spotted-over-o-hare-airport/`
  - `www.nasa.gov/wp-content/uploads/2023/09/uap-independent-study-team-full-report-2023.pdf`
  - `www.nasa.gov/uap/`
  - `www.amazon.com/Hunt-Skinwalker-Science-Confronts-Unexplained/dp/1594774426`
- 未能連線（可能 geo／DNS／站點已搬）：`ufosightings.org`、`aaro.mil`、`af.mil/Portals/.../roswell_report.pdf`、`ufoevidence.org`。
- 好多連結只係 `youtube.com/results?search_query=...`（搜尋頁，唔係官方來源）——唔符合「原始來源」要求。

## 8. SEO / 效能 / 可及性 / 安全

- 29 頁中 **28 頁冇 meta description**；冇 canonical、冇 Open Graph、冇 `sitemap.xml`、冇 `robots.txt`。
- 冇 `lang` 以外的 i18n 設定（頁面 `lang="zh-Hant"` OK）。
- 21 張 `<img>` 全部有 alt（好）。
- 標題有 emoji（`🛸 UAP 機密資料庫`）及篇章用 emoji（📹、🌎 等）— 規格品牌方向要冷靜、可查證，會移除。
- 冇 service worker、冇 manifest、冇 favicon link、冇 theme-color；不可安裝 PWA。
- 無任何 tracking／第三方腳本（好，要維持）。
- 無秘密、無 token 入 repo（好）。

## 9. 可直接重用

- `assets/videos/*.webm` 3 段官方片段（要補 rights_status=public_domain 同原始出處，考慮改為連結或壓縮）。
- `assets/images/events/` 7 張圖（部分重複，要逐一核來源）。
- 20 個事件嘅標題、日期、地點、摘要骨架（要逐條對官方來源校正、加 status / sources / date_precision）。
- `docs/BRAND-GUIDE.md`、`assets/brand/uap-intelligence-logo.svg`（品牌視覺起點）。
- `data/event.schema.json`（新資料格式，需擴充：documents、media、sources 索引）。
- 現有舊站檔案（保留作歷史，不在 main 改動）。

## 10. 必須重寫

- 全站 UI / layout / 導航（手機優先 10 個資訊架構區塊）。
- 全部資料層：由舊 `events.json` 轉新 schema；建 `documents.json`、`media.json`、`sources.json`；加驗證。
- 可信度系統：6 種 status 標籤、日期精度、來源／核實日期／限制／編輯分析分開。
- 搜尋、篩選、排序、時間線、地圖（只限有可靠座標）。
- PWA：manifest、service worker、icons（192／512／maskable）、離線讀已載入頁面。
- SEO：每頁 title／description／canonical／OG、sitemap、robots。
- 圖片：去重、佔位圖移除、核來源、轉 WebP + srcset + lazy。
- 文案：移除「機密／TS//SCI//NOFORN／已被證實／官方確認」等失實字眼；加獨立聲明。
- 種族頁改為「民間主張與文化史」分類（非官方、未經核實）。

## 11. 遷移／重建計劃（安全方式）

- 舊站（main）**不動**；新站全部放喺新目錄 **`v2/`**，喺同一分支 `uap-intelligence-2.0-handover` 開發，完成後 Pages 路徑為 `/uap-investigation/v2/`。
- 保留舊站作 pivot／回滾；正式切換（把 v2 放上 root 或 redirect）留待用戶驗收後再決定。
- 新站目錄（按 spec §8 精神，全部相對路徑，方便日後搬去 root 或 Capacitor）：
  ```
  v2/
    index.html
    cases/index.html, case.html?id=...（或 cases/<id>.html）
    documents/index.html
    gallery/images.html, gallery/videos.html
    timeline.html, map.html, phenomena.html
    research.html, about.html, methodology.html, privacy.html
    assets/{css,js,brand,images}
    data/{events,documents,media,sources}.json
    manifest.webmanifest, sw.js, robots.txt, sitemap.xml
  ```
- 每階段 commit；資料改動要附來源 URL 同 checked_at。
- Phase 順序：Phase 1 品牌／design system → Phase 2 資料（20 事件逐條核來源 + 新 schema）→ Phase 3 網站 MVP（搜尋、篩選、時間線、地圖）→ Phase 4 PWA → Phase 5 QA + Pages。

---

**審核結論**：舊站可用作內容起點，但 UI、資料結構同可信度表述全部要重寫；資料量只得 20 條事件、57 條外部連結（6 條已死）、37 張圖（6 張重複、5 張佔位）、3 段影片。新站由零建立設計系統 + 資料層，舊站原封保留。
