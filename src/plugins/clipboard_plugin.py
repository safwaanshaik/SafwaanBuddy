from typing import Any, List
from ..core.plugin_loader import Plugin
import pyautogui

class ClipboardPlugin(Plugin):
    name = "Clipboard Plugin"
    version = "1.0.0"
    description = "Manage clipboard operations"
    author = "SafwaanBuddy Team"
    
    def execute(self, action: str, *args, **kwargs) -> Any:
        if action == 'copy':
            return self.copy_to_clipboard(kwargs.get('text', ''))
        elif action == 'paste':
            return self.paste_from_clipboard()
        else:
            return "Unknown clipboard action"
    
    def copy_to_clipboard(self, text: str) -> str:
        try:
            pyautogui.copy(text)
            return f"Copied to clipboard: {text[:50]}..."
        except Exception as e:
            return f"Error: {str(e)}"
    
    def paste_from_clipboard(self) -> str:
        try:
            pyautogui.hotkey('ctrl', 'v')
            return "Pasted from clipboard"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_commands(self) -> List[str]:
        return ['copy', 'paste', 'clipboard']
