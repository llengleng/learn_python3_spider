#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
倒计时工具
功能包括：
1. 简单倒计时
2. 番茄钟倒计时
3. 自定义时间倒计时
4. 多个倒计时任务管理
5. 声音提醒（可选）
"""

import time
import datetime
import threading
import sys
import os
from typing import List, Dict, Optional
import json

try:
    import playsound
    SOUND_AVAILABLE = True
except ImportError:
    SOUND_AVAILABLE = False
    print("提示：安装 playsound 库可以启用声音提醒功能")
    print("安装命令：pip install playsound")


class CountdownTimer:
    """倒计时器类"""
    
    def __init__(self, name: str = "倒计时", duration: int = 0, description: str = ""):
        self.name = name
        self.duration = duration  # 总时长（秒）
        self.remaining = duration  # 剩余时间（秒）
        self.description = description
        self.is_running = False
        self.is_paused = False
        self.start_time = None
        self.thread = None
        
    def start(self):
        """开始倒计时"""
        if self.is_running:
            print(f"⚠️  {self.name} 已经在运行中")
            return
            
        self.is_running = True
        self.is_paused = False
        self.start_time = time.time()
        self.thread = threading.Thread(target=self._countdown_loop)
        self.thread.daemon = True
        self.thread.start()
        print(f"🚀 {self.name} 开始倒计时：{self._format_time(self.remaining)}")
        
    def pause(self):
        """暂停倒计时"""
        if not self.is_running:
            print(f"⚠️  {self.name} 未在运行")
            return
        self.is_paused = True
        print(f"⏸️  {self.name} 已暂停")
        
    def resume(self):
        """恢复倒计时"""
        if not self.is_running or not self.is_paused:
            print(f"⚠️  {self.name} 未暂停或未运行")
            return
        self.is_paused = False
        print(f"▶️  {self.name} 已恢复")
        
    def stop(self):
        """停止倒计时"""
        self.is_running = False
        self.is_paused = False
        print(f"⏹️  {self.name} 已停止")
        
    def reset(self):
        """重置倒计时"""
        self.stop()
        self.remaining = self.duration
        print(f"🔄 {self.name} 已重置")
        
    def _countdown_loop(self):
        """倒计时循环"""
        while self.is_running and self.remaining > 0:
            if not self.is_paused:
                self.remaining -= 1
                self._display_progress()
                
            time.sleep(1)
            
        if self.remaining <= 0 and self.is_running:
            self._on_finished()
            
    def _display_progress(self):
        """显示进度"""
        progress_bar = self._get_progress_bar()
        time_str = self._format_time(self.remaining)
        percentage = ((self.duration - self.remaining) / self.duration) * 100
        
        # 清除当前行并显示新的进度
        sys.stdout.write(f"\r⏰ {self.name}: {time_str} {progress_bar} {percentage:.1f}%")
        sys.stdout.flush()
        
    def _get_progress_bar(self, length: int = 20) -> str:
        """获取进度条"""
        if self.duration == 0:
            return "█" * length
            
        progress = (self.duration - self.remaining) / self.duration
        filled_length = int(length * progress)
        bar = "█" * filled_length + "░" * (length - filled_length)
        return f"[{bar}]"
        
    def _format_time(self, seconds: int) -> str:
        """格式化时间显示"""
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        else:
            return f"{minutes:02d}:{secs:02d}"
            
    def _on_finished(self):
        """倒计时完成时的处理"""
        print(f"\n🎉 {self.name} 倒计时完成！")
        if self.description:
            print(f"📝 {self.description}")
            
        # 播放提醒声音
        self._play_notification_sound()
        
        self.is_running = False
        
    def _play_notification_sound(self):
        """播放提醒声音"""
        if SOUND_AVAILABLE:
            try:
                # 这里可以放置音频文件路径，或者使用系统默认声音
                # playsound.playsound("notification.wav")
                print("🔔 提醒：倒计时完成！")
            except:
                print("🔔 提醒：倒计时完成！")
        else:
            # 使用系统铃声（适用于不同操作系统）
            if os.name == 'nt':  # Windows
                import winsound
                winsound.Beep(1000, 1000)
            else:  # Unix/Linux/Mac
                print("\a")  # 系统铃声
                
    def get_status(self) -> Dict:
        """获取当前状态"""
        return {
            "name": self.name,
            "duration": self.duration,
            "remaining": self.remaining,
            "is_running": self.is_running,
            "is_paused": self.is_paused,
            "description": self.description,
            "progress": ((self.duration - self.remaining) / self.duration) * 100 if self.duration > 0 else 0
        }


class CountdownManager:
    """倒计时管理器"""
    
    def __init__(self):
        self.timers: List[CountdownTimer] = []
        self.presets = {
            "番茄钟": 25 * 60,  # 25分钟
            "短休息": 5 * 60,   # 5分钟
            "长休息": 15 * 60,  # 15分钟
            "专注时间": 45 * 60, # 45分钟
            "快速休息": 2 * 60   # 2分钟
        }
        
    def create_timer(self, name: str, duration: int, description: str = "") -> CountdownTimer:
        """创建新的倒计时器"""
        timer = CountdownTimer(name, duration, description)
        self.timers.append(timer)
        return timer
        
    def create_preset_timer(self, preset_name: str, custom_name: str = None) -> Optional[CountdownTimer]:
        """创建预设倒计时器"""
        if preset_name not in self.presets:
            print(f"❌ 预设 '{preset_name}' 不存在")
            return None
            
        name = custom_name or preset_name
        duration = self.presets[preset_name]
        return self.create_timer(name, duration, f"预设倒计时：{preset_name}")
        
    def list_timers(self):
        """列出所有倒计时器"""
        if not self.timers:
            print("📝 当前没有倒计时器")
            return
            
        print("\n📋 当前倒计时器列表：")
        for i, timer in enumerate(self.timers, 1):
            status = timer.get_status()
            state = "运行中" if status["is_running"] else ("暂停" if status["is_paused"] else "停止")
            print(f"{i}. {status['name']} - {timer._format_time(status['remaining'])} ({state})")
            
    def get_timer_by_name(self, name: str) -> Optional[CountdownTimer]:
        """根据名称获取倒计时器"""
        for timer in self.timers:
            if timer.name == name:
                return timer
        return None
        
    def remove_timer(self, name: str) -> bool:
        """删除倒计时器"""
        timer = self.get_timer_by_name(name)
        if timer:
            timer.stop()
            self.timers.remove(timer)
            print(f"🗑️  已删除倒计时器：{name}")
            return True
        print(f"❌ 未找到倒计时器：{name}")
        return False
        
    def stop_all(self):
        """停止所有倒计时器"""
        for timer in self.timers:
            timer.stop()
        print("⏹️  已停止所有倒计时器")
        
    def list_presets(self):
        """列出所有预设"""
        print("\n🎯 可用预设：")
        for name, duration in self.presets.items():
            minutes = duration // 60
            print(f"  • {name}: {minutes}分钟")


def parse_time_input(time_str: str) -> int:
    """解析时间输入，支持多种格式"""
    time_str = time_str.strip().lower()
    
    # 支持的格式：
    # "25m" -> 25分钟
    # "1h30m" -> 1小时30分钟
    # "90s" -> 90秒
    # "1:30:00" -> 1小时30分钟
    # "30" -> 30秒（默认）
    
    total_seconds = 0
    
    try:
        # 格式：HH:MM:SS 或 MM:SS
        if ":" in time_str:
            parts = time_str.split(":")
            if len(parts) == 3:  # HH:MM:SS
                total_seconds = int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
            elif len(parts) == 2:  # MM:SS
                total_seconds = int(parts[0]) * 60 + int(parts[1])
        else:
            # 格式：数字+单位
            import re
            
            # 提取小时
            hours_match = re.search(r'(\d+)h', time_str)
            if hours_match:
                total_seconds += int(hours_match.group(1)) * 3600
                
            # 提取分钟
            minutes_match = re.search(r'(\d+)m', time_str)
            if minutes_match:
                total_seconds += int(minutes_match.group(1)) * 60
                
            # 提取秒
            seconds_match = re.search(r'(\d+)s', time_str)
            if seconds_match:
                total_seconds += int(seconds_match.group(1))
                
            # 如果没有单位，默认为秒
            if not any([hours_match, minutes_match, seconds_match]):
                if time_str.isdigit():
                    total_seconds = int(time_str)
                    
    except ValueError:
        return 0
        
    return total_seconds


def main():
    """主函数 - 交互式命令行界面"""
    manager = CountdownManager()
    
    print("🎯 欢迎使用倒计时工具！")
    print("输入 'help' 查看帮助信息")
    
    while True:
        try:
            command = input("\n⚡ 请输入命令: ").strip()
            
            if not command:
                continue
                
            parts = command.split()
            cmd = parts[0].lower()
            
            if cmd in ['quit', 'exit', 'q']:
                manager.stop_all()
                print("👋 再见！")
                break
                
            elif cmd == 'help':
                print_help()
                
            elif cmd == 'create':
                if len(parts) < 3:
                    print("❌ 用法: create <名称> <时间> [描述]")
                    print("   时间格式: 25m, 1h30m, 90s, 1:30:00, 30")
                    continue
                    
                name = parts[1]
                time_str = parts[2]
                description = " ".join(parts[3:]) if len(parts) > 3 else ""
                
                duration = parse_time_input(time_str)
                if duration <= 0:
                    print("❌ 无效的时间格式")
                    continue
                    
                timer = manager.create_timer(name, duration, description)
                print(f"✅ 创建倒计时器：{name} ({timer._format_time(duration)})")
                
            elif cmd == 'preset':
                if len(parts) < 2:
                    manager.list_presets()
                    continue
                    
                preset_name = parts[1]
                custom_name = parts[2] if len(parts) > 2 else None
                
                timer = manager.create_preset_timer(preset_name, custom_name)
                if timer:
                    print(f"✅ 创建预设倒计时器：{timer.name}")
                    
            elif cmd == 'start':
                if len(parts) < 2:
                    print("❌ 用法: start <倒计时器名称>")
                    continue
                    
                name = parts[1]
                timer = manager.get_timer_by_name(name)
                if timer:
                    timer.start()
                else:
                    print(f"❌ 未找到倒计时器：{name}")
                    
            elif cmd == 'pause':
                if len(parts) < 2:
                    print("❌ 用法: pause <倒计时器名称>")
                    continue
                    
                name = parts[1]
                timer = manager.get_timer_by_name(name)
                if timer:
                    timer.pause()
                else:
                    print(f"❌ 未找到倒计时器：{name}")
                    
            elif cmd == 'resume':
                if len(parts) < 2:
                    print("❌ 用法: resume <倒计时器名称>")
                    continue
                    
                name = parts[1]
                timer = manager.get_timer_by_name(name)
                if timer:
                    timer.resume()
                else:
                    print(f"❌ 未找到倒计时器：{name}")
                    
            elif cmd == 'stop':
                if len(parts) < 2:
                    print("❌ 用法: stop <倒计时器名称>")
                    continue
                    
                name = parts[1]
                timer = manager.get_timer_by_name(name)
                if timer:
                    timer.stop()
                else:
                    print(f"❌ 未找到倒计时器：{name}")
                    
            elif cmd == 'reset':
                if len(parts) < 2:
                    print("❌ 用法: reset <倒计时器名称>")
                    continue
                    
                name = parts[1]
                timer = manager.get_timer_by_name(name)
                if timer:
                    timer.reset()
                else:
                    print(f"❌ 未找到倒计时器：{name}")
                    
            elif cmd == 'list':
                manager.list_timers()
                
            elif cmd == 'remove':
                if len(parts) < 2:
                    print("❌ 用法: remove <倒计时器名称>")
                    continue
                    
                name = parts[1]
                manager.remove_timer(name)
                
            elif cmd == 'stopall':
                manager.stop_all()
                
            elif cmd == 'quick':
                # 快速倒计时：quick 25m 学习时间
                if len(parts) < 2:
                    print("❌ 用法: quick <时间> [描述]")
                    continue
                    
                time_str = parts[1]
                description = " ".join(parts[2:]) if len(parts) > 2 else "快速倒计时"
                
                duration = parse_time_input(time_str)
                if duration <= 0:
                    print("❌ 无效的时间格式")
                    continue
                    
                timer = manager.create_timer(f"快速_{int(time.time())}", duration, description)
                timer.start()
                
            else:
                print(f"❌ 未知命令: {cmd}")
                print("输入 'help' 查看帮助信息")
                
        except KeyboardInterrupt:
            print("\n\n👋 程序被中断，正在退出...")
            manager.stop_all()
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")


def print_help():
    """打印帮助信息"""
    help_text = """
