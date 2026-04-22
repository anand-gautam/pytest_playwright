@echo off
:: Set the results directory
set RESULTS_DIR=reports/allure-results

:: 1. Activate the Virtual Environment
cd ..
call venv_playwright\Scripts\activate

:: 2. Clear previous results to avoid data mixing
if exist %RESULTS_DIR% (
	echo Cleaning old results...
	rd /s /q %RESULTS_DIR%
)

:: 3. Run pytest
echo Running tests...
:: Use --clean-alluredir as an extra safety measure
pytest --count=2 -n=2 --alluredir=%RESULTS_DIR% --clean-alluredir

:: 4. Generate and Open Allure Report
echo Generating Allure report...
allure serve %RESULTS_DIR%

:: 5: Deactivate when finished
call deactivate

pause