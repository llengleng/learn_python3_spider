#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单倒计时工具
适合快速使用的命令行倒计时器
"""

import time
import sys
import argparse
from datetime import datetime, timedelta


def format_time(seconds):
    """格式化时间显示"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"


def parse_time_input(time_str):
    """解析时间输入"""
    time_str = time_str.strip().lower()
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
                
            # 如果没有单位，默认为分钟
            if not any([hours_match, minutes_match, seconds_match]):
                if time_str.isdigit():
                    total_seconds = int(time_str) * 60  # 默认分钟
                    
    except ValueError:
        return 0
        
    return total_seconds


def get_progress_bar(current, total, length=30):
    """获取进度条"""
    if total == 0:
        return "█" * length
        
    progress = (total - current) / total
    filled_length = int(length * progress)
    bar = "█" * filled_length + "░" * (length - filled_length)
    return f"[{bar}]"


def countdown(duration, message="倒计时"):
    """执行倒计时"""
    total_duration = duration
    
    print(f"🚀 开始{message}：{format_time(duration)}")
    print("按 Ctrl+C 可以停止倒计时\n")
    
    try:
        while duration > 0:
            # 计算进度
            progress_bar = get_progress_bar(duration, total_duration)
            percentage = ((total_duration - duration) / total_duration) * 100
            
            # 显示倒计时
            time_str = format_time(duration)
            sys.stdout.write(f"\r⏰ {message}: {time_str} {progress_bar} {percentage:.1f}%")
            sys.stdout.flush()
            
            time.sleep(1)
            duration -= 1
            
        # 倒计时完成
        print(f"\n\n🎉 {message}完成！")
        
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
            
        print("🔔 时间到！")
        
    except KeyboardInterrupt:
        print(f"\n\n⏹️ {message}已停止")
        return False
        
    return True


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="简单倒计时工具")
    parser.add_argument("time", help="倒计时时间 (例如: 25m, 1h30m, 90s, 1:30:00)")
    parser.add_argument("-m", "--message", default="倒计时", help="倒计时消息")
    parser.add_argument("--pomodoro", action="store_true", help="番茄钟模式 (25分钟)")
    parser.add_argument("--break", action="store_true", help="休息模式 (5分钟)")
    
    args = parser.parse_args()
    
    # 预设模式
    if args.pomodoro:
        duration = 25 * 60  # 25分钟
        message = "番茄钟"
    elif getattr(args, 'break'):
        duration = 5 * 60   # 5分钟
        message = "休息时间"
    else:
        duration = parse_time_input(args.time)
        message = args.message
        
    if duration <= 0:
        print("❌ 无效的时间格式")
        print("支持的格式：25m, 1h30m, 90s, 1:30:00, 30")
        return
        
    countdown(duration, message)


if __name__ == "__main__":
    # 如果没有命令行参数，进入交互模式
    if len(sys.argv) == 1:
        print("🎯 简单倒计时工具")
        print("输入时间开始倒计时，输入 'quit' 退出")
        print("时间格式：25m, 1h30m, 90s, 1:30:00")
        print("预设：pomodoro (25分钟), break (5分钟)")
        
        while True:
            try:
                user_input = input("\n⚡ 请输入时间或命令: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 再见！")
                    break
                    
                if user_input.lower() == 'pomodoro':
                    countdown(25 * 60, "番茄钟")
                elif user_input.lower() == 'break':
                    countdown(5 * 60, "休息时间")
                else:
                    duration = parse_time_input(user_input)
                    if duration > 0:
                        countdown(duration)
                    else:
                        print("❌ 无效的时间格式")
                        
            except KeyboardInterrupt:
                print("\n👋 再见！")
                break
            except EOFError:
                print("\n👋 再见！")
                break
    else:
        main()

