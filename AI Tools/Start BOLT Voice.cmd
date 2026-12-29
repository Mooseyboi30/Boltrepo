@echo off
cd /d "%~dp0"
"%USERPROFILE%\.lmstudio\bin\lms.exe" server start --bind 127.0.0.1 --port 1234
python bolt_voice.py
if errorlevel 1 pause
