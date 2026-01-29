# ⚡ Quick Start Guide - AI Data Center Eco Optimizer

**Get up and running in 5 minutes!**

---

## 🚀 Step 1: Installation

### Option A: Local Installation

```bash
# 1. Download/extract project files
cd ai-datacenter-eco-optimizer

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

**Open browser:** http://localhost:8501

### Option B: Streamlit Cloud (Recommended)

1. Push project to GitHub
2. Go to https://streamlit.io/cloud
3. Connect your GitHub repo
4. Click "Deploy"
5. Done! Your app is live at `https://[your-app].streamlit.app`

---

## 📊 Step 2: Input Your Data

Navigate to the **"📊 Input Parameter"** tab:

### Minimum Required Inputs:

| Parameter | Example Value | What it means |
|-----------|---------------|---------------|
| **IT Load** | 100 kW | Your server power consumption |
| **Facility Load** | 50 kW | Cooling, lighting, UPS power |
| **Water Loss** | 30% | Evaporation in cooling system |
| **Grid Carbon Intensity** | 0.8 kgCO2e/kWh | Your electricity grid emissions |

### Quick Start Values:

Don't have exact data? Use these defaults to start:
- **Small DC:** IT Load 100kW, Facility 50kW
- **Medium DC:** IT Load 500kW, Facility 200kW
- **Large DC:** IT Load 2000kW, Facility 600kW

---

## 📈 Step 3: View Results

Navigate to the **"📈 Hasil Analisis"** tab:

### Key Metrics to Watch:

✅ **PUE (Power Usage Effectiveness)**
- Target: < 1.5
- World-class: < 1.2
- Your goal: Lower is better

✅ **WUE (Water Usage Effectiveness)**
- Target: < 2.5 L/kWh
- Excellent: < 1.0 L/kWh
- Your goal: Minimize water consumption

✅ **CUE (Carbon Usage Effectiveness)**
- Target: < 0.5 kgCO2e/kWh
- Excellent: < 0.2 kgCO2e/kWh
- Your goal: Reduce carbon footprint

✅ **Sustainability Score**
- Range: 0-100
- Target: > 60
- Excellent: > 80

### Quick Interpretation:

🟢 **Green (Good):** PUE <1.5, WUE <2.5, Score >60  
🟡 **Yellow (OK):** PUE 1.5-1.8, WUE 2.5-3.5, Score 40-60  
🔴 **Red (Action Needed):** PUE >1.8, WUE >3.5, Score <40

---

## 💡 Step 4: Read Recommendations

Navigate to the **"💡 Rekomendasi"** tab:

### Priority Actions:

**HIGH** 🔴 - Immediate action required
- Example: "PUE tinggi (1.8) - Turunkan setpoint cooling 2°C"

**MEDIUM** 🟡 - Important for long-term
- Example: "Implementasi reclaimed water 50%"

**LOW** 🟢 - Nice to have optimizations
- Example: "Optimalkan airflow management"

### Top 3 Quick Wins:

1. **Lower Cooling Temp by 2°C**
   - Impact: 10-15% energy savings
   - Cost: $0 (just adjust setpoint)
   - Time: Immediate

2. **Increase Server Utilization**
   - Impact: 20-30% efficiency gain
   - Cost: $0 (better scheduling)
   - Time: 1-2 weeks

3. **Use Reclaimed Water**
   - Impact: 30-50% water cost reduction
   - Cost: Moderate (piping changes)
   - Time: 1-3 months

---

## 📉 Step 5: Explore Visualizations

Navigate to the **"📉 Visualisasi"** tab:

### Charts Available:

1. **Energy Breakdown** (Bar Chart)
   - See IT vs Facility load split
   - Identify biggest energy consumers

2. **Carbon Emissions** (Pie Chart)
   - Scope 1, 2, 3 breakdown
   - See where emissions come from

3. **Multi-Year Projection** (Line Charts)
   - See efficiency degradation over time
   - Plan for future upgrades

4. **3D Thermal Model** (Interactive 3D)
   - Visualize rack temperatures
   - Identify hot spots

---

## 🔮 Step 6: Test Scenarios

Navigate to the **"🔮 Simulasi Skenario"** tab:

