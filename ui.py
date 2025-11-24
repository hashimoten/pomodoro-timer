"""
ui.py - UIコンポーネント

このファイルの責任:
- ウィンドウの見た目を作る
- ボタンやラベルの配置
- ユーザーの操作を受け取る

ロジック（計算処理）は含まれていません。
"""

import tkinter as tk
from tkinter import ttk  # プログレスバー用


# テーマカラーパレット
THEMES = {
    'light': {
        'bg': '#f5f5f5',
        'fg': '#333333',
        'time_fg': '#1a1a1a',
        'button_start_bg': '#4CAF50',
        'button_pause_bg': '#FF9800',
        'button_reset_bg': '#f44336',
        'button_fg': 'white',
        'button_theme_bg': '#e0e0e0',
        'button_theme_fg': '#333333',
    },
    'dark': {
        'bg': '#1e1e1e',
        'fg': '#e0e0e0',
        'time_fg': '#ffffff',
        'button_start_bg': '#2e7d32',
        'button_pause_bg': '#f57c00',
        'button_reset_bg': '#c62828',
        'button_fg': 'white',
        'button_theme_bg': '#424242',
        'button_theme_fg': '#ffffff',
    }
}


class PomodoroUI:
    """ポモドーロタイマーのUIを管理するクラス"""
    
    def __init__(self, root, on_start_callback, on_reset_callback, on_pause_callback, on_theme_toggle_callback):
        """
        初期化
        
        Args:
            root: Tkinterのメインウィンドウ
            on_start_callback: Startボタンが押されたときに呼ばれる関数
            on_reset_callback: Resetボタンが押されたときに呼ばれる関数
            on_pause_callback: Pause/Resumeボタンが押されたときに呼ばれる関数
            on_theme_toggle_callback: テーマ切り替えボタンが押されたときに呼ばれる関数
        """
        self.root = root
        self.on_start_callback = on_start_callback
        self.on_reset_callback = on_reset_callback
        self.on_pause_callback = on_pause_callback
        self.on_theme_toggle_callback = on_theme_toggle_callback
        
        # 現在のテーマ
        self.current_theme = 'light'
        
        # ウィンドウの設定
        self.root.title("ポモドーロタイマー")
        self.root.geometry("400x350")
        
        # StringVar: 時間表示用
        self.time_display = tk.StringVar(value="25:00")
        
        # UI要素を作成
        self._create_widgets()
        
        # 初期テーマを適用
        self.apply_theme(self.current_theme)
    
    def _create_widgets(self):
        """UI要素を作成・配置する（内部メソッド）"""
        # テーマ切り替えボタン（右上）
        theme_frame = tk.Frame(self.root)
        theme_frame.pack(fill=tk.X, padx=10, pady=(10, 0))
        
        self.theme_button = tk.Button(
            theme_frame,
            text="🌙 Dark Mode",
            command=self._on_theme_toggle_clicked,
            font=("Arial", 10),
            padx=10,
            pady=5
        )
        self.theme_button.pack(side=tk.RIGHT)
        
        # 時間表示ラベル
        self.time_label = tk.Label(
            self.root,
            textvariable=self.time_display,
            font=("Arial", 48)
        )
        self.time_label.pack(pady=(20, 10))
        
        # プログレスバー
        self.progress_bar = ttk.Progressbar(
            self.root,
            length=300,
            mode='determinate',
            maximum=100
        )
        self.progress_bar.pack(pady=(0, 20))
        
        # ボタンフレーム（横並び用）
        button_frame = tk.Frame(self.root)
        button_frame.pack()
        
        # Startボタン
        self.start_button = tk.Button(
            button_frame,
            text="Start",
            command=self._on_start_clicked,
            font=("Arial", 14),
            padx=15,
            pady=8
        )
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        # Pauseボタン
        self.pause_button = tk.Button(
            button_frame,
            text="Pause",
            command=self._on_pause_clicked,
            font=("Arial", 14),
            padx=15,
            pady=8,
            state=tk.DISABLED
        )
        self.pause_button.pack(side=tk.LEFT, padx=5)
        
        # Resetボタン
        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            command=self._on_reset_clicked,
            font=("Arial", 14),
            padx=15,
            pady=8
        )
        self.reset_button.pack(side=tk.LEFT, padx=5)
    
    def _on_start_clicked(self):
        """Startボタンがクリックされたとき（内部メソッド）"""
        self.on_start_callback()
    
    def _on_pause_clicked(self):
        """Pause/Resumeボタンがクリックされたとき（内部メソッド）"""
        self.on_pause_callback()
    
    def _on_reset_clicked(self):
        """Resetボタンがクリックされたとき（内部メソッド）"""
        self.on_reset_callback()
    
    def _on_theme_toggle_clicked(self):
        """テーマ切り替えボタンがクリックされたとき（内部メソッド）"""
        self.on_theme_toggle_callback()
    
    def apply_theme(self, theme_name):
        """
        テーマを適用
        
        Args:
            theme_name: 'light' or 'dark'
        """
        self.current_theme = theme_name
        theme = THEMES[theme_name]
        
        # ウィンドウの背景色
        self.root.config(bg=theme['bg'])
        
        # 時間表示
        self.time_label.config(fg=theme['time_fg'], bg=theme['bg'])
        
        # ボタン類
        self.start_button.config(bg=theme['button_start_bg'], fg=theme['button_fg'])
        self.pause_button.config(bg=theme['button_pause_bg'], fg=theme['button_fg'])
        self.reset_button.config(bg=theme['button_reset_bg'], fg=theme['button_fg'])
        self.theme_button.config(bg=theme['button_theme_bg'], fg=theme['button_theme_fg'])
        
        # テーマボタンのテキスト更新
        if theme_name == 'light':
            self.theme_button.config(text="🌙 Dark Mode")
        else:
            self.theme_button.config(text="☀️ Light Mode")
    
    def update_time_display(self, time_string):
        """
        時間表示を更新する
        
        Args:
            time_string: 表示する時間（例: "24:59"）
        """
        self.time_display.set(time_string)
    
    def set_start_button_enabled(self, enabled):
        """
        Startボタンの有効/無効を切り替え
        
        Args:
            enabled: True なら有効、False なら無効
        """
        if enabled:
            self.start_button.config(state=tk.NORMAL)
        else:
            self.start_button.config(state=tk.DISABLED)
    
    def set_pause_button_enabled(self, enabled):
        """
        Pauseボタンの有効/無効を切り替え
        
        Args:
            enabled: True なら有効、False なら無効
        """
        if enabled:
            self.pause_button.config(state=tk.NORMAL)
        else:
            self.pause_button.config(state=tk.DISABLED)
    
    def set_pause_button_text(self, text):
        """
        Pauseボタンのテキストを変更
        
        Args:
            text: ボタンに表示するテキスト（"Pause" or "Resume"）
        """
        self.pause_button.config(text=text)
    
    def update_progress_bar(self, percentage):
        """
        プログレスバーを更新
        
        Args:
            percentage: 進捗率（0.0～100.0）
        """
        self.progress_bar['value'] = percentage
