@echo off
setlocal
set "PYTHONNOUSERSITE=1"
cd /d "%~dp0"
for /f "delims=" %%B in ('python -m conda info --base') do set "BASE_DIR=%%B"
if not defined BASE_DIR exit /b 1
set "ENV_DIR=%BASE_DIR%\envs\PDFextractor"
if not exist "%ENV_DIR%\conda-meta\history" (
  python -m conda create -y -p "%ENV_DIR%" python=3.11 pip || exit /b 1
)
set "PY=%ENV_DIR%\python.exe"
set "PATH=%ENV_DIR%;%ENV_DIR%\Library\bin;%ENV_DIR%\Scripts;%PATH%"
where pandoc >nul 2>&1
if errorlevel 1 (
  "%PY%" -m pip install pypandoc_binary || exit /b 1
)
"%PY%" -m pip install -r requirements.txt || exit /b 1
"%PY%" main.py sample.png
