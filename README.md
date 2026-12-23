# 積木程式練習

積木使用 Scratch 官方的開放原始碼套件 `@scratch/scratch-blocks`，外觀、操作和繁體中文文字與 Scratch 3 相同。
積木區只放比賽用的分類和積木：專用、外觀、控制、運算、變數、清單、函式。官方套件沒有的幾塊
（輸出至訊息視窗、重複當／直到、中斷循環、下拉式的比較和四則運算等）在 `js/blocks.js` 自己定義。
本站不是 Scratch 官方網站，也沒有得到 Scratch 基金會背書。

給學生練習程式與演算法的網站：拼積木、試跑、自動評分。純靜態網頁，不需要登入，也不連資料庫。

用 GitHub Pages 發布：Settings → Pages → Source 選「Deploy from a branch」，分支選 `main`、資料夾選 `/ (root)`。

- 題庫 S0～S4 共 280 題：28 組，每組 5 題示範、5 題練習，自動評分，不顯示隱藏測資與解答
- 加練系列 270 題：另外 27 組（加練 1-1～4-4），主題和題庫 S1～S4 相同，給想多練的學生
- 藍字圖解：題目裡比較難的詞是藍字，點了會跳出圖和說明
- 闖關 60 題，分成 6 個單元，每單元 10 題，由淺到深分成基礎、進階、挑戰；前 5 個單元有附逐步指引的示範題
- 試跑：輸入紙帶、慢動作、變數和清單即時顯示
- 評分：每題有多組測資；沒過會列出輸入、正確輸出和你的輸出
- 解答：答對或評分 3 次後可以看，一次顯示一塊
- Python：把積木轉成 Python 對照
- 老師專區（首頁最下面，要密碼）：看全部測資和參考解答（積木與 Python）、把學生交來的成績檔合併成全班總表、出題並用連結或 `.json` 檔分享

## 限制

- 沒有舞台和角色，所以沒有動作、音效、分身、廣播這類積木；「當綠旗被點擊」只能放一個。
- 「輸出至訊息視窗」不算輸出。
- 進度、姓名、積木都存在學生自己的瀏覽器，**不會自動傳給老師**；學生要用「下載成績」交 CSV，老師在老師專區一次選取全班的檔案。
- 測資都在網頁裡，懂技術的學生還原得出來；題庫的解答有加密，但存放庫公開時 `_teacher/` 的原稿在 GitHub 上看得到。適合練習，不適合當正式考試。

## 檔案

```
js/spec.js       積木規格（新增積木從這裡開始）
js/problems.js   內建題庫
js/course.js     題庫與加練系列（資料在產生的 js/bank.js）
js/glossary.js   藍字圖解的詞彙、說明和圖
js/engine.js     執行引擎與評分
js/python.js     積木轉 Python
js/blocks.js     工具箱、積木與程式互轉、操作指引
js/migrate.js    把舊版存檔轉成官方積木
js/workbench.js  作答頁
js/app.js        首頁、老師出題、分享
js/teacher.js    老師專區（用到才載入）
js/teacher-data.js  加密的參考解答（產生的檔案）
js/vault.js      用老師密碼解開參考解答
js/csv.js        成績檔的寫出、讀入與合併
js/store.js      瀏覽器存檔、題組格式
vendor/scratch-blocks/  @scratch/scratch-blocks 16.1.0（Apache-2.0，見該目錄 LICENSE 與 TRADEMARK）
```

### 題庫與加練系列

`question-bank/` 是題庫 S0～S4 的題目文字檔（28 組、280 題），`question-bank/加練系列/` 是加練系列（27 組、270 題）；`_teacher/` 放參考解答與測資。GitHub Pages 不會發布底線開頭的資料夾，
所以**不要改掉底線，也不要在根目錄放 `.nojekyll`**。

- 題庫 S0～S4：題目直接改文字檔；測資規格和解答在 `main_cases.py`（S0 在 `cases.py`、`demos.py`）。
- 加練系列：題目改在 `bank_s1.py`～`bank_s4.py`（文字檔是產生的），測資在 `cases.py`、`demos.py`。

改完執行：

```bash
python3 _teacher/build.py && python3 _teacher/build_cases.py && python3 _teacher/build_site.py && python3 _teacher/wrong.py && node _teacher/build_teacher.mjs
```

測資會自動補齊極值（正、負、0、上下限、只有一筆、全部相同…）。`wrong.py`（題庫的在 `wrong_main.py`）用故意寫錯的程式檢查測資夠不夠嚴格。

最後一步會產生網站讀取的 `js/bank.js`。裡面有打包過的測資（瀏覽器評分需要），畫面上不顯示，但懂技術的人仍可還原。

### 老師專區與密碼

參考解答用精簡的 Python 寫在 `_teacher/solutions_s.txt`（題庫）和 `solutions_x.txt`（加練系列）。`build_teacher.mjs` 會轉成積木、跑過全部測資，再加密成 `js/teacher-data.js`。重新產生不需要密碼。

換密碼（至少 10 個字，不要把密碼寫進存放庫）：

```bash
TEACHER_PASSWORD='新密碼' node _teacher/build_teacher.mjs
```

換完更新版本號再發布。

藍字詞彙在 `js/glossary.js` 的 `TERMS`，一行一個詞：標題、要標藍的詞、圖、說明。同一段文字裡每個詞只標第一次。

改完題庫或引擎後執行測試（需要 Node 22 以上和 Python 3）：

```bash
node --test tests/*.test.mjs
```

修改 js 或 css 後，commit 前更新版本號，避免瀏覽器用到舊檔：

```bash
python3 scripts/bump-version.py
```
