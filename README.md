# 🌱 AI Data Center Eco Optimizer

**Optimalisasi Efisiensi Energi, Air, dan Karbon untuk Data Center AI**

## 📋 Deskripsi

AI Data Center Eco Optimizer adalah web app berbasis Python yang dirancang untuk menghitung estimasi efisiensi energi, air, karbon, dan memberikan rekomendasi optimalisasi untuk data center khusus AI (high-density). Tool ini mengintegrasikan pemantauan real-time, analitik prediktif, dan optimasi berbasis AI untuk membantu pengelola data center meningkatkan sustainability dan compliance ESG.

## 🎯 Visi Project

Tools ini bertujuan untuk:
- ✅ Meningkatkan efisiensi dan sustainability data center AI di Indonesia
- ✅ Membantu pengelola optimasi energi, air, dan karbon untuk kepatuhan ESG
- ✅ Edukasi tentang best practices pengelolaan data center hijau
- ✅ Kritik kebijakan dan advokasi untuk infrastruktur digital berkelanjutan

## ✨ Fitur Utama

### 1. Modul Pemantauan Energi
- **PUE (Power Usage Effectiveness):** Rasio total facility energy terhadap IT equipment energy
- **rPUE (Real-time PUE):** Monitoring PUE dengan interval per menit
- **Server Utilization Rate:** Tracking CPU/GPU utilization untuk AI workloads

### 2. Modul Manajemen Air
- **WUE (Water Usage Effectiveness):** Konsumsi air per kWh IT energy
- **Water Quality Index:** Monitoring pH dan mineral level untuk mencegah kerak/korosi
- **Water Sources Management:** Rasio potable vs reclaimed water

### 3. Modul Jejak Karbon & Emisi
- **CUE (Carbon Usage Effectiveness):** Emisi CO2e per kWh IT energy
- **Scope 1, 2, 3 Emissions:** Tracking emisi langsung, tidak langsung, dan rantai pasok
- **Carbon Offset Program:** Tracking pengurangan emisi dari renewable energy

### 4. Modul AI Data Center (High-Density)
- **Liquid Cooling Management:** Monitoring suhu inlet/outlet untuk pendingin chip/server
- **Rack Density Optimization:** Tracking density >30-100kW untuk AI workloads
- **AI Workload Intensity:** Diferensiasi energi training vs inference

### 5. Fitur Analitik & Optimalisasi (Python-Powered)
- **Predictive Analytics:** Ramalan konsumsi energi menggunakan Scikit-learn
- **Auto-Tuning Optimization:** Optimasi setpoint cooling menggunakan PuLP
- **Benchmarking:** Perbandingan dengan industry best practice (Google DC, Uptime Institute)
- **Multi-Year Projection:** Prediksi degradasi efisiensi 1-10 tahun

### 6. Visualisasi & Decision Making
- **Interactive Dashboard:** Real-time charts dan graphs menggunakan Plotly
- **3D Thermal Model:** Visualisasi distribusi thermal di racks
- **What-If Scenario Simulation:** Slider interaktif untuk testing berbagai skenario
- **Threshold Alerts:** Warning otomatis untuk PUE >1.5 atau WUE >3 L/kWh

### 7. Export & Reporting
- **CSV/Excel Export:** Download hasil analisis dalam format spreadsheet
- **PDF Report:** Generate comprehensive report dengan charts dan recommendations
- **ESG Compliance Report:** Automated compliance check terhadap standar ESG

## 🚀 Cara Menjalankan Locally

### Prerequisites
- Python 3.8 atau lebih tinggi
- pip (Python package manager)

### Instalasi

1. Clone atau download repository ini

