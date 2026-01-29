# 🔧 Fixes Applied - Import Error Resolution

## Problem

Original error:
```
File "app.py", line 10, in <module>
    import plotly.graph_objects as go
ModuleNotFoundError: No module named 'plotly'
```

---

## Solution Applied

### 1. **Graceful Degradation** ✅

Modified `app.py` to handle missing dependencies gracefully:

```python
# BEFORE (akan crash jika plotly tidak terinstall)
import plotly.graph_objects as go
import plotly.express as px

# AFTER (tetap jalan meskipun plotly tidak ada)
try:
    import plotly.graph_objects as go
    import plotly.express as px
    PLOTLY_AVAILABLE = True
except ImportError:
    st.error("⚠️ Plotly tidak terinstall")
    PLOTLY_AVAILABLE = False
```

**Applied to all optional dependencies:**
- ✅ Plotly (visualization)
- ✅ Scikit-learn (predictions)
- ✅ PuLP (optimization)
- ✅ FPDF (PDF export)

---

### 2. **Conditional Rendering** ✅

Charts only render if Plotly is available:

```python
# Tab 4: Visualization
with tab4:
    if not PLOTLY_AVAILABLE:
        st.error("Plotly tidak tersedia")
        st.info("Install dengan: pip install plotly")
    else:
        # Show all charts
        fig_energy = go.Figure(...)
        st.plotly_chart(fig_energy)
```

---

### 3. **Error Handling in Functions** ✅

All functions now handle missing dependencies:

#### predict_energy_consumption()
```python
def predict_energy_consumption(...):
    if not SKLEARN_AVAILABLE:
        return None
    try:
        # Prediction code
    except Exception as e:
        st.warning(f"Error: {str(e)}")
        return None
```

#### optimize_cooling()
```python
def optimize_cooling(...):
    if not PULP_AVAILABLE:
        return {"optimal_temp": 20.0, "status": "Not Available"}
    try:
        # Optimization code
    except Exception as e:
        return {"status": "Error"}
```

#### create_3d_thermal_model()
```python
def create_3d_thermal_model(...):
    if not PLOTLY_AVAILABLE:
        return None
    try:
        # 3D model code
    except Exception as e:
        return None
```

#### generate_pdf_report()
```python
def generate_pdf_report(...):
    if not FPDF_AVAILABLE:
        st.error("FPDF tidak terinstall")
        return None
    try:
        # PDF generation
    except Exception as e:
        return None
```

---

### 4. **New Installation Helpers** 📝

Created comprehensive installation documentation:

#### A. **INSTALL.md** (8KB)
- Step-by-step installation guide
- Troubleshooting for common errors
- Platform-specific solutions (Windows/Mac/Linux)
- Virtual environment setup
- Offline installation
- Alternative package sources

#### B. **check_dependencies.py** (3KB)
Script to verify all dependencies:

```bash
python check_dependencies.py
```

Output example:
```
✅ OK     streamlit    (REQUIRED)
✅ OK     pandas       (REQUIRED)
✅ OK     numpy        (REQUIRED)
✅ OK     plotly       (OPTIONAL)
⚠️ MISSING scikit-learn (OPTIONAL)
```

---

## How It Works Now

### Scenario 1: All Dependencies Installed ✅

```bash
pip install -r requirements.txt
streamlit run app.py
```

**Result:**
- ✅ All features work
- ✅ Charts display
- ✅ Predictions available
- ✅ Optimization works
- ✅ PDF export enabled

---

### Scenario 2: Core Only (No Plotly) ⚠️

```bash
pip install streamlit pandas numpy
streamlit run app.py
```

**Result:**
- ✅ App runs successfully
- ✅ Calculations work (PUE, WUE, CUE)
- ✅ Recommendations generated
- ✅ CSV export works
- ❌ No charts/graphs
- ❌ No 3D thermal model
- ⚠️ Warning messages shown

**User sees:**
```
⚠️ Plotly tidak terinstall. Jalankan: pip install plotly
ℹ️ Install Plotly untuk melihat chart perbandingan
```

---

### Scenario 3: Minimum Installation (Streamlit Only) ⚠️⚠️

```bash
pip install streamlit
streamlit run app.py
```

**Result:**
- ⚠️ App runs with errors
- ⚠️ Many warnings
- ❌ No data processing (needs pandas)
- ❌ No calculations (needs numpy)

**Not recommended - Core deps are required**

---

## Installation Recommendation

### Best Practice Order:

**1. Install Core (REQUIRED):**
```bash
pip install streamlit pandas numpy
```

**2. Verify Core:**
```bash
python check_dependencies.py
```

**3. Install Visualization (HIGHLY RECOMMENDED):**
```bash
pip install plotly
```

**4. Install Analytics (OPTIONAL):**
```bash
pip install scikit-learn pulp
```

**5. Install Export (OPTIONAL):**
```bash
pip install openpyxl fpdf
```

