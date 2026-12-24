# Science Education Journal Explorer v0.5

獨立研究工具頁，適合由 Pei-Lun Wang 個人學術網站以另開分頁方式進入。

## v0.5 設計修訂
- 使用個人學術網站風格的 Georgia 標題與中性色系、深藍字色及少量紫色識別。
- 取消儀表板式大型深色 Hero、Orbit 裝飾與統計數字格；首頁改為學術工具目錄。
- 左側欄改為低彩度淺灰底，首頁新增返回個人學術網站連結與 Pei-Lun Wang 識別。
- 論文清單只保留出版年份、真實題名、出版日期及 DOI 連結，不顯示逐篇方法標記。研究方法與文字雲分頁保留。
- 論文資料仍待執行首次 GitHub Actions 同步；單檔 HTML 可供離線檢視 UI，不包含真實論文資料。
- 保留中英文、深淺色、JCR／Scopus／SJR 詳細資料、期刊搜尋及 50–80 本規模之分頁。
- 不會自動變更現有個人網站；需要另行將資料夾上傳到 GitHub。

## v0.4 — 期刊目錄精簡與視覺調整（2026-12-25）

- **首頁移除 JIF、CiteScore、SJR 三組數字**，其值與 JCR／Scopus／SJR 分區名次仍完整保存在期刊各自的 `Overview` 分頁（沒有刪除資料）。
- 精簡列表僅顯示正式縮寫、期刊完整名稱、領域、WoS 索引、出版社與詳細頁入口。
- 預設採期刊英文名稱 A–Z 排序；保留搜尋、領域篩選、WoS 篩選及進階排序（包括依 JIF、CiteScore、SJR 排序，但不在首頁顯示分數）。
- **分頁：每頁 18 本**，可擴充至 50–80 本以上，不會一次呈現所有卡片。篩選／搜尋／排序會自動回到第 1 頁。
- 風格改為深海軍藍、冷白與低彩度藍灰；紫色只保留少量辨識性點綴。卡片縮小、邊界更清晰、資訊層級更直接；維持與個人學術網站的文字及簡約設計連貫性。
- 保留雙語、深淺色模式、左側聯絡圖示、個人網站連結與 ChatGPT 協作署名。

# Science Education Journal Explorer (SEJE)

**版本：v0.4 (2026-12-25)**  
**用途：** 科學教育國際期刊探索、近三年論文題名文字雲、研究取徑初步分類、十年主題變化視覺化。設計為現有 GitHub Pages 個人學術網站中的獨立研究工具。

> **資料完整性聲明**：此套件是可執行的研究原型，**不是已完成的期刊評比資料庫**。期刊名單、eISSN、出版社及部分已查證索引預先建立；15 本期刊的 2025 JIF 已逐筆補入公開來源；各期刊可追溯 JCR 分區與資料來源；7 本含 2025 指定學科 JCR 精確名次，10 本補入 2025 CiteScore，SJR 另設獨立指標與學科名次。部分學科排名與 CiteScore 仍待從有授權的官方資料庫覆核，不能視為已完整收錄。近三年／十年的論文資料需要首次執行自動同步，或在瀏覽器按下「查詢近三年真實論文」。首次同步前的文字雲和統計圖都清楚標示為「版型示意／非真實統計」，禁止作研究引用。

## v0.4 期刊評比修訂（2026-12-25）

- 期刊列表新增三組清楚區分的評比：**2025 JIF + JCR 分區**、**2025 CiteScore + CiteScore 分區**、**2025 SCImago SJR + SJR 分區**。
- 15/15 本具 2025 JIF；7/15 本具 2025 指定學科 JCR 名次；10/15 本具 2025 CiteScore；15/15 本具 SJR 分區，其中 14/15 本具學科內 SJR 名次。缺少的 SJR 數值、JCR 精確學科名次不臆測。
- 顯示數值的來源網址、核對日期與類型（出版社、學術機構公開截圖、第三方公開整理）均保留於 `data/journals.json`；二手值在詳細頁標示，投稿前請再檢查 JCR/Scopus 官網。
- 新增 JIF、CiteScore 與 SJR 學科排名排序（SJR 名次排序使用相對名次／分母比例，不宜作跨學科品質比較）。
- **重要**：SCImago SJR Q1 ≠ Scopus CiteScore Q1；不能以 SJR rank 假稱 CiteScore 名次，也不能以單一 JCR Q 當成期刊在所有學科的分區。
- 「JCR 分區」涉及學科；儘可能記錄教育研究／學科教育類別，但當出版社僅公布最佳分區時應以來源記錄再次核對，絕不推估精確名次。
- 部分來源含 Clarivate 或 Elsevier 的授權資料，正式對外公開前應確認數值摘要與第三方使用條款。此版本僅整理少量公開書目計量數據並清楚註明來源，不提供完整 JCR / Scopus 大量轉載。

