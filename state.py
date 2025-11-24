"""
state.py - タイマーのロジックと状態管理

このファイルの責任:
- タイマーの残り時間を管理
- 時間のフォーマット変換
- カウントダウンのロジック

UI（見た目）とは完全に分離されています。
"""


class TimerState:
    """タイマーの状態を管理するクラス"""
    
    def __init__(self, duration_minutes=25):
        """
        初期化
        
        Args:
            duration_minutes: タイマーの初期時間（分）
        """
        self.duration_minutes = duration_minutes
        self.initial_seconds = duration_minutes * 60  # 初期値を保持（プログレスバー用）
        self.remaining_seconds = duration_minutes * 60
        self.is_running = False
        self.is_paused = False  # 一時停止フラグ
    
    def start(self):
        """タイマーを開始"""
        if not self.is_running:
            self.is_running = True
            self.is_paused = False
            return True  # 開始成功
        return False  # 既に動いている
    
    def pause(self):
        """タイマーを一時停止"""
        if self.is_running and not self.is_paused:
            self.is_paused = True
            return True  # 一時停止成功
        return False
    
    def resume(self):
        """タイマーを再開"""
        if self.is_running and self.is_paused:
            self.is_paused = False
            return True  # 再開成功
        return False
    
    def stop(self):
        """タイマーを停止"""
        self.is_running = False
        self.is_paused = False
    
    def reset(self):
        """タイマーをリセット"""
        self.remaining_seconds = self.duration_minutes * 60
        self.is_running = False
        self.is_paused = False
    
    def tick(self):
        """
        1秒進める（減らす）
        
        Returns:
            bool: タイマーがまだ続いているか
        """
        # 一時停止中は何もしない
        if self.is_paused:
            return True  # まだ動いている（停止していないという意味）
        
        if self.is_running and self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            return True
        elif self.remaining_seconds == 0:
            self.is_running = False
            self.is_paused = False
            return False  # タイマー終了
        return False
    
    def get_time_string(self):
        """
        残り時間を "MM:SS" 形式の文字列で取得
        
        Returns:
            str: 例 "24:59"
        """
        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def get_progress_percentage(self):
        """
        タイマーの進捗率を取得
        
        Returns:
            float: 進捗率（0.0～100.0）
        """
        if self.initial_seconds == 0:
            return 0.0
        
        elapsed = self.initial_seconds - self.remaining_seconds
        percentage = (elapsed / self.initial_seconds) * 100
        return percentage
    
    def is_finished(self):
        """タイマーが終了したか"""
        return self.remaining_seconds == 0
