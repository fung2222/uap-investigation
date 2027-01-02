# UAP 機密資料庫 — 現行交接文件

> **唯一現行交接入口。** 更新日期：2026-12-30
> Repo：https://github.com/fung2222/uap-investigation （`main`（接手時先 `git fetch origin`，以遠端 HEAD 為準））
> 中文網站：https://fung2222.github.io/uap-investigation/v2/
> English：https://fung2222.github.io/uap-investigation/v2/en/
> Play：`com.fung2222.uapintel`（封閉測試中）

## 1. 一頁摘要

獨立、以公開來源為基礎的 UAP 檔案及研究網站；不是美國政府、DoW、AARO 或 NASA 官方網站。

架構：純靜態網站 —— JSON → Python 生成器 → 中英文 HTML → GitHub Pages（PWA，可離線）。
Android App：**TWA（Trusted Web Activity）**，同一個 PWA 用 bubblewrap 打包，由 Windows 機的 Hermes agent
（A2A peer `windows-roy`，`http://192.168.68.69:9900`）建置及操作 Play Console。

### 規模（main JSON 統計）

| 類別 | 數量 |
|---|---:|
| 事件 | **50** |
| 文件紀錄 | 103 |
| 來源 | **204** |
| 影片 | 18 |
| 官方 still（images） | 4（其中 2 張 context still 另計） |
| 背景／場合圖片（context_images，全部 WebP） | 38（35 張公開，3 張權利待覆核） |
| 公開圖庫圖片合計 | **39** |
| 舊素材（legacy_images，not_used） | 8（不計入公開圖庫） |
| 英文翻譯字典 key | 3,180 |
| HTML（中＋英，含 404） | 146 |

## 2. 先讀文件

1. **本文件** — 現況、待辦、工作流程。
2. `docs/WEBSITE-ARCHITECTURE-BLUEPRINT.md` — 最新全站內容盤點、資訊架構、視覺方向及分階段改版規格。
3. `docs/ARCHITECTURE.md` — 資料流、生成器、部署。
4. `docs/DATA-POLICY.md` — 來源、狀態、授權、內容紅線。
5. `docs/BRAND-GUIDE.md` — 品牌及視覺。
6. `docs/PAID-PDF-PLAN.md` — 將來一次性買斷 PDF 大綱（**計劃中、未實行**）。

舊文件已刪除（內容已整合，git history 可查）：`ANDROID-ROADMAP.md`（Capacitor 路線已被 TWA 取代）、
`UAP-INTELLIGENCE-2.0-HANDOVER.md`、`COMPLETION-REPORT-2026-12-18.md`、`CONTENT-AUDIT.md`、
`HANDOVER-FOR-REVIEW-2026-12-18.md`、`v2/docs/*`（APP-ICON-HANDOVER、MEDIA-COVERAGE-AUDIT、VISUAL-REDESIGN-HANDOVER）。

## 3. 架構與檔案責任

- `v2/data/*.json` — 唯一資料來源（events **50**／documents **103**／sources **204**／media：videos **18**、images **4**、context_images **38**／i18n/en.json）。2026-12-31 已重跑 `build_site.py`＋`build_en.py`＋`validate.py`（events=50 sources=204 documents=103 videos=18 images=4 html=146 internal_refs=8256；OK）。
- `v2/tools/build_site.py` — 生成中文頁、manifest、service worker、robots、sitemap（含 `image:image`）。
- `v2/tools/build_en.py` — 英文鏡像；**MISS 必須為 0**。
- `v2/tools/validate.py` — 資料、媒體角色、內鏈、禁用字、雙語驗證。
- `v2/tools/optimise_images.py` — context 圖轉 WebP（max 1600, q80）＋ `assets/images/og/<id>.jpg`；`--remove-originals`。
- `v2/tools/check_links.py` — 檢查全部來源 URL；404/410 才是 dead，403／不可達分開計。
- `v2/**/*.html` — **生成產物，不要手改**；改 JSON 或 generator 再重建。
- `.github/workflows/validate-v2.yml` — PR 驗證（paths: `v2/**`）。
- `.github/workflows/deploy.yml` — main 更新 → 重建 → GitHub Pages。
- `.github/workflows/link-check.yml` — 每週一 02:00 UTC（可手動）；有 404/410 才開 issue。
- 資產版本：`ASSET_VER`（build_site.py），SW `VERSION`（`uap-v2-…`）。改 CSS/JS/icon 要同步 bump。

本機重建：

```bash
python3 v2/tools/build_site.py
python3 v2/tools/build_en.py
python3 v2/tools/validate.py
```

## 4. 近期完成（PR #41–#56，2026-12-19／20）

- #41 圖片庫顯示全部 31 張 context 圖（本地檔，2 欄）；#42 手機單欄相簿式；#47 卡片尺寸對齊。
- #44 全站中文書面語化＋文件頁風琴（`details.doc-acc`、`#doc-acc-toggle`）＋雷達光點＋事件頁 hero 大圖。
- #46 定位句、私隱政策廣告段、廣告位（預設隱藏，`<html data-ads="on">` 才顯示）、next reads、og:image。
- #48 blocked 來源改 Wayback 先行（`archive_url`）。
- #49 6 張歷史 UFO 相（UAP-039..042）；首頁 UFO 牆 12 張；42/42 事件有封面。
- #50 context 圖轉 WebP（26.5MB→5.8MB）、og JPEG、sitemap images、每週 link-check workflow。
- #51 manifest 加入 192/512 PNG icon；#52 新雷達 icon（Roy 提供）＋書面語清尾。
- #53 網站 Android 安裝橫幅：`related_applications` + `getInstalledRelatedApps()`；未安裝才顯示。
- #54/#55 icon 內容縮細 15% → 再 20%（source 0.68、四邊留白約 23%）。
- #56 `docs/PAID-PDF-PLAN.md`（PDF 報告大綱）。

## 5. Android App（TWA）與 Play 狀態

| 項目 | 內容 |
|---|---|
| package | `com.fung2222.uapintel`（Play app id 4972443833166257592） |
| 最近有紀錄的版本 | **1.0.3 (4)** — 2026-12-27 記錄為已送交 Alpha 封閉測試；2026-12-30 未能直接讀取 Play Console，當前審核／可供測試狀態待 Roy 核實 |
| 封閉測試 | Alpha track，已選「Internal testers」＋「親友測試」清單；地區 178 |
| 測試員 | **最後紀錄：1 / 12（2026-12-19，已過時）**；目前人數及連續 14 日計時狀態必須在 Play Console 重新確認 |
| opt-in | https://play.google.com/apps/testing/com.fung2222.uapintel |
| 商店 | https://play.google.com/store/apps/details?id=com.fung2222.uapintel |
| Upload key 備份 | `/opt/data/backups/uap-uploadkey-20261219/uap-upload.jks`（README.txt 有 password） |
| Upload key SHA-256 | `D0:FA:4D:D5:75:4C:F8:E4:04:8E:87:1B:14:E3:15:1A:9A:61:5D:A6:53:F9:68:77:77:BB:7A:47:24:3A:FC:36` |
| 數位資產連結 | https://fung2222.github.io/.well-known/assetlinks.json（package `com.fung2222.uapintel`） |
| AAB 建置 | Windows 機 bubblewrap；icon 由 `v2/assets/brand/icon-512.png`；name／launcherName「UAP 機密資料庫」 |

Play Console 實況（2027-01-01 用 NAS Chrome 讀 app-dashboard）：**封閉測試至今只有 1 名測試員選擇加入**（要求 12 名 × 連續 14 日），申請正式版本按鈕仍為灰；上次記錄 2026-12-19 嘅「7/12 測試員」已過期。2026-12-27 有 1.0.3 (4) AAB 送交 Alpha；Alpha 之後未見新版本。
> 2027-01-01 已確認：TWA 載入 live 網站（改站即生效）；**AdMob 不可用於 TWA**。廣告方向未拍板；收費 PDF（PAID-PDF-PLAN.md）仍未實行；收費 PDF 如要做，須避開 24 項 CC BY-SA 媒體及 9 張未核實目擊圖。

### 上架剩餘步驟

1. 湊夠 **12 位測試員**（同一批可用對兩個 app：UAP `uapintel` 與快圖PDF `pdfzoom`；每位要各自按兩條 opt-in）。
2. 連續 14 日後（Play Console → 發佈概覽）申請 **正式版本存取權**。
3. 通過後建立 production release，送審 → 上架。

⚠️ 封閉測試期間：**不要改封測設定、不要按 Exit Pack、不要 bump 版本**（除非 Roy 明確要求）。
⚠️ 改 app 版本時：每個 versionCode 只能用一次（內部測試用過 1，封閉測試用過 2）。

## 5a. 2026-12-27：Play Billing「支持本站」＋版本 1.0.3 (4)

- 網站新頁 `v2/support.html`（中英）；Digital Goods API，SKU `uap_support`、購買選項 `uap-support-18`、HK$18 一次過、不自動續期、不解鎖內容。
- Play 單次產品已建立並啟用（`uap_support`／支持本站／174 國）。
- 新 AAB：versionCode **4**、versionName **1.0.3**、有 `com.android.vending.BILLING`、同 upload key 簽署；已送審（封閉測試 Alpha，track `4700891091568322352`）。
- 注意：截至 2026-12-27 的紀錄，versionCode 1–4 已用；如確實需要新 AAB，下一個候選為 5。先核實 Play Console 目前各 track 已使用的 versionCode，切勿盲目重建或上載。
- 建 AAB 方法（NAS，bubblewrap）：見 skill `uap-intelligence-webapp`「Play Billing「支持本站」HK$18（2026-12-27）」。

## 5b. 2026-12-28：修正「支持 HK$18.000000」價格顯示

- 問題（A2 真機 Play 付款測試發現）：「支持本站」按鈕文字顯示「支持 HK$18.000000」。
- 原因：`v2/assets/js/support.js` 的 `fmt()` 直接輸出 Play `price.value` 原字串（HKD 為 `18.000000`）。
- 修正：`fmt()` 改用 `Intl.NumberFormat(style:currency)` → 「HK$18.00」；`ASSET_VER` `20261227a`→`20261228a`；`sw.js` VERSION → `uap-v2-20261228-pricefmt`（⚠️ `v2/sw.js` 由 `build_site.py` 的 `build_sw()` 模板重新產生，要改模板唔係直接改 `sw.js`，否則下次 rebuild 會被覆蓋）。
- 驗（Playwright stub `getDigitalGoodsService`）：zh「支持 HK$18.00」／en「Support HK$18.00」；無 JS error。
- 只改網站（TWA 載入網站）；**冇改 AAB／versionCode**（仍 1.0.3 (4)）。

## 6. 網站重點功能（現況）

- 控制台首頁（`v2/index.html`）：「你想查看哪一項？」六格入口；雷達背景＋光點。
- 現行首頁 `index.html` 為控制台入口；`home.html` 是另一個故事式首頁頁面。JSON 現況為事件 48、來源 199、文件 103、影片 18、公開圖片 42（4 images + 38 context images）。注意：部分已提交生成 HTML 仍顯示舊的事件 42／來源 165，須按新藍圖 P0 重建，不能把舊 HTML 數字當成 JSON 真實數量。
- 事件頁 hero 本地圖；來源主連結（403 → Wayback `archive_url`）；`next-reads`。
- WebP 圖片（`v2/assets/images/context/*.webp`）；og 圖 `v2/assets/images/og/<id>.jpg`。
- 安裝橫幅（Android、非 standalone、未安裝、未按過 × 才顯示）；`manifest.related_applications`。
- 無 emoji；預設深色＋`data-theme="light"`；中文全部書面語（不要廣東話）。
- Icon：Roy 提供的雷達圖（來源在 `/opt/data/profiles/apps/cache/documents/native-inputs/…/img_5cfc7708eaeb.jpg`），
  內容縮至 0.68（四邊留白約 23%）；header 品牌標記用 `icon-192.png` ＋ `scale(1.12)`。

## 7. 資料及編輯紅線（詳見 DATA-POLICY.md）

- 六種狀態不可混用（official_record／explained／unresolved／witness_claim／research_hypothesis／source_pending）。
- 官方確認文件存在 ≠ 官方確認外星來源；不虛構事件、日期、文件編號、座標、證詞或授權。
- 圖片必須有角色（`IMAGE_ROLES`）；背景照不可當事件證據；不用 AI 圖或政府徽章。
- 403 只可標 `blocked_automated`，不等於死鏈。
- 售賣計劃：只賣本站整理／分析（公有領域政府作品為基礎）；CC BY-SA 圖需署名＋相同方式分享；**只經 Play Billing**，未實行。

## 8. 待辦（按優先次序）

**P0 — Google Play 上架（由 Roy 交由另一 AI 處理；本工作流不操作）**
- Play Console、12 位測試員及 14 日封閉測試、production access、AAB／版本與付款流程，均由 Roy 指派的另一 AI 負責。
- 本工作流只處理 UAP 網站的視覺、內容呈現、影像來源整理及一般除錯；避免修改 AAB、versionCode、Billing 或 Play Console 設定。

**P1 — 內容／維護**
- 每週 link-check 自動跑（手動 2026-12-19 驗過一次：0 死鏈、135 個 403、6 個 CI 不可達）。
- 新事件／文件依照 DATA-POLICY 加入；每次重建＋validate。

**P2 — 之後再想**
- 買斷 PDF（`docs/PAID-PDF-PLAN.md`）—— 等有穩定流量才做；需 Play Billing（TWA 支援 Digital Goods API）。
- **AdMob 不可用於 TWA**（Google 官方 not planned）；網站 AdSense 有政策灰色地帶。現時無廣告。

## 9. 工作流程

1. `git fetch origin` → 由 `origin/main` 開 topic branch → 改 → `build_site.py` → `build_en.py` → `validate.py`。
2. `git add -A v2 && git commit` → push → 開 PR（base main）→ 等 CI `validate-v2` success → merge（即部署）。
3. 部署後對 live（`curl` 檢查新文案／md5）；未對上要如實講。
4. 改 UI 要 390px 真實 Chromium 截圖（黑夜＋日光）自己看過。
5. Play／Windows 機操作：用 A2A `windows-roy`；它用 cua-driver（`computer_use`，UIA element token）操作已登入的 Chrome。
   A2A 呼叫 420 秒會 timeout，但它仍在做 —— 隔一兩分鐘再 ping 取狀態。


## 10. 2026-12-30：上架前第一輪編輯與首頁文案優化

由 ChatGPT 直接執行；工作分支：`improve/v2-prelaunch-editorial-ux-2026-12-30`。

### 已修改
- 首頁控制台主標題由「你想查看哪一項？」改為「探索公開 UAP 紀錄」，補充獨立資料庫定位、來源引用及證據狀態說明。
- Phoenix Lights Hero 改為較審慎的表述：指出部分光點有軍事照明彈解釋，同時避免將大型 V 形結構目擊描述寫成已確認事實。
- 首頁影像區由「高可信度 UFO 影像」改為「影像與歷史照片」，明確區分官方公開影像、目擊者影像及地點背景照片。
- 網站頁尾日期改為動態生成日期，並由「資料最後核實」改為「網站生成日期」，避免把網站建置日期誤當成全部來源的人工核實日期。
- 新增上述文案的英文翻譯，維持中英文鏡像。

### 尚未完成／驗收
- PR #74 已合併至 main（merge commit `01197a1357dbbc2a851dffa805b4e84042f0b9ab`）；CI 及 GitHub Pages Deploy workflow 均成功。
- 尚未進行 390px Android 真機截圖及日光／暗色模式目視檢查。
- 尚未逐份人工核實 103 份文件原始 PDF；本輪沒有更改事件、文件或來源的事實資料。
- Google Play 封閉測試及 Billing 狀態未重新確認；本輪沒有更改 AAB、versionCode、測試軌道或付款設定。

### 下一步
1. 檢查 PR diff 及 CI。
2. 已完成合併及 GitHub Pages workflow 部署；真機目視驗收仍待最後集中進行。
3. 下一輪優先檢查文件索引、來源狀態呈現及手機版資料卡片。


## 11. 2026-12-30：第二輪手機版視覺與閱讀體驗整理

由 ChatGPT 直接執行；工作分支：`improve/v2-mobile-visual-ux-2026-12-30`。

### 本輪目標
- 以 CSS 微調為主，不新增功能、不更改 JSON 事件／文件／來源資料。
- 改善窄螢幕閱讀、文件展開區、圖片卡片、鍵盤焦點及減少動態效果的支援。
- 每次修改均同步更新本交接文件，讓其他 AI 可從 main 接手。

### 已修改
- `v2/assets/css/main.css`：加入頁內錨點避開 sticky header、媒體卡片及文件展開項目的清晰焦點框、長來源文字換行、文件摘要可讀性、手機窄螢幕間距與觸控區域、圖片卡片視覺層次，以及 `prefers-reduced-motion` 支援。
- `v2/tools/build_site.py`：資產版本由 `20261228a` 更新至 `20261230a`，讓瀏覽器重新載入 CSS。
- 本輪不改任何事件、文件、來源或媒體事實資料；不新增圖片或未核實內容。

### 驗證與部署
- PR #75 已合併（merge commit `d5fb477c76e62d4becb8efe42b3c55762945fe89`）。PR CI `validate-v2` run `52652119250`：`success`；靜態頁重建及 validator 均通過。
- 390px Android 真機、淺色／深色模式及實際圖片卡片仍未目視驗收；不可將 CI 通過當作真機測試完成。
- PR：https://github.com/fung2222/uap-investigation/pull/75
- CI：https://github.com/fung2222/uap-investigation/actions/runs/52652119250（success）
- GitHub Pages Deploy run `52652182108`：success（已完成部署 workflow）；真機目視驗收仍未完成。

### 後續方向
1. 下一輪檢查現有圖片庫的照片真實性、圖片角色、來源及授權標籤；目前 38 張 context_images 角色統計：5 official_archive_photo、3 document_image、9 witness_image_unverified、19 location_context_photo、2 official_video_still。優先挑選真實歷史照片及可追溯原始影像，不使用 AI 圖冒充紀錄。
2. 研究並整理具廣泛歷史認知及多方資料支持的 UAP 事件；不以政府正式確認作唯一收錄條件，但必須區分事件紀錄、目擊說法、證據強度、官方立場及未證實推論。
3. 保持輕量驗證；避免為純視覺小改動重複執行繁複功能測試。


## 12. 2026-12-30：Google Play 穩定上架基線核對

本輪以發布穩定性及交接準確度為優先；沒有修改網站功能、付款程式、Android AAB 或 Play Console 設定。

### 已由 GitHub 可核實
- UAP 網站 repo main：`a6dc51ad86a3f980cec6bd3bdb67d3a1e80abc18`（PR #78 merge commit；交接時仍須先 fetch origin）。
- PR #75 的 `validate-v2` CI 成功（run `52652119250`）；其後 GitHub Pages Deploy run `52652182108` 成功。
- `v2/manifest.webmanifest`：package id `com.fung2222.uapintel`、start_url `./index.html`、scope `./`、standalone 顯示、PWA icon 192/512/maskable 有列出。
- 數位資產連結檔不在本 repo，而在 `fung2222.github.io` repo 的 `.well-known/assetlinks.json`。該檔於 main commit `ac2379f95c66009d4ba3da460e4a18bc0f9e71de` 包含 `com.fung2222.uapintel`，並列出 upload certificate 及 Play App Signing certificate 兩個 SHA-256 fingerprints。此為 GitHub 檔案核對，尚不等於從公開網址做裝置端 TWA 驗證。
- `v2/support.html` 與 `v2/assets/js/support.js` 仍採 Google Play Digital Goods API；SKU `uap_support`。本輪沒有執行真實購買、退款或購買恢復測試。

### 尚未能即時核實（不可假設已完成）
- Play Console 目前 1.0.3 (4) 的審核／封測可用狀態、測試員人數、14 日計時、正式版存取資格。
- Play App Signing 設定頁目前顯示的正式 SHA-256、AAB 上載紀錄及各 track 使用過的 versionCode。
- 商店資料、內容分級、資料安全、廣告及 AI 生成內容聲明是否仍符合最新實際情況。
- 真機 TWA 全螢幕／網址列狀態、返回鍵、離線載入、付款流程及支援頁購買狀態。

### 下一步（按發布風險）
1. Google Play 上架、12 人封閉測試及 Play Console 由 Roy 指派的另一 AI 接手；本工作流不再執行這些操作。
2. 本工作流繼續處理網站視覺、手機閱讀體驗、圖片角色／來源標示、可追溯歷史影像及一般除錯。
3. 不修改 AAB、versionCode、Billing、Play Console 或封測設定；如網站改動可能影響 TWA，需在 handover 清楚記錄。
4. 真機完整驗收集中最後進行；純 CSS 小改動只做必要的 build／validator／CI。
5. 每輪完成後更新本文件，保留 PR、commit、CI、Deploy、未驗收項目及下一步。

### 本輪紀錄
- PR #77：https://github.com/fung2222/uap-investigation/pull/77；merge commit：`ef3c35f183bf47474fc39cb7229fec15be38c390`。
- PR #77 為 docs-only，沒有觸發 `validate-v2`；main push 後 Deploy run `52652509584`：success。PR #78 亦為 docs-only，merge commit `a6dc51ad86a3f980cec6bd3bdb67d3a1e80abc18`。其後 Deploy run `52652597889`：success。
- 本輪未改 app、AAB、versionCode、Play Console 或付款程式。


## 13. 2026-12-30：第三輪圖片來源角色標籤與視覺區分

由 ChatGPT 直接執行；分支：`improve/v2-image-role-labels-2026-12-30`；PR #79： https://github.com/fung2222/uap-investigation/pull/79 。

### 本輪目的
令中文介面即時分辨官方檔案照片、官方影片截圖、文件／報告影像、未核實目擊者影像及地點背景照片，避免將背景照或未核實影像誤讀為已證實 UAP 證據。

### 已修改
- `v2/tools/build_site.py`：中文媒體角色標籤改為繁體中文；首頁圖片卡、圖片庫、事件頁證據卡及事件 Hero 加入來源角色識別；修正圖片庫介紹文字，明確指出未核實影像不代表已證實 UAP。
- `v2/assets/css/main.css`：為官方檔案／官方影片、文件、未核實目擊影像及地點背景照片加入不同的低調色彩；改善手機窄螢幕標籤換行及可讀性。
- `v2/data/i18n/en.json`：補上 4 個新增中文標籤／介紹文案的英文翻譯，保持中英文生成器驗證通過。
- `ASSET_VER` 更新至 `20261230b`；Service Worker cache version 更新至 `uap-v2-20261230-image-roles`。
- 沒有修改 events/documents/sources/media JSON；沒有新增、替換圖片或更改授權資料；沒有修改 AAB、versionCode、Billing 或 Play Console。

### 驗證及部署
- PR #79 已合併；merge commit：`ef3802733d7a250e55e0ac6b21952e756c9d2f6a`。
- 首兩次 CI 因英文翻譯字典缺少新增標籤而失敗；補上翻譯並保留原有 JSON 格式後，最終 PR CI run `52653492086`：success（build + validate 通過）。
- GitHub Pages Deploy run `52653551120`：success。
- Android 真機／不同主題目視驗收留待集中進行；CI 及部署成功不代表真機目視驗收完成。

