"""
Test script to verify installation and basic functionality
"""
import sys
import os

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")

    try:
        import requests
        print("  ✓ requests")
    except ImportError as e:
        print(f"  ✗ requests - {e}")
        return False

    try:
        import pandas
        print("  ✓ pandas")
    except ImportError as e:
        print(f"  ✗ pandas - {e}")
        return False

    try:
        import openpyxl
        print("  ✓ openpyxl")
    except ImportError as e:
        print(f"  ✗ openpyxl - {e}")
        return False

    try:
        from bs4 import BeautifulSoup
        print("  ✓ beautifulsoup4")
    except ImportError as e:
        print(f"  ✗ beautifulsoup4 - {e}")
        return False

    try:
        import lxml
        print("  ✓ lxml")
    except ImportError as e:
        print(f"  ✗ lxml - {e}")
        return False

    return True


def test_project_structure():
    """Test that project structure is correct"""
    print("\nTesting project structure...")

    required_files = [
        'config.py',
        'requirements.txt',
        'README.md',
        'src/__init__.py',
        'src/main.py',
        'src/cli.py',
        'src/extractors/__init__.py',
        'src/extractors/base.py',
        'src/extractors/bls_extractor.py',
        'src/extractors/hud_extractor.py',
        'src/utils/__init__.py',
        'src/utils/excel_formatter.py',
    ]

    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} - NOT FOUND")
            all_exist = False

    return all_exist


def test_extractors():
    """Test that extractors can be imported and initialized"""
    print("\nTesting extractors...")

    try:
        from src.extractors import BaseExtractor, BLSExtractor, HUDExtractor
        print("  ✓ Extractor imports successful")

        # Test BLS extractor initialization
        bls = BLSExtractor()
        print("  ✓ BLS extractor initialized")

        # Test HUD extractor initialization
        hud = HUDExtractor()
        print("  ✓ HUD extractor initialized")

        return True

    except Exception as e:
        print(f"  ✗ Extractor error: {e}")
        return False


def test_utilities():
    """Test utility modules"""
    print("\nTesting utilities...")

    try:
        from src.utils import ExcelFormatter
        print("  ✓ Excel formatter imported")

        # Test creating a simple Excel file
        import pandas as pd
        test_data = pd.DataFrame({
            'Year': [2020, 2021, 2022],
            'Value': [100, 110, 120]
        })

        os.makedirs('output', exist_ok=True)
        test_file = 'output/test_file.xlsx'

        formatter = ExcelFormatter(test_file)
        formatter.create_workbook({'Test': test_data})

        if os.path.exists(test_file):
            print("  ✓ Excel file creation successful")
            os.remove(test_file)
            return True
        else:
            print("  ✗ Excel file not created")
            return False

    except Exception as e:
        print(f"  ✗ Utility error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_bls_api_connection():
    """Test BLS API connectivity (optional)"""
    print("\nTesting BLS API connection (optional)...")

    try:
        import requests
        response = requests.get("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=5)
        print(f"  ✓ BLS API reachable (status: {response.status_code})")
        return True
    except Exception as e:
        print(f"  ! BLS API test failed (this is okay if you're offline): {e}")
        return True  # Don't fail the test for this


def main():
    """Run all tests"""
    print("="*60)
    print("COST OF THRIVING DATA EXTRACTION TOOL")
    print("Installation Test")
    print("="*60)

    results = []

    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Project Structure", test_project_structure()))
    results.append(("Extractors", test_extractors()))
    results.append(("Utilities", test_utilities()))
    results.append(("BLS API", test_bls_api_connection()))

    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)

    all_passed = True
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status:10} - {test_name}")
        if not passed:
            all_passed = False

    print("="*60)

    if all_passed:
        print("\n✓ All tests passed! Installation is successful.")
        print("\nNext steps:")
        print("  1. Run: python src/main.py")
        print("  2. Or: python -m src.cli --bls")
        print("  3. Check the output/ directory for results")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        print("\nTo fix:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Ensure all project files are present")

    print("")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
