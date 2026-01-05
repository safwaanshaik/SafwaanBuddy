import os
import subprocess
import psutil
import platform
from typing import Optional, List, Dict, Any, Tuple
import ctypes

class SystemController:
    def __init__(self):
        self.platform = platform.system()
        self.is_windows = self.platform == 'Windows'
    
    def shutdown(self, force: bool = False) -> bool:
        try:
            if self.is_windows:
                flag = '/f' if force else ''
                subprocess.run(['shutdown', '/s', '/t', '1', flag], check=True)
            else:
                subprocess.run(['shutdown', '-h', 'now'], check=True)
            return True
        except Exception:
            return False
    
    def restart(self, force: bool = False) -> bool:
        try:
            if self.is_windows:
                flag = '/f' if force else ''
                subprocess.run(['shutdown', '/r', '/t', '1', flag], check=True)
            else:
                subprocess.run(['shutdown', '-r', 'now'], check=True)
            return True
        except Exception:
            return False
    
    def sleep(self) -> bool:
        try:
            if self.is_windows:
                subprocess.run(['rundll32.exe', 'powrprof.dll,SetSuspendState', '0,1,0'], check=True)
            else:
                subprocess.run(['systemctl', 'suspend'], check=True)
            return True
        except Exception:
            return False
    
    def lock(self) -> bool:
        try:
            if self.is_windows:
                ctypes.windll.user32.LockWorkStation()
            else:
                subprocess.run(['gnome-screensaver-command', '-l'])
            return True
        except Exception:
            return False
    
    def set_volume(self, level: int) -> bool:
        try:
            level = max(0, min(100, level))
            
            if self.is_windows:
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                volume.SetMasterVolumeLevelScalar(level / 100, None)
            else:
                subprocess.run(['amixer', 'set', 'Master', f'{level}%'])
            
            return True
        except Exception:
            return False
    
    def get_volume(self) -> Optional[int]:
        try:
            if self.is_windows:
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                return int(volume.GetMasterVolumeLevelScalar() * 100)
            else:
                result = subprocess.run(['amixer', 'get', 'Master'], capture_output=True, text=True)
                import re
                match = re.search(r'\[(\d+)%\]', result.stdout)
                if match:
                    return int(match.group(1))
            
            return None
        except Exception:
            return None
    
    def mute(self) -> bool:
        try:
            if self.is_windows:
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                volume.SetMute(1, None)
            else:
                subprocess.run(['amixer', 'set', 'Master', 'mute'])
            
            return True
        except Exception:
            return False
    
    def unmute(self) -> bool:
        try:
            if self.is_windows:
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                volume.SetMute(0, None)
            else:
                subprocess.run(['amixer', 'set', 'Master', 'unmute'])
            
            return True
        except Exception:
            return False
    
    def get_running_processes(self) -> List[Dict[str, Any]]:
        processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'status', 'cpu_percent', 'memory_percent']):
            try:
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'status': proc.info['status'],
                    'cpu_percent': proc.info['cpu_percent'],
                    'memory_percent': proc.info['memory_percent']
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        return processes
    
    def kill_process(self, pid: Optional[int] = None, name: Optional[str] = None) -> bool:
        try:
            if pid:
                proc = psutil.Process(pid)
                proc.kill()
                return True
            elif name:
                killed = False
                for proc in psutil.process_iter(['name']):
                    if proc.info['name'].lower() == name.lower():
                        proc.kill()
                        killed = True
                return killed
            return False
        except Exception:
            return False
    
    def start_application(self, app_path: str, args: Optional[List[str]] = None) -> bool:
        try:
            cmd = [app_path]
            if args:
                cmd.extend(args)
            
            subprocess.Popen(cmd)
            return True
        except Exception:
            return False
    
    def open_file(self, file_path: str) -> bool:
        try:
            if self.is_windows:
                os.startfile(file_path)
            elif platform.system() == 'Darwin':
                subprocess.run(['open', file_path])
            else:
                subprocess.run(['xdg-open', file_path])
            return True
        except Exception:
            return False
    
    def create_file(self, file_path: str, content: str = '') -> bool:
        try:
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception:
            return False
    
    def delete_file(self, file_path: str) -> bool:
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
            elif os.path.isdir(file_path):
                import shutil
                shutil.rmtree(file_path)
            return True
        except Exception:
            return False
    
    def copy_file(self, source: str, destination: str) -> bool:
        try:
            import shutil
            if os.path.isfile(source):
                shutil.copy2(source, destination)
            elif os.path.isdir(source):
                shutil.copytree(source, destination)
            return True
        except Exception:
            return False
    
    def move_file(self, source: str, destination: str) -> bool:
        try:
            import shutil
            shutil.move(source, destination)
            return True
        except Exception:
            return False
    
    def list_files(self, directory: str, pattern: Optional[str] = None) -> List[str]:
        try:
            if pattern:
                import glob
                return glob.glob(os.path.join(directory, pattern))
            else:
                return [os.path.join(directory, f) for f in os.listdir(directory)]
        except Exception:
            return []
    
    def get_disk_usage(self, path: str = '/') -> Dict[str, Any]:
        try:
            if self.is_windows and path == '/':
                path = 'C:\\'
            
            usage = psutil.disk_usage(path)
            
            return {
                'total': usage.total,
                'used': usage.used,
                'free': usage.free,
                'percent': usage.percent
            }
        except Exception:
            return {}
    
    def get_network_info(self) -> Dict[str, Any]:
        try:
            interfaces = psutil.net_if_addrs()
            stats = psutil.net_if_stats()
            
            info = {}
            for interface_name, addresses in interfaces.items():
                interface_info = {
                    'addresses': [],
                    'is_up': stats[interface_name].isup if interface_name in stats else False
                }
                
                for addr in addresses:
                    interface_info['addresses'].append({
                        'family': str(addr.family),
                        'address': addr.address,
                        'netmask': addr.netmask
                    })
                
                info[interface_name] = interface_info
            
            return info
        except Exception:
            return {}
    
    def empty_recycle_bin(self) -> bool:
        try:
            if self.is_windows:
                import winshell
                winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
            return True
        except Exception:
            return False
    
    def is_admin(self) -> bool:
        try:
            if self.is_windows:
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            else:
                return os.geteuid() == 0
        except Exception:
            return False
    
    def get_system_info(self) -> Dict[str, Any]:
        return {
            'platform': platform.system(),
            'platform_release': platform.release(),
            'platform_version': platform.version(),
            'architecture': platform.machine(),
            'processor': platform.processor(),
            'hostname': platform.node(),
            'cpu_count': psutil.cpu_count(),
            'memory_total': psutil.virtual_memory().total,
            'boot_time': psutil.boot_time()
        }