### 下一步
1. PR #79 已完成合併及部署；下輪不重做本輪標籤修改。
2. 下一輪優先做真實歷史影像來源研究：只加入能追溯原始檔案頁、拍攝者／機構、日期及授權狀態的影像；找不到證據時只記研究候選，不下載進 repo。
3. 真機目視驗收留待集中進行；日常小改動維持必要 build／validator／CI。


## 14. 2026-12-30：第一批真實歷史影像來源研究

由 ChatGPT 直接執行；分支：`docs/uap-image-source-audit-2026-12-30`。

### 本輪目的
- 由官方檔案館及原始資料入口尋找可追溯的歷史 UAP 照片。
- 同時核對照片本身的證據性質及授權，不把「官方收藏」誤寫成「官方認證」，亦不把可瀏覽誤當成可自由複製。

### 已新增研究紀錄
- 新增 `docs/IMAGE-SOURCE-RESEARCH.md`，記錄 NARA UAP Photographs 官方索引、Project Blue Book 官方照片入口、Rex Heflin / Santa Ana（1965）、Swan Lake（1965）、New York（1952）、Riverside（1951）及現有 McMinnville（1950）照片的來源、證據限制、授權疑點與後續查核次序。
- NARA 的官方索引列出 Santa Ana / Heflin 照片 NAID 481616492；索引說明它是 Heflin 車輛前擋風玻璃拍攝的 Santa Ana Photo No. 1，但不代表 NARA 認證物體身份。
- NARA 檔案員文章顯示 Swan Lake 照片及其空軍調查結果（很可能是氣象氣球）、New York 1952 照片（檔案記錄列為 unknown，但無照片分析）、Riverside 1951 照片（攝影者後來承認惡作劇）。
- 覆核現有 McMinnville 照片：第二張有更高解像度掃描候選，但 Internet Archive 項目標示 CC BY-NC-ND 3.0，Commons 頁面另以美國版權規則主張 Public Domain；由於授權說明不一致及地域限制，本輪不替換現有圖片。
- NARA 官方權利說明指出部分館藏影像可能含第三方版權，需逐項檢查 Use Restrictions；因此未能核實的照片只列候選，不下載入 repo。

### 本輪決定／保護範圍
- 沒有新增、替換或刪除網站圖片。
- 沒有修改 `v2/data/media.json`、events、documents、sources 或任何事件事實資料。
- 沒有將 NARA 收藏描述為政府認證；沒有把已承認造假的 Riverside 照片當作未解事件。
- 本輪只新增研究文件及更新交接紀錄；不影響網站頁面及 TWA 網站內容。

### 驗證及部署
- 本輪屬 docs-only；PR CI／Pages Deploy 結果待 PR 建立後核對（如 workflow 有觸發）。
- 網站程式、圖片及資料未更動；真機測試不適用。

### 下一步
1. 完成 Rex Heflin NAID 481616492 的 NARA Catalog item 欄位、原始檔下載來源及 Use Restrictions 核實；必要時向 NARA Still Picture Branch 查詢。
2. 找出 Swan Lake 及 New York 1952 照片各自的 NARA item ID、原始檔及權利欄位。
3. 優先尋找明確屬美國聯邦政府職務作品、且有完整 Catalog 欄位的歷史影像。
4. 只有在來源鏈及權利清楚後，才更新 `v2/data/media.json` 及本地圖片資產；每張圖均須區分事件影像、文件影像與地點背景照片。


## 15. 2026-12-30：Alamogordo 影像加入 NARA 正式館藏追溯連結

### 本輪目的
在不替換圖片、不更改授權聲明的前提下，為現有 1957 年 Alamogordo Project Blue Book 菲林接觸印樣補上 NARA 官方館藏記錄，讓讀者可分別查閱圖片託管來源及檔案館目錄。

### 已修改
- `v2/data/media.json`：只為 `ctx-alamogordo-1957` 加入 NARA Catalog URL、NAID `100311005` 及館藏標題；原 Commons 圖片 URL、授權及本地 WebP 保持不變。
- `v2/tools/build_site.py`：事件頁及圖片庫卡片在有 archive metadata 時才顯示「NARA 館藏紀錄」連結；其他圖片的原始來源連結保持原狀。
- `v2/tools/validate.py`：驗證 archive record URL 必須 HTTPS，且必須提供 archive identifier。
- `v2/data/i18n/en.json`：加入英文標籤。
- `v2/assets/css/main.css`：以獨立顏色識別 NARA 官方目錄連結。
- CSS asset version：`20261230c`；Service Worker version：`uap-v2-20261230-nara-catalog-link`。
- 新增研究結果至 `docs/IMAGE-SOURCE-RESEARCH.md` Section 7。
- 沒有更改任何事件事實、其他圖片、圖片授權、AAB、versionCode、Billing 或 Play Console。

### 來源及證據限制
- NARA 官方 UAP 照片索引列出 Alamogordo Project Blue Book Film，NAID `100311005`：https://www.archives.gov/research/topics/uaps/photographs
- NARA Catalog：https://catalog.archives.gov/id/100311005
- NARA 官方檔案員文章說明 Project Blue Book 將觀察者提交的照片／底片複製存檔：https://unwritten-record.blogs.archives.gov/2017/04/26/aliens-at-the-archives/
- NARA 收藏記錄證明官方館藏關係，不代表物體身份已獲官方認證；本次沒有重新審核原 Commons 授權，只保留既有權利欄位。

### 驗證及交付
- 分支：`improve/v2-nara-archive-links-2026-12-30b`；PR #82：https://github.com/fung2222/uap-investigation/pull/82。
- PR #82 merge commit：`cf1fe8bf2db33266ed8f9606f039b3188fbbc2ff`。
- PR CI run `52659746200`：success（build + validate 通過）。
- GitHub Pages Deploy run `52659817351`：第二次執行 success。第一次部署嘗試因 GitHub Pages API 暫時回報找不到已成功上傳的 artifact 而失敗；重跑 deploy job 後成功，沒有修改網站程式來掩蓋平台錯誤。
- 真機目視驗收留待集中最後進行。

### 下一步
1. 按 `docs/IMAGE-SOURCE-RESEARCH.md` 的次序，繼續核對 Rex Heflin / Santa Ana NAID `481616492` 的 item metadata、下載來源及 Use Restrictions。
2. 找出 Swan Lake、New York 1952 照片的 NARA item ID 和個別權利欄位。
3. 未完成權利核對前，不下載、不替換圖片、不把官方收藏描述成官方認證。



## 16. 2026-12-30：Rex Heflin / Santa Ana NARA 目錄及權利查核

### 本輪研究結果
- NARA 官方 UAP Photographs 索引確認 Rex Heflin / Santa Ana Photo No. 1 為 NAID `481616492`，描述為透過 Heflin 卡車前擋風玻璃拍攝、朝 Myford Road 東北偏北方向，Santa Ana Freeway 約 0.5 公里遠。
- 該項目位於 Record Group 342、系列 `Photographs of Activities, Facilities, and Personnel, ca. 1940–1981`，Local Identifier `342-AF`。
- 同一系列索引同時列出 NAID `481616458`（懸吊模型的物理製作照片）及 `481616491`（剪紙疊加的光學合成照片），並列 Heflin 照片 `481616492` 及另一張 Case 53 照片 `481616493`。這批收藏含研究對照材料，不能把「同一館藏」解讀成官方認證 UFO。
- NARA 官方索引：https://www.archives.gov/research/topics/uaps/photographs （頁面標示最後檢視 2026-12-02）。
- Catalog item：https://catalog.archives.gov/id/481616492

### 未確認事項及限制
- Catalog 網頁在本輪未能讀出完整 item metadata；尚未取得 Use Restriction(s)、Access Restriction(s)、digital object URL、原始檔格式／尺寸、來源鏈及第三方權利註記。
- NARA 一般權利說明不能代替單項目 Use Restriction(s) 核查；不可因其大部分數碼影像屬公有領域，就直接將此項目標為可商用或無限制。
- NARA Catalog API 提供 archival descriptions 及 digital object metadata，但官方要求申請 API key，並於每次請求附上 key。本輪沒有 API key，沒有宣稱已查得 API 欄位。
- NARA 官方指引建議向 Still Picture Branch 查詢，並提供 NAID 及 Local Identifier。聯絡：stillpix@nara.gov；指引：https://www.archives.gov/research/still-pictures/still-pictures-research-guidance
- 權利指引：https://www.archives.gov/research/still-pictures/permissions；Catalog API 說明：https://www.archives.gov/research/catalog/help/api

### 本輪決定
- 只更新研究文件；沒有新增、下載或替換圖片，沒有修改 events/documents/sources/media JSON。
- 未清楚核實原始影像及權利前，不加入網站圖片庫、不改授權標籤。
- 研究細節、NARA 查詢所需識別資料及待問事項已寫入 `docs/IMAGE-SOURCE-RESEARCH.md` Section 8。

### PR／驗證
- 分支：`docs/rex-heflin-nara-metadata-audit-2026-12-30`
- 本節由本輪新增；PR、CI 及部署狀態須於建立 PR 後更新，不能預先標示成功。
- 本輪為 docs-only，沒有網站程式或內容生成產物改動；不需真機測試。

### 下一步
1. 向 NARA Still Picture Branch 查詢 NAID `481616492`、Local Identifier `342-AF`：確認原件／複本性質、可下載影像及 Use Restriction(s)。
2. 收到回覆或取得完整 metadata 後，才決定是否將 NARA 館藏照片加入網站；仍須清楚標示研究影像與事件證據的區別。
3. 之後再追查 Swan Lake 及 New York 1952 各張照片的獨立 NAID、原始檔及權利。
4. Google Play 上架及 12 人測試仍由 Roy 指派的另一 AI 負責；本工作流只處理網站、影像來源研究、UX 及一般除錯。



## 17. PR #84 合併狀態補記（2026-12-30）

- PR #84：https://github.com/fung2222/uap-investigation/pull/84
- 主題：Document Rex Heflin NARA catalog and rights audit。
- 已合併；squash merge commit：`dbab30b666ea2a9d46b71bade748461f217750c1`。
- PR 內容只更新 `docs/IMAGE-SOURCE-RESEARCH.md` 及本 handover；沒有修改 `v2/**` 網站檔案。
- GitHub Actions 對 PR head commit 及 merge commit 查詢均未回傳 workflow runs；因此本輪沒有可報告為成功的 validate CI 或 Pages deploy run。由於只更改 docs，網站輸出及部署內容沒有變更。
- 最新工作應以 GitHub `main` 遠端 HEAD 為準；本段記錄 PR #84 merge SHA，下一次工作開始前仍須 fetch origin。


## 18. 2026-12-30：NARA 影像候選批次研究＋圖片庫來源導覽改善

### 本輪研究批次
- NARA 官方照片索引及文章核對：
  - Naha, Okinawa Film 1962-10-06/07：NAID `100311011`；NARA 檔案員文章列 Local Identifier `341-PBB-620`。
  - Project Blue Book, Snohomish, Washington：NAID `218517905`；第三方目錄提示 Local Identifier `341-PBB-614`，但尚未從 NARA item metadata 獨立確認。
  - Swan Lake, NY（1965）：NARA 文章說明空軍認為很可能是氣象氣球；照片沒有獨立 NAID 已確認。系列 NAID `595175` 不可誤當單張照片 item ID。
  - New York, NY（1952）：NARA 記載檔案資料不足、沒有照片分析，空軍最後列為 unknown；unknown 不代表外星。
  - Riverside, CA（1951）：NARA 記載攝影者於 1952-03-25 承認惡作劇；不應放入一般 UAP 證據圖庫。
- 特別防止 Naha 1962 film 與 Miyako Jima / Echo 1 線索混淆：網上二手文章將 ECHO 1 與 NAID `100311011` 相連，但日期與官方目錄標題不一致；另有 1961 Miyako Jima case 7437。未取得原始影格及文字前，不得合併成同一事件。
- NARA 官方 UAP bulk-download 頁提供系列級 metadata JSON 及 ZIP；其說明明確表示部分因權利限制的材料只提供 Catalog 描述，須到 College Park 查閱。優先系列：542184（Project BLUE BOOK）、542326（RG 342 Air Force photos）、61934（Project Blue Book motion pictures）、595175（administrative files）。
- 詳細來源、限制及下一步已寫入 `docs/IMAGE-SOURCE-RESEARCH.md` Section 9。

### 圖片庫 UX／程式修改
- `v2/tools/build_site.py`：
  - context image 卡片不再只顯示第一個 event link；會列出該圖片關聯的所有事件 ID。
  - 如 `license_url` 是獨立 Creative Commons 條款網址，額外顯示「授權依據」連結；不把圖片來源頁與授權條款混為一談。
  - NARA 館藏連結仍維持獨立欄位。
  - CSS asset version：`20261230d`。
  - Service Worker version：`uap-v2-20261230-gallery-provenance-batch`。
- `v2/data/i18n/en.json`：加入「相關事件」及「授權依據」英文翻譯。
- `v2/assets/css/main.css`：授權條款連結使用獨立視覺樣式。
- `v2/tools/validate.py`：新增 gallery provenance validation，檢查每張 context image 的所有關聯事件連結均生成；對獨立 Creative Commons URL 檢查授權連結是否存在；並檢查 event_ids 不重複。
- 這次改善沒有更改任何事件事實、圖片來源 URL、授權欄位或圖片檔案。

### 本輪資料基線
- 42 個事件、103 份文件、165 個來源。
- 圖片庫顯示 42 張：4 張官方影片截圖 + 38 張 context images。
- 38 張 context images 的角色：5 official_archive_photo、3 document_image、9 witness_image_unverified、19 location_context_photo、2 official_video_still。
- 18 段影片；沒有新增或下載影像。
- 以上是資料結構檢查結果，不代表每個外部來源連結或全球版權均已人工核實。

### 驗證及交付
- 分支：`improve/v2-gallery-provenance-batch-2026-12-30`。
- 修改檔案：`v2/tools/build_site.py`、`v2/tools/validate.py`、`v2/data/i18n/en.json`、`v2/assets/css/main.css`、`docs/IMAGE-SOURCE-RESEARCH.md`、`docs/PROJECT-HANDOVER.md`。
- PR #86 已合併；CI run `52665834543` success（Rebuild static V2 pages + Validate data and generated pages）；GitHub Pages Deploy run `52665918158` success。
- PR #86 的 CI 已確認 builder、英文頁生成及新增 validator 通過；Deploy 已成功。真機目視驗收保留到集中測試。

### 下一輪建議（批次）
1. 從 NARA 官方 bulk-download metadata 及仍可讀取的 Catalog 項目批次查找 Naha、Snohomish、Swan Lake、New York 1952 的 digital object、Use Restrictions、原件／複本說明；無法讀取的項目一次向 NARA 提交整批查詢。
2. 對 38 張 context images 做第二輪批次授權與來源頁核查，優先檢查目擊者照片及授權標籤只指向通用頁面的項目。
3. 檢視首頁、事件頁、圖片庫、文件庫手機版的內容層次與資訊導覽，合併多項低風險 UX 修正。
4. 上架及 12 人測試繼續由使用者指派的另一 AI 負責。


## 19. 2026-12-30：PR #86 部署確認及權利連結標籤精確化

### PR #86 完成狀態
- PR #86：https://github.com/fung2222/uap-investigation/pull/86
- Merge commit：`0a83a6d8d5dd846d319db19b392a9d0181a5f51c`
- CI run `52665834543`：success；`Rebuild static V2 pages` 及 `Validate data and generated pages` 均成功。
- Pages Deploy run `52665918158`：success；生成、上傳及部署步驟全部完成。
- 本輪網站已部署更新，尚未做 Android 真機目視驗收。

### PR #87 完成狀態
- PR #87：https://github.com/fung2222/uap-investigation/pull/87
- Merge commit：`0ecea1035a40881841e54e70c52f210c8b38a994`。
- 首次 CI run `52666117379` 失敗：builder 輸出仍使用舊 class 名稱，與 validator 不一致；已修正 builder 並重新執行。
- 最終 CI run `52666191467`：success；靜態頁重建及資料驗證通過。
- GitHub Pages Deploy run `52666278285`：success；生成、上傳及部署全部完成。
- 最新 main merge commit（本輪確認）：`0ecea1035a40881841e54e70c52f210c8b38a994`。

### PR #87 修改內容
- Creative Commons Public Domain Mark 是權利狀態標示，不應一律稱為「授權依據」；UI 文案已改為「權利資料 ↗」／“Rights information ↗”。
- CSS / validator class 改為 `rights-info-link`，避免把 Public Domain Mark 誤稱為授權條款。
- 三張背景圖片的 `license_url` 原本只指向 Wikimedia Commons 首頁，已改為各自的 Wikimedia Commons 檔案頁（其 `source_url`），不改圖片來源或 license 欄位：
  - `ctx-washington-1952-aerial`
  - `ctx-washington-1952-aerial-2`
  - `ctx-north-atlantic-map-1882`
- 這批修正不改變任何圖片的授權狀態或權利判斷；只修正文案和來源／權利資訊的導向。
- 修改檔案：`v2/tools/build_site.py`、`v2/tools/validate.py`、`v2/assets/css/main.css`、`v2/data/i18n/en.json`、`v2/data/media.json`、`docs/PROJECT-HANDOVER.md`。
- 尚未完成 Android 真機目視驗收，留待最後集中測試。


## 20. 2026-12-30：圖片庫搜尋篩選＋目擊者照片權利覆核批次

### 本輪目標
同一批次改善圖片庫可用性、覆核高風險目擊者影像的來源／權利標籤，並延續 NARA 歷史影像研究。沒有處理 Google Play、AAB、versionCode、Billing 或 Play Console。

### 網站 UX 修改
- 圖片庫新增即時關鍵字搜尋，可按圖片標題及說明查找。
- 新增影像角色篩選：官方檔案照片、官方影片截圖、文件／報告影像、未核實目擊者影像、地點背景照片。
- 篩選結果即時顯示數量；沒有符合項目時顯示空結果提示；無結果的分類區塊自動隱藏。
- 控制項支援鍵盤焦點、手機單欄排列及英文鏡像。
- build_site.py 為圖片卡片輸出角色及搜尋 metadata；app.js 加入純前端篩選；main.css 加入響應式樣式。
- CSS asset version 更新為 20261230e；Service Worker version 更新為 uap-v2-20261230-gallery-filter-rights-audit。

### 圖片來源／權利覆核
- 優先完成 9 張目擊者影像的 Commons 檔案頁覆核；詳細資料見 docs/IMAGE-SOURCE-RESEARCH.md Section 10。
- 修正 5 張影像將 Commons Public Domain legal-status claim 錯誤導向 Creative Commons Public Domain Mark 的問題：McMinnville（兩張）、Rhodes、Muszyna、Cecconi；改連各自 Commons 檔案頁，並將美國／意大利／波蘭法律主張及地域限制寫入 rights note。
- Passaic 圖片頁同時顯示 Getty／Universal Images Group metadata、Getty copyright statement 及 Commons PD-US claim；網站改標示 Rights review required，不再視為已清權。此為風險提示，不是法律判決。
- Phoenix Lights 保留上載者明確的 Public Domain dedication；Canary 兩張保留 Commons CC BY-SA 4.0 聲明，但註明原始 1976 年影像來源鏈仍未確認。
- 沒有下載、替換或刪除圖片，沒有改動事件事實及圖片角色。

### NARA 研究狀態
- Naha 1962、Snohomish、Swan Lake 1965、New York 1952 等項目繼續保留為待查候選；Catalog individual digital object／Use Restrictions 仍未能完整核實。
- 不把 NARA 收藏視為官方認證，不將系列 NAID 當成單張照片 NAID。
- 下一步可將 Heflin、Naha、Snohomish、Montville 的查詢合併成一封 NARA Still Picture／Catalog 查詢，集中取得 item metadata、數碼物件及 Use Restrictions。

### 修改檔案
- v2/tools/build_site.py
- v2/tools/validate.py
- v2/assets/css/main.css
- v2/assets/js/app.js
- v2/data/i18n/en.json
- v2/data/media.json
- docs/IMAGE-SOURCE-RESEARCH.md
- docs/PROJECT-HANDOVER.md

### Git／CI／部署
- Branch：improve/v2-gallery-filter-rights-audit-2026-12-30
- PR #89：https://github.com/fung2222/uap-investigation/pull/89；已 squash merge，merge commit：22b3848180666abf6efb50660390df9753feb482。
- PR CI run 52668864131：success（Rebuild static V2 pages + Validate data and generated pages）。
- Pages Deploy run 52668926602：success（Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部完成）。
- 網站程式已部署；Android 真機／390px 截圖仍留待最後集中驗收。


## 21. 2026-12-30：NARA 1975 Project Blue Book film inventory 交叉核對

- 新找到 NARA Unwritten Record 所附的美國空軍 1975 年 Project Blue Book film inventory／館藏評估報告，補充三個候選項目的物理媒體描述：
  - Montville, Ohio：報告 Case No. 1003482；1957-11-06；Observer Olden、Moore；一條 35mm 黑白負片 filmstrip。
  - Snohomish, Washington：報告 Case No. 1003614；1962-09；Observer Not Listed；一條 35mm 彩色正片 filmstrip。
  - Naha, Okinawa：報告 Case No. 1003620；1962-10-06 至 10-07；Observer Cox；兩條 35mm 黑白負片 filmstrips。
- NARA 官方照片索引的 Catalog NAID 分別為 100311007、218517905、100311011；NARA 檔案員文章另列 Naha Local Identifier 341-PBB-620。
- 特別注意：1975 報告的 Case No.、Catalog NAID、Local Identifier 是不同欄位，不能直接當成同一個識別碼；必須待個別 Catalog metadata 確認正式關聯。
- 報告亦說明 Project Blue Book 收藏內部分影像是空軍複製觀察者原件後保存的副本；不可把所有館藏 filmstrip 宣稱為原始相機底片。
- 詳細研究已寫入 docs/IMAGE-SOURCE-RESEARCH.md Section 11；官方報告：https://prologue.blogs.archives.gov/wp-content/uploads/sites/9/2018/03/report.pdf。
- 本輪只新增研究紀錄，沒有下載或新增圖片，沒有改動網站資料或事件事實。
- PR #90：https://github.com/fung2222/uap-investigation/pull/90；已 squash merge，merge commit：19259895e720756bf6d769a01778c3d953ece1b7。
- PR #90 為純文件更新，沒有網站程式或資料變更，因此沒有觸發 GitHub Pages 部署。
- 下一步：將 NAID 100311007、100311011、218517905 及 Heflin NAID 481616492 一次向 NARA Still Picture Branch 查詢 digital object、Use Restrictions、Access Restrictions、Case No.／Local Identifier 對應及原件／複本性質。


## 22. 2026-12-30：圖片來源透明度及權利資料導覽批次（進行中）

