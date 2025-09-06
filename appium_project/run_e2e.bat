@echo off
set PYTHONPATH=C:\appium_project
python -m pytest tests/smoke/test_full_app_flow.py --alluredir=allure-results
pause
