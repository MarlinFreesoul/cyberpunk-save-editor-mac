#!/usr/bin/env python3
"""分析解压后的存档数据结构"""

import struct
from pathlib import Path

def analyze_currency_area(data: bytes, pos: int):
    """分析Currency字符串周围的数据"""
    print("\n" + "=" * 60)
    print(f"分析Currency区域 (位置: {pos})")
    print("=" * 60)

    # 向前和向后各读取200字节
    start = max(0, pos - 200)
    end = min(len(data), pos + 200)
    region = data[start:end]

    print(f"\n完整区域 (hex):")
    for i in range(0, len(region), 32):
        offset = start + i
        chunk = region[i:i+32]
        hex_str = ' '.join(f'{b:02x}' for b in chunk)
        ascii_str = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in chunk)
        print(f"{offset:08x}  {hex_str:<96}  {ascii_str}")

    # 尝试在Currency后面查找数值
    currency_offset = pos - start
    print(f"\nCurrency字符串在区域中的偏移: {currency_offset}")

    # Currency字符串长度是8，加上NULL结尾是9
    value_start = currency_offset + 9

    if value_start + 8 <= len(region):
        # 尝试读取各种数值类型
        print(f"\nCurrency后面的数据解析:")

        # 32位整数
        try:
            int32_le = struct.unpack('<i', region[value_start:value_start+4])[0]
            int32_be = struct.unpack('>i', region[value_start:value_start+4])[0]
            uint32_le = struct.unpack('<I', region[value_start:value_start+4])[0]
            uint32_be = struct.unpack('>I', region[value_start:value_start+4])[0]
            print(f"  int32 (LE): {int32_le}")
            print(f"  int32 (BE): {int32_be}")
            print(f"  uint32 (LE): {uint32_le}")
            print(f"  uint32 (BE): {uint32_be}")
        except:
            pass

        # 64位整数
        try:
            int64_le = struct.unpack('<q', region[value_start:value_start+8])[0]
            int64_be = struct.unpack('>q', region[value_start:value_start+8])[0]
            uint64_le = struct.unpack('<Q', region[value_start:value_start+8])[0]
            uint64_be = struct.unpack('>Q', region[value_start:value_start+8])[0]
            print(f"  int64 (LE): {int64_le}")
            print(f"  int64 (BE): {int64_be}")
            print(f"  uint64 (LE): {uint64_le}")
            print(f"  uint64 (BE): {uint64_be}")
        except:
            pass

        # 浮点数
        try:
            float32_le = struct.unpack('<f', region[value_start:value_start+4])[0]
            float32_be = struct.unpack('>f', region[value_start:value_start+4])[0]
            print(f"  float32 (LE): {float32_le}")
            print(f"  float32 (BE): {float32_be}")
        except:
            pass

        # 双精度浮点数
        try:
            float64_le = struct.unpack('<d', region[value_start:value_start+8])[0]
            float64_be = struct.unpack('>d', region[value_start:value_start+8])[0]
            print(f"  float64 (LE): {float64_le}")
            print(f"  float64 (BE): {float64_be}")
        except:
            pass

    # 尝试在Currency前面查找数值
    print(f"\nCurrency前面的数据解析:")
    value_end = currency_offset
    if value_end >= 8:
        # 尝试读取各种数值类型
        # 32位整数
        try:
            int32_le = struct.unpack('<i', region[value_end-4:value_end])[0]
            uint32_le = struct.unpack('<I', region[value_end-4:value_end])[0]
            print(f"  int32 (LE, -4字节): {int32_le}")
            print(f"  uint32 (LE, -4字节): {uint32_le}")
        except:
            pass

        # 64位整数
        try:
            int64_le = struct.unpack('<q', region[value_end-8:value_end])[0]
            uint64_le = struct.unpack('<Q', region[value_end-8:value_end])[0]
            print(f"  int64 (LE, -8字节): {int64_le}")
            print(f"  uint64 (LE, -8字节): {uint64_le}")
        except:
            pass

        # 双精度浮点数
        try:
            float64_le = struct.unpack('<d', region[value_end-8:value_end])[0]
            print(f"  float64 (LE, -8字节): {float64_le}")
        except:
            pass


def search_all_currency_occurrences(data: bytes):
    """搜索所有Currency出现的位置"""
    print("\n" + "=" * 60)
    print("搜索所有Currency出现位置...")
    print("=" * 60)

    pattern = b'Currency'
    pos = 0
    occurrences = []

    while True:
        pos = data.find(pattern, pos)
        if pos == -1:
            break
        occurrences.append(pos)
        pos += 1

    print(f"\n找到 {len(occurrences)} 个Currency出现位置:")
    for i, pos in enumerate(occurrences):
        print(f"  {i+1}. 位置: {pos} (0x{pos:X})")

    return occurrences


def main():
    # 读取解压后的数据
    decompressed_path = Path("/tmp/decompressed_save.bin")

    if not decompressed_path.exists():
        print("请先运行 test_money_search.py 生成解压后的数据")
        return

    with open(decompressed_path, 'rb') as f:
        data = f.read()

    print(f"读取解压后的数据: {len(data)} bytes")

    # 搜索所有Currency出现位置
    occurrences = search_all_currency_occurrences(data)

    # 分析每个Currency区域
    for i, pos in enumerate(occurrences):
        analyze_currency_area(data, pos)
        if i < len(occurrences) - 1:
            input("\n按Enter继续分析下一个Currency区域...")


if __name__ == '__main__':
    main()