### Try These What-If Scenarios:

**Scenario 1: Add More Servers**
- Increase IT Load by 50%
- See impact on PUE and costs

**Scenario 2: Upgrade Cooling**
- Decrease Facility Load by 20%
- See PUE improvement

**Scenario 3: Go Green**
- Increase Renewable Energy to 50%
- See carbon reduction

**Scenario 4: High-Density AI**
- Increase Rack Density to 80 kW/rack
- See cooling requirements

---

## 📥 Step 7: Export Results

At the bottom of any tab:

1. **CSV** - Raw data for Excel analysis
2. **Excel** - Multi-sheet report with all details
3. **PDF** - Professional report for management

**Use cases:**
- Board meetings → PDF
- Further analysis → Excel
- Quick reference → CSV

---

## 🎯 Common Use Cases

### Use Case 1: "I'm planning a new data center"

**Steps:**
1. Input target specs (IT load, rack count)
2. Check results vs benchmarks
3. Run scenarios (different cooling, renewable %)
4. Export for business case

**Goal:** Achieve PUE <1.4, WUE <2.0

---

### Use Case 2: "I need to optimize existing DC"

**Steps:**
1. Input current actual data
2. Review recommendations
3. Prioritize by impact and cost
4. Track progress monthly

**Goal:** Reduce PUE by 15-20%

---

### Use Case 3: "I need ESG compliance report"

**Steps:**
1. Input comprehensive data
2. Check ESG compliance status
3. Generate visualizations
4. Export PDF report

**Goal:** Pass all 5 ESG criteria

---

### Use Case 4: "I'm migrating AI workloads"

**Steps:**
1. Calculate new IT load from GPUs
2. Assess cooling requirements
3. Predict sustainability impact
4. Compare costs

**Goal:** Maintain PUE while scaling

---

## ⚠️ Common Mistakes to Avoid

❌ **Using peak load instead of average**
- Use average IT load over 24 hours

❌ **Ignoring water quality**
- pH and minerals affect costs significantly

❌ **Not accounting for climate**
- Tropical climates need 30-40% more cooling

❌ **Forgetting Scope 3 emissions**
- Include supply chain, commuting, etc.

---

## 🆘 Troubleshooting

### Problem: Results seem unrealistic

**Solution:**
- Double-check input values
- Compare with industry benchmarks
- Review calculation notes in USAGE_GUIDE.md

### Problem: Recommendations not helpful

**Solution:**
- Input more accurate data
- Try different scenarios
- Focus on HIGH priority items first

### Problem: Export not working

**Solution:**
- Check browser pop-up blocker
- Try different file format
- Refresh page and retry

---

## 📚 Next Steps

### Learn More:

1. **README.md** - Full project overview
2. **USAGE_GUIDE.md** - Detailed parameter guide
3. **DEPLOYMENT.md** - Deploy to production

### Get Help:

- 📧 Email: aryhharyanto@proton.me
- 📖 Check FAQ in USAGE_GUIDE.md
- 🧪 Try example_data.json scenarios

---

## ✅ Quick Checklist

- [ ] App installed and running
- [ ] Input parameters entered
- [ ] Results reviewed
- [ ] Recommendations read
- [ ] Visualizations explored
- [ ] Scenario tested
- [ ] Results exported

**Congratulations! You're now using AI Data Center Eco Optimizer!** 🎉

---

## 🎓 Pro Tips

💡 **Tip 1:** Start with default values, then refine with actual data

💡 **Tip 2:** Run monthly analyses to track progress

💡 **Tip 3:** Use scenarios before making expensive changes

💡 **Tip 4:** Focus on quick wins (low cost, high impact)

💡 **Tip 5:** Share PDF reports with stakeholders monthly

---

## 📞 Support

**Questions?** Email: aryhharyanto@proton.me

**Subject Line Examples:**
- "Quick Start - Installation Issue"
- "Quick Start - Data Input Question"
- "Quick Start - Results Interpretation"

**Response Time:** Usually within 1-2 business days

---

**Version:** 1.0.0  
**Last Updated:** 2026-01-29  
**Author:** Ary HH

**Ready to optimize your data center? Let's go!** 🚀
