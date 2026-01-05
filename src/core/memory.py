import sqlite3
import json
import os
from typing import Optional, List, Dict, Any
from datetime import datetime
from pathlib import Path
from cryptography.fernet import Fernet

class MemoryManager:
    def __init__(self, db_path: str = 'safwaan_data/memory.db', encryption_enabled: bool = True):
        self.db_path = db_path
        self.encryption_enabled = encryption_enabled
        self._ensure_db_directory()
        self._init_encryption()
        self._init_database()
    
    def _ensure_db_directory(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
    
    def _init_encryption(self):
        key_file = Path(self.db_path).parent / '.encryption_key'
        
        if key_file.exists():
            with open(key_file, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(key)
            if os.name == 'nt':
                import ctypes
                FILE_ATTRIBUTE_HIDDEN = 0x02
                ctypes.windll.kernel32.SetFileAttributesW(str(key_file), FILE_ATTRIBUTE_HIDDEN)
        
        self._cipher = Fernet(key)
    
    def _init_database(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    user_input TEXT NOT NULL,
                    assistant_response TEXT NOT NULL,
                    context TEXT,
                    encrypted BOOLEAN DEFAULT 0
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user_preferences (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS entities (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    entity_type TEXT NOT NULL,
                    entity_name TEXT NOT NULL,
                    entity_data TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            ''')
            
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_conversations_timestamp 
                ON conversations(timestamp)
            ''')
            
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_entities_type 
                ON entities(entity_type)
            ''')
            
            conn.commit()
    
    def _encrypt_text(self, text: str) -> str:
        if not self.encryption_enabled:
            return text
        return self._cipher.encrypt(text.encode()).decode()
    
    def _decrypt_text(self, text: str) -> str:
        if not self.encryption_enabled:
            return text
        try:
            return self._cipher.decrypt(text.encode()).decode()
        except Exception:
            return text
    
    def add_conversation(
        self,
        user_input: str,
        assistant_response: str,
        context: Optional[Dict[str, Any]] = None
    ) -> int:
        timestamp = datetime.now().isoformat()
        
        encrypted_input = self._encrypt_text(user_input)
        encrypted_response = self._encrypt_text(assistant_response)
        encrypted_context = self._encrypt_text(json.dumps(context)) if context else None
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO conversations (timestamp, user_input, assistant_response, context, encrypted)
                VALUES (?, ?, ?, ?, ?)
            ''', (timestamp, encrypted_input, encrypted_response, encrypted_context, self.encryption_enabled))
            conn.commit()
            return cursor.lastrowid
    
    def get_conversations(
        self,
        limit: int = 10,
        offset: int = 0,
        decrypt: bool = True
    ) -> List[Dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, timestamp, user_input, assistant_response, context, encrypted
                FROM conversations
                ORDER BY timestamp DESC
                LIMIT ? OFFSET ?
            ''', (limit, offset))
            
            conversations = []
            for row in cursor.fetchall():
                conv = {
                    'id': row[0],
                    'timestamp': row[1],
                    'user_input': self._decrypt_text(row[2]) if decrypt and row[5] else row[2],
                    'assistant_response': self._decrypt_text(row[3]) if decrypt and row[5] else row[3],
                    'context': json.loads(self._decrypt_text(row[4])) if row[4] and decrypt and row[5] else json.loads(row[4]) if row[4] else None
                }
                conversations.append(conv)
            
            return conversations
    
    def search_conversations(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        conversations = self.get_conversations(limit=1000)
        results = []
        
        query_lower = query.lower()
        for conv in conversations:
            if query_lower in conv['user_input'].lower() or query_lower in conv['assistant_response'].lower():
                results.append(conv)
                if len(results) >= limit:
                    break
        
        return results
    
    def get_context_window(self, window_size: int = 10) -> List[Dict[str, Any]]:
        return self.get_conversations(limit=window_size)
    
    def set_preference(self, key: str, value: Any):
        timestamp = datetime.now().isoformat()
        value_str = json.dumps(value)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO user_preferences (key, value, updated_at)
                VALUES (?, ?, ?)
            ''', (key, value_str, timestamp))
            conn.commit()
    
    def get_preference(self, key: str, default: Any = None) -> Any:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT value FROM user_preferences WHERE key = ?', (key,))
            row = cursor.fetchone()
            
            if row:
                return json.loads(row[0])
            return default
    
    def add_entity(
        self,
        entity_type: str,
        entity_name: str,
        entity_data: Dict[str, Any]
    ) -> int:
        timestamp = datetime.now().isoformat()
        data_str = json.dumps(entity_data)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO entities (entity_type, entity_name, entity_data, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (entity_type, entity_name, data_str, timestamp, timestamp))
            conn.commit()
            return cursor.lastrowid
    
    def get_entities(self, entity_type: Optional[str] = None) -> List[Dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            if entity_type:
                cursor.execute('''
                    SELECT id, entity_type, entity_name, entity_data, created_at, updated_at
                    FROM entities
                    WHERE entity_type = ?
                    ORDER BY updated_at DESC
                ''', (entity_type,))
            else:
                cursor.execute('''
                    SELECT id, entity_type, entity_name, entity_data, created_at, updated_at
                    FROM entities
                    ORDER BY updated_at DESC
                ''')
            
            entities = []
            for row in cursor.fetchall():
                entity = {
                    'id': row[0],
                    'type': row[1],
                    'name': row[2],
                    'data': json.loads(row[3]),
                    'created_at': row[4],
                    'updated_at': row[5]
                }
                entities.append(entity)
            
            return entities
    
    def update_entity(self, entity_id: int, entity_data: Dict[str, Any]):
        timestamp = datetime.now().isoformat()
        data_str = json.dumps(entity_data)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE entities
                SET entity_data = ?, updated_at = ?
                WHERE id = ?
            ''', (data_str, timestamp, entity_id))
            conn.commit()
    
    def delete_entity(self, entity_id: int):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM entities WHERE id = ?', (entity_id,))
            conn.commit()
    
    def clear_conversations(self, older_than_days: Optional[int] = None):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            if older_than_days:
                from datetime import timedelta
                cutoff_date = (datetime.now() - timedelta(days=older_than_days)).isoformat()
                cursor.execute('DELETE FROM conversations WHERE timestamp < ?', (cutoff_date,))
            else:
                cursor.execute('DELETE FROM conversations')
            
            conn.commit()
    
    def get_stats(self) -> Dict[str, Any]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('SELECT COUNT(*) FROM conversations')
            conversation_count = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) FROM entities')
            entity_count = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) FROM user_preferences')
            preference_count = cursor.fetchone()[0]
            
            return {
                'conversations': conversation_count,
                'entities': entity_count,
                'preferences': preference_count,
                'encryption_enabled': self.encryption_enabled
            }
