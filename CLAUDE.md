# 專案規則

- 介面文字使用繁體中文（台灣用語）。
- 純靜態網站（不需編譯），網站根目錄就是存放庫根目錄，`main` 是 GitHub Pages 的發布來源。
- 修改 js / css 後，commit 前執行 `python3 scripts/bump-version.py` 更新版本號。
- 修改題庫、引擎或積木後，執行 `node --test tests/*.test.mjs`。
- 工作完成、測試通過並推送後，直接合併到 `main`，不用再問。
- 文字題庫的測資與解答只放在 `_teacher/`，不能出現在網站上（`question-bank/` 只放題目）；不要新增 `.nojekyll`。等有教師介面再提供給教師。
