import random
from typing import List, Dict, Any, Optional
from datetime import datetime

class NaturalSpeechGenerator:
    def __init__(self, personality: str = 'professional'):
        self.personality = personality
        self._templates = self._initialize_templates()
    
    def _initialize_templates(self) -> Dict[str, List[str]]:
        return {
            'greeting': [
                "Hello! How can I help you today?",
                "Hi there! What can I do for you?",
                "Good {time_of_day}! How may I assist you?",
                "Hey! I'm ready to help.",
            ],
            'farewell': [
                "Goodbye! Have a great day!",
                "See you later! Take care.",
                "Farewell! Let me know if you need anything else.",
                "Bye! It was nice talking to you.",
            ],
            'acknowledge': [
                "Got it!",
                "Understood.",
                "Sure thing!",
                "Alright, on it.",
                "Will do!",
            ],
            'error': [
                "I'm sorry, I couldn't do that.",
                "Oops, something went wrong.",
                "I encountered an error while trying to do that.",
                "Unfortunately, I wasn't able to complete that task.",
            ],
            'clarification': [
                "Could you please clarify that?",
                "I'm not sure I understand. Could you rephrase?",
                "Can you provide more details?",
                "I didn't quite catch that. Could you say it again?",
            ],
            'success': [
                "Done!",
                "Task completed successfully!",
                "All set!",
                "Finished!",
                "That's done for you.",
            ],
            'thinking': [
                "Let me think about that...",
                "Give me a moment...",
                "Processing your request...",
                "Working on it...",
                "Just a second...",
            ],
            'no_results': [
                "I couldn't find anything.",
                "No results found.",
                "I didn't find what you're looking for.",
                "Nothing came up for that search.",
            ],
        }
    
    def generate(self, template_type: str, context: Optional[Dict[str, Any]] = None) -> str:
        if template_type not in self._templates:
            return "I understand."
        
        templates = self._templates[template_type]
        chosen = random.choice(templates)
        
        if context:
            chosen = self._apply_context(chosen, context)
        
        return chosen
    
    def _apply_context(self, text: str, context: Dict[str, Any]) -> str:
        if '{time_of_day}' in text:
            hour = datetime.now().hour
            if hour < 12:
                time_of_day = "morning"
            elif hour < 18:
                time_of_day = "afternoon"
            else:
                time_of_day = "evening"
            text = text.replace('{time_of_day}', time_of_day)
        
        for key, value in context.items():
            placeholder = '{' + key + '}'
            if placeholder in text:
                text = text.replace(placeholder, str(value))
        
        return text
    
    def greeting(self, name: Optional[str] = None) -> str:
        context = {}
        if name:
            greetings = [
                f"Hello {name}! How can I help you today?",
                f"Hi {name}! What can I do for you?",
                f"Hey {name}! Ready to assist.",
            ]
            return random.choice(greetings)
        return self.generate('greeting', context)
    
    def farewell(self, name: Optional[str] = None) -> str:
        if name:
            farewells = [
                f"Goodbye {name}! Have a great day!",
                f"See you later {name}!",
                f"Take care {name}!",
            ]
            return random.choice(farewells)
        return self.generate('farewell')
    
    def acknowledge(self) -> str:
        return self.generate('acknowledge')
    
    def error(self, error_message: Optional[str] = None) -> str:
        base = self.generate('error')
        if error_message:
            return f"{base} Error: {error_message}"
        return base
    
    def clarification(self) -> str:
        return self.generate('clarification')
    
    def success(self, action: Optional[str] = None) -> str:
        if action:
            return f"Successfully {action}!"
        return self.generate('success')
    
    def thinking(self) -> str:
        return self.generate('thinking')
    
    def format_list(self, items: List[str], prefix: str = "Here's what I found:") -> str:
        if not items:
            return self.generate('no_results')
        
        if len(items) == 1:
            return f"{prefix} {items[0]}"
        
        formatted = f"{prefix}\n"
        for i, item in enumerate(items, 1):
            formatted += f"{i}. {item}\n"
        
        return formatted.strip()
    
    def format_result(self, result: Any, action: str = "completed") -> str:
        if isinstance(result, bool):
            if result:
                return self.success(action)
            else:
                return self.error()
        elif isinstance(result, str):
            return result
        elif isinstance(result, (list, tuple)):
            return self.format_list(list(result))
        elif isinstance(result, dict):
            items = [f"{k}: {v}" for k, v in result.items()]
            return self.format_list(items)
        else:
            return str(result)
    
    def add_emotion(self, text: str, emotion: str = 'neutral') -> str:
        emotion_markers = {
            'happy': ['!', ' 😊', ' Great!'],
            'excited': ['!!', ' Awesome!', ' Amazing!'],
            'sad': [' Unfortunately,', ' Sadly,'],
            'neutral': ['.', ''],
        }
        
        markers = emotion_markers.get(emotion, emotion_markers['neutral'])
        marker = random.choice(markers)
        
        if marker.startswith(' '):
            return text + marker
        else:
            return text.rstrip('.!?') + marker
    
    def conversational_response(self, intent: str, result: Any) -> str:
        responses = {
            'greeting': self.greeting(),
            'farewell': self.farewell(),
            'success': self.success(),
            'error': self.error(),
        }
        
        if intent in responses:
            return responses[intent]
        
        return self.format_result(result)
    
    def set_personality(self, personality: str):
        self.personality = personality
        
        if personality == 'casual':
            self._templates['greeting'].extend([
                "What's up!",
                "Yo! How can I help?",
                "Hey hey! Ready when you are.",
            ])
        elif personality == 'formal':
            self._templates['greeting'] = [
                "Good day. How may I be of assistance?",
                "Greetings. What can I help you with?",
                "Hello. I am at your service.",
            ]