## v0.2 介面修訂

- 期刊卡片不再將期刊縮寫截成三個字元，完整顯示 `SE`、`JRST`、`IJSE`、`IJSE Part B`、`IJSME` 等識別標籤；期刊完整正式名稱始終優先顯示。
- 視覺設計調整為接近 Pei-Lun Wang 個人學術網站的暖白紙色（`#faf8f2`）、深海軍藍（`#222b46`）與低飽和紫（`#655187`），同時保留獨立分析工具版面。
- 左側欄底部加入 `© 2026 Pei-Lun Wang`、與 ChatGPT (OpenAI) 協作開發註記，以及 `mailto:plwang@tlkr.nknu.edu.tw` 和 `https://plwangpl.github.io/` 的圖示連結。小螢幕在頁尾保留同樣資訊。
- 協作註記是工具開發過程的透明揭露，不代表 OpenAI 對內容與研究結論背書。

## 1. 即刻預覽

1. 解壓縮後直接開啟 `tools/journal-explorer/index.html`，即可檢視首頁、15 本期刊、篩選、雙語、深淺色模式及分頁互動。
2. 在期刊頁的「研究主題」或「研究方法」點選「查詢近三年真實論文」，瀏覽器會直接向 Crossref API 查詢。**需要網路，且取決於 Crossref 是否允許從該瀏覽器環境跨網域存取**。
3. 若未載入資料，詞雲／圖表是明確標示的示範數值。論文清單不會產生虛構 DOI。

## 2. 併入既有 GitHub Pages 網站

將本壓縮檔的以下目錄**合併**至現有網站 Repository 的相同路徑：

```text
既有網站 Repository/
├── index.html                          ← 現有首頁（不必更動）
├── tools/
│   └── journal-explorer/
│       ├── index.html                  ← 工具入口
│       ├── assets/{styles.css,app.js,seed.js}
│       └── data/{journals.json,metrics_template.csv,articles/*.json}
├── scripts/
│   ├── update_articles.py              ← 每週更新用
│   └── import_metrics.py               ← 匯入合法且已查證的年度指標
└── .github/workflows/
    └── update-journal-explorer.yml     ← 排程
```

工具 URL 會是既有網站網址後加上 `/tools/journal-explorer/`。在你現有學術網站的「Research Tools」新增外部開啟連結即可：

```html
<a href="./tools/journal-explorer/" target="_blank" rel="noopener noreferrer">
  Science Education Journal Explorer
</a>
```

**不要整個覆蓋現有 Repository**；請合併指定路徑，原本的頁面與 CSS 完全不需要更動。此套件不附改寫現有個人網站的程式。

GitHub Pages 可使用既有的 `main` 分支根目錄發布方式；本工具相對路徑引用，不需要自訂網站路由或伺服器。這份套件的 Actions 只更新 JSON 並 commit 回 Repository，不更改原本的 Pages 部署設定。

## 3. 第一次匯入十年真實論文（必要）

進入 GitHub Repository → **Actions** → `SEJE · Update Crossref article records` → **Run workflow**。也可在本機執行：

```bash
python scripts/update_articles.py
# 單一本期刊測試
python scripts/update_articles.py --journal science-education
```

預設每週一臺灣時間約 11:23 排程執行，但 GitHub Actions 排程可能延遲；失敗會記錄於 `tools/journal-explorer/data/update-log.json`，失敗期刊保留最後一次成功的 JSON，不覆寫為空資料。

**設定：** GitHub Repository → Settings → Actions → General → Workflow permissions → `Read and write permissions`（如帳號／組織策略允許）。建議設定 Repository Secret `SEJE_CONTACT_EMAIL`，填入維護者可接收技術問題的 email，供 Crossref 使用較友善的 API 請求身分資訊。沒有設定也可使用一般請求。

### 資料定義

- 範圍：更新執行日期往前 10 年的 `journal-article`；近 3 年視圖在瀏覽器端依當前日期篩選。
- 日期：Crossref 線上出版日期優先；其次 `published`、紙本出版日期；缺日／月時以 1 號補齊。日期資料不應視作全部經出版商審校。
- DOI 去重、排除明顯的 Correction／Erratum／Retraction／Editorial 等題名。
- Crossref 已提供的摘要可作一次性規則分類；**不儲存或轉載摘要全文**。
- 研究主題使用可解釋的英語科教詞組規則；每篇題名每一詞組計一次。
- 研究取徑與研究設計分為兩層，研究設計可多重標記；兩者均為**低推論、未驗證的啟發式分類**，不足資訊維持 `unknown`。正式研究應建立人工編碼樣本並檢查一致性及分類準確率。
- 此版本**尚未**自動辨識期刊專刊，亦未提供用以推估投稿錄取率的演算法。

