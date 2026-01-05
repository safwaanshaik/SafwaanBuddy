from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, 
    QLineEdit, QPushButton, QLabel
)
from PyQt6.QtCore import Qt, pyqtSignal

class ChatTab(QWidget):
    message_sent = pyqtSignal(str)
    
    def __init__(self, config=None):
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        title = QLabel('Chat with SafwaanBuddy')
        title.setStyleSheet('font-size: 16pt; font-weight: bold; padding: 10px;')
        layout.addWidget(title)
        
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setPlaceholderText('Conversation will appear here...')
        layout.addWidget(self.chat_display)
        
        input_layout = QHBoxLayout()
        
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText('Type your message here...')
        self.input_field.returnPressed.connect(self.send_message)
        input_layout.addWidget(self.input_field)
        
        self.send_button = QPushButton('Send')
        self.send_button.clicked.connect(self.send_message)
        input_layout.addWidget(self.send_button)
        
        self.voice_button = QPushButton('🎤 Voice')
        self.voice_button.clicked.connect(self.start_voice_input)
        input_layout.addWidget(self.voice_button)
        
        layout.addLayout(input_layout)
        
        controls_layout = QHBoxLayout()
        
        self.clear_button = QPushButton('Clear Chat')
        self.clear_button.clicked.connect(self.clear_chat)
        controls_layout.addWidget(self.clear_button)
        
        controls_layout.addStretch()
        layout.addLayout(controls_layout)
    
    def send_message(self):
        message = self.input_field.text().strip()
        if message:
            self.add_message('You', message)
            self.input_field.clear()
            self.message_sent.emit(message)
    
    def add_message(self, sender: str, message: str):
        self.chat_display.append(f'<b>{sender}:</b> {message}<br>')
    
    def add_assistant_message(self, message: str):
        self.add_message('SafwaanBuddy', message)
    
    def clear_chat(self):
        self.chat_display.clear()
    
    def start_voice_input(self):
        self.add_message('System', 'Voice input activated...')
