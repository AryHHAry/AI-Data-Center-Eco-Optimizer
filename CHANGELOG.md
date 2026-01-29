# Changelog

All notable changes to AI Data Center Eco Optimizer will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.1] - 2026-01-29

### Fixed
- **Import Error Handling** - App no longer crashes if optional dependencies are missing
  - Added try-except blocks for all imports (Plotly, Scikit-learn, PuLP, FPDF)
  - Implemented graceful degradation - core features work without optional deps
  - Added clear error messages with actionable instructions
  - Conditional rendering for features that require specific libraries

### Added
- **INSTALL.md** - Comprehensive installation guide with troubleshooting
  - Step-by-step installation instructions
  - Platform-specific solutions (Windows/Mac/Linux)
  - Virtual environment setup guide
  - Common error solutions
  - Minimum vs full installation options

- **check_dependencies.py** - Automated dependency checker script
  - Verifies all required and optional packages
  - Shows clear status for each dependency
  - Provides installation commands for missing packages
  - Run with: `python check_dependencies.py`

- **FIXES.md** - Documentation of import error fix
  - Detailed explanation of the problem and solution
  - Feature matrix showing what works with different installations
  - Testing procedures
  - Troubleshooting guide

### Changed
- **app.py** - All import statements now use error handling
  - `PLOTLY_AVAILABLE`, `SKLEARN_AVAILABLE`, `PULP_AVAILABLE`, `FPDF_AVAILABLE` flags
  - Functions return gracefully if dependencies missing
  - Visualizations show helpful messages when libraries unavailable

- **README.md** - Updated installation section
  - Added reference to INSTALL.md for detailed instructions
  - Added quick troubleshooting tips
  - Added check_dependencies.py usage

- **INDEX.md** - Updated file listing
  - Added INSTALL.md to essential files
  - Added check_dependencies.py reference

### User Experience Improvements
- App now works with minimal installation (`streamlit pandas numpy`)
- Clear warnings shown for missing optional features
- Users can choose between minimal or full feature set
- No more confusing crashes - always gets actionable error messages

---

## [1.0.0] - 2026-01-29

### Added - Initial Release

#### Core Modules
- ⚡ **Modul Pemantauan Energi**
  - PUE (Power Usage Effectiveness) calculation
  - rPUE (Real-time PUE) monitoring
  - Server Utilization Rate tracking
  - IT Load vs Facility Load breakdown
  - Target PUE comparison

- 💧 **Modul Manajemen Air**
  - WUE (Water Usage Effectiveness) calculation
  - Water consumption tracking per cycle
  - Water quality index monitoring (pH, mineral level)
  - Potable vs reclaimed water ratio management
  - Water quality cost adjustment

- 🌍 **Modul Jejak Karbon & Emisi**
  - CUE (Carbon Usage Effectiveness) calculation
  - Scope 1, 2, 3 emissions tracking
  - Grid carbon intensity input
  - Carbon offset program tracking
  - Net carbon emissions calculation

- 🤖 **Modul AI Data Center (High-Density)**
  - Liquid cooling temperature management (inlet/outlet)
  - Rack density optimization (>30kW for AI)
  - AI workload type differentiation (training vs inference)
  - GPU count and power tracking
  - Operating hours configuration

#### Analytics & Optimization Features
- 🔮 **Predictive Analytics**
  - Energy consumption forecasting using Linear Regression (Scikit-learn)
  - 30-day ahead predictions
  - Historical data trend analysis
  
- 🎯 **Auto-Tuning Optimization**
  - Cooling system optimization using PuLP
  - Optimal temperature and facility load calculation
  - Constraint-based optimization for target PUE
  
- 📊 **Benchmarking**
  - Comparison vs Google Data Center (PUE ~1.1)
  - Industry best practice references
  - ESG compliance checking (5 criteria)
  
- 📈 **Multi-Year Projection**
  - 1-10 year efficiency degradation modeling
  - PUE, WUE, CUE trend projections
  - Sustainability score forecasting

#### Visualization Features
- 📉 **Interactive Charts** (Plotly)
  - Energy consumption breakdown (bar chart)
  - Carbon emissions distribution (pie chart)
  - Multi-year projection trends (line charts)
  - Real-time metric gauges
  
- 🌡️ **3D Thermal Model**
  - Rack-level thermal visualization
  - Temperature gradient display
  - Heat distribution mapping
  
- 🎨 **Dashboard Design**
  - Dark theme with cyan-green gradient accents
  - Responsive layout for mobile/desktop
  - Custom CSS styling with glassmorphism effects
  - Metric cards with delta indicators

#### Decision Making Tools
- 🔮 **What-If Scenario Simulation**
  - Interactive sliders for parameter adjustment
  - Real-time impact calculation
  - Comparison vs baseline (actual vs simulated)
  - Multi-variable sensitivity analysis
  
- ⚠️ **Threshold Alerts**
  - Automatic warnings for PUE >1.5
  - Water usage alerts for WUE >3 L/kWh
  - Carbon intensity notifications
  - ESG compliance status indicators
  
- 💡 **Actionable Recommendations**
  - Priority-based (HIGH, MEDIUM, LOW)
  - Category-specific (Energy, Water, Carbon, Cooling)
  - Impact estimation for each recommendation
  - Implementation guidance

#### Export & Reporting
- 📥 **Multi-Format Export**
  - CSV export (raw data)
  - Excel export (multi-sheet workbook with summary, recommendations, projections)
  - PDF report generation (with charts and metrics)
  - Download buttons for each format
  
- 📋 **Report Components**
  - Executive summary with key metrics
  - Detailed analysis breakdown
  - Recommendations list
  - Multi-year projections
  - ESG compliance status

