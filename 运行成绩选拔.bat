@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ================================================================
echo  Optional 2 : student selection   -   Poly/ML 5.9.1
echo ================================================================
echo ----------------------------------------------------------------
"C:\Program Files\Poly ML\polyml.exe" < selection_demo.sml 2>&1 | findstr /R /V "^$"
echo ----------------------------------------------------------------
echo.
pause
