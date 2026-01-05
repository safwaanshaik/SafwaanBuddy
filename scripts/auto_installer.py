import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    print("=" * 60)
    print("SafwaanBuddy Auto Installer")
    print("=" * 60)
    print()
    
    base_dir = Path(__file__).parent.parent
    requirements_file = base_dir / 'requirements.txt'
    
    if not requirements_file.exists():
        print("Error: requirements.txt not found!")
        return False
    
    print("Installing Python dependencies...")
    print()
    
    try:
        subprocess.check_call([
            sys.executable,
            '-m',
            'pip',
            'install',
            '-r',
            str(requirements_file)
        ])
        
        print()
        print("=" * 60)
        print("Installation completed successfully!")
        print("=" * 60)
        print()
        print("Next steps:")
        print("1. Copy .env.template to .env and configure your settings")
        print("2. Run: python scripts/run_safwaan_buddy.py")
        print()
        
        return True
    
    except subprocess.CalledProcessError as e:
        print()
        print("=" * 60)
        print("Installation failed!")
        print("=" * 60)
        print(f"Error: {e}")
        return False

if __name__ == '__main__':
    success = install_requirements()
    sys.exit(0 if success else 1)
