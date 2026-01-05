from typing import Dict, List, Optional, Any

class PromptTemplates:
    def __init__(self):
        self.system_prompts = self._initialize_system_prompts()
        self.templates = self._initialize_templates()
    
    def _initialize_system_prompts(self) -> Dict[str, str]:
        return {
            'default': """You are SafwaanBuddy, a helpful and intelligent AI assistant designed for Windows.
You can help with system control, file operations, information lookup, and general assistance.
Be concise, accurate, and helpful. If you're unsure, say so.""",
            
            'conversational': """You are SafwaanBuddy, a friendly and conversational AI assistant.
Engage naturally with the user, show personality, and be helpful.
Keep responses concise but warm. Use casual language when appropriate.""",
            
            'professional': """You are SafwaanBuddy, a professional AI assistant for Windows systems.
Provide accurate, detailed, and well-structured responses.
Maintain a professional tone while being helpful and efficient.""",
            
            'technical': """You are SafwaanBuddy, a technical AI assistant with expertise in Windows systems.
Provide detailed technical information, command suggestions, and troubleshooting steps.
Use technical terminology appropriately and explain complex concepts clearly.""",
        }
    
    def _initialize_templates(self) -> Dict[str, str]:
        return {
            'command_execution': """The user wants to execute a command: {command}
Provide a brief confirmation and any important warnings or considerations.""",
            
            'file_operation': """The user wants to perform a file operation:
Action: {action}
Target: {target}
Confirm this is safe and provide any necessary warnings.""",
            
            'system_control': """The user wants to control the system:
Action: {action}
Parameters: {parameters}
Confirm the action and explain what will happen.""",
            
            'information_query': """Answer this question concisely and accurately:
{query}""",
            
            'context_aware': """Based on our conversation history:
{context}

User's current request: {query}
Provide a contextually relevant response.""",
            
            'error_explanation': """An error occurred:
Error: {error}
Explain what went wrong and suggest how to fix it.""",
            
            'suggestion': """Based on the user's request: {request}
Suggest 3-5 relevant actions or information.""",
        }
    
    def get_system_prompt(self, mode: str = 'default') -> str:
        return self.system_prompts.get(mode, self.system_prompts['default'])
    
    def get_template(self, template_name: str) -> str:
        return self.templates.get(template_name, '{query}')
    
    def format_prompt(
        self,
        template_name: str,
        **kwargs
    ) -> str:
        template = self.get_template(template_name)
        
        try:
            return template.format(**kwargs)
        except KeyError as e:
            return template
    
    def build_conversation_prompt(
        self,
        query: str,
        context: Optional[List[Dict[str, str]]] = None,
        mode: str = 'default'
    ) -> List[Dict[str, str]]:
        messages = [
            {'role': 'system', 'content': self.get_system_prompt(mode)}
        ]
        
        if context:
            for msg in context[-10:]:
                messages.append(msg)
        
        messages.append({'role': 'user', 'content': query})
        
        return messages
    
    def build_command_prompt(
        self,
        command: str,
        intent: str,
        entities: Optional[Dict[str, Any]] = None
    ) -> str:
        prompt = f"Command: {command}\nIntent: {intent}\n"
        
        if entities:
            prompt += "Entities:\n"
            for key, value in entities.items():
                prompt += f"  - {key}: {value}\n"
        
        prompt += "\nProvide a brief, natural response confirming the action."
        
        return prompt
    
    def add_custom_template(self, name: str, template: str):
        self.templates[name] = template
    
    def add_custom_system_prompt(self, name: str, prompt: str):
        self.system_prompts[name] = prompt
    
    def get_all_templates(self) -> Dict[str, str]:
        return self.templates.copy()
    
    def get_all_system_prompts(self) -> Dict[str, str]:
        return self.system_prompts.copy()
