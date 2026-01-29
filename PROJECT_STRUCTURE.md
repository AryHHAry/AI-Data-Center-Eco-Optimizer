# 📁 Project Structure - AI Data Center Eco Optimizer

## Directory Overview

```
ai-datacenter-eco-optimizer/
├── 📄 app.py                      # Main Streamlit application
├── 📄 requirements.txt            # Python dependencies
├── 📄 README.md                   # Project documentation
├── 📄 LICENSE.txt                 # Proprietary license
├── 📄 .gitignore                  # Git ignore patterns
│
├── 📁 .streamlit/                 # Streamlit configuration
│   └── config.toml                # Theme and server settings
│
├── 📄 DEPLOYMENT.md               # Deployment guide (Streamlit Cloud, Heroku, etc.)
├── 📄 USAGE_GUIDE.md              # Detailed usage instructions
├── 📄 CHANGELOG.md                # Version history and updates
├── 📄 PROJECT_STRUCTURE.md        # This file
│
├── 📄 test_app.py                 # Unit tests
├── 📄 example_data.json           # Sample scenarios for testing
│
└── 📁 docs/ (optional)            # Additional documentation
    ├── screenshots/               # UI screenshots
    ├── benchmarks/                # Performance benchmarks
    └── case_studies/              # Real-world examples
```

## File Descriptions

### Core Application Files

#### `app.py` (39KB)
**Main application file** containing:

- **UI Components:**
  - Multi-tab interface (Input, Results, Recommendations, Visualization, Scenario)
  - Custom CSS styling with dark theme
  - Responsive layout and mobile-friendly design
  - Multi-language support (Indonesian/English)

- **Core Modules:**
  - Modul Pemantauan Energi (Energy monitoring)
  - Modul Manajemen Air (Water management)
  - Modul Jejak Karbon & Emisi (Carbon footprint)
  - Modul AI Data Center (High-density AI workloads)

- **Calculation Functions:**
  - `calculate_pue()` - Power Usage Effectiveness
  - `calculate_wue()` - Water Usage Effectiveness
  - `calculate_cue()` - Carbon Usage Effectiveness
  - `calculate_sustainability_score()` - Overall score (0-100)

- **Analytics Functions:**
  - `predict_energy_consumption()` - ML-based forecasting
  - `optimize_cooling()` - PuLP optimization
  - `generate_recommendations()` - Actionable insights

- **Visualization Functions:**
  - `create_3d_thermal_model()` - 3D rack thermal visualization
  - Plotly charts for breakdowns and trends
  - Multi-year projection graphs

- **Export Functions:**
  - CSV export (pandas)
  - Excel export (multi-sheet)
  - PDF report generation (FPDF)

**Dependencies:**
```python
streamlit, pandas, numpy, plotly, scikit-learn, pulp, fpdf, openpyxl
```

**Entry Point:**
```bash
streamlit run app.py
```

---

#### `requirements.txt` (121 bytes)
**Python package dependencies:**

```
streamlit==1.31.0       # Web app framework
pandas==2.1.4           # Data manipulation
numpy==1.26.3           # Numerical computing
plotly==5.18.0          # Interactive visualizations
scikit-learn==1.3.2     # Machine learning (predictions)
pulp==2.7.0             # Linear programming (optimization)
fpdf==1.7.2             # PDF generation
openpyxl==3.1.2         # Excel file handling
```

**Installation:**
```bash
pip install -r requirements.txt
```

---

### Configuration Files

#### `.streamlit/config.toml` (251 bytes)
**Streamlit application configuration:**

```toml
[theme]
primaryColor = "#00f5a0"              # Cyan-green accent
backgroundColor = "#0a0e27"           # Dark navy background
secondaryBackgroundColor = "#1a1f3a"  # Lighter navy
textColor = "#e0e6ed"                 # Light text
font = "sans serif"

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
```

**Purpose:** Defines the professional dark theme and server settings.

---

#### `.gitignore` (529 bytes)
**Git version control ignore patterns:**

```gitignore
# Python artifacts
__pycache__/
*.pyc
*.egg-info/

# Virtual environments
venv/
env/

# IDE files
.vscode/
.idea/
*.swp

# OS files
.DS_Store
Thumbs.db

# Secrets
.streamlit/secrets.toml
.env

# Data files
*.csv
*.xlsx
*.pdf
data/
outputs/
```

---

### Documentation Files

#### `README.md` (7.9KB)
**Main project documentation** covering:

1. **Project Description**
   - What the tool does
   - Vision and purpose
   - Target users

