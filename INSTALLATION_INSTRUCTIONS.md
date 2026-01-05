# SafwaanBuddy Installation Instructions

## For Windows Users

### Quick Install (Recommended)

1. **Download or Clone the Repository**
   ```bash
   git clone https://github.com/your-repo/safwaan-buddy.git
   cd safwaan-buddy
   ```

2. **Run Auto-Installer**
   ```bash
   python scripts/auto_installer.py
   ```
   This will automatically install all dependencies.

3. **Configure Environment**
   ```bash
   copy .env.template .env
   notepad .env
   ```
   Add your API keys:
   ```
   OPENAI_API_KEY=sk-your-key-here
   GOOGLE_API_KEY=your-key-here
   ```

4. **Run SafwaanBuddy**
   ```bash
   python scripts/run_safwaan_buddy.py
   ```

### Manual Installation

If the auto-installer doesn't work, follow these steps:

#### Step 1: Install Python
- Download Python 3.9+ from [python.org](https://www.python.org/downloads/)
- During installation, check "Add Python to PATH"
- Verify: `python --version`

#### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 3: Install PyAudio (Windows)
```bash
pip install pipwin
pipwin install pyaudio
```

Or download wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)

#### Step 4: Configure API Keys
1. Copy `.env.template` to `.env`
2. Edit `.env` with your favorite text editor
3. Add API keys:
   - OpenAI: Get from [platform.openai.com](https://platform.openai.com/api-keys)
   - Google AI: Get from [makersuite.google.com](https://makersuite.google.com/app/apikey)

#### Step 5: Run Application
```bash
python scripts/run_safwaan_buddy.py
```

## Troubleshooting

### Issue: "Python not recognized"
**Solution:** Add Python to PATH or reinstall Python with "Add to PATH" checked

### Issue: "pip not found"
**Solution:** 
```bash
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

### Issue: "No module named..."
**Solution:** Reinstall dependencies
```bash
pip install -r requirements.txt --force-reinstall
```

### Issue: "Microphone not working"
**Solution:**
1. Check Windows microphone permissions
2. Go to: Settings → Privacy → Microphone
3. Allow Python to access microphone

### Issue: "OpenAI API error"
**Solution:** 
1. Verify API key in `.env`
2. Check internet connection
3. Verify API key has credits at [platform.openai.com](https://platform.openai.com/account/usage)

### Issue: "GUI doesn't start"
**Solution:**
1. Ensure PyQt6 is installed: `pip install PyQt6`
2. Check for conflicting Qt installations
3. Try reinstalling: `pip uninstall PyQt6 && pip install PyQt6`

## Building Executable

To create a standalone .exe file:

```bash
python scripts/build.py
```

The executable will be in `dist/SafwaanBuddy.exe`

## First Run

On first run, SafwaanBuddy will:
1. Create `config.json` with default settings
2. Create `safwaan_data/` directory for data storage
3. Create `logs/` directory for application logs
4. Generate encryption key for secure storage

## System Requirements

### Minimum:
- Windows 10 or 11
- Python 3.9+
- 4GB RAM
- 500MB free disk space
- Microphone (for voice features)

### Recommended:
- Windows 11
- Python 3.11+
- 8GB RAM
- 2GB free disk space
- Quality microphone
- Internet connection (for AI features)

## Configuration

### Basic Settings (config.json)

```json
{
  "app": {
    "name": "SafwaanBuddy",
    "language": "en"
  },
  "voice": {
    "wake_word": "hey buddy",
    "voice_rate": 150,
    "voice_volume": 0.9
  },
  "ai": {
    "provider": "openai",
    "model": "gpt-4"
  }
}
```

### Environment Variables (.env)

```env
# Required for AI features
OPENAI_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here

# Optional
DEBUG=false
LANGUAGE=en
WAKE_WORD=hey buddy
```

## Features Overview

### Voice Control
- Say "Hey Buddy" to activate
- Speak your command
- Get voice responses

### Chat Interface
- Type commands in GUI
- View conversation history
- Save conversations

### System Control
- Open/close applications
- Control volume
- Take screenshots
- System information

### Automation
- Screen capture
- UI automation
- Web automation
- Custom workflows

### Plugins
- Notes management
- Reminders
- Calculator
- File operations
- System operations

## Data Storage

All user data stored locally in:
- `safwaan_data/memory.db` - Encrypted conversations
- `safwaan_data/notes/` - Your notes
- `safwaan_data/reminders/` - Reminders
- `safwaan_data/screenshots/` - Screenshots
- `logs/` - Application logs

## Security & Privacy

- All conversations encrypted with Fernet encryption
- API keys stored in local `.env` file (not committed to git)
- No data sent to third parties (except AI providers for processing)
- Encryption key stored locally (keep it safe!)

## Getting Help

1. **Documentation**: See README.md and other .md files
2. **Logs**: Check `logs/safwaanbuddy.log` for errors
3. **Issues**: File issues on GitHub with:
   - Error message
   - Log file excerpt
   - Steps to reproduce

## Updating

To update SafwaanBuddy:

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Uninstalling

To completely remove SafwaanBuddy:

1. Delete application folder
2. (Optional) Delete user data:
   ```bash
   rmdir /s safwaan_data
   rmdir /s logs
   ```

## Next Steps

After installation:
1. ✅ Test microphone: Say "Hey Buddy"
2. ✅ Try basic commands: "What time is it?"
3. ✅ Explore GUI tabs
4. ✅ Create a note: "Note: Test note"
5. ✅ Check system dashboard
6. ✅ Read QUICKSTART_GUIDE.md for more examples

## Support

For detailed usage instructions, see:
- `QUICKSTART_GUIDE.md` - Getting started
- `PROJECT_STRUCTURE.md` - Technical details
- `README.md` - Complete documentation

---

**Enjoy your new AI assistant!** 🎉
