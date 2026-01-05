import os
import json
from pathlib import Path
from typing import Any, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

class Config:
    def __init__(self, config_file: Optional[str] = None):
        self.base_dir = Path(__file__).parent.parent
        self.config_file = config_file or os.path.join(self.base_dir, 'config.json')
        self._config: Dict[str, Any] = {}
        self._load_config()
        self._apply_env_overrides()
    
    def _load_config(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self._config = json.load(f)
        else:
            self._config = self._get_default_config()
            self.save()
    
    def _get_default_config(self) -> Dict[str, Any]:
        return {
            'app': {
                'name': 'SafwaanBuddy',
                'version': '3.0.0',
                'debug': False,
                'language': 'en'
            },
            'voice': {
                'wake_word': 'hey buddy',
                'recognition_engine': 'google',
                'tts_engine': 'pyttsx3',
                'voice_rate': 150,
                'voice_volume': 0.9,
                'voice_id': None,
                'timeout': 5,
                'phrase_time_limit': 10
            },
            'ai': {
                'provider': 'openai',
                'model': 'gpt-4',
                'temperature': 0.7,
                'max_tokens': 1000,
                'context_window': 10,
                'use_local': False,
                'local_model_path': None
            },
            'memory': {
                'enabled': True,
                'encryption_enabled': True,
                'database_path': 'safwaan_data/memory.db',
                'max_history': 1000
            },
            'ui': {
                'theme': 'dark',
                'transparency': 0.95,
                'always_on_top': False,
                'start_minimized': False,
                'window_width': 1200,
                'window_height': 800
            },
            'automation': {
                'screen_capture_enabled': True,
                'ui_automation_enabled': True,
                'web_automation_enabled': True,
                'screenshot_dir': 'safwaan_data/screenshots'
            },
            'system': {
                'monitoring_enabled': True,
                'monitoring_interval': 60,
                'alert_thresholds': {
                    'cpu': 90,
                    'memory': 85,
                    'disk': 90,
                    'temperature': 80
                },
                'startup_enabled': False
            },
            'plugins': {
                'enabled': True,
                'auto_load': True,
                'plugin_dirs': ['src/plugins']
            },
            'security': {
                'require_confirmation': True,
                'dangerous_commands_blocked': ['format', 'del /f', 'rm -rf'],
                'allowed_domains': []
            },
            'logging': {
                'enabled': True,
                'level': 'INFO',
                'log_dir': 'logs',
                'max_size_mb': 10,
                'backup_count': 5
            },
            'paths': {
                'data_dir': 'safwaan_data',
                'logs_dir': 'logs',
                'temp_dir': 'temp',
                'cache_dir': 'cache'
            }
        }
    
    def _apply_env_overrides(self):
        env_mappings = {
            'OPENAI_API_KEY': ('ai', 'api_key'),
            'AI_PROVIDER': ('ai', 'provider'),
            'AI_MODEL': ('ai', 'model'),
            'DEBUG': ('app', 'debug'),
            'LANGUAGE': ('app', 'language'),
            'WAKE_WORD': ('voice', 'wake_word')
        }
        
        for env_var, (section, key) in env_mappings.items():
            value = os.getenv(env_var)
            if value is not None:
                if section not in self._config:
                    self._config[section] = {}
                
                if value.lower() in ['true', 'false']:
                    self._config[section][key] = value.lower() == 'true'
                elif value.isdigit():
                    self._config[section][key] = int(value)
                else:
                    self._config[section][key] = value
    
    def get(self, section: str, key: str, default: Any = None) -> Any:
        try:
            return self._config[section][key]
        except KeyError:
            return default
    
    def set(self, section: str, key: str, value: Any):
        if section not in self._config:
            self._config[section] = {}
        self._config[section][key] = value
    
    def get_section(self, section: str) -> Dict[str, Any]:
        return self._config.get(section, {})
    
    def save(self):
        os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self._config, f, indent=4)
    
    def reload(self):
        self._load_config()
        self._apply_env_overrides()
    
    def ensure_directories(self):
        paths = self.get_section('paths')
        for path in paths.values():
            os.makedirs(os.path.join(self.base_dir, path), exist_ok=True)
        
        screenshot_dir = self.get('automation', 'screenshot_dir')
        if screenshot_dir:
            os.makedirs(os.path.join(self.base_dir, screenshot_dir), exist_ok=True)
        
        log_dir = self.get('logging', 'log_dir')
        if log_dir:
            os.makedirs(os.path.join(self.base_dir, log_dir), exist_ok=True)

_global_config = None

def get_config() -> Config:
    global _global_config
    if _global_config is None:
        _global_config = Config()
    return _global_config

def reload_config():
    global _global_config
    if _global_config:
        _global_config.reload()
