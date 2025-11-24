"""
main.py - アプリケーションの統合

このファイルの責任:
- state.py（ロジック）と ui.py（見た目）を繋ぐ
- タイマーの更新ループを管理
- アプリケーション全体の制御

これが「コントローラー」の役割です。
"""

import tkinter as tk
from state import TimerState
from ui import PomodoroUI


class PomodoroApp:
    """ポモドーロアプリ全体を管理するクラス"""
    
    def __init__(self, root):
        """
        初期化
        
        Args:
            root: Tkinterのメインウィンドウ
        """
        self.root = root
        
        # 状態管理オブジェクトを作成
        self.timer_state = TimerState(duration_minutes=25)
        
        # UIオブジェクトを作成（コールバック関数を渡す）
        self.ui = PomodoroUI(
            root=root,
            on_start_callback=self.on_start,
            on_reset_callback=self.on_reset,
            on_pause_callback=self.on_pause,
            on_theme_toggle_callback=self.on_theme_toggle
        )
        
        # 初期表示を更新
        self.ui.update_time_display(self.timer_state.get_time_string())
    
    def on_start(self):
        """Startボタンが押されたときの処理"""
        if self.timer_state.start():
            print("タイマー開始")
            self.ui.set_start_button_enabled(False)  # ボタンを無効化
            self.ui.set_pause_button_enabled(True)   # Pauseボタンを有効化
            self.ui.set_pause_button_text("Pause")   # テキストを"Pause"に
            self.update_timer()  # カウントダウン開始
    
    def on_pause(self):
        """Pause/Resumeボタンが押されたときの処理"""
        if self.timer_state.is_paused:
            # 現在一時停止中 → 再開
            if self.timer_state.resume():
                print("タイマー再開")
                self.ui.set_pause_button_text("Pause")
                self.update_timer()  # カウントダウン再開
        else:
            # 現在実行中 → 一時停止
            if self.timer_state.pause():
                print("タイマー一時停止")
                self.ui.set_pause_button_text("Resume")
    
    def on_reset(self):
        """Resetボタンが押されたときの処理"""
        print("タイマーリセット")
        self.timer_state.reset()
        self.ui.update_time_display(self.timer_state.get_time_string())
        self.ui.update_progress_bar(0)  # プログレスバーをリセット
        self.ui.set_start_button_enabled(True)   # ボタンを有効化
        self.ui.set_pause_button_enabled(False)  # Pauseボタンを無効化
        self.ui.set_pause_button_text("Pause")   # テキストをリセット
    
    def on_theme_toggle(self):
        """テーマ切り替えボタンが押されたときの処理"""
        # 現在のテーマを切り替え
        new_theme = 'dark' if self.ui.current_theme == 'light' else 'light'
        self.ui.apply_theme(new_theme)
        print(f"テーマ切り替え: {new_theme}")
    
    def update_timer(self):
        """
        1秒ごとに呼ばれる関数 - タイマーの心臓部
        
        この関数の役割:
        1. state から最新の時間を取得
        2. ui に表示を更新させる
        3. 次の1秒後に自分自身を呼び出す予約
        """
        # タイマーを1秒進める
        still_running = self.timer_state.tick()
        
        # UIに最新の時間を反映
        self.ui.update_time_display(self.timer_state.get_time_string())
        
        # プログレスバーを更新
        progress = self.timer_state.get_progress_percentage()
        self.ui.update_progress_bar(progress)
        
        if still_running:
            # まだ続く場合、1秒後に再度呼び出す
            self.root.after(1000, self.update_timer)
        else:
            # タイマー終了
            print("タイマー終了！")
            self.ui.set_start_button_enabled(True)  # ボタンを再度有効化
            self.ui.set_pause_button_enabled(False)  # Pauseボタンを無効化


def main():
    """アプリケーションのエントリーポイント"""
    root = tk.Tk()
    app = PomodoroApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