- 新分支：improve/v2-image-rights-navigation-batch-2026-12-30。
- 圖片庫搜尋 metadata 擴充：加入事件 ID、署名、授權字串及 rights note，讓搜尋可用事件編號或權利關鍵字。
- 圖片卡新增可見的 rights note；權利連結不再只顯示 Creative Commons URL，若 license_url 與 source_url 相同，來源連結會清楚標示同時提供權利資料；若不同，會顯示獨立「權利資料」連結。
- validator 已更新，檢查權利說明可見、權利連結存在及來源／權利合併標籤。
- CSS 新增權利說明區塊樣式；asset version 已更新至 20261230f，SW version 改為 uap-v2-20261230-rights-navigation-audit。
- media.json 更新五項權利／來源備註：Phoenix 1997、Canary Islands 1976 A/B、Cecconi 1979、Rhodes 1947；Cecconi 已改為 rights review required，避免把 PD-Italy 誤當成美國或全球 Public Domain。
- en.json 新增相關權利說明翻譯；確保英文鏡像能翻譯可見的權利備註。
- docs/IMAGE-SOURCE-RESEARCH.md Section 12 新增 Commons 逐項核對及 NARA Still Picture Branch 聯絡資料。
- PR #92：https://github.com/fung2222/uap-investigation/pull/92；已 squash merge，merge commit：2b501d3e599d1608d2d1078d46f7731fbcfb4b7b。
- PR #92 CI run 52673597661：success（Rebuild static V2 pages + Validate data and generated pages）。
- Pages Deploy run 52673656520：success（Build generated V2 pages、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功）。
- PR #93：https://github.com/fung2222/uap-investigation/pull/93；NARA Still Picture Branch 查詢模板及 Use Restrictions 研究，已 squash merge，merge commit：b43146b8b8c25a8bd7fecc886804d6d2f9ae4680。純文件更新，沒有另觸發 Pages deploy。
- 網站權利說明及搜尋更新已部署；Android 真機測試仍留待最後集中進行。


## 23. 2026-12-30：PR #92／#93 完成及部署確認

- PR #92 merge commit：2b501d3e599d1608d2d1078d46f7731fbcfb4b7b。
- CI run 52673597661：success；static V2 rebuild 及 data/generated-page validator 均成功。
- Pages Deploy run 52673656520：success；所有部署步驟完成。
- PR #93 merge commit：b43146b8b8c25a8bd7fecc886804d6d2f9ae4680；只更新研究文件，沒有網站程式變更。
- PR #94：https://github.com/fung2222/uap-investigation/pull/94；已 squash merge，merge commit：c7dc71e252153ab632b844b20e29a4efa8c9765f；純 handover 文件更新，沒有觸發 Pages deploy。
- 最新已知 main HEAD：c7dc71e252153ab632b844b20e29a4efa8c9765f。
- 本輪網站更新已可公開查看：圖片庫搜尋可匹配事件編號、署名、授權字串及權利說明；圖片卡顯示逐項 rights note，來源及權利連結分開或合併標示。
- 目擊者圖片權利覆核補充：Canary Islands 1976 兩張圖片的 CC BY-SA 只記錄 Commons uploader 的授權聲明，未證明其擁有底層歷史照片權利；Cecconi 1979 的 PD-Italy 不足以證明美國 Public Domain，已標示 rights review required；Phoenix Lights 1997 EXIF 日期與拍攝日期不可混同；Rhodes 1947 的 PD 主張具地域限制。
- NARA 研究文件加入五個 NAID 的一次性查詢信草稿、Use Restrictions 狀態解釋及需要 NARA 確認的 Local Identifier 線索。
- 沒有新增／替換／下載圖片，沒有更改事件事實、事件日期或證據角色。
- Android 真機驗收仍未完成，留待最後集中執行。


## 24. 2026-12-30：事件頁及首頁圖片權利說明延伸

- 起點 main：`9628f28e7c4bab8ec43e49cfb085ab2c698fd8a1`。
- 本批次把圖片庫已有的逐項 rights note 延伸到首頁精選圖片卡及各事件頁的檔案／背景圖片卡，避免使用者只在圖片庫才看得到權利限制。
- 事件頁圖片卡現同時列出影像角色、標題、描述、署名、授權字串、逐項權利說明、原始來源及（如有）NARA 館藏紀錄；改用圖片下方正常流動版面，長備註不會被圖片覆蓋層或固定高度裁切。
- 首頁精選圖片卡補上逐項權利說明，保留原有署名及授權摘要。
- Validator 增加檢查：每張有 rights note 的 context image，其對應事件頁必須輸出可見權利說明及署名／授權 metadata。
- CSS 新增事件頁圖片卡及首頁權利備註樣式；asset version 更新至 `20261230g`，Service Worker cache version 更新至 `uap-v2-20261230-event-image-rights`。
- 本批次沒有更改任何圖片檔、圖片來源、授權判斷、事件事實或證據角色；亦沒有下載外部圖片。
- PR #96：https://github.com/fung2222/uap-investigation/pull/96；已 squash merge，merge commit：`ccaa37b328a4c22c23abef74515f47ba82b7734f`。
- CI run 52675735321（PR head `9a2dda681662c7fbc8c43fcc4d89cc8cc2d44c44`）：success；Rebuild static V2 pages 及 Validate data and generated pages 均成功。
- Pages Deploy run 52675811455：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #96 merge 後）：`ccaa37b328a4c22c23abef74515f47ba82b7734f`。本次 handover 文件更新另以 PR #97 提交；不會為了記錄 PR #97 自身的 merge SHA 而無限循環更新 handover。
- Android 真機驗收仍未完成，留待最後集中執行。


## 25. 2026-12-30：四張地點背景照片權利資料覆核（進行中）

- 起點 main：`529e8e1f680fe8d114d605dc26494545d4bed3c1`（PR #97 handover merge）。
- 逐項核對 `ctx-ohare-airport`、`ctx-westall-station`、`ctx-cefaa-cougar`、`ctx-aguadilla-airport` 的 Commons 檔案頁。
- O'Hare：Commons 顯示 CC BY-SA 4.0 並列 NASA 為作者／來源，但 NASA 原始權利聲明及上載者授權權限未獨立核實；保留權利鏈警告。
- Westall：確認 Effluvium1、Own work、2021-01-16、CC BY-SA 4.0；明確指出是地點背景照而非 1966 事件影像。
- Cougar：Commons 頁列 Evogol 為作者，Own work，版權持有人聲明 worldwide public-domain release。
- Aguadilla：Commons 頁列 Miguelpr91、Self-photographed、2010-07-14，作者聲明 worldwide public-domain release。
- 更新 media.json 及 en.json；研究依據及限制記錄於 `docs/IMAGE-SOURCE-RESEARCH.md` Section 13。
- 沒有更換、下載或刪除圖片，沒有更改事件事實或證據角色。
- PR #98：https://github.com/fung2222/uap-investigation/pull/98；已 squash merge，merge commit：`619114118c368a02e6c637b1cb60531b11cef58a`。
- CI run 52676150246（PR head `698d4d8f906aa8a457bc2824527a62870e50d2ad`）：success；Rebuild static V2 pages 及 Validate data and generated pages 均成功。
- Pages Deploy run 52676199461：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #98 merge 後）：`619114118c368a02e6c637b1cb60531b11cef58a`。本次 handover 文件更新另以 PR #99 提交；不會為了記錄 PR #99 自身的 merge SHA 而無限循環更新 handover。
- Android 真機驗收仍未完成，留待最後集中執行。


## 26. 2026-12-30：五張地點背景照片核對及 Hudson Valley 署名修正（進行中）

- 起點 main：`e45734404a13a3f84464a611168c83a548e3204b`（PR #99 handover merge）。
- 一次核對 Rendlesham Forest、Skinwalker Ranch 標誌、Hudson Valley、Pine Bush、Shag Harbour 五張 location_context_photo 的 Commons 個別檔案頁。
- 發現 `ctx-hudson-valley` 原本錯誤署名 Stilfehler；該署名來自另一個不同的 `Hudson_Valley.jpg` 地圖檔案。本網站實際使用的 `HudsonValley.jpg` 是 HighAtop94 於 2019-08-12 拍攝的 Hudson Valley 歷史標記牌，授權 CC BY-SA 4.0。
- 已修正圖片 title、alt、description、credit、rights_note 及英文翻譯；繼續保留 location_context_photo 角色。
- 另外四張照片的現有作者／授權資料與 Commons 檔案頁相符，詳見 `docs/IMAGE-SOURCE-RESEARCH.md` Section 14。
- 沒有更換、下載或刪除圖片，沒有更改事件事實或證據角色。
- PR #100：https://github.com/fung2222/uap-investigation/pull/100；已 squash merge，merge commit：`6403c089dac9116d2af88a1db43edeb238373816`。
- CI run 52676408538（PR head `3adf5afc606696b8cdc90be699648cd83c33c5ec`）：success；Rebuild static V2 pages 及 Validate data and generated pages 均成功。
- Pages Deploy run 52676478338：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #100 merge 後）：`6403c089dac9116d2af88a1db43edeb238373816`。本次 handover 文件更新另以 PR #101 提交；不會為了記錄 PR #101 自身的 merge SHA 而無限循環更新 handover。
- Android 真機驗收仍未完成，留待最後集中執行。


## 27. 2026-12-30：最後十張地點背景圖片權利覆核（進行中）

- 起點 main：`ff3f683eade57ec3366772d554edc4068a026e18`（PR #101 handover merge）。
- 覆核餘下十張 location_context_photo：Pentagon、Malmstrom Minuteman III、USS Kidd、USS Nimitz、USS Theodore Roosevelt、Washington aerial No.111／No.63、1882 North Atlantic map、FAA MSP tower、National Archives Building。
- 重大資料更正：兩張 Washington DC NARA aerial 的 Commons 日期欄均為 1975，Creator 欄另列 National Capital Planning Commission. 1952；舊標題錯誤地將 1952 當成照片年份。已改成 No.111／No.63、1975 年檔案記錄，並保留「不是 1952 年事件影像」的說明。
- NARA aerial No.111：DPLA ID `66fd5946019dcae02713f83b3b22b95f`，NAID `149277909`；No.63：DPLA ID `d2737037d5e4d01d86fce270c33cc8af`，NAID `149277813`。兩者 Commons 權利聲明為 No Copyright - United States，需保留國際地域限制。
- Pentagon 及 FAA 圖片確認 Flickr 原作者與 CC BY-SA 2.0；USS Kidd／Nimitz／Theodore Roosevelt 及 Minuteman III 的軍方職務作品 PD 備註均明確限定美國法律判斷；North Atlantic 1882 map 加入作者逝世超過 70 年及較長期限國家的警告；National Archives Building 確認是 Kurt Kaiser 自己的 CC0 自拍作品，並非 NARA 官方照片。
- 詳細來源及限制見 `docs/IMAGE-SOURCE-RESEARCH.md` Section 15；英文翻譯同步更新。
- 沒有更換、下載或刪除圖片，沒有改動事件事實或 evidence role。
- PR #102：https://github.com/fung2222/uap-investigation/pull/102；已 squash merge，merge commit：`f7b07a769af984465cd49cd5079843d24b2e1f53`。
- CI run 52677482672（PR head `0818a44942dde0107996e1ca6ebff0eff5c0cc5f`）：success；Rebuild static V2 pages 及 Validate data and generated pages 均成功。首次 run 52677389945 因英文翻譯鍵的 HTML ampersand escaping 失敗，已補上 escaped translation key 後重跑成功。
- Pages Deploy run 52677538713：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #102 merge 後）：`f7b07a769af984465cd49cd5079843d24b2e1f53`。本次 handover 文件更新另以 PR #103 提交；不會為了記錄 PR #103 自身的 merge SHA 而無限循環更新 handover。
- 下一批轉查 9 張 `witness_image_unverified` 的來源鏈、原始影像性質及授權證據；Android 真機測試仍留待最後集中進行。


## 28. 2026-12-30：九張 witness image 來源與權利鏈覆核（進行中）

- 起點 main：`d029feabc949fbab156c217bfd9ef31eb1dd2ee6`（PR #103 handover merge）。
- 覆核九張 `witness_image_unverified`：Phoenix Lights、McMinnville 第一／第二張、Cecconi 1979、Canary Islands A/B、Rhodes 1947、Passaic 1952、Muszyna 1958。
- 發現 McMinnville 第二張 Commons 作者欄是 `Anonymous Unknown author`，而非 Paul Trent；已更正 credit，避免錯誤署名。
- Passaic 裁切版本的 Commons original upload log 指向 CIA educational materials / PD-USGov-CIA，但衍生檔 embedded metadata 同時列 Getty Images 及 `Not Released (NR)`；權利衝突未解決，維持 Rights review required。
- Muszyna Commons 頁面雖列 PD-Poland 及 U.S. URAA claim，但同頁仍要求補充首次出版地及日期；license 改為 Rights review required，避免將未證實的首次出版條件當成全球清權。
- Phoenix 原始攝影者及來源未建立；Canary A/B 只有 2022 年 uploader own-work 記錄及授權聲明，底層 1976 影像權利鏈未核實；Cecconi source link 指向二手報道；Rhodes 來源為 Newspapers.com 剪報；McMinnville 第一張掃描來源為 Internet Archive，Commons 另以 The Oregonian 無 copyright notice 作美國 PD 理由。
- 詳細來源與處置見 `docs/IMAGE-SOURCE-RESEARCH.md` Section 16。
- 沒有更換、下載或刪除圖片，沒有更改事件事實、事件日期或 evidence role。
- PR #104：https://github.com/fung2222/uap-investigation/pull/104；已 squash merge，merge commit：`602d661d4c5003ad8082ce1660869f8427b51a04`。
- CI run 52677977840（PR head `12695d627f8b0e5d5288e0b0a04f800a743b9460`）：success；Rebuild static V2 pages 及 Validate data and generated pages 均成功。前兩次 run 因 apostrophe HTML escaping／trimmed translation key 不匹配而失敗，已補上精確 key 後重跑成功。
- Pages Deploy run 52678030715：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #104 merge 後）：`602d661d4c5003ad8082ce1660869f8427b51a04`。本次 handover 文件更新另以 PR #105 提交；不會為了記錄 PR #105 自身的 merge SHA 而無限循環更新 handover。
- 下一步：評估 rights review required 的 Passaic、Muszyna 及其他 witness images 是否應暫時隱藏，或保留作研究展示但清楚限制重用；Android 真機測試仍留待最後集中進行。



## 29. 2026-12-30：Rights review required 圖片暫停公開展示（已部署）

- 起點 main：`5b084d1c0ff7b5a3a59b3eb69f30e61a332ee6db`。
- 發現三張明確標示 `Rights review required` 的目擊者圖片，仍出現在首頁、事件列表／事件頁及圖片庫。
- 採取保守發布政策：生成器不再把明確 Rights review required 的 context image 輸出到公開頁面或 sitemap；保留 `media.json`、本地圖片檔及 `docs/IMAGE-SOURCE-RESEARCH.md` 研究紀錄，沒有刪除或改寫權利判斷。
- 涉及：`ctx-cecconi-1979`、`ctx-passaic-1952`、`ctx-muszyna-1958`。圖片庫會說明暫停展示數量及原因；其餘只有來源鏈警告、但仍列有 uploader licence claim 的圖片暫時保留並繼續顯示逐項 rights note。
- 已更新首頁精選圖片、事件列表縮圖、事件頁圖片／Hero、圖片庫、媒體總數及 sitemap image entries；Service Worker cache version 更新為 `uap-v2-20261230-rights-review-display-hold`。
- Validator 新增檢查：明確 Rights review required 圖片不得出現在中英文公開 HTML 或 sitemap；同時容許保留研究記錄不必出現在公開圖片庫。
- 修改檔案：`v2/tools/build_site.py`、`v2/tools/validate.py`、`v2/data/i18n/en.json`、`docs/IMAGE-SOURCE-RESEARCH.md`、`docs/PROJECT-HANDOVER.md`。
- PR #106 為本輪初始提交及修正過程，因兩次 CI 分別暴露動態英文翻譯缺漏及 validator 原先假設所有圖片必須公開的問題，已關閉並由最終驗證 PR #107 取代。
- PR #107：https://github.com/fung2222/uap-investigation/pull/107；已 squash merge，merge commit：`0b256c38b860dc4e4f4c627e5e223609ef5b39be`。
- PR CI runs `52679761962` 及 `52679761967`：success；Rebuild static V2 pages、英文鏡像及 Validate data and generated pages 均成功。
- GitHub Pages Deploy run `52679871366`：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #107 merge 後）：`0b256c38b860dc4e4f4c627e5e223609ef5b39be`。
- 公開圖片庫現顯示 39 張圖片（原 42 張中暫停 3 張）；研究資料仍保留 42 張 context image 的原始記錄及本地檔案。
- 尚未完成 Android 真機驗收及獨立 browser／裝置端 live 檢查；不可將 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。



## 30. 2026-12-30：O'Hare NASA 背景照片來源鏈補充核實（已部署）

- 起點 main：`e3ae544c0c796b98e4cb20c9a4c9f5f9e29b9364`（PR #108 handover docs merge）。
- 重新核對 `ctx-ohare-airport` 的 Commons 裁切檔案頁及其原始完整 NASA 圖片來源。
- 確認現用 Commons 檔案是 NASA 原始照片的裁切衍生版本；原始完整圖連結 NASA 官方發布頁，NASA 官方頁確認 photo ID `iss065e074473` 及拍攝日期 2021-05-26。
- 分清兩個權利層次：NASA 原始作品的 U.S. public-domain 判斷；Commons 裁切衍生檔案頁另列 CC BY-SA 4.0。不得把 CC 授權說成 NASA 發出，也不得把 U.S. PD 延伸成全球 PD。
- 已更新 `v2/data/media.json`、`v2/data/i18n/en.json`、`docs/IMAGE-SOURCE-RESEARCH.md` 及本交接文件；沒有更換、下載或刪除圖片，沒有更改事件事實或圖片角色。
- PR #109：https://github.com/fung2222/uap-investigation/pull/109；已 squash merge，merge commit：`de6fddcefae0942bdc6c175405930cb12f2b942d`。
- PR CI run `52680296627`：success；Rebuild static V2 pages、英文鏡像及 Validate data and generated pages 均成功。
- Pages Deploy run `52680359343`：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #109 merge 後）：`de6fddcefae0942bdc6c175405930cb12f2b942d`。
- Android 真機驗收仍留待最後集中進行；沒有修改 AAB、versionCode、Billing 或 Play Console。



## 31. 2026-12-30：Phoenix Lights、Canary Islands 及 Rhodes 影像來源鏈補充核實（已部署）

