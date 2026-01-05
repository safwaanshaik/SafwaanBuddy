import importlib
import inspect
import os
from pathlib import Path
from typing import Dict, List, Any, Optional, Type
import sys

class Plugin:
    name: str = "Base Plugin"
    version: str = "1.0.0"
    description: str = "Base plugin class"
    author: str = "Unknown"
    
    def __init__(self):
        self.enabled = True
    
    def activate(self):
        pass
    
    def deactivate(self):
        pass
    
    def execute(self, *args, **kwargs) -> Any:
        raise NotImplementedError("Plugin must implement execute method")
    
    def get_commands(self) -> List[str]:
        return []
    
    def get_info(self) -> Dict[str, str]:
        return {
            'name': self.name,
            'version': self.version,
            'description': self.description,
            'author': self.author,
            'enabled': self.enabled
        }

class PluginLoader:
    def __init__(self, plugin_dirs: Optional[List[str]] = None):
        self.plugin_dirs = plugin_dirs or ['src/plugins']
        self._plugins: Dict[str, Plugin] = {}
        self._plugin_classes: Dict[str, Type[Plugin]] = {}
        
        self._ensure_plugin_paths()
    
    def _ensure_plugin_paths(self):
        for plugin_dir in self.plugin_dirs:
            if plugin_dir not in sys.path:
                sys.path.insert(0, str(Path(plugin_dir).parent))
    
    def discover_plugins(self) -> List[str]:
        discovered = []
        
        for plugin_dir in self.plugin_dirs:
            if not os.path.exists(plugin_dir):
                continue
            
            for file in os.listdir(plugin_dir):
                if file.endswith('_plugin.py') and not file.startswith('__'):
                    plugin_name = file[:-3]
                    discovered.append(plugin_name)
        
        return discovered
    
    def load_plugin(self, plugin_name: str) -> bool:
        try:
            for plugin_dir in self.plugin_dirs:
                plugin_file = os.path.join(plugin_dir, f'{plugin_name}.py')
                
                if os.path.exists(plugin_file):
                    module_name = f'plugins.{plugin_name}'
                    
                    if module_name in sys.modules:
                        module = importlib.reload(sys.modules[module_name])
                    else:
                        spec = importlib.util.spec_from_file_location(module_name, plugin_file)
                        module = importlib.util.module_from_spec(spec)
                        sys.modules[module_name] = module
                        spec.loader.exec_module(module)
                    
                    for name, obj in inspect.getmembers(module):
                        if (inspect.isclass(obj) and 
                            issubclass(obj, Plugin) and 
                            obj != Plugin and
                            not name.startswith('_')):
                            
                            self._plugin_classes[plugin_name] = obj
                            plugin_instance = obj()
                            self._plugins[plugin_name] = plugin_instance
                            plugin_instance.activate()
                            
                            return True
            
            return False
        
        except Exception as e:
            return False
    
    def load_all_plugins(self) -> Dict[str, bool]:
        discovered = self.discover_plugins()
        results = {}
        
        for plugin_name in discovered:
            results[plugin_name] = self.load_plugin(plugin_name)
        
        return results
    
    def unload_plugin(self, plugin_name: str) -> bool:
        if plugin_name in self._plugins:
            try:
                self._plugins[plugin_name].deactivate()
                del self._plugins[plugin_name]
                
                if plugin_name in self._plugin_classes:
                    del self._plugin_classes[plugin_name]
                
                return True
            except Exception:
                return False
        
        return False
    
    def reload_plugin(self, plugin_name: str) -> bool:
        self.unload_plugin(plugin_name)
        return self.load_plugin(plugin_name)
    
    def get_plugin(self, plugin_name: str) -> Optional[Plugin]:
        return self._plugins.get(plugin_name)
    
    def get_all_plugins(self) -> Dict[str, Plugin]:
        return self._plugins.copy()
    
    def get_loaded_plugins(self) -> List[str]:
        return list(self._plugins.keys())
    
    def is_loaded(self, plugin_name: str) -> bool:
        return plugin_name in self._plugins
    
    def enable_plugin(self, plugin_name: str) -> bool:
        plugin = self.get_plugin(plugin_name)
        if plugin:
            plugin.enabled = True
            return True
        return False
    
    def disable_plugin(self, plugin_name: str) -> bool:
        plugin = self.get_plugin(plugin_name)
        if plugin:
            plugin.enabled = False
            return True
        return False
    
    def execute_plugin(self, plugin_name: str, *args, **kwargs) -> Any:
        plugin = self.get_plugin(plugin_name)
        
        if not plugin:
            raise ValueError(f"Plugin '{plugin_name}' not found")
        
        if not plugin.enabled:
            raise ValueError(f"Plugin '{plugin_name}' is disabled")
        
        return plugin.execute(*args, **kwargs)
    
    def get_plugin_info(self, plugin_name: str) -> Optional[Dict[str, Any]]:
        plugin = self.get_plugin(plugin_name)
        if plugin:
            return plugin.get_info()
        return None
    
    def get_all_plugin_info(self) -> Dict[str, Dict[str, Any]]:
        info = {}
        for name, plugin in self._plugins.items():
            info[name] = plugin.get_info()
        return info
    
    def find_plugin_by_command(self, command: str) -> Optional[str]:
        for name, plugin in self._plugins.items():
            if plugin.enabled:
                commands = plugin.get_commands()
                if command.lower() in [c.lower() for c in commands]:
                    return name
        return None
    
    def get_all_commands(self) -> Dict[str, str]:
        commands = {}
        for name, plugin in self._plugins.items():
            if plugin.enabled:
                for command in plugin.get_commands():
                    commands[command] = name
        return commands
