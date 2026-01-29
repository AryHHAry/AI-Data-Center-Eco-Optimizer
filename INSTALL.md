# 🔧 Installation Guide - AI Data Center Eco Optimizer

## Quick Install (Recommended)

```bash
pip install -r requirements.txt
```

Jika ada error, ikuti **Troubleshooting** di bawah.

---

## Step-by-Step Installation

### 1. Prerequisites

**Required:**
- Python 3.8 atau lebih tinggi
- pip (Python package manager)

**Check versi Python:**
```bash
python --version
# atau
python3 --version
```

**Check pip:**
```bash
pip --version
# atau
pip3 --version
```

---

### 2. Install Dependencies Satu Per Satu

Jika `pip install -r requirements.txt` gagal, install satu per satu:

#### Core Dependencies (WAJIB)

```bash
# 1. Streamlit (Web Framework) - WAJIB
pip install streamlit==1.31.0

# 2. Pandas (Data Processing) - WAJIB
pip install pandas==2.1.4

# 3. NumPy (Numerical Computing) - WAJIB
pip install numpy==1.26.3
```

#### Visualization (SANGAT DIREKOMENDASIKAN)

```bash
# 4. Plotly (Interactive Charts) - Untuk visualisasi
pip install plotly==5.18.0
```

**Tanpa Plotly:** Aplikasi tetap jalan, tapi tidak ada chart/graph.

#### Analytics & Optimization (OPSIONAL)

```bash
# 5. Scikit-learn (Machine Learning) - Untuk prediksi
pip install scikit-learn==1.3.2

# 6. PuLP (Optimization) - Untuk optimasi cooling
pip install pulp==2.7.0
```

**Tanpa ini:** Fitur prediksi dan optimasi tidak tersedia, tapi perhitungan utama tetap jalan.

#### Export Features (OPSIONAL)

```bash
# 7. OpenPyXL (Excel Export)
pip install openpyxl==3.1.2

# 8. FPDF (PDF Export)
pip install fpdf==1.7.2
```

**Tanpa ini:** Export PDF/Excel tidak tersedia, tapi CSV tetap bisa.

---

### 3. Verify Installation

```bash
# Test import semua library
python -c "import streamlit; print('Streamlit OK')"
python -c "import pandas; print('Pandas OK')"
python -c "import numpy; print('NumPy OK')"
python -c "import plotly; print('Plotly OK')"
python -c "import sklearn; print('Scikit-learn OK')"
python -c "import pulp; print('PuLP OK')"
python -c "import openpyxl; print('OpenPyXL OK')"
python -c "import fpdf; print('FPDF OK')"
```

Jika ada yang gagal, install ulang library tersebut.

---

## 🚨 Troubleshooting

### Error: "No module named 'plotly'"

**Solusi:**
```bash
pip install plotly
```

Jika masih error:
```bash
pip install --upgrade pip
pip install plotly --no-cache-dir
```

---

### Error: "Microsoft Visual C++ required" (Windows)

**Penyebab:** Beberapa package butuh C++ compiler

**Solusi:**
1. Download **Microsoft C++ Build Tools**:
   https://visualstudio.microsoft.com/visual-cpp-build-tools/

2. Install dengan pilihan "Desktop development with C++"

3. Restart terminal dan install ulang:
   ```bash
   pip install -r requirements.txt
   ```

**Alternatif (Windows):**
```bash
# Install versi pre-compiled
pip install --only-binary :all: scikit-learn
```

---

### Error: "Command 'gcc' failed" (Linux/Mac)

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3-dev build-essential
pip install -r requirements.txt
```

**Linux (CentOS/RHEL):**
```bash
sudo yum install python3-devel gcc
pip install -r requirements.txt
```

**Mac:**
```bash
xcode-select --install
pip install -r requirements.txt
```

---

### Error: "Permission denied"

**Linux/Mac:**
```bash
# Gunakan user install
pip install --user -r requirements.txt
```

**Atau gunakan virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
# atau
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

---

### Error: "pip is not recognized"

**Windows:**
```bash
python -m pip install -r requirements.txt
```

**Linux/Mac:**
```bash
python3 -m pip install -r requirements.txt
```

---

### Warning tentang versi Python

Jika Python < 3.8:
```bash
# Upgrade Python terlebih dahulu
# Windows: Download dari python.org
# Linux: 
sudo apt-get install python3.10
# Mac:
brew install python@3.10
```

---

## 🎯 Minimum Installation (Core Only)

Jika hanya ingin fitur dasar (tanpa chart/ML):

```bash
pip install streamlit pandas numpy
```

**Fitur yang tersedia:**
✅ Perhitungan PUE, WUE, CUE
✅ Sustainability Score
✅ Recommendations
✅ CSV Export

**Fitur yang TIDAK tersedia:**
❌ Interactive Charts
❌ 3D Thermal Model
❌ Predictive Analytics
❌ Optimization
❌ PDF Export

---

## 🌟 Full Installation (All Features)

Untuk semua fitur lengkap:

```bash
pip install streamlit==1.31.0 \
            pandas==2.1.4 \
            numpy==1.26.3 \
            plotly==5.18.0 \
            scikit-learn==1.3.2 \
            pulp==2.7.0 \
            openpyxl==3.1.2 \
            fpdf==1.7.2
