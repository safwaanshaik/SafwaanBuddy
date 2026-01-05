# SafwaanBuddy Quick Start Guide

## Prerequisites

- **Windows 10/11** (primary support)
- **Python 3.9 or higher** ([Download Python](https://www.python.org/downloads/))
- **Microphone** (for voice commands)
- **Internet connection** (for AI features)

## Installation

### Method 1: Automated Installation (Recommended)

1. **Clone or download the repository**
   ```bash
   git clone https://github.com/safwaanbuddy/safwaan-buddy.git
   cd safwaan-buddy
   ```

2. **Run the auto-installer**
   ```bash
   python scripts/auto_installer.py
   ```

### Method 2: Manual Installation

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install PyAudio (Windows)**
   ```bash
   pip install pipwin
   pipwin install pyaudio
   ```

## Configuration

### 1. Create Environment File

Copy `.env.template` to `.env`:
```bash
copy .env.template .env
```

### 2. Add API Keys (Optional but Recommended)

Edit `.env` and add your API keys:

```env
# OpenAI (for GPT models)
OPENAI_API_KEY=your_openai_key_here

# Google Gemini (alternative AI provider)
GOOGLE_API_KEY=your_google_key_here

# App Settings
DEBUG=false
LANGUAGE=en
WAKE_WORD=hey buddy
```

**Get API Keys:**
- OpenAI: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- Google Gemini: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

## Running SafwaanBuddy

### Start the Application

```bash
python scripts/run_safwaan_buddy.py
```

### Using the GUI

The application opens with 4 main tabs:

#### 1. **Chat Tab**
- Type or speak commands
- View conversation history
- Use voice button for hands-free interaction

#### 2. **Screen Control Tab**
- Take screenshots
- Start/stop screen recording
- Automate UI tasks

#### 3. **Web Automation Tab**
- Navigate to URLs
- Fill forms automatically
- Scrape web data

#### 4. **System Dashboard**
- Monitor CPU usage
- Track memory consumption
- View disk and network stats

## Basic Commands

### Voice Commands

1. **Activate wake word**: Say "Hey Buddy"
2. **Give command**: Speak your request
3. **Examples**:
   - "What's the weather today?"
   - "Open calculator"
   - "Take a screenshot"
   - "Create a note"

### Text Commands

Type directly in the chat interface:

#### Information
```
what time is it
what's the date today
system info
```

#### System Control
```
open notepad
close chrome
set volume to 50
```

#### File Operations
```
create file test.txt
list files in Documents
copy file source.txt to backup.txt
```

#### Notes & Reminders
```
create note "Meeting notes" with content "Discuss project timeline"
list notes
remind me to call John in 30 minutes
```

#### Calculations
```
calculate 15 * 23 + 42
what is 20% of 500
```

## Plugin System

### Available Plugins

1. **Notes Plugin**: Create and manage notes
2. **Calculator Plugin**: Perform calculations
3. **File Operations Plugin**: Manage files and folders
4. **Reminders Plugin**: Set time-based reminders
5. **Clipboard Plugin**: Clipboard operations
6. **Automation Plugin**: Create custom workflows
7. **System Operations Plugin**: System information

### Using Plugins

Plugins are automatically loaded. Commands trigger appropriate plugins:

```python
# Create a note
"note Buy groceries"

# Calculate
"calculate 50 * 2"

# File operation
"create file report.txt"
```

## Troubleshooting

### Microphone Not Working

1. Check Windows sound settings
2. Ensure microphone is default input device
3. Grant microphone permissions to Python
4. Test with: Windows Settings → Privacy → Microphone

### AI Not Responding

1. Verify API keys in `.env` file
2. Check internet connection
3. Review logs in `logs/` directory
4. Try alternative AI provider (Gemini instead of OpenAI)

### Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Permission Errors

Run Command Prompt or PowerShell as Administrator:
```bash
# Right-click → "Run as Administrator"
python scripts/run_safwaan_buddy.py
```

## Advanced Features

### Custom Wake Word

Edit `.env`:
```env
WAKE_WORD=hey assistant
```

Or use multiple wake words (separated by |):
```env
WAKE_WORD=hey buddy|hello buddy|safwaan
```

### Changing AI Provider

Edit `config.json`:
```json
{
  "ai": {
    "provider": "gemini",  // or "openai" or "local"
    "model": "gemini-pro"
  }
}
```

### Enabling Proactive Monitoring

Edit `config.json`:
```json
{
  "system": {
    "monitoring_enabled": true,
    "monitoring_interval": 60,
    "alert_thresholds": {
      "cpu": 90,
      "memory": 85,
      "disk": 90
    }
  }
}
```

## Building Standalone Executable

Create a portable .exe file:

```bash
python scripts/build.py
```

Executable will be in `dist/SafwaanBuddy.exe`

## Data & Privacy

### Local Data Storage

All data stored locally in:
- `safwaan_data/memory.db` - Encrypted conversation history
- `safwaan_data/notes/` - Your notes
- `safwaan_data/reminders/` - Reminders
- `logs/` - Application logs

### Encryption

Memory and conversations are encrypted using Fernet encryption. Encryption key stored in:
```
safwaan_data/.encryption_key
```

**Keep this file safe!** Without it, you cannot decrypt your data.

## Next Steps

### Explore Features
1. Try voice commands
2. Create automation workflows
3. Monitor system performance
4. Customize settings

### Read Documentation
- `README.md` - Full documentation
- `PROJECT_STRUCTURE.md` - Technical architecture
- Source code in `src/` - Learn implementation

### Customize
1. Add custom plugins in `src/plugins/`
2. Modify prompts in `src/ai/prompts.py`
3. Adjust themes in `src/gui/styles.py`

## Getting Help

### Logs

Check logs for errors:
```bash
# View main log
type logs\safwaanbuddy.log

# View error log
type logs\safwaanbuddy_error.log
```

### Common Issues

| Issue | Solution |
|-------|----------|
| Can't hear TTS | Check speakers, adjust volume in config |
| Voice not recognized | Check microphone, adjust energy threshold |
| Slow AI responses | Check internet, try different AI provider |
| High memory usage | Reduce context window, clear old conversations |

### Support

For issues and questions:
1. Check existing documentation
2. Review logs for error messages
3. File an issue on GitHub
4. Include logs and system information

## Tips & Best Practices

### Performance
- Close unused applications
- Keep plugins you need
- Clear old conversations regularly
- Adjust monitoring interval

### Security
- Don't share API keys
- Keep encryption key secure
- Review dangerous commands list
- Use confirmation for critical operations

### Productivity
- Create custom automation workflows
- Use keyboard shortcuts
- Organize notes with tags
- Set up proactive alerts

## Updates

To update SafwaanBuddy:

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Uninstallation

To remove SafwaanBuddy:

1. Delete application directory
2. Remove data (optional):
   ```bash
   rmdir /s safwaan_data
   rmdir /s logs
   ```

---

**Enjoy using SafwaanBuddy!** 🎉

For more information, see the full [README.md](README.md).
