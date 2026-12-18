> **歷史文件（已被現行交接取代）**：本檔只保留當時審核／設計背景；數量、待辦及指示可能過時。現行狀態請讀 [PROJECT-HANDOVER.md](PROJECT-HANDOVER.md)。

# 完成報告 — UAP 機密資料庫 v2.1 審核回合（2026-12-18）

> 寫畀 Roy（唔識技術，用廣東話）同下一位 AI 睇。呢份報告記錄 2026-12-18 呢一輪做咗咩、點證明、仲有咩未做完。
>
> 檔案位置慣例：跟返 `docs/` 入面已有嘅日期報告（`HANDOVER-FOR-REVIEW-2026-12-18.md`、`UAP-INTELLIGENCE-2.0-HANDOVER.md`），用 `docs/COMPLETION-REPORT-2026-12-18.md`。

## 1. 今輪做咗咩（總覽）

呢一輪係跟住 GitHub Issue #18（[V2.1 審核基線](https://github.com/fung2222/uap-investigation/issues/18)）逐項執，總共 10 個 PR（#19–#28），全部已經合併入 `main`，每個 PR 嘅 CI `validate-v2` 全部 pass。無改版本號、無加 tag、無改品牌、無改 Play Store 設定。

完成時網站數字（喺 `main` 親身跑過三次指令得出，見第 3 節）：**29 個事件、74 個來源、34 份文件、18 段影片、4 張獨立圖片、86 頁 HTML**。

## 2. 每個 PR 逐個講

