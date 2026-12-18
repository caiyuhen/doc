@echo off
chcp 65001 >nul
echo ================================================
echo OMOP CDM Concept 翻译脚本启动
echo 启动时间：%date% %time%
echo ================================================

REM 使用正确的 Python 314 路径
set PYTHON314=C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe

REM 检查 Python 是否存在
if not exist "%PYTHON314%" (
    echo [ERROR] Python314 路径不存在！
    echo 路径：%PYTHON314%
    pause
    exit /b 1
)

echo [OK] Python 路径确认：%PYTHON314%

REM 移除代理环境变量
set HTTP_PROXY=
set HTTPS_PROXY=
set all_proxy=
set NO_PROXY=

REM 清理旧进程
echo [INFO] 正在清理旧进程...
taskkill /F /IM python.exe 2>nul

REM 后台启动翻译脚本
echo [INFO] 启动翻译脚本...
start /B "%PYTHON314%" D:\d\sql\translate_concepts.py

REM 获取新进程 PID
for /f "tokens=2" %%a in ('wmic process where "Name='python.exe' and CommandLine like '%%translate_concepts.py%%'" get ProcessId 2^>nul') do (
    set NEW_PID=%%a
)

echo.
echo ================================================
echo [OK] 翻译脚本已启动
echo PID: %NEW_PID%
echo 日志文件：D:\d\sql\translate_progress.log
echo ================================================
echo.
echo 使用以下命令检查状态:
echo   tail -n 50 D:\d\sql\translate_progress.log
echo.
pause