🎯 倒计时工具帮助

📋 基本命令：
  create <名称> <时间> [描述]  - 创建倒计时器
  preset <预设名> [自定义名]   - 创建预设倒计时器
  start <名称>               - 开始倒计时
  pause <名称>               - 暂停倒计时
  resume <名称>              - 恢复倒计时
  stop <名称>                - 停止倒计时
  reset <名称>               - 重置倒计时
  list                       - 列出所有倒计时器
  remove <名称>              - 删除倒计时器
  stopall                    - 停止所有倒计时器
  quick <时间> [描述]         - 快速创建并开始倒计时
  help                       - 显示帮助信息
  quit/exit/q                - 退出程序

⏰ 时间格式：
  25m          - 25分钟
  1h30m        - 1小时30分钟
  90s          - 90秒
  1:30:00      - 1小时30分钟0秒
  30:00        - 30分钟0秒
  30           - 30秒

🎯 预设倒计时：
  番茄钟       - 25分钟
  短休息       - 5分钟
  长休息       - 15分钟
  专注时间     - 45分钟
  快速休息     - 2分钟

💡 使用示例：
  create 学习 25m 数学作业
  preset 番茄钟 数学学习
  start 学习
  quick 5m 休息时间
"""
    print(help_text)


if __name__ == "__main__":
    main()

