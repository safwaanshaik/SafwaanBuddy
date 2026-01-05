from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QTabWidget, QMenuBar, 
    QMenu, QStatusBar, QApplication
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QAction
from .styles import Styles
from .chat_tab import ChatTab
from .screen_control_tab import ScreenControlTab
from .web_automation_tab import WebAutomationTab
from .system_dashboard_tab import SystemDashboardTab

class MainWindow(QMainWindow):
    def __init__(self, config=None):
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('SafwaanBuddy - AI Voice Assistant')
        self.setGeometry(100, 100, 1200, 800)
        
        if self.config:
            theme = self.config.get('ui', 'theme', 'dark')
            if theme == 'dark':
                self.setStyleSheet(Styles.get_dark_theme())
            else:
                self.setStyleSheet(Styles.get_light_theme())
        else:
            self.setStyleSheet(Styles.get_dark_theme())
        
        self.create_menu_bar()
        self.create_central_widget()
        self.create_status_bar()
        
        self.show()
    
    def create_menu_bar(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu('File')
        settings_action = QAction('Settings', self)
        settings_action.triggered.connect(self.open_settings)
        file_menu.addAction(settings_action)
        
        exit_action = QAction('Exit', self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        view_menu = menubar.addMenu('View')
        theme_action = QAction('Toggle Theme', self)
        theme_action.triggered.connect(self.toggle_theme)
        view_menu.addAction(theme_action)
        
        help_menu = menubar.addMenu('Help')
        about_action = QAction('About', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_central_widget(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        self.tabs = QTabWidget()
        
        self.chat_tab = ChatTab(self.config)
        self.tabs.addTab(self.chat_tab, 'Chat')
        
        self.screen_control_tab = ScreenControlTab(self.config)
        self.tabs.addTab(self.screen_control_tab, 'Screen Control')
        
        self.web_automation_tab = WebAutomationTab(self.config)
        self.tabs.addTab(self.web_automation_tab, 'Web Automation')
        
        self.system_dashboard_tab = SystemDashboardTab(self.config)
        self.tabs.addTab(self.system_dashboard_tab, 'System Dashboard')
        
        layout.addWidget(self.tabs)
    
    def create_status_bar(self):
        self.status_bar = self.statusBar()
        self.status_bar.showMessage('Ready')
    
    def open_settings(self):
        self.status_bar.showMessage('Opening settings...')
    
    def toggle_theme(self):
        current_style = self.styleSheet()
        if 'background-color: #1e1e1e' in current_style:
            self.setStyleSheet(Styles.get_light_theme())
        else:
            self.setStyleSheet(Styles.get_dark_theme())
    
    def show_about(self):
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.about(
            self,
            'About SafwaanBuddy',
            'SafwaanBuddy v3.0.0\n\nAI Voice Assistant for Windows\n\n'
            'A comprehensive assistant with voice control, automation, and system management.'
        )
    
    def update_status(self, message: str):
        self.status_bar.showMessage(message)