2. **Check dependencies** (opsional, untuk verifikasi):
```bash
python check_dependencies.py
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

**Jika ada error instalasi**, lihat [INSTALL.md](INSTALL.md) untuk troubleshooting lengkap.

**Install minimum (core only)**:
```bash
pip install streamlit pandas numpy
```

4. Jalankan aplikasi:
```bash
streamlit run app.py
```

5. Buka browser dan akses:
```
http://localhost:8501
```

### Troubleshooting

**Error "No module named 'plotly'"?**
```bash
pip install plotly
```

**Semua fitur tidak tersedia?**
```bash
pip install -r requirements.txt
```

**Masih error?** Baca [INSTALL.md](INSTALL.md) untuk panduan lengkap.

## 📊 Cara Menggunakan

### Input Parameter

1. **Modul Energi:**
   - Masukkan IT Load (konsumsi server/penyimpanan/jaringan)
   - Masukkan Facility Load (pendinginan, pencahayaan, UPS)
   - Set target PUE dan monitoring interval

2. **Modul Air:**
   - Set WUE target dan water loss per cycle
   - Input pH level dan mineral level
   - Set rasio potable vs reclaimed water

3. **Modul Karbon:**
   - Input CUE target dan grid carbon intensity
   - Masukkan Scope 1, 2, 3 emissions
   - Set carbon offset percentage

4. **Modul AI Data Center:**
   - Input cooling temperature (inlet/outlet)
   - Set rack density dan AI workload type
   - Input jumlah GPU dan operating hours

### Analisis Hasil

Aplikasi akan menampilkan:
- **Key Metrics:** PUE, WUE, CUE, Sustainability Score (0-100)
- **Economic Analysis:** Konsumsi energi/air, biaya tahunan, potensi penghematan
- **Carbon Footprint:** Total emisi, net emisi setelah offset, tree equivalent
- **ESG Compliance:** Automated check terhadap 5 kriteria sustainability
- **Uncertainty Analysis:** Confidence interval ±10% berdasarkan variasi grid/cuaca

### Rekomendasi

Sistem akan memberikan actionable recommendations berdasarkan prioritas:
- **HIGH:** Isu kritis yang perlu immediate action
- **MEDIUM:** Improvement opportunities dengan ROI tinggi
- **LOW:** Optimization suggestions untuk long-term efficiency

### Visualisasi

Explore berbagai chart dan graph:
- Energy/Water/Carbon breakdown
- Scope emissions distribution (pie chart)
- Multi-year projection (line charts)
- 3D thermal model visualization

### Simulasi Skenario

Gunakan What-If simulator untuk:
- Test dampak perubahan IT Load atau Facility Load
- Simulate impact dari renewable energy adoption
- Explore optimal rack density configuration
- Compare actual vs optimized scenarios

### Export

Download hasil analisis dalam format:
- **CSV:** Raw data untuk further analysis
- **Excel:** Multi-sheet workbook dengan summary, recommendations, projections
- **PDF:** Professional report dengan charts dan insights

## 📐 Formula & Metodologi

### PUE (Power Usage Effectiveness)
```
PUE = Total Facility Energy / IT Equipment Energy
```
- Best Practice: PUE < 1.2
- Industry Average: PUE ~1.5
- Google Data Center: PUE ~1.1

### WUE (Water Usage Effectiveness)
```
WUE = Total Annual Water (L) / IT Energy (kWh)
```
- Best Practice: WUE < 2.5 L/kWh
- Includes evaporation loss and water quality adjustment

### CUE (Carbon Usage Effectiveness)
```
CUE = Total CO2e Emissions (kg) / IT Energy (kWh)
```
- Incorporates Scope 1, 2, 3 emissions
- Adjusted for carbon offset programs

### Sustainability Score
```
Score = 100 - (PUE-1)*20 - WUE*10 - CUE*30
```
- Range: 0-100 (higher is better)
- Weighted formula considering PUE, WUE, CUE impact

### Referensi Standar
- ASHRAE TC 9.9 (Thermal Guidelines)
- Uptime Institute (PUE Benchmarking)
- The Green Grid (WUE, CUE Metrics)
- GHG Protocol (Scope 1/2/3 Emissions)

## 🔮 Future Development Roadmap

### Planned Integrations
- **Weather API:** Real-time weather data dari BMKG untuk prediksi cooling
- **Sensor Integration:** MQTT/Modbus/SNMP data ingestion dari PDU/sensors
- **Geospatial Analysis:** Regional grid intensity mapping
- **Google Drive/Slack:** Automated reporting dan alerts
- **Machine Learning:** Advanced predictive models untuk anomaly detection

### Planned Features
- Multi-data center comparison dashboard
- Time-series analysis dengan seasonal decomposition
- Cost-benefit analysis dengan NPV/IRR calculation
- Automated ESG report generation (GRI, SASB standards)
- Mobile app version untuk monitoring on-the-go

## ⚠️ Disclaimer

**Estimasi Kasar:** Hasil perhitungan tool ini adalah estimasi berdasarkan formula standar industri dan asumsi umum. Tool ini **BUKAN pengganti audit profesional** yang komprehensif dari certified energy auditor atau sustainability consultant.

Untuk implementasi real di production data center, disarankan:
1. Konsultasi dengan ahli HVAC dan data center infrastructure
2. Audit profesional dari certified energy manager (CEM)
3. Validasi dengan actual metering data dari PDU/UPS
4. Compliance review dengan standar ISO 50001 (Energy Management)

## 📧 Kontak

**Author:** Ary HH  
**Email:** aryhharyanto@proton.me  
**Purpose:** Untuk perhitungan eco data center AI

## 📄 Lisensi

**Non-Open-Source Tool**

Tool ini adalah proprietary software dan tidak tersedia untuk kolaborasi open-source atau kontribusi komunitas. All rights reserved.

Penggunaan tool ini untuk tujuan komersial atau redistribusi memerlukan izin tertulis dari author.

---

© 2026 AI Data Center Eco Optimizer. Created by Ary HH.
