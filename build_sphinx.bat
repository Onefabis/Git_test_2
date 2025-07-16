@echo off
REM Go to root of the project
cd /d "%~dp0"

REM Activate the virtual environment
call venv\Scripts\activate.bat

sphinx-build -b html -c ./sphinx/source ./docs ./pfx_docs_build

IF %ERRORLEVEL% NEQ 0 (
    echo Ошибка при сборке документации.
    exit /b %ERRORLEVEL%
) ELSE (
    echo Документация успешно собрана.
)
pause