2. **Features Overview**
   - All 7 modules explained
   - Key capabilities
   - Technology stack

3. **Installation Instructions**
   - Prerequisites
   - Step-by-step setup
   - How to run locally

4. **Basic Usage Guide**
   - Quick start
   - Input parameters
   - Interpreting results

5. **Formula & Methodology**
   - PUE, WUE, CUE formulas
   - Reference standards
   - Calculation details

6. **Future Roadmap**
   - Planned integrations
   - Upcoming features
   - Technical improvements

7. **Contact & License**
   - Author information
   - Support channels
   - License terms

---

#### `USAGE_GUIDE.md` (14.8KB)
**Comprehensive usage documentation:**

1. **Quick Start**
   - For beginners
   - For advanced users

2. **Input Parameter Guide**
   - Detailed explanation of each parameter
   - Typical values and ranges
   - Measurement tips
   - Best practices

3. **Interpretasi Hasil**
   - How to read metrics
   - Benchmarks and thresholds
   - What good/bad looks like

4. **Use Cases & Scenarios**
   - New DC planning
   - Existing DC optimization
   - ESG compliance reporting
   - AI workload migration

5. **Best Practices**
   - Data collection
   - Analysis approach
   - Optimization strategy
   - Reporting guidelines

6. **FAQ**
   - Common questions
   - Troubleshooting
   - Technical explanations

---

#### `DEPLOYMENT.md` (5.0KB)
**Deployment guide for various platforms:**

1. **Streamlit Cloud**
   - Step-by-step deployment
   - GitHub integration
   - Environment configuration
   - Custom domain setup

2. **Alternative Platforms**
   - Heroku
   - Railway
   - Google Cloud Run
   - AWS EC2

3. **Monitoring & Maintenance**
   - Logs access
   - Performance monitoring
   - Update procedures

4. **Troubleshooting**
   - Common deployment issues
   - Memory optimization
   - Performance tuning

5. **Security Best Practices**
   - Secrets management
   - Input validation
   - HTTPS enforcement

---

#### `CHANGELOG.md` (8.8KB)
**Version history and updates:**

1. **Current Version (v1.0.0)**
   - Complete feature list
   - All modules documented
   - Known limitations

2. **Future Roadmap**
   - Planned integrations
   - New features
   - Technical improvements

3. **Version History**
   - Release dates
   - Major changes
   - Breaking changes

---

#### `LICENSE.txt` (5.0KB)
**Proprietary software license:**

- Grant of license
- Usage restrictions
- Intellectual property rights
- No warranty clause
- Liability limitations
- Commercial licensing terms
- Third-party components

**Key Points:**
- Non-open-source
- Personal/educational use permitted
- Commercial use requires license
- No redistribution allowed

---

### Testing & Examples

#### `test_app.py` (9.4KB)
**Comprehensive unit test suite:**

**Test Classes:**

1. **TestEcoOptimizer**
   - Core calculation functions
   - Formula accuracy
   - Edge cases handling

2. **TestBenchmarks**
   - Industry standard validation
   - Google DC comparison
   - Uptime Institute benchmarks

3. **TestEdgeCases**
   - Boundary conditions
   - Zero values
   - Extreme scenarios

4. **TestFormulas**
   - Mathematical accuracy
   - Standard compliance
   - Cross-validation

5. **TestRealisticScenarios**
   - Small DC
   - AI DC
   - Tropical climate

**Running Tests:**
```bash
python test_app.py
```

**Expected Output:**
```
Test run: 25+ tests
Successes: 25
Failures: 0
Errors: 0
```

---

#### `example_data.json` (11.2KB)
**Sample scenarios for testing:**

**Contains 5 Realistic Scenarios:**

1. **Small Traditional Data Center**
   - 50 racks, 250kW IT load
   - Air cooling, PUE ~1.6
   - Jakarta location

2. **Modern AI Data Center**
   - 200 racks, 4000kW IT load
   - Liquid cooling, PUE ~1.2
   - Surabaya location

3. **Hyperscale Cloud Provider**
   - 500+ racks, 10000kW IT load
   - Advanced cooling, PUE <1.2
   - Bali location

4. **Legacy DC - Needs Upgrade**
   - 80 racks, 500kW IT load
   - Inefficient cooling, PUE ~2.0
   - Medan location

5. **Edge Computing Facility**
   - 10 racks, 100kW IT load
   - Moderate efficiency, PUE ~1.4
   - Bandung location

**Also Includes:**
- Industry benchmarks
- Real-world examples (Google, Microsoft, Facebook)
- Formula references
- Regional context notes

