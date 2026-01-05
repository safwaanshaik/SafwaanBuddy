from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QProgressBar, QGroupBox, QGridLayout
)
from PyQt6.QtCore import Qt, QTimer
import psutil

class SystemDashboardTab(QWidget):
    def __init__(self, config=None):
        super().__init__()
        self.config = config
        self.init_ui()
        self.start_monitoring()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        title = QLabel('System Dashboard')
        title.setStyleSheet('font-size: 16pt; font-weight: bold; padding: 10px;')
        layout.addWidget(title)
        
        cpu_group = QGroupBox('CPU Usage')
        cpu_layout = QVBoxLayout()
        
        self.cpu_label = QLabel('CPU: 0%')
        cpu_layout.addWidget(self.cpu_label)
        
        self.cpu_bar = QProgressBar()
        self.cpu_bar.setMinimum(0)
        self.cpu_bar.setMaximum(100)
        cpu_layout.addWidget(self.cpu_bar)
        
        cpu_group.setLayout(cpu_layout)
        layout.addWidget(cpu_group)
        
        memory_group = QGroupBox('Memory Usage')
        memory_layout = QVBoxLayout()
        
        self.memory_label = QLabel('Memory: 0%')
        memory_layout.addWidget(self.memory_label)
        
        self.memory_bar = QProgressBar()
        self.memory_bar.setMinimum(0)
        self.memory_bar.setMaximum(100)
        memory_layout.addWidget(self.memory_bar)
        
        memory_group.setLayout(memory_layout)
        layout.addWidget(memory_group)
        
        disk_group = QGroupBox('Disk Usage')
        disk_layout = QVBoxLayout()
        
        self.disk_label = QLabel('Disk: 0%')
        disk_layout.addWidget(self.disk_label)
        
        self.disk_bar = QProgressBar()
        self.disk_bar.setMinimum(0)
        self.disk_bar.setMaximum(100)
        disk_layout.addWidget(self.disk_bar)
        
        disk_group.setLayout(disk_layout)
        layout.addWidget(disk_group)
        
        network_group = QGroupBox('Network')
        network_layout = QGridLayout()
        
        self.network_sent_label = QLabel('Sent: 0 MB')
        network_layout.addWidget(QLabel('Sent:'), 0, 0)
        network_layout.addWidget(self.network_sent_label, 0, 1)
        
        self.network_recv_label = QLabel('Received: 0 MB')
        network_layout.addWidget(QLabel('Received:'), 1, 0)
        network_layout.addWidget(self.network_recv_label, 1, 1)
        
        network_group.setLayout(network_layout)
        layout.addWidget(network_group)
        
        layout.addStretch()
    
    def start_monitoring(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(2000)
        self.update_stats()
    
    def update_stats(self):
        cpu_percent = psutil.cpu_percent(interval=0.1)
        self.cpu_label.setText(f'CPU: {cpu_percent:.1f}%')
        self.cpu_bar.setValue(int(cpu_percent))
        
        memory = psutil.virtual_memory()
        memory_percent = memory.percent
        self.memory_label.setText(f'Memory: {memory_percent:.1f}%')
        self.memory_bar.setValue(int(memory_percent))
        
        try:
            disk = psutil.disk_usage('C:\\' if psutil.WINDOWS else '/')
            disk_percent = disk.percent
            self.disk_label.setText(f'Disk: {disk_percent:.1f}%')
            self.disk_bar.setValue(int(disk_percent))
        except:
            pass
        
        net_io = psutil.net_io_counters()
        sent_mb = net_io.bytes_sent / (1024 * 1024)
        recv_mb = net_io.bytes_recv / (1024 * 1024)
        self.network_sent_label.setText(f'{sent_mb:.1f} MB')
        self.network_recv_label.setText(f'{recv_mb:.1f} MB')
