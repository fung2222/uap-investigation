# UAP 機密資料庫 — 現行交接文件

> **本文件係唯一現行交接入口。** 更新日期：2026-12-18  
> Repo：https://github.com/fung2222/uap-investigation  
> 中文網站：https://fung2222.github.io/uap-investigation/v2/  
> English：https://fung2222.github.io/uap-investigation/v2/en/  
> 本次維護分支 maintenance/repo-cleanup-handover-2026-12-18 由 main commit 74079112cdea2e822e315e02adfc089a94cba73d 建立；合併後請以最新 main 為準。

## 1. 一頁摘要

UAP 機密資料庫係獨立、以公開來源為基礎嘅 UAP 檔案及研究網站。唔係美國政府、DoW、AARO 或 NASA 官方網站，亦唔代表相關機構立場。

目前架構係純靜態網站：JSON 資料 → Python 生成器 → 中英文 HTML → GitHub Pages。唔使用前端框架、資料庫伺服器或第三方 runtime。網站保留 PWA 基礎，未完成原生 Android / Play Store 上架。

### 目前資料規模（以 main JSON 統計）

| 類別 | 數量 |
|---|---:|
| 事件 | 33 |
| 文件紀錄 | 103 |
| 來源 | 143 |
| 站內影片 | 18 |
| 獨立圖片 | 4 |
| 背景／檔案圖片 | 21 |
| 英文翻譯字典 key | 1,499 |
| 已提交 HTML 頁面 | 94（中文 47、英文 47，包含 404 頁） |

數字係本次讀取 main JSON / Git tree 得出；唔代表所有來源已重新做即時 HTTP 檢查。

## 2. 先讀文件（避免舊規格互相打架）

1. **本文件**：現行狀態、架構、測試及待辦。
2. docs/ARCHITECTURE.md：資料流、生成器、部署及檔案責任。
3. docs/DATA-POLICY.md：可信度、來源、授權及內容紅線。
4. docs/BRAND-GUIDE.md：品牌及視覺規則。
5. docs/ANDROID-ROADMAP.md：原生 Android 後續路線。

舊報告只作歷史記錄，唔可以用舊數字或舊待辦當現況：
- docs/COMPLETION-REPORT-2026-12-18.md：記錄早一輪 PR #19–#28，當時數字已過時。
- docs/CONTENT-AUDIT.md：舊網站內容審核，係歷史背景。
- v2/docs/MEDIA-COVERAGE-AUDIT.md、v2/docs/VISUAL-REDESIGN-HANDOVER.md：早期審核／設計交接，部分數量與現行架構不符。
- docs/HANDOVER-FOR-REVIEW-2026-12-18.md：舊交接入口，現已改為指向本文件。

## 3. 重要 PR / 最近變更

- PR #19–#28：完成第一輪 V2.1 修正，包括 hreflang、動態數字、UAP-004 影片過濾、Release 09 首批內容、圖片角色驗證、英文翻譯、影片 metadata、390px headless Chromium 檢查及來源狀態整理。
- PR #32：加入 PURSUE Release 09 的 Navy、FAA、NARA 等資料。
- PR #33：按使用者要求移除首頁及事件頁社交分享按鈕。
- 最近已知 main：74079112cdea2e822e315e02adfc089a94cba73d。
- 最新已知 GitHub Pages deploy：https://github.com/fung2222/uap-investigation/actions/runs/50274460926（success）。
- PR #33 validate：https://github.com/fung2222/uap-investigation/actions/runs/50274321370（success）。

## 4. 架構與改動規則

- v2/data/events.json：事件資料唯一來源。
- v2/data/documents.json：文件索引唯一來源。
- v2/data/sources.json：來源 URL、發布者、檢查日期及連結狀態。
- v2/data/media.json：影片、圖片、背景圖、角色及授權資料。
- v2/data/i18n/en.json：中文原文到英文嘅翻譯對照。
- v2/tools/build_site.py：生成中文頁、manifest、service worker、robots、sitemap。
- v2/tools/build_en.py：由中文生成英文鏡像；任何 MISS 都要補字典，唔可以忽略。
- v2/tools/validate.py：資料、媒體、圖片角色、內部連結、禁用字、HTML 及雙語驗證。
- v2/**/*.html：生成產物。**唔好直接手改生成頁**；應修改 JSON / generator，再重建。
- .github/workflows/validate-v2.yml：PR 驗證時自動重建中英文頁並跑 validator。
- .github/workflows/deploy.yml：main 更新時重建網站，再部署 GitHub Pages。

