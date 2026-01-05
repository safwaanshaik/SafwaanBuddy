#!/usr/bin/env python3
"""
Validation script for SafwaanBuddy project structure and imports.
Works in headless environments.
"""

import sys
import os
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def validate_structure():
    """Validate project directory structure."""
    print("=" * 60)
    print("SafwaanBuddy Project Structure Validation")
    print("=" * 60)
    print()
    
    required_dirs = [
        'src',
        'src/core',
        'src/ai',
        'src/gui',
        'src/plugins',
        'src/utils',
        'scripts',
    ]
    
    required_files = [
        'src/__init__.py',
        'src/config.py',
        'src/core/__init__.py',
        'src/core/memory.py',
        'src/core/wake_word.py',
        'src/core/speech_engine.py',
        'src/core/intent_parser.py',
        'src/core/plugin_loader.py',
        'src/core/automation.py',
        'src/core/natural_speech.py',
        'src/core/system_control.py',
        'src/ai/__init__.py',
        'src/ai/prompts.py',
        'src/ai/providers.py',
        'src/ai/response_shaper.py',
        'src/gui/__init__.py',
        'src/gui/main_window.py',
        'src/gui/chat_tab.py',
        'src/gui/screen_control_tab.py',
        'src/gui/web_automation_tab.py',
        'src/gui/system_dashboard_tab.py',
        'src/gui/styles.py',
        'src/plugins/__init__.py',
        'src/plugins/notes_plugin.py',
        'src/plugins/calculator_plugin.py',
        'src/plugins/file_ops_plugin.py',
        'src/plugins/reminders_plugin.py',
        'src/plugins/clipboard_plugin.py',
        'src/plugins/automation_plugin.py',
        'src/plugins/system_ops_plugin.py',
        'src/utils/__init__.py',
        'src/utils/logger.py',
        'src/utils/helpers.py',
        'src/utils/monitoring.py',
        'src/utils/alerts.py',
        'scripts/auto_installer.py',
        'scripts/build.py',
        'scripts/run_safwaan_buddy.py',
        'requirements.txt',
        'setup.py',
        '.gitignore',
        'README.md',
    ]
    
    print("Checking directories...")
    dir_pass = 0
    for dir_path in required_dirs:
        full_path = project_root / dir_path
        if full_path.exists():
            print(f"  ✓ {dir_path}")
            dir_pass += 1
        else:
            print(f"  ✗ {dir_path} (missing)")
    
    print(f"\nDirectories: {dir_pass}/{len(required_dirs)} found")
    
    print("\nChecking files...")
    file_pass = 0
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            file_pass += 1
        else:
            print(f"  ✗ {file_path} (missing)")
    
    print(f"\nFiles: {file_pass}/{len(required_files)} found")
    
    return dir_pass == len(required_dirs) and file_pass == len(required_files)

def validate_imports():
    """Validate critical imports (non-GUI)."""
    print()
    print("=" * 60)
    print("Import Validation (Non-GUI)")
    print("=" * 60)
    print()
    
    tests = []
    
    # Config
    try:
        from src.config import get_config, Config
        tests.append(("Config", True))
        print("  ✓ Config")
    except Exception as e:
        tests.append(("Config", False))
        print(f"  ✗ Config: {e}")
    
    # Utils
    try:
        from src.utils import setup_logger, get_logger, SystemMonitor, AlertManager
        tests.append(("Utils", True))
        print("  ✓ Utils")
    except Exception as e:
        tests.append(("Utils", False))
        print(f"  ✗ Utils: {e}")
    
    # Core (non-GUI, non-audio parts)
    try:
        from src.core.memory import MemoryManager
        from src.core.intent_parser import IntentParser
        from src.core.plugin_loader import PluginLoader
        from src.core.natural_speech import NaturalSpeechGenerator
        tests.append(("Core (essential)", True))
        print("  ✓ Core (essential)")
    except Exception as e:
        tests.append(("Core (essential)", False))
        print(f"  ✗ Core (essential): {e}")
    
    # Core automation (non-audio)
    try:
        from src.core.automation import AutomationEngine
        tests.append(("Core Automation", True))
        print("  ✓ Core Automation")
    except Exception as e:
        tests.append(("Core Automation", False))
        print(f"  ✗ Core Automation: {e}")
    
    # AI
    try:
        from src.ai import PromptTemplates, ResponseShaper, create_provider
        tests.append(("AI", True))
        print("  ✓ AI")
    except Exception as e:
        tests.append(("AI", False))
        print(f"  ✗ AI: {e}")
    
    passed = sum(1 for _, success in tests if success)
    total = len(tests)
    
    print(f"\nImports: {passed}/{total} successful")
    
    return passed == total

def validate_syntax():
    """Validate Python syntax of all modules."""
    print()
    print("=" * 60)
    print("Syntax Validation")
    print("=" * 60)
    print()
    
    import py_compile
    import glob
    
    python_files = []
    for pattern in ['src/**/*.py', 'scripts/*.py']:
        python_files.extend(glob.glob(str(project_root / pattern), recursive=True))
    
    errors = []
    for file_path in python_files:
        try:
            py_compile.compile(file_path, doraise=True)
        except py_compile.PyCompileError as e:
            errors.append((file_path, str(e)))
    
    if errors:
        print(f"  ✗ {len(errors)} files with syntax errors:")
        for file_path, error in errors:
            print(f"    - {file_path}")
    else:
        print(f"  ✓ All {len(python_files)} Python files have valid syntax")
    
    return len(errors) == 0

def main():
    """Run all validations."""
    structure_valid = validate_structure()
    imports_valid = validate_imports()
    syntax_valid = validate_syntax()
    
    print()
    print("=" * 60)
    print("Validation Summary")
    print("=" * 60)
    print()
    
    results = [
        ("Project Structure", structure_valid),
        ("Module Imports", imports_valid),
        ("Python Syntax", syntax_valid),
    ]
    
    for check, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{check:.<30} {status}")
    
    print()
    
    all_passed = all(passed for _, passed in results)
    
    if all_passed:
        print("🎉 All validations passed!")
        print()
        print("SafwaanBuddy is properly structured and ready for deployment.")
        print()
        print("Next steps:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Configure .env file with API keys")
        print("  3. Run: python scripts/run_safwaan_buddy.py")
        print()
        return 0
    else:
        print("⚠️  Some validations failed. Please check errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
