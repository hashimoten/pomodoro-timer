"""
test_state.py - TimerStateクラスの単体テスト

このファイルでは、state.pyのロジックが正しく動作するかを自動的に検証します。
"""

import unittest
from state import TimerState


class TestTimerState(unittest.TestCase):
    """TimerStateクラスのテストケース"""
    
    def setUp(self):
        """各テストの前に実行される準備処理"""
        # 25分（1500秒）のタイマーを作成
        self.timer = TimerState(duration_minutes=25)
    
    # ========== 初期化のテスト ==========
    
    def test_initialization(self):
        """初期化が正しく行われるか"""
        self.assertEqual(self.timer.duration_minutes, 25)
        self.assertEqual(self.timer.remaining_seconds, 1500)
        self.assertEqual(self.timer.initial_seconds, 1500)
        self.assertFalse(self.timer.is_running)
        self.assertFalse(self.timer.is_paused)
    
    def test_custom_duration(self):
        """カスタム時間での初期化"""
        timer = TimerState(duration_minutes=10)
        self.assertEqual(timer.remaining_seconds, 600)
        self.assertEqual(timer.initial_seconds, 600)
    
    # ========== start/stop のテスト ==========
    
    def test_start(self):
        """タイマーの開始"""
        result = self.timer.start()
        self.assertTrue(result)  # 開始成功
        self.assertTrue(self.timer.is_running)
        self.assertFalse(self.timer.is_paused)
    
    def test_start_twice(self):
        """既に動いているタイマーを開始しようとする"""
        self.timer.start()
        result = self.timer.start()  # 2回目
        self.assertFalse(result)  # 開始失敗（既に動いている）
    
    def test_stop(self):
        """タイマーの停止"""
        self.timer.start()
        self.timer.stop()
        self.assertFalse(self.timer.is_running)
        self.assertFalse(self.timer.is_paused)
    
    # ========== pause/resume のテスト ==========
    
    def test_pause(self):
        """一時停止"""
        self.timer.start()
        result = self.timer.pause()
        self.assertTrue(result)  # 一時停止成功
        self.assertTrue(self.timer.is_paused)
        self.assertTrue(self.timer.is_running)  # まだ動いている状態
    
    def test_pause_before_start(self):
        """開始前に一時停止しようとする"""
        result = self.timer.pause()
        self.assertFalse(result)  # 失敗
    
    def test_resume(self):
        """再開"""
        self.timer.start()
        self.timer.pause()
        result = self.timer.resume()
        self.assertTrue(result)  # 再開成功
        self.assertFalse(self.timer.is_paused)
        self.assertTrue(self.timer.is_running)
    
    def test_resume_when_not_paused(self):
        """一時停止していない状態で再開しようとする"""
        self.timer.start()
        result = self.timer.resume()
        self.assertFalse(result)  # 失敗
    
    # ========== tick（カウントダウン）のテスト ==========
    
    def test_tick(self):
        """1秒進める"""
        self.timer.start()
        result = self.timer.tick()
        self.assertTrue(result)  # まだ続いている
        self.assertEqual(self.timer.remaining_seconds, 1499)
    
    def test_tick_when_paused(self):
        """一時停止中はカウントダウンしない"""
        self.timer.start()
        self.timer.pause()
        initial_seconds = self.timer.remaining_seconds
        self.timer.tick()
        self.assertEqual(self.timer.remaining_seconds, initial_seconds)
    
    def test_tick_to_zero(self):
        """0秒まで進める"""
        self.timer.remaining_seconds = 1
        self.timer.start()
        # 1秒から0秒に減らす
        result = self.timer.tick()
        self.assertTrue(result)  # まだTrueを返す（0秒になった直後）
        self.assertEqual(self.timer.remaining_seconds, 0)
        
        # 次のtick()で終了を報告
        result = self.timer.tick()
        self.assertFalse(result)  # タイマー終了
        self.assertFalse(self.timer.is_running)
    
    # ========== reset のテスト ==========
    
    def test_reset(self):
        """リセット"""
        self.timer.start()
        self.timer.tick()
        self.timer.tick()
        self.timer.reset()
        self.assertEqual(self.timer.remaining_seconds, 1500)
        self.assertFalse(self.timer.is_running)
        self.assertFalse(self.timer.is_paused)
    
    # ========== 時間フォーマットのテスト ==========
    
    def test_get_time_string_initial(self):
        """初期状態の時間文字列"""
        self.assertEqual(self.timer.get_time_string(), "25:00")
    
    def test_get_time_string_various_times(self):
        """様々な時間のフォーマット"""
        # 24分59秒
        self.timer.remaining_seconds = 1499
        self.assertEqual(self.timer.get_time_string(), "24:59")
        
        # 1分30秒
        self.timer.remaining_seconds = 90
        self.assertEqual(self.timer.get_time_string(), "01:30")
        
        # 5秒
        self.timer.remaining_seconds = 5
        self.assertEqual(self.timer.get_time_string(), "00:05")
        
        # 0秒
        self.timer.remaining_seconds = 0
        self.assertEqual(self.timer.get_time_string(), "00:00")
    
    # ========== 進捗率のテスト ==========
    
    def test_get_progress_percentage_initial(self):
        """初期状態の進捗率（0%）"""
        self.assertEqual(self.timer.get_progress_percentage(), 0.0)
    
    def test_get_progress_percentage_half(self):
        """半分進んだ状態（50%）"""
        self.timer.remaining_seconds = 750  # 12分30秒
        progress = self.timer.get_progress_percentage()
        self.assertAlmostEqual(progress, 50.0, places=1)
    
    def test_get_progress_percentage_complete(self):
        """完了状態（100%）"""
        self.timer.remaining_seconds = 0
        self.assertEqual(self.timer.get_progress_percentage(), 100.0)
    
    # ========== is_finished のテスト ==========
    
    def test_is_finished_initial(self):
        """初期状態では終了していない"""
        self.assertFalse(self.timer.is_finished())
    
    def test_is_finished_zero(self):
        """0秒になったら終了"""
        self.timer.remaining_seconds = 0
        self.assertTrue(self.timer.is_finished())


# テストを実行するためのエントリーポイント
if __name__ == '__main__':
    unittest.main()