- 本輪起點 main：`b742345708685688c34b8a2ac61036c47016c30b`（PR #110 handover merge）。
- Phoenix Lights `ctx-phoenix-1997-still`：Commons source 欄只有 `1997.3.13VUFO`，taikon 上載，265×155 px，EXIF 1999-01-03；目前無法連回具名目擊者、原始底片或可追溯檔案。保留 uploader PD dedication 記錄，但不把它當成來源證明。
- Canary A/B：找到西班牙空軍解密檔案 expediente 760622 附錄 p.0098。該檔案明確表示其所述照片不屬於 1976-06-22 報告案件，而可能屬更早 1/76；攝影者是未能辨認的外國人，照片副本經酒店及 Heinze 沖印店流轉，底片及客戶身份不明，確切日期／時間／地點亦不明。未能證明 Commons 兩張 2022 年 GreyMan12345 Own work 上載就是該官方檔案照片。
- Rhodes 1947：同期 1947-07-21 第四航空隊／FBI 備忘錄支持照片由 Rhodes 於 7 月 7 日拍攝、7 月 8 日由 Arizona Republic 編輯轉交情報人員；FBI 檔案有兩張放大 exhibits。後續底片交接紀錄與 Rhodes 後來說法未能完全調和，底片現況未知。照片歸屬及刊載紀錄較之前有力，但不等同影像真偽獲證明。
- 修改：`v2/data/media.json`、`v2/data/i18n/en.json`、`docs/IMAGE-SOURCE-RESEARCH.md`、`docs/PROJECT-HANDOVER.md`。沒有下載／替換／刪除圖片，沒有改事件日期、事件事實或 evidence role。
- 首次 PR CI run `52684577349` 因新增 rights note 的 HTML escaped apostrophe 未有對應完整翻譯鍵而失敗；已補上帶 `權利說明：` prefix 的 escaped keys。
- PR #111：https://github.com/fung2222/uap-investigation/pull/111；已 squash merge，merge commit：`e5536282e3d124e2ee745314d7927b29c69530df`。
- PR CI run `52684694525)：success；Rebuild static V2 pages、英文鏡像及 Validate data and generated pages 全部成功。
- Pages Deploy run `52684754764`：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #111 merge 後）：`e5536282e3d124e2ee745314d7927b29c69530df`。
- 尚未完成 Android 真機驗收及獨立 browser／裝置端 live 檢查；不可將 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。



## 32. 2026-12-30：圖片庫權利說明手機版 UX 改善（已部署）

- 本輪起點 main：`aaedda3ed4e58f3be427ea5f5938bc23745246ee`（PR #112 handover merge）。
- 發現手機圖片庫每張 context image 卡片都直接顯示完整 rights note，長篇來源鏈文字令列表過長。
- 將 `v2/tools/build_site.py` 中權利說明改成原生 `details/summary`，預設收合但完整保留全文；點擊「權利說明／來源鏈（展開）」即可查看。
- `v2/assets/css/main.css` 增加 summary 觸控高度、鍵盤 focus-visible、展開／收合符號；更新 asset query version 為 `20261230h`。
- `v2/data/i18n/en.json` 加入 summary 英文翻譯。事件頁的 rights note 不變；沒有縮短或刪除任何權利文字。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`v2/data/i18n/en.json`、`docs/IMAGE-SOURCE-RESEARCH.md`、`docs/PROJECT-HANDOVER.md`。
- PR #113：https://github.com/fung2222/uap-investigation/pull/113；已 squash merge，merge commit：`b9486386ff4a688a360d81e753ed904fcbf36141`。
- PR CI run `52685192719`：success；Rebuild static V2 pages、英文鏡像及 Validate data and generated pages 全部成功。
- Pages Deploy run `52685262336`：success；Build、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #113 merge 後）：`b9486386ff4a688a360d81e753ed904fcbf36141`。
- 尚未完成 Android 真機驗收及獨立 browser／裝置端 live 檢查；不可將 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。

## 33. 2026-12-30：事件頁及圖片庫手機版閱讀優化（本輪）

- 起點 main：`5ac9ffae156a57296888c365436b4811a136d747`（PR #114 handover merge）。
- 本輪集中改善事件頁及圖片庫的手機閱讀體驗，不新增功能、不改事件事實、日期、證據評級、圖片角色或授權判斷。
- 事件頁背景／檔案照片的完整權利說明改用原生 `details/summary`，預設收合但保留完整文字；沿用圖片庫既有英文翻譯鍵「權利說明／來源鏈（展開）」。
- 圖片庫卡片及事件頁背景照片改為優先顯示完整原圖比例，避免固定比例 `object-fit: cover` 裁走歷史照片內容；手機版限制最大顯示高度，減少過長圖片佔屏。
- 整理事件正文行距、標題層級、來源資料換行及權利說明觸控／鍵盤焦點；淺色模式使用現有 theme tokens。
- 更新 `v2/tools/build_site.py` 的 `ASSET_VER` 至 `20261230i`，Service Worker cache version 至 `uap-v2-20261230-event-mobile-ux`。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`docs/PROJECT-HANDOVER.md`。
- PR #115：https://github.com/fung2222/uap-investigation/pull/115；已 squash merge，merge commit：`ba8b4a67b89ffa405b0ae38879bc8229766b01e9`。
- PR CI run `52686226775`：success；`validate-v2` 的 Rebuild static V2 pages 及 Validate data and generated pages 均成功。
- Pages Deploy run `52686346219`：success；Build generated V2 pages、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #115 merge 後）：`ba8b4a67b89ffa405b0ae38879bc8229766b01e9`；本次後續 handover 文件更新會另以 PR 提交，不為 handover PR 自身再開循環更新。
- Android 真機、窄螢幕及深／淺色模式目視驗收仍未完成，留待最後集中進行；不可把 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。

## 34. 2026-12-30：事件頁證據、官方結果及來源清單閱讀優化（本輪）

- 起點 main：`2ebd59a7e636abf02926926a0eb990141a36ec3a`（PR #116 handover merge）。
- 本輪只調整事件頁資訊層次及閱讀排版，不改事件事實、官方調查文字、證據評級／依據、未確認事項、來源紀錄或引用 URL。
- 官方調查結果改為獨立重點區塊，清楚區分官方公開紀錄與本站編輯分析；沒有官方結論的事件仍明確顯示未有公開官方報告結論。
- 證據評級依據獨立分行顯示，保留「本站評估、不是官方分級」提示及方法論連結。
- 來源清單改為分明的卡片式層次：來源標題、連結狀態、發布者／類型／日期／檢查日期及來源備註分開排版；原始網址、存檔版本及相關文件連結全部保留。
- 調整事件正文段落行距、標題間距、列表閱讀節奏及手機卡片內距；沿用現有 theme tokens，支援深／淺色。
- 更新 `v2/tools/build_site.py` 的 `ASSET_VER` 至 `20261230j`，Service Worker cache version 至 `uap-v2-20261230-case-reading-ux`。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`docs/PROJECT-HANDOVER.md`。
- PR #117：https://github.com/fung2222/uap-investigation/pull/117；已 squash merge，merge commit：`277269779b72c8fe8598789aec9e36a3c5df4342`。
- PR CI run `52687287572`：success；`validate-v2` 的 Rebuild static V2 pages 及 Validate data and generated pages 均成功。
- Pages Deploy run `52687348733`：success；Build generated V2 pages、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #117 merge 後）：`277269779b72c8fe8598789aec9e36a3c5df4342`；本次 handover 文件更新會另以 PR 提交。
- Android 真機、窄螢幕及深／淺色模式目視驗收仍未完成，留待最後集中進行；不可把 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。

## 35. 2026-12-30：官方文件庫閱讀體驗及來源分類優化（已部署）

- 本輪起點 main：`fcb8f18f9291d7a32a1ebad510b7e629a1bb3f6a`（PR #118 handover merge）。
- 集中改善 `v2/documents/index.html` 由 `v2/tools/build_site.py` 生成的官方文件索引閱讀體驗。
- 文件卡片將發布機構獨立顯示，並清楚分開文件類型、來源類別、發布日期及最後檢查日期；來源類別按既有 `sources.json` 的 `source_type` 顯示官方報告、官方聲明、官方網頁、國會紀錄、檔案館及參考資料。
- 文件摘要及詳細資料增加行距和資訊分組；版本、頁數、塗黑狀態、版權狀態及限制使用響應式資料格；相關事件、備註及原始／存檔來源連結改善手機觸控與換行。
- 深／淺色模式沿用現有 theme tokens；沒有改動文件資料、摘要、發布者、日期、文件類型、來源類別、來源狀態、URL 或版權判斷。
- 更新 `v2/tools/build_site.py` 的 `ASSET_VER` 至 `20261230k`，Service Worker cache version 至 `uap-v2-20261230-document-library-ux`。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`docs/PROJECT-HANDOVER.md`。
- PR #119：https://github.com/fung2222/uap-investigation/pull/119；已 squash merge，merge commit：`dd01f3a1d284f7f57b7cfd435f80db02e7d902c5`。
- PR CI run `52691165226`（workflow run #155）：success；`validate-v2` 的 Rebuild static V2 pages 及 Validate data and generated pages 均成功。
- Pages Deploy run `52691229631`（workflow run #143）：success；Build generated UAP Intelligence V2 pages、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #119 merge 後）：`dd01f3a1d284f7f57b7cfd435f80db02e7d902c5`。本次 handover 文件更新會另以獨立 PR 提交，不為 handover PR 自身再開循環更新。
- Android 真機、窄螢幕及深／淺色模式目視驗收仍未完成，留待最後集中進行；不可把 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。

## 36. 2026-12-30：研究方法、來源索引及全站搜尋閱讀體驗優化（已部署）

- 本輪起點 main：`c9f336042497980615c5a126440fdb82b13f8d65`（PR #120 handover merge）。
- 研究方法頁：為章節標題增加清晰分隔，調整正文行距、清單縮排及提示區塊間距，改善長篇閱讀；沒有更改任何研究文字或事實。
- 來源索引：每項來源以卡片分層顯示標題、連結狀態、來源類別、發布者、日期及檢查日期；事件與文件引用另行分隔；長標題和網址可換行。來源類別仍由既有 `sources.json` source_type 提供。
- 全站搜尋：改善結果卡片資訊層次、摘要行距、hover／keyboard focus 狀態及手機篩選 chip 觸控高度；沒有改搜尋索引資料、搜尋條件或結果內容。
- 更新 `v2/tools/build_site.py` 的 `ASSET_VER` 至 `20261230l`，Service Worker cache version 至 `uap-v2-20261230-research-sources-search-ux`。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`docs/PROJECT-HANDOVER.md`。
- PR #121：https://github.com/fung2222/uap-investigation/pull/121；已 squash merge，merge commit：`b24121e48cae76433dd133158a7deb3dcfd741b3`。
- PR CI run `52692716916`（workflow run #160）：success；Rebuild static V2 pages、英文鏡像及 Validate data and generated pages 全部成功。
- CI 修正紀錄：首次 run #157 因英文翻譯檢查把「檢查日期」與日期值視為同一字串而失敗；run #158 修正該標籤後，資料驗證發現來源索引 item class hook 不可更名；保留 validator 需要的 `src-index-item` class 並以 data attribute 提供來源類別樣式，最終 run #160 全部成功。
- Pages Deploy run `52692815668`（workflow run #145）：success；Build generated UAP Intelligence V2 pages、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功。
- 最新已知 main HEAD（PR #121 merge 後）：`b24121e48cae76433dd133158a7deb3dcfd741b3`。本次 handover 更新會另以獨立 PR 提交，不為 handover PR 自身再開循環更新。
- Android 真機、窄螢幕及深／淺色模式目視驗收仍未完成，留待最後集中進行；不可把 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。



## 37. 2026-12-30：事件索引、時間線及事件地圖響應式體驗優化（PR #123 已合併；Deploy 成功）

- 本輪起點：main branch（以 PR #122 handover merge 後遠端 main 為準）。
- 事件資料庫：整理篩選工具列的容器層次、欄位收縮及手機版篩選 chip 橫向捲動；改善卡片標題／摘要換行及 metadata 行距。沒有改變搜尋、排序、篩選邏輯或事件資料。
- 時間線：改善年份欄與內容欄比例、長標題換行、事件／文件標籤排列及手機版節奏；保留原本日期、摘要、事件和文件連結。
- 事件地圖：改善地圖清單桌面雙欄及手機單欄排列、長地名換行、位置文字對齊；地圖座標、事件標記、資料來源和位置精度聲明不變。
- 小螢幕篩選 chip 保留水平捲動，沒有隱藏選項；加入 reduced-motion 規則。
- 更新 `v2/tools/build_site.py` 的 `ASSET_VER` 至 `20261230m`，Service Worker cache version 至 `uap-v2-20261230-archive-timeline-map-ux`。
- 修改檔案：`v2/assets/css/main.css`、`v2/tools/build_site.py`、`docs/PROJECT-HANDOVER.md`。
- 本輪只作呈現層改善；沒有更改事件事實、日期、證據評級、座標、來源 URL、文件內容、圖片角色或授權判斷。
- PR #123 已 squash merge；CI run #162（run ID `52694424484`）成功；merge commit `89661bbbc24e75a87b47084a461f26b7dc021e25`。Pages Deploy run #147（run ID `52695205130`）成功。
- Android 真機、窄螢幕及深／淺色模式目視驗收仍留待最後集中進行；不可把 CI／Deploy success 說成真機測試完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 38. 2026-12-30：首頁手機閱讀層次及互動可用性改善（PR #125 已合併；CI／Deploy 成功）

- 本輪起點：main HEAD `49098eb6633c85b95dcc5c1c18ad8ca05265ff1d`（PR #124 合併後）。
- 首頁影像卡片：手機版重新顯示精簡描述及來源／署名資訊，避免只剩標題；長文字安全換行，維持原有圖片及角色標籤。
- 首頁主視覺：標籤可自然換行，窄屏標題及 CTA 按鈕不互相擠壓；最窄屏幕的按鈕改為全寬排列。
- 探索入口：改善卡片最小觸控高度、內容換行及間距；統一首頁影像卡、官方影片卡和探索入口的鍵盤 focus-visible 狀態。
- 影像卡加入輕微 hover 縮放，並尊重 reduced-motion；沒有新增 JS 或改動互動邏輯。
- 更新 `v2/tools/build_site.py` 的 `ASSET_VER` 至 `20261230n`，Service Worker cache version 至 `uap-v2-20261230-homepage-responsive-hierarchy`。
- 修改檔案：`v2/assets/css/main.css`、`v2/tools/build_site.py`、`docs/PROJECT-HANDOVER.md`。
- 純 CSS／靜態資產快取版本及交接紀錄更新；沒有更改 UAP 事件事實、日期、證據評級、座標、來源 URL、圖片角色或授權判斷。
- PR #124 已 squash merge；CI run #163（run ID `52695245531`）成功；merge commit `49098eb6633c85b95dcc5c1c18ad8ca05265ff1d`；Pages Deploy run #148（run ID `52696943220`）成功。
- 本輪 CI、Deploy 尚待本 PR 執行；Android 真機、窄螢幕及深／淺色模式目視驗收仍留待最後集中進行。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 39. 2026-12-30：首頁訊號控制台減密度及內容擴充方向（PR #126 已合併；CI／Deploy 成功）

- 本輪起點 main HEAD `84c4e8711ba5ccee1225b6f6aece6266cc2d602b`（PR #125 合併及 Pages Deploy #149 成功後）。
- 控制台視覺：降低背景網格及雷達動畫干擾；移除主視覺下重複的事件／文件／來源統計，避免與下方分類卡重複。
- 導航層級：首頁主要入口收斂為事件檔案、UFO 影像、影片檔案、解密文件四項；時間線、事件地圖、飛行器形態、研究方法改為較輕量的「更多工具」文字導覽。
- 分析面板：可信度分佈、年代分佈、世界地圖及最新文件改放原生收合面板，預設收起；有需要的讀者仍可展開查看。
- 操作保留：搜尋、故事首頁入口及隨機探索事件功能仍保留；沒有更改隨機事件 JS 行為。
- 內容方向已記錄於 `docs/CONTENT-EXPANSION-ROADMAP.md`：大型歷史 UAP 案例、不同外觀 UAP 影像圖鑑、解密計劃／爭議研究三條內容線；官方未確認不作為排除條件，但必須分清事件紀錄、影像來源、物體解釋及推測主張。
- 特別注意：Roswell、Black Knight Satellite、Stargate、Manhattan Project、中國太空計劃及月球秘密計劃等主題必須逐項核對。Stargate、Manhattan Project 等真實歷史計劃的存在，不等於 UFO 關聯已被證實；中國公開太空計劃與所謂秘密計劃亦須分開。
- 本輪只改控制台呈現、導航層級及內容策展文件；沒有新增未核實事件、圖片或影片，沒有更改現有事件事實、日期、證據評級、座標、來源 URL、圖片角色或授權判斷。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`docs/PROJECT-HANDOVER.md`、新增 `docs/CONTENT-EXPANSION-ROADMAP.md`。
- PR #126：https://github.com/fung2222/uap-investigation/pull/126；已 squash merge，CI run #166（run ID `52705467848`）success，merge commit `694cd0b6cdd98e47474f8e8623d8095da2253578`；Pages Deploy run #150（run ID `52705542798`）success。
- 初步內容盤點：現有 Roswell 已是 `UAP-008`（status `explained`，evidence_level `E3`），目前只掛有一張美國空軍報告中的高空氣球假人文件照片，並非 1947 現場殘骸影像；來源仍需補強至同期新聞、GAO／USAF 原始報告及 NARA 檔案。不可因為事件廣為人知就把官方結論或民間外星解釋當成唯一敘述。
- Black Knight Satellite 尚未見於現有 42 個事件記錄；初步找到 NASA Gateway 的 STS088-724-65 原始照片紀錄（1998-12-11，NASA 將特徵標示為 SPACE DEBRIS），以及 NASA STS-88 任務資料記載多項外部物件／trunnion cover 曾飄離。應建立獨立「民間主張／太空傳說」檔案，而非當成已證實的古老衛星或 UAP 事件。NASA 原始記錄：https://eol.jsc.nasa.gov/scripts/sseop/photo.pl?frame=65&mission=STS088&roll=724；任務頁：https://www.nasa.gov/mission/sts-88/。
- Roswell 初步資料參考：NARA UFO 指引 https://www.archives.gov/research/military/air-force/ufos；GAO 報告 https://www.govinfo.gov/content/pkg/GAOREPORTS-NSIAD-95-187/html/GAOREPORTS-NSIAD-95-187.htm；NARA 對 Roswell 報告的館藏說明 https://unwritten-record.blogs.archives.gov/2014/07/07/the-roswell-reports-what-crashed-in-the-desert/。
- Android 真機、窄螢幕及深／淺色目視驗收仍留待最後集中進行。
- 不涉及 AAB、versionCode、Billing 或 Play Console。

## 40. 2026-12-30：Roswell 檔案補強、Black Knight 爭議主張專題及首頁標題排版修正

### 本輪內容目標
- Roswell 保留既有事件 ID `UAP-008`，不重複新增事件；擴充 1947 年新聞聲明／改口、GAO 檔案搜尋、Project Mogul、1997 年空軍報告及民間主張之間的區分。
- Black Knight Satellite 以獨立「民間主張／爭議敘事」頁面呈現，不加入 `events.json` 作為已確認 UAP 事件。
- 修正首頁主標題「探索公開 UAP 紀錄」被切成兩行的問題，保留 UAP 前空格並使用單行響應式字級。

### 內容及來源
- Roswell `UAP-008` 新增 GAO/NSIAD-95-187、USAF Roswell Report、NARA 1947 新聞聲明背景文章等來源；補充 GAO 對部分基地行政／訊息檔案已銷毀的記錄，但不將其直接解讀為蓄意掩蓋。
- Roswell 的「已解釋」狀態只表示官方 Project Mogul 解釋有公開報告支持；外星飛船／遺體主張仍標為未獲公開獨立證實。
- 新增 `claims/black-knight-satellite.html`：使用 NASA STS088-724-65 原始照片目錄及 NASA STS-88 任務頁；清楚指出 NASA 目錄標示 SPACE DEBRIS，任務資料記錄 trunnion pin cover 曾飄離。照片物件與該隔熱蓋的對應屬研究者解釋，不冒充 NASA 目錄的直接鑑定。
- NASA 圖片採外連原始高解像度檔案，不下載至 repo；頁面提供 NASA 來源目錄及署名資訊。

### 首頁排版修正
- `build_site.py` 主標題改為單一文字節點「探索公開 UAP 紀錄」，不再以 span 將 UAP 拆成獨立區塊。
- CSS 取消舊有 12ch 寬度限制，使用 nowrap 及手機響應式字級，避免文字上下斷行或溢出。
- 首頁「更多工具」加入 Black Knight 爭議主張專題連結。

### 修改檔案
- `v2/tools/build_site.py`
- `v2/assets/css/main.css`
- `v2/data/events.json`
- `v2/data/sources.json`
- `v2/data/i18n/en.json`（新增 Roswell／Black Knight 英文翻譯）
- `v2/tools/build_en.py`（Roswell 摘要變體英文 fallback）
- `docs/PROJECT-HANDOVER.md`

### Git／CI／部署
- Branch：`content/roswell-black-knight-console-title-2026-12-30`。
- PR #128：https://github.com/fung2222/uap-investigation/pull/128；已 squash merge，merge commit：`0ba2d888929d72f5feda71903ae0d81130271986`。
- 最終 PR CI run `52707340820`：success（Rebuild static V2 pages + Validate data and generated pages）。前五次 CI 因新增內容缺少英文翻譯而失敗；補齊翻譯及 Roswell 摘要變體處理後通過。
- Pages Deploy run `52707420305`：success（Build generated pages、Setup Pages、Upload artifact、Deploy to GitHub Pages 全部成功）。
- 本輪最新 main HEAD：`0ba2d888929d72f5feda71903ae0d81130271986`。
- Android 真機及窄螢幕目視驗收仍留待最後集中進行。

### 下一步
1. 執行靜態頁 rebuild 及 validator，確認 Black Knight 頁面進入 sitemap，Roswell 新增來源均可解析。
2. CI 成功後合併並確認 Pages Deploy 成功。
3. 下一輪繼續研究 Rendlesham、Westall、Ariel School、Belgian Wave、Tehran、Shag Harbour、Colares、Varginha 等案例；另外批次整理 UFO 外觀圖鑑及解密計劃／爭議研究。
4. Android 真機、窄螢幕、深／淺色模式目視驗收集中最後完成。


## 41. 2026-12-30：首頁標題單行顯示及快取版本保險修正

- 起點 main HEAD：`db3e3b1f7b148df8b2567f76d39b4aeded53f5fa`（PR #128 及其 handover commit 後）。
- 使用者回報首頁「探索公開 UAP 紀錄」仍顯示成上下兩行；檢查發現原始標題已有空格，CSS 亦曾加入 nowrap，但手機實際顯示仍未達使用者要求。
- 本輪加強修正：在「公開」與「UAP」之間使用不換行空格（`&nbsp;`），標題維持單一文字節點；CSS 明確設定單行、不限制標題寬度，並將窄螢幕字級下調至可在常見手機寬度容納的範圍。
- 更新 `ASSET_VER` 至 `20261230p`，確保 HTML 引用新的 CSS URL，降低舊樣式快取造成顯示不一致的機會。
- 修改檔案：`v2/tools/build_site.py`、`v2/assets/css/main.css`、`docs/PROJECT-HANDOVER.md`。
- Branch：`fix/console-title-nobreak-cache-2026-12-30`；本輪 PR／CI／Deploy 狀態待完成後補記。
- CI 首次執行 run #175 因將標題改成 HTML `&nbsp;` 寫法，導致英文翻譯檢查把整段視為新字串而失敗；改回正常空格（由 `white-space: nowrap` 負責不換行），並為完整標題補上英文對應 `Explore public UAP records`。
- 驗收限制：CSS 及生成來源可靜態核對；仍需在 Android 真機確認不同寬度及已安裝 PWA 的實際顯示。若舊頁面仍存在，先重新載入網站；本輪會更新資產版本及 Service Worker cache key。
- 不修改事件資料、證據評級、來源或媒體權利；不涉及 AAB、versionCode、Billing 或 Play Console。


## 42. 2026-12-30：Rendlesham 與 Westall 同期／檔案來源補強（本輪 PR）

### 目的
- 以可追溯的國家檔案館、州立圖書館及地方歷史資料，補強兩個已存在的事件條目；不重複建立事件，也不升級成外星飛行器已證實。
- 將事件曾被記錄、目擊者實際描述、官方行政立場及成因判斷分開。

### Rendlesham Forest（UAP-010）
- 新增英國國家檔案館 UFO reports 官方整理頁、DEFE 24/1948/1 Discovery 目錄及英國上議院 2001-10-16 Hansard 原始答覆。
- 條目補充 Halt 備忘錄的性質、國家檔案館對館藏事件記錄數量的說明、英國國防部「沒有國防意義／沒有國家安全威脅」的立場。
- 明確說明行政評估不是物體身份鑑定；雷達記錄、目擊者描述、輻射及地面痕跡主張分開處理。
- 改用 2001-10-16 英國上議院 Hansard 原始答覆頁，已核對內容：MoD 所持唯一 USAF 資料是 Halt 1981-01-13 備忘錄；當時 MoD 檔案沒有異常雷達回波證據。

### Westall（UAP-018）
- 新增 State Library Victoria 對 1966 年《Dandenong Journal》同期報道的整理、Kingston Local History 的地方歷史研究，以及 James E. McDonald 1967 年訪談錄音索引。
- 補充 1966-04-14 及 1966-04-21 報紙線索、當晚 Channel Nine 採訪片段後來未能尋回、民間調查照片／筆記未能找到等來源限制。
- 明確標示師生目擊及同期報紙並不能確認物體身份；Moorabbin 附近航空活動、氣球／飛機等僅列為待檢驗可能性。

### 修改檔案
- `v2/data/events.json`：更新 UAP-010、UAP-018 的 facts、timeline、sources、official_findings、open_questions、alternative_explanations、editorial_analysis、last_verified 及 evidence_basis。
- `v2/data/sources.json`：新增 6 項來源記錄。
- `v2/data/i18n/en.json`：新增來源標題／發布者／備註翻譯，供英文鏡像使用。
- `docs/PROJECT-HANDOVER.md`：新增本節。

### 來源核查
- UK National Archives：`https://www.nationalarchives.gov.uk/explore-the-collection/explore-by-time-period/postwar/ufo-reports/`
- DEFE 24/1948/1：`https://discovery.nationalarchives.gov.uk/details/r/C10342055`
- State Library Victoria：`https://blogs.slv.vic.gov.au/our-stories/strange-lights-in-the-sky-the-westall-ufo-event-1966/`
- Kingston Local History：`https://localhistory.kingston.vic.gov.au/articles/528`
- James McDonald interview index：`https://www.ufor.asn.au/wp-content/uploads/2017/03/Summaries-of-James-E-McDonald%E2%80%99s-1967-Australian-UFO-Witnesses-Audio-Recordings.pdf`

