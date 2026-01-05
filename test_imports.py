#!/usr/bin/env python3
"""
Test script to verify all SafwaanBuddy imports work correctly.
"""

import sys
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_imports():
    print("=" * 60)
    print("SafwaanBuddy Import Test")
    print("=" * 60)
    print()
    
    tests = []
    
    # Test config
    print("Testing config module...")
    try:
        from src.config import get_config, Config
        tests.append(("Config", True, None))
        print("  ✓ Config module OK")
    except Exception as e:
        tests.append(("Config", False, str(e)))
        print(f"  ✗ Config module failed: {e}")
    
    # Test utils
    print("\nTesting utils modules...")
    try:
        from src.utils import setup_logger, get_logger
        from src.utils import SystemMonitor, AlertManager
        tests.append(("Utils", True, None))
        print("  ✓ Utils modules OK")
    except Exception as e:
        tests.append(("Utils", False, str(e)))
        print(f"  ✗ Utils modules failed: {e}")
    
    # Test core modules
    print("\nTesting core modules...")
    try:
        from src.core import (
            MemoryManager, WakeWordDetector, SpeechEngine,
            IntentParser, PluginLoader, AutomationEngine,
            NaturalSpeechGenerator, SystemController
        )
        tests.append(("Core", True, None))
        print("  ✓ Core modules OK")
    except Exception as e:
        tests.append(("Core", False, str(e)))
        print(f"  ✗ Core modules failed: {e}")
    
    # Test AI modules
    print("\nTesting AI modules...")
    try:
        from src.ai import PromptTemplates, AIProvider, OpenAIProvider
        from src.ai import ResponseShaper, create_provider
        tests.append(("AI", True, None))
        print("  ✓ AI modules OK")
    except Exception as e:
        tests.append(("AI", False, str(e)))
        print(f"  ✗ AI modules failed: {e}")
    
    # Test GUI modules
    print("\nTesting GUI modules...")
    try:
        from src.gui import MainWindow, Styles
        from src.gui.chat_tab import ChatTab
        from src.gui.screen_control_tab import ScreenControlTab
        from src.gui.web_automation_tab import WebAutomationTab
        from src.gui.system_dashboard_tab import SystemDashboardTab
        tests.append(("GUI", True, None))
        print("  ✓ GUI modules OK")
    except Exception as e:
        tests.append(("GUI", False, str(e)))
        print(f"  ✗ GUI modules failed: {e}")
    
    # Test plugins
    print("\nTesting plugin modules...")
    try:
        from src.plugins.notes_plugin import NotesPlugin
        from src.plugins.calculator_plugin import CalculatorPlugin
        from src.plugins.file_ops_plugin import FileOpsPlugin
        from src.plugins.reminders_plugin import RemindersPlugin
        from src.plugins.clipboard_plugin import ClipboardPlugin
        from src.plugins.automation_plugin import AutomationPlugin
        from src.plugins.system_ops_plugin import SystemOpsPlugin
        tests.append(("Plugins", True, None))
        print("  ✓ Plugin modules OK")
    except Exception as e:
        tests.append(("Plugins", False, str(e)))
        print(f"  ✗ Plugin modules failed: {e}")
    
    # Print summary
    print()
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, success, _ in tests if success)
    total = len(tests)
    
    for module, success, error in tests:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{module:.<20} {status}")
        if error:
            print(f"  Error: {error}")
    
    print()
    print(f"Results: {passed}/{total} modules passed")
    print()
    
    if passed == total:
        print("🎉 All imports successful! SafwaanBuddy is ready to use.")
        return 0
    else:
        print("⚠️  Some imports failed. Please check errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(test_imports())
