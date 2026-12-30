# UAP 機密資料庫 — 現行交接文件

> **唯一現行交接入口。** 更新日期：2026-12-30
> Repo：https://github.com/fung2222/uap-investigation （`main`，最新 `d5fb477`）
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
| 事件 | 42 |
| 文件紀錄 | 103 |
| 來源 | 165 |
| 影片 | 18 |
| 官方 still（images） | 4 |
| 背景／場合圖片（context_images，全部 WebP） | 38 |
| 英文翻譯字典 key | 2,020 |
| HTML（中＋英，含 404） | 114 |

## 2. 先讀文件

1. **本文件** — 現況、待辦、工作流程。
2. `docs/ARCHITECTURE.md` — 資料流、生成器、部署。
3. `docs/DATA-POLICY.md` — 來源、狀態、授權、內容紅線。
4. `docs/BRAND-GUIDE.md` — 品牌及視覺。
5. `docs/PAID-PDF-PLAN.md` — 將來一次性買斷 PDF 大綱（**計劃中、未實行**）。

舊文件已刪除（內容已整合，git history 可查）：`ANDROID-ROADMAP.md`（Capacitor 路線已被 TWA 取代）、
`UAP-INTELLIGENCE-2.0-HANDOVER.md`、`COMPLETION-REPORT-2026-12-18.md`、`CONTENT-AUDIT.md`、
`HANDOVER-FOR-REVIEW-2026-12-18.md`、`v2/docs/*`（APP-ICON-HANDOVER、MEDIA-COVERAGE-AUDIT、VISUAL-REDESIGN-HANDOVER）。

## 3. 架構與檔案責任

- `v2/data/*.json` — 唯一資料來源（events 42／documents 103／sources 165／media：videos 18、images 4、context_images 38／i18n/en.json）。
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
| 目前版本 | **1.0.2 (3)** — 已上載封閉測試，審核中（2026-12-19）；上一版 1.0.1 (2) 已向測試員提供 |
| 封閉測試 | Alpha track，已選「Internal testers」＋「親友測試」清單；地區 178 |
| 測試員 | **1 / 12**（已選擇加入）；需要 **12 位不重複 + 連續 14 日**才可申請正式版 |
| opt-in | https://play.google.com/apps/testing/com.fung2222.uapintel |
| 商店 | https://play.google.com/store/apps/details?id=com.fung2222.uapintel |
| Upload key 備份 | `/opt/data/backups/uap-uploadkey-20261219/uap-upload.jks`（README.txt 有 password） |
| Upload key SHA-256 | `D0:FA:4D:D5:75:4C:F8:E4:04:8E:87:1B:14:E3:15:1A:9A:61:5D:A6:53:F9:68:77:77:BB:7A:47:24:3A:FC:36` |
| 數位資產連結 | https://fung2222.github.io/.well-known/assetlinks.json（package `com.fung2222.uapintel`） |
| AAB 建置 | Windows 機 bubblewrap；icon 由 `v2/assets/brand/icon-512.png`；name／launcherName「UAP 機密資料庫」 |

Play Console 狀態（2026-12-19）：應用程式內容 10 項已完成；商店資訊已填（圖示、feature graphic、
4 張 1080×1920 截圖、文案）；**AI 素材聲明：無**；資料安全：不收集任何資料；廣告：無。
商店圖像（icon 第 3 版／feature graphic／截圖）與 1.0.2 (3) 一併送審。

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
- 注意：versionCode 1–4 已用；下一個用 5。
- 建 AAB 方法（NAS，bubblewrap）：見 skill `uap-intelligence-webapp`「Play Billing「支持本站」HK$18（2026-12-27）」。

## 5b. 2026-12-28：修正「支持 HK$18.000000」價格顯示

- 問題（A2 真機 Play 付款測試發現）：「支持本站」按鈕文字顯示「支持 HK$18.000000」。
- 原因：`v2/assets/js/support.js` 的 `fmt()` 直接輸出 Play `price.value` 原字串（HKD 為 `18.000000`）。
- 修正：`fmt()` 改用 `Intl.NumberFormat(style:currency)` → 「HK$18.00」；`ASSET_VER` `20261227a`→`20261228a`；`sw.js` VERSION → `uap-v2-20261228-pricefmt`（⚠️ `v2/sw.js` 由 `build_site.py` 的 `build_sw()` 模板重新產生，要改模板唔係直接改 `sw.js`，否則下次 rebuild 會被覆蓋）。
- 驗（Playwright stub `getDigitalGoodsService`）：zh「支持 HK$18.00」／en「Support HK$18.00」；無 JS error。
- 只改網站（TWA 載入網站）；**冇改 AAB／versionCode**（仍 1.0.3 (4)）。

## 6. 網站重點功能（現況）

- 控制台首頁（`v2/index.html`）：「你想查看哪一項？」六格入口；雷達背景＋光點。
- 新聞式首頁 `home.html`；影片庫 18；圖片庫 42（手機單欄相簿式）；事件 42；文件 103（風琴）。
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

**P0 — 上架**
- 等 1.0.2 (3) 審核 → Roy 手機更新 → 確認桌面 icon／名稱為「UAP 機密資料庫」。
- 12 位測試員 × 14 日 → 申請 production access → 正式上架。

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
- GitHub Pages Deploy run：合併後待確認；不可將 PR CI 當作部署完成。

### 後續方向
1. 下一輪檢查現有圖片庫的照片真實性、圖片角色、來源及授權標籤；目前 38 張 context_images 角色統計：5 official_archive_photo、3 document_image、9 witness_image_unverified、19 location_context_photo、2 official_video_still。優先挑選真實歷史照片及可追溯原始影像，不使用 AI 圖冒充紀錄。
2. 研究並整理具廣泛歷史認知及多方資料支持的 UAP 事件；不以政府正式確認作唯一收錄條件，但必須區分事件紀錄、目擊說法、證據強度、官方立場及未證實推論。
3. 保持輕量驗證；避免為純視覺小改動重複執行繁複功能測試。
