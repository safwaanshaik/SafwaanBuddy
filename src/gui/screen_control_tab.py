from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QListWidget, QGroupBox
)
from PyQt6.QtCore import Qt

class ScreenControlTab(QWidget):
    def __init__(self, config=None):
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        title = QLabel('Screen Control & Automation')
        title.setStyleSheet('font-size: 16pt; font-weight: bold; padding: 10px;')
        layout.addWidget(title)
        
        capture_group = QGroupBox('Screen Capture')
        capture_layout = QVBoxLayout()
        
        capture_buttons = QHBoxLayout()
        
        self.screenshot_button = QPushButton('📸 Take Screenshot')
        self.screenshot_button.clicked.connect(self.take_screenshot)
        capture_buttons.addWidget(self.screenshot_button)
        
        self.record_button = QPushButton('⏺️ Start Recording')
        self.record_button.clicked.connect(self.toggle_recording)
        capture_buttons.addWidget(self.record_button)
        
        capture_layout.addLayout(capture_buttons)
        capture_group.setLayout(capture_layout)
        layout.addWidget(capture_group)
        
        automation_group = QGroupBox('UI Automation')
        automation_layout = QVBoxLayout()
        
        automation_buttons = QHBoxLayout()
        
        self.find_element_button = QPushButton('🔍 Find Element')
        self.find_element_button.clicked.connect(self.find_element)
        automation_buttons.addWidget(self.find_element_button)
        
        self.click_button = QPushButton('🖱️ Auto Click')
        self.click_button.clicked.connect(self.auto_click)
        automation_buttons.addWidget(self.click_button)
        
        automation_layout.addLayout(automation_buttons)
        automation_group.setLayout(automation_layout)
        layout.addWidget(automation_group)
        
        self.log_list = QListWidget()
        layout.addWidget(QLabel('Activity Log:'))
        layout.addWidget(self.log_list)
        
        layout.addStretch()
    
    def take_screenshot(self):
        self.log_list.addItem('📸 Screenshot captured')
    
    def toggle_recording(self):
        if self.record_button.text().startswith('⏺️'):
            self.record_button.setText('⏹️ Stop Recording')
            self.log_list.addItem('⏺️ Recording started')
        else:
            self.record_button.setText('⏺️ Start Recording')
            self.log_list.addItem('⏹️ Recording stopped')
    
    def find_element(self):
        self.log_list.addItem('🔍 Finding UI element...')
    
    def auto_click(self):
        self.log_list.addItem('🖱️ Auto-click performed')
