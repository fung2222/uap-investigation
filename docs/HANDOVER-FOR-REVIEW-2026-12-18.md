# UAP Intelligence 2.0 — 交接文件（2026-12-18）

> 寫畀第二位 AI 獨立審核用。**請只讀、只寫審核意見（issue／文件），唔准改 repo、唔准 push／tag／改版本號。**

## 0. 一頁摘要

- 項目：**UAP 機密資料庫**（UAP Intelligence 2.0）— 官方 UAP 公開資料庫＋探索平台，繁體中文優先、手機優先；日後用 Capacitor 封裝 Android、AdMob 變現、上 Google Play。
- Live：https://fung2222.github.io/uap-investigation/v2/ ；英文：https://fung2222.github.io/uap-investigation/v2/en/
- Repo：https://github.com/fung2222/uap-investigation （public；`main` 一 push 即上 GitHub Pages）
- 舊站已刪除，root `index.html` 只做轉址去 `./v2/`（違背最初 brief「保留舊站」，屬已決定方案，請審核時知悉）
- 技術：純靜態 HTML／CSS／傳統 `<script defer>`（冇 framework、冇 build step 喺部署）；生成器＝Python 3 標準庫。
- 最新 commit（寫呢份文件時）：`b163063 Merge PR #16: PURSUE Release 08 videos`

## 1. 檔案地圖

```
v2/
  index.html cases/ gallery/ timeline.html map.html phenomena.html research.html search.html
  methodology.html about.html privacy.html 404.html documents/ …（全部由生成器出）
  en/…                 英文鏡像（40 頁，由 build_en.py 出）
  data/                events.json / documents.json / sources.json / media.json /
                       event.schema.json / i18n/en.json
  assets/css/main.css  assets/js/*.js  assets/videos/*.mp4  assets/images/…  assets/brand/…
  tools/build_site.py  （中文頁＋manifest＋sw＋sitemap）
  tools/build_en.py    （英文鏡像，讀 en.json 字典；缺字會 list 並 exit 1）
  tools/validate.py    （schema／內鏈／禁字／雙語／CJK 漏字閘）
  manifest.webmanifest sw.js robots.txt sitemap.xml
.github/workflows/validate-v2.yml deploy.yml  （PR 時 validate-v2；push main 時 deploy）
docs/  CONTENT-AUDIT.md DATA-POLICY.md BRAND-GUIDE.md ANDROID-ROADMAP.md UAP-INTELLIGENCE-2.0-HANDOVER.md（原 brief）
```

## 2. 建站／驗證指令（一定要依序）

```bash
cd /opt/data/repos/uap-investigation
python3 v2/tools/build_site.py      # 中文頁＋manifest／sw／sitemap
python3 v2/tools/build_en.py        # 英文鏡像（v2/en/）；有 MISS 即 exit 1，補到 0 缺字
python3 v2/tools/validate.py        # 全綠才算過
```

流程：`git checkout -B <topic> origin/main` → 改 → 三句 → `git add v2 && git commit` → push → 開 PR（base main）→ 等 CI `validate-v2` success → merge。

**陷阱**：merge 完 PR 之後本機 `origin/main` 係舊嘅 → 開新 branch 前一定 `git fetch origin`。今次已中過一次（PR #16 開頭由舊 main 切出，少咗 15 段影片，要 reset 重做）。

## 3. 現時資料規模（2026-12-18）

| 項目 | 數 |
|---|---|
| 事件 | 25 |
| 文件 | 22 |
| 來源 | 53 |
| 影片（站內自存 mp4） | 18 |
| 背景／檔案相 | 18 |
| 圖庫圖片 | 3 |
| 英文頁 | 40（build_en 輸出） |

影片 18 段＝3 段海軍 FLIR1／GIMBAL／GOFAST（2020 國防部確認）＋8 段 AARO「未解 UAP 報告」影片（PR026/035/045/102/110/117/121/135）＋4 段聽證／NASA 會議片段（MiddleEast 2022、SouthAsia 1/2 2023、Western USA 2021）＋3 段 PURSUE Release 08（DOD_112157906/112158011/112158018）。

### 事件一覽

