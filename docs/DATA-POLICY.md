# UAP Intelligence 2.0 — 資料政策（DATA-POLICY）

最後更新：2026-12-18

## 1. 原則

1. **唔捏造**：唔會虛構官方事件、日期、文件編號、目擊者證詞、座標或官方結論。
2. **分開講**：「官方確認文件／影片存在」≠「官方確認外星飛船」。
3. **分開可信度**：未解事件、目擊者聲稱、研究假說、官方紀錄，各自用專屬標籤，唔會混用。
4. **每個事件至少一個可打開嘅原始來源**；來源失效要標明，唔會自行補新網址。
5. **授權未知 = unknown**；未確認授權嘅素材只做連結或唔用。

## 2. 六種狀態標籤（`status`）

| 值 | 中文 | 定義 |
|---|---|---|
| `official_record` | 官方紀錄 | 有官方來源可確認該記錄／文件存在 |
| `explained` | 已解釋 | 有來源支持嘅合理解釋（會註明由誰提出） |
| `unresolved` | 未解 | 現有資料不足以確定成因（不代表外星來源） |
| `witness_claim` | 目擊者聲稱 | 個人證詞，未經獨立證實 |
| `research_hypothesis` | 研究假說 | 研究推論，會列出限制 |
| `source_pending` | 來源待核實 | 未有可查證來源，唔當已核實展示 |

## 3. 日期、地點精度

- `date_precision`: `day` / `month` / `year` / `range` / `unknown`
- `location.precision`: `exact` / `area` / `unknown`；現時所有地圖標記都係 `area`（區域近似值）。
- 冇可靠座標就 `lat/lon = null`，唔會硬加。涉及私人目擊者或敏感設施唔會提供非公開精確位置。

## 4. 來源欄位

```json
{
  "id": "src-…",
  "title": "…",
  "publisher": "…",
  "url": "https://…",
  "source_type": "official_report | official_statement | official_page | congressional_record | archive | reference",
  "published_at": "YYYY-MM-DD 或 null",
  "language": "en",
  "checked_at": "YYYY-MM-DD",
  "http_status": 200,
  "link_state": "ok | blocked_automated | unreachable_automated | dead",
  "note": "…"
}
```

- `blocked_automated`（403）多數係站點阻擋自動化請求，通常瀏覽器開到；唔等於死鏈。
- 自動檢查日期寫入 `checked_at`；連結失效要標 `dead` 並移除或註明。

## 5. 素材授權（`rights_status`）

`public_domain` / `licensed` / `permission_required` / `link_only` / `unknown`

- 目前影片（FLIR1、GIMBAL、GOFAST）同影片截圖：`public_domain`（美國聯邦政府作品，Wikimedia Commons／國防部公開）。
- 舊站有 8 組圖片未有可確認授權或屬插畫 → 全部 `not_used`，唔搬入新站（見 `v2/data/media.json` → `legacy_images`）。

## 6. 編輯分析分開

事件頁分兩部分：「官方調查結果」只摘錄官方文件；「編輯分析」係本站觀點，會明確標示。

## 7. 更正流程

發現錯誤 → 修改 JSON → 重新生成 → 更新 `last_verified`。對外經 GitHub Issues 接收更正。
