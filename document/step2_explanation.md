# Step 2 解説: タイマーロジックとバックグラウンド処理

## 🎯 このステップで学ぶこと
1. **`after()` メソッド** - GUIをブロックしないタイマー
2. **なぜ `time.sleep()` を使わないのか**
3. **状態の更新とUIへの反映**

---

## 1. `after()` メソッドの仕組み ⭐

### コードの核心部分
```python
def update_timer():
    if is_running and remaining_seconds > 0:
        remaining_seconds -= 1
        time_display.set(format_time(remaining_seconds))
        
        # ここが重要！
        root.after(1000, update_timer)  # 1秒後に自分自身を呼び出す
```

### 動作フロー

```
Start ボタンクリック
    ↓
start_timer() 実行
    ↓
update_timer() 初回実行
    ↓
残り時間 -= 1
    ↓
画面更新
    ↓
root.after(1000, update_timer)  ← 1秒後に予約
    ↓
(プログラムは他の処理に戻る)
    ↓
... 1秒経過 ...
    ↓
update_timer() が再度呼ばれる
    ↓
(以下ループ)
```

---

## 2. なぜ `time.sleep()` を使わないのか？

### ❌ 間違った実装例
```python
import time

def bad_timer():
    for i in range(1500):  # 1500秒カウント
        remaining_seconds -= 1
        time_display.set(format_time(remaining_seconds))
        time.sleep(1)  # 1秒待機
```

### 問題点
1. **UIがフリーズする**
   - `time.sleep(1)` の間、プログラム全体が停止
   - ボタンが押せない、ウィンドウが動かせない

2. **イベントループがブロックされる**
   ```
   mainloop() → (処理中) → sleep(1) → 停止中... → UI反応なし
   ```

### ✅ `after()` を使った正しい実装

```python
def update_timer():
    # 処理
    root.after(1000, update_timer)  # 予約だけして即座に戻る
```

### メリット
1. **UIがブロックされない**
   - `after()` は「予約」するだけで、すぐに処理を返す
   - その間、ボタンも押せるし、ウィンドウも動かせる

2. **イベントループが回り続ける**
   ```
   mainloop() → after()で予約 → 他のイベント処理 → 時間が来たら実行
   ```

---

## 3. 状態の管理

### グローバル変数の役割

```python
remaining_seconds = 25 * 60  # タイマーの「現在の状態」
is_running = False           # タイマーが動いているかの「フラグ」
```

### なぜグローバル変数を使うのか？

- 複数の関数（`start_timer`, `update_timer`）で**同じ状態**を共有する必要がある
- Step 3では、これをクラスにまとめて管理します

### 状態の流れ

```
remaining_seconds (数値データ)
    ↓ format_time() で変換
"24:59" (文字列)
    ↓ time_display.set() で設定
StringVar
    ↓ 自動バインディング
Label (画面表示)
```

---

## 🧪 実験してみよう

1. **アプリを実行**
   ```bash
   python app.py
   ```

2. **Startボタンを押す**
   - カウントダウンが始まる
   - **画面が固まらず、他の操作もできる**ことを確認

3. **コンソールを見る**
   - 「タイマー開始」が表示される
   - 0秒になったら「タイマー終了！」が表示される

---

## 💡 コードのポイント

### `format_time()` 関数
```python
def format_time(seconds):
    minutes = seconds // 60  # 125 // 60 = 2
    secs = seconds % 60      # 125 % 60 = 5
    return f"{minutes:02d}:{secs:02d}"  # "02:05"
```

- `//`: 整数除算（小数点以下切り捨て）
- `%`: 余り
- `:02d`: 2桁でゼロ埋め（例: 5 → "05"）

### 二重起動防止
```python
if not is_running:  # まだ動いていない場合のみ
    is_running = True
    update_timer()
```

- Startボタンを連打してもタイマーは1つだけ動く

---

## 📝 次のステップに向けて

Step 3では、この「散らばった状態とロジック」を**クラス**にまとめて、コードを整理します。

**質問**: 
- `after()` と `time.sleep()` の違いは理解できましたか？
- グローバル変数の役割について疑問はありますか？
