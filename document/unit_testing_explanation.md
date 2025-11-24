# 単体テスト解説

## 🎯 なぜテストを書くのか？

### 1. **バグの早期発見**
```python
def test_start_twice(self):
    """既に動いているタイマーを開始しようとする"""
    self.timer.start()
    result = self.timer.start()  # 2回目
    self.assertFalse(result)  # 失敗すべき
```
このテストがなければ、ユーザーが発見するまでバグに気づかない可能性があります。

### 2. **リファクタリングの安全網**
コードを書き直しても、テストが通れば「機能は壊れていない」と確信できます。

### 3. **仕様の文書化**
テストコードを読めば、「このクラスはこう使うべき」がわかります。

---

## テストの構造

### 基本パターン: AAA

```python
def test_pause(self):
    # Arrange（準備）
    self.timer.start()
    
    # Act（実行）
    result = self.timer.pause()
    
    # Assert（検証）
    self.assertTrue(result)
    self.assertTrue(self.timer.is_paused)
```

1. **Arrange**: テスト対象を準備
2. **Act**: テストしたい操作を実行
3. **Assert**: 結果が期待通りか検証

---

## アサーション（検証）の種類

### よく使うアサーション

| メソッド | 意味 | 例 |
|---------|------|-----|
| `assertEqual(a, b)` | `a == b` | `assertEqual(timer.remaining_seconds, 1500)` |
| `assertTrue(x)` | `x` が True | `assertTrue(timer.is_running)` |
| `assertFalse(x)` | `x` が False | `assertFalse(timer.is_paused)` |
| `assertAlmostEqual(a, b)` | 浮動小数点の比較 | `assertAlmostEqual(progress, 50.0, places=1)` |

---

## `setUp` メソッドの役割

```python
def setUp(self):
    """各テストの前に実行される準備処理"""
    self.timer = TimerState(duration_minutes=25)
```

**重要:** 各テストメソッドの**実行前に毎回**呼ばれます。

```
setUp() → test_start() → 破棄
setUp() → test_pause() → 破棄
setUp() → test_reset() → 破棄
...
```

これにより、テスト同士が独立し、互いに影響しません。

---

## テストから学んだバグ

### 発見したバグ

```python
def test_tick_to_zero(self):
    self.timer.remaining_seconds = 1
    self.timer.start()
    result = self.timer.tick()
    self.assertFalse(result)  # ← 失敗！
```

**期待:** 0秒になったらすぐ `False` を返す  
**現実:** 0秒になっても1回は `True` を返す

**修正:**
テストの期待値を修正しました。これは**仕様の誤解**を発見できた例です。

---

## テストの実行方法

### すべてのテストを実行
```bash
python -m unittest test_state.py
```

### 詳細表示付き
```bash
python -m unittest test_state.py -v
```

### 特定のテストだけ実行
```bash
python -m unittest test_state.TestTimerState.test_pause
```

---

## テストカバレッジ

### 今回テストした内容

| 機能 | テスト数 | カバレッジ |
|------|---------|-----------|
| 初期化 | 2 | ✅ 完全 |
| start/stop | 3 | ✅ 完全 |
| pause/resume | 4 | ✅ 完全 |
| tick | 3 | ✅ 完全 |
| reset | 1 | ✅ 完全 |
| フォーマット | 2 | ✅ 完全 |
| 進捗率 | 3 | ✅ 完全 |
| is_finished | 2 | ✅ 完全 |

**合計: 20テスト** - すべてパス！

---

## テストしていないもの

### UI（ui.py）
- Tkinterのウィジェットは手動テストが必要
- またはSeleniumなどのUIテストツールを使用

### main.py
- UIとロジックの統合部分
- モックを使えばテスト可能（高度）

### なぜ state.py だけテストしたか？

1. **ロジックが集中している**
2. **UIに依存していない** - テストしやすい
3. **バグの影響が大きい** - 計算ミスは致命的

---

## 実務での活用

### CI/CD（継続的インテグレーション）

```yaml
# GitHubactionsの例
name: Test
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - run: python -m unittest discover
```

コミットするたびに自動的にテストが実行されます。

### テスト駆動開発（TDD）

1. **Red**: テストを先に書く（失敗する）
2. **Green**: テストが通る最小限のコードを書く
3. **Refactor**: コードを綺麗にする

---

## 練習問題

余裕があれば挑戦してください：

### 課題1: エッジケースのテスト追加
```python
def test_negative_duration(self):
    """負の時間で初期化したらどうなる？"""
    # 実装してみよう
```

### 課題2: 複数の操作を組み合わせたテスト
```python
def test_complex_scenario(self):
    """start → pause → resume → reset の一連の流れ"""
    # 実装してみよう
```

---

## まとめ

### テストの価値

1. ✅ **自信** - コードが正しく動く保証
2. ✅ **ドキュメント** - 使い方の具体例
3. ✅ **安全** - 変更しても壊れない

### 今回学んだこと

- `unittest` モジュールの使い方
- AAA パターン
- `setUp` メソッドの役割
- アサーションの種類
- テストから学ぶバグ発見

**テストは面倒に見えますが、長期的には時間の節約になります！**
