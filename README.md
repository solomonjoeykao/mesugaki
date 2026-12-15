# mesugaki

**繁體中文** | [日本語](README.ja.md)

把 Python 的例外訊息，改成雌小鬼＋傲嬌的口吻～

純 Python 實作，不依賴任何第三方套件。

支援兩種語言模式：**繁體中文（台灣）** 與 **日文**。

## 注意
#### 本專案僅供娛樂。因為會讓錯誤訊息變得更難讀，不適合 Python 初學者使用
#### 由於實作方式沒有碰到底層直譯器，在多行程、多執行緒等情況下，子行程／子執行緒不一定會套用本專案
#### 目前已涵蓋大部分 Python 內建例外類型，歡迎[貢獻](#貢獻)

## 安裝
### 從 whl 安裝
```bash
pip install mesugaki-2.0.0-py3-none-any.whl
```
### 從原始碼安裝
```bash
git clone https://github.com/solomonjoeykao/mesugaki
cd mesugaki
pip install .
```

## 使用
### 0. 切換語言
預設為繁體中文。可用以下任一方式切換（`"zh_TW"` / `"ja"`，也接受 `"zh-TW"`、`"tw"`、`"jp"` 等寫法）：
```python
from mesugaki import Mesugaki, set_language

set_language("ja")              # 方法一：全域切換
Mesugaki.lang = "ja"            # 方法二：直接改類別屬性
with Mesugaki(lang="ja"):       # 方法三：只對這個 with 區塊生效
    1/0
```
```bash
MESUGAKI_LANG=ja python your_script.py   # 方法四：環境變數
```

### 1. 情境管理器（with）用法
```python
from mesugaki import Mesugaki

with Mesugaki():
    1/0
```
範例輸出（繁體中文）：
```
雜～魚🧡！讓人家看看大哥哥的 Python 寫得怎麼樣～
噗噗～笨・蛋！連 Python 都能寫錯喔～？
才、才不會告訴你…是 "<stdin>" 的第 3 行，<module> 裡面出、出問題的啦
    1/0
雜魚～該不會連「不能除以零」都不知道吧？小學生都知道喔💙～
```
範例輸出（日文）：
```
ざぁ～こ🧡！お兄さんのPython、ちょっと見てあげよっか～？
ぷーくすくす♡ ばっかじゃないの～？Pythonもまともに書けないんだ～
べ、別に教えてあげるわけじゃないけど… "<stdin>" の 3 行目、<module> の中でやらかしてるよ～
    1/0
ざぁこ♡ ゼロで割っちゃダメって、小学生でも知ってるよ～？
```
> 部分例外會隨機從好幾句台詞中挑一句，每次看到的可能不一樣。

### 2. 顯示原始檔案路徑（可以讓 IDE 點擊跳轉）
```python
from mesugaki import Mesugaki
Mesugaki.use_original_location_hint = True

with Mesugaki():
    1/0
```
範例輸出：
```
雜～魚🧡！讓人家看看大哥哥的 Python 寫得怎麼樣～
噗噗～笨・蛋！連 Python 都能寫錯喔～？
  File "<stdin>", line 3, in <module>
    1/0
噗噗～除以零？大哥哥的數學是體育老師教的嗎～
這樣都看不懂？真拿你沒辦法…給你看提示啦～ → division by zero
```

### 3. 全域快速啟用
```python
from mesugaki import alwaysMesugaki

# 已啟用全域 hook
1/0   # 這裡的錯誤會被 mesugaki 處理
```
停用全域 hook：
```python
from mesugaki import alwaysMesugaki

# 方法一：import stopMesugaki
from mesugaki import stopMesugaki
# 方法二：呼叫 stop 方法
alwaysMesugaki.stop()
```

### 4. 除錯模式
```python
from mesugaki import Mesugaki, alwaysMesugaki
Mesugaki.test_mode = True

1/0
```
範例輸出：
```
噗噗～笨・蛋！連 Python 都能寫錯喔～？
才、才不會告訴你…是 "<stdin>" 的第 4 行，<module> 裡面出、出問題的啦
    1/0
雜魚～該不會連「不能除以零」都不知道吧？小學生都知道喔💙～

Original exception was:
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
    1/0
ZeroDivisionError: division by zero
```

## 專案結構
```
mesugaki/
├── main.py              # Mesugaki 類別（with 用法、輸出格式）
├── data.py              # 語言設定、例外處理函式登錄表
├── locales.py           # 介面文字（開場白、位置提示等），依語言區分
└── handlers/
    ├── _parse.py        # 從原始例外訊息擷取資訊（兩種語言共用）
    ├── zh_tw.py         # 繁體中文台詞
    ├── ja.py            # 日文台詞
    └── custom_errors.py # 自訂覆寫範例（最後載入）
```
台詞的口吻設定請參考 [doc/雌小鬼口吻指南.md](doc/雌小鬼口吻指南.md)。

## 貢獻
歡迎貢獻！目前需要改進的地方：
1. 新增更多細分的例外類型處理
2. 改善錯誤訊息解析
3. 新增更多語言
##### 新增例外處理
1. 在 `mesugaki/handlers` 目錄下新增檔案或修改現有檔案
2. 用 `register_exception` 裝飾器登錄處理函式，並以 `lang` 指定語言（**兩種語言都要寫**，測試會檢查）：
   ```python
   from mesugaki.data import register_exception

   @register_exception("YourException", lang="zh_TW")
   def handle_your_exception_zh(text):
       return "雜魚～你的自訂錯誤訊息～"

   @register_exception("YourException", lang="ja")
   def handle_your_exception_ja(text):
       return "ざぁこ♡ カスタムエラーだよ～"
   ```
   只需要固定台詞的話，也可以用 `register_messages`（值可以是清單，會隨機挑一句）：
   ```python
   from mesugaki.data import register_messages

   register_messages({"YourException": ["雜魚～", "噗噗～ {text}"]}, lang="zh_TW")
   ```
3. 在 `test_main.py` 中新增測試案例
### 執行測試
```bash
python -m unittest test_main.py
```

## 授權與修改聲明
依 [Apache 2.0 license](https://www.apache.org/licenses/LICENSE-2.0) 條款發布。

本專案 fork 自 [Stargazed-Dreamer/mesugaki](https://github.com/Stargazed-Dreamer/mesugaki)（原作者：Stargazed-Dreamer），並由 solomonjoeykao 修改，主要變更：
- 介面與台詞全面改為繁體中文（台灣）與日文雙語模式，移除簡體中文版
- 移除原台詞中的性暗示雙關
- 新增 `locales.py`、`handlers/_parse.py`、`handlers/zh_tw.py`、`handlers/ja.py`，以及語言切換 API
- 修正 Python 3.11+ 訊息格式解析、`setup.py` 漏打包 `handlers` 的問題與數個測試

## 致謝
靈感來自 [這部影片](https://www.bilibili.com/video/BV1gC4y1P7t3)

另外附上留言區另一位大佬的 [專案](https://github.com/Flotiarenor/Python-3.10.13)，修改的是底層 CPython，可以避開多行程不相容的問題
