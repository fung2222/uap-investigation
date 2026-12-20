# 網站架構與維護指南

> 更新日期：2026-12-20。現行入口請先讀 docs/PROJECT-HANDOVER.md。

## 1. 系統分層

~~~~text
v2/data/*.json + i18n/en.json
              |
              v
       build_site.py
              |
       Traditional Chinese HTML
              |
              v
         build_en.py
              |
          English HTML
              |
              v
       validate.py (CI gate)
              |
              v
        GitHub Pages deploy
~~~~

網站係靜態輸出。GitHub Pages 唔需要執行 Python；Python 只用於開發／CI 生成頁面。

## 2. 資料責任

| 檔案 | 責任 | 修改原則 |
|---|---|---|
| data/events.json | 事件事實、狀態、時間線、解釋及來源 ID | 每項主張必須有可追溯來源 |
| data/documents.json | 文件 metadata 及摘要 | 一份文件一個穩定 ID，引用 source ID |
| data/sources.json | 原始 URL、發布者、HTTP 狀態、檢查日期 | 403 不等於 dead；每次狀態更新記錄 checked_at |
| data/media.json | 圖片／影片檔案、角色、來源及權利 | 不可用背景圖冒充事件證據 |
| data/i18n/en.json | 每個中文顯示字串對應英文 | 新增／修改中文 UI 或內容時同步更新 |
| data/event.schema.json | 事件結構約束 | schema 變更要同步 validator |

## 3. 生成產物

- build_site.py 產生中文 HTML、manifest、service worker、robots、sitemap。
- build_en.py 讀取中文生成頁及翻譯字典，輸出相同路徑結構至 v2/en/。
- HTML 頁面係可部署產物，但唔係內容主檔。唔好直接手改生成 HTML。
- 如果改 generator，CI workflow 會重新 build；部署 workflow 亦會重新 build 後上傳 Pages artifact。

## 4. 前端模組

- assets/js/app.js：共用導覽、主題、選單等。
- assets/js/cases.js：事件列表互動。
- assets/js/search.js：搜尋。
- assets/js/timeline.js：時間線互動。
- assets/js/map.js：地圖。
- assets/js/storage.js：本機收藏／閱讀狀態。
- assets/css/main.css：設計 token、元件及響應式版面。
- assets/brand/：品牌 SVG、favicon（PNG）、PWA icons（192/512 PNG + maskable）、Open Graph image。
- assets/images/posters/、assets/videos/：已核實及記錄來源的本地媒體。
- assets/images/context/：事件 context 圖（WebP）；assets/images/og/：每事件 og JPEG。
- 其他工具：`v2/tools/optimise_images.py`（WebP＋og 圖）、`v2/tools/check_links.py`（來源連結檢查，配合 `.github/workflows/link-check.yml`）。

## 5. 驗證及發佈

本機執行：

~~~~bash
python3 v2/tools/build_site.py
python3 v2/tools/build_en.py
python3 v2/tools/validate.py
~~~~

PR CI .github/workflows/validate-v2.yml 會重建中英文頁並執行 validator。main push 會由 .github/workflows/deploy.yml 再重建並部署。

合併前必須確認：
- build 完成。
- 英文 MISS = 0。
- validator 全綠。
- 生成頁有正確 canonical、meta、內部連結及資產。
- 影片 MIME 與實際檔案副檔名相符。
- PR CI success。

## 6. 不應做的架構改動

- 未經批准唔好引入 React/Vue/大型 runtime 或後端資料庫。
- 唔好把 API key、token、廣告真實 ID 寫入 repo。
- 唔好直接修改生成 HTML 代替 generator。
- 唔好把翻譯漏字當成可接受 warning。
- 唔好把未測裝置聲稱已通過。
- 唔好以單一「官方」標籤混合官方影片、AARO 分析、聽證會播放片段及 PURSUE 影片。
