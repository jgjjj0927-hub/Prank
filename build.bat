@echo off
setlocal
cd /d %~dp0

echo [*] installing nuitka...
python -m pip install --upgrade pip
python -m pip install nuitka
if errorlevel 1 goto :fail

echo [*] checking assets...
if not exist assets\scare.bmp  ( echo [!] assets\scare.bmp missing & goto :fail )
if not exist assets\scream.wav ( echo [!] assets\scream.wav missing & goto :fail )
if not exist assets\icon.ico   ( echo [!] assets\icon.ico missing & goto :fail )

echo [*] building standalone exe...
python -m nuitka ^
  --standalone ^
  --enable-plugin=tk-inter ^
  --windows-disable-console ^
  --windows-icon-from-ico=assets\icon.ico ^
  --include-data-dir=assets=assets ^
  --output-dir=dist ^
  --output-filename=prank.exe ^
  --assume-yes-for-downloads ^
  main.py
if errorlevel 1 goto :fail

echo [*] renaming dist folder...
if exist dist\main.dist (
  if exist dist\prank_payload rmdir /s /q dist\prank_payload
  ren dist\main.dist prank_payload
)

echo.
echo [OK] done: dist\prank_payload\prank.exe
echo      запускать от админа.
goto :eof

:fail
echo.
echo [FAIL] build aborted.
exit /b 1
