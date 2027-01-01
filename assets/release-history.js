/* Bilingual release-history UI. No network calls or database writes. */
(function(){
  'use strict';
  const releases = [
  {
    "version": "v0.7.2",
    "date": "2027-01-01",
    "enTitle": "Release history and transparency",
    "zhTitle": "版本紀錄與開發透明度",
    "en": [
      "Added a bilingual release history dialog on the journal directory landing page.",
      "The journal catalog, live API, analysis routines and monthly update mechanism are unchanged."
    ],
    "zh": [
      "於期刊目錄首頁新增中英文版本開發資訊視窗。",
      "期刊目錄、正式 API、分析程式及每月更新機制維持不變。"
    ]
  },
  {
    "version": "v0.7.1",
    "date": "2027-01-01",
    "enTitle": "57-journal deployment and incremental maintenance",
    "zhTitle": "57 本期刊上線與增量維護",
    "en": [
      "Completed the new-only migration and verified the public API and private catalog. The migration snapshot contained 52,183 article records: 31,622 retained records and 20,561 newly imported records.",
      "Released the revised frontend with 57 journals and English as the default language; retained Traditional Chinese and light/dark modes.",
      "Implemented monthly incremental updates with DOI deduplication, bounded publication-date queries, recovery checkpoints and D1 write-budget safeguards. The first manual incremental run succeeded after ISSN-query and SQL-batch fixes; the schedule was enabled. The first scheduled run remains to be observed."
    ],
    "zh": [
      "完成新增期刊的限定範圍匯入，通過公開 API 與私人目錄驗證。移轉當時共有 52,183 筆論文紀錄，其中原有 31,622 筆及新增 20,561 筆。",
      "新版前端正式呈現 57 本期刊，英文為預設語言，保留繁體中文切換及日夜模式。",
      "建立每月增量更新機制，包含 DOI 去重、出版日期限制、進度保存及 D1 寫入額度保護。完成 ISSN 查詢與 SQL 批次修正後，首次手動增量更新成功，並啟用排程；首次排程執行仍待觀察驗證。"
    ]
  },
  {
    "version": "v0.7",
    "date": "2026-12-30",
    "enTitle": "Catalog expansion and review-journal discovery",
    "zhTitle": "擴充收錄範圍與綜述期刊分類",
    "en": [
      "Expanded the catalog from 35 to 57 journals, including selected multidisciplinary education and related journals.",
      "Organized ten primary categories and an independent publication-profile filter covering five review journals (including journals that also publish original research).",
      "Prepared a 22-journal historical metadata snapshot without reacquiring the original 35 journals for the migration."
    ],
    "zh": [
      "期刊目錄由 35 本擴充至 57 本，納入經篩選的綜合教育及相關領域期刊。",
      "建立十個主要領域分類及獨立的出版類型篩選，涵蓋五本綜述相關期刊（包含亦刊登原創研究者）。",
      "為新增 22 本期刊建置歷史中繼資料快照，移轉過程不重新擷取原有 35 本期刊資料。"
    ]
  },
  {
    "version": "v0.6",
    "date": "2026-12",
    "enTitle": "35-journal catalog and research infrastructure",
    "zhTitle": "35 本期刊目錄與研究工具基礎架構",
    "en": [
      "Expanded from 15 to 35 journals with print/electronic ISSNs, disciplinary categories and traceable metric sources.",
      "Maintained separate JCR, CiteScore and SJR indicators, and identified missing or unverified fields explicitly.",
      "During this development phase, the public frontend and private data-processing workflow were separated, with Cloudflare D1 and Workers providing research data to the site."
    ],
    "zh": [
      "從 15 本擴充至 35 本期刊，補充紙本與電子版 ISSN、學科分類及可追溯的指標來源。",
      "區分 JCR、CiteScore 與 SJR 指標，明確標示缺漏或尚未查證欄位。",
      "此階段逐步建立公開前端與私人資料處理流程分離的架構，透過 Cloudflare D1 與 Workers 提供研究資料。"
    ]
  },
  {
    "version": "v0.5–v0.5.1",
    "date": "2026-12",
    "enTitle": "Academic interface refinement",
    "zhTitle": "學術網站風格與介面調整",
    "en": [
      "Aligned the journal explorer with the academic website's visual style; preserved bilingual navigation, light/dark modes and links to source information.",
      "Simplified article listings and maintained dedicated views of topics, methods and publication trends."
    ],
    "zh": [
      "調整期刊探索工具的視覺風格，使其與個人學術網站連貫；保留雙語導覽、日夜模式及資料來源連結。",
      "精簡論文清單，保留研究主題、方法及出版趨勢的獨立檢視功能。"
    ]
  },
  {
    "version": "v0.4",
    "date": "2026-12",
    "enTitle": "Journal metrics and directory design",
    "zhTitle": "期刊指標與目錄設計",
    "en": [
      "Distinguished JIF/JCR, CiteScore and SJR metrics and their source information; retained detailed indicators within journal profiles.",
      "Simplified the directory with searching, filtering, sorting and paginated results."
    ],
    "zh": [
      "區分 JIF／JCR、CiteScore 與 SJR 指標及其來源，並將詳細指標保留於個別期刊頁面。",
      "精簡期刊目錄，提供搜尋、篩選、排序及分頁功能。"
    ]
  },
  {
    "version": "v0.2",
    "date": "2026-12",
    "enTitle": "Early interface iteration",
    "zhTitle": "早期介面迭代",
    "en": [
      "Refined journal abbreviation display and established the academic visual identity, personal website links, contact information and development attribution."
    ],
    "zh": [
      "改善期刊簡稱呈現，建立學術視覺識別、個人網站連結、聯絡資訊及協作開發署名。"
    ]
  }
];
  const dialog=document.getElementById('release-history-dialog');
  const trigger=document.getElementById('release-history-open');
  const close=document.getElementById('release-history-close');
  const list=document.getElementById('release-history-list');
  if(!dialog||!trigger||!close||!list)return;
  const node=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e;};
  function render(){
    const zh=document.documentElement.lang.startsWith('zh');
    document.getElementById('release-history-label').textContent=zh?'版本資訊 · v0.7.2':'Version history · v0.7.2';
    document.getElementById('release-history-title').textContent=zh?'版本開發資訊':'Version history';
    document.getElementById('release-history-intro').textContent=zh?'Science Education Journal Explorer（SEJE）':'Science Education Journal Explorer (SEJE)';
    close.setAttribute('aria-label',zh?'關閉版本資訊':'Close version history');
    list.replaceChildren();
    for(const release of releases){
      const section=node('section','release-entry');
      const meta=node('div','release-meta');
      meta.append(node('span','release-version',release.version),node('time','release-date',release.date));
      meta.lastChild.setAttribute('datetime',release.date);
      section.append(meta,node('h3','release-title',zh?release.zhTitle:release.enTitle));
      const ul=node('ul','release-changes');
      for(const item of (zh?release.zh:release.en))ul.append(node('li','',item));
      section.append(ul);list.append(section);
    }
    document.getElementById('release-history-note').textContent=zh?
      '早期版本以可核對的開發月份記錄。論文數為移轉當時的快照，不代表目前即時總量。DOI 尚未發布。':
      'Early milestones are dated by verified development month. Article counts refer to the migration snapshot, not the live total. No DOI has been published yet.';
  }
  trigger.addEventListener('click',()=>{render();dialog.showModal();});
  close.addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();}});
  dialog.addEventListener('close',()=>trigger.focus());
  new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  render();
})();
