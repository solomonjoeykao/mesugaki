# mesugaki

**繁體中文** | [日本語](README.ja.md)

把 Python 的例外訊息，改成雌小鬼＋傲嬌的口吻～

純 Python 實作，不依賴任何第三方套件。

支援兩種語言模式：**繁體中文（台灣）** 與 **日文**。

## 注意
#### 本專案僅供娛樂。因為會讓錯誤訊息變得更難讀，不適合 Python 初學者使用
#### 由於實作方式沒有碰到底層直譯器，在多行程的情況下，子行程不一定會套用本專案（多執行緒已支援）
#### 目前已涵蓋大部分 Python 內建例外類型，歡迎[貢獻](#貢獻)

## 安裝
### 從 whl 安裝
```bash
pip install mesugaki-2.2.0-py3-none-any.whl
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

### 0.5 角色與毒舌模式
| 模式 | 說明 | 開啟方式 |
|---|---|---|
| 雌小鬼（預設） | 嘴賤的小鬼，「雜魚～」 | — |
| **毒舌模式** | 同一個雌小鬼，但嘴更賤：「這種 code 也敢跑？建議轉行～」 | `set_savage(True)`／`Mesugaki(savage=True)`／`MESUGAKI_SAVAGE=1` |
| **大姊姊** | 成年的資深工程師大姊姊，成熟、會撩人：「又出錯了？是故意想讓姊姊多陪你一會兒嗎～」 | `set_persona("onee")`／`Mesugaki(persona="onee")`／`MESUGAKI_PERSONA=onee` |

```python
from mesugaki import set_persona, set_savage
set_savage(True)        # 毒舌雌小鬼
set_persona("onee")     # 大姊姊（"お姉さん"、"大姊姊" 也可以）
```
- 毒舌模式只罵程式寫得爛，不碰性、不攻擊身分外表。
- 大姊姊的台詞只到曖昧調情的程度，沒有露骨內容。雌小鬼（包含毒舌版）**永遠不會**有任何性暗示，這點有測試把關。
- 毒舌版和大姊姊沒有專屬台詞的情境，會用同一個口吻的通用台詞，並附上原始錯誤訊息，不會突然跳回別的角色。
- 大姊姊目前沒有毒舌版，同時開啟 `savage` 時沿用一般大姊姊。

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

### 1.5 不要吞掉例外（reraise）
`with Mesugaki():` 預設會在印完台詞後**把例外吞掉**，程式會繼續往下執行。如果希望照常拋出：
```python
with Mesugaki(reraise=True):    # 或 Mesugaki.reraise = True
    1/0
print("不會執行到這裡")
```
例外一路沒被接住時，只會顯示雌小鬼版本，不會再印一次原始 traceback。

> 錯誤報告會輸出到 **stderr**（跟 Python 原本一樣），所以 `python x.py > out.txt` 不會把錯誤訊息混進輸出檔。開場白等台詞仍輸出到 stdout。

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

#### 支援的情境
- **子執行緒**：`threading.Thread` 裡的錯誤也會被改寫，並告訴你是哪個執行緒
- **連鎖錯誤**：`raise ... from e`、在 `except` 裡又出錯，每一層都會改寫，並用雌小鬼口吻說明前後關係
- **ExceptionGroup**（3.11+）：每個子錯誤分開列出
- **多行訊息、`add_note()`**：完整保留
- **自訂例外**：`class MyError(KeyError)` 會沿用父類別的台詞，並標上 `〔MyError〕`
- **「你是想打 xxx 吧？」**：Python 3.10+ 的 `Did you mean` 建議會一起翻譯

#### 細分的錯誤訊息解析
同一種例外，會依照訊息內容給不同台詞，例如：
| 情境 | 台詞（節錄） |
|---|---|
| `None.split()` | 那個東西是 None 啦！大哥哥是不是忘記 return 了～？ |
| `"年齡" + 18` | str 跟 int 不能直接用 + 接起來啦！要先轉型喔 |
| `x = [1，2]`（全形逗號） | '，'（U+FF0C）…是不是開著中文輸入法打了全形符號～？ |
| `pirnt()` | 人家才不認識叫 "pirnt" 的傢伙呢～（你是想打 'print' 吧？） |
| `greet("kao")` | greet() 還少了 1 個參數："greeting"～ |
| `json.loads("{'a': 1}")` | JSON 第 1 行第 2 欄壞掉了啦～是不是用了單引號？ |

目前有 86 條解析規則，涵蓋 AttributeError、TypeError、ValueError、IndexError、SyntaxError、IndentationError、檔案系統、Unicode、JSON、subprocess、HTTP 等。完整清單見 `mesugaki/handlers/_rules.py`。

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
    ├── _rules.py        # 錯誤訊息解析規則（兩種語言共用）
    ├── zh_tw.py         # 雌小鬼・繁體中文
    ├── ja.py            # 雌小鬼・日文
    ├── savage_zh_tw.py  # 毒舌模式・繁體中文
    ├── savage_ja.py     # 毒舌模式・日文
    ├── onee_zh_tw.py    # 大姊姊・繁體中文
    ├── onee_ja.py       # 大姊姊・日文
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
   想針對某種錯誤訊息給專屬台詞，可以在 `handlers/_rules.py` 的 `RULES` 加一條規則（正規表示式的具名群組會變成模板參數），再到 `zh_tw.py` 和 `ja.py` 的 `TEMPLATES` 各補一句台詞。測試會檢查兩種語言都有台詞，而且每條規則都有測試案例。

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
- 新增 `locales.py`、`handlers/_rules.py`、`handlers/zh_tw.py`、`handlers/ja.py`，以及語言切換 API
- 重寫輸出邏輯：支援連鎖錯誤、ExceptionGroup、多行訊息、子執行緒、自訂例外沿用父類別台詞、`reraise` 選項，錯誤改輸出到 stderr
- 新增 86 條細分的錯誤訊息解析規則
- 新增毒舌模式與成年「大姊姊」角色
- 修正 Python 3.11+ 訊息格式解析、`setup.py` 漏打包 `handlers` 的問題與數個測試

## 致謝
靈感來自 [這部影片](https://www.bilibili.com/video/BV1gC4y1P7t3)

另外附上留言區另一位大佬的 [專案](https://github.com/Flotiarenor/Python-3.10.13)，修改的是底層 CPython，可以避開多行程不相容的問題
