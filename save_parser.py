"""
Cyberpunk 2077 存档解析器
解析和修改存档的metadata.json文件
"""
import json
import os
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime


class SaveFile:
    """存档文件类"""

    def __init__(self, save_path: str):
        self.save_path = Path(save_path)
        self.metadata_path = self.save_path / "metadata.9.json"
        self.sav_dat_path = self.save_path / "sav.dat"
        self.screenshot_path = self.save_path / "screenshot.png"
        self.metadata = None
        self.modified = False

    def load(self) -> bool:
        """加载存档元数据"""
        try:
            if not self.metadata_path.exists():
                return False

            with open(self.metadata_path, 'r', encoding='utf-8') as f:
                self.metadata = json.load(f)
            return True
        except Exception as e:
            print(f"加载存档失败: {e}")
            return False

    def save(self, backup: bool = True) -> bool:
        """保存存档元数据"""
        try:
            if backup:
                backup_path = self.metadata_path.with_suffix('.json.backup')
                if self.metadata_path.exists():
                    import shutil
                    shutil.copy2(self.metadata_path, backup_path)

            with open(self.metadata_path, 'w', encoding='utf-8') as f:
                json.dump(self.metadata, f, indent=4, ensure_ascii=False)

            self.modified = False
            return True
        except Exception as e:
            print(f"保存存档失败: {e}")
            return False

    def get_data(self) -> Optional[Dict]:
        """获取存档数据"""
        if self.metadata:
            return self.metadata.get('Data', {}).get('metadata', {})
        return None

    def set_value(self, key: str, value):
        """设置存档数据值"""
        data = self.get_data()
        if data is not None:
            data[key] = value
            self.modified = True

    def get_value(self, key: str, default=None):
        """获取存档数据值"""
        data = self.get_data()
        if data:
            return data.get(key, default)
        return default

    # 便捷方法
    def get_level(self) -> float:
        return self.get_value('level', 0.0)

    def set_level(self, level: float):
        self.set_value('level', float(level))

    def get_street_cred(self) -> float:
        return self.get_value('streetCred', 0.0)

    def set_street_cred(self, cred: float):
        self.set_value('streetCred', float(cred))

    def get_attributes(self) -> Dict[str, float]:
        """获取所有属性"""
        return {
            'strength': self.get_value('strength', 0.0),
            'intelligence': self.get_value('intelligence', 0.0),
            'reflexes': self.get_value('reflexes', 0.0),
            'technicalAbility': self.get_value('technicalAbility', 0.0),
            'cool': self.get_value('cool', 0.0)
        }

    def set_attribute(self, attr: str, value: float):
        """设置属性值"""
        self.set_value(attr, float(value))

    def get_skills(self) -> Dict[str, float]:
        """获取所有技能"""
        return {
            'gunslinger': self.get_value('gunslinger', 0.0),
            'assault': self.get_value('assault', 0.0),
            'demolition': self.get_value('demolition', 0.0),
            'athletics': self.get_value('athletics', 0.0),
            'brawling': self.get_value('brawling', 0.0),
            'coldBlood': self.get_value('coldBlood', 0.0),
            'stealth': self.get_value('stealth', 0.0),
            'engineering': self.get_value('engineering', 0.0),
            'crafting': self.get_value('crafting', 0.0),
            'hacking': self.get_value('hacking', 0.0),
            'combatHacking': self.get_value('combatHacking', 0.0)
        }

    def set_skill(self, skill: str, value: float):
        """设置技能值"""
        self.set_value(skill, float(value))

    def get_info(self) -> Dict:
        """获取存档基本信息"""
        return {
            'name': self.get_value('name', '未知'),
            'level': self.get_level(),
            'streetCred': self.get_street_cred(),
            'lifePath': self.get_value('lifePath', '未知'),
            'bodyGender': self.get_value('bodyGender', '未知'),
            'brainGender': self.get_value('brainGender', '未知'),
            'playTime': self.get_value('playTime', 0.0),
            'playthroughTime': self.get_value('playthroughTime', 0.0),
            'difficulty': self.get_value('difficulty', '未知'),
            'timestamp': self.get_value('timestampString', '未知')
        }

    # 新增功能方法
    def get_play_time(self) -> float:
        """获取游戏时间（秒）"""
        return self.get_value('playTime', 0.0)

    def set_play_time(self, seconds: float):
        """设置游戏时间（秒）"""
        self.set_value('playTime', float(seconds))

    def get_playthrough_time(self) -> float:
        """获取当前存档游戏时间（秒）"""
        return self.get_value('playthroughTime', 0.0)

    def set_playthrough_time(self, seconds: float):
        """设置当前存档游戏时间（秒）"""
        self.set_value('playthroughTime', float(seconds))

    def get_difficulty(self) -> str:
        """获取难度"""
        return self.get_value('difficulty', 'Normal')

    def set_difficulty(self, difficulty: str):
        """设置难度：Easy, Normal, Hard, VeryHard"""
        valid_difficulties = ['Easy', 'Normal', 'Hard', 'VeryHard', 'Story']
        if difficulty in valid_difficulties:
            self.set_value('difficulty', difficulty)
        else:
            raise ValueError(f"无效的难度值。有效值：{valid_difficulties}")

    def get_body_gender(self) -> str:
        """获取身体性别"""
        return self.get_value('bodyGender', 'Male')

    def set_body_gender(self, gender: str):
        """设置身体性别：Male, Female"""
        if gender in ['Male', 'Female']:
            self.set_value('bodyGender', gender)
        else:
            raise ValueError("性别必须是 'Male' 或 'Female'")

    def get_brain_gender(self) -> str:
        """获取大脑性别"""
        return self.get_value('brainGender', 'Male')

    def set_brain_gender(self, gender: str):
        """设置大脑性别：Male, Female"""
        if gender in ['Male', 'Female']:
            self.set_value('brainGender', gender)
        else:
            raise ValueError("性别必须是 'Male' 或 'Female'")

    def get_life_path(self) -> str:
        """获取生命路径"""
        return self.get_value('lifePath', 'Nomad')

    def set_life_path(self, path: str):
        """设置生命路径：Corporate, Nomad, StreetKid"""
        valid_paths = ['Corporate', 'Nomad', 'StreetKid']
        if path in valid_paths:
            self.set_value('lifePath', path)
        else:
            raise ValueError(f"无效的生命路径。有效值：{valid_paths}")

    def get_player_position(self) -> Dict[str, float]:
        """获取玩家位置"""
        pos = self.get_value('playerPosition', {})
        return {
            'X': pos.get('X', 0.0),
            'Y': pos.get('Y', 0.0),
            'Z': pos.get('Z', 0.0)
        }

    def set_player_position(self, x: float, y: float, z: float):
        """设置玩家位置"""
        self.set_value('playerPosition', {
            'X': float(x),
            'Y': float(y),
            'Z': float(z)
        })

    def get_facts(self) -> List[str]:
        """获取所有Facts"""
        return self.get_value('facts', [])

    def set_facts(self, facts: List[str]):
        """设置Facts列表"""
        self.set_value('facts', facts)

    def add_fact(self, fact: str):
        """添加一个Fact"""
        facts = self.get_facts()
        if fact not in facts:
            facts.append(fact)
            self.set_facts(facts)

    def remove_fact(self, fact: str):
        """移除一个Fact"""
        facts = self.get_facts()
        if fact in facts:
            facts.remove(fact)
            self.set_facts(facts)

    def update_fact(self, fact_name: str, value: int):
        """更新或添加一个Fact的值"""
        facts = self.get_facts()
        fact_str = f"{fact_name}={value}"

        # 移除旧的fact
        facts = [f for f in facts if not f.startswith(f"{fact_name}=")]

        # 添加新的fact
        facts.append(fact_str)
        self.set_facts(facts)

    def get_fact_value(self, fact_name: str) -> Optional[int]:
        """获取特定Fact的值"""
        facts = self.get_facts()
        for fact in facts:
            if fact.startswith(f"{fact_name}="):
                try:
                    return int(fact.split('=')[1])
                except (IndexError, ValueError):
                    return None
        return None

    def search_facts(self, keyword: str) -> List[str]:
        """搜索包含关键词的Facts"""
        facts = self.get_facts()
        return [f for f in facts if keyword.lower() in f.lower()]


class SaveManager:
    """存档管理器"""

    def __init__(self):
        self.saves_dir = Path.home() / "Library/Application Support/CD Projekt Red/Cyberpunk 2077/saves"
        self.saves: List[SaveFile] = []

    def scan_saves(self) -> List[SaveFile]:
        """扫描所有存档"""
        self.saves = []

        if not self.saves_dir.exists():
            return self.saves

        for save_dir in sorted(self.saves_dir.iterdir()):
            if save_dir.is_dir():
                save_file = SaveFile(str(save_dir))
                if save_file.load():
                    self.saves.append(save_file)

        return self.saves

    def get_save_by_name(self, name: str) -> Optional[SaveFile]:
        """根据名称获取存档"""
        for save in self.saves:
            if save.get_value('name') == name:
                return save
        return None
