"""
ポモドーロタイマー - Step 2: タイマーロジックの実装

このファイルでは、カウントダウン機能を追加し、
バックグラウンドタスクがUIをブロックしない仕組みを学びます。
"""

import tkinter as tk


# ========== グローバル変数: タイマーの状態を保持 ==========
remaining_seconds = 25 * 60  # 残り時間（秒）: 25分 = 1500秒
is_running = False           # タイマーが動いているか


def format_time(seconds):
    """秒数を「分:秒」形式に変換する関数
    
    例: 125秒 → "02:05"
    """
    minutes = seconds // 60  # 分を計算（整数除算）
    secs = seconds % 60      # 秒を計算（余り）
    return f"{minutes:02d}:{secs:02d}"  # 2桁でゼロ埋め


def update_timer():
    """1秒ごとに呼ばれる関数 - タイマーの心臓部"""
    global remaining_seconds, is_running
    
    if is_running and remaining_seconds > 0:
        # 残り時間を1秒減らす
        remaining_seconds -= 1
        
        # 画面表示を更新（StringVarに新しい値をセット）
        time_display.set(format_time(remaining_seconds))
        
        # 1000ミリ秒（= 1秒）後に、この関数を再度呼び出す
        # これが「ループ」を作り出す仕組み
        root.after(1000, update_timer)
    elif remaining_seconds == 0:
        # タイマー終了
        is_running = False
        print("タイマー終了！")


def start_timer():
    """Startボタンが押されたときの処理"""
    global is_running
    
    if not is_running:  # まだ動いていない場合のみ
        is_running = True
        print("タイマー開始")
        update_timer()  # カウントダウンを開始


# ========== アプリケーションの初期化 ==========
root = tk.Tk()
root.title("ポモドーロタイマー")
root.geometry("300x200")


# ========== 状態管理: Tkinterの変数バインディング ==========
time_display = tk.StringVar(value=format_time(remaining_seconds))


# ========== UI要素の配置 ==========
# ラベル: 時間を表示する部分
label = tk.Label(
    root,
    textvariable=time_display,
    font=("Arial", 48),
    fg="#333333"
)
label.pack(pady=30)

# ボタン: スタートボタン
start_button = tk.Button(
    root,
    text="Start",
    command=start_timer,
    font=("Arial", 16),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10
)
start_button.pack()


# ========== イベントループの開始 ==========
root.mainloop()