本機重建順序：

~~~~bash
python3 v2/tools/build_site.py
python3 v2/tools/build_en.py
python3 v2/tools/validate.py
~~~~

驗收標準：三句全綠；build_en.py MISS = 0；PR CI success。任何未實際執行嘅測試都要標示「未測」，唔可以聲稱通過。

## 5. 資料及編輯紅線

六種狀態不可混用：
- official_record：有官方來源確認記錄／文件存在。
- explained：有來源支持嘅合理解釋，列明提出者及證據。
- unresolved：現有公開資料未能確定成因；唔代表外星來源。
- witness_claim：目擊者／個人提出、未獨立證實嘅主張。
- research_hypothesis：研究假說，清楚列限制。
- source_pending：來源未核實，唔可當作已證實資料。

其他規則：
- 官方確認影片／文件存在，不等於官方確認物體身份或外星來源。
- 不可虛構事件、日期、文件編號、座標、證詞、官方結論或授權。
- 403 只可按證據標示 blocked_automated，唔等於死鏈；工具內部錯誤唔可以寫成 HTTP 403。
- 每張圖片必須有正確角色；背景照唔可以扮事件證據。無可核實事件影像就顯示 NO VERIFIED EVENT IMAGE。
- 不使用政府徽章、假機密印章、TS//SCI//NOFORN 或 AI 圖冒充真實證據。
- UI 無 emoji；預設深色；右上角只保留搜尋及選單；品牌名稱「UAP 機密資料庫」不可自行改。

## 6. 目前待辦（按優先次序）

### P0 — 本維護分支已處理（CI 已通過，PR 待 review）
- 影片庫改為按 Navy、AARO、正式聽證／會議及 PURSUE 分類；唔再將 18 段全部標成 Navy footage。
- 影片播放器按 .mp4 / .webm 輸出正確 MIME type，validator 會核對生成 HTML。
- 英文版 Open Graph URL、locale、site name 已由 build_en.py 修正。
- Aguadilla（UAP-029）已由 witness_claim 改為 unresolved，明確記錄 AARO 官方評估及 SCU 不同分析。
- PURSUE 總覽補充逐份檔案判讀原則，避免把整批資料一概當成未解事件。
- 新增 ARCHITECTURE.md 及 PROJECT-HANDOVER.md；README 更新；舊交接／審核文件加上歷史文件標記。
- **未完成條件：** 必須等 PR CI 的 build_en MISS = 0 及 validate-v2 success；未有 CI 結果前不可標示已通過。

### P1 — 資料品質
- 逐份核對 PURSUE Release 09 其餘文件清單，避免只以總數推斷已完整收錄。
- Release 09 影片 ZIP（舊報告記錄約 645 MB）是否仍值得抽取上站，先核實內容、授權、大小及手機播放成本。
- UAP-015、UAP-020 目前係 source_pending，未有可靠來源前維持，不可補寫推測。
- 逐項重新抽查 sources.json HTTP 狀態；403／429／工具錯誤要分開。
- 英文翻譯需抽樣核對語意；每次改中文文字都要補對應英文 key，CI MISS 必須為 0。

### P2 — 裝置及上架
- 真 Android Chrome 390px / 412px 實機測試（溢出、選單、搜尋、篩選、收藏、影片播放）。
- iOS Safari 測試（有設備先做）。
- Capacitor Android 封裝、AAB、Play Console、Data safety、私隱政策更新。
- AdMob 只可先用測試 ID；未完成私隱披露及 Play 審核前不可上真廣告。

## 7. Git 工作流程及安全

1. git fetch origin。
2. 從最新 origin/main 建立獨立 topic branch。
3. 每個主題獨立 PR；唔直接改 main。
4. 先跑三句本機測試，再開 PR；等 validate-v2 success。
5. review 後先 merge；唔 force push、唔改 tag／版本號／Play 設定，除非使用者另行批准。
6. PR 說明列出改動、測試、未測項目及資料來源。

## 8. 本次維護交付狀態

本次維護工作已提交 PR #34（https://github.com/fung2222/uap-investigation/pull/34），獨立分支為 maintenance/repo-cleanup-handover-2026-12-18。GitHub Actions 重建及 validator 已通過；PR 仍待使用者 review／合併，main 尚未修改。真機 Android / iOS QA 未做，唔可以用 headless 測試代替。
