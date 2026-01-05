from typing import Any, List
from ..core.plugin_loader import Plugin
import psutil
import platform

class SystemOpsPlugin(Plugin):
    name = "System Operations Plugin"
    version = "1.0.0"
    description = "System information and operations"
    author = "SafwaanBuddy Team"
    
    def execute(self, action: str, *args, **kwargs) -> Any:
        if action == 'info':
            return self.get_system_info()
        elif action == 'processes':
            return self.get_processes()
        elif action == 'resources':
            return self.get_resources()
        else:
            return "Unknown system operation"
    
    def get_system_info(self) -> dict:
        return {
            'platform': platform.system(),
            'release': platform.release(),
            'version': platform.version(),
            'machine': platform.machine(),
            'processor': platform.processor()
        }
    
    def get_processes(self) -> List[dict]:
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        return processes[:10]
    
    def get_resources(self) -> dict:
        return {
            'cpu_percent': psutil.cpu_percent(),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_percent': psutil.disk_usage('/').percent if platform.system() != 'Windows' else psutil.disk_usage('C:\\').percent
        }
    
    def get_commands(self) -> List[str]:
        return ['system info', 'processes', 'resources']
