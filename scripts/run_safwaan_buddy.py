import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from PyQt6.QtWidgets import QApplication
from src.config import get_config
from src.utils.logger import setup_logger
from src.gui.main_window import MainWindow
from src.core import (
    MemoryManager, WakeWordDetector, SpeechEngine,
    IntentParser, PluginLoader, AutomationEngine,
    NaturalSpeechGenerator, SystemController
)
from src.ai import PromptTemplates, create_provider, ResponseShaper
from src.utils import SystemMonitor, AlertManager

class SafwaanBuddy:
    def __init__(self):
        self.config = get_config()
        self.config.ensure_directories()
        
        log_config = self.config.get_section('logging')
        self.logger = setup_logger(
            name='SafwaanBuddy',
            log_dir=log_config.get('log_dir', 'logs'),
            level=log_config.get('level', 'INFO')
        )
        
        self.logger.info("Initializing SafwaanBuddy...")
        
        self._init_components()
    
    def _init_components(self):
        memory_config = self.config.get_section('memory')
        self.memory = MemoryManager(
            db_path=memory_config.get('database_path', 'safwaan_data/memory.db'),
            encryption_enabled=memory_config.get('encryption_enabled', True)
        )
        
        voice_config = self.config.get_section('voice')
        self.speech_engine = SpeechEngine(
            recognition_engine=voice_config.get('recognition_engine', 'google'),
            tts_engine=voice_config.get('tts_engine', 'pyttsx3'),
            rate=voice_config.get('voice_rate', 150),
            volume=voice_config.get('voice_volume', 0.9)
        )
        
        self.wake_word_detector = WakeWordDetector(
            wake_word=voice_config.get('wake_word', 'hey buddy')
        )
        
        self.intent_parser = IntentParser()
        
        plugin_config = self.config.get_section('plugins')
        self.plugin_loader = PluginLoader(
            plugin_dirs=plugin_config.get('plugin_dirs', ['src/plugins'])
        )
        if plugin_config.get('auto_load', True):
            self.plugin_loader.load_all_plugins()
            self.logger.info(f"Loaded plugins: {self.plugin_loader.get_loaded_plugins()}")
        
        automation_config = self.config.get_section('automation')
        self.automation = AutomationEngine(
            screenshot_dir=automation_config.get('screenshot_dir', 'safwaan_data/screenshots')
        )
        
        self.natural_speech = NaturalSpeechGenerator()
        self.system_controller = SystemController()
        
        ai_config = self.config.get_section('ai')
        self.prompt_templates = PromptTemplates()
        self.ai_provider = create_provider(
            provider_type=ai_config.get('provider', 'openai'),
            api_key=ai_config.get('api_key'),
            model=ai_config.get('model', 'gpt-4')
        )
        
        self.response_shaper = ResponseShaper(
            language=self.config.get('app', 'language', 'en')
        )
        
        self.alert_manager = AlertManager()
        
        system_config = self.config.get_section('system')
        if system_config.get('monitoring_enabled', True):
            self.system_monitor = SystemMonitor(
                interval=system_config.get('monitoring_interval', 60)
            )
            self.system_monitor.start()
            self.logger.info("System monitoring started")
        
        self.logger.info("All components initialized successfully")
    
    def handle_command(self, command: str) -> str:
        self.logger.info(f"Processing command: {command}")
        
        intent = self.intent_parser.parse(command)
        self.logger.info(f"Parsed intent: {intent.type.value} (confidence: {intent.confidence})")
        
        plugin_name = self.plugin_loader.find_plugin_by_command(command.split()[0])
        if plugin_name:
            try:
                result = self.plugin_loader.execute_plugin(plugin_name, command)
                response = str(result)
            except Exception as e:
                response = f"Plugin error: {str(e)}"
        else:
            if self.ai_provider.is_available():
                context = self.memory.get_context_window(5)
                messages = self.prompt_templates.build_conversation_prompt(
                    command,
                    context=[{'role': 'user', 'content': c['user_input']} for c in context]
                )
                response = self.ai_provider.generate_response(messages)
            else:
                response = self.natural_speech.generate('clarification')
        
        response = self.response_shaper.shape_response(response)
        
        self.memory.add_conversation(command, response)
        
        return response
    
    def run_gui(self):
        app = QApplication(sys.argv)
        window = MainWindow(self.config)
        
        window.chat_tab.message_sent.connect(self.handle_message)
        
        sys.exit(app.exec())
    
    def handle_message(self, message: str):
        response = self.handle_command(message)
        
        if hasattr(self, 'gui_window'):
            self.gui_window.chat_tab.add_assistant_message(response)
        
        self.speech_engine.speak(response)

def main():
    try:
        buddy = SafwaanBuddy()
        buddy.run_gui()
    except Exception as e:
        print(f"Error starting SafwaanBuddy: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
