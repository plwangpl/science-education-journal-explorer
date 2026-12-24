# SEJE · GitHub Pages deployment package (v0.5.1)

**Purpose:** Deploy the v0.5 Science Education Journal Explorer interface as a standalone GitHub Pages **project site**, linked from Pei-Lun Wang's academic website. This package does not overwrite or modify the current academic site.

## 建議安裝位置

在 GitHub 帳號 `plwangpl` 新增公開儲存庫（repository）`science-education-journal-explorer`，並把**這個 ZIP 內的檔案放在該儲存庫根目錄**（不是把 ZIP 當成一個檔案上傳，也不是多包一層資料夾）。

上線後預期工具網址：`https://plwangpl.github.io/science-education-journal-explorer/`（僅在確實建立並完成部署後才會存在）。

建議先使用獨立 Repository，以免測試中的自動資料更新影響個人網站。工具左側的個人網站返回連結、電子郵件圖示、網站圖示、版權及 ChatGPT 協作署名均保留。

## 部署步驟

1. 登入 GitHub，建立 Public Repository：`science-education-journal-explorer`，以 `main` 為預設分支（可先建立 README）。
2. 打開 Repository → **Settings → Pages** → 在 **Build and deployment / Source** 選取 **GitHub Actions**。
3. 將本 ZIP 解壓後的檔案**直接上傳至儲存庫根目錄**，注意 `.github/workflows/seje-deploy.yml` 必須一併上傳。提交至 `main` 後，Actions 會自動進行初次部署。網頁初次發布時文章資料可能仍為 `pending`。
4. 打開 Repository → **Actions** → `SEJE · Sync metadata and publish Pages` → **Run workflow** → 選擇 `main` → **Run workflow**。此執行會向 Crossref 同步十年書目資料，將近三年論文清單與趨勢更新到網站，並從同一個 workflow 發布 Pages。
5. 到 Repository → **Actions** 確認部署成功，再實際檢查首頁、至少三本期刊的文章頁、DOI 連結、手機版和深色模式；若任一期刊同步失敗，查看 Actions 日誌與 `data/update-log.json`。
6. 通過測試後，才把以下入口加入既有學術網站的 Research Tools 頁面（另開分頁）：

```html
<a href="https://plwangpl.github.io/science-education-journal-explorer/"
   target="_blank" rel="noopener noreferrer">Science Education Journal Explorer</a>
```

此方案不需要調整既有學術網站的 GitHub Pages 設定。

## 為何不同於 v0.5 ZIP？

- 原 v0.5 為「合併到既有網站」的資料夾型套件，這份 ZIP 已整理成**獨立儲存庫根目錄部署版**。
- `scripts/update_articles.py`、`scripts/import_metrics.py` 已調整資料路徑至 `data/`。
- 避免排程以 `GITHUB_TOKEN` 提交資料後，沒有觸發另一個 Pages 建置：**資料同步與發布在同一個 GitHub Actions workflow 內完成**。
- 僅公開靜態網頁與公開中繼資料：`index.html`、`assets/`、`data/`；不將 Python 程式與 Actions 檔案複製到網站 artifact。
- 首次按「Run workflow」後才會取得真實論文清單。普通訪客無須操作 Crossref 或建立資料庫。

## 研究品質與已知限制

- 初始期刊名單為 15 本，JCR 與 CiteScore / SJR 指標仍應逐筆檢查授權與來源；不會自動從訂閱型 JCR/Scopus 擷取。
- 題名和 DOI 由 Crossref 提供；無法保證涵蓋出版社尚未登錄的文獻。
- 研究方法及主題歸類屬實驗性規則，未以人工樣本驗證，不可當作正式推論結果；期刊收稿偏好不可由已刊登論文直接推算。
- 同步時若某期刊失敗，會保留該期刊先前成功資料並標記失敗；需檢查日誌後重試。
- GitHub Actions 若帳戶或組織政策禁止 `contents: write`，更新提交可能失敗；可在 Settings → Actions → General 調整權限（若可用）。
- GitHub Pages 公開網址只有在 Pages 實際部署成功後才有效。

## 本機測試

```bash
python -m unittest discover -s tests -v
node --check assets/app.js
```

資料更新：`python scripts/update_articles.py`（需要對 Crossref 的網路存取）；單一期刊測試 `python scripts/update_articles.py --journal science-education`。

README 及測試程式是開發用；網站訪客僅需 `index.html`、`assets/` 及 `data/`。
