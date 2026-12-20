# UAP 機密資料庫（UAP Intelligence）

獨立 UAP 公開資料庫：整理政府公開文件、官方媒體、國會紀錄及研究分析。繁體中文優先、手機優先嘅純靜態網站。

- 中文網站：https://fung2222.github.io/uap-investigation/v2/
- English：https://fung2222.github.io/uap-investigation/v2/en/
- Repository：https://github.com/fung2222/uap-investigation

## 專案文件（由新到舊）

1. [現行交接文件](docs/PROJECT-HANDOVER.md) — 唯一現行狀態、待辦及工作流程。
2. [架構維護指南](docs/ARCHITECTURE.md) — JSON、生成器、前端、CI、部署。
3. [資料政策](docs/DATA-POLICY.md) — 來源、狀態、授權及內容紅線。
4. [品牌指南](docs/BRAND-GUIDE.md) — 品牌、色彩及視覺規則。
5. [買斷 PDF 計劃](docs/PAID-PDF-PLAN.md) — 將來一次性買斷報告大綱（未實行）。
6. Android App 為 TWA（`com.fung2222.uapintel`），狀態及步驟見現行交接文件 §5。

## 架構

~~~~text
v2/data/*.json
  -> v2/tools/build_site.py
  -> v2/tools/build_en.py
  -> v2/tools/validate.py
  -> GitHub Pages
~~~~

資料主檔係 v2/data/；v2/**/*.html 係生成產物，唔好直接手改。

## 本機重建

~~~~bash
python3 v2/tools/build_site.py
python3 v2/tools/build_en.py
python3 v2/tools/validate.py
~~~~

PR 必須通過 validate-v2 CI。英文 MISS 必須為 0。main push 會由部署 workflow 自動重建網站。
