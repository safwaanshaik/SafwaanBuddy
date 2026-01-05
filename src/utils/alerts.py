from typing import Dict, List, Callable, Any, Optional
from datetime import datetime
from enum import Enum
import threading

class AlertLevel(Enum):
    INFO = 'info'
    WARNING = 'warning'
    ERROR = 'error'
    CRITICAL = 'critical'

class Alert:
    def __init__(
        self,
        level: AlertLevel,
        title: str,
        message: str,
        data: Optional[Dict[str, Any]] = None
    ):
        self.level = level
        self.title = title
        self.message = message
        self.data = data or {}
        self.timestamp = datetime.now()
        self.id = f"{self.timestamp.timestamp()}_{hash(title)}"
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'level': self.level.value,
            'title': self.title,
            'message': self.message,
            'data': self.data,
            'timestamp': self.timestamp.isoformat()
        }

class AlertManager:
    def __init__(self):
        self._handlers: List[Callable[[Alert], None]] = []
        self._alerts: List[Alert] = []
        self._max_alerts = 1000
        self._lock = threading.Lock()
    
    def add_handler(self, handler: Callable[[Alert], None]):
        with self._lock:
            if handler not in self._handlers:
                self._handlers.append(handler)
    
    def remove_handler(self, handler: Callable[[Alert], None]):
        with self._lock:
            if handler in self._handlers:
                self._handlers.remove(handler)
    
    def trigger(
        self,
        level: AlertLevel,
        title: str,
        message: str,
        data: Optional[Dict[str, Any]] = None
    ) -> Alert:
        alert = Alert(level, title, message, data)
        
        with self._lock:
            self._alerts.append(alert)
            if len(self._alerts) > self._max_alerts:
                self._alerts.pop(0)
        
        for handler in self._handlers:
            try:
                handler(alert)
            except Exception:
                pass
        
        return alert
    
    def info(self, title: str, message: str, data: Optional[Dict[str, Any]] = None) -> Alert:
        return self.trigger(AlertLevel.INFO, title, message, data)
    
    def warning(self, title: str, message: str, data: Optional[Dict[str, Any]] = None) -> Alert:
        return self.trigger(AlertLevel.WARNING, title, message, data)
    
    def error(self, title: str, message: str, data: Optional[Dict[str, Any]] = None) -> Alert:
        return self.trigger(AlertLevel.ERROR, title, message, data)
    
    def critical(self, title: str, message: str, data: Optional[Dict[str, Any]] = None) -> Alert:
        return self.trigger(AlertLevel.CRITICAL, title, message, data)
    
    def get_alerts(
        self,
        level: Optional[AlertLevel] = None,
        limit: Optional[int] = None
    ) -> List[Alert]:
        with self._lock:
            alerts = self._alerts.copy()
        
        if level:
            alerts = [a for a in alerts if a.level == level]
        
        alerts.sort(key=lambda a: a.timestamp, reverse=True)
        
        if limit:
            alerts = alerts[:limit]
        
        return alerts
    
    def clear_alerts(self, level: Optional[AlertLevel] = None):
        with self._lock:
            if level:
                self._alerts = [a for a in self._alerts if a.level != level]
            else:
                self._alerts.clear()
    
    def get_alert_count(self, level: Optional[AlertLevel] = None) -> int:
        with self._lock:
            if level:
                return len([a for a in self._alerts if a.level == level])
            return len(self._alerts)

class SystemAlertHandler:
    def __init__(self, alert_manager: AlertManager, thresholds: Dict[str, float]):
        self.alert_manager = alert_manager
        self.thresholds = thresholds
        self._triggered_alerts: Dict[str, bool] = {}
    
    def check_system_stats(self, stats: Dict[str, Any]):
        self._check_cpu(stats.get('cpu', {}))
        self._check_memory(stats.get('memory', {}))
        self._check_disk(stats.get('disk', {}))
        self._check_temperature(stats.get('temperature', {}))
        self._check_battery(stats.get('battery'))
    
    def _check_cpu(self, cpu_stats: Dict[str, Any]):
        cpu_percent = cpu_stats.get('percent', 0)
        threshold = self.thresholds.get('cpu', 90)
        
        alert_key = 'cpu_high'
        if cpu_percent > threshold:
            if not self._triggered_alerts.get(alert_key):
                self.alert_manager.warning(
                    'High CPU Usage',
                    f'CPU usage is at {cpu_percent:.1f}% (threshold: {threshold}%)',
                    {'cpu_percent': cpu_percent, 'threshold': threshold}
                )
                self._triggered_alerts[alert_key] = True
        else:
            self._triggered_alerts[alert_key] = False
    
    def _check_memory(self, memory_stats: Dict[str, Any]):
        memory_percent = memory_stats.get('percent', 0)
        threshold = self.thresholds.get('memory', 85)
        
        alert_key = 'memory_high'
        if memory_percent > threshold:
            if not self._triggered_alerts.get(alert_key):
                self.alert_manager.warning(
                    'High Memory Usage',
                    f'Memory usage is at {memory_percent:.1f}% (threshold: {threshold}%)',
                    {'memory_percent': memory_percent, 'threshold': threshold}
                )
                self._triggered_alerts[alert_key] = True
        else:
            self._triggered_alerts[alert_key] = False
    
    def _check_disk(self, disk_stats: Dict[str, Any]):
        threshold = self.thresholds.get('disk', 90)
        
        for partition in disk_stats.get('partitions', []):
            percent = partition.get('percent', 0)
            mountpoint = partition.get('mountpoint', 'Unknown')
            
            alert_key = f'disk_high_{mountpoint}'
            if percent > threshold:
                if not self._triggered_alerts.get(alert_key):
                    self.alert_manager.warning(
                        'High Disk Usage',
                        f'Disk {mountpoint} is at {percent:.1f}% (threshold: {threshold}%)',
                        {'mountpoint': mountpoint, 'percent': percent, 'threshold': threshold}
                    )
                    self._triggered_alerts[alert_key] = True
            else:
                self._triggered_alerts[alert_key] = False
    
    def _check_temperature(self, temp_stats: Dict[str, Any]):
        threshold = self.thresholds.get('temperature', 80)
        
        for sensor_name, entries in temp_stats.items():
            for entry in entries:
                current = entry.get('current', 0)
                label = entry.get('label', sensor_name)
                
                alert_key = f'temp_high_{label}'
                if current > threshold:
                    if not self._triggered_alerts.get(alert_key):
                        self.alert_manager.warning(
                            'High Temperature',
                            f'{label} temperature is at {current:.1f}°C (threshold: {threshold}°C)',
                            {'sensor': label, 'temperature': current, 'threshold': threshold}
                        )
                        self._triggered_alerts[alert_key] = True
                else:
                    self._triggered_alerts[alert_key] = False
    
    def _check_battery(self, battery_stats: Optional[Dict[str, Any]]):
        if not battery_stats:
            return
        
        percent = battery_stats.get('percent', 100)
        plugged = battery_stats.get('plugged', True)
        
        alert_key = 'battery_low'
        if not plugged and percent < 20:
            if not self._triggered_alerts.get(alert_key):
                self.alert_manager.warning(
                    'Low Battery',
                    f'Battery level is at {percent}%',
                    {'percent': percent, 'plugged': plugged}
                )
                self._triggered_alerts[alert_key] = True
        else:
            self._triggered_alerts[alert_key] = False
