@echo off
echo ========================================
echo AI Security Copilot - Quick Test
echo ========================================
echo.

echo Testing on sample vulnerable file...
echo.

python main.py --path sample_vulnerable.py --ai-explain

echo.
echo ========================================
echo Test Complete!
echo ========================================
echo.
echo Check reports/scan_results.json for results
echo.
pause
