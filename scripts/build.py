import os
import sys
import subprocess
from pathlib import Path
import shutil

def build_executable():
    print("=" * 60)
    print("SafwaanBuddy Build Script")
    print("=" * 60)
    print()
    
    base_dir = Path(__file__).parent.parent
    
    print("Installing PyInstaller...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
    except subprocess.CalledProcessError:
        print("Failed to install PyInstaller")
        return False
    
    print()
    print("Building executable...")
    print()
    
    main_script = base_dir / 'scripts' / 'run_safwaan_buddy.py'
    
    pyinstaller_args = [
        'pyinstaller',
        '--name=SafwaanBuddy',
        '--onefile',
        '--windowed',
        '--icon=NONE',
        f'--add-data={base_dir / "src"}:src',
        f'--add-data={base_dir / "config.json"}:.',
        '--hidden-import=PyQt6',
        '--hidden-import=speech_recognition',
        '--hidden-import=pyttsx3',
        '--hidden-import=openai',
        '--collect-all=PyQt6',
        str(main_script)
    ]
    
    try:
        subprocess.check_call(pyinstaller_args)
        
        print()
        print("=" * 60)
        print("Build completed successfully!")
        print("=" * 60)
        print()
        print("Executable location: dist/SafwaanBuddy.exe")
        print()
        
        return True
    
    except subprocess.CalledProcessError as e:
        print()
        print("=" * 60)
        print("Build failed!")
        print("=" * 60)
        print(f"Error: {e}")
        return False

if __name__ == '__main__':
    success = build_executable()
    sys.exit(0 if success else 1)
