import speech_recognition as sr
import pyttsx3
import threading
from typing import Optional, Callable
from queue import Queue
import time

class SpeechEngine:
    def __init__(
        self,
        recognition_engine: str = 'google',
        tts_engine: str = 'pyttsx3',
        rate: int = 150,
        volume: float = 0.9,
        voice_id: Optional[str] = None
    ):
        self.recognition_engine = recognition_engine
        self.tts_engine = tts_engine
        
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        
        self._init_tts(rate, volume, voice_id)
        
        self._tts_queue = Queue()
        self._tts_thread = threading.Thread(target=self._tts_worker, daemon=True)
        self._tts_thread.start()
        self._speaking = False
    
    def _init_tts(self, rate: int, volume: float, voice_id: Optional[str]):
        self.tts = pyttsx3.init()
        self.tts.setProperty('rate', rate)
        self.tts.setProperty('volume', volume)
        
        if voice_id:
            self.tts.setProperty('voice', voice_id)
        
        self._tts_lock = threading.Lock()
    
    def listen(
        self,
        timeout: int = 5,
        phrase_time_limit: int = 10,
        language: str = 'en-US'
    ) -> Optional[str]:
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
            
            text = self._recognize_audio(audio, language)
            return text
        
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except Exception:
            return None
    
    def _recognize_audio(self, audio: sr.AudioData, language: str) -> Optional[str]:
        if self.recognition_engine == 'google':
            return self.recognizer.recognize_google(audio, language=language)
        elif self.recognition_engine == 'sphinx':
            return self.recognizer.recognize_sphinx(audio)
        else:
            return self.recognizer.recognize_google(audio, language=language)
    
    def speak(self, text: str, blocking: bool = False):
        if blocking:
            self._speak_sync(text)
        else:
            self._tts_queue.put(text)
    
    def _speak_sync(self, text: str):
        with self._tts_lock:
            self._speaking = True
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except Exception:
                pass
            finally:
                self._speaking = False
    
    def _tts_worker(self):
        while True:
            try:
                text = self._tts_queue.get()
                if text is None:
                    break
                self._speak_sync(text)
            except Exception:
                pass
    
    def is_speaking(self) -> bool:
        return self._speaking or not self._tts_queue.empty()
    
    def stop_speaking(self):
        while not self._tts_queue.empty():
            try:
                self._tts_queue.get_nowait()
            except:
                break
        
        with self._tts_lock:
            try:
                self.tts.stop()
            except:
                pass
    
    def set_rate(self, rate: int):
        with self._tts_lock:
            self.tts.setProperty('rate', rate)
    
    def set_volume(self, volume: float):
        with self._tts_lock:
            self.tts.setProperty('volume', volume)
    
    def set_voice(self, voice_id: str):
        with self._tts_lock:
            self.tts.setProperty('voice', voice_id)
    
    def get_voices(self) -> list:
        with self._tts_lock:
            return self.tts.getProperty('voices')
    
    def get_voice_info(self) -> dict:
        with self._tts_lock:
            voices = self.tts.getProperty('voices')
            current_voice = self.tts.getProperty('voice')
            
            voice_list = []
            for voice in voices:
                voice_list.append({
                    'id': voice.id,
                    'name': voice.name,
                    'languages': voice.languages,
                    'gender': voice.gender,
                    'current': voice.id == current_voice
                })
            
            return {
                'voices': voice_list,
                'current_voice': current_voice,
                'rate': self.tts.getProperty('rate'),
                'volume': self.tts.getProperty('volume')
            }
    
    def test_speech_recognition(self, timeout: int = 5) -> tuple[bool, Optional[str]]:
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=5)
                text = self._recognize_audio(audio, 'en-US')
                return True, text
        except sr.WaitTimeoutError:
            return False, "Timeout - no speech detected"
        except sr.UnknownValueError:
            return False, "Could not understand audio"
        except Exception as e:
            return False, str(e)
    
    def test_tts(self, text: str = "Hello, I am SafwaanBuddy"):
        try:
            self.speak(text, blocking=True)
            return True
        except Exception:
            return False
    
    def cleanup(self):
        self._tts_queue.put(None)
        self._tts_thread.join(timeout=2)
        try:
            self.tts.stop()
        except:
            pass
