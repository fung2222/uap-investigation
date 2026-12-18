# UAP 機密資料庫（UAP Intelligence）

獨立嘅 UAP 公開資料庫：整理美國國防部、ODNI、AARO、NASA、國會同檔案館嘅公開文件、官方影片同事件個案。
繁體中文優先、手機優先嘅靜態網站，預留 PWA 及 Capacitor Android 封裝。

- 網站：https://fung2222.github.io/uap-investigation/v2/
- 英文版：https://fung2222.github.io/uap-investigation/v2/en/
- 舊站（2026-12-18 之前嘅版本）已移除；`/` 會自動轉去 `/v2/`。

## 目錄

```
v2/            網站主體（HTML / CSS / JS / JSON / 圖片 / 影片）
v2/en/         英文鏡像（由 build_en.py 產生）
v2/data/       事件、文件、來源、媒體資料（JSON）
v2/tools/      build_site.py / build_en.py / validate.py
docs/          交接文件、品牌指南、資料政策、審核報告
```

## 重建

```bash
python3 v2/tools/build_site.py   # 中文頁 + manifest / sw / sitemap
python3 v2/tools/build_en.py     # 英文鏡像 v2/en/
python3 v2/tools/validate.py     # 必須 OK 才 commit
```

資料政策、可信度標籤同媒體角色分類見 `docs/DATA-POLICY.md`。
