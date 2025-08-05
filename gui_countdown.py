#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图形界面倒计时工具
使用 tkinter 创建的可视化倒计时器
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from datetime import datetime, timedelta


class CountdownGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 倒计时工具")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # 设置样式
        self.setup_styles()
        
        # 倒计时状态
        self.is_running = False
        self.is_paused = False
        self.remaining_time = 0
        self.total_time = 0
        self.timer_thread = None
        
        # 创建界面
        self.create_widgets()
        
        # 绑定关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def setup_styles(self):
        """设置界面样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置样式
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Time.TLabel', font=('Arial', 24, 'bold'), foreground='#2E86AB')
        style.configure('Big.TButton', font=('Arial', 12, 'bold'))
        
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 标题
        title_label = ttk.Label(main_frame, text="🎯 倒计时工具", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 时间输入区域
        input_frame = ttk.LabelFrame(main_frame, text="设置时间", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # 小时输入
        ttk.Label(input_frame, text="小时:").grid(row=0, column=0, padx=(0, 5))
        self.hours_var = tk.StringVar(value="0")
        hours_spinbox = ttk.Spinbox(input_frame, from_=0, to=23, width=5, textvariable=self.hours_var)
        hours_spinbox.grid(row=0, column=1, padx=(0, 10))
        
        # 分钟输入
        ttk.Label(input_frame, text="分钟:").grid(row=0, column=2, padx=(0, 5))
        self.minutes_var = tk.StringVar(value="25")
        minutes_spinbox = ttk.Spinbox(input_frame, from_=0, to=59, width=5, textvariable=self.minutes_var)
        minutes_spinbox.grid(row=0, column=3, padx=(0, 10))
        
        # 秒输入
        ttk.Label(input_frame, text="秒:").grid(row=0, column=4, padx=(0, 5))
        self.seconds_var = tk.StringVar(value="0")
        seconds_spinbox = ttk.Spinbox(input_frame, from_=0, to=59, width=5, textvariable=self.seconds_var)
        seconds_spinbox.grid(row=0, column=5)
        
        # 预设按钮
        preset_frame = ttk.Frame(input_frame)
        preset_frame.grid(row=1, column=0, columnspan=6, pady=(10, 0))
        
        ttk.Button(preset_frame, text="番茄钟(25分)", command=lambda: self.set_preset(25, 0, 0)).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(preset_frame, text="短休息(5分)", command=lambda: self.set_preset(5, 0, 0)).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(preset_frame, text="长休息(15分)", command=lambda: self.set_preset(15, 0, 0)).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(preset_frame, text="专注(45分)", command=lambda: self.set_preset(45, 0, 0)).pack(side=tk.LEFT)
        
        # 显示区域
        display_frame = ttk.LabelFrame(main_frame, text="倒计时显示", padding="20")
        display_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # 时间显示
        self.time_var = tk.StringVar(value="00:00:00")
        time_label = ttk.Label(display_frame, textvariable=self.time_var, style='Time.TLabel')
        time_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        # 进度条
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(display_frame, variable=self.progress_var, maximum=100, length=300)
        self.progress_bar.grid(row=1, column=0, columnspan=3, pady=(0, 10))
        
        # 状态标签
        self.status_var = tk.StringVar(value="准备就绪")
        status_label = ttk.Label(display_frame, textvariable=self.status_var)
        status_label.grid(row=2, column=0, columnspan=3)
        
        # 控制按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        
        self.start_button = ttk.Button(button_frame, text="▶️ 开始", command=self.start_timer, style='Big.TButton')
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.pause_button = ttk.Button(button_frame, text="⏸️ 暂停", command=self.pause_timer, style='Big.TButton', state=tk.DISABLED)
        self.pause_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_button = ttk.Button(button_frame, text="⏹️ 停止", command=self.stop_timer, style='Big.TButton', state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.reset_button = ttk.Button(button_frame, text="🔄 重置", command=self.reset_timer, style='Big.TButton')
        self.reset_button.pack(side=tk.LEFT)
        
        # 任务描述
        desc_frame = ttk.LabelFrame(main_frame, text="任务描述", padding="10")
        desc_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        self.description_var = tk.StringVar(value="专注工作")
        desc_entry = ttk.Entry(desc_frame, textvariable=self.description_var, width=50)
        desc_entry.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # 配置网格权重
        main_frame.columnconfigure(1, weight=1)
        desc_frame.columnconfigure(0, weight=1)
        
    def set_preset(self, minutes, seconds=0, hours=0):
        """设置预设时间"""
        self.hours_var.set(str(hours))
        self.minutes_var.set(str(minutes))
        self.seconds_var.set(str(seconds))
        
    def get_total_seconds(self):
        """获取总秒数"""
        try:
            hours = int(self.hours_var.get())
            minutes = int(self.minutes_var.get())
            seconds = int(self.seconds_var.get())
            return hours * 3600 + minutes * 60 + seconds
        except ValueError:
            return 0
            
    def format_time(self, seconds):
        """格式化时间显示"""
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        
    def start_timer(self):
        """开始倒计时"""
        if self.is_running:
            return
            
        total_seconds = self.get_total_seconds()
        if total_seconds <= 0:
            messagebox.showwarning("警告", "请设置有效的时间！")
            return
            
        self.total_time = total_seconds
        self.remaining_time = total_seconds
        self.is_running = True
        self.is_paused = False
        
        # 更新按钮状态
        self.start_button.config(state=tk.DISABLED)
        self.pause_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.NORMAL)
        
        # 更新状态
        self.status_var.set(f"正在进行：{self.description_var.get()}")
        
        # 启动倒计时线程
        self.timer_thread = threading.Thread(target=self.countdown_loop)
        self.timer_thread.daemon = True
        self.timer_thread.start()
        
    def pause_timer(self):
        """暂停/恢复倒计时"""
        if not self.is_running:
            return
            
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            self.pause_button.config(text="▶️ 恢复")
            self.status_var.set("已暂停")
        else:
            self.pause_button.config(text="⏸️ 暂停")
            self.status_var.set(f"正在进行：{self.description_var.get()}")
            
    def stop_timer(self):
        """停止倒计时"""
        self.is_running = False
        self.is_paused = False
        
        # 更新按钮状态
        self.start_button.config(state=tk.NORMAL)
        self.pause_button.config(state=tk.DISABLED, text="⏸️ 暂停")
        self.stop_button.config(state=tk.DISABLED)
        
        # 更新状态
        self.status_var.set("已停止")
        
    def reset_timer(self):
        """重置倒计时"""
        self.stop_timer()
        self.remaining_time = 0
        self.total_time = 0
        self.time_var.set("00:00:00")
        self.progress_var.set(0)
        self.status_var.set("准备就绪")
        
    def countdown_loop(self):
        """倒计时循环"""
        while self.is_running and self.remaining_time > 0:
            if not self.is_paused:
                # 更新显示
                self.root.after(0, self.update_display)
                self.remaining_time -= 1
                
            time.sleep(1)
            
        if self.remaining_time <= 0 and self.is_running:
            # 倒计时完成
            self.root.after(0, self.on_timer_finished)
            
    def update_display(self):
        """更新显示"""
        # 更新时间显示
        self.time_var.set(self.format_time(self.remaining_time))
        
        # 更新进度条
        if self.total_time > 0:
            progress = ((self.total_time - self.remaining_time) / self.total_time) * 100
            self.progress_var.set(progress)
            
    def on_timer_finished(self):
        """倒计时完成处理"""
        self.stop_timer()
        self.status_var.set("🎉 完成！")
        
        # 显示完成消息
        task_name = self.description_var.get()
        messagebox.showinfo("倒计时完成", f"🎉 任务完成：{task_name}\n\n时间到！")
        
        # 播放提醒声音
        try:
            import os
            if os.name == 'nt':  # Windows
                import winsound
                winsound.Beep(1000, 1000)
            else:  # Unix/Linux/Mac
                print("\a")  # 系统铃声
        except:
            pass
            
        # 闪烁窗口
        self.flash_window()
        
    def flash_window(self):
        """闪烁窗口以吸引注意"""
        original_title = self.root.title()
        
        def flash():
            for i in range(6):
                self.root.title("🔔 时间到！" if i % 2 == 0 else original_title)
                self.root.update()
                time.sleep(0.5)
            self.root.title(original_title)
            
        threading.Thread(target=flash, daemon=True).start()
        
    def on_closing(self):
        """关闭窗口时的处理"""
        if self.is_running:
            if messagebox.askokcancel("退出", "倒计时正在运行，确定要退出吗？"):
                self.stop_timer()
                self.root.destroy()
        else:
            self.root.destroy()


def main():
    """主函数"""
    root = tk.Tk()
    app = CountdownGUI(root)
    
    # 设置窗口图标（如果有的话）
    try:
        # root.iconbitmap('icon.ico')  # 可以添加图标文件
        pass
    except:
        pass
        
    # 居中显示窗口
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()