| ID | 標題 | status | date |
|---|---|---|---|
| UAP-001 | Tic Tac 事件 — USS Nimitz, 2004 | unresolved | 2004-11-14 |
| UAP-002 | Go Fast 影片 — USS Theodore Roosevelt, 2015 | unresolved | 2015-01 |
| UAP-003 | Gimbal 影片 — USS Theodore Roosevelt, 2015 | unresolved | 2015-01 |
| UAP-004 | Pentagon 三段影片解密 — 2020 | official_record | 2020-04-27 |
| UAP-005 | David Grusch 國會聽證證詞 — 2023 | witness_claim | 2023-07-26 |
| UAP-006 | Ryan Graves 國會證詞 — 2023 | witness_claim | 2023-07-26 |
| UAP-007 | NASA UAP 獨立研究小組報告 — 2023 | official_record | 2023-09-14 |
| UAP-008 | Roswell 1947 — 經典案例 | explained | 1947-07 |
| UAP-009 | Phoenix Lights — 1997 | unresolved | 1997-03-13 |
| UAP-010 | Rendlesham Forest 事件 — 1980 | unresolved | 1980-12-26 |
| UAP-011 | AATIP / AAWSAP — 國防部 UAP 計劃 | official_record | 2007 |
| UAP-012 | Malmstrom AFB 導彈設施事件 — 1967 | witness_claim | 1967-03-16 |
| UAP-013 | STS-48 太空梭錄影 — 1991 | unresolved | 1991-09-15 |
| UAP-014 | O'Hare 機場目擊 — 2006 | witness_claim | 2006-11-07 |
| UAP-015 | USS Kidd 附近目擊記載 — 2021 | source_pending | 2021 |
| UAP-016 | AARO 歷史記錄報告 — 2024 | official_record | 2024-03-08 |
| UAP-017 | Skinwalker Ranch 研究記載 — 1996 起 | research_hypothesis | 1996 |
| UAP-018 | Westall 校園目擊 — 1966 | witness_claim | 1966-04-06 |
| UAP-019 | Hudson Valley V 形目擊 — 1980 年代 | witness_claim | 1982 |
| UAP-020 | Pine Bush 地區目擊記載 — 1980–2000 年代 | source_pending | 1980 |
| UAP-021 | Battle of Los Angeles — 1942 | unresolved | 1942-02-25 |
| UAP-022 | Shag Harbour 海面事件 — 1967 | unresolved | 1967-10-04 |
| UAP-023 | 參議院軍事委員會 AARO 聽證會 — 2023 | official_record | 2023-04-19 |
| UAP-024 | AARO 未解個案影片系列 — 2020–2025 | official_record | 2020 |
| UAP-025 | PURSUE — 美國國防部 UAP 解密檔案（2026） | official_record | 2026-05-08 |

## 4. 資料紅線（審核重點）

- 六種 status 唔可以混：`official_record`／`explained`／`unresolved`／`witness_claim`／`research_hypothesis`／`source_pending`。
- 「官方確認影片／文件存在」≠「官方確認外星飛船／成因」。
- 唔准虛構官方事件、日期、文件編號、目擊者證詞、座標、官方結論；日期唔確定要 `date_precision`；地點冇可靠來源要 null，唔准編經緯度。
- `rights_status`：`public_domain`／`licensed`／`permission_required`／`link_only`／`unknown`。
- 每條 source 要 `title, publisher, url, source_type, published_at, checked_at`；403＝`blocked_automated` 唔等於死鏈。
- 禁用：`TS//SCI//NOFORN`、`已被證實`、「官方確認」（除非該事件真有官方結論）、NASA/DoD/AARO 徽章、AI 圖扮真實證據。品牌名「UAP 機密資料庫」係 Roy 拍板，已移出 BANNED。
- 每個事件最少一張有 role 標籤嘅圖（EVENT ORIGINAL FOOTAGE／OFFICIAL ARCHIVE PHOTO／LOCATION / CONTEXT PHOTO／DOCUMENT / REPORT IMAGE／WITNESS IMAGE · UNVERIFIED／NO VERIFIED EVENT IMAGE）。
- 全站聲明：非美國政府／DoD／AARO／NASA 附屬或認可。
- 全站 UI 冇 emoji；預設黑暗模式；右上角只兩個掣（搜尋＋選單）；中英切換同深淺色都喺選單內。

