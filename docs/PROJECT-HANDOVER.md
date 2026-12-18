# UAP 機密資料庫 — 現行交接文件

> **本文件係唯一現行交接入口。** 更新日期：2026-12-19  
> Repo：https://github.com/fung2222/uap-investigation  
> 中文網站：https://fung2222.github.io/uap-investigation/v2/  
> English：https://fung2222.github.io/uap-investigation/v2/en/  
> 本文件係唯一現行交接入口；最後已核對 PR #39 合併後 main 狀態，後續以最新 main 為準。

## 1. 一頁摘要

UAP 機密資料庫係獨立、以公開來源為基礎嘅 UAP 檔案及研究網站。唔係美國政府、DoW、AARO 或 NASA 官方網站，亦唔代表相關機構立場。

目前架構係純靜態網站：JSON 資料 → Python 生成器 → 中英文 HTML → GitHub Pages。唔使用前端框架、資料庫伺服器或第三方 runtime。網站保留 PWA 基礎，未完成原生 Android / Play Store 上架。

### 目前資料規模（以 main JSON 統計）

| 類別 | 數量 |
|---|---:|
| 事件 | 33 |
| 文件紀錄 | 103 |
| 來源 | 149 |
| 站內影片 | 18 |
| 獨立圖片 | 4 |
| 背景／檔案圖片 | 21 |
| 英文翻譯字典 key | 1,574 |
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
- PR #34 已由使用者授權 squash merge；合併後 main：`3e5982e2ce736657f225390cb2b7f3cc175528ca`。
- PR #34 驗證 CI：`https://github.com/fung2222/uap-investigation/actions/runs/50304385560`（success；46 中文頁 + 47 英文頁，MISS = 0，validator OK）。
- PR #34 合併後 Pages deploy run：`https://github.com/fung2222/uap-investigation/actions/runs/50305888475` 失敗；根因係同一 workflow run 重跑後出現兩個同名 `github-pages` artifacts。
- PR #35 已合併，加入以 `github.run_id` + `github.run_attempt` 組成唯一 Pages artifact 名稱，並令 validate workflow 覆蓋 deploy workflow／handover 變更。
- PR #35 驗證 CI：`https://github.com/fung2222/uap-investigation/actions/runs/50310349557`（success）。
- PR #36 已合併，更新本交接文件；其驗證 CI：`https://github.com/fung2222/uap-investigation/actions/runs/50310676499`（success）。
- PR #37 已合併，修正 UAP-015／UAP-020 來源及事件日期；其驗證 CI：`https://github.com/fung2222/uap-investigation/actions/runs/50312034103`（success；46 中文頁、47 英文頁、MISS = 0、validator OK）。
- PR #37 後 Pages deploy：`https://github.com/fung2222/uap-investigation/actions/runs/50312176118`（success；build、artifact upload、Deploy to GitHub Pages 全部成功；artifact 名稱唯一）。
- PR #39（首頁視覺展覽改版）已合併：`https://github.com/fung2222/uap-investigation/pull/39`；main commit：`040bbb97cab4281f7f8cfdb09e67e115512ebbf4`（2026-12-18）。
- PR #39 改動：首頁主視覺由 FLIR1 紅外線畫面改為 Phoenix Lights 1997 存檔目擊影像，清楚標示 WITNESS IMAGE · UNVERIFIED；新增九張跨事件圖片卡（Phoenix Lights、2023 國會聽證、Roswell 檔案、NASA UAP 研究會議、Rendlesham、O'Hare、Battle of Los Angeles、Shag Harbour、Aguadilla），並以標籤區分目擊影像、官方檔案／文件及地點背景照。圖片均沿用 `v2/data/media.json` 已有來源、credit、license metadata，未新增未核實影像或 AI 假證據。
- PR #39 保留官方影片區及既有資料庫功能；圖片探索區移到紅外線影片區之前；加入手機響應式圖片卡及英文翻譯。未使用 Calvine 照片，因非商業授權及商業用途許可仍須先確認。
- PR #39 驗證 CI：`https://github.com/fung2222/uap-investigation/actions/runs/50334324297`（success；46 中文頁、47 英文頁、MISS = 0、validator OK）。
- PR #39 合併後 Pages deploy run：`https://github.com/fung2222/uap-investigation/actions/runs/50334900317`；截至本交接更新時仍在執行，須稍後確認 build、artifact upload 及 deploy 全部成功，再確認公開網站已更新。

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

