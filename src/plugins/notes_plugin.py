import os
import json
from datetime import datetime
from typing import Dict, Any, List
from ..core.plugin_loader import Plugin

class NotesPlugin(Plugin):
    name = "Notes Plugin"
    version = "1.0.0"
    description = "Create, manage, and search notes"
    author = "SafwaanBuddy Team"
    
    def __init__(self):
        super().__init__()
        self.notes_dir = 'safwaan_data/notes'
        os.makedirs(self.notes_dir, exist_ok=True)
        self.notes_file = os.path.join(self.notes_dir, 'notes.json')
        self.notes = self._load_notes()
    
    def _load_notes(self) -> List[Dict[str, Any]]:
        if os.path.exists(self.notes_file):
            with open(self.notes_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _save_notes(self):
        with open(self.notes_file, 'w', encoding='utf-8') as f:
            json.dump(self.notes, f, indent=2, ensure_ascii=False)
    
    def execute(self, action: str, *args, **kwargs) -> Any:
        if action == 'create':
            return self.create_note(kwargs.get('title', ''), kwargs.get('content', ''))
        elif action == 'list':
            return self.list_notes()
        elif action == 'search':
            return self.search_notes(kwargs.get('query', ''))
        elif action == 'delete':
            return self.delete_note(kwargs.get('note_id'))
        else:
            return "Unknown action"
    
    def create_note(self, title: str, content: str) -> Dict[str, Any]:
        note = {
            'id': len(self.notes) + 1,
            'title': title,
            'content': content,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        self.notes.append(note)
        self._save_notes()
        return note
    
    def list_notes(self) -> List[Dict[str, Any]]:
        return self.notes
    
    def search_notes(self, query: str) -> List[Dict[str, Any]]:
        query_lower = query.lower()
        return [
            note for note in self.notes
            if query_lower in note['title'].lower() or query_lower in note['content'].lower()
        ]
    
    def delete_note(self, note_id: int) -> bool:
        self.notes = [note for note in self.notes if note['id'] != note_id]
        self._save_notes()
        return True
    
    def get_commands(self) -> List[str]:
        return ['note', 'create note', 'list notes', 'search notes']