### 驗收及限制
- 目前是來源及事件文字補強，不新增任何未核實影像、不下載第三方圖片、不改媒體授權。
- 新增來源只代表有可查閱的原始／歷史資料線索；Westall 沒有官方結論，Rendlesham 的國防部立場亦不是對物體身份的確認。
- 首次 CI run `52711676108` 因兩條自動生成的摘要卡片截短字串缺少對應英文翻譯而失敗；第一次補翻譯時使用 JavaScript UTF-16 字串截取，與 Python 的 Unicode code-point `[:150]` 在邊界字元上不同；已改用逐 code point 截取，補上與建置器完全一致的兩條摘要翻譯，並保留完整摘要翻譯。
- 同時將 `v2/data/sources.json` 的 JSON 縮排恢復與 main 原格式一致，避免整份來源庫出現無意義格式差異；實際新增來源內容不變。
- 修正後 CI 及 Pages Deploy 待重新執行；Android 真機、窄螢幕及深／淺色目視驗收仍集中最後進行。
- **PR #131** 已 squash merge：<https://github.com/fung2222/uap-investigation/pull/131>；merge commit：`4a1273658e13edd46f46a8677f5b57e6aec059ec`。
- 最終 CI run #191（workflow run `52712840876`，job `163139078607`）：success，`validate-v2` 通過（靜態 V2 重建及資料／生成頁驗證）。
- GitHub Pages Deploy #155（run ID `52712930312`）：success。
- 本輪最新 main HEAD：`4a1273658e13edd46f46a8677f5b57e6aec059ec`。
- PR 期間修正兩輪英文鏡像缺漏：摘要卡片使用 Python code-point 截取；補充 Westall 更新分析及英國上議院 Hansard metadata／備註翻譯；來源 JSON 縮排恢復既有格式，避免無意義 diff。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 43. 2026-12-30：PR #131 合併及內容補強驗收紀錄

- PR #131：https://github.com/fung2222/uap-investigation/pull/131，標題 `Expand Rendlesham and Westall archival case records`，已 squash merge。
- Merge commit：`4a1273658e13edd46f46a8677f5b57e6aec059ec`；main 起點：`0aa3d231c238e2c19da860166d9d24082c70f0d0`。
- 最終 CI run `52712840876`：success；`Rebuild static V2 pages` 及 `Validate data and generated pages` 均成功。早期失敗原因已修正：英文鏡像對新摘要／生成文字節點缺少翻譯、Hansard 來源狀態欄位為 null、Westall 文字觸發禁止用語檢查。
- `v2/data/sources.json` 最終只新增 6 項來源（78 行新增，沒有整份檔案重新排序／重排）：UK National Archives 整理頁、DEFE 24/1948/1 目錄、2001-10-16 House of Lords Hansard 原始答覆、State Library Victoria、Kingston Local History、James E. McDonald 訪談錄音索引。
- Hansard 來源已改為 2001-10-16 原始答覆頁；可核對 MoD 所持唯一 USAF 資料為 Halt 1981-01-13 備忘錄，且當時 MoD 檔案沒有異常雷達回波證據。不要把這點擴寫為「所有目擊均已解釋」。
- Westall 仍標示 witness claim / E2；沒有原始飛行器影像或官方結論。同期報紙及地方歷史資料只支持事件曾被報道、調查及多人作出目擊陳述。
- `v2/tools/build_en.py` 增加 Rendlesham、Westall 摘要及 Westall editorial 摘要的穩健英文 fallback，避免生成頁摘要截斷後造成翻譯字典精確比對失敗。
- Pages Deploy run `52712930312`：success（正式內容更新已部署）。
- 不新增或下載第三方歷史照片；未修改 AAB、versionCode、Billing 或 Play Console。
- 文件 handover PR #132 亦已合併；其 Pages Deploy run `52713070053`：success。
- 下一步：進入 Belgian UFO Wave、Tehran 1976、Colares／Operation Prato 的原始檔案補強。Android 真機／窄螢幕／深淺色目視驗收仍留待最後集中進行。


## 44. 2026-12-30：Belgian UFO Wave 與 Tehran 1976 檔案補強（本輪 PR）

### 目的
- 新增兩個具備可追溯政府檔案線索的歷史案例，不把軍方報告或雷達紀錄等同於外星飛行器證明。

### Belgian UFO Wave（UAP-043）
- 新增 1989–1990 比利時目擊浪潮及 1990-03-30 F-16 出動個案。
- 主要來源為 UK National Archives 解密文件導覽及 DEFE 24/1970 掃描副本；該檔案第 86–87 頁包含比利時空軍 1993 年官方說明。
- 另列 Lambrechts 報告網上翻譯／轉錄版本，但明確標示並非官方原件掃描。
- 條目區分目視報告、地面雷達、F-16 雷達接觸及事後分析；官方文件對雷達觀察的描述並非完全一致，沒有公開身份鑑定。

### Tehran 1976（UAP-044）
- 新增 1976-09-18 至 19 日德黑蘭居民及伊朗空軍 F-4 機組報告。
- 主要來源為 DIA FOIA 閱覽室的 Wayback 存檔電報副本，另列 NSA FOIA 文件包中相關傳閱及 DIA 情報評估表副本。
- 明確指出電報記錄的是居民／軍方報告及來源鏈，不是原始雷達數據；DIA 內部評估表的可靠性／情報價值評級亦不等於獨立證實外星來源。

### 修改檔案
- `v2/data/events.json`：新增 UAP-043、UAP-044。
- `v2/data/sources.json`：新增 6 項來源記錄。
- `v2/data/i18n/en.json`：新增兩宗案例及來源 metadata 的英文翻譯。
- `docs/PROJECT-HANDOVER.md`：新增本節。

### 媒體與限制
- 本輪沒有新增、下載或嵌入任何第三方歷史照片／影片。
- 兩宗事件均標示 unresolved / E2；政府文件證明報告及調查往來存在，不代表物體身份已確認。
- 首次 CI run `52714049783` 顯示 23 條英文鏡像缺漏，主要是新增事件數量後首頁／地圖動態文字、事件時間線項目及兩條 Open Graph 摘要；本次補齊對應翻譯，並在 `build_en.py` 加入兩宗摘要的穩定前綴 fallback。
- 第二次 CI run `52714254715` 已通過英文頁面重建，但資料驗證指出 6 項來源備註的英文值仍混有中文；本次補上完整英文備註翻譯後重新驗證。
- Android 真機、窄螢幕及深／淺色模式目視驗收仍留待最後集中做；不涉及 AAB、versionCode、Billing 或 Play Console。


## 45. 2026-12-30：Belgian UFO Wave 與 Tehran 1976 部署驗收

- PR #135：https://github.com/fung2222/uap-investigation/pull/135，標題 `Add Belgian UFO wave and Tehran 1976 archival case records`，已 squash merge。
- Merge commit：`da8d4ccd4414e52ce5e658b723c2c08da289e80b`。
- 最終 CI run #200（workflow run `52714396918`）：success；V2 靜態頁重建及資料／生成頁驗證通過。早期 CI 失敗原因已修正：動態首頁／地圖事件數量文字、事件時間線項目、Open Graph 摘要及 6 項來源備註英文翻譯。
- GitHub Pages Deploy #159（run ID `52714469064`）：success；Build、Upload artifact、Deploy to GitHub Pages 全部成功。
- 新增 UAP-043 Belgian UFO Wave、UAP-044 Tehran F-4 reports；事件總數由 42 增至 44。兩案均為 unresolved / E2，沒有宣稱外星飛行器已獲證實。
- 本輪新增 6 項來源，沒有新增或下載第三方照片／影片；英文鏡像增加兩宗摘要的穩定 fallback。
- 不涉及 AAB、versionCode、Billing 或 Play Console。Android 真機、窄螢幕、深／淺色模式仍留待最後集中驗收。

## 44. 2026-12-30：Belgian UFO Wave、Tehran 1976、Colares／Operation Prato 新增檔案（已合併及部署）

- 工作分支：`content/belgian-tehran-colares-archive-cases-2026-12-30`；新增 UAP-043 至 UAP-045 三份事件檔案及 8 項來源。
- Belgian UFO Wave：英國國家檔案館研究指南列出 DEFE 24/1960、DEFE 24/1970 等檔案；DEFE 24/1970 的比利時空軍回覆副本確認 1990-03-30 兩架 F-16 出動，並稱沒有敵意活動。Lambrechts 報告只作翻譯／轉錄參考，不能當成原始官方掃描或完整雷達數據。
- Tehran 1976：DIA FOIA 閱覽室公開 1976-09-23 美國駐德黑蘭國防武官電報，記錄居民通報、伊朗 F-4 出動及機組人員所述設備異常。這是官方情報電報對當時報告的轉述，不等於 DIA 確認外星飛行器。
- Colares／Operation Prato：巴西國家檔案館 SIAN 保存 1977 任務報告及 1977–1978 年 130 項觀測登記；巴西政府 2017 年刊物明確提醒，相關官方文件沒有宣稱外星起源。
- 三案均標示 unresolved / E2；只記錄有官方文件的事件報告／調查，不將異常現象、目擊者主張或傷害因果關係提升為已證實結論。
- 本輪不新增圖片、不下載第三方媒體；來源及影像授權仍需另行審核。英文 i18n 已同步補齊新檔案與來源說明。
- CI run `52714451193` 首次失敗，44 條缺漏主要來自動態摘要、來源 metadata、時間線前綴及首頁統計；已加入 `build_en.py` 的動態翻譯處理和對照字串。
- 第二次 CI run `52714734255` 已將缺漏減至 4 條：事件列表 noscript 文字、Belgian 個案頁 title、網站 description 及日期 metadata；本次補齊這 4 條。第三次 CI 待最新分支 head 執行。
- 第三次 CI run `52715336831`：英文頁面生成成功（65 頁），資料驗證讀取 `events=45 sources=184 documents=103 videos=18 images=4`，只剩 `gallery/images.html` 一條授權 metadata 的「公共領域／檢查日期」翻譯未處理；已在 `build_en.py` 增加對應轉換，待重新驗證。
- Android 真機目視仍留待最後集中驗收。

## 46. 2026-12-30：PR #136 三宗歷史個案部署驗收

- PR #136：https://github.com/fung2222/uap-investigation/pull/136，標題 `Add Belgian, Tehran and Colares archival case dossiers`，已 squash merge。
- Merge commit：`c263f80402c1cfc108f39c5a9e324f935a89c319`；Deploy workflow run #161（ID `52715590463`）：success。
- 最終 CI run #208（ID `52715446696`）：success；`build_site.py` 生成 64 個繁體中文頁面，`build_en.py` 成功生成 65 個英文頁面；資料驗證讀取 events=45、sources=184、documents=103、videos=18、images=4，內部引用 7,812 項，全部通過。
- 新增 UAP-043 Belgian UFO wave / F-16 scramble、UAP-044 Tehran 1976、UAP-045 Colares / Operation Prato。事件總數由 42 增至 45，來源總數由 176 增至 184。
- 新增 8 項來源：英國國家檔案館研究指南、DEFE 24/1970 比利時空軍回覆副本、Lambrechts 報告英譯副本、DIA FOIA 原始電報及 1996 回覆、巴西國家檔案館 Operation Prato 任務報告與 130 項觀測登記、巴西政府 2017 官方刊物。
- 三宗個案均標示 unresolved / E2。Belgian 報告翻譯副本不冒充官方原件；Tehran DIA 電報定位為當時情報摘要，不是原始雷達數據；Colares 居民傷害與光源的因果關係未被官方檔案獨立證實。
- 英文生成器新增動態摘要、來源 metadata、時間線及影像授權標籤翻譯處理；修正時保留 main 原有翻譯及並行合併的其他內容。
- 本輪沒有新增、下載或嵌入第三方歷史照片／影片；媒體來源與授權仍需獨立審核。
- 下一步建議：補強 Ariel School 1994 及 Shag Harbour 1967 的同期新聞、政府／警務檔案及原始訪談來源；繼續維持事件曾被報告、目擊者說法、現象身份三者分開。
- PR #140：https://github.com/fung2222/uap-investigation/pull/140，已 squash merge；merge commit `f13a39bcabdae54128e101d092afe0fdd4e4fe0c`。GitHub Pages Deploy #164（run ID `52717989385`）：success。
- 本輪未修改影像／影片資料，未下載第三方媒體；BBC 影片僅連至第三方轉錄索引，沒有聲稱原始母帶可自由轉載。
- Android 真機、窄螢幕、深／淺色模式目視驗收仍留待最後集中做；不涉及 AAB、versionCode、Billing 或 Play Console。

## 47. 2026-12-30：Ariel School 新增及 Shag Harbour 檔案升級（已合併及部署）

- 工作分支：`content/ariel-shag-harbour-archival-review-2026-12-30`；基於 main `d94229fc3000a33a7f541d22eea524db7747c699`。
- 新增 UAP-046 Ariel School / Ruwa 1994，分類 `witness_claim`、E2。整理 1994-09-16 學生報告、Cynthia Hind 1994 年 12 月 MUFON 早期書面記述、BBC 1994-09-19 訪問及 1994-09-20 Hind／Hofer 到校訪問。明確將 Hind 的 62 人及三個銀色球體說法歸屬她的同期記錄，不能當成獨立統計或物體識別。
- Ariel 時間線明確分開 1994-09-14 南部非洲火流星／火箭體再入與 1994-09-16 校園目擊；加入批判性二手研究及訪談方法限制，不以遠處人物／木偶假說當成已證實答案。
- 重寫既有 UAP-022 Shag Harbour，移除 Wikipedia 作主要來源，改用加拿大首席科學顧問辦公室 2025 Sky Canada Project 報告及 Library and Archives Canada 專題研究清單。清楚指出 Sky Canada 是 UAP 通報制度研究，不是對 1967 事件重新進行的物理調查。
- 新增 7 項來源，events 預期 46、sources 預期 190；沒有新增、下載或嵌入第三方照片／影片。BBC 影像連結只是第三方轉錄索引，原始母帶未在本專案直接觀看，版權未獲授權。
- 英文 i18n 已同步加入事件內容、來源備註及 46 宗動態統計；`build_en.py` 新增兩宗動態摘要與地圖座標數量、首頁個案數的英文處理。首次 CI #211 因 8 條翻譯缺漏失敗；CI #212 已修正動態摘要／統計及基本欄位；CI #213 的資料生成通過但 JSON-LD 仍有 Shag Harbour 中文欄位；補齊事件 title、summary、status_note、location 與官方結論後，CI #214（run ID `52717872170`）success。
- Android 真機、窄螢幕、深／淺色模式目視驗收仍留待最後集中做；不涉及 AAB、versionCode、Billing 或 Play Console。


## 48. 2026-12-30：JAL 1628 與 Varginha 個案新增（已合併及部署）

- 工作分支：`content/jal1628-varginha-case-dossiers-2026-12-30`；基於 main `feaf8390d725485e751b68e74ffb6dc797d5e081`。
- 新增 UAP-047 JAL 1628（1986）及 UAP-048 Varginha（1996），事件總數預期由 46 增至 48。
- JAL 1628：以 FAA 1987 年調查文件包、通訊逐字稿及 Anchorage ARTCC 監督員陳述為主要來源。頁面指出 FAA 未能確認有未申報飛機，亦未識別機組所見物體；不將模擬雷達圖當成已確認外星目標。
- Varginha：以巴西最高軍事法院／軍事檢察機關公開的 Autos Findos 908 卷宗 PDF 為主要官方來源。清楚說明該調查否定軍方及相關機構參與所稱外星生物捕獲，但文件範圍並非對所有居民目擊作全面科學鑑定；沒有可獨立檢驗的生物或現場物證。
- 新增 5 項來源記錄；英文 i18n 同步新增個案、時間線、來源說明及摘要翻譯。
- 沒有新增、下載或嵌入第三方照片／影片；不涉及 AAB、versionCode、Billing 或 Play Console。
- CI #219（run ID `52722612517`）success，完成資料結構、繁體中文頁面生成及英文頁面翻譯驗證；首次 CI #217 因 18 項翻譯缺漏失敗，#218 收斂至 4 項動態摘要缺漏，已補齊英文翻譯及 build_en.py 對截短摘要的處理後通過。
- PR #142 已 squash merge；merge commit `83b25a902408b75857b15df0928cd51f7e43fff0`。GitHub Pages Deploy #166（run ID `52722684711`）success；部署建置及 Pages 發佈步驟均完成。
- 合併後正式資料總數：48 個事件、195 項來源。沒有新增、下載或嵌入第三方照片／影片；不涉及 AAB、versionCode、Billing 或 Play Console。
- Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做。


## 49. 2026-12-30：Phoenix Lights 同期來源補強及時序拆分（已合併及部署）

- 工作分支：`content/phoenix-lights-source-review-2026-12-30`；基於目前 main（PR #143 handover merge commit `2381c21e1d043c9e5b268e8c40f2ab1f1a0b6001`）。
- 重整 UAP-009 Phoenix Lights：把 1997-03-13 晚上約 8 時起 Paulden／Prescott 至 Phoenix、Tucson 一帶的 V 形／楔形隊列報告，與較後 Phoenix 西南方低空亮光分開敘述；不再把兩個時段預設為同一物體。
- 移除 Wikipedia 作為個案唯一來源，新增 4 項可追查來源：1997-03-18《Arizona Republic》同期報道、Luke AFB 第 56 戰鬥機聯隊 1997-05-01 FOIA 回覆、AP／Deseret News 1997-07-26 Maryland Air National Guard 照明彈說明、NUFORC 1997-08-13 初步電話摘要。
- 編輯重點：Luke AFB 信件只否認 Luke 飛機參與，不能代表所有軍方單位；Maryland ANG 的照明彈說明可對應部分較後西南方燈光，但 AP 同時指出它未必解釋西北亞利桑那州較遠的早段目擊；NUFORC 明言 F-15 截查傳聞未能核實。
- 新增 3 項淨來源（移除 1 項 Wikipedia、加入 4 項同期／官方／目擊彙整來源），來源總數預期 195→198；事件總數維持 48。英文翻譯同步更新；沒有新增、下載或嵌入第三方照片／影片。
- 待 CI 驗證事件資料、英文頁面生成及來源結構；通過後才合併及部署。Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做；不涉及 AAB、versionCode、Billing 或 Play Console。


## 50. 2026-12-30：AAWSAP／AATIP 名稱釐清及解密計劃研究指南（已合併及部署）

- 工作分支：`research/programs-dossiers-aawsap-stargate-2026-12-30`；基於 PR #144 merge commit `c8c134357820bb717dc3e9a95a0077e4f37d3c3f`。
- 重整 UAP-011：把正式計劃主體改為 AAWSAP，日期修正為 2009–2012；明確說明 AATIP 曾被部分文件作為交替名稱，但 AARO 指 AATIP 並非獨立正式 DoD 計劃。區分合約正式 12 個先進航空科技研究領域、承辦機構額外 UAP／超常活動研究、以及未獲批成立的 KONA BLUE 提案。
- 移除 UAP-011 的 Wikipedia 來源，保留 AARO 2024 歷史報告 NARA 副本及 AAWSAP Statement of Objectives。
- 新增 CIA 2021 遠距觀察歷史說明及 NARA Project Blue Book 官方研究指南來源；總來源數預期 198→199，事件總數維持 48。
- 更新 research.html，新增 Project Sign／Grudge／Blue Book、AAWSAP／AATIP、Project Stargate、Manhattan Project 四組解密計劃說明；清楚標示 Stargate 是遠距觀察研究而非 UAP 計劃，Manhattan Project 是真實核武計劃但沒有已建立的 UAP 關聯。英文翻譯同步更新。
- 主要研究依據：AARO 2024 Historical Record Report Vol. I（AAWSAP/AATIP pp.22–23、Manhattan Project pp.39–40、Blue Book pp.18–19）；CIA 2021 歷史說明；NARA Blue Book 檔案指南。
- CI #224（run ID `52729615467`）success，中文資料、英文頁面生成及來源結構驗證通過；首次 CI #223 因 5 項新標題／截短摘要翻譯缺漏失敗，已補齊後通過。
- PR #145 已 squash merge；merge commit `5a9180d3982709da12c46a02d17ffdae8793770f`。GitHub Pages Deploy #169（run ID `52729708604`）success，頁面建置、artifact 上傳及 Pages 發佈均完成。
- 合併後正式資料總數：48 個事件、199 項來源。沒有新增或嵌入第三方圖片／影片；不涉及 AAB、versionCode、Billing 或 Play Console。Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做。


## 51. 2026-12-30：UAP 形態圖鑑視覺整理（已合併及部署）

- 工作分支：`visual/phenomena-shape-atlas-2026-12-30`；基於 PR #146 handover merge commit `92c03f7d60aea931a743573f941aeb535c6c4acc`。
- 重整 `v2/phenomena.html`，把純文字形態分類改為 8 張圖像導覽卡：球形／光球、橢圓／Tic Tac、圓盤／碟形、雪茄／圓柱、三角／金字塔、多點燈光／編隊、感測器追蹤目標、跨介質／入水主張。
- 圖片全部沿用既有圖片庫本地檔案，未新增外部下載；標籤區分官方影片定格、官方檔案照片及未核實目擊者影像。每張卡連回對應事件檔案。
- 編輯防誤導：Phoenix 低解像度影像不當成早段 V 形隊列證據；USS Russell 金字塔形只描述畫面外觀；Aguadilla 卡明確說明 AARO 2025 評估認為物體留在陸地、沒有跨介質行為；感測器畫面不推算速度／高度。
- 英文標籤及卡片說明同步加入 i18n；事件數維持 48，來源數維持 199。沒有修改 AAB、versionCode、Billing 或 Play Console。
- CI #226（run ID `52730189400`）success，繁中頁面、英文頁面生成及既有圖片路徑驗證通過。PR #147 已 squash merge；merge commit `6e14b390fb600ede0134c6a69420ddd9cbc92765`。GitHub Pages Deploy #171（run ID `52730260566`）success，頁面建置、artifact 上傳及 Pages 發佈均完成。
- 合併後正式資料總數維持 48 個事件、199 項來源。形態圖鑑沿用既有本地媒體檔案，沒有新增外部圖片下載；不涉及 AAB、versionCode、Billing 或 Play Console。Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做。


## 52. 2026-12-30：形態圖鑑手機版可讀性改善（已合併及部署）

- 工作分支：`visual/shape-atlas-mobile-readability-2026-12-30`；基於 PR #148 handover merge commit `20590a0d3d7bce5646f04a929769546b62635873`。
- 修正形態圖鑑沿用通用圖片卡片樣式時，手機版會隱藏說明及來源標籤的問題。小螢幕仍保留兩欄圖片網格，但顯示最多 3–4 行簡短說明及來源分類，避免使用者只看到圖片而失去證據性質資訊。
- 調整形態圖鑑圖片比例、卡片高度及鍵盤 focus-visible 樣式；加入 prefers-reduced-motion，減少動態偏好使用者的 hover 動畫。
- 只修改共用 CSS 中 shape-atlas 專用規則及現象頁 CSS cache key；英文頁由 build_en.py 自動生成。沒有改動事件／來源資料、圖片檔案或外部媒體。
- CI #228（run ID `52731068433`）success，現象頁 CSS 及英文頁生成驗證通過。PR #149 已 squash merge；merge commit `d7e4a01b3cdbb75e00df6cb9fb9b20c3e0948993`。GitHub Pages Deploy #173（run ID `52731139271`）success，頁面建置、artifact 上傳及 Pages 發佈均完成。
- 沒有修改事件／來源資料及圖片檔案；正式資料維持 48 個事件、199 項來源。沒有涉及 AAB、versionCode、Billing 或 Play Console。Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做。


