# Cyberpunk 2077 存档编辑器 - 技术总结

## 存档文件结构

### 存档文件夹内容
每个存档是一个文件夹，包含3个文件：
```
AutoSave-0/
├── metadata.9.json    # JSON格式，可直接编辑
├── sav.dat           # 二进制格式，需要解析
└── screenshot.png    # 存档截图
```

### metadata.9.json（v1.1已支持）
**可编辑内容：**
- ✅ 等级 (level)
- ✅ 街头声望 (streetCred)
- ✅ 属性点 (strength, intelligence, reflexes, technicalAbility, cool)
- ✅ 技能等级 (gunslinger, assault, demolition, athletics, brawling, coldBlood, stealth, engineering, crafting, hacking, combatHacking)
- ✅ 游戏时间 (playTime, playthroughTime)
- ✅ 难度 (difficulty)
- ✅ 性别 (bodyGender, brainGender)
- ✅ 生命之路 (lifePath)
- ✅ 位置 (playerPosition)
- ✅ Facts系统 (facts) - 用于关系、任务状态等

**不包含：**
- ❌ 金钱
- ❌ 物品数量
- ❌ 武器装备
- ❌ 制作材料
- ❌ 生命值/耐力/RAM等实时数据

### sav.dat（v2.0目标）
**二进制格式：**
```
VASC (头部)
  ├─ 存档版本
  ├─ 游戏版本
  └─ 其他元数据

FZLC (压缩表)
  ├─ 压缩块数量
  └─ 每个块的信息
      ├─ 偏移量
      ├─ 压缩大小
      └─ 解压大小

LZ4压缩块 × N
  ├─ LZ4C标记（如果压缩）
  └─ 压缩数据

EDON (尾部)
```

**包含内容：**
- ✅ 金钱 (Currency)
- ✅ 物品清单 (Inventory)
- ✅ 武器装备
- ✅ 制作材料
- ✅ 生命值/耐力/RAM
- ✅ 任务进度详细数据
- ✅ 世界状态

## v1.1 vs v2.0 功能对比

| 功能 | v1.1 | v2.0 |
|------|------|------|
| 等级编辑 | ✅ | ✅ |
| 属性点编辑 | ✅ | ✅ |
| 技能等级编辑 | ✅ | ✅ |
| Facts编辑（关系等） | ✅ | ✅ |
| 位置传送 | ✅ | ✅ |
| 难度设置 | ✅ | ✅ |
| **金钱编辑** | ❌ | ✅ |
| **物品数量编辑** | ❌ | ✅ |
| **武器添加/删除** | ❌ | ✅ |
| **装备修改** | ❌ | ✅ |
| **制作材料编辑** | ❌ | ✅ |
| **无限生命/耐力** | ❌ | ✅ |

## v2.0实现方案对比

### 方案A：Python.NET + CyberCAT-Core（推荐）⭐

**优势：**
- ⏱️ 开发时间：1-2周
- 🛡️ 稳定性：使用经过验证的库
- 🔧 维护性：CyberCAT持续更新
- 📦 完整性：支持所有存档数据

**实现步骤：**
1. 安装Python.NET：`pip install pythonnet`
2. 下载CyberCAT-Core.dll
3. 创建Python包装器
4. 集成到现有GUI

**代码示例：**
```python
import clr
clr.AddReference('CyberCAT.Core')
from CyberCAT.Core import SaveFile

# 打开存档
save = SaveFile('path/to/sav.dat')

# 读取金钱
money = save.PlayerDevelopmentData.Money

# 修改金钱
save.PlayerDevelopmentData.Money = 999999

# 保存
save.Save()
```

### 方案B：纯Python实现

**劣势：**
- ⏱️ 开发时间：8-12周
- 🔬 复杂度：需要深入研究RED Engine格式
- 🐛 风险：容易出错
- 🔧 维护：需要持续跟进游戏更新

**需要实现：**
- 完整的序列化/反序列化系统
- 数百种数据类型定义
- 类型系统和解析器
- 数据验证和错误处理

### 方案C：CyberCAT CLI包装器

**劣势：**
- 🐌 性能：需要多次进程调用
- 📦 依赖：需要用户安装CyberCAT
- 🎨 体验：不如原生集成流畅

## 技术细节

### 已完成的研究
1. ✅ 实现了分块LZ4解压缩
2. ✅ 成功解压sav.dat（33块，2.3MB）
3. ✅ 定位Currency字符串位置：0x1E4ACB
4. ✅ 确认数据使用复杂的二进制序列化格式

### 解压缩实现
```python
# binary_parser.py
class BinaryParser:
    @staticmethod
    def decompress_save(file_path: str) -> Optional[bytes]:
        # 1. 读取文件
        # 2. 解析VASC头部
        # 3. 查找FZLC压缩表
        # 4. 读取压缩块信息
        # 5. 逐块解压LZ4数据
        # 6. 合并所有解压后的数据
        pass
```

### CyberCAT项目结构
```
CyberCAT/
├── CyberCAT.Core/           # 核心库（我们需要的）
│   ├── Classes/
│   │   ├── SaveFile.cs      # 存档文件主类
│   │   ├── Parsers/         # 各种解析器
│   │   └── NodeRepresentations/  # 数据结构
│   └── DumpFormatters/      # 格式化输出
└── CyberCAT/                # GUI应用
```

## 推荐实施计划

### 第1周：基础集成
- [ ] 安装Python.NET
- [ ] 下载/编译CyberCAT-Core.dll
- [ ] 创建基础Python包装器
- [ ] 测试读取/写入功能

### 第2周：GUI集成
- [ ] 在v1.1基础上添加v2.0标签页
- [ ] 实现金钱编辑界面
- [ ] 实现物品编辑界面
- [ ] 实现武器管理界面
- [ ] 完整测试

### 预期成果
- 完整的存档编辑器
- 支持所有常用编辑功能
- 稳定可靠
- 易于维护和更新

## 结论

**强烈推荐方案A（Python.NET + CyberCAT-Core）**

原因：
1. 快速实现（1-2周 vs 8-12周）
2. 利用成熟代码（避免重复造轮子）
3. 稳定可靠（CyberCAT被广泛使用）
4. 易于维护（跟随CyberCAT更新）
5. 功能完整（支持所有存档数据）

下一步：等待确认后开始实施方案A。
