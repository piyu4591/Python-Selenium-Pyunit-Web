#!/usr/bin/env python3
"""
Test Runner Script
Run all tests with HTML report generation using pytest
"""

import sys
import os
import subprocess
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def run_tests():
    """Run all tests and generate HTML report using pytest"""
    
    # Create reports directory
    reports_dir = project_root / 'reports'
    reports_dir.mkdir(exist_ok=True)
    
    # Generate timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_filename = f'test_report_{timestamp}.html'
    report_path = reports_dir / report_filename
    
    print("=" * 70)
    print("🧪 Running PyUnit + Selenium Framework Tests")
    print("=" * 70)
    
    # Run tests with pytest (works with unittest)
    cmd = [
        'pytest',
        'tests/',
        f'--html={report_path}',
        '--self-contained-html',
        '-v',
        '--tb=short'
    ]
    
    result = subprocess.run(cmd, cwd=str(project_root))
    
    print("\n" + "=" * 70)
    print("📊 Test Execution Summary")
    print("=" * 70)
    print(f"📄 HTML Report: {report_path}")
    print("=" * 70)
    
    # Return exit code
    return result.returncode


if __name__ == '__main__':
    sys.exit(run_tests())
