class Styles:
    @staticmethod
    def get_dark_theme() -> str:
        return """
        QMainWindow {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        
        QWidget {
            background-color: #1e1e1e;
            color: #ffffff;
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 10pt;
        }
        
        QPushButton {
            background-color: #0d7377;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
            font-weight: bold;
        }
        
        QPushButton:hover {
            background-color: #14a085;
        }
        
        QPushButton:pressed {
            background-color: #0a5f62;
        }
        
        QPushButton:disabled {
            background-color: #2d2d2d;
            color: #666666;
        }
        
        QLineEdit, QTextEdit, QPlainTextEdit {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            padding: 6px;
        }
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {
            border: 1px solid #0d7377;
        }
        
        QTabWidget::pane {
            border: 1px solid #3d3d3d;
            background-color: #1e1e1e;
        }
        
        QTabBar::tab {
            background-color: #2d2d2d;
            color: #ffffff;
            padding: 8px 20px;
            border: 1px solid #3d3d3d;
            border-bottom: none;
        }
        
        QTabBar::tab:selected {
            background-color: #0d7377;
        }
        
        QTabBar::tab:hover {
            background-color: #3d3d3d;
        }
        
        QListWidget, QTreeWidget {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
        }
        
        QListWidget::item:selected, QTreeWidget::item:selected {
            background-color: #0d7377;
        }
        
        QLabel {
            color: #ffffff;
            background-color: transparent;
        }
        
        QScrollBar:vertical {
            background-color: #2d2d2d;
            width: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:vertical {
            background-color: #0d7377;
            border-radius: 6px;
            min-height: 20px;
        }
        
        QScrollBar::handle:vertical:hover {
            background-color: #14a085;
        }
        
        QScrollBar:horizontal {
            background-color: #2d2d2d;
            height: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:horizontal {
            background-color: #0d7377;
            border-radius: 6px;
            min-width: 20px;
        }
        
        QScrollBar::handle:horizontal:hover {
            background-color: #14a085;
        }
        
        QProgressBar {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            text-align: center;
        }
        
        QProgressBar::chunk {
            background-color: #0d7377;
            border-radius: 4px;
        }
        
        QMenuBar {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        
        QMenuBar::item:selected {
            background-color: #0d7377;
        }
        
        QMenu {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #3d3d3d;
        }
        
        QMenu::item:selected {
            background-color: #0d7377;
        }
        """
    
    @staticmethod
    def get_light_theme() -> str:
        return """
        QMainWindow {
            background-color: #ffffff;
            color: #000000;
        }
        
        QWidget {
            background-color: #ffffff;
            color: #000000;
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 10pt;
        }
        
        QPushButton {
            background-color: #0d7377;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
            font-weight: bold;
        }
        
        QPushButton:hover {
            background-color: #14a085;
        }
        
        QPushButton:pressed {
            background-color: #0a5f62;
        }
        
        QLineEdit, QTextEdit, QPlainTextEdit {
            background-color: #f5f5f5;
            color: #000000;
            border: 1px solid #cccccc;
            border-radius: 4px;
            padding: 6px;
        }
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {
            border: 1px solid #0d7377;
        }
        
        QTabWidget::pane {
            border: 1px solid #cccccc;
            background-color: #ffffff;
        }
        
        QTabBar::tab {
            background-color: #f5f5f5;
            color: #000000;
            padding: 8px 20px;
            border: 1px solid #cccccc;
        }
        
        QTabBar::tab:selected {
            background-color: #0d7377;
            color: #ffffff;
        }
        """
