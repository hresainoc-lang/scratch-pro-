# 積木程式練習

積木使用 Scratch 官方的開放原始碼套件 `@scratch/scratch-blocks`，外觀、操作和繁體中文文字與 Scratch 3 相同。
積木區只放比賽用的分類和積木：專用、外觀、控制、運算、變數、清單、函式。官方套件沒有的幾塊
（輸出至訊息視窗、重複當／直到、中斷循環、下拉式的比較和四則運算等）在 `js/blocks.js` 自己定義。
本站不是 Scratch 官方網站，也沒有得到 Scratch 基金會背書。

給學生練習程式與演算法的網站：拼積木、試跑、自動評分。純靜態網頁，不需要登入，也不連資料庫。

用 GitHub Pages 發布：Settings → Pages → Source 選「Deploy from a branch」，分支選 `main`、資料夾選 `/ (root)`。

- 60 題內建題目，分成 6 個單元，每單元 10 題，由淺到深分成基礎、進階、挑戰；前 5 個單元有附逐步指引的示範題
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
js/engine.js     執行引擎與評分
js/python.js     積木轉 Python
js/blocks.js     工具箱、積木與程式互轉、操作指引
js/migrate.js    把舊版存檔轉成官方積木
js/workbench.js  作答頁
js/app.js        首頁、老師出題、分享
js/store.js      瀏覽器存檔、題組格式
vendor/scratch-blocks/  @scratch/scratch-blocks 16.1.0（Apache-2.0，見該目錄 LICENSE 與 TRADEMARK）
```

`question-bank/` 是另外整理的文字題庫（S0 到 S4-4，28 組、每組 10 題），和網站內建的 60 題無關，裡面只放題目。

`_teacher/` 放這份題庫的參考解答與測資，之後給教師介面使用。GitHub Pages 不會發布底線開頭的資料夾，
所以**不要改掉底線，也不要在根目錄放 `.nojekyll`**。題目改在 `_teacher/bank_s1.py`～`bank_s4.py`，測資規格在 `_teacher/cases.py`，改完兩個都要跑：

```bash
python3 _teacher/build.py && python3 _teacher/build_cases.py
```

改完題庫或引擎後執行測試（需要 Node 22 以上和 Python 3）：

```bash
node --test tests/*.test.mjs
```

修改 js 或 css 後，commit 前更新版本號，避免瀏覽器用到舊檔：

```bash
python3 scripts/bump-version.py
```
