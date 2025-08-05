#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
倒计时工具演示脚本
展示如何使用不同的倒计时工具
"""

import subprocess
import sys
import time
import os


def print_banner():
    """打印横幅"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🎯 倒计时工具演示                          ║
    ║                                                              ║
    ║  这个演示将展示三种不同的倒计时工具：                        ║
    ║  1. 完整功能版本 (countdown_timer.py)                       ║
    ║  2. 简化版本 (simple_countdown.py)                          ║
    ║  3. 图形界面版本 (gui_countdown.py)                         ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def check_files():
    """检查文件是否存在"""
    files = [
        'countdown_timer.py',
        'simple_countdown.py', 
        'gui_countdown.py'
    ]
    
    missing_files = []
    for file in files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ 缺少文件: {', '.join(missing_files)}")
        return False
    
    print("✅ 所有文件检查完毕")
    return True


def demo_simple_countdown():
    """演示简化版倒计时"""
    print("\n" + "="*60)
    print("📱 演示 1: 简化版倒计时工具")
    print("="*60)
    
    print("\n这是最简单的倒计时工具，适合快速使用。")
    print("支持命令行参数和交互模式。")
    
    choice = input("\n是否运行5秒演示倒计时？(y/n): ").lower()
    if choice == 'y':
        print("\n🚀 启动5秒倒计时演示...")
        try:
            subprocess.run([sys.executable, 'simple_countdown.py', '5s', '-m', '演示倒计时'], 
                         timeout=10)
        except subprocess.TimeoutExpired:
            print("演示超时")
        except KeyboardInterrupt:
            print("\n演示被中断")
    
    print("\n💡 其他使用方式：")
    print("  python simple_countdown.py 25m          # 25分钟倒计时")
    print("  python simple_countdown.py --pomodoro   # 番茄钟模式")
    print("  python simple_countdown.py --break      # 休息模式")


def demo_gui_countdown():
    """演示图形界面版倒计时"""
    print("\n" + "="*60)
    print("🖥️  演示 2: 图形界面倒计时工具")
    print("="*60)
    
    print("\n这是可视化的倒计时工具，界面友好，功能直观。")
    print("包含时间选择器、预设按钮、进度条等功能。")
    
    choice = input("\n是否启动图形界面？(y/n): ").lower()
    if choice == 'y':
        print("\n🚀 启动图形界面...")
        print("💡 提示：在图形界面中可以：")
        print("  - 设置小时、分钟、秒")
        print("  - 点击预设按钮快速设置时间")
        print("  - 使用开始、暂停、停止、重置按钮")
        print("  - 输入任务描述")
        
        try:
            subprocess.run([sys.executable, 'gui_countdown.py'])
        except KeyboardInterrupt:
            print("\n图形界面已关闭")


def demo_full_countdown():
    """演示完整功能版倒计时"""
    print("\n" + "="*60)
    print("⚙️  演示 3: 完整功能倒计时工具")
    print("="*60)
    
    print("\n这是功能最全面的倒计时工具，支持：")
    print("  ✅ 多个倒计时器同时运行")
    print("  ✅ 暂停/恢复功能")
    print("  ✅ 预设倒计时")
    print("  ✅ 任务管理")
    print("  ✅ 交互式命令行界面")
    
    print("\n💡 常用命令：")
    print("  create <名称> <时间> [描述]  - 创建倒计时器")
    print("  preset <预设名>             - 创建预设倒计时器")
    print("  start <名称>                - 开始倒计时")
    print("  list                        - 列出所有倒计时器")
    print("  quick <时间> [描述]         - 快速倒计时")
    print("  help                        - 显示帮助")
    
    choice = input("\n是否启动完整功能版？(y/n): ").lower()
    if choice == 'y':
        print("\n🚀 启动完整功能版...")
        print("💡 提示：输入 'help' 查看所有命令，输入 'quit' 退出")
        
        try:
            subprocess.run([sys.executable, 'countdown_timer.py'])
        except KeyboardInterrupt:
            print("\n程序已退出")


def show_usage_examples():
    """显示使用示例"""
    print("\n" + "="*60)
    print("📚 使用示例")
    print("="*60)
    
    examples = [
        {
            "场景": "番茄工作法",
            "工具": "完整功能版",
            "命令": [
                "python countdown_timer.py",
                "> preset 番茄钟 工作时间",
                "> start 工作时间",
                "# 25分钟后",
                "> preset 短休息 休息时间", 
                "> start 休息时间"
            ]
        },
        {
            "场景": "快速倒计时",
            "工具": "简化版",
            "命令": [
                "python simple_countdown.py 10m"
            ]
        },
        {
            "场景": "会议提醒",
            "工具": "图形界面版",
            "命令": [
                "python gui_countdown.py",
                "# 在界面中设置15分钟，任务描述填写'会议准备'"
            ]
        },
        {
            "场景": "学习计划",
            "工具": "完整功能版",
            "命令": [
                "python countdown_timer.py",
                "> create 数学 45m 数学作业",
                "> create 英语 30m 英语阅读",
                "> start 数学"
            ]
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['场景']} ({example['工具']})")
        for cmd in example['命令']:
            print(f"   {cmd}")


def main():
    """主函数"""
    print_banner()
    
    if not check_files():
        print("\n❌ 请确保所有倒计时工具文件都在当前目录中")
        return
    
    while True:
        print("\n" + "="*60)
        print("🎯 选择演示内容：")
        print("="*60)
        print("1. 简化版倒计时工具演示")
        print("2. 图形界面倒计时工具演示") 
        print("3. 完整功能倒计时工具演示")
        print("4. 查看使用示例")
        print("5. 退出演示")
        
        try:
            choice = input("\n请选择 (1-5): ").strip()
            
            if choice == '1':
                demo_simple_countdown()
            elif choice == '2':
                demo_gui_countdown()
            elif choice == '3':
                demo_full_countdown()
            elif choice == '4':
                show_usage_examples()
            elif choice == '5':
                print("\n👋 感谢使用倒计时工具演示！")
                break
            else:
                print("❌ 无效选择，请输入 1-5")
                
        except KeyboardInterrupt:
            print("\n\n👋 演示被中断，再见！")
            break
        except EOFError:
            print("\n\n👋 再见！")
            break


if __name__ == "__main__":
    main()