#### User Interface
- 🌍 **Multi-Language Support**
  - Indonesian (default)
  - English (toggle option)
  - Language selector in header
  
- 🎨 **Professional Design**
  - Custom font pairing (Outfit + Space Mono)
  - Gradient color scheme (cyan-green on dark navy)
  - Smooth animations and transitions
  - Accessibility features (ARIA labels)
  
- 📱 **Responsive Layout**
  - Mobile-friendly interface
  - Tablet optimization
  - Desktop-first design
  - Touch-friendly controls

#### Documentation
- 📖 **Comprehensive Guides**
  - README.md with quick start
  - USAGE_GUIDE.md with detailed parameter explanations
  - DEPLOYMENT.md for Streamlit Cloud deployment
  - CHANGELOG.md for version tracking
  - LICENSE.txt (proprietary license)
  
- 🧪 **Testing Suite**
  - Unit tests for core calculations
  - Benchmark validation tests
  - Edge case handling tests
  - Formula accuracy tests
  - Realistic scenario tests

#### Technical Stack
- **Framework:** Streamlit 1.31.0
- **Data Processing:** Pandas 2.1.4, NumPy 1.26.3
- **Visualization:** Plotly 5.18.0
- **Machine Learning:** Scikit-learn 1.3.2
- **Optimization:** PuLP 2.7.0
- **Export:** FPDF 1.7.2, OpenPyXL 3.1.2

### Features Highlights

#### Formula Accuracy
- Based on ASHRAE TC 9.9 standards
- Uptime Institute benchmarks
- The Green Grid metrics (PUE, WUE, CUE)
- GHG Protocol for emissions tracking

#### Calculation Features
- ±10% uncertainty margins
- Confidence intervals for all metrics
- Water quality adjustment (pH, mineral)
- AI workload intensity multipliers (training 2x, inference 1x)
- Rack density impact on cooling
- Seasonal variation considerations

#### Performance Optimization
- Efficient data processing with NumPy/Pandas
- Lazy loading for heavy computations
- Cached calculations where appropriate
- Optimized Plotly visualizations

### Known Limitations

1. **Single Location Support**
   - Currently designed for single data center
   - Multi-DC aggregation requires manual consolidation

2. **Static Weather Data**
   - No real-time weather API integration
   - Weather condition selector uses preset values

3. **Simplified 3D Model**
   - Basic thermal visualization
   - Not physics-based CFD simulation

4. **Predictive Model**
   - Linear regression only (no advanced ML models)
   - Requires minimum 2 historical data points

### Security & Privacy
- No PII collection
- Anonymized usage statistics (future feature)
- Local computation (no server-side processing)
- Client-side data storage only

### Copyright & License
- Proprietary software (non-open-source)
- Copyright © 2026 Ary HH
- All rights reserved
- Contact: aryhharyanto@proton.me

---

## [Unreleased] - Future Roadmap

### Planned Features

#### Integrations
- [ ] BMKG Weather API integration for real-time climate data
- [ ] MQTT/Modbus/SNMP sensor integration
- [ ] Google Drive automated reporting
- [ ] Slack/Teams alerts and notifications
- [ ] PLN grid intensity API

#### Advanced Analytics
- [ ] LSTM/Prophet for time-series forecasting
- [ ] Anomaly detection using Isolation Forest
- [ ] Clustering for operational pattern analysis
- [ ] Seasonal decomposition (STL)
- [ ] Monte Carlo simulation for uncertainty

#### Features
- [ ] Multi-data center comparison dashboard
- [ ] Cost-benefit analysis with NPV/IRR
- [ ] Automated ESG report generation (GRI, SASB)
- [ ] Mobile app version
- [ ] Real-time streaming data support
- [ ] Historical data import (CSV/Excel)

#### Visualization
- [ ] Interactive Gantt chart for improvement timeline
- [ ] Sankey diagram for energy flow
- [ ] Heatmap for correlation analysis
- [ ] Geospatial mapping for regional comparison
- [ ] Animated trend visualizations

#### Optimization
- [ ] Multi-objective optimization (cost + carbon + efficiency)
- [ ] Genetic algorithm for configuration optimization
- [ ] Reinforcement learning for dynamic control
- [ ] Constraint programming for scheduling

#### Collaboration
- [ ] User accounts and authentication
- [ ] Team workspaces
- [ ] Shared dashboards
- [ ] Comments and annotations
- [ ] Version control for scenarios

#### Technical Improvements
- [ ] Database backend (PostgreSQL/MongoDB)
- [ ] REST API for external integrations
- [ ] WebSocket for real-time updates
- [ ] Caching layer (Redis)
- [ ] Containerization (Docker)
- [ ] CI/CD pipeline

### Version History

- **v1.0.0** (2026-01-29): Initial release with core modules
- **v0.9.0** (2026-01-20): Beta testing phase
- **v0.5.0** (2026-01-10): Alpha prototype

---

## Notes

### For Users
- Report bugs or request features via email: aryhharyanto@proton.me
- Check README.md for installation instructions
- Refer to USAGE_GUIDE.md for detailed parameter explanations

### For Developers
- Follow semantic versioning (MAJOR.MINOR.PATCH)
- Update CHANGELOG.md with every release
- Run tests before committing: `python test_app.py`
- Maintain backward compatibility where possible

### Attribution
Created by Ary HH (aryhharyanto@proton.me)  
Purpose: Perhitungan eco data center AI  
License: Proprietary (see LICENSE.txt)

---

**Last Updated:** 2026-01-29  
**Current Version:** 1.0.0  
**Status:** Production Ready
