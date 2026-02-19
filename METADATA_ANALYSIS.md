# metadata.json 完整字段分析

## 📊 可编辑字段分类

### ✅ 已实现（v1.0）
- `level` - 角色等级
- `streetCred` - 街头声望
- `strength`, `intelligence`, `reflexes`, `technicalAbility`, `cool` - 属性点
- `gunslinger`, `assault`, `demolition`, `athletics`, `brawling`, `coldBlood`, `stealth`, `engineering`, `crafting`, `hacking`, `combatHacking` - 技能

### 🆕 可以新增的功能

#### 1. 游戏时间修改
```json
"playTime": 422650.542924396,           // 总游戏时间（秒）
"playthroughTime": 441824.109967296     // 当前存档游戏时间（秒）
```
**用途**：
- 减少游戏时间（看起来像新手）
- 增加游戏时间（看起来像老玩家）
- 调整成就统计

#### 2. 难度修改
```json
"difficulty": "Easy"  // Easy, Normal, Hard, VeryHard
```
**用途**：
- 随时切换游戏难度
- 不需要重新开始游戏

#### 3. 性别修改
```json
"bodyGender": "Male",   // Male, Female
"brainGender": "Male"   // Male, Female
```
**用途**：
- 改变角色性别
- 可能影响某些对话和剧情

#### 4. 生命路径
```json
"lifePath": "Corporate"  // Corporate, Nomad, StreetKid
```
**注意**：改变可能导致剧情不一致

#### 5. 玩家位置（传送）⚠️
```json
"playerPosition": {
    "X": -1692.2939453125,
    "Y": -2210.521240234375,
    "Z": 54.393341064453128
}
```
**用途**：
- 传送到不同位置
- 跳过某些区域
**风险**：可能卡在墙里或掉出地图

#### 6. 任务Facts（高级）
```json
"facts": [
    "player_drunk=0",
    "sq027_panam_lover=1",
    "sq031_rogue_lover=1",
    "sq017_kerry_kiss=1",
    "q112_takemura_dead=0",
    ...
]
```
**用途**：
- 修改角色关系（恋人、朋友）
- 改变剧情选择结果
- 复活已死角色
- 解锁特定结局

#### 7. 已完成任务
```json
"finishedQuests": "q004 q005 q000 ..."
```
**用途**：
- 标记任务为完成
- 跳过某些任务

#### 8. 活跃任务
```json
"activeQuests": "6B577A51814903CA;E5B7576313A99B86;..."
```
**用途**：
- 修改当前追踪的任务

## 🎯 推荐实现优先级

### 高优先级（安全且有用）
1. ✅ 游戏时间修改
2. ✅ 难度修改
3. ✅ 性别修改

### 中优先级（有用但需谨慎）
4. ⚠️ 任务Facts编辑器（需要UI设计）
5. ⚠️ 位置传送（需要坐标数据库）

### 低优先级（风险较高）
6. ⚠️ 生命路径修改（可能破坏剧情）
7. ⚠️ 任务列表修改（复杂）

## 💡 实现建议

### v1.1 - 基础扩展
- 游戏时间编辑
- 难度切换
- 性别修改

### v1.2 - 高级功能
- Facts搜索和编辑
- 常用Facts快捷修改（恋人关系等）

### v2.0 - 二进制解析
- 金钱编辑
- 物品编辑
- 角色外观

## 🔍 Facts 重要示例

### 角色关系
```
sq027_panam_lover=1        # Panam恋人
sq031_rogue_lover=1        # Rogue恋人
sq017_kerry_kiss=1         # Kerry亲吻
sq028_kerry_relationship=1 # Kerry关系
sq030_friendship=1         # 友谊
```

### 角色生死
```
q112_takemura_dead=0       # Takemura存活
q110_voodoo_queen_dead=1   # 巫毒女王死亡
q003_royce_dead=1          # Royce死亡
q304_kurt_dead=1           # Kurt死亡
```

### 剧情选择
```
q000_corpo_background=1    # 公司背景
q003_meredith_won=1        # Meredith获胜
q103_helped_panam=1        # 帮助Panam
q110_08a_netwatch_deal=2   # NetWatch交易
```

## 📝 注意事项

1. **Facts修改风险**
   - 可能导致剧情不一致
   - 某些Facts相互依赖
   - 建议备份后测试

2. **位置传送风险**
   - 可能卡在墙里
   - 可能触发未完成的任务
   - 需要有效的坐标

3. **性别修改**
   - 只改变元数据
   - 不改变角色外观
   - 可能影响对话

## 🚀 下一步行动

立即实现v1.1功能：
1. 添加游戏时间编辑
2. 添加难度切换
3. 添加性别修改
4. 创建Facts查看器（只读）
5. 添加常用Facts快捷修改
