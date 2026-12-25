# SEJE v0.6 · 既有 GitHub Pages 儲存庫更新包

目標：`plwangpl/science-education-journal-explorer`。保留 15 本原期刊，加入 20 本，合計 35 本。預設繁體中文，可切換英文。

**這是更新包，不是完整新站安裝包。請勿刪除既有儲存庫。** 為保護已同步的資料，本包刻意不含 `data/articles/` 或 `data/update-log.json`。原有已同步資料留在 GitHub；20 本新增期刊首次執行同步前顯示等待同步。同步程式會自動建立新期刊的 JSON。

## 更新方式

1. 下載並解壓縮 ZIP，開啟既有 SEJE 儲存庫的 main 分支。
2. **先執行第 3 步更新 workflow，再回來執行本步。** 在儲存庫根目錄 Add file → Upload files，上傳解壓縮後的 `index.html`、`assets/`、`data/`、`scripts/`、`tests/`、README.md 和 DEVELOPMENT_NOTES_v0.6.md。不要把 ZIP 當成一個檔案上傳，不要上傳外層資料夾；既有 `data/articles/` 不需更動。
3. 特別注意 `.github/workflows/seje-deploy.yml`。GitHub 網頁可能不接受隱藏目錄的拖曳。請另外打開現有同名 workflow，以新版檔案全文替換後 Commit changes。**務必先替換 workflow 再上傳前端及資料**：舊版檢查固定為 15 本，會使新目錄部署測試失敗。新版 workflow 在新版驗證程式尚未上傳前，相容原有 15 本目錄，待整包上傳後自動改用 35 本檢查。不用刪除既有 Pages 設定。
4. 上傳後，Actions 應自動部署。確認首頁顯示 35 本，舊期刊篇目仍可讀取。
5. 進入 Actions → SEJE · Sync metadata and publish Pages → Run workflow。欄位 journal 留白同步全部 35 本。也可填入單一期刊 ID，例如 prper 先測試。同步時間取決於 Crossref，可能較先前明顯增加。
6. 檢視 Actions 結果與 data/update-log.json；若單一期刊失敗，使用 journal ID 重試，不用重新上傳整包。每週一 11:23（台灣時間）排程同步。
7. 既有網址不變：https://plwangpl.github.io/science-education-journal-explorer/

## 資料與指標

- 使用 2025 年指標（2026 年發布）。截至 2026-12-25 的公開來源核對，保留前版具來源資料，補入本次公開來源；非訂閱版 JCR/Scopus 的官方逐筆認證。
- 期刊資料均含官方期刊網站；索引來源、JIF、JCR 分區／名次、CiteScore 分區／名次、SJR 及來源獨立呈現。部分只有公開最佳分區，學科／名次留空；公開次級資料須正式投稿前覆查。
- SCImago SJR 與 Scopus CiteScore 不可相互替代。沒有可靠數值的欄位留空。EJMSTE 不沿用 2012–2018 SSCI 歷史標示；尚未確認 WoS 不等於未收錄。
- 新期刊使用 Crossref 自動更新，主要 ISSN 失敗時嘗試備用 ISSN（有提供時）。原有資料在查詢錯誤、空資料、或已經有至少 30 篇且資料量意外縮減超過 20% 時保留，須查看日誌確認。2025 指標不由 Crossref 更新。
- 出版題目與研究方法分類僅作輔助探索，並非期刊錄取偏好或機率。未同步及資料不足時不顯示示意統計。

## 檢查

```bash
python scripts/validate_catalog.py
python -m unittest discover -s tests -v
node --check assets/app.js
```

本包未進行遠端 GitHub 部署、未在本環境對 35 本 Crossref 執行真實全量同步；需由 GitHub Actions 完成。前端檔案可本機開啟，但瀏覽器快取與 file:// 限制可能阻礙讀取 JSON；正式網站以 HTTPS 執行。
