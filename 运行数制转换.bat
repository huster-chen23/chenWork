@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ================================================================
echo  Optional 1 : number base conversion   -   Poly/ML 5.9.1
echo ================================================================
echo ----------------------------------------------------------------
"C:\Program Files\Poly ML\polyml.exe" < base_demo.sml 2>&1 | findstr /R /V "^$"
echo ----------------------------------------------------------------
echo.
pause
