@echo off
setlocal
cd /d "%~dp0"

set "JUPYTER_CONFIG_DIR=%~dp0.venv\jupyter-config"
set "JUPYTER_RUNTIME_DIR=%~dp0.venv\jupyter-runtime"
set "IPYTHONDIR=%~dp0.venv\ipython"
set "MPLCONFIGDIR=%~dp0.venv\matplotlib"

"%~dp0.venv\Scripts\python.exe" -m jupyterlab %*
exit /b %errorlevel%
