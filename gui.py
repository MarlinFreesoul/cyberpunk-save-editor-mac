"""
Cyberpunk 2077 存档编辑器 GUI
"""
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QListWidget, QGroupBox, QSpinBox,
    QDoubleSpinBox, QMessageBox, QTabWidget, QScrollArea, QGridLayout,
    QComboBox, QLineEdit, QTextEdit, QCheckBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from save_parser import SaveManager, SaveFile


class SaveEditorWindow(QMainWindow):
    """存档编辑器主窗口"""

    def __init__(self):
        super().__init__()
        self.save_manager = SaveManager()
        self.current_save: SaveFile = None
        self.init_ui()
        self.load_saves()

    def init_ui(self):
        """初始化UI"""
        self.setWindowTitle("Cyberpunk 2077 存档编辑器 - Mac版")
        self.setGeometry(100, 100, 1200, 800)

        # 主布局
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)

        # 左侧：存档列表
        left_panel = self.create_save_list_panel()
        main_layout.addWidget(left_panel, 1)

        # 右侧：编辑面板
        right_panel = self.create_edit_panel()
        main_layout.addWidget(right_panel, 3)

    def create_save_list_panel(self) -> QWidget:
        """创建存档列表面板"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # 标题
        title = QLabel("存档列表")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        # 刷新按钮
        refresh_btn = QPushButton("🔄 刷新存档")
        refresh_btn.clicked.connect(self.load_saves)
        layout.addWidget(refresh_btn)

        # 存档列表
        self.save_list = QListWidget()
        self.save_list.itemClicked.connect(self.on_save_selected)
        layout.addWidget(self.save_list)

        return panel

    def create_edit_panel(self) -> QWidget:
        """创建编辑面板"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # 存档信息
        self.info_label = QLabel("请选择一个存档")
        self.info_label.setStyleSheet("font-size: 14px; padding: 10px; background-color: #f0f0f0;")
        layout.addWidget(self.info_label)

        # 标签页
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # 基础属性标签页
        self.basic_tab = self.create_basic_tab()
        self.tabs.addTab(self.basic_tab, "基础属性")

        # 技能标签页
        self.skills_tab = self.create_skills_tab()
        self.tabs.addTab(self.skills_tab, "技能等级")

        # 高级设置标签页
        self.advanced_tab = self.create_advanced_tab()
        self.tabs.addTab(self.advanced_tab, "高级设置")

        # Facts编辑器标签页
        self.facts_tab = self.create_facts_tab()
        self.tabs.addTab(self.facts_tab, "Facts编辑")

        # 按钮区域
        button_layout = QHBoxLayout()

        self.save_btn = QPushButton("💾 保存修改")
        self.save_btn.clicked.connect(self.save_changes)
        self.save_btn.setEnabled(False)
        self.save_btn.setStyleSheet("font-size: 14px; padding: 10px; background-color: #4CAF50; color: white;")
        button_layout.addWidget(self.save_btn)

        self.backup_btn = QPushButton("📦 创建备份")
        self.backup_btn.clicked.connect(self.create_backup)
        self.backup_btn.setEnabled(False)
        button_layout.addWidget(self.backup_btn)

        layout.addLayout(button_layout)

        return panel

    def create_basic_tab(self) -> QWidget:
        """创建基础属性标签页"""
        tab = QWidget()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(tab)

        layout = QGridLayout(tab)
        row = 0

        # 等级
        layout.addWidget(QLabel("等级:"), row, 0)
        self.level_spin = QSpinBox()
        self.level_spin.setRange(1, 60)
        self.level_spin.setValue(1)
        layout.addWidget(self.level_spin, row, 1)
        row += 1

        # 街头声望
        layout.addWidget(QLabel("街头声望:"), row, 0)
        self.street_cred_spin = QSpinBox()
        self.street_cred_spin.setRange(1, 50)
        self.street_cred_spin.setValue(1)
        layout.addWidget(self.street_cred_spin, row, 1)
        row += 1

        # 属性
        layout.addWidget(QLabel("--- 属性点 ---"), row, 0, 1, 2)
        row += 1

        self.attr_spins = {}
        attributes = [
            ('strength', '力量'),
            ('intelligence', '智力'),
            ('reflexes', '反应'),
            ('technicalAbility', '技术'),
            ('cool', '镇定')
        ]

        for attr_key, attr_name in attributes:
            layout.addWidget(QLabel(f"{attr_name}:"), row, 0)
            spin = QSpinBox()
            spin.setRange(3, 20)
            spin.setValue(3)
            self.attr_spins[attr_key] = spin
            layout.addWidget(spin, row, 1)
            row += 1

        layout.setRowStretch(row, 1)

        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.addWidget(scroll)
        return container

    def create_skills_tab(self) -> QWidget:
        """创建技能标签页"""
        tab = QWidget()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(tab)

        layout = QGridLayout(tab)
        row = 0

        self.skill_spins = {}
        skills = [
            ('gunslinger', '手枪'),
            ('assault', '突击'),
            ('demolition', '爆破'),
            ('athletics', '运动'),
            ('brawling', '格斗'),
            ('coldBlood', '冷血'),
            ('stealth', '潜行'),
            ('engineering', '工程'),
            ('crafting', '制作'),
            ('hacking', '黑客'),
            ('combatHacking', '战斗黑客')
        ]

        for skill_key, skill_name in skills:
            layout.addWidget(QLabel(f"{skill_name}:"), row, 0)
            spin = QSpinBox()
            spin.setRange(0, 20)
            spin.setValue(0)
            self.skill_spins[skill_key] = spin
            layout.addWidget(spin, row, 1)
            row += 1

        layout.setRowStretch(row, 1)

        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.addWidget(scroll)
        return container

    def load_saves(self):
        """加载存档列表"""
        self.save_list.clear()
        saves = self.save_manager.scan_saves()

        if not saves:
            self.save_list.addItem("未找到存档文件")
            return

        for save in saves:
            info = save.get_info()
            item_text = f"{info['name']} - Lv.{int(info['level'])} - {info['timestamp']}"
            self.save_list.addItem(item_text)

    def on_save_selected(self, item):
        """选择存档时的处理"""
        index = self.save_list.row(item)
        if index < 0 or index >= len(self.save_manager.saves):
            return

        self.current_save = self.save_manager.saves[index]
        self.load_save_data()
        self.save_btn.setEnabled(True)
        self.backup_btn.setEnabled(True)

    def load_save_data(self):
        """加载存档数据到UI"""
        if not self.current_save:
            return

        info = self.current_save.get_info()

        # 更新信息标签
        info_text = f"""
        <b>存档名称:</b> {info['name']}<br>
        <b>等级:</b> {int(info['level'])}<br>
        <b>街头声望:</b> {int(info['streetCred'])}<br>
        <b>生命路径:</b> {info['lifePath']}<br>
        <b>性别:</b> {info['bodyGender']}<br>
        <b>难度:</b> {info['difficulty']}<br>
        <b>游戏时间:</b> {int(info['playTime'] / 3600)} 小时<br>
        <b>保存时间:</b> {info['timestamp']}
        """
        self.info_label.setText(info_text)

        # 加载基础属性
        self.level_spin.setValue(int(self.current_save.get_level()))
        self.street_cred_spin.setValue(int(self.current_save.get_street_cred()))

        # 加载属性点
        attributes = self.current_save.get_attributes()
        for attr_key, value in attributes.items():
            if attr_key in self.attr_spins:
                self.attr_spins[attr_key].setValue(int(value))

        # 加载技能
        skills = self.current_save.get_skills()
        for skill_key, value in skills.items():
            if skill_key in self.skill_spins:
                self.skill_spins[skill_key].setValue(int(value))

        # 加载高级设置
        self.load_advanced_data()

        # 加载Facts
        self.load_facts()

    def save_changes(self):
        """保存修改"""
        if not self.current_save:
            return

        try:
            # 保存基础属性
            self.current_save.set_level(self.level_spin.value())
            self.current_save.set_street_cred(self.street_cred_spin.value())

            # 保存属性点
            for attr_key, spin in self.attr_spins.items():
                self.current_save.set_attribute(attr_key, spin.value())

            # 保存技能
            for skill_key, spin in self.skill_spins.items():
                self.current_save.set_skill(skill_key, spin.value())

            # 保存高级设置
            self.current_save.set_play_time(self.play_time_spin.value() * 3600)
            self.current_save.set_playthrough_time(self.playthrough_time_spin.value() * 3600)
            self.current_save.set_difficulty(self.difficulty_combo.currentText())
            self.current_save.set_body_gender(self.body_gender_combo.currentText())
            self.current_save.set_brain_gender(self.brain_gender_combo.currentText())
            self.current_save.set_life_path(self.life_path_combo.currentText())
            self.current_save.set_player_position(
                self.pos_x_spin.value(),
                self.pos_y_spin.value(),
                self.pos_z_spin.value()
            )

            # 写入文件
            if self.current_save.save(backup=True):
                QMessageBox.information(self, "成功", "存档已保存！\n原文件已备份为 .backup")
            else:
                QMessageBox.critical(self, "错误", "保存失败！")

        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存时出错: {str(e)}")

    def create_backup(self):
        """创建备份"""
        if not self.current_save:
            return

        try:
            import shutil
            from datetime import datetime

            backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            backup_path = self.current_save.save_path.parent / backup_name

            shutil.copytree(self.current_save.save_path, backup_path)
            QMessageBox.information(self, "成功", f"备份已创建: {backup_name}")

        except Exception as e:
            QMessageBox.critical(self, "错误", f"备份失败: {str(e)}")

    def create_advanced_tab(self) -> QWidget:
        """创建高级设置标签页"""
        tab = QWidget()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(tab)

        layout = QGridLayout(tab)
        row = 0

        # 游戏时间
        layout.addWidget(QLabel("--- 游戏时间 ---"), row, 0, 1, 2)
        row += 1

        layout.addWidget(QLabel("总游戏时间（小时）:"), row, 0)
        self.play_time_spin = QDoubleSpinBox()
        self.play_time_spin.setRange(0, 10000)
        self.play_time_spin.setDecimals(1)
        self.play_time_spin.setValue(0)
        layout.addWidget(self.play_time_spin, row, 1)
        row += 1

        layout.addWidget(QLabel("当前存档时间（小时）:"), row, 0)
        self.playthrough_time_spin = QDoubleSpinBox()
        self.playthrough_time_spin.setRange(0, 10000)
        self.playthrough_time_spin.setDecimals(1)
        self.playthrough_time_spin.setValue(0)
        layout.addWidget(self.playthrough_time_spin, row, 1)
        row += 1

        # 难度
        layout.addWidget(QLabel("--- 游戏难度 ---"), row, 0, 1, 2)
        row += 1

        layout.addWidget(QLabel("难度:"), row, 0)
        self.difficulty_combo = QComboBox()
        self.difficulty_combo.addItems(['Story', 'Easy', 'Normal', 'Hard', 'VeryHard'])
        layout.addWidget(self.difficulty_combo, row, 1)
        row += 1

        # 性别
        layout.addWidget(QLabel("--- 角色性别 ---"), row, 0, 1, 2)
        row += 1

        layout.addWidget(QLabel("身体性别:"), row, 0)
        self.body_gender_combo = QComboBox()
        self.body_gender_combo.addItems(['Male', 'Female'])
        layout.addWidget(self.body_gender_combo, row, 1)
        row += 1

        layout.addWidget(QLabel("大脑性别:"), row, 0)
        self.brain_gender_combo = QComboBox()
        self.brain_gender_combo.addItems(['Male', 'Female'])
        layout.addWidget(self.brain_gender_combo, row, 1)
        row += 1

        # 生命路径
        layout.addWidget(QLabel("--- 生命路径 ---"), row, 0, 1, 2)
        row += 1

        layout.addWidget(QLabel("生命路径:"), row, 0)
        self.life_path_combo = QComboBox()
        self.life_path_combo.addItems(['Corporate', 'Nomad', 'StreetKid'])
        layout.addWidget(self.life_path_combo, row, 1)
        row += 1

        warning = QLabel("⚠️ 警告：修改生命路径可能导致剧情不一致")
        warning.setStyleSheet("color: red;")
        layout.addWidget(warning, row, 0, 1, 2)
        row += 1

        # 玩家位置
        layout.addWidget(QLabel("--- 玩家位置（传送）---"), row, 0, 1, 2)
        row += 1

        layout.addWidget(QLabel("X坐标:"), row, 0)
        self.pos_x_spin = QDoubleSpinBox()
        self.pos_x_spin.setRange(-10000, 10000)
        self.pos_x_spin.setDecimals(2)
        layout.addWidget(self.pos_x_spin, row, 1)
        row += 1

        layout.addWidget(QLabel("Y坐标:"), row, 0)
        self.pos_y_spin = QDoubleSpinBox()
        self.pos_y_spin.setRange(-10000, 10000)
        self.pos_y_spin.setDecimals(2)
        layout.addWidget(self.pos_y_spin, row, 1)
        row += 1

        layout.addWidget(QLabel("Z坐标:"), row, 0)
        self.pos_z_spin = QDoubleSpinBox()
        self.pos_z_spin.setRange(-10000, 10000)
        self.pos_z_spin.setDecimals(2)
        layout.addWidget(self.pos_z_spin, row, 1)
        row += 1

        warning2 = QLabel("⚠️ 警告：随意修改坐标可能卡在墙里")
        warning2.setStyleSheet("color: red;")
        layout.addWidget(warning2, row, 0, 1, 2)
        row += 1

        layout.setRowStretch(row, 1)

        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.addWidget(scroll)
        return container

    def create_facts_tab(self) -> QWidget:
        """创建Facts编辑标签页"""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # 说明
        info_label = QLabel(
            "Facts控制游戏剧情、角色关系和任务状态。\n"
            "修改Facts可能导致剧情不一致，请谨慎操作！"
        )
        info_label.setStyleSheet("background-color: #fff3cd; padding: 10px; border-radius: 5px;")
        layout.addWidget(info_label)

        # 搜索框
        search_layout = QHBoxLayout()
        search_layout.addWidget(QLabel("搜索:"))
        self.facts_search = QLineEdit()
        self.facts_search.setPlaceholderText("输入关键词搜索Facts...")
        self.facts_search.textChanged.connect(self.filter_facts)
        search_layout.addWidget(self.facts_search)
        layout.addLayout(search_layout)

        # Facts列表
        self.facts_list = QListWidget()
        self.facts_list.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        layout.addWidget(self.facts_list)

        # 快捷操作
        quick_group = QGroupBox("快捷操作")
        quick_layout = QVBoxLayout(quick_group)

        # 角色关系
        rel_layout = QHBoxLayout()
        rel_layout.addWidget(QLabel("角色关系:"))

        self.panam_lover_check = QCheckBox("Panam恋人")
        rel_layout.addWidget(self.panam_lover_check)

        self.rogue_lover_check = QCheckBox("Rogue恋人")
        rel_layout.addWidget(self.rogue_lover_check)

        self.kerry_check = QCheckBox("Kerry关系")
        rel_layout.addWidget(self.kerry_check)

        quick_layout.addLayout(rel_layout)

        # 角色生死
        life_layout = QHBoxLayout()
        life_layout.addWidget(QLabel("角色生死:"))

        self.takemura_alive_check = QCheckBox("Takemura存活")
        life_layout.addWidget(self.takemura_alive_check)

        quick_layout.addLayout(life_layout)

        # 应用按钮
        apply_quick_btn = QPushButton("应用快捷设置")
        apply_quick_btn.clicked.connect(self.apply_quick_facts)
        quick_layout.addWidget(apply_quick_btn)

        layout.addWidget(quick_group)

        # 刷新按钮
        refresh_btn = QPushButton("🔄 刷新Facts列表")
        refresh_btn.clicked.connect(self.load_facts)
        layout.addWidget(refresh_btn)

        return tab

    def load_advanced_data(self):
        """加载高级设置数据"""
        if not self.current_save:
            return

        # 游戏时间
        self.play_time_spin.setValue(self.current_save.get_play_time() / 3600)
        self.playthrough_time_spin.setValue(self.current_save.get_playthrough_time() / 3600)

        # 难度
        difficulty = self.current_save.get_difficulty()
        index = self.difficulty_combo.findText(difficulty)
        if index >= 0:
            self.difficulty_combo.setCurrentIndex(index)

        # 性别
        body_gender = self.current_save.get_body_gender()
        index = self.body_gender_combo.findText(body_gender)
        if index >= 0:
            self.body_gender_combo.setCurrentIndex(index)

        brain_gender = self.current_save.get_brain_gender()
        index = self.brain_gender_combo.findText(brain_gender)
        if index >= 0:
            self.brain_gender_combo.setCurrentIndex(index)

        # 生命路径
        life_path = self.current_save.get_life_path()
        index = self.life_path_combo.findText(life_path)
        if index >= 0:
            self.life_path_combo.setCurrentIndex(index)

        # 玩家位置
        pos = self.current_save.get_player_position()
        self.pos_x_spin.setValue(pos['X'])
        self.pos_y_spin.setValue(pos['Y'])
        self.pos_z_spin.setValue(pos['Z'])

    def load_facts(self):
        """加载Facts列表"""
        if not self.current_save:
            return

        self.facts_list.clear()
        facts = self.current_save.get_facts()

        for fact in facts:
            self.facts_list.addItem(fact)

        # 更新快捷选项
        self.panam_lover_check.setChecked(self.current_save.get_fact_value('sq027_panam_lover') == 1)
        self.rogue_lover_check.setChecked(self.current_save.get_fact_value('sq031_rogue_lover') == 1)
        self.kerry_check.setChecked(self.current_save.get_fact_value('sq028_kerry_relationship') == 1)
        self.takemura_alive_check.setChecked(self.current_save.get_fact_value('q112_takemura_dead') == 0)

    def filter_facts(self):
        """过滤Facts列表"""
        if not self.current_save:
            return

        keyword = self.facts_search.text()
        self.facts_list.clear()

        if keyword:
            facts = self.current_save.search_facts(keyword)
        else:
            facts = self.current_save.get_facts()

        for fact in facts:
            self.facts_list.addItem(fact)

    def apply_quick_facts(self):
        """应用快捷Facts设置"""
        if not self.current_save:
            return

        try:
            # 角色关系
            if self.panam_lover_check.isChecked():
                self.current_save.update_fact('sq027_panam_lover', 1)
            else:
                self.current_save.update_fact('sq027_panam_lover', 0)

            if self.rogue_lover_check.isChecked():
                self.current_save.update_fact('sq031_rogue_lover', 1)
            else:
                self.current_save.update_fact('sq031_rogue_lover', 0)

            if self.kerry_check.isChecked():
                self.current_save.update_fact('sq028_kerry_relationship', 1)
            else:
                self.current_save.update_fact('sq028_kerry_relationship', 0)

            # 角色生死
            if self.takemura_alive_check.isChecked():
                self.current_save.update_fact('q112_takemura_dead', 0)
            else:
                self.current_save.update_fact('q112_takemura_dead', 1)

            self.load_facts()
            QMessageBox.information(self, "成功", "快捷设置已应用！\n记得点击保存按钮保存修改。")

        except Exception as e:
            QMessageBox.critical(self, "错误", f"应用设置失败: {str(e)}")


def main():
    app = QApplication(sys.argv)
    window = SaveEditorWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