```

---

## 🐍 Virtual Environment (Recommended)

### Why use virtual environment?
- Isolated dependencies
- No conflicts with system packages
- Easy to clean up

### Setup:

**Windows:**
```bash
# Create venv
python -m venv venv

# Activate
venv\Scripts\activate

# Install
pip install -r requirements.txt

# Run app
streamlit run app.py

# Deactivate when done
deactivate
```

**Linux/Mac:**
```bash
# Create venv
python3 -m venv venv

# Activate
source venv/bin/activate

# Install
pip install -r requirements.txt

# Run app
streamlit run app.py

# Deactivate when done
deactivate
```

---

## 📦 Alternative: Conda Environment

Jika menggunakan Anaconda:

```bash
# Create environment
conda create -n dc-optimizer python=3.10

# Activate
conda activate dc-optimizer

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

---

## ✅ Post-Installation Check

### 1. Run the app:
```bash
streamlit run app.py
```

### 2. Check in browser:
- App should open at `http://localhost:8501`
- No error messages in terminal
- All tabs accessible

### 3. Test features:
- [ ] Input parameters work
- [ ] Results display correctly
- [ ] Charts appear (if Plotly installed)
- [ ] Export works (CSV minimum)

---

## 🔄 Update Dependencies

Untuk update ke versi terbaru:

```bash
pip install --upgrade -r requirements.txt
```

Atau update satu per satu:
```bash
pip install --upgrade streamlit
pip install --upgrade plotly
# etc.
```

---

## 🗑️ Uninstall

```bash
# Uninstall semua dependencies
pip uninstall -r requirements.txt -y

# Atau hapus virtual environment
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows
```

---

## 💡 Tips

### Tip 1: Check Package Versions
```bash
pip list | grep streamlit
pip list | grep plotly
```

### Tip 2: Freeze Current Environment
```bash
pip freeze > requirements-frozen.txt
```

### Tip 3: Use pip-tools for Dependency Management
```bash
pip install pip-tools
pip-compile requirements.txt
```

### Tip 4: Offline Installation
```bash
# Download packages
pip download -r requirements.txt -d ./packages

# Install offline
pip install --no-index --find-links=./packages -r requirements.txt
```

---

## 🆘 Still Having Issues?

### 1. Check Python Path
```bash
which python  # Linux/Mac
where python  # Windows
```

### 2. Check pip Path
```bash
which pip  # Linux/Mac
where pip  # Windows
```

### 3. Reinstall pip
```bash
python -m ensurepip --upgrade
```

### 4. Clear pip Cache
```bash
pip cache purge
pip install -r requirements.txt --no-cache-dir
```

### 5. Use Alternative pip Source (China/Asia)
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

## 📧 Need Help?

Jika masih ada error setelah mengikuti panduan ini:

**Email:** aryhharyanto@proton.me

**Subject:** "Installation Issue - [Your Error Message]"

**Include:**
- Operating System (Windows/Mac/Linux)
- Python version (`python --version`)
- Error message (copy-paste lengkap)
- Output dari `pip list`

**Response time:** 1-2 business days

---

## 🎉 Ready to Go!

Setelah instalasi berhasil:

1. ✅ Read [QUICK_START.md](QUICK_START.md)
2. ✅ Run `streamlit run app.py`
3. ✅ Open `http://localhost:8501`
4. ✅ Start optimizing!

---

**Last Updated:** 2026-01-29  
**Version:** 1.0.0  
**Author:** Ary HH
