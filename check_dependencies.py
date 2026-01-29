#!/usr/bin/env python
"""
Dependency Checker for AI Data Center Eco Optimizer
Checks if all required packages are installed
Author: Ary HH (aryhharyanto@proton.me)
"""

import sys

def check_dependency(package_name, import_name=None, required=True):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        status = "✅ OK"
        return True
    except ImportError:
        if required:
            status = "❌ MISSING (REQUIRED)"
        else:
            status = "⚠️  MISSING (OPTIONAL)"
        return False
    finally:
        requirement = "REQUIRED" if required else "OPTIONAL"
        print(f"{status:30s} {package_name:20s} ({requirement})")

def main():
    print("="*70)
    print("AI Data Center Eco Optimizer - Dependency Check")
    print("="*70)
    print()
    
    print("Checking Python version...")
    python_version = sys.version_info
    print(f"Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 8):
        print("⚠️  WARNING: Python 3.8 or higher is recommended")
    else:
        print("✅ Python version OK")
    
    print()
    print("-"*70)
    print("CORE DEPENDENCIES (Required for basic functionality)")
    print("-"*70)
    
    core_ok = True
    core_ok &= check_dependency("streamlit", required=True)
    core_ok &= check_dependency("pandas", required=True)
    core_ok &= check_dependency("numpy", required=True)
    
    print()
    print("-"*70)
    print("VISUALIZATION (Highly Recommended)")
    print("-"*70)
    
    viz_ok = check_dependency("plotly", required=False)
    
    print()
    print("-"*70)
    print("ANALYTICS & OPTIMIZATION (Optional)")
    print("-"*70)
    
    ml_ok = check_dependency("sklearn", "scikit-learn", required=False)
    opt_ok = check_dependency("pulp", required=False)
    
    print()
    print("-"*70)
    print("EXPORT FEATURES (Optional)")
    print("-"*70)
    
    excel_ok = check_dependency("openpyxl", required=False)
    pdf_ok = check_dependency("fpdf", required=False)
    
    print()
    print("="*70)
    print("SUMMARY")
    print("="*70)
    
    if core_ok:
        print("✅ Core dependencies: ALL OK")
    else:
        print("❌ Core dependencies: MISSING - Install required packages!")
        print("   Run: pip install streamlit pandas numpy")
    
    print()
    
    if not viz_ok:
        print("⚠️  Plotly not installed - No charts/graphs available")
        print("   Run: pip install plotly")
    
    if not ml_ok:
        print("⚠️  Scikit-learn not installed - No predictive analytics")
        print("   Run: pip install scikit-learn")
    
    if not opt_ok:
        print("⚠️  PuLP not installed - No optimization features")
        print("   Run: pip install pulp")
    
    if not excel_ok:
        print("⚠️  OpenPyXL not installed - No Excel export")
        print("   Run: pip install openpyxl")
    
    if not pdf_ok:
        print("⚠️  FPDF not installed - No PDF export")
        print("   Run: pip install fpdf")
    
    print()
    print("="*70)
    
    if core_ok:
        if viz_ok and ml_ok and opt_ok and excel_ok and pdf_ok:
            print("🎉 ALL DEPENDENCIES INSTALLED - Full features available!")
            print()
            print("You can now run: streamlit run app.py")
            return 0
        else:
            print("✅ CORE DEPENDENCIES OK - App will run with limited features")
            print()
            print("You can run: streamlit run app.py")
            print()
            print("To install all features:")
            print("  pip install -r requirements.txt")
            return 0
    else:
        print("❌ MISSING REQUIRED DEPENDENCIES - App will NOT run")
        print()
        print("Please install core dependencies:")
        print("  pip install streamlit pandas numpy")
        print()
        print("Or install everything:")
        print("  pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
