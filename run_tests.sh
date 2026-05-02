#!/bin/bash
# Test Runner Script
# Run PyUnit tests with different configurations

echo "=================================================="
echo "🧪 PyUnit + Selenium Framework Test Runner"
echo "=================================================="

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    echo "📦 Activating virtual environment..."
    source venv/bin/activate
fi

# Create reports directory
mkdir -p reports

# Run tests based on arguments
case "$1" in
    "chrome")
        echo "🌐 Running tests on Chrome..."
        export BROWSER=chrome
        python3 run_tests.py
        ;;
    "firefox")
        echo "🦊 Running tests on Firefox..."
        export BROWSER=firefox
        python3 run_tests.py
        ;;
    "edge")
        echo "🔷 Running tests on Edge..."
        export BROWSER=edge
        python3 run_tests.py
        ;;
    "headless")
        echo "👁️  Running tests in headless mode..."
        export HEADLESS=true
        python3 run_tests.py
        ;;
    "headed")
        echo "🖥️  Running tests in headed mode..."
        export HEADLESS=false
        python3 run_tests.py
        ;;
    *)
        echo "▶️  Running all tests with default configuration..."
        python3 run_tests.py
        ;;
esac

# Find and display the latest report
LATEST_REPORT=$(ls -t reports/test_report_*.html 2>/dev/null | head -1)
if [ -n "$LATEST_REPORT" ]; then
    echo ""
    echo "📊 Latest HTML Report: $LATEST_REPORT"
    echo "📂 Open with: open $LATEST_REPORT"
fi

echo "=================================================="
echo "✅ Test execution completed!"
echo "=================================================="
