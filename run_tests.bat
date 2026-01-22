@echo off
python -m unittest test_none_format.py
if %errorlevel% neq 0 exit /b %errorlevel%