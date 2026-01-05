from typing import Optional, Dict, Any, List
import random
import re

class ResponseShaper:
    def __init__(self, language: str = 'en', emotion: str = 'neutral'):
        self.language = language
        self.emotion = emotion
        self._emotion_modifiers = self._initialize_emotion_modifiers()
        self._language_patterns = self._initialize_language_patterns()
    
    def _initialize_emotion_modifiers(self) -> Dict[str, Dict[str, Any]]:
        return {
            'happy': {
                'prefixes': ['Great!', 'Awesome!', 'Excellent!', 'Wonderful!'],
                'suffixes': ['😊', '!', ' Glad I could help!'],
                'tone': 'enthusiastic'
            },
            'neutral': {
                'prefixes': [],
                'suffixes': ['.', ''],
                'tone': 'professional'
            },
            'sad': {
                'prefixes': ['Unfortunately,', 'I\'m sorry,', 'Sadly,'],
                'suffixes': ['.', ' I apologize for the inconvenience.'],
                'tone': 'apologetic'
            },
            'excited': {
                'prefixes': ['Wow!', 'Amazing!', 'Incredible!'],
                'suffixes': ['!!', '! 🎉', '!'],
                'tone': 'energetic'
            },
            'concerned': {
                'prefixes': ['Hmm,', 'I notice that', 'It seems'],
                'suffixes': ['. Please be careful.', '. Let me know if you need help.'],
                'tone': 'cautious'
            }
        }
    
    def _initialize_language_patterns(self) -> Dict[str, Dict[str, str]]:
        return {
            'en': {
                'greeting': 'Hello',
                'farewell': 'Goodbye',
                'thanks': 'You\'re welcome',
                'error': 'An error occurred',
                'success': 'Task completed successfully'
            },
            'es': {
                'greeting': 'Hola',
                'farewell': 'Adiós',
                'thanks': 'De nada',
                'error': 'Ocurrió un error',
                'success': 'Tarea completada exitosamente'
            },
            'fr': {
                'greeting': 'Bonjour',
                'farewell': 'Au revoir',
                'thanks': 'De rien',
                'error': 'Une erreur s\'est produite',
                'success': 'Tâche terminée avec succès'
            },
            'de': {
                'greeting': 'Hallo',
                'farewell': 'Auf Wiedersehen',
                'thanks': 'Bitte schön',
                'error': 'Ein Fehler ist aufgetreten',
                'success': 'Aufgabe erfolgreich abgeschlossen'
            }
        }
    
    def shape_response(
        self,
        text: str,
        emotion: Optional[str] = None,
        language: Optional[str] = None
    ) -> str:
        emotion = emotion or self.emotion
        language = language or self.language
        
        if emotion in self._emotion_modifiers:
            text = self._apply_emotion(text, emotion)
        
        if language != 'en' and language in self._language_patterns:
            text = self._apply_language(text, language)
        
        text = self._clean_response(text)
        
        return text
    
    def _apply_emotion(self, text: str, emotion: str) -> str:
        modifiers = self._emotion_modifiers[emotion]
        
        if modifiers['prefixes'] and random.random() > 0.5:
            prefix = random.choice(modifiers['prefixes'])
            text = f"{prefix} {text}"
        
        if modifiers['suffixes']:
            text = text.rstrip('.!?')
            suffix = random.choice(modifiers['suffixes'])
            text = f"{text}{suffix}"
        
        return text
    
    def _apply_language(self, text: str, language: str) -> str:
        patterns = self._language_patterns[language]
        en_patterns = self._language_patterns['en']
        
        for key, en_phrase in en_patterns.items():
            translated = patterns.get(key, en_phrase)
            text = text.replace(en_phrase, translated)
        
        return text
    
    def _clean_response(self, text: str) -> str:
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        
        text = re.sub(r'([.!?])\1+', r'\1', text)
        
        text = re.sub(r'\s+([.!?,;:])', r'\1', text)
        
        return text
    
    def add_personality(self, text: str, personality: str = 'professional') -> str:
        if personality == 'casual':
            text = self._make_casual(text)
        elif personality == 'formal':
            text = self._make_formal(text)
        elif personality == 'friendly':
            text = self._make_friendly(text)
        
        return text
    
    def _make_casual(self, text: str) -> str:
        replacements = {
            'Hello': 'Hey',
            'Goodbye': 'See ya',
            'I am': 'I\'m',
            'cannot': 'can\'t',
            'will not': 'won\'t',
            'do not': 'don\'t'
        }
        
        for formal, casual in replacements.items():
            text = text.replace(formal, casual)
        
        return text
    
    def _make_formal(self, text: str) -> str:
        replacements = {
            'Hey': 'Hello',
            'See ya': 'Goodbye',
            'I\'m': 'I am',
            'can\'t': 'cannot',
            'won\'t': 'will not',
            'don\'t': 'do not'
        }
        
        for casual, formal in replacements.items():
            text = text.replace(casual, formal)
        
        return text
    
    def _make_friendly(self, text: str) -> str:
        friendly_additions = [
            'friend',
            'buddy',
            'pal'
        ]
        
        if random.random() > 0.7:
            addition = random.choice(friendly_additions)
            text = f"{text} Hope that helps, {addition}!"
        
        return text
    
    def format_list_response(
        self,
        items: List[str],
        title: Optional[str] = None,
        numbered: bool = True
    ) -> str:
        if not items:
            return "No items to display."
        
        response = ""
        
        if title:
            response += f"{title}:\n"
        
        for i, item in enumerate(items, 1):
            if numbered:
                response += f"{i}. {item}\n"
            else:
                response += f"• {item}\n"
        
        return response.strip()
    
    def format_dict_response(
        self,
        data: Dict[str, Any],
        title: Optional[str] = None
    ) -> str:
        response = ""
        
        if title:
            response += f"{title}:\n"
        
        for key, value in data.items():
            key_formatted = key.replace('_', ' ').title()
            response += f"{key_formatted}: {value}\n"
        
        return response.strip()
    
    def set_emotion(self, emotion: str):
        if emotion in self._emotion_modifiers:
            self.emotion = emotion
    
    def set_language(self, language: str):
        if language in self._language_patterns:
            self.language = language
    
    def get_supported_emotions(self) -> List[str]:
        return list(self._emotion_modifiers.keys())
    
    def get_supported_languages(self) -> List[str]:
        return list(self._language_patterns.keys())
    
    def add_emotion_modifier(
        self,
        emotion: str,
        prefixes: List[str],
        suffixes: List[str],
        tone: str
    ):
        self._emotion_modifiers[emotion] = {
            'prefixes': prefixes,
            'suffixes': suffixes,
            'tone': tone
        }
    
    def add_language_patterns(self, language: str, patterns: Dict[str, str]):
        self._language_patterns[language] = patterns