**Or install everything at once:**
```bash
pip install -r requirements.txt
```

---

## Feature Matrix

| Feature | Core Only | + Plotly | + ML/Opt | Full Install |
|---------|-----------|----------|----------|--------------|
| PUE/WUE/CUE Calc | ✅ | ✅ | ✅ | ✅ |
| Recommendations | ✅ | ✅ | ✅ | ✅ |
| CSV Export | ✅ | ✅ | ✅ | ✅ |
| Charts/Graphs | ❌ | ✅ | ✅ | ✅ |
| 3D Thermal Model | ❌ | ✅ | ✅ | ✅ |
| Predictions | ❌ | ❌ | ✅ | ✅ |
| Optimization | ❌ | ❌ | ✅ | ✅ |
| Excel Export | ❌ | ❌ | ❌ | ✅ |
| PDF Export | ❌ | ❌ | ❌ | ✅ |

**Legend:**
- ✅ Available
- ❌ Not available
- ⚠️ Partial

---

## Testing the Fix

### Test 1: Core Only
```bash
pip install streamlit pandas numpy
streamlit run app.py
```
**Expected:** App runs, shows warnings about missing features

### Test 2: With Plotly
```bash
pip install streamlit pandas numpy plotly
streamlit run app.py
```
**Expected:** App runs, charts display, no Plotly warnings

### Test 3: Full Installation
```bash
pip install -r requirements.txt
streamlit run app.py
```
**Expected:** All features work, no warnings

### Test 4: Check Dependencies
```bash
python check_dependencies.py
```
**Expected:** Shows status of all packages

---

## User Experience

### Before Fix ❌
- App crashes immediately if Plotly not installed
- No error message explaining what's wrong
- User confused about what to do

### After Fix ✅
- App always runs (if core deps installed)
- Clear error messages: "Plotly tidak terinstall"
- Actionable instructions: "Jalankan: pip install plotly"
- Features gracefully degrade
- User can choose minimal vs full installation

---

## Files Modified

1. **app.py**
   - Added try-except for all imports
   - Added `*_AVAILABLE` flags
   - Conditional rendering for charts
   - Error handling in all functions

2. **README.md**
   - Updated installation instructions
   - Added reference to INSTALL.md
   - Added troubleshooting quick tips

3. **INDEX.md**
   - Added INSTALL.md to file list
   - Added check_dependencies.py reference

---

## New Files Created

1. **INSTALL.md** (8KB)
   - Comprehensive installation guide
   - Platform-specific troubleshooting
   - Virtual environment setup
   - Offline installation

2. **check_dependencies.py** (3KB)
   - Automated dependency checker
   - Shows required vs optional
   - Clear status messages

3. **FIXES.md** (this file)
   - Documents the fix applied
   - Explains how it works
   - Testing procedures

---

## Quick Commands Reference

```bash
# Check what's installed
python check_dependencies.py

# Install core only
pip install streamlit pandas numpy

# Install with visualization
pip install streamlit pandas numpy plotly

# Install everything
pip install -r requirements.txt

# Run app
streamlit run app.py

# Verify app works
curl http://localhost:8501
```

---

## Troubleshooting Commands

```bash
# If pip not found
python -m pip install -r requirements.txt

# If permission denied (Linux/Mac)
pip install --user -r requirements.txt

# Clear cache and reinstall
pip cache purge
pip install --no-cache-dir -r requirements.txt

# Check Python version
python --version

# Check pip version
pip --version

# List installed packages
pip list

# Show package details
pip show plotly
```

---

## Success Criteria

✅ **Fix is successful if:**

1. App runs with just `streamlit pandas numpy`
2. Clear warnings shown for missing optional deps
3. All features work when deps installed
4. No crashes due to missing imports
5. User gets actionable error messages
6. check_dependencies.py reports correctly

---

## Verification Steps

**1. Clean Environment Test:**
```bash
# Create fresh virtual environment
python -m venv test_env
source test_env/bin/activate  # Linux/Mac
# test_env\Scripts\activate  # Windows

# Install core only
pip install streamlit pandas numpy

# Run app
streamlit run app.py

# Expected: App runs, shows warnings
```

**2. Full Install Test:**
```bash
pip install -r requirements.txt
python check_dependencies.py
streamlit run app.py

# Expected: All green, no warnings
```

---

## Support

**If you still have errors:**

📧 **Email:** aryhharyanto@proton.me  
📝 **Subject:** "Import Error - [Describe Issue]"

**Include:**
- Output dari `python check_dependencies.py`
- Output dari `pip list`
- Complete error message
- Operating system

---

## Summary

**Problem:** Import errors crashed app  
**Solution:** Graceful degradation with clear messages  
**Result:** App works with minimal deps, scales with full install  
**User Experience:** Clear, actionable, no confusion  

**Status:** ✅ FIXED

---

**Last Updated:** 2026-01-29  
**Fix Version:** 1.0.1  
**Author:** Ary HH
