@echo off
REM Run frog_gui.py from any folder: %~dp0 is this batch file's own directory,
REM so the paths below do not depend on where it was started from.
SET "PROJECT_DIR=%~dp0"
SET "VENV_DIR=C:/Python_env/env-pyside6"
cd /d "%PROJECT_DIR%"
REM Activate the virtual environment if there is one.
if exist "%VENV_DIR%\Scripts\activate.bat" call "%VENV_DIR%\Scripts\activate.bat"
python "frog_gui.py"