## 5. 2026-12-18 做咗嘅改動（PR 摘要）

- PR #6：修 build_site `context_cards` NameError。
- PR #7：#7 媒體第二輪（6 張來源相、角色標籤、NO VERIFIED EVENT IMAGE）。
- PR #8：日光模式對比覆寫＋SW network-first。
- PR #9：品牌改名「UAP 機密資料庫」。
- PR #10–#11：全站雙語（928 字串 → en.json；build_en.py；header EN／中文）。
- PR #12：加 UAP-021 Battle of Los Angeles 1942、UAP-022 Shag Harbour 1967、UAP-023 參院軍事委員會聽證會 2023。
- PR #13：cache-bust `?v=`（SW 舊快取）。
- PR #14：8 段 AARO 影片＋UAP-024；**刪除舊站**，root redirect。
- PR #15：4 段聽證／NASA 影片；UAP-025 PURSUE；17→（15→後嚟 18）影片。
- PR #16：PURSUE Release 08 三段影片（由官方 CloudFront ZIP 下載）。

## 6. 已知問題／未做事項

1. **war.gov 擋自動抓取（403，NAS 同 Windows Chrome 都試過）**；PURSUE 頁面資料靠 Wayback 快照／web 摘要；官方 ZIP 用 CloudFront 連結可直接下載（NAS 試過 200）。PURSUE 第 9 批（2026-12-11）有 81 條（67 條 DOW-UAP），包括 1952 Washington D.C. 空軍情報報告（DOW-UAP-D215/218/226/233/245/250/251/258/261）、D276 Smoke Object AARO MFR 2026、Samford 記者會 PR171/PR172 — **未加入站**。
2. PURSUE Release 09 影片 ZIP 645MB — 未下載（可抽段上站）。
3. 未做：Capacitor Android 封裝、AdMob（只可用 test ID 至正式上架）、Play Store listing、Data safety、截圖、AAB。
4. 可信但未經政府確認嘅事件（智利 CEFAA 2017、Aguadilla 2013 等）— Roy 已批可用，但要明確標 `witness_claim`／`WITNESS IMAGE · UNVERIFIED`，**未加入**。
5. 舊站已刪（PR #14）— 與原 brief「保留舊站」有出入，已同 Roy 講過。
6. EN 譯文係用 deepseek-flash 子代理批量翻 928 條，**未經第二個 AI 逐句對照審核** → 請優先抽 10–20 條核對。

## 7. 請第二位 AI 覆核嘅清單（獨立、唯讀）

1. `python3 v2/tools/build_site.py && python3 v2/tools/build_en.py && python3 v2/tools/validate.py` 是否全綠？如唔綠，貼錯誤。
2. 抽 5 個事件頁（UAP-001、UAP-011、UAP-023、UAP-024、UAP-025）核對：status 標籤、日期、地點、來源 URL、圖 role 標籤、有冇任何「官方確認外星人」式越界字眼。
3. 核對 `v2/data/sources.json` 抽 10 條 URL 實際 HTTP 狀態（403 要標 blocked_automated，唔可以當死鏈）。
4. 核對 18 段影片 metadata（rights_status、source_url、alt、description）是否同真實內容相符；有冇誇大。
5. 核對 `v2/data/i18n/en.json` 抽 20 條 zh→EN 準確度（特別事件 summary、status 字眼）。
6. 手機 390 寬：有冇橫向溢出、文字截斷、對比不足、選單遮擋（`elementFromPoint` 測試）。
7. 睇有冇內容同來源對唔上（hallucination 風險）— 特別 UAP-025 PURSUE 資料。
8. 列出所有「已聲稱但無來源支持」嘅句子。

**審核方式**：用 GitHub Issue 或新文件寫報告；**唔准改 repo 檔案、唔准 push／tag／改 VERSION**。

## 8. 聯絡同權限

- Repo owner：fung2222（Roy，唔識技術，用廣東話）。
- 本機路徑：`/opt/data/repos/uap-investigation`。
- 記住：`main` 係 production；每個改動一定 branch → PR → CI → merge。