## 53. 2026-12-30：媒體清單核對、影片卡片識別及來源標示改善（已合併及部署）

- 工作分支：`media/catalog-audit-ids-labels-2026-12-30`；基於目前 main（PR #150 合併後）。
- 清點繁體中文圖片庫：42 張圖片，分類數為官方影片截圖 4 張、UFO 影像與檔案照片 19 張、地點／背景照片 19 張；所有 42 張均有角色標籤、來源連結及署名／授權文字。另確認 4 張官方影片截圖的日期字樣仍停留在 2026-12-18，改為「清點日期 2026-12-30」，避免誤稱已重新核實來源授權。
- 清點影片庫：18 個影片卡片，均有原始來源連結、對應事件連結及角色／授權標籤；發現 AARO、聽證片段及 PURSUE 多個卡片重複使用相同 HTML id，已改為每段影片獨立識別碼。
- 媒體總覽的 18 影片／42 圖片數字與實際卡片數相符；改善總覽文字，清楚涵蓋官方公開影片、會議片段、目擊者影像、檔案文件及地點背景照。
- 把頁尾「資料最後核實」改為「媒體清單清點」，並明確說明外部來源及授權以原始頁面為準；這次只核對 repo 內清單、標籤、連結存在及數量，沒有聲稱重新取得所有外部權利人的授權確認。
- 沒有新增或下載第三方圖片／影片，沒有更改事件或來源資料；沒有涉及 AAB、versionCode、Billing 或 Play Console。
- 手機版沿用現有圖庫卡片樣式，保留角色標籤、簡短說明及來源資訊；本輪不作大型 CSS 改版。
- PR #151：https://github.com/fung2222/uap-investigation/pull/151，已 squash merge；merge commit `8032f871b8ed29774bebe96405ea3e0c8ff73a46`。
- CI #230（run ID `52733971781`）success；Pages Deploy #175（run ID `52734042271`）success，網站建置、artifact 上傳及 Pages 發佈均完成。
- 本輪只核對 repo 內媒體清單與頁面標籤，不代表已逐一重新核實外部來源的最新內容或取得額外轉載授權。Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做。


## 54. 2026-12-30：影片庫觀看版面及手機資訊層次改善（已合併及部署）

- 工作分支：visual/video-gallery-layout-clarity-2026-12-30；基於 PR #152 合併後 main。
- 影片庫維持 18 段影片及原有影片檔案／poster，不新增或下載媒體。
- 新增簡短觀看提示，說明影片不會自動播放，並再次區分「官方發布」與「物體身份／成因已證實」。
- 影片卡片改用專用 grid class：中型桌面維持兩欄，寬螢幕 1280px 起三欄，手機維持單欄，減少中等寬度下播放器過窄的情況。
- 影片資料（拍攝／發布日期、類型、剪輯狀態及限制）改以輕量資訊面板呈現；片長及發布機構另作分隔，提升長頁面掃讀能力。
- 只調整 v2/gallery/videos.html 與共用 v2/assets/css/main.css；更新影片頁 CSS cache key。英文頁由現有 build_en.py 流程生成。
- 不改影片內容、來源 URL、授權主張、事件資料或 AAB／versionCode／Billing／Play Console。
- PR #153：https://github.com/fung2222/uap-investigation/pull/153，已 squash merge；merge commit `2fdfe01553c72b21889279185d707710da0c1bee`。
- CI #232（run ID `52740397436`）success；Pages Deploy #177（run ID `52740464181`）success，中文／英文頁面建置、artifact 上傳及 Pages 發佈均完成。
- 本輪未作 Android 真機目視驗收；手機版版面仍須在最後集中驗收時確認。Android 真機／PWA、窄螢幕及深淺色目視驗收仍留待最後集中做。


## 55. 2026-12-30：影片庫來源分類及卡片識別修正（已合併及部署）

### 目的與範圍
- 將 18 段影片按來源性質分成四組，令訪客更容易分辨海軍感測器影片、AARO 公開報告、國會／NASA 會議播放片段及 PURSUE 批次影片。
- 只改善頁面分類層次及卡片識別，不新增互動篩選、不新增／下載媒體，也不更改影片內容、來源 URL、授權主張或事件資料。

### 分組方式
- U.S. NAVY：FLIR1、GIMBAL、GOFAST（3 段）。
- AARO：8 段 DOW-UAP-PR 系列公開報告影片；描述保留 PR026 靜態影像經數碼處理、PR117／PR121 手機翻拍等限制。
- HEARINGS & NASA：4 段曾於美國參議院聽證會或 NASA 公開會議播放的片段。
- PURSUE：3 段美國國防部 PURSUE 公開批次影片；不把模糊感測器畫面描述成可辨識飛行器。

### 修改
- `v2/tools/build_site.py`：影片卡片依現有 `video_badge_label()` 分組，增加中英雙語分類標題及說明；HTML id 改用每段影片唯一的 media id，避免同一事件的多段影片重複 id。
- `v2/assets/css/main.css`：新增分組標題的跨欄視覺樣式，手機版調整間距；影片畫面維持 contain，避免裁切感測器影像。
- 中文及英文頁面仍由既有生成流程產生；本輪不直接手改生成 HTML。
- Poster 路徑沿用 `v2/data/media.json` 現有設定，沒有聲稱已逐格比對影片與縮圖內容；需在最後真機／桌面目視驗收時抽查 poster 與影片首幀是否一致。

### 驗收狀態
- PR #155：https://github.com/fung2222/uap-investigation/pull/155，已 squash merge；merge commit `525bd6731702ef68f4b7845283884b3594224081`。
- CI #236（run ID `52743312683`）success；繁中頁面、英文鏡像生成及資料／內鏈驗證全部通過。兩次早期 CI 失敗均為新增分類文案缺少英文翻譯，已補齊後通過。
- GitHub Pages Deploy #179（run ID `52743427276`）success；Build、Upload artifact、Deploy to GitHub Pages 全部完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 56. 2026-12-30：圖片庫卡片比例及桌面網格可讀性改善（已合併及部署）

### 目的
- 改善 42 張圖片在桌面及手機上的整體展示一致性，保留完整歷史影像，避免裁切重要畫面。
- 不新增圖片、不下載外部媒體、不改變任何圖片來源、署名、授權或事件資料；不增加篩選功能。

### 修改
- `v2/assets/css/main.css`：圖片卡片改用一致的 3:2 圖像展示區，圖片使用 `object-fit: contain`，桌面不裁切原圖；卡片標題、說明、來源及授權文字加強字級與間距。
- 響應式網格調整為中型螢幕 2 欄、一般桌面 3 欄、超寬螢幕 4 欄，避免 1180px 起即 4 欄造成卡片及文字過窄。
- 手機維持單欄及自然圖片高度，避免直幅歷史照片被壓縮或裁切；來源連結增加較易點擊的高度。
- `v2/tools/build_site.py`：更新共用 CSS cache key 至 `20261230q`，確保中英文頁面載入新版樣式。
- 現有搜尋及影像類型篩選完全保留；沒有更改資料或新增互動功能。

### 驗收限制
- 本輪只做版面與 CSS 調整，沒有逐張重新核實 42 張圖片的外部來源、原始性或授權；亦沒有聲稱已逐張檢查圖像像素內容。
- 真機及不同螢幕深淺色目視驗收仍留待最後集中進行。

### PR、CI 及部署
- PR #157：https://github.com/fung2222/uap-investigation/pull/157，已 squash merge；merge commit `b4006eff16012ebd2b12646f979769ab8099383a`。
- CI #238（run ID `52746215827`）success；靜態頁重建及資料／生成頁面驗證通過。
- GitHub Pages Deploy #181（run ID `52748515561`）success；Build、Upload artifact、Deploy to GitHub Pages 全部完成。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 57. 2026-12-30：事件檔案頁圖片重複及響應式網格改善（已合併及部署）

### 目的與修改
- 修正事件詳情頁主圖與下方檔案／背景圖片清單重複顯示同一張首圖的問題；主圖保留作 Hero，下方圖庫只顯示其餘圖片，只有一張圖片的事件不再出現空白圖庫。
- 事件頁圖片／影片卡片網格改為手機單欄、中型螢幕兩欄、寬桌面三欄，令來源及說明文字有足夠閱讀寬度。
- 主圖資訊區補回署名、授權文字、權利說明及原始來源連結，確保去除重複圖片後仍保留完整可見 provenance。
- 更新 `v2/tools/build_site.py` 的 CSS cache key 至 `20261230r`，確保中英文生成頁載入新版樣式。
- 沒有更換或下載圖片／影片，沒有改變事件、來源、角色標籤、署名或授權資料；不涉及 AAB、versionCode、Billing 或 Play Console。

### 驗證與部署
- PR #159：https://github.com/fung2222/uap-investigation/pull/159，已 squash merge；merge commit `d0650c2d9074dca00ad3b08d85f861561e70abd4`。
- 首次 CI #240（run ID `52748829565`）失敗，原因是 validator 要求事件頁保留所有圖片的權利說明及 credit/licence metadata；已把首圖的相關資料補到 Hero caption。
- 修正後 CI #241（run ID `52748924382`）success；繁中／英文頁面重建及資料、圖片權利標籤驗證通過。
- GitHub Pages Deploy #183（run ID `52748995832`）success；Build、Upload artifact、Deploy to GitHub Pages 全部完成。
- Android 真機、窄螢幕及深淺色模式目視驗收仍留待最後集中進行。
- 不涉及 AAB、versionCode、Billing 或 Play Console。

## 58. 2026-12-30：事件主圖來源資訊版面改善（已合併及部署）

### 目的與修改
- 將事件主圖的圖片說明、署名／授權、權利說明及原始來源連結由覆蓋在照片底部，改為圖片下方獨立資訊區，避免遮擋歷史照片內容。
- 使用全站主題色彩變數，讓深色及淺色模式下的標題、來源資訊和權利說明保持一致對比。
- 更新 `v2/tools/build_site.py` 的 CSS cache key 至 `20261230s`。
- 不更改圖片、來源、事件資料、角色標籤、署名或授權內容；不新增媒體，不涉及 Android、Billing、versionCode 或 Play Console。

### 驗證與部署
- PR #161：https://github.com/fung2222/uap-investigation/pull/161，已 squash merge；merge commit `fe94e7762ad6de38515af8f81bc4f9a933a1332b`。
- CI #243（run ID `52749307426`）success；繁中／英文頁面重建及資料驗證通過。
- GitHub Pages Deploy #185（run ID `52750544115`）success；Build、Upload artifact、Deploy to GitHub Pages 全部完成。
- Android 真機、窄螢幕及深淺色模式目視驗收仍留待最後集中進行。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 59. 2026-12-30：事件頁影片卡片連結及文字覆蓋修正（已合併及部署）

### 發現問題
- 事件頁影片卡片的錨點使用 `event_id` 組成 `#video-{event_id}`，但影片庫實際使用每段影片獨立的 media id（`#video-{media-id}`）。同一事件有多段影片時，連結無法精確跳到對應影片。
- 影片卡片 HTML 使用直接子元素 `<span>` 顯示標題及觀看提示，但 CSS 只為 `> figcaption` 設定覆蓋層；選擇器與實際 HTML 不匹配，卡片文字可能未能按預期疊在縮圖上。

### 修改
- `v2/tools/build_site.py`：事件影片卡片改用每段影片自身的 `v["id"]` 生成錨點，對應影片庫的唯一 `id="video-{media-id}"`。
- `v2/assets/css/main.css`：將卡片覆蓋層 selector 改為匹配現有直接子元素 `span`，恢復標題及「觀看影片」文字的縮圖覆蓋層樣式。
- CSS cache key 更新至 `20261230t`，確保中英文頁面載入新版樣式。
- 沒有更改影片檔案、poster、來源 URL、事件資料、媒體角色、授權或事實內容；沒有新增／下載媒體，不涉及 Android、Billing、versionCode 或 Play Console。

### 驗收限制
- 本輪修正連結目標與 CSS selector，不代表已逐段播放或逐格核實 18 段影片及 poster。
- 桌面、手機及深淺色模式目視驗收仍留待最後集中進行。
- PR #162：https://github.com/fung2222/uap-investigation/pull/162，已 squash merge；merge commit `d058b2503cf6c8fc56c7851fce8103658b0d2136`。
- CI #244（run ID `52750672256`）success。
- GitHub Pages Deploy #186（run ID `52754116198`）success。
- 本輪只修正事件頁影片連結目標及卡片 CSS selector；沒有逐段播放或逐格核實 18 段影片／poster。桌面、手機及深淺色目視驗收仍留待最後集中進行。


## 60. 2026-12-30：全站內容盤點及新架構藍圖（已建立及合併）

### 新文件及正式規格
- 新增 `docs/WEBSITE-ARCHITECTURE-BLUEPRINT.md`，作為任何 AI／開發者後續改版的主要規格。
- 文件包括現有 JSON 盤點、42／48 數字差異、官方紀錄與民間傳說雙入口、圖片／影片優先的影像館、82 份報告獨立頁、首頁主視覺＋控制台、導航、資料擴充方式、P0–P5 執行次序及 Acceptance Criteria。
- 本輪只建立及修正文檔；未修改網站 HTML／CSS／JS、JSON 資料或媒體檔案。

### 現況數字（main JSON，2026-12-30）
- 48 events、199 sources、103 documents、18 videos、42 public images（4 `images` + 38 `context_images`）。
- `media.json` 另有 8 項 `legacy_images`，全部標記為 not_used，不計入公開圖片庫。
- 103 份文件類型：82 reports、1 statement、5 hearings、2 document_library、5 archive、3 webpage、2 video_record、3 audio_record。
- 42 張公開圖片角色：6 official video stills、5 official archive photos、3 document images、9 unverified witness images、19 location/context photos。故 42 張並非全部 UFO 目擊證據照；圖庫必須保留角色標籤。

### 42／48 事件數字差異調查
- `events.json` 實際有 48 宗；`sources.json` 實際有 199 項。
- main 內部分已提交生成 HTML 曾保留舊統計：首頁 `index.html` 顯示 42 events／165 sources；`cases/index.html` 及 `home.html` 亦顯示 42。
- `build_site.py` 生成器會動態計算事件、影片、圖片及文件數；來源索引亦動態計算來源數。這是 Git 中追蹤的生成 HTML 未同步，不是 JSON 事件資料遺失。
- `.github/workflows/deploy.yml` 每次部署前會執行 `build_site.py` 及 `build_en.py`，所以 Pages artifact 會由最新 JSON 重建。Deploy #189 success；但本輪工具無法直接讀取 Pages URL，線上數字仍留待瀏覽器／真機目視確認。
- P0 應重新生成中英文頁並把生成 HTML 提交回 repo，讓 Git tracked artifacts 與部署結果一致；不可手動逐頁搜尋取代數字。

### PR、CI 及部署紀錄
- PR #162：https://github.com/fung2222/uap-investigation/pull/162，已 squash merge；merge commit `d058b2503cf6c8fc56c7851fce8103658b0d2136`。CI #244（run ID `52750672256`）success；Pages Deploy #186（run ID `52754116198`）success。
- PR #163：https://github.com/fung2222/uap-investigation/pull/163，藍圖文件已 squash merge；merge commit `b890c365ed5b99cdc44fe2943377181d88270b75`。CI #245（run ID `52754929839`）success；Pages Deploy #187（run ID `52755001690`）success。
- Handover 收尾 PR #164 已 squash merge；merge commit `d649f7a8f3f202e3b39adcc60370ae02c919ccc3`。CI #246（run ID `52755167504`）success；Pages Deploy #188（run ID `52755195835`）success。
- PR #165：https://github.com/fung2222/uap-investigation/pull/165，補充生成 HTML 與 Pages 部署的關係；已 squash merge，merge commit `151928f42e9aa6a703e40ca3a513e8b448506f3d`。CI #247（run ID `52755423544`）success；Pages Deploy #189（run ID `52755439478`）success。

### 下一步（必須按此順序）
1. **P0：生成產物同步。** 完整執行 `build_site.py`、`build_en.py`、`validate.py`，把生成的中英文 HTML 提交回 repo；確認 48 events／199 sources／103 documents／18 videos／42 public images，且 SEO／OG metadata、事件列表及首頁統計一致。
2. **P1：資訊架構。** 落實官方紀錄與民間傳說／主張兩大事件入口，並建立可按國家、年份、形態、影像可用性擴充的資料入口。
3. **P2：影像館優先。** 先改善圖片庫及影片庫，檢視 42 張圖片和 18 段影片的畫面、poster、角色、來源及權利；首頁精選影像必須真實且可追溯。
4. **P3：首頁視覺。** 保留控制台及搜尋，以真實高解像度照片／影片作 Hero；主標題「人類從未停止尋找答案」，副標題「也許，我們並不孤單」。
5. **P4：檔案及內容擴充。** 建立 82 份報告的獨立報告庫，預留民間 UFO 事件／傳說擴充空間，再改善地圖、時間線及形態圖鑑入口。
6. **P5：最後集中驗收。** 桌面、手機、窄螢幕、深淺色、PWA 及真機目視測試。
- 不涉及 AAB、versionCode、Billing 或 Play Console。


## 61. 2026-12-30：P0 中英文生成 HTML 與 Git 儲存庫同步（已完成及合併）

### 修改範圍
- 以 canonical JSON 重新執行 `v2/tools/build_site.py`、`v2/tools/build_en.py`，再執行 `v2/tools/validate.py`。
- 把重新生成的繁體中文及英文 HTML、`v2/sitemap.xml` 提交回 repo；共 137 個檔案有變更，主要為事件頁、文件索引、來源索引、圖庫、影片庫、首頁及英文鏡像。
- 同步修正首頁及事件索引顯示的事件總數：由舊的 42 更新為 JSON 實際的 48。
- 只更新生成產物；沒有修改 events／sources／documents／media JSON、媒體原檔、授權資料、Android、AAB、versionCode、Billing 或 Play Console。
- 執行時使用一次性 GitHub Actions workflow，已在同一生成提交中刪除；沒有留下永久 workflow 或改動部署流程。

### 驗證結果
- canonical JSON：48 events、199 sources、103 documents、18 videos、42 public images。
- `build_site.py`、`build_en.py` 及 `validate.py` 全部成功。
- CI #250（run ID `52757041662`）success；「Rebuild static V2 pages」及「Validate data and generated pages」均完成。
- 一次性生成 workflow run #2（run ID `52757041657`）success；生成、驗證及提交步驟全部完成。
- 已抽查 main 合併後的 `v2/index.html`、`v2/cases/index.html`、`v2/home.html`，首頁及事件索引已顯示 48 個事件；不再保留舊 42 個事件數字。
- PR #167：https://github.com/fung2222/uap-investigation/pull/167，已 squash merge；merge commit `6fbad962fd20e2fb726725d4afce0ebb687a5074`。
- GitHub Pages Deploy #191（run ID `52757213963`）於紀錄更新時仍在排隊；完成後需再確認部署成功及線上頁面。
- 本輪沒有做真機／瀏覽器目視測試；仍按原計劃留待 P5 集中驗收。

### 下一步
- P0 已完成。下一階段按藍圖進入 **P1：資訊架構**，先落實「官方紀錄」及「民間傳說與主張」兩大事件入口，保留未解及民間故事，不把政府文件存在誤寫成外星成因已獲確認。
- P1 改版前先閱讀 `docs/WEBSITE-ARCHITECTURE-BLUEPRINT.md`，並只修改必要的生成器／資料呈現，不改動 canonical facts；每輪完成後更新本 Handover。


## 62. 2026-12-30：P1 官方紀錄／民間傳說雙入口及事件探索篩選（已合併及部署）

### 目的與資料分類
- 在唯一的 `v2/data/events.json` 事件資料中新增 `collections`，把瀏覽入口與原有 `status`／`evidence_level` 分開。分類代表資料來源及故事脈絡，不是「真／假」或外星成因判定。
- 48 宗事件全部至少屬於一個入口：
  - `official_records`：34 宗，包含可追溯的政府／軍方文件、官方調查、公開檔案或正式紀錄。
  - `civilian_lore_claims`：35 宗，包含目擊者故事、民間主張、歷史傳聞及民間研究。
  - 同時出現在兩個入口：21 宗。官方文件記錄一項目擊者主張，不等於官方確認該主張的解讀。
- 新增 `shape_tags` 作為可選的目擊外觀描述；目前只有 30 宗事件有明確描述可供篩選，其餘 18 宗保留未分類，不推定形態。曾把描述不足的個案形態標籤移除，避免猜測。

### 網站入口及篩選
- 新增繁體中文頁：
  - `v2/cases/official-records.html` — 官方紀錄（34 宗）。
  - `v2/cases/civilian-lore.html` — 民間傳說與主張（35 宗）。
- `v2/cases/index.html` 加入兩張主要入口卡片，仍保留全部 48 宗事件列表；兩個分類頁均可返回完整事件索引。
- 事件列表及兩個分類頁新增資料驅動篩選：國家／地區、大洲／地區、年份、已記錄的外觀描述、圖片／影片可用性、證據類型；原有狀態、搜尋、排序及收藏功能保留。
- 國家、年份、外觀選項由事件 JSON 動態生成；媒體可用性由 `media.json` 的圖片、背景圖片及影片關聯生成。新增事件或媒體時，不需手動維護固定選項。
- 搜尋同時檢查卡片資料及目前語言實際顯示的卡片文字，令英文頁可搜尋英文標題及摘要。
- 新增英文鏡像 `v2/en/cases/official-records.html` 及 `v2/en/cases/civilian-lore.html`；更新 sitemap、共用 CSS cache key 及 validator，檢查分類卡片與 canonical JSON 完全一致。

### 驗證與部署
- PR #169：https://github.com/fung2222/uap-investigation/pull/169，已 squash merge；merge commit `7cbf24afa4ec8bd82474ba5916d409fa103ca568`。
- CI #265（run ID `52760591648`）success；中英文生成及資料／HTML 驗證通過。
- 一次性生成同步 workflow run #3（run ID `52760260935`）success；繁中／英文生成、validate 及生成 HTML 提交均成功；臨時 workflow 已刪除，沒有留下額外部署流程。
- GitHub Pages Deploy #193（run ID `52760689282`）success；Build、Upload artifact、Deploy to GitHub Pages 全部完成。
- 已抽查生成頁：全部事件索引 48 張卡、官方紀錄 34 張卡、民間傳說與主張 35 張卡；兩個英文鏡像各有相同數量的英文卡片；六組篩選控制均存在。
- 本輪沒有做真機／不同螢幕的實際目視測試，仍留待 P5 集中驗收；沒有更改事件事實摘要、來源紀錄、文件紀錄、媒體原檔或授權資料；不涉及 Android、AAB、versionCode、Billing 或 Play Console。

### 下一步
- P1 已完成。按藍圖進入 **P2：影像館優先改版**：先盤點 42 張公開圖片及 18 段影片的實際畫面、清晰度、poster、角色標籤、來源與權利；改善圖片／影片瀏覽體驗及事件連結。不得以 AI 圖冒充歷史目擊影像，亦不可把地點背景照當作證據。


