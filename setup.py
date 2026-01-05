from setuptools import setup, find_packages
from pathlib import Path

base_dir = Path(__file__).parent
long_description = (base_dir / "README.md").read_text(encoding='utf-8') if (base_dir / "README.md").exists() else "SafwaanBuddy AI Voice Assistant"

setup(
    name='safwaan-buddy',
    version='3.0.0',
    author='SafwaanBuddy Team',
    author_email='support@safwaanbuddy.com',
    description='AI Voice Assistant for Windows with automation and system control',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/safwaanbuddy/safwaan-buddy',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'Topic :: Desktop Environment',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Operating System :: Microsoft :: Windows',
    ],
    python_requires='>=3.9',
    install_requires=[
        'PyQt6>=6.6.1',
        'SpeechRecognition>=3.10.0',
        'pyttsx3>=2.90',
        'edge-tts>=6.1.9',
        'pygame>=2.5.2',
        'pydub>=0.25.1',
        'pyautogui>=0.9.54',
        'psutil>=5.9.6',
        'pywin32>=306',
        'pynput>=1.7.6',
        'numpy==1.24.3',
        'opencv-python==4.8.1.78',
        'opencv-contrib-python==4.8.1.78',
        'pandas>=2.1.4',
        'requests>=2.31.0',
        'beautifulsoup4>=4.12.2',
        'flask>=3.0.0',
        'flask-cors>=4.0.0',
        'google-generativeai>=0.3.2',
        'scikit-learn>=1.3.2',
        'nltk>=3.8.1',
        'pytesseract>=0.3.10',
        'pillow>=10.1.0',
        'python-dotenv>=1.0.0',
        'colorama>=0.4.6',
        'tqdm>=4.66.1',
        'cryptography>=41.0.0',
        'watchdog>=3.0.0',
        'selenium>=4.15.0',
    ],
    extras_require={
        'dev': [
            'pytest>=7.4.0',
            'pytest-cov>=4.1.0',
            'black>=23.7.0',
            'flake8>=6.1.0',
            'mypy>=1.5.0',
        ],
        'ai': [
            'openai>=1.0.0',
            'transformers>=4.30.0',
            'torch>=2.0.0',
        ]
    },
    entry_points={
        'console_scripts': [
            'safwaan-buddy=scripts.run_safwaan_buddy:main',
        ],
    },
    package_data={
        '': ['*.json', '*.txt', '*.md'],
    },
    include_package_data=True,
    zip_safe=False,
)
