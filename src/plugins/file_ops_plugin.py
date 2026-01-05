import os
import shutil
from typing import Any, List
from ..core.plugin_loader import Plugin

class FileOpsPlugin(Plugin):
    name = "File Operations Plugin"
    version = "1.0.0"
    description = "Perform file and folder operations"
    author = "SafwaanBuddy Team"
    
    def execute(self, action: str, *args, **kwargs) -> Any:
        if action == 'create':
            return self.create_file(kwargs.get('path'), kwargs.get('content', ''))
        elif action == 'delete':
            return self.delete_file(kwargs.get('path'))
        elif action == 'copy':
            return self.copy_file(kwargs.get('source'), kwargs.get('dest'))
        elif action == 'move':
            return self.move_file(kwargs.get('source'), kwargs.get('dest'))
        elif action == 'list':
            return self.list_files(kwargs.get('path', '.'))
        else:
            return "Unknown file operation"
    
    def create_file(self, path: str, content: str = '') -> str:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"File created: {path}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def delete_file(self, path: str) -> str:
        try:
            if os.path.isfile(path):
                os.remove(path)
            elif os.path.isdir(path):
                shutil.rmtree(path)
            return f"Deleted: {path}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def copy_file(self, source: str, dest: str) -> str:
        try:
            if os.path.isfile(source):
                shutil.copy2(source, dest)
            else:
                shutil.copytree(source, dest)
            return f"Copied: {source} -> {dest}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def move_file(self, source: str, dest: str) -> str:
        try:
            shutil.move(source, dest)
            return f"Moved: {source} -> {dest}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def list_files(self, path: str) -> List[str]:
        try:
            return os.listdir(path)
        except Exception:
            return []
    
    def get_commands(self) -> List[str]:
        return ['create file', 'delete file', 'copy file', 'move file', 'list files']
