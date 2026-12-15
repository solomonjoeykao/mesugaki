# mesugaki

[繁體中文](README.md) | **日本語**

Pythonの例外メッセージを、メスガキ＆ツンデレ口調に変えちゃうライブラリだよ～♡

純粋なPython実装で、サードパーティライブラリは不要。

対応言語：**繁体字中国語（台湾）** と **日本語**。

## 注意
#### このプロジェクトはネタです。エラーが読みにくくなるので、Python初心者にはおすすめしません
#### インタプリタの内部には手を入れていないため、マルチプロセス環境では子プロセスに適用されない場合があります（マルチスレッドは対応済み）
#### Pythonの組み込み例外はほぼカバー済み。[コントリビュート](#コントリビュート)大歓迎！

## インストール
### whl から
```bash
pip install mesugaki-2.2.0-py3-none-any.whl
```
### ソースから
```bash
git clone https://github.com/solomonjoeykao/mesugaki
cd mesugaki
pip install .
```

## 使い方
### 0. 言語の切り替え
デフォルトは繁体字中国語。日本語にするには次のどれかで（`"zh_TW"` / `"ja"`。`"jp"`、`"ja-JP"` などの表記もOK）：
```python
from mesugaki import Mesugaki, set_language

set_language("ja")              # 方法1：グローバルに切り替え
Mesugaki.lang = "ja"            # 方法2：クラス属性を直接変更
with Mesugaki(lang="ja"):       # 方法3：この with ブロックだけ
    1/0
```
```bash
MESUGAKI_LANG=ja python your_script.py   # 方法4：環境変数
```

### 0.5 キャラと毒舌モード
| モード | 説明 | 有効化 |
|---|---|---|
| メスガキ（デフォルト） | 生意気な小娘「ざぁこ♡」 | — |
| **毒舌モード** | 同じメスガキだけど容赦なし：「このコードで動かす気？転職したら～？」 | `set_savage(True)`／`Mesugaki(savage=True)`／`MESUGAKI_SAVAGE=1` |
| **お姉さん** | 大人のベテランエンジニアのお姉さん。余裕たっぷりで思わせぶり：「またエラー？お姉さんにかまってほしいのね～」 | `set_persona("onee")`／`Mesugaki(persona="onee")`／`MESUGAKI_PERSONA=onee` |

- 毒舌モードはコードの出来だけを罵ります。性的な内容や属性・外見いじりはなし。
- お姉さんの台詞は匂わせ止まりで、露骨な内容はありません。メスガキ（毒舌版含む）には**一切**性的な台詞を入れません（テストでチェック）。
- 専用台詞がない場面は、同じキャラの汎用台詞＋元メッセージになります。

### 1. コンテキストマネージャー（with）
```python
from mesugaki import Mesugaki

with Mesugaki(lang="ja"):
    1/0
```
出力例：
```
ざぁ～こ🧡！お兄さんのPython、ちょっと見てあげよっか～？
ぷーくすくす♡ ばっかじゃないの～？Pythonもまともに書けないんだ～
べ、別に教えてあげるわけじゃないけど… "<stdin>" の 3 行目、<module> の中でやらかしてるよ～
    1/0
ざぁこ♡ ゼロで割っちゃダメって、小学生でも知ってるよ～？
```
> 一部の例外は複数の台詞からランダムに選ばれるよ。

### 1.5 例外を握りつぶさない（reraise）
`with Mesugaki():` はデフォルトで台詞を表示したあと**例外を握りつぶして**処理を続けます。そのまま投げ直したい場合：
```python
with Mesugaki(reraise=True):    # または Mesugaki.reraise = True
    1/0
```
最後まで捕まらなくても、元のトレースバックが二重に表示されることはありません。

> エラー出力は Python 本来と同じく **stderr** に出ます（挨拶の台詞は stdout）。

#### 対応している状況
- **スレッド**内のエラー、**例外の連鎖**（`raise ... from e` など）、**ExceptionGroup**（3.11+）、複数行メッセージ、`add_note()`
- **自作例外**は親クラスの台詞を使い、`〔MyError〕` と表示
- **「'print' って打ちたかったんでしょ？」**：Python 3.10+ の `Did you mean` も翻訳
- 86個の解析ルールで、同じ例外でもメッセージに応じて台詞が変わる（`None.split()` →「return 書き忘れた～？」、全角カンマ →「日本語入力のまま全角で打ったでしょ～？」など）。一覧は `mesugaki/handlers/_rules.py`

### 2. 元のファイルパスを表示（IDEでジャンプできる）
```python
from mesugaki import Mesugaki
Mesugaki.use_original_location_hint = True
```
出力例：
```
  File "<stdin>", line 3, in <module>
    1/0
ぷーくすくす♡ ゼロ除算とか、おにーさん算数からやり直したら～？
これでもわかんないの～？しょーがないなぁ、ヒントあげる♡ → division by zero
```

### 3. グローバルに有効化
```python
from mesugaki import alwaysMesugaki

1/0   # ここのエラーも mesugaki が処理
```
停止：
```python
from mesugaki import stopMesugaki   # 方法1
alwaysMesugaki.stop()                # 方法2
```

### 4. デバッグモード
```python
from mesugaki import Mesugaki
Mesugaki.test_mode = True   # 書き換え後のメッセージの下に、元のトレースバックも表示
```

## コントリビュート
新しい例外ハンドラは `mesugaki/handlers` に追加し、`lang` で言語を指定してね（**両方の言語が必要**、テストでチェックされます）：
```python
from mesugaki.data import register_exception

@register_exception("YourException", lang="ja")
def handle_your_exception_ja(text):
    return "ざぁこ♡ カスタムエラーだよ～"

@register_exception("YourException", lang="zh_TW")
def handle_your_exception_zh(text):
    return "雜魚～你的自訂錯誤訊息～"
```
口調の設定は [doc/雌小鬼口吻指南.md](doc/雌小鬼口吻指南.md) を参照。

テストの実行：
```bash
python -m unittest test_main.py
```

## ライセンスと変更について
[Apache 2.0 license](https://www.apache.org/licenses/LICENSE-2.0)

本プロジェクトは [Stargazed-Dreamer/mesugaki](https://github.com/Stargazed-Dreamer/mesugaki)（原作者：Stargazed-Dreamer）のフォークで、solomonjoeykao が改変しました。主な変更：繁体字中国語／日本語の二言語対応（簡体字版は削除）、性的なダブルミーニングの削除、言語切り替えAPIの追加、出力ロジックの書き直し（例外の連鎖・ExceptionGroup・スレッド・reraise・stderr 出力）、86個の解析ルールの追加、毒舌モードとお姉さんキャラの追加、`setup.py` のパッケージングの修正。

## 謝辞
インスピレーション元：[この動画](https://www.bilibili.com/video/BV1gC4y1P7t3)

CPython本体を改造してマルチプロセス問題を回避した [別プロジェクト](https://github.com/Flotiarenor/Python-3.10.13) もどうぞ
