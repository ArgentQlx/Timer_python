from PyQt6.QtWidgets import (
    QWidget, QPushButton, QLabel, QHBoxLayout, QVBoxLayout, QLineEdit, QListWidget
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QIcon
from data.config import *
from src.data_manager import DataManager

class TimeAddWindow(QWidget):
    signal = pyqtSignal(str)
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Add time')
        self.setWindowIcon(QIcon(ICON_PATH))
        self.setFixedSize(250, 150)

        main_layout = QVBoxLayout()
        time_input_layout = QHBoxLayout()
        self.hh = QLineEdit(); self.hh.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.mm = QLineEdit(); self.mm.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ss = QLineEdit(); self.ss.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hh.textChanged.connect(self.validate_input)
        self.mm.textChanged.connect(self.validate_input)
        self.ss.textChanged.connect(self.validate_input)
        time_input_layout.addWidget(self.hh)
        time_input_layout.addWidget(QLabel(':'))
        time_input_layout.addWidget(self.mm)
        time_input_layout.addWidget(QLabel(':'))
        time_input_layout.addWidget(self.ss)
        self.add_btn = QPushButton('Confirm')
        self.add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_btn.clicked.connect(self.add_time)
        self.cancel_btn = QPushButton('Cancel')
        self.cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.cancel_btn.clicked.connect(self.cancel_add)

        add_time_label = QLabel('Add time')
        add_time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(add_time_label)
        main_layout.addLayout(time_input_layout)
        main_layout.addWidget(self.add_btn)
        main_layout.addWidget(self.cancel_btn)

        self.setLayout(main_layout)
        self.show()

    def validate_input(self):
        text = self.sender().text()
        try:
            if text[-1] not in '0123456789' or len(text) > 2: self.sender().setText(text[:-1])
            elif any(not i.isdigit() for i in text): self.sender().setText('')
        except: return

    def add_time(self):
        try:
            hh, mm, ss = int(self.hh.text()), int(self.mm.text()), int(self.ss.text())
            self.signal.emit(f'{hh:02d} : {mm:02d} : {ss:02d}')
            self.close()
        except: pass
        
    def cancel_add(self):
        self.signal.emit('')
        self.close()

class ThemesWindow(QWidget):
    signal = pyqtSignal(str)
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Themes')
        self.setWindowIcon(QIcon(ICON_PATH))

        self.manager = DataManager()
        self.themes_list = QListWidget(self)
        self.themes_list.addItems(self.manager.get_themes())
        self.themes_list.activated.connect(self.choose_theme)
        self.resize(200, 200)
        self.show()

    def choose_theme(self):
        text = self.sender().currentItem().text()
        self.signal.emit(text)
        self.close()
    

