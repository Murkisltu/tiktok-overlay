@echo off
cd /d "%~dp0"
start "Top Month Server" py server.py
ngrok http --url=diminish-bobbed-clarify.ngrok-free.dev 8765
