# 📖 Panduan Penggunaan AI Data Center Eco Optimizer

## Daftar Isi

1. [Quick Start](#quick-start)
2. [Input Parameter Guide](#input-parameter-guide)
3. [Interpretasi Hasil](#interpretasi-hasil)
4. [Use Cases & Scenarios](#use-cases--scenarios)
5. [Best Practices](#best-practices)
6. [FAQ](#faq)

---

## Quick Start

### Untuk Pemula

1. **Jalankan aplikasi** (lihat README.md untuk instalasi)
2. **Mulai dengan default values** yang sudah tersedia
3. **Klik setiap tab** untuk explore fitur:
   - Tab 1: Input data data center Anda
   - Tab 2: Lihat hasil analisis
   - Tab 3: Baca rekomendasi
   - Tab 4: Explore visualisasi
   - Tab 5: Test berbagai skenario

### Untuk Advanced Users

1. **Input actual data** dari monitoring system Anda
2. **Bandingkan dengan benchmark** industry standard
3. **Gunakan scenario simulation** untuk planning
4. **Export hasil** untuk reporting ke management

---

## Input Parameter Guide

### ⚡ Modul Pemantauan Energi

#### IT Load (kW)
- **Definisi:** Total konsumsi daya IT equipment (servers, storage, networking)
- **Cara mengukur:** Ambil dari PDU monitoring atau UPS output
- **Typical values:**
  - Small DC (10-50 racks): 50-500 kW
  - Medium DC (50-200 racks): 500-2000 kW
  - Large DC (>200 racks): 2000-10000+ kW
- **Tips:** Gunakan average load, bukan peak load

#### Facility Load (kW)
- **Definisi:** Total konsumsi daya non-IT (cooling, lighting, UPS losses)
- **Components:**
  - CRAC/CRAH units: 40-60% dari facility load
  - UPS losses: 5-10%
  - Lighting: 1-3%
  - PDU losses: 2-5%
- **Typical ratio:** 30-100% dari IT load (tergantung efisiensi cooling)

#### Target PUE
- **Definisi:** Power Usage Effectiveness yang ingin dicapai
- **Industry benchmarks:**
  - World-class: 1.1-1.2 (Google, Facebook)
  - Good: 1.2-1.4
  - Average: 1.4-1.6
  - Poor: >1.6
- **Recommendation:** Set target 1.3-1.4 untuk data center baru di Indonesia

#### rPUE Monitoring Interval (menit)
- **Definisi:** Frekuensi monitoring real-time PUE
- **Recommendations:**
  - Critical systems: 1-5 menit
  - Production: 5-15 menit
  - Planning: 30-60 menit

#### Server Utilization Rate (%)
- **Definisi:** Average CPU/GPU usage
- **AI workload typical:**
  - Training: 70-95%
  - Inference: 40-70%
  - Mixed: 50-80%
- **Tips:** Cek dari monitoring tools (Prometheus, Grafana, DCIM)

---

### 💧 Modul Manajemen Air

#### WUE Target (L/kWh)
- **Definisi:** Water Usage Effectiveness target
- **Industry benchmarks:**
  - Excellent: <1.0 L/kWh (closed-loop, reclaimed water)
  - Good: 1.0-2.0 L/kWh
  - Average: 2.0-3.0 L/kWh
  - Poor: >3.0 L/kWh
- **Recommendation:** Target <2.0 untuk sustainability

#### Water Loss per Cycle (%)
- **Definisi:** Persentase air hilang karena evaporasi di cooling tower
- **Typical values:**
  - Cooling tower: 20-40%
  - Closed-loop chiller: 5-15%
  - Adiabatic cooling: 30-50%
- **Factors:** Humidity, temperature, airflow

#### Water pH Level
- **Definisi:** Acidity/alkalinity air cooling
- **Optimal range:** 6.5-8.5
- **Issues:**
  - pH <6.5: Korosi pada pipes
  - pH >8.5: Scale/kerak pada heat exchangers
- **Recommendation:** Monitor weekly, adjust dengan chemicals

#### Water Mineral Level
- **Options:**
  - **Low:** <150 ppm TDS (recommended)
  - **Medium:** 150-300 ppm TDS
  - **High:** >300 ppm TDS (high maintenance)
- **Impact:** High mineral = lebih sering cleaning, lebih tinggi maintenance cost

#### Potable vs Reclaimed Water (%)
- **Potable:** Air bersih dari PDAM
- **Reclaimed:** Recycled water, treated wastewater
- **Sustainability target:** >50% reclaimed
- **Cost benefit:** Reclaimed water ~30-50% lebih murah

---

### 🌍 Modul Jejak Karbon & Emisi

#### CUE Target (kgCO2e/kWh)
- **Definisi:** Carbon Usage Effectiveness target
- **Factors:** Grid mix, renewable adoption
- **Benchmarks:**
  - Excellent: <0.2 (100% renewable)
  - Good: 0.2-0.4 (>50% renewable)
  - Average: 0.4-0.6
  - Poor: >0.6 (coal-heavy grid)

#### Grid Carbon Intensity (kgCO2e/kWh)
- **Definisi:** CO2 emissions per kWh dari grid
- **Indonesia regional:**
  - Java-Bali (PLTU heavy): 0.7-0.9
  - Sumatra: 0.6-0.8
  - Kalimantan: 0.8-1.0
  - Renewable-heavy regions: 0.3-0.5
- **Source:** Check dengan PLN atau KLHK data

#### Scope 1, 2, 3 Emissions

**Scope 1 (Direct):**
- Diesel generators
- Company vehicles
- On-site fuel combustion
- **Typical:** 5-15% dari total emisi

**Scope 2 (Indirect - Electricity):**
- Grid electricity consumption
- **Typical:** 70-85% dari total emisi data center

**Scope 3 (Supply Chain):**
- Employee commuting
- Waste disposal
- IT equipment manufacturing
- **Typical:** 10-20% dari total emisi

#### Carbon Offset (%)
- **Methods:**
  - Renewable energy certificates (RECs)
  - Carbon credits purchase
  - On-site solar/wind
  - Reforestation programs
- **Recommendation:** Start with 20%, target 50%+ untuk net-zero

---

### 🤖 Modul AI Data Center (High-Density)

#### Liquid Cooling Temperature

**Inlet Temperature (°C):**
- **Typical range:** 18-25°C
- **AI recommendation:** 18-22°C untuk high-density
- **Lower = better cooling** tapi higher energy cost

**Outlet Temperature (°C):**
- **Typical range:** 25-35°C
- **Delta target:** 8-15°C dari inlet
- **Higher delta = better heat extraction**

#### Rack Density (kW/rack)
- **Traditional DC:** 5-15 kW/rack
- **Modern DC:** 15-30 kW/rack
- **AI/HPC DC:** 30-100 kW/rack
- **Recommendations:**
  - <30 kW: Air cooling OK
  - 30-50 kW: Enhanced air cooling or liquid cooling
  - >50 kW: Direct liquid cooling mandatory

#### AI Workload Type
- **Training (2x energy):** Model training, batch processing
- **Inference (1x energy):** Real-time predictions, serving
- **Mixed (1.5x):** Kombinasi training dan inference

#### Jumlah GPU
- **Impact:** More GPU = higher density, higher cooling demand
- **Typical:**
  - Small AI workload: 50-200 GPU
  - Medium: 200-1000 GPU
  - Large: 1000-10000+ GPU

---

## Interpretasi Hasil

### Key Metrics

#### PUE (Power Usage Effectiveness)

**Formula:** Total Facility Power / IT Equipment Power

**Interpretation:**
- **1.0-1.2:** World-class efficiency (best-in-class)
- **1.2-1.4:** Excellent efficiency (target untuk new DC)
- **1.4-1.6:** Good efficiency (industry average)
- **1.6-2.0:** Below average (perlu improvement)
- **>2.0:** Poor efficiency (urgent action needed)

**Example:**
```
IT Load: 100 kW
Facility Load: 50 kW
Total: 150 kW
PUE = 150/100 = 1.5 (Good)
```

#### WUE (Water Usage Effectiveness)

**Formula:** Annual Water Usage (L) / IT Energy (kWh)

**Interpretation:**
- **<1.0:** Excellent (closed-loop, minimal loss)
- **1.0-2.0:** Good (efficient cooling tower)
- **2.0-3.0:** Average (standard cooling)
- **>3.0:** Poor (high evaporation, inefficient)

**Cost impact:**
```
WUE: 2.5 L/kWh
Annual IT: 876,000 kWh
Water usage: 2.19M liters
@ Rp 10/L = Rp 21.9 juta/tahun
```

#### CUE (Carbon Usage Effectiveness)

**Formula:** Total CO2 Emissions (kg) / IT Energy (kWh)

**Interpretation:**
- **<0.2:** Excellent (renewable-heavy)
- **0.2-0.4:** Good (hybrid grid)
- **0.4-0.6:** Average (standard grid)
- **>0.6:** Poor (coal-heavy grid)

**Environmental impact:**
```
CUE: 0.5 kgCO2e/kWh
Annual IT: 876,000 kWh
Total emissions: 438 tCO2e
Trees needed: ~22,000 pohon
```

#### Sustainability Score (0-100)

**Formula:** 100 - (PUE-1)*20 - WUE*10 - CUE*30

**Interpretation:**
- **80-100:** Excellent sustainability
- **60-80:** Good sustainability
- **40-60:** Average sustainability
- **20-40:** Below average
- **<20:** Poor sustainability

---

## Use Cases & Scenarios

### Use Case 1: New Data Center Planning

**Scenario:** Merencanakan data center baru 500 kW IT load di Jakarta

**Steps:**
1. Input target metrics:
   - Target PUE: 1.3
   - Target WUE: 1.8 L/kWh
   - Target CUE: 0.4 kgCO2e/kWh

2. Pilih technologies:
   - Liquid cooling untuk AI racks
   - Reclaimed water 50%
   - Solar panels 30% renewable

3. Run scenario simulation:
   - Test different rack densities
   - Compare air vs liquid cooling
   - Calculate ROI dari renewable investment

4. Export hasil untuk business case

### Use Case 2: Existing DC Optimization

**Scenario:** Improve efisiensi data center existing dengan PUE 1.8

**Steps:**
1. Input current actual data dari monitoring

2. Analisis recommendations:
   - Identify top 3 improvements
   - Calculate potential savings

3. Use scenario simulation:
   - Test impact dari each improvement
   - Compare before/after metrics

4. Generate report untuk management approval

### Use Case 3: ESG Compliance Reporting

**Scenario:** Persiapan ESG report untuk stakeholders

**Steps:**
1. Input comprehensive data (semua modules)

2. Check ESG compliance status:
   - Review 5 kriteria compliance
   - Identify gaps

3. Generate visualizations:
   - Carbon footprint breakdown
   - Multi-year sustainability trend
   - Benchmark vs industry

4. Export PDF report untuk board meeting

### Use Case 4: AI Workload Migration Planning

**Scenario:** Migrasi AI training workload dari cloud ke on-prem DC

**Steps:**
1. Calculate new IT load from AI workload:
   - GPU count dan power consumption
   - Training vs inference ratio

2. Assess cooling requirements:
   - Rack density impact
   - Liquid cooling necessity

3. Predict sustainability impact:
   - Carbon footprint comparison
   - Water usage increase

4. Economic analysis:
   - Energy cost projection
   - Infrastructure investment ROI

---

## Best Practices

### Data Collection

1. **Use actual metered data** when available
   - PDU readings untuk IT load
   - Utility bills untuk facility load
   - Water meter untuk consumption

2. **Consistent measurement intervals**
   - Monitor at same time daily
   - Account untuk seasonal variations
   - Document any anomalies

3. **Validate data quality**
   - Cross-check different sources
   - Remove outliers
   - Note assumptions made

### Analysis

1. **Baseline establishment**
   - Run analysis untuk current state
   - Document baseline metrics
   - Set improvement targets

2. **Regular monitoring**
   - Weekly/monthly analysis
   - Track trends over time
   - Identify seasonal patterns

3. **Scenario testing**
   - Test multiple scenarios before implementation
   - Consider worst-case scenarios
   - Validate assumptions

### Optimization

1. **Prioritize by impact**
   - Start with HIGH priority recommendations
   - Quick wins first (low cost, high impact)
   - Plan for long-term improvements

2. **Iterative approach**
   - Implement one change at a time
   - Measure impact before next change
   - Document lessons learned

3. **Continuous improvement**
   - Set quarterly targets
   - Review progress monthly
   - Adjust strategy as needed

### Reporting

1. **Stakeholder-specific reports**
   - Executive: Summary metrics + cost savings
   - Technical: Detailed analysis + recommendations
   - ESG: Compliance status + environmental impact

2. **Visual storytelling**
   - Use charts untuk trends
   - Highlight key achievements
   - Show before/after comparisons

3. **Action-oriented**
   - Clear next steps
   - Assigned responsibilities
   - Timeline untuk implementation

---

## FAQ

### Q: Seberapa akurat hasil perhitungan ini?

**A:** Tool ini menggunakan formula standard industri (ASHRAE, Green Grid) dengan margin error ±10%. Untuk accuracy lebih tinggi, lakukan:
- Professional energy audit
- Install dedicated metering
- Use DCIM software untuk real-time monitoring

### Q: Berapa sering saya harus update input data?

**A:** Tergantung use case:
- **Planning/Design:** One-time atau when assumptions change
- **Monitoring:** Monthly untuk trend analysis
- **Optimization:** Weekly during active improvement projects
- **Reporting:** Quarterly untuk ESG reports

### Q: Tool ini cocok untuk data center kecil (<100kW)?

**A:** Ya, tool ini scalable dari small (50kW) hingga large (10MW+). Formula sama berlaku, hanya magnitude yang berbeda.

### Q: Bagaimana cara menurunkan PUE dari 1.8 ke 1.3?

**A:** Typical improvements:
1. **Cooling optimization** (biggest impact ~30-40%)
   - Raise temperature setpoints
   - Implement hot/cold aisle containment
   - Upgrade ke efficient chillers

2. **IT efficiency** (~20-30%)
   - Virtualization untuk increase utilization
   - Decommission zombie servers
   - Upgrade ke energy-efficient hardware

3. **Renewable energy** (~10-20%)
   - On-site solar
   - Purchase green power
   - Implement UPS flywheel

### Q: Apa perbedaan PUE vs rPUE?

**A:**
- **PUE:** Average value, calculated monthly/annually
- **rPUE:** Real-time value, monitored continuously (per menit)
- **Use rPUE untuk:** Detect anomalies, optimize dynamically
- **Use PUE untuk:** Benchmarking, reporting, target setting

### Q: Apakah liquid cooling worth the investment untuk AI DC?

**A:** Yes, jika:
- Rack density >40 kW
- GPU-intensive workloads
- Limited facility space
- High electricity costs

**ROI calculation:**
- Initial cost: 2-3x higher vs air cooling
- Energy savings: 30-40% reduction
- Payback period: Typically 3-5 tahun
- Additional benefits: Higher density, lower noise

### Q: Bagaimana cara set realistic sustainability target?

**A:** Framework:
1. **Baseline:** Current metrics (PUE, WUE, CUE)
2. **Benchmark:** Compare vs industry average
3. **Aspire:** Set targets toward best-in-class
4. **Timeline:** 
   - Short-term (1 year): 10-15% improvement
   - Medium-term (3 years): 25-30% improvement
   - Long-term (5+ years): Approach best practice

**Example:**
```
Current PUE: 1.8
Industry average: 1.5
Best-in-class: 1.2

Targets:
- Year 1: 1.65 (-8%)
- Year 3: 1.45 (-19%)
- Year 5: 1.30 (-28%)
```

### Q: Tools ini support multi-location data center?

**A:** Currently single location. Untuk multi-DC:
1. Run analysis per location
2. Export results to Excel
3. Aggregate manually
4. (Future feature: Multi-DC dashboard)

### Q: Bagaimana handle seasonal variations?

**A:** Recommendations:
1. Collect data across seasons (minimal 1 year)
2. Calculate seasonal adjustment factors
3. Use weather condition selector di tool
4. Report annualized metrics dengan confidence intervals

### Q: What's the difference between carbon offset vs carbon reduction?

**A:**
- **Carbon Reduction:** Directly reduce emissions (efficiency, renewable)
- **Carbon Offset:** Compensate emissions elsewhere (credits, reforestation)

**Strategy:**
1. Reduce first (optimize PUE, renewable energy)
2. Offset remaining (carbon credits, tree planting)
3. Target: Net-zero (reduction + offset = total emissions)

---

## Kontak & Support

**Questions?** Email: aryhharyanto@proton.me

**Feature Requests?** Submit via email dengan detail use case

**Bug Reports?** Include:
- Steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable

---

**Last Updated:** 2026-01-29  
**Version:** 1.0  
**Author:** Ary HH
