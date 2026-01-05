import os
from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod

class AIProvider(ABC):
    @abstractmethod
    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        pass

class OpenAIProvider(AIProvider):
    def __init__(self, api_key: Optional[str] = None, model: str = 'gpt-4'):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.model = model
        self._client = None
        
        if self.api_key:
            try:
                import openai
                self._client = openai.OpenAI(api_key=self.api_key)
            except ImportError:
                pass
    
    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        if not self._client:
            return "OpenAI client is not configured. Please set OPENAI_API_KEY."
        
        try:
            response = self._client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def is_available(self) -> bool:
        return self._client is not None and self.api_key is not None
    
    def set_model(self, model: str):
        self.model = model
    
    def get_available_models(self) -> List[str]:
        return [
            'gpt-4',
            'gpt-4-turbo-preview',
            'gpt-3.5-turbo',
            'gpt-3.5-turbo-16k'
        ]

class LocalLLMProvider(AIProvider):
    def __init__(self, model_path: Optional[str] = None):
        self.model_path = model_path
        self._model = None
        self._tokenizer = None
        
        if model_path and os.path.exists(model_path):
            self._load_model()
    
    def _load_model(self):
        try:
            import torch
            from transformers import AutoModelForCausalLM, AutoTokenizer
            
            self._tokenizer = AutoTokenizer.from_pretrained(self.model_path)
            self._model = AutoModelForCausalLM.from_pretrained(
                self.model_path,
                torch_dtype=torch.float16,
                device_map='auto'
            )
        except Exception:
            pass
    
    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        if not self._model or not self._tokenizer:
            return "Local LLM is not configured or loaded."
        
        try:
            conversation = self._format_messages(messages)
            
            inputs = self._tokenizer(conversation, return_tensors='pt').to(self._model.device)
            
            outputs = self._model.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=True,
                pad_token_id=self._tokenizer.eos_token_id
            )
            
            response = self._tokenizer.decode(outputs[0], skip_special_tokens=True)
            response = response[len(conversation):].strip()
            
            return response
        
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def _format_messages(self, messages: List[Dict[str, str]]) -> str:
        conversation = ""
        for msg in messages:
            role = msg['role']
            content = msg['content']
            
            if role == 'system':
                conversation += f"System: {content}\n\n"
            elif role == 'user':
                conversation += f"User: {content}\n\n"
            elif role == 'assistant':
                conversation += f"Assistant: {content}\n\n"
        
        conversation += "Assistant: "
        return conversation
    
    def is_available(self) -> bool:
        return self._model is not None and self._tokenizer is not None
    
    def load_model(self, model_path: str) -> bool:
        self.model_path = model_path
        self._load_model()
        return self.is_available()

class GoogleGeminiProvider(AIProvider):
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY')
        self._client = None
        
        if self.api_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self._client = genai.GenerativeModel('gemini-pro')
            except ImportError:
                pass
    
    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        if not self._client:
            return "Google Gemini client is not configured."
        
        try:
            conversation = self._format_messages(messages)
            
            response = self._client.generate_content(
                conversation,
                generation_config={
                    'temperature': temperature,
                    'max_output_tokens': max_tokens
                }
            )
            
            return response.text
        
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def _format_messages(self, messages: List[Dict[str, str]]) -> str:
        conversation = ""
        for msg in messages:
            role = msg['role']
            content = msg['content']
            
            if role == 'system':
                conversation += f"{content}\n\n"
            elif role == 'user':
                conversation += f"User: {content}\n"
            elif role == 'assistant':
                conversation += f"Assistant: {content}\n"
        
        return conversation
    
    def is_available(self) -> bool:
        return self._client is not None

def create_provider(
    provider_type: str = 'openai',
    **kwargs
) -> AIProvider:
    if provider_type.lower() == 'openai':
        return OpenAIProvider(**kwargs)
    elif provider_type.lower() == 'local':
        return LocalLLMProvider(**kwargs)
    elif provider_type.lower() == 'gemini':
        return GoogleGeminiProvider(**kwargs)
    else:
        raise ValueError(f"Unknown provider type: {provider_type}")
