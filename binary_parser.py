"""
Cyberpunk 2077 二进制存档解析器 - 原型版本
基于CyberCAT项目的研究实现
"""
import struct
import lz4.block
from pathlib import Path
from typing import Optional, Tuple, List
from dataclasses import dataclass


@dataclass
class SaveFileHeader:
    """存档文件头"""
    magic: bytes  # VASC
    save_version: int
    game_version: int
    unknown1: int
    unknown2: int


class BinaryParser:
    """二进制存档解析器"""

    @staticmethod
    def read_header(data: bytes) -> Optional[SaveFileHeader]:
        """读取文件头"""
        try:
            # 检查魔数
            magic = data[0:4]
            if magic != b'VASC':
                print(f"Invalid magic: {magic}")
                return None

            # 解析头部信息
            # 格式：4s (magic) + I (save_version) + I (game_version) + I + I
            header_data = struct.unpack('<4sIIII', data[0:20])

            return SaveFileHeader(
                magic=header_data[0],
                save_version=header_data[1],
                game_version=header_data[2],
                unknown1=header_data[3],
                unknown2=header_data[4]
            )
        except Exception as e:
            print(f"Failed to parse header: {e}")
            return None

    @staticmethod
    def find_compression_table(data: bytes) -> Optional[int]:
        """查找压缩表位置（FZLC标记）"""
        try:
            # 搜索FZLC标记
            fzlc_pos = data.find(b'FZLC')
            if fzlc_pos == -1:
                print("FZLC marker not found")
                return None

            print(f"Found FZLC at position: {fzlc_pos}")
            return fzlc_pos
        except Exception as e:
            print(f"Failed to find compression table: {e}")
            return None

    @staticmethod
    def read_compression_table(data: bytes, table_pos: int) -> List[Tuple[int, int, int]]:
        """读取压缩表
        返回: [(offset, compressed_size, decompressed_size), ...]
        """
        chunks = []
        pos = table_pos + 4  # 跳过FZLC标记

        # 读取块数量
        if pos + 4 > len(data):
            return chunks

        chunk_count = struct.unpack('<I', data[pos:pos+4])[0]
        pos += 4

        print(f"压缩块数量: {chunk_count}")

        # 读取每个块的信息
        for i in range(chunk_count):
            if pos + 12 > len(data):
                break

            offset, compressed_size, decompressed_size = struct.unpack('<III', data[pos:pos+12])
            chunks.append((offset, compressed_size, decompressed_size))
            pos += 12

        return chunks

    @staticmethod
    def decompress_chunk(data: bytes, offset: int, compressed_size: int, decompressed_size: int) -> Optional[bytes]:
        """解压单个块"""
        try:
            chunk_data = data[offset:offset + compressed_size]

            if len(chunk_data) < 4:
                return None

            # 检查是否有LZ4块标记 (0x4C5A3443 = 'LZ4C')
            magic = struct.unpack('<I', chunk_data[0:4])[0]
            LZ4_CHUNK_MAGIC = 0x4C5A3443

            if magic == LZ4_CHUNK_MAGIC:
                # 跳过4字节标记，解压剩余数据
                compressed = chunk_data[4:]
                decompressed = lz4.block.decompress(
                    compressed,
                    uncompressed_size=decompressed_size
                )
                return decompressed
            else:
                # 未压缩的块，直接返回
                return chunk_data

        except Exception as e:
            print(f"解压块失败: {e}")
            return None

    @staticmethod
    def decompress_save(file_path: str) -> Optional[bytes]:
        """解压缩存档文件"""
        try:
            with open(file_path, 'rb') as f:
                data = f.read()

            print(f"File size: {len(data)} bytes")

            # 读取文件头
            header = BinaryParser.read_header(data)
            if not header:
                return None

            print(f"Header: {header}")

            # 查找压缩表
            fzlc_pos = BinaryParser.find_compression_table(data)
            if fzlc_pos is None:
                return None

            # 读取压缩表
            chunks = BinaryParser.read_compression_table(data, fzlc_pos)
            if not chunks:
                print("无法读取压缩表")
                return None

            # 解压所有块并合并
            decompressed_parts = []
            total_size = 0

            for i, (offset, compressed_size, decompressed_size) in enumerate(chunks):
                print(f"解压块 {i+1}/{len(chunks)}: offset={offset}, "
                      f"compressed={compressed_size}, decompressed={decompressed_size}")

                decompressed = BinaryParser.decompress_chunk(data, offset, compressed_size, decompressed_size)
                if decompressed is None:
                    print(f"块 {i+1} 解压失败")
                    return None

                decompressed_parts.append(decompressed)
                total_size += len(decompressed)

            # 合并所有解压后的数据
            result = b''.join(decompressed_parts)
            print(f"解压成功，总大小: {total_size} 字节")

            return result

        except Exception as e:
            print(f"Failed to decompress save: {e}")
            import traceback
            traceback.print_exc()
            return None

    @staticmethod
    def analyze_save_structure(file_path: str):
        """分析存档文件结构"""
        try:
            with open(file_path, 'rb') as f:
                data = f.read()

            print("=" * 60)
            print("存档文件结构分析")
            print("=" * 60)

            # 文件头
            header = BinaryParser.read_header(data)
            if header:
                print(f"\n文件头:")
                print(f"  Magic: {header.magic}")
                print(f"  Save Version: {header.save_version}")
                print(f"  Game Version: {header.game_version}")

            # 查找关键标记
            markers = [b'VASC', b'FZLC', b'EDON', b'DONE']
            print(f"\n关键标记位置:")
            for marker in markers:
                pos = data.find(marker)
                if pos != -1:
                    print(f"  {marker.decode('ascii', errors='ignore')}: {pos} (0x{pos:X})")

            # 文件大小
            print(f"\n文件大小: {len(data)} bytes ({len(data) / 1024:.2f} KB)")

            # 尝试查找"money"字符串
            money_pos = data.find(b'money')
            if money_pos != -1:
                print(f"\n找到'money'字符串位置: {money_pos} (0x{money_pos:X})")
                # 显示周围的数据
                start = max(0, money_pos - 20)
                end = min(len(data), money_pos + 20)
                print(f"  周围数据: {data[start:end]}")

            # 查找Items.money
            items_money = data.find(b'Items.money')
            if items_money != -1:
                print(f"\n找到'Items.money'位置: {items_money} (0x{items_money:X})")

            print("\n" + "=" * 60)

        except Exception as e:
            print(f"Analysis failed: {e}")


def test_parser():
    """测试解析器"""
    # 使用用户的存档文件
    save_path = Path.home() / "Library/Application Support/CD Projekt Red/Cyberpunk 2077/saves/AutoSave-0/sav.dat"

    if not save_path.exists():
        print(f"Save file not found: {save_path}")
        return

    print("开始分析存档文件...")
    BinaryParser.analyze_save_structure(str(save_path))

    print("\n\n尝试解压缩...")
    decompressed = BinaryParser.decompress_save(str(save_path))

    if decompressed:
        print(f"\n✅ 解压缩成功！")
        print(f"解压后大小: {len(decompressed)} bytes")

        # 在解压后的数据中查找money
        if b'money' in decompressed:
            print("✅ 在解压后的数据中找到'money'")
        if b'Items.money' in decompressed:
            print("✅ 在解压后的数据中找到'Items.money'")
    else:
        print("\n❌ 解压缩失败")


if __name__ == '__main__':
    test_parser()
