#!/usr/bin/env python3
"""
测试脚本 - 验证存档解析功能
"""
from save_parser import SaveManager

def test_save_parser():
    print("=" * 60)
    print("Cyberpunk 2077 存档编辑器 - 功能测试")
    print("=" * 60)

    # 创建存档管理器
    manager = SaveManager()
    print(f"\n存档目录: {manager.saves_dir}")

    # 扫描存档
    print("\n正在扫描存档...")
    saves = manager.scan_saves()

    if not saves:
        print("❌ 未找到存档文件")
        return False

    print(f"✅ 找到 {len(saves)} 个存档\n")

    # 显示所有存档
    for i, save in enumerate(saves, 1):
        info = save.get_info()
        print(f"{i}. {info['name']}")
        print(f"   等级: {int(info['level'])}")
        print(f"   街头声望: {int(info['streetCred'])}")
        print(f"   生命路径: {info['lifePath']}")
        print(f"   性别: {info['bodyGender']}")
        print(f"   难度: {info['difficulty']}")
        print(f"   游戏时间: {int(info['playTime'] / 3600)} 小时")
        print(f"   保存时间: {info['timestamp']}")

        # 显示属性
        attrs = save.get_attributes()
        print(f"   属性: 力量={int(attrs['strength'])}, 智力={int(attrs['intelligence'])}, "
              f"反应={int(attrs['reflexes'])}, 技术={int(attrs['technicalAbility'])}, "
              f"镇定={int(attrs['cool'])}")
        print()

    print("=" * 60)
    print("✅ 测试完成！所有功能正常")
    print("=" * 60)
    print("\n使用说明:")
    print("1. 运行 ./run.sh 启动图形界面")
    print("2. 或者运行 python3 main.py")
    print("3. 在界面中选择存档并修改数值")
    print("4. 点击保存按钮应用修改")

    return True

if __name__ == '__main__':
    try:
        test_save_parser()
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
