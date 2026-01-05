import json
import os
from datetime import datetime, timedelta
from typing import Any, List, Dict
from ..core.plugin_loader import Plugin

class RemindersPlugin(Plugin):
    name = "Reminders Plugin"
    version = "1.0.0"
    description = "Create and manage reminders"
    author = "SafwaanBuddy Team"
    
    def __init__(self):
        super().__init__()
        self.reminders_dir = 'safwaan_data/reminders'
        os.makedirs(self.reminders_dir, exist_ok=True)
        self.reminders_file = os.path.join(self.reminders_dir, 'reminders.json')
        self.reminders = self._load_reminders()
    
    def _load_reminders(self) -> List[Dict[str, Any]]:
        if os.path.exists(self.reminders_file):
            with open(self.reminders_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _save_reminders(self):
        with open(self.reminders_file, 'w', encoding='utf-8') as f:
            json.dump(self.reminders, f, indent=2)
    
    def execute(self, action: str, *args, **kwargs) -> Any:
        if action == 'create':
            return self.create_reminder(kwargs.get('message', ''), kwargs.get('time'))
        elif action == 'list':
            return self.list_reminders()
        elif action == 'delete':
            return self.delete_reminder(kwargs.get('reminder_id'))
        else:
            return "Unknown action"
    
    def create_reminder(self, message: str, time: str) -> Dict[str, Any]:
        reminder = {
            'id': len(self.reminders) + 1,
            'message': message,
            'time': time,
            'created_at': datetime.now().isoformat(),
            'active': True
        }
        self.reminders.append(reminder)
        self._save_reminders()
        return reminder
    
    def list_reminders(self) -> List[Dict[str, Any]]:
        return [r for r in self.reminders if r['active']]
    
    def delete_reminder(self, reminder_id: int) -> bool:
        for reminder in self.reminders:
            if reminder['id'] == reminder_id:
                reminder['active'] = False
        self._save_reminders()
        return True
    
    def get_commands(self) -> List[str]:
        return ['remind', 'reminder', 'set reminder']
