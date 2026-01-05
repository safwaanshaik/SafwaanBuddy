import pyautogui
import time
from typing import Optional, Tuple, List, Dict, Any
import os
from pathlib import Path
from datetime import datetime
import subprocess

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

class AutomationEngine:
    def __init__(self, screenshot_dir: str = 'safwaan_data/screenshots'):
        self.screenshot_dir = screenshot_dir
        os.makedirs(screenshot_dir, exist_ok=True)
        
        self.screen_width, self.screen_height = pyautogui.size()
    
    def click(self, x: Optional[int] = None, y: Optional[int] = None, clicks: int = 1, button: str = 'left'):
        if x is None or y is None:
            pyautogui.click(clicks=clicks, button=button)
        else:
            pyautogui.click(x, y, clicks=clicks, button=button)
    
    def move_mouse(self, x: int, y: int, duration: float = 0.5):
        pyautogui.moveTo(x, y, duration=duration)
    
    def move_mouse_relative(self, x: int, y: int, duration: float = 0.5):
        pyautogui.move(x, y, duration=duration)
    
    def get_mouse_position(self) -> Tuple[int, int]:
        return pyautogui.position()
    
    def type_text(self, text: str, interval: float = 0.0):
        pyautogui.write(text, interval=interval)
    
    def press_key(self, key: str):
        pyautogui.press(key)
    
    def hotkey(self, *keys):
        pyautogui.hotkey(*keys)
    
    def screenshot(self, filename: Optional[str] = None, region: Optional[Tuple[int, int, int, int]] = None) -> str:
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'screenshot_{timestamp}.png'
        
        filepath = os.path.join(self.screenshot_dir, filename)
        
        if region:
            screenshot = pyautogui.screenshot(region=region)
        else:
            screenshot = pyautogui.screenshot()
        
        screenshot.save(filepath)
        return filepath
    
    def find_on_screen(self, image_path: str, confidence: float = 0.8) -> Optional[Tuple[int, int]]:
        try:
            location = pyautogui.locateOnScreen(image_path, confidence=confidence)
            if location:
                center = pyautogui.center(location)
                return (center.x, center.y)
        except Exception:
            pass
        return None
    
    def wait_for_image(
        self,
        image_path: str,
        timeout: int = 10,
        confidence: float = 0.8
    ) -> Optional[Tuple[int, int]]:
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            location = self.find_on_screen(image_path, confidence)
            if location:
                return location
            time.sleep(0.5)
        
        return None
    
    def click_image(self, image_path: str, confidence: float = 0.8, timeout: int = 5) -> bool:
        location = self.wait_for_image(image_path, timeout, confidence)
        if location:
            self.click(location[0], location[1])
            return True
        return False
    
    def scroll(self, clicks: int, direction: str = 'down'):
        if direction == 'up':
            pyautogui.scroll(abs(clicks))
        else:
            pyautogui.scroll(-abs(clicks))
    
    def drag(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 0.5):
        pyautogui.moveTo(start_x, start_y)
        time.sleep(0.1)
        pyautogui.drag(end_x - start_x, end_y - start_y, duration=duration, button='left')
    
    def get_pixel_color(self, x: int, y: int) -> Tuple[int, int, int]:
        screenshot = pyautogui.screenshot()
        return screenshot.getpixel((x, y))
    
    def open_application(self, app_name: str) -> bool:
        try:
            if os.name == 'nt':
                subprocess.Popen(app_name, shell=True)
            else:
                subprocess.Popen([app_name])
            return True
        except Exception:
            return False
    
    def close_application(self, app_name: str) -> bool:
        try:
            if os.name == 'nt':
                subprocess.run(['taskkill', '/F', '/IM', f'{app_name}.exe'], 
                             capture_output=True)
            else:
                subprocess.run(['pkill', '-f', app_name])
            return True
        except Exception:
            return False
    
    def run_command(self, command: str) -> Tuple[bool, str]:
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            return result.returncode == 0, result.stdout
        except Exception as e:
            return False, str(e)
    
    def alert(self, text: str = '', title: str = 'SafwaanBuddy', button: str = 'OK'):
        return pyautogui.alert(text=text, title=title, button=button)
    
    def confirm(self, text: str = '', title: str = 'SafwaanBuddy', buttons: Tuple[str, str] = ('OK', 'Cancel')):
        return pyautogui.confirm(text=text, title=title, buttons=buttons)
    
    def prompt(self, text: str = '', title: str = 'SafwaanBuddy', default: str = ''):
        return pyautogui.prompt(text=text, title=title, default=default)
    
    def password(self, text: str = '', title: str = 'SafwaanBuddy', default: str = '', mask: str = '*'):
        return pyautogui.password(text=text, title=title, default=default, mask=mask)
    
    def get_active_window_title(self) -> Optional[str]:
        try:
            if os.name == 'nt':
                import ctypes
                hwnd = ctypes.windll.user32.GetForegroundWindow()
                length = ctypes.windll.user32.GetWindowTextLengthW(hwnd)
                buff = ctypes.create_unicode_buffer(length + 1)
                ctypes.windll.user32.GetWindowTextW(hwnd, buff, length + 1)
                return buff.value
        except Exception:
            pass
        return None
    
    def create_automation_sequence(self, name: str, actions: List[Dict[str, Any]]) -> bool:
        sequence_file = os.path.join(self.screenshot_dir, f'{name}_sequence.json')
        
        import json
        try:
            with open(sequence_file, 'w') as f:
                json.dump({'name': name, 'actions': actions}, f, indent=2)
            return True
        except Exception:
            return False
    
    def execute_automation_sequence(self, name: str) -> bool:
        sequence_file = os.path.join(self.screenshot_dir, f'{name}_sequence.json')
        
        if not os.path.exists(sequence_file):
            return False
        
        import json
        try:
            with open(sequence_file, 'r') as f:
                sequence = json.load(f)
            
            for action in sequence.get('actions', []):
                action_type = action.get('type')
                
                if action_type == 'click':
                    self.click(action.get('x'), action.get('y'))
                elif action_type == 'type':
                    self.type_text(action.get('text', ''))
                elif action_type == 'press':
                    self.press_key(action.get('key', ''))
                elif action_type == 'wait':
                    time.sleep(action.get('duration', 1))
                elif action_type == 'hotkey':
                    self.hotkey(*action.get('keys', []))
                
                time.sleep(0.1)
            
            return True
        except Exception:
            return False
    
    def get_screen_resolution(self) -> Tuple[int, int]:
        return (self.screen_width, self.screen_height)
