# 積木程式練習

積木使用 Scratch 官方的開放原始碼套件 `@scratch/scratch-blocks`，外觀、操作和繁體中文文字與 Scratch 3 相同。
積木區只放比賽用的分類和積木：專用、外觀、控制、運算、變數、清單、函式。官方套件沒有的幾塊
（輸出至訊息視窗、重複當／直到、中斷循環、下拉式的比較和四則運算等）在 `js/blocks.js` 自己定義。
本站不是 Scratch 官方網站，也沒有得到 Scratch 基金會背書。

給學生練習程式與演算法的網站：拼積木、試跑、自動評分。純靜態網頁，不需要登入，也不連資料庫。

用 GitHub Pages 發布：Settings → Pages → Source 選「Deploy from a branch」，分支選 `main`、資料夾選 `/ (root)`。

- S0～S4 題庫 280 題：28 組，每組 5 題示範、5 題練習，自動評分，不顯示隱藏測資與解答
- 闖關 60 題，分成 6 個單元，每單元 10 題，由淺到深分成基礎、進階、挑戰；前 5 個單元有附逐步指引的示範題
- 試跑：輸入紙帶、慢動作、變數和清單即時顯示
- 評分：每題有多組測資；沒過會列出輸入、正確輸出和你的輸出
- 解答：答對或評分 3 次後可以看，一次顯示一塊
- Python：把積木轉成 Python 對照
- 老師出題：在網頁上編題，用連結或 `.json` 檔分享給學生

## 限制

- 沒有舞台和角色，所以沒有動作、音效、分身、廣播這類積木；「當綠旗被點擊」只能放一個。
- 「輸出至訊息視窗」不算輸出。
- 進度、姓名、積木都存在學生自己的瀏覽器，**不會自動傳給老師**；學生要用「下載成績」交 CSV。
- 測資和解答都在網頁裡，懂技術的學生看得到，適合練習，不適合當正式考試。

## 檔案

```
js/spec.js       積木規格（新增積木從這裡開始）
js/problems.js   內建題庫
js/course.js     S0～S4 題庫（資料在產生的 js/bank.js）
js/engine.js     執行引擎與評分
js/python.js     積木轉 Python
js/blocks.js     工具箱、積木與程式互轉、操作指引
js/migrate.js    把舊版存檔轉成官方積木
js/workbench.js  作答頁
js/app.js        首頁、老師出題、分享
js/store.js      瀏覽器存檔、題組格式
vendor/scratch-blocks/  @scratch/scratch-blocks 16.1.0（Apache-2.0，見該目錄 LICENSE 與 TRADEMARK）
```

### S0～S4 題庫

`question-bank/` 是 28 組、280 題的題目文字檔；`_teacher/` 放參考解答與測資，之後給教師介面使用。GitHub Pages 不會發布底線開頭的資料夾，
所以**不要改掉底線，也不要在根目錄放 `.nojekyll`**。題目改在 `_teacher/bank_s1.py`～`bank_s4.py`，練習題測資在 `cases.py`，示範題測資在 `demos.py`（S0 的題目直接改文字檔），改完執行：

```bash
python3 _teacher/build.py && python3 _teacher/build_cases.py && python3 _teacher/build_site.py && python3 _teacher/wrong.py
```

測資會自動補齊極值（正、負、0、上下限、只有一筆、全部相同…）。`wrong.py` 用故意寫錯的程式檢查測資夠不夠嚴格。

最後一步會產生網站讀取的 `js/bank.js`。裡面有打包過的測資（瀏覽器評分需要），畫面上不顯示，但懂技術的人仍可還原。

改完題庫或引擎後執行測試（需要 Node 22 以上和 Python 3）：

```bash
node --test tests/*.test.mjs
```

修改 js 或 css 後，commit 前更新版本號，避免瀏覽器用到舊檔：

```bash
python3 scripts/bump-version.py
```
