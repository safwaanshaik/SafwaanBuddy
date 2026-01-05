import psutil
import platform
from typing import Dict, List, Optional, Any
from datetime import datetime
import threading
import time

class SystemMonitor:
    def __init__(self, interval: int = 60):
        self.interval = interval
        self._monitoring = False
        self._monitor_thread: Optional[threading.Thread] = None
        self._callbacks: List[callable] = []
        self._last_stats: Dict[str, Any] = {}
    
    def start(self):
        if self._monitoring:
            return
        
        self._monitoring = True
        self._monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self._monitor_thread.start()
    
    def stop(self):
        self._monitoring = False
        if self._monitor_thread:
            self._monitor_thread.join(timeout=2)
    
    def add_callback(self, callback: callable):
        self._callbacks.append(callback)
    
    def remove_callback(self, callback: callable):
        if callback in self._callbacks:
            self._callbacks.remove(callback)
    
    def _monitor_loop(self):
        while self._monitoring:
            try:
                stats = self.get_system_stats()
                self._last_stats = stats
                
                for callback in self._callbacks:
                    try:
                        callback(stats)
                    except Exception:
                        pass
                
                time.sleep(self.interval)
            except Exception:
                pass
    
    def get_system_stats(self) -> Dict[str, Any]:
        return {
            'timestamp': datetime.now().isoformat(),
            'cpu': self.get_cpu_stats(),
            'memory': self.get_memory_stats(),
            'disk': self.get_disk_stats(),
            'network': self.get_network_stats(),
            'battery': self.get_battery_stats(),
            'temperature': self.get_temperature_stats(),
            'processes': self.get_top_processes(5)
        }
    
    def get_cpu_stats(self) -> Dict[str, Any]:
        cpu_percent = psutil.cpu_percent(interval=1, percpu=False)
        cpu_freq = psutil.cpu_freq()
        
        return {
            'percent': cpu_percent,
            'count': psutil.cpu_count(logical=True),
            'physical_count': psutil.cpu_count(logical=False),
            'frequency': {
                'current': cpu_freq.current if cpu_freq else 0,
                'min': cpu_freq.min if cpu_freq else 0,
                'max': cpu_freq.max if cpu_freq else 0
            }
        }
    
    def get_memory_stats(self) -> Dict[str, Any]:
        mem = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        return {
            'total': mem.total,
            'available': mem.available,
            'used': mem.used,
            'percent': mem.percent,
            'swap': {
                'total': swap.total,
                'used': swap.used,
                'percent': swap.percent
            }
        }
    
    def get_disk_stats(self) -> Dict[str, Any]:
        partitions = []
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                partitions.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'fstype': partition.fstype,
                    'total': usage.total,
                    'used': usage.used,
                    'free': usage.free,
                    'percent': usage.percent
                })
            except PermissionError:
                continue
        
        io = psutil.disk_io_counters()
        
        return {
            'partitions': partitions,
            'io': {
                'read_bytes': io.read_bytes if io else 0,
                'write_bytes': io.write_bytes if io else 0,
                'read_count': io.read_count if io else 0,
                'write_count': io.write_count if io else 0
            }
        }
    
    def get_network_stats(self) -> Dict[str, Any]:
        io = psutil.net_io_counters()
        connections = len(psutil.net_connections())
        
        return {
            'bytes_sent': io.bytes_sent,
            'bytes_recv': io.bytes_recv,
            'packets_sent': io.packets_sent,
            'packets_recv': io.packets_recv,
            'connections': connections
        }
    
    def get_battery_stats(self) -> Optional[Dict[str, Any]]:
        battery = psutil.sensors_battery()
        if battery is None:
            return None
        
        return {
            'percent': battery.percent,
            'plugged': battery.power_plugged,
            'time_left': battery.secsleft if battery.secsleft != psutil.POWER_TIME_UNLIMITED else None
        }
    
    def get_temperature_stats(self) -> Dict[str, Any]:
        temps = {}
        try:
            if hasattr(psutil, 'sensors_temperatures'):
                sensors = psutil.sensors_temperatures()
                for name, entries in sensors.items():
                    temps[name] = [
                        {
                            'label': entry.label or name,
                            'current': entry.current,
                            'high': entry.high,
                            'critical': entry.critical
                        }
                        for entry in entries
                    ]
        except Exception:
            pass
        
        return temps
    
    def get_top_processes(self, count: int = 10) -> List[Dict[str, Any]]:
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'cpu_percent': proc.info['cpu_percent'] or 0,
                    'memory_percent': proc.info['memory_percent'] or 0
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
        return processes[:count]
    
    def get_last_stats(self) -> Dict[str, Any]:
        return self._last_stats
    
    @staticmethod
    def get_platform_info() -> Dict[str, str]:
        return {
            'system': platform.system(),
            'release': platform.release(),
            'version': platform.version(),
            'machine': platform.machine(),
            'processor': platform.processor()
        }