### P0 — PR #34 已合併；本分支處理部署重試故障
- 影片庫改為按 Navy、AARO、正式聽證／會議及 PURSUE 分類；唔再將 18 段全部標成 Navy footage。
- 影片播放器按 .mp4 / .webm 輸出正確 MIME type，validator 會核對生成 HTML。
- 英文版 Open Graph URL、locale、site name 已由 build_en.py 修正。
- Aguadilla（UAP-029）已由 witness_claim 改為 unresolved，明確記錄 AARO 官方評估及 SCU 不同分析。
- PURSUE 總覽補充逐份檔案判讀原則，避免把整批資料一概當成未解事件。
- 新增 ARCHITECTURE.md 及 PROJECT-HANDOVER.md；README 更新；舊交接／審核文件加上歷史文件標記。
- PR #34 已合併；CI build_en MISS = 0、validator 全部通過。
- Pages deploy retry 發現根因：重跑同一 workflow run 時，第一次上載嘅 `github-pages` artifact 仍存在，第二次又建立同名 artifact；`deploy-pages@v4` 因同一 run 有兩個同名 artifacts 而失敗。
- `.github/workflows/deploy.yml` 已合併修正；新 Pages workflow run 已成功完成部署。

### P1 — 資料品質（部分已完成，部分保留）
- PURSUE Release 09 已登錄 9 份 1952 官方報告（D215、D218、D226、D233、D245、D250、D251、D258、D261）、2 段 Samford 記者會錄音（PR171／PR172），以及 2026 年 AARO MFR（D276）。錄音以 audio_record 登錄，沒有誤標成影片。
- UAP-011 已有 AARO Historical Record Report、NARA 藏本及 PURSUE AAWSAP 文件等官方／檔案來源；不再是只靠 Wikipedia。
- UAP-023 已使用對應參議院聽證會官方照片；UAP-004 個案頁只顯示 FLIR1、GIMBAL、GOFAST 三段影片。
- `media.json` 18 段影片的片長、alt 文字已抽查 PR026、PR102、PR110、PR117；所列片長一致。PR026 是 43 秒影片，內容本身展示一幅靜態影像，頁面描述已清楚說明，唔應誤當成影片檔案損壞。
- UAP-015 已更正為 2019 年 USS Kidd／多艘美軍艦艇南加州 UAV 報告，加入 FOIA 甲板日誌調查報道及美國海軍 2021 年官方逐字稿；官方發言明確表示當時未識別航空器身份及來源。
- UAP-020 已由 `source_pending` 改為 `witness_claim`，加入 Pine Bush Anomaly Archive、1988 年 AP 報道、公共圖書館地方史指南及 Times Union 報道；條目清楚區分地方目擊／民間傳聞與已證實事實。
- 全部 149 個來源尚未完成逐項即時 HTTP 狀態重測。現有 `blocked_automated` 只代表自動請求受阻，不等於死鏈；後續可按高優先來源逐批核查。
- Release 09 大型 ZIP 暫不抽取上站；須先評估官方檔案完整性、授權、檔案大小及手機播放成本，唔以單純增加媒體數量為目標。
- 英文翻譯字典現有 1,574 keys（PR #37 CI 已確認 MISS = 0）；仍建議按重要個案抽樣校對語意。

### P2 — 裝置及上架
- Android Chrome 真機測試：使用者已自行完成，回報測試無問題；本輪不重複安排。這項係使用者回報，並非本維護流程重新執行嘅測試。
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

PR #34、PR #35、PR #36、PR #37、PR #39 均已合併。PR #39 首頁視覺改版 CI build_en MISS = 0、validator 全部通過；main commit 為 `040bbb97cab4281f7f8cfdb09e67e115512ebbf4`。PR #39 後 Pages deploy run `50334900317` 於本文件更新時仍在執行，完成後需核對部署結果及公開頁面。使用者已回報 Android 真機測試正常；iOS Safari 尚未測試。
