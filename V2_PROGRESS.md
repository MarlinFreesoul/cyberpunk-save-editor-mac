# v2.0 开发进度报告

## 已完成的工作

### 1. 二进制解压缩 ✅
- 实现了基于CyberCAT的分块LZ4解压缩
- 成功解压sav.dat文件（33个压缩块，2.3MB数据）
- 解压成功率：100%

### 2. 数据结构研究 ✅
- 确认文件格式：VASC头部 → FZLC压缩表 → LZ4压缩块 → EDON尾部
- 发现Currency字符串位置：0x1E4ACB
- 发现inventory相关字符串
- 解压后的数据使用复杂的二进制序列化格式

## 当前挑战

### 金钱数据解析的复杂性
1. **序列化格式未知**：Cyberpunk 2077使用自定义的二进制序列化格式
2. **数据结构复杂**：金钱、物品、武器等数据交织在一起
3. **缺少文档**：没有官方的存档格式文档

### CyberCAT项目的启示
CyberCAT是一个成熟的C#项目，包含：
- 完整的序列化/反序列化系统
- 数千行的数据结构定义
- 复杂的类型系统和解析器

**从零实现类似系统需要：**
- 深入理解RED Engine 4的序列化格式
- 实现完整的类型系统
- 处理数百种不同的数据类型
- 预计开发时间：8-12周

## 推荐方案

### 方案A：混合方案（推荐）⭐
**时间：1-2周**

1. **v1.1继续使用**（已完成）
   - 等级、属性、技能、Facts等编辑
   - 位置传送、难度设置等

2. **集成CyberCAT-Core**
   - 使用Python.NET调用CyberCAT的C#库
   - 利用现有的成熟解析器
   - 实现金钱、物品编辑功能

3. **优势**
   - 快速实现v2.0功能
   - 利用经过验证的代码
   - 降低开发风险
   - 易于维护

### 方案B：纯Python实现
**时间：8-12周**

完全用Python重写CyberCAT的核心功能：
- 序列化系统
- 类型系统
- 数据结构定义
- 解析器

**不推荐原因：**
- 开发时间长
- 需要深入研究RED Engine格式
- 容易出错
- 维护成本高

### 方案C：使用CyberCAT CLI
**时间：3-5天**

创建Python包装器调用CyberCAT的命令行工具：
- 导出存档为JSON
- 修改JSON
- 重新导入

**缺点：**
- 依赖外部工具
- 性能较差
- 用户体验不佳

## 下一步行动

### 如果选择方案A（推荐）

1. **安装Python.NET**
   ```bash
   pip install pythonnet
   ```

2. **下载CyberCAT-Core DLL**
   - 从GitHub Releases下载
   - 或者编译源代码

3. **创建Python包装器**
   ```python
   import clr
   clr.AddReference('CyberCAT.Core')
   from CyberCAT.Core import SaveFile

   # 打开存档
   save = SaveFile('path/to/sav.dat')

   # 修改金钱
   save.PlayerDevelopmentData.Money = 999999

   # 保存
   save.Save()
   ```

4. **集成到GUI**
   - 在v1.1基础上添加v2.0功能
   - 金钱编辑
   - 物品数量编辑
   - 武器添加

### 预期成果

**v2.0功能列表：**
- ✅ v1.1所有功能（等级、属性、技能、Facts等）
- 🆕 金钱编辑
- 🆕 物品数量编辑
- 🆕 武器添加/删除
- 🆕 装备修改
- 🆕 制作材料编辑

## 技术细节

### Python.NET集成示例

```python
# save_editor_v2.py
import clr
import sys
from pathlib import Path

# 添加CyberCAT.Core.dll引用
dll_path = Path(__file__).parent / 'lib' / 'CyberCAT.Core.dll'
clr.AddReference(str(dll_path))

from CyberCAT.Core.Classes import SaveFile
from CyberCAT.Core.Classes.Parsers import PlayerDevelopmentDataParser

class SaveEditorV2:
    def __init__(self, save_path: str):
        self.save_file = SaveFile(save_path)

    def get_money(self) -> int:
        """获取金钱"""
        return self.save_file.PlayerDevelopmentData.Money

    def set_money(self, amount: int):
        """设置金钱"""
        self.save_file.PlayerDevelopmentData.Money = amount

    def save(self):
        """保存存档"""
        self.save_file.Save()
```

### GUI集成

在现有的PyQt6 GUI中添加新标签页：

```python
def create_money_tab(self):
    """创建金钱和物品编辑标签页"""
    tab = QWidget()
    layout = QVBoxLayout()

    # 金钱编辑
    money_group = QGroupBox("金钱")
    money_layout = QFormLayout()

    self.money_input = QSpinBox()
    self.money_input.setRange(0, 999999999)
    money_layout.addRow("金钱数量:", self.money_input)

    money_group.setLayout(money_layout)
    layout.addWidget(money_group)

    # 应用按钮
    apply_btn = QPushButton("应用修改")
    apply_btn.clicked.connect(self.apply_money_changes)
    layout.addWidget(apply_btn)

    tab.setLayout(layout)
    return tab
```

## 总结

**推荐方案A**，原因：
1. ✅ 快速实现（1-2周 vs 8-12周）
2. ✅ 利用成熟代码（CyberCAT已被广泛使用）
3. ✅ 降低风险（避免重新发明轮子）
4. ✅ 易于维护（CyberCAT持续更新）
5. ✅ 完整功能（支持所有存档编辑需求）

**下一步：**
等待您的确认，然后开始实现方案A。
