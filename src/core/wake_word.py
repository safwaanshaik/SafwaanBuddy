import threading
import time
from typing import Callable, Optional, List
import speech_recognition as sr

class WakeWordDetector:
    def __init__(
        self,
        wake_word: str = 'hey buddy',
        energy_threshold: int = 4000,
        dynamic_energy: bool = True
    ):
        self.wake_word = wake_word.lower()
        self.energy_threshold = energy_threshold
        self.dynamic_energy = dynamic_energy
        
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = energy_threshold
        self.recognizer.dynamic_energy_threshold = dynamic_energy
        
        self._listening = False
        self._listen_thread: Optional[threading.Thread] = None
        self._callbacks: List[Callable] = []
        self._microphone: Optional[sr.Microphone] = None
    
    def add_callback(self, callback: Callable):
        if callback not in self._callbacks:
            self._callbacks.append(callback)
    
    def remove_callback(self, callback: Callable):
        if callback in self._callbacks:
            self._callbacks.remove(callback)
    
    def start(self):
        if self._listening:
            return
        
        self._listening = True
        self._listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self._listen_thread.start()
    
    def stop(self):
        self._listening = False
        if self._listen_thread:
            self._listen_thread.join(timeout=2)
    
    def is_listening(self) -> bool:
        return self._listening
    
    def _listen_loop(self):
        self._microphone = sr.Microphone()
        
        with self._microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        while self._listening:
            try:
                with self._microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                
                try:
                    text = self.recognizer.recognize_google(audio).lower()
                    
                    if self._contains_wake_word(text):
                        self._trigger_callbacks()
                
                except sr.UnknownValueError:
                    pass
                except sr.RequestError:
                    time.sleep(1)
            
            except sr.WaitTimeoutError:
                continue
            except Exception:
                time.sleep(0.5)
    
    def _contains_wake_word(self, text: str) -> bool:
        text = text.lower().strip()
        wake_words = self.wake_word.split('|')
        
        for wake_word in wake_words:
            wake_word = wake_word.strip()
            if wake_word in text:
                return True
        
        return False
    
    def _trigger_callbacks(self):
        for callback in self._callbacks:
            try:
                callback()
            except Exception:
                pass
    
    def set_wake_word(self, wake_word: str):
        self.wake_word = wake_word.lower()
    
    def get_wake_word(self) -> str:
        return self.wake_word
    
    def test_microphone(self) -> bool:
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=3)
                self.recognizer.recognize_google(audio)
            return True
        except Exception:
            return False