## 63. 2026-12-30：P2 影像館第一輪盤點及圖片放大檢視（進行中）

### 媒體資料盤點（以 main 的 `v2/data/media.json` 為準）
- 影片 18 段；圖片紀錄 4 張 `images` + 38 張 `context_images` = 42 筆；舊站未採用素材 8 筆（不公開）。
- `context_images` 角色：5 官方檔案照片、3 文件／報告影像、9 未核實目擊者影像、19 地點／背景照片、2 官方影片截圖；另有 4 張獨立 `images` 紀錄，官方影片截圖總數為 6 張。
- 3 張 `context_images`（Cecconi 1979、Passaic 1952、Muszyna 1958）標示 `Rights review required`，由 `public_context_images()` 排除公開顯示。故 42 筆資料紀錄中，現時實際公開展示 39 張；不可為湊數而移除權利限制。
- 18 段影片分類：3 段海軍影片、8 段 AARO 影片、4 段國會／NASA 會議片段、3 段 PURSUE 影片。
- Metadata 檢查未發現缺少 ID、標題、來源連結、授權欄位或事件關聯，亦未發現重複本地媒體檔案路徑。這不代表已逐像素檢視圖片或逐段播放影片。
- Phoenix Lights 低解像度圖（265×155）來源鏈未核實；三張權利待覆核圖片維持隱藏；未核實目擊者影像不可寫成已證實原始照片。

### P2 第一輪修改
- `v2/tools/build_site.py`：圖片卡片主圖改為開啟原始本地圖片，而非直接跳往事件頁；事件連結仍保留在卡片資料區。
- 新增 `v2/assets/js/gallery.js`：圖片 Lightbox 支援關閉按鈕、Escape 鍵及點擊背景關閉；圖片 `object-fit: contain`，保留完整畫面。若 JS 未載入，連結仍可直接開啟原圖。
- `v2/assets/css/main.css`：新增 Lightbox 遮罩、圖片顯示區及手機響應式樣式；更新資產及 Service Worker cache version。
- 沒有更換、裁切、生成或下載媒體；沒有更改事件事實、角色、來源、署名、授權或 Android／Billing／Play Console。

### 尚待完成
1. 逐項抽查影片 poster 與實際影片首幀。
2. 檢查 39 張公開圖片的清晰度、重複、縮圖及來源可追溯性。
3. 評估首頁精選影像區，優先採用可追溯的真實官方影片截圖／歷史照片，不以背景照充當事件證據。
4. PR #171：https://github.com/fung2222/uap-investigation/pull/171，已 squash merge；merge commit `6e8d3018d834cb7a93eb07080bf60282fc085025`。
5. CI #267（run ID `52763009820`）success；`Rebuild static V2 pages` 及 `Validate data and generated pages` 均成功。
6. GitHub Pages Deploy #195（run ID `52763101765`）success；生成頁面、上傳 artifact 及部署全部完成。
7. 已逐一載入檢視 39 張目前公開圖片及 18 張影片 poster。官方檔案／文件／地點照片的角色與畫面大致相符；未核實目擊者影像仍須保留標籤。Phoenix Lights 影像只有 265×155 像素；Canary Islands 圖片偏暗且原始來源鏈未確認。這是靜態圖像檢視，不代表已播放影片或逐幀核對 poster 與影片內容。
8. PR #173：https://github.com/fung2222/uap-investigation/pull/173，已 squash merge；merge commit `9bd3a2e0e14645b595ac28fa30fda95c338baf83`。
9. CI #269（run ID `52764281081`）success；靜態頁重建及資料／HTML validator 全部通過。
10. GitHub Pages Deploy #197（run ID `52764352957`）success；生成頁面、上傳 artifact 及部署全部完成。
11. 影片卡片已把 `secondary`／`phone` 影像標示為 `SECONDARY PHONE RECORDING`，把 `edited`／`photo` 影像標示為 `DIGITALLY PROCESSED STILL`；其餘維持原有官方來源類別標籤。
12. 首頁影片區已改為只顯示 FLIR1／GIMBAL／GOFAST 三段海軍影片，並以每段影片唯一 media ID 連結到影片庫正確錨點，與區塊說明一致。


### P2 第三輪：影片庫資訊層級及分類導覽（進行中）
- 影片庫由三欄卡片改為兩欄（窄螢幕自動單欄），減少播放器在桌面上的橫向擠壓。
- 分類標題改為跨整個網格的完整區段，不再錯誤地佔用單一卡片欄位；加入四個分類快速跳轉及各分類實際數量。
- 影片卡片增加明確媒體類型：紅外線感測器影片、數碼處理靜態影像、手機翻拍次級影像、官方影片但類型未有明確資料。避免將所有政府公開影片一概當成紅外線影片。
- 不更改原始影片、poster、事件描述、來源、授權或媒體 metadata；未知類型保持未知，不推測。


### P2 第三輪：影片庫資訊層級及分類導覽（已合併；部署待確認）
- PR #175：https://github.com/fung2222/uap-investigation/pull/175，已 squash merge；merge commit `e22a7a180f92a4bbf107067859610408c875e1b7`。
- CI #272（run ID `52765613339`）success；中英文頁面重新生成及資料／HTML validator 全部通過。第一次 CI #271 曾因英文字典缺少新增分類標題而失敗，已補入 `v2/data/i18n/en.json` 後重新通過。
- 影片庫改為桌面兩欄、窄螢幕單欄；分類標題跨完整網格，新增四組快速跳轉及動態分類數量。
- 媒體類型標籤分辨紅外線感測器影片、數碼處理靜態影像、手機翻拍次級影像及類型未明的官方影片。未知類型不推測。
- 沒有更改 18 段影片、poster、事件事實、來源、授權或其他媒體 metadata；沒有 Android／AAB／versionCode／Billing／Play Console 修改。
- GitHub Pages Deploy #199（run ID `52765686179`）於更新本節時仍在排隊，需確認成功後補記。


### P2 第四輪：圖片庫證據影像分類校正（已合併及部署）
- 重新盤點目前公開圖片：39 張（4 張由 media.images 提供的官方影片畫面 + 35 張可公開 context images）；另有 3 張 context images 因權利資料待覆核而不公開。
- 發現圖片庫「官方影片截圖」標題只計算 4 張 media.images，但另有 2 張 role=official_video_still 的 USS Russell／USS Omaha 畫面被放在「UFO 影像與檔案照片」區，令同一影像類型分散且數量標示不準。
- 本輪將兩張官方影片截圖移入官方影片截圖區，標題數量改為 6；「UFO 影像與檔案照片」只保留官方檔案照片、文件影像及未核實目擊者影像；「地點與背景照片」只保留 location_context_photo。沒有改動圖片本身、事件關聯、來源或授權欄位。
- 影片庫 Deploy #199 曾因另一個 Pages deployment（Handover PR #176 的 commit `fd9983298c3f6f28ce559314e1127c5c42f4c90e`）仍在進行而失敗；Deploy #200（run ID `52765813332`）其後 success，Deploy #201（run ID `52766327048`）亦 success，本輪圖片庫分類修改已部署。


### P2 第四輪完成紀錄
- PR #177：https://github.com/fung2222/uap-investigation/pull/177，已 squash merge；merge commit `310f09c1619b9bf96f8964cd24290f5e02a64128`。
- CI #274（run ID `52766240806`）success；靜態頁重建及資料／HTML validator 全部通過。
- GitHub Pages Deploy #201（run ID `52766327048`）success；generated pages、artifact upload 及 Pages deploy 全部完成。
- 圖片庫官方影片截圖分類由 4 張更正為 6 張，USS Russell／USS Omaha 兩張官方影片定格已移入正確區段。UFO／檔案影像區與地點背景照片區分開。
- 媒體總量維持 39 張公開圖片（4 + 35），另有 3 張權利資料待覆核圖片不公開；沒有更改圖片檔案或來源／授權 metadata。


### P2 第五輪：18 段影片檔案與 poster 靜態核對
- 重新逐一讀取 repository 內 18 個影片檔案的實際二進位內容（合計約 73.5 MB），確認 MP4／WebM 容器簽名可辨識，並讀取容器內 duration 欄位。
- 18 段影片 metadata 的片長與檔案容器片長相符；差異均屬顯示整秒時的四捨五入（最長差距不足 0.5 秒）。未發現 metadata 片長明顯錯誤。
- 逐一載入 18 張 poster 靜態檢視：FLIR1／GIMBAL／GOFAST 的紅外線感測器畫面、AARO PR026 的數碼處理靜態影像、PR117／PR121 的手機翻拍畫面、會議播放片段及 PURSUE 三張預覽圖均維持各自分類；官方來源類型未知者沒有推測成紅外線。
- 發現 PURSUE DOD_112157906 poster 可見多個細小亮點，舊 alt text 卻稱「目標只是細小白點」，語意可能讓人誤以為畫面只有單一目標。本輪只修正 poster alt text，改為描述可見多個亮點並明確表示單憑預覽畫面無法辨認形狀或確認為單一目標；不改影片、不改事件敘述或來源／授權。
- 限制：目前完成的是二進位容器／片長核對與 18 張 poster 靜態檢視，並非 18 段影片逐段播放或逐幀審閱；不可在 Handover 或網站聲稱已完成完整播放審核。


### P2 第六輪：圖片公開數量／權利狀態複核及第五輪部署確認
- 已確認 PR #179 的 GitHub Pages Deploy #203（run ID `52767517938`）完成，deploy job conclusion 為 success；第五輪 poster alt text 修正已正式部署。
- 再核對 `v2/data/media.json`：圖片資料紀錄共 42 筆，但其中 3 張（Cecconi 1979、Passaic 1952、Muszyna 1958）仍因權利狀態未解而由公開圖庫排除；實際公開數量維持 39 張，不能把 42 筆資料總數寫成 42 張公開圖片。
- 角色數量以 42 筆完整資料計：6 張官方影片截圖、5 張官方檔案照片、3 張文件影像、9 張未核實目擊者影像、19 張地點／背景照片。公開 39 張時，3 張權利待覆核影像不會進入前台；前台角色數應以 build 產物的公開過濾結果為準。
- 重新檢查來源與權利說明原則：保留每張圖片的來源頁、署名、授權／權利註記；美國聯邦作品的 Public Domain 判斷不自動延伸至全球；Commons 上載者的授權聲明不等於底層歷史照片來源或攝影者已獲證實。Canary Islands 兩張上載圖仍未證實與西班牙空軍檔案提及的照片有關；Phoenix Lights 265×155 圖仍屬低解像度且來源鏈未核實。
- 不因圖像可在網上瀏覽就推定可自由重用；不把地點背景照當成事件證據；不把未核實目擊影像標示成已確認原始照片。三張權利待覆核圖片繼續隱藏，沒有為增加圖庫數量而放寬限制。
- 本輪沒有更換／生成圖片、改動事件事實、來源 URL、授權欄位或 Android／AAB／versionCode／Billing／Play Console。已完成的 39 張靜態圖片檢視及 18 張 poster 靜態檢視不等於影片逐段播放；真機／不同螢幕驗收仍留待 P5。
- PR #179：https://github.com/fung2222/uap-investigation/pull/179，已 squash merge；merge commit `7e11e65ad54f630d76184c3c4d0e45c3d79518e1`。CI #278（run ID `52767449854`）success；Pages Deploy #203（run ID `52767517938`）success。

### P2 尚餘工作及進入下一階段條件
1. 將 39 張公開圖片的視覺排序／縮圖呈現及角色標籤再作整體檢視；保留低解像度、來源未核實及次級影像的清楚提示，不以單純美化掩蓋限制。
2. 評估首頁精選影像應只採用可追溯的官方影片截圖／歷史影像；地點背景照只作背景用途。
3. 核對中英文圖片庫及影片庫的實際生成結果、連結錨點及文字一致性；真機／桌面／窄螢幕最終視覺驗收留待 P5。
4. P2 完成前，不進入 P3；不新增未經同意的功能或擴充事件內容。


### P2 第七輪：生成圖庫分類數量同步修正（已合併及部署）
- 發現 main 內追蹤的中英文生成 HTML 未跟上 builder：雖然 2 張 USS Russell／USS Omaha 官方影片截圖已由生成器歸入「官方影片截圖」，tracked HTML 仍把兩張卡留在第二分類，並顯示舊數量 4／16／19。
- 修正中英文 `v2/gallery/images.html` 及 `v2/en/gallery/images.html`：兩張官方影片截圖移入第一分類，分類數量改為 6／14／19，合計仍為 39 張公開圖片；中英文卡片數及位置已抽查一致。
- 同步修正 `v2/tools/build_site.py` 及 `v2/data/i18n/en.json`：第二分類描述不再提及已獨立分類的軍方影片截圖，避免標題、說明及卡片分類不一致。
- PR #181：https://github.com/fung2222/uap-investigation/pull/181，已 squash merge；merge commit `7ddc1a8b3005ab7ff95303bc81fc066b6ce05c1e`。
- CI #（run ID `52768723212`）success；Build static V2 pages 及 Validate data and generated pages 全部成功。
- GitHub Pages Deploy #205（run ID `52768809180`）success；生成頁面、artifact upload 及 Pages deploy 全部成功。
- PR #180：https://github.com/fung2222/uap-investigation/pull/180，P2 圖片數量／權利狀態及 Deploy #203 紀錄已 squash merge；merge commit `e74f6cb395ab4babf14b0b7a2b8605846eb895fd`。CI run ID `52768205727` success；Pages Deploy run ID `52768437699` success。
- 沒有更改圖片原檔、事件事實、來源 URL、授權 metadata 或 Android／AAB／versionCode／Billing／Play Console。

### P2 當前狀態
- 目前公開圖片 39 張；權利待覆核 3 張繼續隱藏；18 段影片仍在庫內。
- 官方影片截圖 6 張、官方檔案照片 5 張、文件影像 3 張、未核實目擊者影像 9 張、地點／背景照片 19 張；這是完整資料角色分布，三張待覆核圖片不在公開圖庫。
- 18 段影片已完成容器簽名及片長 metadata 核對，18 張 poster 已作靜態檢視；尚未逐段完整播放／逐幀審閱。
- P2 尚待完成：整體視覺排序與首頁精選影像決策、中英文圖庫／影片庫連結與文字最後抽查；真機及不同螢幕驗收仍留待 P5。P2 未完成前不進入 P3。


### P2 第八輪：桌面圖片庫改為完整畫面呈現（已實作，待 CI／部署）
- 靜態檢視現有 CSS 後發現：手機版圖片已使用 `object-fit: contain`，但桌面版仍使用 `object-fit: cover`，而且 hover 時會放大圖片。對 UAP 證據影像而言，桌面縮圖可能裁掉原始畫面邊緣／HUD／參照物，影響觀察。
- 本輪統一所有螢幕的圖庫縮圖使用 `object-fit: contain`，停用 hover 放大裁切，完整保留原圖比例與畫面邊界；空白區以深色背景承托，不再為填滿卡片而裁切影像。
- 桌面圖庫由 1180px 以上四欄調整為三欄，760px 起兩欄，手機維持單欄，讓影像有更足夠的可視尺寸；不更改任何圖片原檔、排序、文字、事件事實、來源或授權資料。
- 這是證據呈現方式的修正，不代表圖片本身已驗證為真實目擊影像；角色標籤及來源限制照舊。
- 分支 `improve/p2-image-gallery-desktop-evidence-view-2026-12-30`；CSS 更新 commit `cee13ae4877ea170e47911ac65910fc6580a548d`。待 PR、CI 及 Pages 部署完成後補記結果。


### P2 第九輪：修正中英文圖庫卡片巢狀結構（待 CI／部署）
- 第八輪後再以 HTML 標籤深度檢查生成圖庫頁，發現第七輪手動同步兩張 USS Russell／USS Omaha 卡片時，兩張卡片被插入 FLIR1 卡片的 `media-facts` 區塊內，形成不合法的巢狀 `figure` 結構。雖然 39 個卡片 ID、角色數量與標籤仍存在，但瀏覽器 DOM 可能自動修正巢狀結構，令實際版面及卡片歸屬不可靠。
- 已修復中英文 `v2/gallery/images.html`：將兩張卡片移出 FLIR1 卡片，放回同一層的圖庫 grid；保留 39 個唯一卡片 ID、官方影片截圖 6 張及其他分類數量不變。
- 以 figure 標籤堆疊檢查兩語言第一個圖庫區段，最大巢狀深度由 2 修正為 1；兩語言各有 39 個圖庫卡片起始標籤，沒有重複 ID。
- 本輪只修正生成 HTML 結構，不更改圖片、文字內容、來源、授權、事件事實或 Android／Play 資產。
- 分支 `fix/p2-image-gallery-card-nesting-2026-12-30`；中英文頁更新 commit：`bd46eb59452760ea42f4d5d491695a8b39b76a69`、`297010a017cbe407a4aedba1812b548a8f51d5c1`。待 PR／CI／Pages 部署完成後補記。


### P2 第十輪：影片庫寬螢幕欄數一致化（待 CI／部署）
- 重新抽查中英文影片庫：各有 18 個影片卡、18 個實際 video 元素、18 張 poster、每段影片均有 aria-label，沒有 autoplay，並使用 `preload="none"`；四個分類標題與 18 段公開影片總數一致。
- 發現影片庫 CSS 在 760–1279px 使用兩欄，但 1280px 以上又切回三欄，與 PR #175「桌面兩欄、窄螢幕單欄」的既定版面方向不一致；詳細影片卡在超寬螢幕三欄亦會縮窄文字及播放器。
- 已將 1280px 以上改為兩欄，令 760px 起的桌面／平板寬版維持一致兩欄，手機 759px 以下維持單欄；分類標題仍跨完整網格。
- 這次只改版面 CSS；影片檔、poster、媒體類型、來源、授權及事件資料均沒有更改。
- PR #183：merge commit `1229f48109a578dad801fd012b2dea1b0e3c749b`；CI #（run ID `52770285601`）success；Pages Deploy #207（run ID `52770359988`）success。
- PR #184：merge commit `982bb5687f37e36c477160821f4518790da99e74`；CI run ID `52770673531` success；Pages Deploy #208（run ID `52770787352`）success。中英文圖庫卡片已恢復同層結構。
- 分支 `fix/p2-video-library-wide-grid-2026-12-30`；CSS commit `56d21bed93ced7a47f063e87ea88c3ecb21a054d`。待 PR／CI／部署完成後補記。


### P2 第十一輪：圖片說明不再截斷（待 CI／部署）
- 對 39 張公開圖片卡片的中英文說明作長度抽查，發現部分重要來源／不確定性說明超過 200–300 字，例如 Rhodes 1947 照片的底片來源限制、Canary Islands 圖片與官方檔案照片的關聯未獲證實、Phoenix Lights 低解像度圖片無法追溯至原始目擊者。
- 原 CSS 桌面最多顯示 3 行、手機最多 2 行，會把上述關鍵限制藏在省略號後。已取消圖庫說明的行數截斷，讓來源鏈、圖片身份及不確定性完整可見；不改任何文字或事實內容。
- 配合第八輪完整顯示原圖，圖庫現以完整影像＋完整說明為原則；長卡片可能增加頁面高度，但避免用視覺簡化犧牲證據脈絡。
- PR #185：merge commit `1e0bd31271add861576a2202bee693c93c9666b4`；CI run ID `52771062236` success；Pages Deploy #209（run ID `52771144353`）success。影片庫現於 760px 起維持兩欄，手機單欄，1280px 以上不再縮成三欄。
- 分支 `fix/p2-image-description-full-text-2026-12-30`；CSS commit `fb4937387de1ac0decc7dff01c7735da88563cc9`。待 PR／CI／部署完成後補記。


### P2 第十一輪完成：圖片說明完整顯示及中英文圖片庫抽查
- PR #186：https://github.com/fung2222/uap-investigation/pull/186，已 squash merge；merge commit `5a1cd8db1a9b2c7f7b885d38d300c78d719ec20e`。
- CI run ID `52771411207` success；GitHub Pages Deploy #210（run ID `52771494911`）success。
- 圖片說明取消桌面三行／手機兩行截斷；Rhodes 1947、Canary Islands、Phoenix Lights 等長說明中的底片來源、圖片歸屬及可追溯性限制不再被 CSS 隱藏。
- 再抽查 39 張公開圖：中英文各 39 個獨立圖卡、唯一 ID、每張都有非空 alt text 及外部來源連結；角色數量一致：官方影片截圖 6、官方檔案照片 5、文件影像 3、未核實目擊者影像 6、地點／背景照片 19。未核實目擊者影像的另外 3 筆因權利待覆核仍隱藏，因此公開圖庫 witness 類別為 6，不是完整 metadata 的 9。
- 19 張地點／背景照片逐張抽查，描述均有清楚標示只作地點／機構／機型背景，不是事件當日影像或證據。
- 18 段影片中英文頁各有 18 個 video elements、18 張 poster、18 個 aria-label，沒有 autoplay，全部 preload=none；四個分類及總數一致。這仍是 HTML／metadata 靜態核對，不代表已逐段播放影片。
- PR #183：merge commit `1229f48109a578dad801fd012b2dea1b0e3c749b`；CI run ID `52770285601` success；Pages Deploy #207（run ID `52770359988`）success。圖庫桌面版改為完整顯示原圖，取消裁切及 hover 放大，桌面兩欄／寬版三欄，手機單欄。
- PR #184：merge commit `982bb5687f37e36c477160821f4518790da99e74`；CI run ID `52770673531` success；Pages Deploy #208（run ID `52770787352`）success。修復中英文圖庫 USS Russell／USS Omaha 卡片巢狀於 FLIR1 卡片內的 HTML 結構；第一區段 figure 最大巢狀深度為 1。
- PR #185：merge commit `1e0bd31271add861576a2202bee693c93c9666b4`；CI run ID `52771062236` success；Pages Deploy #209（run ID `52771144353`）success。影片庫 760px 以上固定兩欄，759px 以下單欄，1280px 以上不再縮成三欄。
- PR #186：merge commit `5a1cd8db1a9b2c7f7b885d38d300c78d719ec20e`；CI run ID `52771411207` success；Pages Deploy #210（run ID `52771494911`）success。
- 未更改圖片／影片原檔、事件事實、來源 URL、授權 metadata 或 Android／AAB／versionCode／Billing／Play Console。

### P2 下一輪建議範圍
1. 再核對首頁 FLIR1 主視覺、三段海軍影片入口與圖庫分類的互相連結，避免首頁主視覺只作裝飾而無法快速進入原始影片。
2. 針對 6 張官方影片截圖與 5 張官方檔案照片，核對圖片與對應影片／官方檔案連結是否正確；不把官方影像來源等同於物體身份已確認。
3. 檢查圖庫燈箱（lightbox）開啟／關閉、鍵盤 Esc、背景點擊及窄螢幕完整顯示；目前先保留靜態檢查結果，真機及實際瀏覽器視覺驗收仍放在 P5。
4. P2 完成前不進入 P3；不新增超出本階段範圍的功能或事件內容。


