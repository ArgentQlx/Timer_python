from PyQt6.QtWidgets import (
    QWidget, QApplication, QVBoxLayout, QHBoxLayout,
    QGridLayout, QPushButton, QLabel, QDoubleSpinBox,
    QCheckBox, QSlider, QListWidget
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QIcon
from pygame import mixer
import sys
from data.config import *
from src.data_manager import DataManager
from src.help_windows import TimeAddWindow, ThemesWindow

class Timer_window(QWidget):
    def __init__(self):
        super().__init__()
        self.add_window = 0
        self.setWindowTitle(TITLE)
        self.setWindowIcon(QIcon(ICON_PATH))
        self.timer = QTimer()
        self.timer_delay = 1000
        mixer.music.load(NORMAL_SOUND_PATH)
        self.timer.timeout.connect(self.update_timer)
        self.time_left = 0
        self.is_paused = False
        self.datamanager = DataManager()
        self.build_gui()
        self.init_events()
        self.recent_time_list.addItems(self.datamanager.get_last_time()[::-1])
        self.saved_time_list.addItems(self.datamanager.get_hand_time()[::-1])

    def build_gui(self):
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)
        self.setFixedSize(MAIN_WINDOW_WIDTH, MAIN_WINDOW_HEIGHT)

        options_layout = QVBoxLayout()
        self.sound_option = QCheckBox('Load sound mode')
        self.turbo_option = QCheckBox('Quick timer mode')
        self.volume_label = QLabel('Volume: 100%'); self.volume_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.volume_slider = QSlider(Qt.Orientation.Horizontal); self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(100)
        self.volume_slider.setTickInterval(5); self.volume_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        options_layout.addWidget(self.volume_label)
        options_layout.addWidget(self.volume_slider)
        options_layout.addWidget(self.sound_option)
        options_layout.addWidget(self.turbo_option)

        timer_layout = QGridLayout()
        self.hh = QLabel('00'); self.hh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.mm = QLabel('00'); self.mm.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ss = QLabel('00'); self.ss.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hh.setProperty('class', 'timerLabel')
        self.mm.setProperty('class', 'timerLabel')
        self.ss.setProperty('class', 'timerLabel')
        timer_layout.addWidget(self.hh, 0, 0)
        timer_layout.addWidget(self.mm, 0, 1)
        timer_layout.addWidget(self.ss, 0, 2)

        input_layout = QHBoxLayout()
        self.h_input = QDoubleSpinBox(); self.h_input.setRange(0, 60); self.h_input.setDecimals(0)
        self.m_input = QDoubleSpinBox(); self.m_input.setRange(0, 60); self.m_input.setDecimals(0)
        self.s_input = QDoubleSpinBox(); self.s_input.setRange(0, 60); self.s_input.setDecimals(0)
        self.h_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.m_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.s_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        input_layout.addWidget(self.h_input)
        input_layout.addWidget(self.m_input)
        input_layout.addWidget(self.s_input)

        control_layout = QVBoxLayout()
        self.start_btn = QPushButton('Start'); self.start_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.pause_btn = QPushButton('Pause'); self.pause_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.stop_btn = QPushButton('Stop'); self.stop_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.change_disable([self.pause_btn, self.stop_btn], True)
        control_layout.addWidget(self.start_btn)
        control_layout.addWidget(self.pause_btn)
        control_layout.addWidget(self.stop_btn)

        time_info_layout = QHBoxLayout()
        recent_time_list_layout = QVBoxLayout()
        recent_time_label = QLabel('Recently set time'); recent_time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.recent_time_list = QListWidget()
        self.recent_time_settings_btn = QPushButton('Clear'); self.recent_time_settings_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        recent_time_list_layout.addWidget(recent_time_label)
        recent_time_list_layout.addWidget(self.recent_time_list)
        recent_time_list_layout.addWidget(self.recent_time_settings_btn)

        saved_time_list_layout = QVBoxLayout()
        saved_time_label = QLabel('Your saved time'); saved_time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.saved_time_list = QListWidget()
        self.saved_time_settings_btn = QPushButton('Add'); self.saved_time_settings_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        saved_time_list_layout.addWidget(saved_time_label)
        saved_time_list_layout.addWidget(self.saved_time_list)
        saved_time_list_layout.addWidget(self.saved_time_settings_btn)
        time_info_layout.addLayout(recent_time_list_layout)
        time_info_layout.addLayout(saved_time_list_layout)

        self.themes_btn = QPushButton('Themes')
        self.themes_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        main_layout.addLayout(options_layout)
        main_layout.addLayout(input_layout)
        main_layout.addLayout(timer_layout)
        main_layout.addLayout(control_layout)
        main_layout.addLayout(time_info_layout)
        main_layout.addWidget(self.themes_btn)

    def init_events(self):
        self.volume_slider.valueChanged.connect(self.change_volume)

        self.sound_option.toggled.connect(self.change_sound)
        self.turbo_option.toggled.connect(self.change_turbo)

        self.h_input.textChanged.connect(self.check_input)
        self.m_input.textChanged.connect(self.check_input)
        self.s_input.textChanged.connect(self.check_input)

        self.start_btn.clicked.connect(self.start_timer)
        self.pause_btn.clicked.connect(self.pause_timer)
        self.stop_btn.clicked.connect(self.stop_timer)

        self.recent_time_list.activated.connect(self.set_chosen_time)
        self.saved_time_list.activated.connect(self.set_chosen_time)
        self.recent_time_settings_btn.clicked.connect(self.clear_recent_time_data)
        self.saved_time_settings_btn.clicked.connect(self.add_time)

        self.themes_btn.clicked.connect(self.open_theme_window)

    def change_volume(self):
        value = self.volume_slider.value()
        self.volume_label.setText(f'Volume: {value}%')
        mixer.music.set_volume(value / 100)

    def change_turbo(self):
        if self.turbo_option.isChecked(): self.timer_delay = 500
        else: self.timer_delay = 1000

    def change_sound(self):
        mixer.music.stop()
        if self.sound_option.isChecked(): mixer.music.load(NOISE_SOUND_PATH)
        else: mixer.music.load(NORMAL_SOUND_PATH)

    def check_input(self):
        if self.sender().value() == 60 and self.sender() != self.h_input:
            self.sender().setValue(0)
            if self.sender() == self.s_input:
                self.m_input.setValue(self.m_input.value() + 1)
            else: self.h_input.setValue(self.h_input.value() + 1)

    def start_timer(self):
        hours, minutes, seconds = self.get_time()
        if not hours and not minutes and not seconds: return
        self.time_left = hours * 3600 + minutes * 60 + seconds
        self.change_disable([self.h_input, self.m_input, self.s_input, self.start_btn, self.turbo_option, self.sound_option], True)
        self.change_disable([self.pause_btn, self.stop_btn], False)
        self.hh.setText(f'{hours:02d}')
        self.mm.setText(f'{minutes:02d}')
        self.ss.setText(f'{seconds:02d}')
        self.timer.start(self.timer_delay)
        self.update_recent_time_data(f'{hours:02d} : {minutes:02d} : {seconds:02d}')

    def update_timer(self):
        self.time_left -= 1
        if self.time_left == -1:
            self.timer.stop()
            self.change_disable([self.h_input, self.m_input, self.s_input], False)
            self.change_disable([self.pause_btn], True)
            mixer.music.play(0)
            return
        hours = self.time_left // 3600
        minutes = (self.time_left - hours * 3600) // 60
        seconds = self.time_left - (hours * 3600 + minutes * 60)
        self.hh.setText(f'{hours:02d}')
        self.mm.setText(f'{minutes:02d}')
        self.ss.setText(f'{seconds:02d}')

    def stop_timer(self):
        self.timer.stop()
        self.hh.setText('00')
        self.mm.setText('00')
        self.ss.setText('00')
        self.change_disable([self.h_input, self.m_input, self.s_input, self.start_btn, self.turbo_option, self.sound_option], False)
        self.change_disable([self.pause_btn, self.stop_btn], True)
        self.is_paused = False; self.pause_btn.setText('Pause')
        mixer.music.stop()

    def pause_timer(self):
        if self.is_paused:
            self.is_paused = False
            self.pause_btn.setText('Pause')
            self.timer.start(self.timer_delay)
            return
        self.is_paused = True
        self.pause_btn.setText('Continue')
        self.timer.stop()

    def get_time(self):
        return (int(self.h_input.value()), int(self.m_input.value()), int(self.s_input.value()))
    
    def change_disable(self, arr, flag):
        for i in arr: i.setDisabled(flag)

    # WORK WITH TIME DATA
    def update_recent_time_data(self, new_val: str):
        temp_list = self.datamanager.get_last_time()
        temp_list.append(new_val)
        self.recent_time_list.clear()
        self.recent_time_list.addItems(temp_list[::-1])
        self.datamanager.save_last_time(temp_list)

    def clear_recent_time_data(self):
        self.recent_time_list.clear()
        self.datamanager.save_last_time([])

    def update_hand_time_data(self, new_val: str):
        self.show()
        if not new_val: return
        temp_list = self.datamanager.get_hand_time()
        temp_list.append(new_val)
        self.saved_time_list.clear()
        self.saved_time_list.addItems(temp_list[::-1])
        self.datamanager.save_hand_time(temp_list)

    def set_chosen_time(self):
        text = self.sender().currentItem().text()
        hh, mm, ss = text.replace(' ', '').split(':')
        self.h_input.setValue(int(hh))
        self.m_input.setValue(int(mm))
        self.s_input.setValue(int(ss))

    def add_time(self):
        self.add_window = TimeAddWindow()
        self.hide()
        self.add_window.signal.connect(self.update_hand_time_data)
        
    # CUSTOMIZATION
    def open_theme_window(self):
        self.themes_window = ThemesWindow()
        self.hide()
        self.themes_window.signal.connect(self.change_theme)
    
    def change_theme(self, theme: str):
        self.show()
        global app
        with open(COMMON_STYLE_PATH + f'\\{theme}.css', 'r', encoding='utf-8') as file:
            app.setStyleSheet(file.read())
        with open('data\\theme.txt', 'w', encoding='utf-8') as file:
            file.write(theme)

if __name__ == '__main__':
    mixer.init()
    app = QApplication(sys.argv)
    # with open(MAIN_STYLE_PATH, 'r', encoding='utf-8') as file:
    #     app.setStyleSheet(file.read())
    window = Timer_window()
    window.show()
    with open('data\\theme.txt', 'r', encoding='utf-8') as file:
        theme = file.readline()
    window.change_theme(theme)
    sys.exit(app.exec())