**Usage:**
```python
import json

with open('example_data.json', 'r') as f:
    scenarios = json.load(f)

# Load scenario into app
scenario = scenarios['scenarios'][0]
```

---

## Development Workflow

### Local Development

```bash
# 1. Clone/download project
git clone <repository-url>
cd ai-datacenter-eco-optimizer

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests
python test_app.py

# 5. Run application
streamlit run app.py

# 6. Open browser
# http://localhost:8501
```

### Adding New Features

1. **Update `app.py`**
   - Add new functions
   - Update UI components
   - Integrate with existing modules

2. **Update Tests**
   - Add test cases in `test_app.py`
   - Ensure all tests pass

3. **Update Documentation**
   - Update `README.md` with feature description
   - Add usage examples to `USAGE_GUIDE.md`
   - Update `CHANGELOG.md` with changes

4. **Version Control**
   - Commit changes with clear message
   - Tag releases (v1.1.0, v1.2.0, etc.)

---

## Code Organization

### app.py Structure

```python
# 1. IMPORTS (lines 1-20)
import streamlit as st
import pandas as pd
import numpy as np
# ... more imports

# 2. PAGE CONFIG (lines 22-27)
st.set_page_config(...)

# 3. CUSTOM CSS (lines 29-150)
st.markdown("""<style>...</style>""")

# 4. UTILITY FUNCTIONS (lines 152-400)
def calculate_pue(...):
    ...

def calculate_wue(...):
    ...

# 5. SESSION STATE INIT (lines 402-420)
if 'language' not in st.session_state:
    st.session_state.language = 'id'

# 6. UI COMPONENTS (lines 422-1200)
# Header
# Vision box
# Warning
# Main tabs

# 7. CALCULATIONS (lines 1202-1400)
# Process inputs
# Perform calculations
# Generate results

# 8. TABS CONTENT (lines 1402-end)
# Tab 1: Input
# Tab 2: Results
# Tab 3: Recommendations
# Tab 4: Visualization
# Tab 5: Scenario

# 9. FOOTER (last 20 lines)
st.markdown("""<div class="footer">...</div>""")
```

---

## Customization Guide

### Changing Theme Colors

Edit `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#YOUR_COLOR"      # Accent color
backgroundColor = "#YOUR_COLOR"   # Background
secondaryBackgroundColor = "#YOUR_COLOR"
textColor = "#YOUR_COLOR"
```

### Adding New Metrics

1. Add calculation function:
```python
def calculate_new_metric(param1, param2):
    return param1 * param2
```

2. Add to UI:
```python
new_metric = st.number_input("New Metric", value=10.0)
```

3. Display result:
```python
st.metric("New Metric Result", f"{result:.2f}")
```

### Adding New Visualizations

```python
import plotly.graph_objects as go

fig = go.Figure(data=[...])
fig.update_layout(...)
st.plotly_chart(fig, use_container_width=True)
```

---

## Performance Optimization

### Caching Strategy

```python
@st.cache_data(ttl=3600)  # Cache for 1 hour
def expensive_calculation(param):
    # Heavy computation
    return result
```

### Memory Management

- Clear cache periodically
- Use generators for large datasets
- Optimize Plotly figures (reduce data points)

### Loading Time

- Lazy load heavy libraries
- Use `st.spinner()` for long operations
- Implement pagination for large tables

---

## Deployment Checklist

- [ ] All tests passing (`python test_app.py`)
- [ ] Dependencies listed in `requirements.txt`
- [ ] `.streamlit/config.toml` configured
- [ ] `.gitignore` excludes secrets
- [ ] README.md updated
- [ ] CHANGELOG.md version bumped
- [ ] LICENSE.txt included
- [ ] GitHub repository created (if applicable)
- [ ] Streamlit Cloud deployment tested
- [ ] Custom domain configured (optional)

---

## Maintenance Tasks

### Weekly
- Monitor error logs
- Check resource usage
- Review user feedback

### Monthly
- Update dependencies
- Run security audit
- Backup data

### Quarterly
- Performance review
- Feature prioritization
- Documentation update

---

## Support & Contact

**Author:** Ary HH  
**Email:** aryhharyanto@proton.me  
**Purpose:** Perhitungan eco data center AI  

**For Issues:**
- Bug reports: Email with reproduction steps
- Feature requests: Email with use case description
- General questions: Check USAGE_GUIDE.md first

---

**Last Updated:** 2026-01-29  
**Version:** 1.0.0  
**Document Status:** Complete