### P2 第十二輪：補齊真正可用的圖片放大 Lightbox（待 CI／部署）
- 追查圖庫放大功能時確認：CSS 已有 `.gallery-lightbox` 樣式，`build_site.py` 亦已輸出 `.gallery-lightbox-trigger` 與原圖 href，但共用 `app.js` 沒有任何 lightbox 行為；已提交頁面中的圖片連結仍曾指向事件頁，故放大功能未真正接通。
- 本輪在共用 `app.js` 加入原生 `<dialog>` Lightbox：點擊圖庫圖片開啟原尺寸圖片、`object-fit: contain` 保留完整畫面、關閉按鈕、點擊背景關閉、原生 Esc 關閉、關閉後焦點返回原圖片連結；不支援 dialog 的瀏覽器保留原始圖片連結 fallback。
- 中英文圖庫卡片均同步使用 `gallery-lightbox-trigger`，href 指向原始圖檔，並以圖片標題及 alt text 作對話框標籤；原始來源與相關事件連結仍保留在卡片說明。
- 更新 `ASSET_VER` 至 `20261230w`，更新 Service Worker cache version，避免舊 JS／CSS 被瀏覽器或 SW 沿用。
- 沒有更換或裁切圖片原檔，沒有改事件事實、來源、署名、授權 metadata 或 Android／AAB／versionCode／Billing／Play Console。
- 分支 `feat/p2-functional-image-lightbox-2026-12-30`；變更 commit：`e55bf0cd266fc3063fd6703948d73e9f30ee514c` (v2/assets/js/app.js); `972b699e1a9d561d0c672219555bdd02f4ddee4f` (v2/tools/build_site.py); `d52ef857e12b54d7563c4213ea4e852aaba8d3ae` (v2/sw.js); `cf8fcd4804507d8d983670bd21e016941baa11a2` (v2/gallery/images.html); `6f6c5be465eeaaef13211fa40912fc5b90e5a6de` (v2/en/gallery/images.html)。待 PR／CI／Pages 部署完成後補記。

- Lightbox click handler uses event delegation on all three `.gallery-grid` sections (not just the first), and `validate-v2.yml` now runs `node --check v2/assets/js/app.js` so future JS syntax errors are caught by CI.


### P2 第十二輪完成：功能性圖片 Lightbox 已合併及部署
- PR #187：https://github.com/fung2222/uap-investigation/pull/187，已 squash merge；merge commit `6811efb648ae6a5e29f32f42258e373ff44c1d55`。CI run ID `52771680371` success；Pages Deploy #211（run ID `52771759824`）success。
- PR #188：https://github.com/fung2222/uap-investigation/pull/188，已 squash merge；merge commit `268fd319848dd45406c5a05b49d793631b77cf9d`。CI run ID `52772710866` success，包含新增的 `node --check v2/assets/js/app.js`；Pages Deploy #212（run ID `52772799875`）success。
- 圖片 Lightbox 已接通：builder 產生 39 張中英文圖片卡的原圖連結及 `gallery-lightbox-trigger`；共用 JS 在全部三個 gallery grid 區段啟用原生 dialog，支援放大原圖、完整比例、關閉按鈕、Esc、背景點擊關閉及焦點返回；不支援 dialog 的瀏覽器保留直接開啟原圖的 fallback。
- 更新 `ASSET_VER=20261230w` 及 Service Worker cache version `uap-v2-20261230-p2-gallery-lightbox-v2`。本輪另同步中英文圖庫 HTML 的 app.js／CSS query cache key 至 `20261230w`，避免靜態追蹤頁沿用舊 JS。
- 合併後靜態抽查：中英文圖庫各有 39 個 figure、39 個 lightbox trigger、39 個圖片 href 與 img src 一致；共用 JS 有 dialog 建立與全部三個 grid 的事件委派；CSS 保留完整圖片比例及完整說明。
- Lightbox 的真機點擊、鍵盤、背景關閉及窄螢幕實際視覺驗收仍留待 P5；CI 的 JS syntax check 不等同瀏覽器互動測試。
- 沒有更換／生成圖片，沒有改事件事實、來源、署名、授權 metadata 或 Android／AAB／versionCode／Billing／Play Console。


### P2 第十三輪：首頁主視覺及圖片／影片交叉連結核對（已完成靜態檢查）

#### 已核對項目
- 首頁中英文 FLIR1 主視覺原本只有圖片及 caption，並非連結；訪客點擊主圖不能直接進入影片。已在生成器 v2/tools/build_site.py 及追蹤中的中英文 v2/index.html、v2/en/index.html 加入可點擊連結，指向各自語言影片庫的 #video-media-v-flir1，並提供可見「觀看 FLIR1 影片」提示及 aria-label。
- 6 張官方影片截圖按來源 ID／事件關係核對：
  - FLIR1、GIMBAL、GOFAST：各自 source_id 與影片庫中的對應影片一致；已在中英文圖片卡新增「觀看對應影片」內鏈，分別指向正確 media ID。
  - Aguadilla：圖片來源為 DVIDS 的 CBP 紅外線影片，但 18 筆本地影片 records 沒有相同 source_id 的對應影片；保留 DVIDS 原始影片連結及 UAP-029 事件連結，不虛構本地影片卡。
  - USS Russell／USS Omaha：兩張截圖均連至各自 Commons 原始圖片來源及 UAP-036 事件頁；18 筆本地影片 records 沒有可確認的同源影片項目，因此不添加猜測的影片內鏈。
- 5 張官方檔案照片逐張核對 Commons 原始來源頁及事件關聯：2023 國會聽證會（UAP-005／006）、NASA UAP 小組會議（UAP-007）、Kirkpatrick 參議院聽證（UAP-023）、STS-48／UARS（UAP-013）、Lake Cote 1971（UAP-034）。現有卡片均保留原始來源及對應事件連結；沒有把檔案照片描述成事件當日目擊影像。
- 中英文影片庫靜態核對各有 18 個影片卡、18 個 video elements、18 張 poster、18 個唯一 media ID；全部沒有 autoplay，且均使用 preload="none"。18 個影片卡均保留外部來源及事件連結。
- Lightbox 程式碼靜態複核：只在支援原生 dialog 的瀏覽器攔截圖片連結；原圖保持完整比例；有關閉按鈕、原生 Esc 關閉、背景點擊關閉、關閉後焦點返回原觸發圖片；不支援 dialog 時會保留直接開啟原圖的 fallback。事件委派涵蓋全部三個 gallery grid。
- 以上是資料、HTML 及程式碼靜態檢查；沒有聲稱已完成真實瀏覽器點擊、影片逐段播放或逐幀審核。這些仍留在 P5 集中驗收。

#### 本輪修改
- v2/tools/build_site.py：首頁 FLIR1 hero 圖片改為連到 FLIR1 影片卡；三張有可靠 source_id 配對的 Navy still 卡片自動產生對應影片內鏈。
- v2/index.html、v2/en/index.html：同步加入可點擊 FLIR1 主視覺及中英文提示。
- v2/gallery/images.html、v2/en/gallery/images.html：FLIR1／GIMBAL／GOFAST 圖片卡新增正確影片內鏈。
- docs/PROJECT-HANDOVER.md：記錄本輪對應關係、未能配對項目及驗收限制。
- 沒有修改圖片／影片原檔、事件事實、source IDs、外部來源 URL、授權欄位、Android／AAB／versionCode／Billing／Play Console。

#### P2 完成判定
- P2 的程式碼／資料關係靜態核對及已知可修正的交叉連結已處理；仍有 3 張官方影片截圖沒有可確認的本地影片對應（Aguadilla、USS Russell、USS Omaha），但均保留原始來源及事件連結，屬資料庫目前未收錄對應影片，不是錯誤連結。
- Lightbox、影片播放及不同螢幕的真實互動仍未在真實瀏覽器／裝置完成；按既定計劃留待 P5，不阻止 P2 的程式碼階段完成。
- PR #190：https://github.com/fung2222/uap-investigation/pull/190，已 squash merge；merge commit 2079e2801e7e7b4a6e78911e441f8e461c38e0dd。
- CI run #294（run ID 52774890805）success；JavaScript syntax check、中文／英文頁面重建及 validator 全部成功。
- GitHub Pages Deploy #214（run ID 52775049954）success；生成頁面、artifact upload 及 Pages deploy 全部完成。
- 注意：CI 首次 run #293（run ID 52774652750）因 4 個新中文 UI 字串缺少英文翻譯而失敗；已補入 v2/data/i18n/en.json，重開 PR 觸發 #294 後全部通過。



## P3 第一批：首頁主視覺、控制台層級及全站主要導航（已合併部署；P3 持續進行）

### 本輪目標與完成內容
- 首頁主標題更新為「人類從未停止尋找答案」，副標題為「也許，我們並不孤單。」；保留原有 FLIR1 美國海軍公開影片定格作主視覺，明確標示其為官方影片畫面，點擊可進入對應 FLIR1 影片卡。沒有將畫面物體身份或外星來源寫成已確認。
- 首頁補充簡短定位文字：探索全球 UAP 事件、真實影像、官方公開檔案與民間歷史主張；保留來源脈絡，不以真假二分簡化未解事件。
- 保留首頁搜尋、四個主要快捷入口（事件、圖片、影片、檔案）、時間線／形態／研究次級工具、隨機事件入口及可展開的資料分析。快捷卡片由大型數字主導改為標題／用途優先，數量改為低調輔助資訊；首頁裝飾性雷達動畫收起，減少「軍事監察台」及過度儀表板感。
- 頂部導航由 10 個項目收斂為五個主要目的地：
  1. 首頁
  2. 探索事件
  3. 影像館（圖片／影片由媒體總覽進入）
  4. 檔案庫（文件及報告入口）
  5. 世界地圖
- 時間線、飛行器形態及研究方法保留為探索區次級入口，不刪除頁面或功能。
- 手機底部導航同步為上述五個主要目的地，並修正圖片／影片子頁及檔案子頁的 active navigation 標示。
- 首頁桌面／手機版排版更新；FLIR1 圖像改為完整比例顯示（contain），可見影片入口提示，保留來源 caption；加入 reduced-motion 規則。
- 英文翻譯已加入 v2/data/i18n/en.json；共享 asset version 更新為 20261230p3a，Service Worker cache version 更新為 uap-v2-20261230-p3-homepage-nav-v1。

### 修改檔案
- v2/tools/build_site.py：主要導航、手機底部導航、首頁 Hero、快捷卡片及次級工具入口。
- v2/assets/css/main.css：首頁視覺層級、主圖完整比例、響應式版面及 reduced-motion。
- v2/data/i18n/en.json：新標題、副標題、首頁說明及導航翻譯。
- v2/tools/build_site.py：asset／Service Worker cache version。

### GitHub 執行紀錄
- PR #192：https://github.com/fung2222/uap-investigation/pull/192，已 squash merge。
- Merge commit：4d77698a37edf8b6164094d2b26b31b64e745af7。
- CI #297（run ID 52776909938）success：JavaScript syntax check、雙語靜態頁面重建及 validator 全部通過。
- Pages Deploy #216（run ID 52776988016）success：雙語頁面重建、artifact upload 及 GitHub Pages deployment 全部完成。

### 本輪範圍及限制
- 沒有新增或生成任何 UAP 證據圖片；FLIR1 仍標示為美國海軍公開影片定格，不代表畫面物體身份已確認。
- 沒有更改事件事實、媒體 records、來源 ID、原始媒體檔案或授權 metadata。
- 沒有更改 Android／AAB／versionCode／Billing／Play Console。
- CI 已確認雙語頁面可成功重建及資料驗證；尚未完成真實桌面瀏覽器、Android 手機、窄螢幕及深淺色實際目視驗收，集中留待 P5。
- P3 尚未完成。本輪完成首頁與主要導航第一批；下一輪繼續統一事件頁、圖片庫、影片庫、文件／報告頁的視覺層級、卡片、間距、標題及手機版閱讀體驗，避免破壞各頁既有功能。



## P3 完成：首頁、全站導航、事件探索、影像館、影片庫及檔案庫視覺整理（已合併部署）

### P3 第一批：首頁及主要導航
- PR #192 已合併；merge commit `4d77698a37edf8b6164094d2b26b31b64e745af7`。
- CI #297（run ID `52776909938`）success；Pages Deploy #216（run ID `52776988016`）success。
- 首頁主標題「人類從未停止尋找答案」、副標題「也許，我們並不孤單。」；保留真實美國海軍 FLIR1 公開影片定格作主視覺，標明影片來源及連結，未將畫面物體身份或外星來源寫成已確認。
- 保留首頁搜尋、事件／圖片／影片／檔案快捷入口、時間線／形態／研究次級工具、隨機事件入口及可展開資料分析；降低大型數字和裝飾性雷達動畫造成的控制台感。
- 頂部及手機底部導航統一五個主要目的地：首頁、探索事件、影像館、檔案庫、世界地圖；時間線、形態、研究等仍保留為次級入口。
- PR #193 已合併，記錄第一批範圍、CI 及部署結果。

### P3 第二批：全站主要內容頁視覺一致化
- PR #194：https://github.com/fung2222/uap-investigation/pull/194，已 squash merge。
- Merge commit：`dbb30a8dfafe24a3e8559f31fa4d87623ddd1840`。
- CI #300（run ID `52778380688`）success；JavaScript syntax、雙語頁面重建及資料／生成頁 validator 全部成功。
- Pages Deploy #218（run ID `52778469072`）success；靜態頁面重建、artifact upload 及 GitHub Pages deployment 全部成功。
- `v2/assets/css/main.css`：統一事件探索、事件卡片、圖片卡片、影片播放器、文件摺疊卡及頁面標題的排版節奏、留白、字級、資訊密度和響應式行為。
- 事件頁／分類入口：標題、說明文字、分類卡及事件卡的閱讀層級更清楚；不改篩選條件、事件數據及分類定義。
- 圖片庫：維持完整圖片比例及 Lightbox，改善卡片間距、caption、來源連結及手機單欄閱讀。
- 影片庫：改善分類標題、16:9 播放器容器及結構化媒體 metadata 顯示；播放器仍不自動播放。
- 文件庫：改善文件摺疊清單、發布機構／文件類型 metadata、摘要、相關事件及來源連結的換行和手機閱讀。
- 影像館入口：重新定位為「影像館」，清楚分流影片庫及圖片庫，並明確解釋官方影片截圖、官方檔案照片、文件影像、未核實目擊者影像及地點背景照片的不同角色；公開可瀏覽不等於可自由再使用。
- 英文翻譯已補齊；asset version 更新為 `20261230p3b`；Service Worker cache version 更新為 `uap-v2-20261230-p3-complete-v1`。

### 編輯及範圍保護
- 沒有修改任何事件事實敘述、來源記錄、證據分類、影像／影片原始檔、授權 metadata 或文件內容。
- 地點背景照片仍明確只作背景用途；未核實目擊者影像仍標示未核實；官方公開影像不代表畫面物體身份已確認。
- 沒有新增 AI 生成 UAP 證據圖片。
- 沒有更改 Android、AAB、versionCode、Billing 或 Play Console。

### P3 完成定義及尚待驗收
- P3 原定網站視覺與內容頁體驗優化範圍已完成，雙語建置、既有資料 validator、CI 及 Pages deployment 全部成功。
- 尚未做真實桌面瀏覽器及 Android 真機的目視／互動驗收，包括窄螢幕斷行、深淺色對比、Lightbox 互動、影片實際播放及頁面捲動；集中留待 P5，不把靜態 CI 當作真機測試。
- 下一階段可按整體路線進入 P4；P5 再統一完成真機及跨尺寸視覺驗收。



## P4 第一批：獨立報告庫及探索工具入口（已合併及部署）

### 主要修改
- PR #196：https://github.com/fung2222/uap-investigation/pull/196，已 squash merge。
- Merge commit：`83d5d8ca8b370fb4a10fe5962f09fb4b50ac907b`。
- `v2/tools/build_site.py`：由同一份 `documents.json` 生成兩個互不重複的瀏覽入口：
  - `reports/index.html`：只顯示 `document_type == report` 的 82 份報告。
  - `documents/index.html`：只顯示其餘 21 份聲明、聽證會、檔案、文件庫、網頁及音訊／影片紀錄。
- 報告庫新增標題／發布機構／摘要全文搜尋及由現有報告資料動態產生的發布年份篩選；不另建報告 JSON，不複製文件記錄。
- `explore.html` 增加報告庫及一般檔案庫兩個清楚入口，並保留時間線、世界地圖、形態／現象、研究指南、方法論及來源索引。
- 時間線中的報告項目連到報告庫；其他非報告文件連到一般檔案庫。
- 世界地圖補充說明：座標為區域近似位置；地圖沒有 marker 不代表當地沒有傳聞，只代表目前沒有可用可靠座標。
- 形態圖鑑補充說明：只按目擊者／公開資料中的外觀描述分類，不把形態當成已確認飛行器類型；資料不足不強行分類。
- 新增 `v2/assets/js/reports.js` 及相應響應式 CSS；更新 asset version `20261230p4a`、Service Worker cache `uap-v2-20261230-p4-report-library-v1`。
- `v2/tools/validate.py` 現會分別檢查 82 份報告及 21 份非報告文件的卡片、來源關聯與 canonical IDs，防止兩個入口漏項或重複。

### 驗證
- CI #305（run ID `52780520015`）success：JavaScript syntax、中文／英文靜態頁重建、資料及 HTML validator 全部成功。
- Pages Deploy #220（run ID `52780616837`）success；靜態頁重建、artifact upload 及 GitHub Pages deployment 全部成功。
- 本輪沒有修改 48 宗事件事實、103 份文件的原始內容、199 項來源、媒體角色／權利或任何原始媒體檔案。
- 沒有新增缺乏來源的民間傳說個案；民間事件／傳說內容擴充仍需逐項提供可追溯來源，保留爭議與未解，不作真假二分。
- 沒有更改 Android、AAB、versionCode、Billing 或 Play Console。

### P4 下一批
1. 盤點現有民間傳說／主張事件及其來源，選出可補充的歷史重要個案；只在有可追溯資料時新增，不為湊數量而添加。
2. 讓形態圖鑑由 canonical `shape_tags`／事件資料動態生成或檢查關聯，減少固定 ID 清單造成漏項。
3. 檢查地圖及時間線的篩選、定位精度、報告／事件連結及空狀態，改善使用體驗而不推定座標。
4. 進一步整理報告／一般檔案入口的搜尋、年份、機構及語言資訊；保持一份 canonical 文件記錄。
5. P4 完成後才進 P5 真機及跨尺寸驗收。

## P4 整合批次：形態圖鑑、民間主張索引、地圖／時間線及雙檔案庫篩選

### 本輪範圍
- 形態圖鑑由 events.json 的 shape_tags 動態生成，不再依賴手動固定事件 ID 清單；同一事件可出現在多個分類，資料不足者保留未分類。
- 民間傳說與主張頁面改由 collections: civilian_lore_claims 動態列出現有事件；此集合表示內容脈絡，不代表事件已證實。
- 文化史生物／形象傳說獨立展示，明確不是事件分類或本站確認的生物。
- 世界地圖加入地區、國家／地區、年份及資料集合篩選；仍只使用現有座標，沒有新增或推算座標。
- 時間線將報告與其他文件分開篩選；報告連結指向 reports/index.html#ID，其他文件仍指向 documents/index.html#ID。
- 報告庫及一般檔案庫共用搜尋、年份、發布機構及語言篩選；metadata 直接讀取 documents.json。
- validate.py 增加 P4 檢查：形態標籤覆蓋、民間集合區塊、時間線文件目標、地圖控制項、兩個檔案庫篩選及英文鏡像頁。
- 本輪補充兩宗有可追溯檔案來源的歷史個案（UAP-049、UAP-050）；未把僅有單一弱來源或未完成核實的其他傳說強行加入 canonical event 清單。
- 沒有更改事件事實、來源 URL、日期、座標、證據等級、媒體角色／權利 metadata 或原始媒體檔案；沒有更改 Android／AAB／versionCode／Billing／Play Console。

### 驗證狀態
- PR #198 的 CI #322（run ID `52786014689`）成功：JS syntax、中文／英文頁面重建及 `validate.py` 全部通過。
- 真實桌面／手機互動、地圖篩選視覺、深淺色及各種斷點留待 P5；靜態 CI 不等於真機驗收。
### P4 歷史個案擴充：Socorro 與 Betty／Barney Hill（2026-12-30）
- 新增 UAP-049「Socorro 事件 — Lonnie Zamora，1964」：使用 FBI 1964 年同期文件、Project Blue Book 個案檔案鏡像及 NARA Project Blue Book 檔案說明。USAF 個案卡「Other: Unidentified」只表示未能識別，不代表確認外星來源；FBI 文件是報告及調查記錄，不是 FBI 對物體身份的結論。未填精確座標。
- 新增 UAP-050「Betty 與 Barney Hill 事件 — 新罕布什爾州，1961」：以 University of New Hampshire 的 Hill Papers 檔案介紹及 Boston Public Library 的同期報道／檔案指引作來源。明確區分 1961 年天空光點目擊、後續催眠訪談及外星綁架解讀；檔案存在不等於綁架主張獲證實。未填精確座標。
- 新增 5 項來源記錄，`events.json` 由 48 增至 50；`sources.json` 由 199 增至 204；`documents.json` 保持 103。
- 兩宗均列為歷史重要民間主張脈絡；Socorro 同時屬官方紀錄，Hill 屬 witness claim。沒有將未解或具爭議故事排除；沒有虛構座標、原始影像或官方結論。

### P4 個案頁標籤及時間線校正
- 修正 UAP-049 的證據類型，移除沒有直接對應來源的 media_report；將 Socorro 的 Project Blue Book 年份級結論置於具體日期之前。
- 修正 UAP-050 的事件時間線，按 1961、1964、1965、2006 的時間次序排列。
- 事件頁的「官方紀錄／官方調查結果」標籤改為依 `official_records` 集合動態顯示；只有民間主張集合的個案使用「資料檢視」，避免將 Hill 事件誤標為官方紀錄。


### P4 最終驗收及部署紀錄
- P4 主體 PR #198 已合併，CI #322 成功，Pages Deploy #222 成功。
- P4 個案校正 PR #199 已合併，CI #326 成功，Pages Deploy #223 成功。
- 最新 canonical 統計：50 宗事件、204 項來源、103 份文件、18 段影片；官方紀錄集合 35 宗、民間傳說與主張集合 37 宗、兩者重疊 22 宗。
- 形態圖鑑現有 11 個有標籤分類，18 宗事件保留未分類；不推測未知外觀。地圖只繪製有可靠區域座標的事件；UAP-049 與 UAP-050 均未提供精確座標。
- P4 範圍完成。下一階段 P5：真實手機／桌面瀏覽器互動驗收、深淺色、地圖篩選、報告／文件篩選、時間線操作、Lightbox 及影片播放。

- Hill 個案的催眠訪談不再標註未有本輪來源直接支持的 1964 年份；UNH 特藏文章標註 2021 年，Boston Public Library 文章日期更新為 2025-10-30。
