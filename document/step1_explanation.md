# Step 1 解説: 状態管理とTkinterの基礎

## 🎯 このステップで学ぶこと
1. Tkinterの基本構造
2. **StringVarによる状態管理**
3. イベントハンドリング

---

## 1. Tkinterの基本構造

```python
root = tk.Tk()          # ウィンドウを作成
# ... UI要素を配置 ...
root.mainloop()         # アプリを起動
```

### `mainloop()` とは？
- **イベントループ**を開始する命令
- ユーザーの操作（クリック、キー入力）を**待ち続ける**
- この行がないと、ウィンドウが一瞬で閉じてしまいます

---

## 2. 状態管理: `StringVar` の重要性 ⭐

### なぜ普通の文字列ではダメなのか？

#### ❌ 普通の文字列を使った場合
```python
time_text = "25:00"
label = tk.Label(root, text=time_text)

# 後で値を変更しても...
time_text = "24:59"
# ラベルは更新されない！
```

#### ✅ StringVar を使った場合
```python
time_display = tk.StringVar(value="25:00")
label = tk.Label(root, textvariable=time_display)

# 後で値を変更すると...
time_display.set("24:59")
# ラベルが自動的に更新される！
```

### StringVar の仕組み

```
┌─────────────┐
│ StringVar   │ ← Tkinterが監視している「特殊な変数」
│ "25:00"     │
└──────┬──────┘
       │
       │ バインディング（結びつき）
       │
       ▼
┌─────────────┐
│   Label     │ ← 画面に表示される部分
│   25:00     │
└─────────────┘
```

**重要**: StringVarの値が変わると、結びついているUI要素が**自動的に**更新されます。

---

## 3. イベントハンドリング

```python
def start_timer():
    print("開始")

start_button = tk.Button(
    root,
    command=start_timer  # 関数名を渡す（カッコをつけない！）
)
```

### よくある間違い
```python
command=start_timer()  # ❌ これだとすぐに実行されてしまう
command=start_timer    # ✅ 正解：関数そのものを渡す
```

---

## 🧪 実験してみよう

`app.py` を実行してみてください：

```bash
cd c:\Users\adgjm\Downloads\Antigravity\pomodoro-timer
python app.py
```

### 確認ポイント
1. ウィンドウが表示される
2. 「25:00」が大きく表示される
3. 「Start」ボタンをクリックするとコンソールに「開始」と出る

---

## 📝 次のステップに向けて

Step 2では、この `time_display` (StringVar) を使って、実際にカウントダウンする機能を追加します。

**質問**: 
- このコードについて不明な点はありますか？
- 実際に動かしてみて、どうでしたか？
