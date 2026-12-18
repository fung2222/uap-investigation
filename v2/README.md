# UAP 機密資料庫 V2

V2 係 GitHub Pages 正式網站，使用純 HTML / CSS / Vanilla JavaScript；JSON 為資料來源，Python 標準庫只負責開發時生成頁面。

正式入口：
- 中文：https://fung2222.github.io/uap-investigation/v2/
- English：https://fung2222.github.io/uap-investigation/v2/en/

## 主要目錄

~~~~text
v2/
  data/
    events.json          事件主資料
    documents.json       官方文件索引
    sources.json         原始來源與檢查狀態
    media.json           圖片／影片 metadata
    i18n/en.json         英文翻譯字典
    event.schema.json    事件結構
  tools/
    build_site.py        生成繁體中文 HTML、PWA metadata
    build_en.py          生成英文鏡像
    validate.py          資料、媒體、HTML、連結及雙語驗證
  assets/
    css/main.css         全站設計系統
    js/                  Vanilla JS 功能模組
    brand/               Logo、icon、favicon、OG image
    images/posters/      影片 poster / 已核實圖片
    videos/              本地影片
  en/                    生成後英文 HTML（唔好手改）
~~~~

## 重建順序

~~~~bash
python3 v2/tools/build_site.py
python3 v2/tools/build_en.py
python3 v2/tools/validate.py
~~~~

三句必須全部成功，英文翻譯 MISS 必須為 0。CI 會喺 PR 自動重建及驗證；main 部署 workflow 亦會重建後發佈。

## 內容規則

- 六種狀態：official_record、explained、unresolved、witness_claim、research_hypothesis、source_pending。
- 官方紀錄存在唔代表物體身份或成因已確認。
- 地點、日期、授權及官方結論必須有來源支持。
- 403／429／自動檢查錯誤不可直接當成死鏈。
- 每張圖要有正確角色；不可將背景照當事件證據。
- 唔用 AI 圖扮真實證據、政府徽章或假機密標記。

## 正確文件入口

請由 repo root 讀 docs/PROJECT-HANDOVER.md 同 docs/ARCHITECTURE.md。舊版審核及視覺交接文件只作歷史參考。
