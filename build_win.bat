@echo off
echo ===================================================
echo   Building RentProgram.exe for Windows Lenovo
echo ===================================================

echo Installing required Python packages...
pip install -r requirements.txt

echo.
echo Packaging executable with PyInstaller...
pyinstaller rent_app.spec --clean

echo.
echo ===================================================
echo SUCCESS! Your Windows application is located at:
echo dist\RentProgram.exe
echo ===================================================
pause
