# UAP Intelligence 2.0（`v2/`）

獨立 UAP 公開資料庫 — 純靜態 HTML / CSS / JS，無 build step 需要部署。
舊站（repo root）保持不變；新站住喺 `v2/`，GitHub Pages 路徑：<https://fung2222.github.io/uap-investigation/v2/>。

## 目錄

```
v2/
  index.html              首頁
  cases/index.html        事件資料庫（搜尋 / 篩選 / 排序 / 收藏）
  cases/<slug>.html       20 個事件詳情（由生成器產生）
  documents/index.html    官方文件索引
  gallery/images.html     圖片庫（含舊站圖片處置表）
  gallery/videos.html     影片庫（3 段官方影片）
  timeline.html           時間線
  map.html                事件地圖（SVG，區域近似座標）
  phenomena.html          現象分類＋民間主張與文化史
  research.html           研究方法與閱讀指南
  methodology.html        方法論與可信度標籤
  about.html / privacy.html / search.html / 404.html
  data/
    events.json           20 個事件（schema: event.schema.json）
    documents.json        12 份文件
    sources.json          28 條來源（檢查日期／連結狀態）
    media.json            影片、圖片、舊站圖片處置
  assets/css/main.css     設計 tokens + 元件
  assets/js/*.js          app / storage / cases / timeline / map / search
  assets/brand/           mark、icon、favicon、og-image
  assets/images/posters/  官方影片截圖（WebP）
  manifest.webmanifest, sw.js, robots.txt, sitemap.xml
  tools/build_site.py     由 JSON 生成 HTML（已 commit 產物，部署唔需要跑）
  tools/validate.py       資料 + 連結 + 禁用字眼驗證
  tools/world_path.txt    世界地圖 SVG path（Natural Earth，公共領域）
```

## 重建

```bash
python3 v2/tools/build_site.py    # 重新生成 33 頁 + manifest/sw/robots/sitemap
python3 v2/tools/validate.py      # 必須 OK 才 commit
```

改資料只需改 `v2/data/*.json`，再跑上面兩個指令。

## 設計 / 內容規則速覽

- 六種狀態標籤：官方紀錄／已解釋／未解／目擊者聲稱／研究假說／來源待核實 — 唔可以混。
- 地點只有可靠來源才填；地圖標記全部係區域近似值（`area`），冇座標就留空。
- 授權未知一律 `unknown`；舊站插畫／來源不明圖片全部不採用。
- 全站獨立聲明；唔用官方機構徽章；唔用假機密印章（TS//SCI//NOFORN）。
- 詳細見 `docs/DATA-POLICY.md`、`docs/BRAND-GUIDE.md`、`docs/UAP-INTELLIGENCE-2.0-HANDOVER.md`。

## 測試

- `validate.py`：欄位、enum、來源 id、內部連結、禁用字眼、每頁 title/description/canonical/H1。
- 真 Chromium（Playwright）實測：17 頁 × 360/390/412 無橫向溢出、無 console error、無 404；
  篩選、搜尋、時間線、地圖、收藏、選單全過（測試腳本喺本機 scratch，不隨 repo 提交）。
