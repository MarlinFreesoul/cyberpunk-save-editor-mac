# 使用演示

## 测试程序功能

在启动GUI之前，可以先运行测试脚本验证功能：

```bash
cd ~/cyberpunk-save-editor
source venv/bin/activate
python3 test.py
```

这会显示所有存档的详细信息，确认程序可以正确读取存档。

## 启动图形界面

```bash
./run.sh
```

或者：

```bash
source venv/bin/activate
python3 main.py
```

## 界面说明

### 左侧面板 - 存档列表
- 显示所有可用的存档
- 格式：`存档名称 - Lv.等级 - 保存时间`
- 点击任意存档进行编辑

### 右侧面板 - 编辑区域

#### 存档信息栏
显示当前选中存档的详细信息：
- 存档名称
- 等级和街头声望
- 生命路径（Corporate/Nomad/Street Kid）
- 性别
- 难度
- 游戏时间
- 保存时间

#### 基础属性标签页
可以修改：
- **等级**：1-60
- **街头声望**：1-50
- **属性点**：
  - 力量 (Strength)
  - 智力 (Intelligence)
  - 反应 (Reflexes)
  - 技术 (Technical Ability)
  - 镇定 (Cool)

#### 技能等级标签页
可以修改11种技能：
- 手枪 (Gunslinger)
- 突击 (Assault)
- 爆破 (Demolition)
- 运动 (Athletics)
- 格斗 (Brawling)
- 冷血 (Cold Blood)
- 潜行 (Stealth)
- 工程 (Engineering)
- 制作 (Crafting)
- 黑客 (Hacking)
- 战斗黑客 (Combat Hacking)

## 操作流程

1. **选择存档**
   - 在左侧列表点击要编辑的存档
   - 右侧会显示存档详细信息

2. **修改数值**
   - 切换到"基础属性"或"技能等级"标签页
   - 使用数字输入框或上下箭头修改数值

3. **保存修改**
   - 点击"💾 保存修改"按钮
   - 程序会自动创建 `.backup` 备份文件
   - 显示保存成功提示

4. **创建备份**（可选）
   - 点击"📦 创建备份"按钮
   - 会在存档目录创建完整的存档副本
   - 备份格式：`backup_YYYYMMDD_HHMMSS`

## 示例：将角色升到满级

1. 启动程序
2. 选择要修改的存档
3. 在"基础属性"标签页：
   - 等级改为 60
   - 街头声望改为 50
   - 所有属性点改为 20
4. 在"技能等级"标签页：
   - 将需要的技能改为 20
5. 点击"保存修改"
6. 启动游戏，加载存档，享受满级角色！

## 注意事项

### ⚠️ 使用前必读

1. **关闭游戏**
   - 必须完全关闭游戏后再使用编辑器
   - 游戏运行时修改可能导致存档损坏

2. **备份存档**
   - 虽然程序会自动备份，但建议手动备份整个存档文件夹
   - 存档位置：`~/Library/Application Support/CD Projekt Red/Cyberpunk 2077/saves/`

3. **数值限制**
   - 不要超过游戏允许的最大值
   - 等级：1-60
   - 街头声望：1-50
   - 属性：3-20
   - 技能：0-20

4. **恢复备份**
   - 如果出现问题，可以恢复 `.backup` 文件
   - 删除当前的 `metadata.9.json`
   - 将 `metadata.9.json.backup` 重命名为 `metadata.9.json`

## 故障排除

### 问题：程序无法启动

**解决方案：**
```bash
# 重新创建虚拟环境
cd ~/cyberpunk-save-editor
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 问题：找不到存档

**检查：**
1. 游戏是否已安装并运行过
2. 存档目录是否存在：
   ```bash
   ls -la ~/Library/Application\ Support/CD\ Projekt\ Red/Cyberpunk\ 2077/saves/
   ```

### 问题：保存失败

**可能原因：**
1. 游戏正在运行 → 关闭游戏
2. 没有写入权限 → 检查文件权限
3. 磁盘空间不足 → 清理磁盘空间

### 问题：修改后游戏崩溃

**解决方案：**
1. 恢复备份文件
2. 使用更保守的数值（不要全部改为最大值）
3. 逐步修改，每次只改一部分

## 高级用法

### 批量修改多个存档

可以编写脚本批量修改：

```python
from save_parser import SaveManager

manager = SaveManager()
saves = manager.scan_saves()

for save in saves:
    save.set_level(60)
    save.set_street_cred(50)
    save.save(backup=True)
    print(f"已修改: {save.get_value('name')}")
```

### 查看存档详细信息

```bash
python3 test.py
```

这会显示所有存档的完整信息。

## 技术细节

### 存档文件结构

每个存档是一个文件夹，包含：
- `metadata.9.json` - 元数据（本程序修改的文件）
- `sav.dat` - 二进制存档数据（暂不支持）
- `screenshot.png` - 存档截图

### 修改原理

程序只修改 `metadata.9.json` 文件，这是一个标准的JSON文件，包含：
- 角色等级和属性
- 技能等级
- 任务进度
- 游戏时间
- 其他元数据

不涉及游戏本体文件，完全安全。
