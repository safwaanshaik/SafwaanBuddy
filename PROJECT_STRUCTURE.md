# SafwaanBuddy Project Structure

## Overview
SafwaanBuddy is a complete Windows AI voice assistant with modular architecture, PyQt6 GUI, and comprehensive automation capabilities.

## Directory Structure

```
SafwaanBuddy/
│
├── src/                          # Source code
│   ├── config.py                 # Configuration management
│   │
│   ├── core/                     # Core engine modules
│   │   ├── __init__.py
│   │   ├── memory.py             # Encrypted SQLite memory
│   │   ├── wake_word.py          # Wake word detection
│   │   ├── speech_engine.py      # STT/TTS pipelines
│   │   ├── intent_parser.py      # Intent parsing engine
│   │   ├── plugin_loader.py      # Dynamic plugin system
│   │   ├── automation.py         # UI automation engine
│   │   ├── natural_speech.py     # Natural language generation
│   │   └── system_control.py     # System control services
│   │
│   ├── ai/                       # AI integration
│   │   ├── __init__.py
│   │   ├── prompts.py            # Prompt templates
│   │   ├── providers.py          # AI provider abstractions
│   │   └── response_shaper.py    # Response customization
│   │
│   ├── gui/                      # PyQt6 interface
│   │   ├── __init__.py
│   │   ├── main_window.py        # Main window
│   │   ├── chat_tab.py           # Chat interface
│   │   ├── screen_control_tab.py # Screen control
│   │   ├── web_automation_tab.py # Web automation
│   │   ├── system_dashboard_tab.py # System monitoring
│   │   └── styles.py             # UI themes
│   │
│   ├── plugins/                  # Extensible plugins
│   │   ├── __init__.py
│   │   ├── notes_plugin.py       # Note-taking
│   │   ├── calculator_plugin.py  # Calculator
│   │   ├── file_ops_plugin.py    # File operations
│   │   ├── reminders_plugin.py   # Reminders
│   │   ├── clipboard_plugin.py   # Clipboard management
│   │   ├── automation_plugin.py  # Automation workflows
│   │   └── system_ops_plugin.py  # System operations
│   │
│   └── utils/                    # Utilities
│       ├── __init__.py
│       ├── logger.py             # Logging system
│       ├── helpers.py            # Helper functions
│       ├── monitoring.py         # System monitoring
│       └── alerts.py             # Alert management
│
├── scripts/                      # Deployment scripts
│   ├── auto_installer.py         # Automated installer
│   ├── build.py                  # Build executable
│   └── run_safwaan_buddy.py      # Application runner
│
├── safwaan_data/                 # Application data (created at runtime)
│   ├── memory.db                 # Encrypted memory database
│   ├── notes/                    # User notes
│   ├── reminders/                # Reminders
│   └── screenshots/              # Screenshots
│
├── logs/                         # Application logs (created at runtime)
│
├── requirements.txt              # Python dependencies
├── setup.py                      # Setup configuration
├── .gitignore                    # Git ignore rules
├── README.md                     # Main documentation
└── PROJECT_STRUCTURE.md          # This file

```

## Key Features

### Core Capabilities
- **Voice Control**: Wake-word detection, STT/TTS pipelines
- **AI Integration**: OpenAI, Google Gemini, Local LLM support
- **Memory Management**: Encrypted SQLite with conversation history
- **Intent Parsing**: Natural language understanding
- **Plugin System**: Dynamic, extensible architecture

### GUI Features
- **Chat Interface**: Conversational AI interaction
- **Screen Control**: Screenshot, recording, UI automation
- **Web Automation**: Browser control and scraping
- **System Dashboard**: Real-time system monitoring

### Automation
- **UI Automation**: PyAutoGUI-based control
- **Screen Capture**: Screenshots and recordings
- **File Operations**: Create, delete, copy, move files
- **System Control**: Volume, shutdown, process management

### Plugins
- **Notes**: Create and manage notes
- **Calculator**: Mathematical calculations
- **File Operations**: Advanced file management
- **Reminders**: Time-based reminders
- **Clipboard**: Clipboard operations
- **Automation**: Custom workflow creation
- **System Ops**: System information and operations

## Technology Stack

### Core Technologies
- **Python**: 3.9+
- **PyQt6**: GUI framework
- **SpeechRecognition**: Voice input
- **pyttsx3**: Text-to-speech
- **psutil**: System monitoring
- **pyautogui**: UI automation

### AI & ML
- **OpenAI**: GPT models
- **Google Generative AI**: Gemini
- **Transformers**: Local LLM support

### Storage & Security
- **SQLite**: Database
- **cryptography**: Encryption
- **python-dotenv**: Configuration

### Automation & Vision
- **OpenCV**: Computer vision
- **pytesseract**: OCR
- **selenium**: Web automation
- **watchdog**: File system monitoring

## Configuration

### Environment Variables
Create a `.env` file with:
```
OPENAI_API_KEY=your_api_key_here
GOOGLE_API_KEY=your_api_key_here
DEBUG=false
LANGUAGE=en
WAKE_WORD=hey buddy
```

### config.json
Auto-generated configuration file with application settings.

## Usage

### Installation
```bash
# Install dependencies
python scripts/auto_installer.py

# Or manually
pip install -r requirements.txt
```

### Running
```bash
# Run the application
python scripts/run_safwaan_buddy.py
```

### Building Executable
```bash
# Build standalone executable
python scripts/build.py
```

## Development

### Adding New Plugins
1. Create a new file in `src/plugins/`
2. Inherit from `Plugin` base class
3. Implement `execute()` method
4. Define `get_commands()` method

Example:
```python
from src.core.plugin_loader import Plugin

class MyPlugin(Plugin):
    name = "My Plugin"
    version = "1.0.0"
    description = "My custom plugin"
    author = "Your Name"
    
    def execute(self, *args, **kwargs):
        # Plugin logic here
        return "Result"
    
    def get_commands(self):
        return ['my_command', 'my_action']
```

### Extending Core Functionality
- Modify core modules in `src/core/`
- Add new AI providers in `src/ai/providers.py`
- Customize prompts in `src/ai/prompts.py`

### Adding GUI Features
- Create new tabs in `src/gui/`
- Add to `main_window.py` tabs
- Style with `styles.py`

## Security

- Encrypted memory storage using Fernet encryption
- Dangerous command blocking
- User confirmation for critical operations
- Secure credential management

## Logging

Logs are stored in the `logs/` directory:
- `safwaanbuddy.log`: General application logs
- `safwaanbuddy_error.log`: Error-specific logs

## Data Storage

Application data stored in `safwaan_data/`:
- Encrypted conversation history
- User preferences
- Notes and reminders
- Screenshots and recordings

## License

See LICENSE file for details.

## Support

For issues and feature requests, please file an issue in the project repository.