## 4. 匯入正式 JCR / Scopus 指標

將 `tools/journal-explorer/data/metrics_template.csv` 複製為例如 `verified_metrics.csv`，填上已確認且有合法使用權的期刊指標及來源，然後執行：

```bash
python scripts/import_metrics.py verified_metrics.csv
```

只要有任何指標值，需提供 `metric_source_url`（HTTPS）與 `checked_on`（YYYY-MM-DD）。JIF／JCR 欄位需提供 `jif_year`；CiteScore／Scopus 欄位需提供 `citescore_year`。程式會拒絕沒有年份、無有效來源 URL 或無效分區的資料。匯入後會同時更新 `journals.json` 和離線預覽所需的 `seed.js`。

**重要：** JCR Q1／Q2 和 Scopus CiteScore Q1／Q2 是不同分類系統；必須保留各自的學科類別。Scimago 的 SJR 分區又是獨立系統。Clarivate 與 Elsevier 的商用指標可能有再利用／再發布授權限制，不能單憑已登入資料庫就對外批次公布。

## 5. 功能表

| 功能 | 狀態 |
|---|---|
| 15 本期刊搜尋、領域篩選與官方網址 | 已完成 |
| 中英雙語、響應式介面與深淺色模式 | 已完成 |
| SSCI／SCIE／ESCI／AHCI 索引與來源 | 15 本均已建立依據公開資料查核的索引標記，投稿前仍應以 Clarivate Master Journal List 為準 |
| JIF、JCR、Scopus 年度指標 | 15 本已有公開 2025 JIF／JCR 分區；10 本已有 CiteScore；詳細頁顯示來源與缺漏 |
| Crossref 近三年論文題名、DOI | 可按鈕即時查詢或 Actions 自動更新 |
| 十年歷史資料與主題年度曲線 | Actions 首次成功同步後啟用 |
| 主題詞組文字雲、詞頻排名 | 已完成（未同步前僅示範） |
| 研究取徑與研究設計雙層辨識 | 已完成保守規則版本，尚待人工驗證 |
| 原始論文列表、搜尋、篩選、CSV 匯出 | 已完成（須有真實資料） |
| 專刊偵測、分類一致性研究 | 尚未實作 |

## 6. 品質檢查

```bash
python -m unittest discover -s tests -v
node --check tools/journal-explorer/assets/app.js
```

## 7. 本版公開指標資料來源

- Taylor & Francis 官方期刊頁：IJSE、SSE、RSTE、IJSE Part B、EER、JEE、JSTE。
- Wiley 官方期刊頁：Science Education、Journal of Research in Science Teaching。
- Springer Nature / 學術期刊編輯專文：International Journal of STEM Education。
- 淡江大學圖書館 2026/6/20 JCR 操作文件：International Journal of STEM Education、Studies in Science Education、Journal of Science Education and Technology 的 2025 年 JIF 與分區截圖（文件為供檢索示範用途之有限資料）。
- Elsevier ScienceDirect：Computers & Education 官方評比頁。
- 其他未能從出版社公開頁面直接取得的少數指標，參照 DeepDyve、wos-journal.info、Akaturk、JournalCompass 等公開二級彙整結果，**不視為官方 JCR／Scopus 證明**。
- SCImago SJR：2025 指標及期刊排名，獨立於 Scopus CiteScore 的分區與名次。

## 8. 來源與資料倫理

- [Crossref API documentation](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Web of Science Master Journal List](https://mjl.clarivate.com/home)
- [Journal Citation Reports](https://jcr.clarivate.com/)
- [Scopus Sources](https://www.scopus.com/sources)
- [GitHub scheduled workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule)

使用者應根據目標期刊最新 **Aims and Scope**、作者指南及投稿規範進行最終投稿判斷。工具呈現的是已發表文獻的主題輪廓，**不表示期刊偏好的錄取機率**。

### 2025 JCR 精確學科名次來源

本版只有 7 本公開可查的指定學科 JCR 名次（JRST、RISE、JSET、IJSME、IJSTEM、SSE、C&E），每一筆具 `jcr_rank_source_url`；其餘 8 本只列 JCR 分區，不推估名次。不同學科類別的分母不同。若需完整合法自動更新，需另向 Clarivate 取得適當 API 授權或由有權限者定期核對。
