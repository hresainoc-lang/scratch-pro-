# 專案規則

- 介面文字使用繁體中文（台灣用語）。
- 純靜態網站（不需編譯），網站根目錄就是存放庫根目錄，`main` 是 GitHub Pages 的發布來源。
- 修改 js / css 後，commit 前執行 `python3 scripts/bump-version.py` 更新版本號。
- 修改題庫、引擎或積木後，執行 `node --test tests/*.test.mjs`。
- 工作完成、測試通過並推送後，直接合併到 `main`，不用再問。
- S0～S4 題庫的原始測資與解答只放在 `_teacher/`；網頁畫面不可顯示隱藏測資與解答（`js/bank.js` 只有評分用的打包測資，沒有解答）；不要新增 `.nojekyll`。等有教師介面再提供給教師。
- `js/bank.js` 是產生的檔案：改了 `_teacher/` 或 `question-bank/` 後執行 `python3 _teacher/build.py && python3 _teacher/build_cases.py && python3 _teacher/build_site.py && python3 _teacher/wrong.py`。
- 測資要涵蓋極值（正數、負數、0、上下限、只有一筆、全部相同、邊界前後），不完備的程式不可以通過。`_teacher/wrong.py` 是故意寫錯的程式，必須全部被擋下；新增題目時也要補上對應的錯誤寫法。
