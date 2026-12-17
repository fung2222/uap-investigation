# UAP Intelligence 2.0 — Android / Capacitor 路線圖

最後更新：2026-12-18

## 現狀（已為 App 做好嘅準備）

- 純靜態、全部相對路徑（`v2/` 可以直接搬去 Capacitor `www/`）。
- 資料全部係 JSON（`v2/data/*.json`），搜尋／篩選／時間線／地圖全部前端做，唔需要伺服器。
- 本機儲存經 `v2/assets/js/storage.js` 嘅 `UAPStore` 介面（收藏、最近閱讀）；換成 Capacitor Preferences 只需改一個檔。
- PWA manifest + service worker 已齊（離線外殼；HTML/JSON network-first，避免官方資料過期）。
- 廣告位未加入；`gallery` / 事件頁留咗位置，將來用獨立 component + feature flag。

## Phase 6 步驟（建議次序）

1. `npm init` → 裝 `@capacitor/core @capacitor/cli @capacitor/android`。
2. `capacitor.config.json`：`appId: "com.fung2222.uapintelligence"`、`appName: "UAP Intelligence"`、`webDir: "www"`（copy `v2/`）。
3. `npx cap add android`；`AndroidManifest` 只留必要權限（預設唔需要 INTERNET？WebView 要 load 本地檔案，如用远程就唔好）。
4. `targetSdk` 跟 Play 最新要求（寫呢份嗰陣係 36）；AAB 用 upload key 簽名（參考 `pdf-zoom-webapp` skill → `references/android-aab-build.md`）。
5. 加入 AdMob（**先 test ID**）：
   - `@capacitor-community/admob` 或 `capacitor-google-mobile-ads`（上架前先確認最新相容版本）。
   - 只喺 banner 位出廣告；唔好用插頁打斷閱讀。
   - Web 版永遠唔顯示假廣告。
6. 私隱政策要更新：講明 AdMob 收集資料、廣告 ID 聲明（Data safety 表要填）。
7. Play Console：建立 app、商店素材（用 `v2/assets/brand/` 同截圖）、內容分級、Data safety、封閉測試 12 人 × 14 日。

## 待辦（App 化之前）

- [ ] 圖片 WebP 化 + srcset（現時 3 張 poster 已經係 WebP）
- [ ] 事件頁「收藏」列表頁（現時只用 cases 頁嘅「只看收藏」filter）
- [ ] 離線下載指定事件（可選）
- [ ] 深色／淺色主題跟系統（已做，加手動切換按鈕）
