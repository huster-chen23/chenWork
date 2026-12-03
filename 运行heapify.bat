@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ================================================================
echo  Heapify  -  Poly/ML 5.9.1
echo ================================================================
echo  input  (7 ints): 5 3 8 1 9 2 7
echo ----------------------------------------------------------------
(
echo use "heapify.sml";
echo 5 3 8 1 9 2 7
) | "C:\Program Files\Poly ML\polyml.exe" 2>&1 | findstr /R /V "^$"
echo ----------------------------------------------------------------
echo  (in-order traversal of the heapified tree)
echo.
pause
