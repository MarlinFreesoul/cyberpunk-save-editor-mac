#!/usr/bin/env python3
"""测试脚本：在解压后的存档中搜索金钱相关数据"""

from pathlib import Path
from binary_parser import BinaryParser
import struct

def search_patterns(data: bytes):
    """搜索各种可能的金钱相关模式"""

    print("=" * 60)
    print("搜索金钱相关字符串...")
    print("=" * 60)

    # 搜索各种可能的字符串
    patterns = [
        b'money',
        b'Money',
        b'MONEY',
        b'eurodollar',
        b'Eurodollar',
        b'eddies',
        b'Eddies',
        b'currency',
        b'Currency',
        b'Items.money',
        b'PlayerDevelopmentData',
        b'PlayerDevelopment',
        b'inventory',
        b'Inventory'
    ]

    found_any = False
    for pattern in patterns:
        pos = data.find(pattern)
        if pos != -1:
            found_any = True
            print(f"\n✅ 找到 '{pattern.decode('utf-8', errors='ignore')}' 在位置: {pos} (0x{pos:X})")

            # 显示周围的数据
            start = max(0, pos - 40)
            end = min(len(data), pos + 40)
            context = data[start:end]

            print(f"  周围数据 (hex): {context.hex()}")
            print(f"  周围数据 (ascii): {context}")

            # 尝试解析附近的整数值
            if pos + 4 <= len(data):
                # 尝试读取后面的4字节整数
                try:
                    value_le = struct.unpack('<I', data[pos+len(pattern):pos+len(pattern)+4])[0]
                    value_be = struct.unpack('>I', data[pos+len(pattern):pos+len(pattern)+4])[0]
                    print(f"  后续4字节 (little-endian): {value_le}")
                    print(f"  后续4字节 (big-endian): {value_be}")
                except:
                    pass

    if not found_any:
        print("\n❌ 未找到任何金钱相关字符串")

    # 搜索NULL结尾的字符串
    print("\n" + "=" * 60)
    print("搜索NULL结尾的字符串...")
    print("=" * 60)

    # 查找所有可打印的NULL结尾字符串
    strings = []
    current_string = b''
    for i, byte in enumerate(data):
        if 32 <= byte <= 126:  # 可打印ASCII
            current_string += bytes([byte])
        elif byte == 0 and len(current_string) > 3:
            strings.append((i - len(current_string), current_string))
            current_string = b''
        else:
            current_string = b''

    # 过滤包含money相关的字符串
    money_strings = [s for s in strings if b'money' in s[1].lower() or b'euro' in s[1].lower() or b'eddi' in s[1].lower()]

    if money_strings:
        print(f"\n找到 {len(money_strings)} 个包含金钱关键词的字符串:")
        for pos, string in money_strings[:20]:  # 只显示前20个
            print(f"  位置 {pos} (0x{pos:X}): {string}")
    else:
        print("\n未找到包含金钱关键词的NULL结尾字符串")

    # 分析数据结构
    print("\n" + "=" * 60)
    print("数据结构分析...")
    print("=" * 60)
    print(f"总大小: {len(data)} bytes ({len(data) / 1024:.2f} KB)")
    print(f"前100字节 (hex): {data[:100].hex()}")
    print(f"前100字节 (ascii): {data[:100]}")


def main():
    save_path = Path.home() / "Library/Application Support/CD Projekt Red/Cyberpunk 2077/saves/AutoSave-0/sav.dat"

    if not save_path.exists():
        print(f"存档文件不存在: {save_path}")
        return

    print("开始解压存档...")
    decompressed = BinaryParser.decompress_save(str(save_path))

    if not decompressed:
        print("解压失败")
        return

    print(f"\n解压成功，大小: {len(decompressed)} bytes\n")

    # 搜索模式
    search_patterns(decompressed)

    # 保存解压后的数据以供进一步分析
    output_path = Path("/tmp/decompressed_save.bin")
    with open(output_path, 'wb') as f:
        f.write(decompressed)
    print(f"\n解压后的数据已保存到: {output_path}")


if __name__ == '__main__':
    main()
