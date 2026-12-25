@echo off
cd /d D:\d\sql
start "OMOP Translation Script" /B "C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe" -u translate_concepts.py >> translate_concepts_bg.log.%date:~-4%%date:~-10,2%%date:~-7,2%.%time:%%time:~,2%%time:~-8,2% 2>&1
echo Script started with PID in background
timeout /t 2 >nul