| PR | 改咗咩 | 狀態 / CI |
|----|--------|-----------|
| [#19](https://github.com/fung2222/uap-investigation/pull/19) 修 hreflang 網址 + 首頁寫死數字 | 英文版 hreflang 缺咗一個「/」，會指去錯頁（例如 `/v2/enindex.html`），而家指返啱 `/v2/en/index.html`。首頁同事件列表唔再寫死數字，改自動計數（當時 25 個事件、18 段影片）。影片庫簡介由錯嘅 15 段改返 18 段。UAP-004 一頁之前顯示晒全部 18 段影片，而家只顯示返 FLIR1、GIMBAL、GOFAST 三段。英文翻譯補咗 6 條。 | 已合併 2026-12-18 02:41 UTC；CI `validate-v2` pass |
| [#20](https://github.com/fung2222/uap-investigation/pull/20) PURSUE Release 09（2026-12-11 嗰批） | 加咗 UAP-026（1952 年華盛頓地區 9 份檔案 D215/218/226/233/245/250/251/258/261，`official_record`）同 UAP-027（D276 Smoke Object，`witness_claim`，日期地點未確認）。加咗 11 份文件（9 份 1952 檔案 + D276 + Samford 記者會錄音 PR171/PR172，新加 `audio_record` 文件類型）同 12 個來源。呢個 PR 之後事件 25 → 27 個，來源 66 個，文件 34 份。war.gov 嘅 PDF 回 403（`blocked_automated`，唔係死鏈）；DVIDS 錄音頁同 UAP Ledger 索引回 200。兩個新事件無用任何未經核實嘅圖，顯示 NO VERIFIED EVENT IMAGE。 | 已合併 2026-12-18 02:48 UTC；CI `validate-v2` pass |
| [#21](https://github.com/fung2222/uap-investigation/pull/21) 加見證者事件 UAP-028、UAP-029 | UAP-028 智利 CEFAA 海軍紅外線影片 2014（`witness_claim`）：2014-11-11 海軍直升機拍攝，CEFAA 研究兩年後 2017 年公開列為未確認現象；同時記錄咗獨立分析話極可能係 Iberia 航班 IB6830，CEFAA 至今無修訂分類。UAP-029 Aguadilla 紅外線影片 2013（`witness_claim`）：2013-04-25 CBP 拍攝；SCU 逐格分析同 AARO 2025-03-20 結論（25-P-0553，話係孔明燈，中等信心）兩邊都記錄，唔話邊個啱。兩個都無聲稱官方結論。來源全部喺 2026-12-18 即場 check 過。 | 已合併 2026-12-18 02:55 UTC；CI `validate-v2` pass |
| [#22](https://github.com/fung2222/uap-investigation/pull/22) UAP-011 補官方來源 | UAP-011（AATIP / AAWSAP）之前只得 Wikipedia 做來源，但狀態係 `official_record`，唔合理。補咗 AARO《歷史記錄報告》2024（AARO HRR 2024）同佢喺美國國家檔案館（NARA）嘅副本（2026-12-18 驗證到 HTTP 200；國防部原版回 403，唔係死鏈），再加 DOW-UAP-D110（AAWSAP 目標說明書，2008-07-18，PURSUE Release 06）。Wikipedia 留低只做背景參考。`status_note` 加返澄清：AAWSAP 係 DIA 成立嘅計劃，AATIP 只係個名，從來唔係正式國防部計劃。狀態維持 `official_record`，無升級任何聲稱。 | 已合併 2026-12-18 02:59 UTC；CI `validate-v2` pass |
| [#23](https://github.com/fung2222/uap-investigation/pull/23) UAP-023 換返啱地點嘅相 | UAP-023（2023-04-19 參院軍事委員會 AARO 聽證會）之前用咗五角大樓航拍相做地點相，但聽證會喺 Russell 參議院辦公大樓 SR-232A 房開，唔係五角大樓，地點錯咗。換咗做已核實嘅 Kirkpatrick 喺 2023-04-19 聽證會作供嘅相（Defense.gov 官方聽證影片截圖，公有領域），角色標籤 OFFICIAL ARCHIVE PHOTO，並寫明唔係 UAP 目擊片段。五角大樓相繼續留喺 UAP-011/016/025，嗰啲無郁過。 | 已合併 2026-12-18 03:01 UTC；CI `validate-v2` pass |
| [#24](https://github.com/fung2222/uap-investigation/pull/24) 圖片角色標籤 + 驗證器檢查 | 4 張獨立圖片（FLIR1、GIMBAL、GOFAST、Aguadilla 靜幀）全部補返角色 `official_video_still`（每張都係官方公開影片抽出嚟嘅幀）。`validate.py` 新加檢查：獨立圖片一定要有有效角色、識得嘅事件同來源；每個事件附帶嘅圖都要有有效角色；無影片又無圖嘅事件，生成頁面要顯示 NO VERIFIED EVENT IMAGE。檢查本身試過：整爛個角色會令驗證失敗（即係道閘真係有用）。全站 25 張圖角色全部有效。 | 已合併 2026-12-18 03:04 UTC；CI `validate-v2` pass |
| [#25](https://github.com/fung2222/uap-investigation/pull/25) 英文翻譯審核（en.json） | 抽查咗 40+ 條英文翻譯對返中文原文（事件、影片、圖片、狀態標籤、介面字串），再加自動掃描搵漏咗嘅中文、數字唔啱、雙空格。修咗 13 處：UAP-028/029 meta 描述英文版斷咗句（截到一半、漏咗「9 分 12 秒」等）補返完整；UAP-026/027 狀態標籤寫法統一返（Official record / Witness claim）；「11 段官方影片」錯譯做 15 段改返 11；幾段聽證影片 alt 漏咗事實（拍攝日期、邊個講、片長）補返；「U.S. DoW」改返「U.S. Department of War」；23 處 bare「US」改返「U.S.」。中文原文一隻字都無郁。 | 已合併 2026-12-18 03:09 UTC；CI `validate-v2` pass |
| [#26](https://github.com/fung2222/uap-investigation/pull/26) 影片資料核實（18 段全部） | 18 段影片逐段對返官方來源（Wikimedia Commons、國防部 2020-04-27 公布、NAVAIR FOIA / DVIDS、PURSUE Release 08 官方 ZIP）。14 段 Commons 原片重新下載用 ffprobe 量過，片長同託管檔案完全吻合，全部標公有領域。修咗 3 個片長寫錯：PR102 36 秒 → **37 秒**、PR110 27 秒 → **23 秒**、PR117 16 秒 → **17 秒**（以實際檔案為準，唔係照報告文字）。PR026 寫清楚係一段 43 秒影片顯示靜幀，唔係本身係靜幀。無一段影片係無法核實，無一段要標 source_pending。 | 已合併 2026-12-18 03:14 UTC；CI `validate-v2` pass |
| [#27](https://github.com/fung2222/uap-investigation/pull/27) 手機 390px 選單穿透問題 | 用真 headless Chromium（Playwright，390×844）逐頁 render 檢查 15 頁：無橫向溢出、對比度無真失敗、右上角得返 Search + Menu 兩個掣無變。搵到一個真問題：390px 時選單抽屜闊 340px，右邊留低 50px 無遮住嘅頁面，撳嗰條邊會撳到後面啲掣（親身驗證到：撳 x=375 會撳中「搜尋檔案」掣跳去 search.html，選單仲開住）。修法：加咗一塊 `.nav-scrim` 遮罩（z-index 250，抽屜係 300），撳遮罩會閂選單；修完再驗證：撳嗰條邊只會閂選單，唔會跳頁；Esc 照閂到；選單連結照去到。 | 已合併 2026-12-18 03:21 UTC；CI `validate-v2` pass |
| [#28](https://github.com/fung2222/uap-investigation/pull/28) 來源連結狀態大掃除 | 將 Issue #18 §7 逐項對返 PR #19–#27，最後搵到一項未做：6 個來源連結狀態過時。2026-12-18 用 curl（瀏覽器 UA）即場覆 check 晒全部 74 個來源，修咗 6 個：參院聽證頁由 403 改返 200（原來直接去到）；4 個 aaro.mil 由「unreachable」改返 403 `blocked_automated`（伺服器有回應，只係擋自動抓取，從來唔係去唔到）；NAVAIR FOIA 由 200 改返 403（而家擋自動抓取）。其餘非 ok 來源覆核無變。Wikipedia/Wikimedia 期間出現 429 係呢部 VM 對外限流，頁面本身經搜尋索引確認仲在生，留返 ok，唔當死鏈。 | 已合併 2026-12-18 03:28 UTC；CI `validate-v2` pass |

## 3. 測試證明（喺 `main` 親身跑過）

2026-12-18 約 11:29 HKT，喺 `main`（commit `9841d87`，即 PR #28 合併後）跑：

```text
$ python3 v2/tools/build_site.py
wrote 42 pages (+manifest, sw, robots, sitemap)

$ python3 v2/tools/build_en.py
wrote 43 English pages
（再數一次 "MISS:" 行數：0，即係英文翻譯 0 缺字）

$ python3 v2/tools/validate.py
events=29 sources=74 documents=34 videos=18 images=4 html=86 internal_refs=2966
OK — all checks passed
```

- 三條指令全部綠色，`validate.py` 顯示 OK — all checks passed。
- `build_en.py` 0 MISS（無缺翻譯字串）。
- 每個 PR 合併前都跑過同一組三條指令，全部綠色先至合併；每個 PR 嘅 CI `validate-v2` 亦都 pass（第 2 節每行有記錄，全部喺 `gh pr checks` 核實過）。
- PR #27 額外有 headless Chromium 真機 render 驗證（390px，15 頁），唔係淨係睇代碼。
- PR #26 額外有 ffprobe 實測 14 段原片片長。

## 4. 仲未做完嘅嘢（只列核實到嘅）

以下每一項都係對住數據檔案 / PR 記錄核實過，唔係估：

1. **PURSUE Release 09 仲有 70 個檔案未入站。** 成批有 81 個檔案（78 份文件 + 3 段錄音），PR #20 只加入咗 11 份（9 份 1952 檔案 + D276 + PR171/PR172 錄音），其餘 70 個（包括 D214 等檔案、FAA、NARA、PR173 相關）未入站。原因：今輪範圍只包 1952 華盛頓區檔案、D276 同 Samford 錄音；其餘要逐份核實先可以加，唔可以一次過倒晒入去。
2. **Release 09 影片 ZIP（645MB）未下載。** 記錄喺 `docs/HANDOVER-FOR-REVIEW-2026-12-18.md` §6，今輪無做到；可以抽段上站，但要另外處理。
3. **UAP-015 同 UAP-020 狀態係 `source_pending`，係特登留住。** 核實自 `v2/data/events.json`（全站得呢兩個係 `source_pending`）：
   - UAP-015（USS Kidd 附近目擊記載 — 2021）：原有站內來源連結已失效；未搵到可公開查閱嘅官方文件或可靠報道。
   - UAP-020（Pine Bush 地區目擊記載 — 1980–2000 年代）：舊站來源已失效；未搵到可公開查證嘅完整紀錄。
   - 兩個都係「搵唔到可信來源，寧願標明未有來源，都唔作故仔」——唔係漏咗做，係政策。
4. **ODNI 2021 初步評估 PDF 喺呢部 VM 驗證唔到。** `v2/data/sources.json` 記錄：「自動檢查被站點阻擋（403）」。文件本身存在（dni.gov 連結），但呢部機自動抓取會被擋，要用人手瀏覽器先開到。唔可以當佢係死鏈。
5. **手機 390px 未做真機重測。** PR #27 用 headless Chromium 驗證過，但 PR #28 記錄咗：呢個環境無真手機可以重測。遮罩修復喺模擬器度驗證咗，真機效果未確認。
6. **CEFAA 官方網站無直接來源連結。** UAP-028 嘅來源係 HuffPost 報道、IPACO 報告、Skeptical Inquirer，CEFAA 影片本身無本地存檔（版權未明，只用連結）。CEFAA 官方網站無喺來源清單入面，未有直接核實途徑。
7. **Android / Play Store 嗰啲未做。** 記錄喺 `docs/HANDOVER-FOR-REVIEW-2026-12-18.md` §6：Capacitor Android 封裝、AdMob（只可用 test ID 至正式上架）、Play Store listing、Data safety、截圖、AAB。今輪無掂過，唔係呢輪範圍。
8. **舊站已刪除（PR #14），同原 brief「保留舊站」有出入。** 呢個係之前嘅決定，Roy 已經知。列喺度係為咗唔好有人以為舊站仲喺度。

## 5. 交俾下一位 AI：由邊度開始

**先讀呢啲（順序）：**

1. 呢份報告（`docs/COMPLETION-REPORT-2026-12-18.md`）— 今輪做咗咩、仲爭咩。
2. `docs/HANDOVER-FOR-REVIEW-2026-12-18.md` — 第二位 AI 審核嘅交接文件，入面有已知問題清單同審核清單。
3. `docs/DATA-POLICY.md` — 資料政策：咩可以寫、咩唔可以寫、來源狀態點標（403 係 `blocked_automated`，唔係死鏈）。
4. `docs/BRAND-GUIDE.md` — 品牌同介面規矩。
5. `docs/UAP-INTELLIGENCE-2.0-HANDOVER.md` — v2 整體交接。
6. GitHub Issue #18（https://github.com/fung2222/uap-investigation/issues/18）— 呢輪審核基線，§7 逐項而家已全部處理完（PR #28 最後掃過一次）。

**由邊度開始做下一輪：** 第 4 節嘅未做完清單，頭一位係 Release 09 其餘 70 個檔案——逐份對住官方 Release 09 索引核實，先至加，唔好一次過倒晒入去。跟住係 Release 09 影片 ZIP（645MB）抽段、同埋 UAP-015 / UAP-020 搵唔搵到新來源。

**紅線（唔可以踩）：**

- 唔可以作任何事件、日期、檔案編號、座標、結論——無來源支持嘅嘢唔寫。
- 狀態唔可以撈亂：`official_record`、`witness_claim`、`unresolved`、`explained`、`research_hypothesis`、`source_pending` 各有定義，唔可以因為想好睇而升級。
- 唔可以寫 `TS//SCI//NOFORN`，唔可以寫「已被證實」「官方確認」呢類字眼，除非真係有官方結論。
- 唔可以加徽章（badges），唔可以用 AI 圖做證據。
- UI 唔可以用 emoji；深色模式係預設；品牌「UAP 機密資料庫」唔改；右上角得 Search + Menu 兩個掣。
- 唔可以 bump 版本、加 tag、改 Play Store 設定。
- 流程：一個題目一個 branch、一個 PR；commit 之前三條指令（`build_site.py`、`build_en.py`、`validate.py`）要全綠 + 0 MISS；等 CI `validate-v2` pass 先合併；永遠唔可以直接改 `main`，永遠唔可以 force push。

## 6. 完成時網站狀態

- `main` 最新 commit：`9841d87` — Merge pull request #28 from fung2222/sweep-issue18-remaining（2026-12-18）。
- 最終數字（`validate.py` 喺 `main` 跑出嚟）：**events=29、sources=74、documents=34、videos=18、images=4、html=86、internal_refs=2966，OK — all checks passed**。
- PR #19–#28 全部已合併，CI `validate-v2` 全部 pass；`build_en.py` 0 MISS。
- Issue #18 §7 嘅 8 項審核清單，PR #28 最後掃過一次，全部已處理（見 PR #28 描述逐項記錄）。
