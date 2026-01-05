import re
from typing import Dict, Any, Optional, List, Tuple
from enum import Enum

class IntentType(Enum):
    GREETING = 'greeting'
    FAREWELL = 'farewell'
    QUESTION = 'question'
    COMMAND = 'command'
    SYSTEM_CONTROL = 'system_control'
    FILE_OPERATION = 'file_operation'
    WEB_SEARCH = 'web_search'
    CALCULATION = 'calculation'
    REMINDER = 'reminder'
    NOTE = 'note'
    AUTOMATION = 'automation'
    INFORMATION = 'information'
    WEATHER = 'weather'
    TIME = 'time'
    UNKNOWN = 'unknown'

class Intent:
    def __init__(
        self,
        intent_type: IntentType,
        confidence: float,
        entities: Optional[Dict[str, Any]] = None,
        raw_text: str = ''
    ):
        self.type = intent_type
        self.confidence = confidence
        self.entities = entities or {}
        self.raw_text = raw_text
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': self.type.value,
            'confidence': self.confidence,
            'entities': self.entities,
            'raw_text': self.raw_text
        }

class IntentParser:
    def __init__(self):
        self._patterns = self._initialize_patterns()
    
    def _initialize_patterns(self) -> Dict[IntentType, List[Tuple[str, float]]]:
        return {
            IntentType.GREETING: [
                (r'\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b', 0.9),
                (r'\b(how are you|what\'s up|howdy)\b', 0.85),
            ],
            IntentType.FAREWELL: [
                (r'\b(bye|goodbye|see you|farewell|exit|quit)\b', 0.9),
                (r'\b(talk to you later|catch you later)\b', 0.85),
            ],
            IntentType.SYSTEM_CONTROL: [
                (r'\b(open|launch|start|run)\s+(\w+)', 0.9),
                (r'\b(close|kill|stop|terminate)\s+(\w+)', 0.9),
                (r'\b(shutdown|restart|reboot|sleep|hibernate)\b', 0.95),
                (r'\b(volume|brightness)\s+(up|down|set|to)\s*(\d+)?', 0.9),
            ],
            IntentType.FILE_OPERATION: [
                (r'\b(create|make|new)\s+(file|folder|directory)', 0.9),
                (r'\b(delete|remove)\s+(file|folder)', 0.9),
                (r'\b(copy|move|rename)\s+', 0.85),
                (r'\b(find|search|locate)\s+(file|folder)', 0.85),
            ],
            IntentType.WEB_SEARCH: [
                (r'\b(search|google|look up|find)\s+(.+)', 0.85),
                (r'\b(what is|who is|where is|when is)\s+(.+)', 0.8),
            ],
            IntentType.CALCULATION: [
                (r'\b(calculate|compute|what is)\s+(.+)', 0.85),
                (r'\b\d+\s*[\+\-\*\/]\s*\d+', 0.9),
            ],
            IntentType.REMINDER: [
                (r'\b(remind|reminder)\s+me\s+(.+)', 0.9),
                (r'\b(set|create)\s+(a\s+)?reminder', 0.9),
            ],
            IntentType.NOTE: [
                (r'\b(note|write|jot)\s+(.+)', 0.85),
                (r'\b(take|make)\s+(a\s+)?note', 0.85),
            ],
            IntentType.WEATHER: [
                (r'\b(weather|temperature|forecast)', 0.9),
                (r'\b(how\'s|what\'s)\s+the\s+weather', 0.9),
            ],
            IntentType.TIME: [
                (r'\b(what time|current time|what\'s the time)', 0.95),
                (r'\b(date|today|what day)', 0.9),
            ],
            IntentType.QUESTION: [
                (r'\b(what|who|where|when|why|how)\b', 0.7),
                (r'\?', 0.6),
            ],
        }
    
    def parse(self, text: str) -> Intent:
        text = text.strip().lower()
        
        if not text:
            return Intent(IntentType.UNKNOWN, 0.0, {}, text)
        
        best_intent = IntentType.UNKNOWN
        best_confidence = 0.0
        best_entities = {}
        
        for intent_type, patterns in self._patterns.items():
            for pattern, confidence in patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match and confidence > best_confidence:
                    best_intent = intent_type
                    best_confidence = confidence
                    best_entities = self._extract_entities(intent_type, match, text)
        
        if best_intent == IntentType.UNKNOWN:
            best_intent = IntentType.COMMAND
            best_confidence = 0.5
        
        return Intent(best_intent, best_confidence, best_entities, text)
    
    def _extract_entities(
        self,
        intent_type: IntentType,
        match: re.Match,
        text: str
    ) -> Dict[str, Any]:
        entities = {}
        
        if intent_type == IntentType.SYSTEM_CONTROL:
            if len(match.groups()) >= 2:
                entities['action'] = match.group(1)
                entities['target'] = match.group(2) if len(match.groups()) >= 2 else None
                if len(match.groups()) >= 3:
                    entities['value'] = match.group(3)
        
        elif intent_type == IntentType.WEB_SEARCH:
            if len(match.groups()) >= 1:
                entities['query'] = match.group(len(match.groups()))
        
        elif intent_type == IntentType.CALCULATION:
            if len(match.groups()) >= 1:
                entities['expression'] = match.group(len(match.groups()))
            else:
                entities['expression'] = text
        
        elif intent_type == IntentType.REMINDER:
            if len(match.groups()) >= 1:
                entities['message'] = match.group(len(match.groups()))
        
        elif intent_type == IntentType.NOTE:
            if len(match.groups()) >= 1:
                entities['content'] = match.group(len(match.groups()))
        
        elif intent_type == IntentType.FILE_OPERATION:
            if len(match.groups()) >= 2:
                entities['action'] = match.group(1)
                entities['object_type'] = match.group(2)
        
        return entities
    
    def add_custom_pattern(
        self,
        intent_type: IntentType,
        pattern: str,
        confidence: float = 0.8
    ):
        if intent_type not in self._patterns:
            self._patterns[intent_type] = []
        self._patterns[intent_type].append((pattern, confidence))
    
    def is_command(self, text: str) -> bool:
        intent = self.parse(text)
        return intent.type != IntentType.UNKNOWN and intent.confidence > 0.5
    
    def extract_keywords(self, text: str) -> List[str]:
        stop_words = {
            'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'should', 'could', 'may', 'might', 'must', 'can', 'to', 'of',
            'in', 'on', 'at', 'by', 'for', 'with', 'about', 'as', 'from'
        }
        
        words = re.findall(r'\b\w+\b', text.lower())
        keywords = [w for w in words if w not in stop_words and len(w) > 2]
        
        return keywords
