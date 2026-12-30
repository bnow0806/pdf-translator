@echo off
cd /d "%~dp0"
start "PDF 번역 서버" cmd /k python server.py
echo 서버 기동 대기 중...
ping -n 4 127.0.0.1 >nul
start "" "http://127.0.0.1:8765/book/"