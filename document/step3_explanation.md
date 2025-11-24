# Step 3 解説: ファイル分割とクラス設計

## 🎯 このステップで学ぶこと
1. **責任の分離** - なぜファイルを分けるのか
2. **クラス設計** - オブジェクト指向の基礎
3. **MVCパターン** - 設計の考え方

---

## 1. ファイル構成と責任分担

```
pomodoro-timer/
├── state.py      # ロジック: 何を管理するか（データと計算）
├── ui.py         # 見た目: どう表示するか（ボタン、ラベル）
└── main.py       # 統合: 全体の制御（繋ぐ役割）
```

### それぞれの責任

| ファイル | 責任 | 例 |
|----------|------|-----|
| `state.py` | **ビジネスロジック** | タイマーの計算、状態管理 |
| `ui.py` | **プレゼンテーション** | ボタンの配置、色の設定 |
| `main.py` | **コントローラー** | 2つを繋ぐ、イベント処理 |

---

## 2. なぜファイルを分けるのか？

### ❌ 全部1ファイルの問題点（app.py）

```python
# ロジックとUIが混ざっている
def update_timer():
    global remaining_seconds
    remaining_seconds -= 1  # ← ロジック
    time_display.set(...)   # ← UI
```

**問題:**
- どこに何があるか探しにくい
- 修正するとき、関係ない部分まで読む必要がある
- テストしづらい

### ✅ ファイル分割のメリット

```python
# state.py - ロジックだけ
class TimerState:
    def tick(self):
        self.remaining_seconds -= 1

# ui.py - UIだけ
class PomodoroUI:
    def update_time_display(self, time_string):
        self.time_display.set(time_string)
```

**メリット:**
- **見通しが良い**: 「ロジック」を見たければ `state.py` を開く
- **変更が簡単**: UIの色を変えたい → `ui.py` だけ修正
- **再利用できる**: `TimerState` を別のアプリでも使える

---

## 3. クラスの役割

### `TimerState` クラス（state.py）

```python
class TimerState:
    def __init__(self, duration_minutes=25):
        self.remaining_seconds = duration_minutes * 60
        self.is_running = False
```

**カプセル化（Encapsulation）:**
- タイマーに関する**データ（変数）**と**操作（メソッド）**を1箇所にまとめる
- 外部から直接 `remaining_seconds` を触らせない

**メソッドの意図:**
- `start()` → タイマーを開始
- `tick()` → 1秒進める
- `get_time_string()` → 表示用の文字列を取得

### `PomodoroUI` クラス（ui.py）

```python
class PomodoroUI:
    def __init__(self, root, on_start_callback, on_reset_callback):
        self.root = root
        self.on_start_callback = on_start_callback
```

**コールバック（Callback）:**
- UIは「何が起きたか」だけを伝える
- 「どう処理するか」は `main.py` に任せる

```
┌─────────┐  ボタンクリック  ┌──────────┐
│   UI    │ ───────────────→ │  main.py │
└─────────┘                  └──────────┘
                                 ↓
                            実際の処理
```

---

## 4. データの流れ

### Step 2（1ファイル）の流れ

```
グローバル変数 remaining_seconds
    ↓
update_timer() が直接変更
    ↓
time_display.set() で表示
```

### Step 3（分割版）の流れ

```
┌──────────────┐
│ TimerState   │ ← データを保持
│ .remaining_  │
│  seconds     │
└──────┬───────┘
       │ .tick() で更新
       ↓
┌──────────────┐
│ main.py      │ ← 橋渡し役
│ update_timer │
└──────┬───────┘
       │ .get_time_string()
       ↓
┌──────────────┐
│ UI           │ ← 表示だけ
│ .update_time │
│  _display()  │
└──────────────┘
```

**重要:** データは `TimerState` の中だけで変更される！

---

## 5. MVCパターン（簡易版）

今回の設計は **MVC（Model-View-Controller）** に似ています：

| MVC | このアプリ | 役割 |
|-----|-----------|------|
| **Model** | `state.py` | データとロジック |
| **View** | `ui.py` | 表示 |
| **Controller** | `main.py` | 制御・連携 |

### 情報の流れ

```
ユーザー
  ↓ クリック
UI (View)
  ↓ コールバック
main.py (Controller)
  ↓ start() 呼び出し
TimerState (Model)
  ↓ tick()
TimerState (データ更新)
  ↓ get_time_string()
main.py
  ↓ update_time_display()
UI (表示更新)
```

---

## 6. コールバック関数の理解

### ui.py から main.py への通知

```python
# ui.py
def __init__(self, root, on_start_callback, ...):
    self.on_start_callback = on_start_callback

def _on_start_clicked(self):
    self.on_start_callback()  # main.py の関数を呼ぶ
```

```python
# main.py
def on_start(self):
    self.timer_state.start()
    self.update_timer()

# UIを作るとき、自分のメソッドを渡す
self.ui = PomodoroUI(
    on_start_callback=self.on_start  # ← これがコールバック
)
```

**なぜこうするのか？**
- UI は「ボタンが押されたこと」だけを知っている
- 「その後何をするか」は `main.py` が決める
- → **UI とロジックが完全に分離される**

---

## 🧪 実験してみよう

1. **アプリを実行**
   ```bash
   python main.py
   ```

2. **動作を確認**
   - Step 2と同じように動くことを確認
   - Resetボタンも使ってみる

3. **コードを読む**
   - まず `main.py` を読む
   - 次に `state.py` を読む
   - 最後に `ui.py` を読む

---

## 💡 練習課題（任意）

余裕があれば試してみてください：

### 課題1: 時間を変更できるようにする
- `state.py` の `__init__` で `duration_minutes` を受け取れるようになっている
- `main.py` で `TimerState(duration_minutes=10)` にしてみる

### 課題2: 終了時に音を鳴らす
- `main.py` の `update_timer()` で `still_running == False` のとき
- `print("チーン")` を追加

---

## 📝 まとめ

### Step 1 → Step 2 → Step 3 の進化

| ステップ | 特徴 | 学んだこと |
|---------|------|-----------|
| Step 1 | 最小構成 | Tkinterの基本、StringVar |
| Step 2 | 動くタイマー | `after()` メソッド、非ブロッキング |
| **Step 3** | **構造化** | **クラス設計、責任の分離** |

### ここまでで学んだ重要な概念

1. **状態管理**: データと操作を1箇所にまとめる
2. **責任の分離**: ロジックとUIを分ける
3. **コールバック**: 疎結合な設計
4. **クラス設計**: オブジェクト指向の基礎

---

**質問**:
- 各ファイルの役割は理解できましたか？
- クラスとコールバックについて疑問はありますか？
- Step 2（1ファイル）と Step 3（分割版）の違いは明確ですか？
