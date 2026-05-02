#!/bin/bash
# Allure Report Runner
# Run tests and generate Allure reports

echo "=================================================="
echo "📊 Running Tests with Allure Reports"
echo "=================================================="

# Check if Allure is installed
if ! command -v allure &> /dev/null
then
    echo "⚠️  Allure is not installed!"
    echo ""
    echo "Install Allure:"
    echo "  macOS: brew install allure"
    echo "  Or download from: https://github.com/allure-framework/allure2/releases"
    echo ""
    exit 1
fi

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Clean previous results
echo "🧹 Cleaning previous Allure results..."
rm -rf allure-results
mkdir -p allure-results

# Run tests with pytest (works with unittest)
echo "🧪 Running tests..."
pytest tests/ --alluredir=allure-results -v

# Generate and open Allure report
echo "📊 Generating Allure report..."
allure generate allure-results --clean -o allure-report

echo "🌐 Opening Allure report in browser..."
allure open allure-report

echo "=================================================="
echo "✅ Allure report generated successfully!"
echo "=================================================="
