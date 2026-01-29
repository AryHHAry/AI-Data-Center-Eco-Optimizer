"""
AI Data Center Eco Optimizer
Author: Ary HH (aryhharyanto@proton.me)
Untuk perhitungan eco data center AI
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import io
import base64

# Import plotting libraries with error handling
try:
    import plotly.graph_objects as go
    import plotly.express as px
    from plotly.subplots import make_subplots
    PLOTLY_AVAILABLE = True
except ImportError:
    st.error("⚠️ Plotly tidak terinstall. Jalankan: pip install plotly")
    PLOTLY_AVAILABLE = False

# Import ML libraries with error handling
try:
    from sklearn.linear_model import LinearRegression
    SKLEARN_AVAILABLE = True
except ImportError:
    st.warning("⚠️ Scikit-learn tidak terinstall. Fitur prediksi tidak tersedia. Jalankan: pip install scikit-learn")
    SKLEARN_AVAILABLE = False

# Import optimization library with error handling
try:
    from pulp import LpProblem, LpMinimize, LpVariable, LpStatus, value, PULP_CBC_CMD
    PULP_AVAILABLE = True
except ImportError:
    st.warning("⚠️ PuLP tidak terinstall. Fitur optimasi tidak tersedia. Jalankan: pip install pulp")
    PULP_AVAILABLE = False

# Import PDF library with error handling
try:
    from fpdf import FPDF
    FPDF_AVAILABLE = True
except ImportError:
    st.warning("⚠️ FPDF tidak terinstall. Export PDF tidak tersedia. Jalankan: pip install fpdf")
    FPDF_AVAILABLE = False

# Konfigurasi halaman
st.set_page_config(
    page_title="AI Data Center Eco Optimizer",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk tampilan profesional dan menarik
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Outfit:wght@300;400;600;800&display=swap');
    
    * {
        font-family: 'Outfit', sans-serif;
    }
    
    code, pre, .stCodeBlock {
        font-family: 'Space Mono', monospace !important;
    }
    
    .main {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f1419 100%);
        color: #e0e6ed;
    }
    
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        background: linear-gradient(135deg, #00f5a0 0%, #00d9f5 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -0.02em;
    }
    
    .stMetric {
        background: rgba(0, 245, 160, 0.05);
        border: 1px solid rgba(0, 245, 160, 0.2);
        border-radius: 12px;
        padding: 16px;
        backdrop-filter: blur(10px);
    }
    
    .stMetric label {
        color: #00f5a0 !important;
        font-weight: 600;
        font-size: 0.9rem;
    }
    
    .stMetric [data-testid="stMetricValue"] {
        color: #ffffff;
        font-size: 1.8rem;
        font-weight: 700;
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #00f5a0 0%, #00d9f5 100%);
        color: #0a0e27;
        border: none;
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 700;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 245, 160, 0.3);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 245, 160, 0.4);
    }
    
    .warning-box {
        background: rgba(255, 193, 7, 0.1);
        border-left: 4px solid #ffc107;
        padding: 16px;
        border-radius: 8px;
        margin: 20px 0;
        color: #ffc107;
    }
    
    .vision-box {
        background: rgba(0, 217, 245, 0.05);
        border: 2px solid rgba(0, 217, 245, 0.3);
        padding: 24px;
        border-radius: 16px;
        margin: 20px 0;
        backdrop-filter: blur(10px);
    }
    
    .module-header {
        background: rgba(0, 245, 160, 0.1);
        padding: 12px 20px;
        border-radius: 8px;
        border-left: 4px solid #00f5a0;
        margin: 16px 0;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.02);
        padding: 8px;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(0, 245, 160, 0.05);
        border-radius: 8px;
        color: #00f5a0;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00f5a0 0%, #00d9f5 100%);
        color: #0a0e27;
    }
    
    .stSelectbox, .stNumberInput, .stSlider {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 8px;
    }
    
    .footer {
        text-align: center;
        padding: 40px 20px;
        margin-top: 60px;
        border-top: 1px solid rgba(0, 245, 160, 0.2);
        color: #8b95a5;
    }
    
    .recommendation-card {
        background: rgba(0, 217, 245, 0.08);
        border-left: 4px solid #00d9f5;
        padding: 16px;
        border-radius: 8px;
        margin: 12px 0;
    }
    
    .alert-warning {
        background: rgba(255, 87, 34, 0.1);
        border: 2px solid #ff5722;
        padding: 16px;
        border-radius: 8px;
        color: #ff5722;
        font-weight: 600;
    }
    
    .alert-success {
        background: rgba(76, 175, 80, 0.1);
        border: 2px solid #4caf50;
        padding: 16px;
        border-radius: 8px;
        color: #4caf50;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Fungsi utilitas
def calculate_pue(facility_load, it_load):
    """Menghitung Power Usage Effectiveness"""
    if it_load == 0:
        return 0
    return facility_load / it_load

def calculate_wue(water_consumption, it_kwh):
    """Menghitung Water Usage Effectiveness (L/kWh)"""
    if it_kwh == 0:
        return 0
    return water_consumption / it_kwh

def calculate_cue(carbon_intensity, it_kwh):
    """Menghitung Carbon Usage Effectiveness (kgCO2e/kWh)"""
    return carbon_intensity * it_kwh / it_kwh if it_kwh > 0 else 0

def calculate_sustainability_score(pue, wue, cue):
    """Menghitung skor sustainability (0-100)"""
    score = 100 - (pue - 1) * 20 - wue * 10 - cue * 30
    return max(0, min(100, score))

def predict_energy_consumption(historical_data, days_ahead=30):
    """Prediksi konsumsi energi menggunakan linear regression"""
    if not SKLEARN_AVAILABLE:
        return None
        
    if len(historical_data) < 2:
        return None
    
    try:
        X = np.array(range(len(historical_data))).reshape(-1, 1)
        y = np.array(historical_data)
        
        model = LinearRegression()
        model.fit(X, y)
        
        future_X = np.array(range(len(historical_data), len(historical_data) + days_ahead)).reshape(-1, 1)
        predictions = model.predict(future_X)
        
        return predictions
    except Exception as e:
        st.warning(f"Error dalam prediksi: {str(e)}")
        return None

def optimize_cooling(it_load, rack_density, target_pue=1.2):
    """Optimasi konfigurasi cooling menggunakan PuLP"""
    if not PULP_AVAILABLE:
        # Return default values jika PuLP tidak tersedia
        return {
            "optimal_temp": 20.0,
            "optimal_facility_load": it_load * target_pue,
            "status": "Not Available (PuLP not installed)"
        }
    
    try:
        prob = LpProblem("Cooling_Optimization", LpMinimize)
        
        cooling_temp = LpVariable("cooling_temp", 18, 27)
        facility_load = LpVariable("facility_load", 0, None)
        
        # Constraint: PUE target
        prob += facility_load >= target_pue * it_load
        
        # Objective: Minimize facility load
        prob += facility_load
        
        # Tambahan constraint untuk rack density
        if rack_density > 50:
            prob += cooling_temp <= 22
        
        prob.solve(PULP_CBC_CMD(msg=0))
        
        return {
            "optimal_temp": value(cooling_temp) if cooling_temp.varValue else 20,
            "optimal_facility_load": value(facility_load) if facility_load.varValue else it_load * target_pue,
            "status": LpStatus[prob.status]
        }
    except Exception as e:
        st.warning(f"Error dalam optimasi: {str(e)}")
        return {
            "optimal_temp": 20.0,
            "optimal_facility_load": it_load * target_pue,
            "status": "Error"
        }

def generate_recommendations(pue, wue, cue, rack_density, cooling_temp, carbon_intensity):
    """Generate actionable recommendations"""
    recommendations = []
    
    if pue > 1.5:
        recommendations.append({
            "priority": "HIGH",
            "category": "Energy Efficiency",
            "issue": f"PUE tinggi ({pue:.2f}) melebihi best practice",
            "action": "Turunkan setpoint cooling 2°C untuk mengurangi beban pendingin sekitar 15%",
            "impact": "Potensi pengurangan PUE hingga 0.15-0.25 poin"
        })
    
    if wue > 3:
        recommendations.append({
            "priority": "HIGH",
            "category": "Water Management",
            "issue": f"WUE tinggi ({wue:.2f} L/kWh) menunjukkan konsumsi air berlebih",
            "action": "Implementasikan sistem reclaimed water untuk mengurangi konsumsi air potable hingga 50%",
            "impact": f"Potensi pengurangan WUE hingga {wue * 0.3:.2f} L/kWh"
        })
    
    if cue > 0.5:
        recommendations.append({
            "priority": "MEDIUM",
            "category": "Carbon Footprint",
            "issue": f"CUE tinggi ({cue:.2f} kgCO2e/kWh) menunjukkan jejak karbon signifikan",
            "action": "Migrasi ke renewable energy grid atau install solar panel on-site",
            "impact": "Potensi pengurangan CUE hingga 30-50%"
        })
    
    if rack_density > 70:
        recommendations.append({
            "priority": "MEDIUM",
            "category": "Cooling System",
            "issue": f"Rack density tinggi ({rack_density} kW/rack) memerlukan liquid cooling",
            "action": "Upgrade ke direct liquid cooling untuk high-density AI workloads",
            "impact": "Peningkatan efisiensi cooling hingga 40%"
        })
    
    if cooling_temp > 25:
        recommendations.append({
            "priority": "LOW",
            "category": "Temperature Management",
            "issue": f"Cooling temperature outlet tinggi ({cooling_temp}°C)",
            "action": "Optimalkan airflow management dan cold aisle containment",
            "impact": "Potensi pengurangan temperature delta 3-5°C"
        })
    
    if carbon_intensity > 0.6:
        recommendations.append({
            "priority": "MEDIUM",
            "category": "Grid Sustainability",
            "issue": f"Grid carbon intensity tinggi ({carbon_intensity} kgCO2e/kWh)",
            "action": "Pertimbangkan lokasi data center di region dengan renewable energy tinggi atau gunakan carbon offset program",
            "impact": "Compliance dengan ESG standards dan pengurangan emisi 20-40%"
        })
    
    return recommendations

def create_3d_thermal_model(rack_count=10, rack_density=50):
    """Membuat visualisasi 3D sederhana thermal model"""
    if not PLOTLY_AVAILABLE:
        return None
    
    try:
        # Generate data untuk racks
        x = []
        y = []
        z = []
        temp = []
        
        for i in range(rack_count):
            for j in range(5):  # 5 levels per rack
                x.append(i)
                y.append(0)
                z.append(j)
                # Simulasi temperature: lebih tinggi di level atas
                base_temp = 20 + (rack_density / 50) * 10
                temp.append(base_temp + j * 2)
        
        fig = go.Figure(data=[go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='markers',
            marker=dict(
                size=10,
                color=temp,
                colorscale='Thermal',
                showscale=True,
                colorbar=dict(title="Temp (°C)")
            ),
            text=[f"Rack {i//5}, Level {i%5}<br>Temp: {t:.1f}°C" for i, t in enumerate(temp)],
            hoverinfo='text'
        )])
        
        fig.update_layout(
            title="Model Thermal 3D Data Center",
            scene=dict(
                xaxis_title="Rack Position",
                yaxis_title="Width",
                zaxis_title="Height Level",
                bgcolor='rgba(10, 14, 39, 0.9)',
                xaxis=dict(backgroundcolor='rgba(0, 0, 0, 0.5)', gridcolor='rgba(0, 245, 160, 0.2)'),
                yaxis=dict(backgroundcolor='rgba(0, 0, 0, 0.5)', gridcolor='rgba(0, 245, 160, 0.2)'),
                zaxis=dict(backgroundcolor='rgba(0, 0, 0, 0.5)', gridcolor='rgba(0, 245, 160, 0.2)')
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e0e6ed'),
            height=500
        )
        
        return fig
    except Exception as e:
        st.warning(f"Error membuat 3D model: {str(e)}")
        return None

def generate_pdf_report(results, recommendations):
    """Generate PDF report (simplified version)"""
    if not FPDF_AVAILABLE:
        st.error("FPDF tidak terinstall. Jalankan: pip install fpdf")
        return None
    
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        
        pdf.cell(0, 10, "AI Data Center Eco Optimizer Report", ln=True, align="C")
        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 10, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="C")
        pdf.ln(10)
        
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Key Metrics", ln=True)
        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 8, f"PUE: {results['pue']:.2f}", ln=True)
        pdf.cell(0, 8, f"WUE: {results['wue']:.2f} L/kWh", ln=True)
        pdf.cell(0, 8, f"CUE: {results['cue']:.2f} kgCO2e/kWh", ln=True)
        pdf.cell(0, 8, f"Sustainability Score: {results['sustainability_score']:.1f}/100", ln=True)
        pdf.ln(10)
        
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Recommendations", ln=True)
        pdf.set_font("Arial", "", 10)
        
        for i, rec in enumerate(recommendations[:5], 1):
            pdf.multi_cell(0, 6, f"{i}. [{rec['priority']}] {rec['category']}: {rec['action']}")
            pdf.ln(2)
        
        return pdf.output(dest='S').encode('latin-1')
    except Exception as e:
        st.error(f"Error generating PDF: {str(e)}")
        return None

# Inisialisasi session state
if 'language' not in st.session_state:
    st.session_state.language = 'id'

if 'historical_data' not in st.session_state:
    st.session_state.historical_data = {
        'energy': [100, 102, 98, 105, 103, 101, 99],
        'water': [200, 205, 198, 210, 203, 201, 199],
        'carbon': [80, 82, 79, 84, 81, 80, 78]
    }

# Language toggle
lang = st.session_state.language
texts = {
    'id': {
        'title': '🌱 AI Data Center Eco Optimizer',
        'subtitle': 'Optimalisasi Efisiensi Energi, Air, dan Karbon untuk Data Center AI',
        'vision_title': '🎯 Visi Project',
        'vision_text': 'Tools ini bertujuan meningkatkan efisiensi dan sustainability data center AI di Indonesia, membantu pengelola optimasi energi, air, karbon untuk kepatuhan ESG, serta edukasi, kritik kebijakan, dan advokasi.',
        'warning': '⚠️ Estimasi Kasar: Hasil perhitungan ini adalah estimasi dan bukan pengganti audit profesional yang komprehensif.',
        'input_section': '📊 Input Parameter',
        'results_section': '📈 Hasil Analisis',
        'recommendations_section': '💡 Rekomendasi',
        'visualization_section': '📉 Visualisasi',
        'scenario_section': '🔮 Simulasi Skenario',
    },
    'en': {
        'title': '🌱 AI Data Center Eco Optimizer',
        'subtitle': 'Energy, Water, and Carbon Efficiency Optimization for AI Data Centers',
        'vision_title': '🎯 Project Vision',
        'vision_text': 'This tool aims to improve the efficiency and sustainability of AI data centers in Indonesia, helping operators optimize energy, water, and carbon for ESG compliance, as well as education, policy criticism, and advocacy.',
        'warning': '⚠️ Rough Estimate: These calculations are estimates and not a substitute for comprehensive professional audits.',
        'input_section': '📊 Input Parameters',
        'results_section': '📈 Analysis Results',
        'recommendations_section': '💡 Recommendations',
        'visualization_section': '📉 Visualization',
        'scenario_section': '🔮 Scenario Simulation',
    }
}

# Header
col1, col2 = st.columns([6, 1])
with col1:
    st.markdown(f"# {texts[lang]['title']}")
    st.markdown(f"### {texts[lang]['subtitle']}")
with col2:
    lang_option = st.selectbox("Language", ["🇮🇩 ID", "🇬🇧 EN"], index=0 if lang == 'id' else 1)
    st.session_state.language = 'id' if lang_option == "🇮🇩 ID" else 'en'

# Vision box
st.markdown(f"""
<div class="vision-box">
    <h3>{texts[lang]['vision_title']}</h3>
    <p>{texts[lang]['vision_text']}</p>
</div>
""", unsafe_allow_html=True)

# Warning
st.markdown(f"""
<div class="warning-box">
    {texts[lang]['warning']}
</div>
""", unsafe_allow_html=True)

# Main tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    texts[lang]['input_section'],
    texts[lang]['results_section'],
    texts[lang]['recommendations_section'],
    texts[lang]['visualization_section'],
    texts[lang]['scenario_section']
])

# TAB 1: INPUT
with tab1:
    st.markdown('<div class="module-header">⚡ Modul Pemantauan Energi</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        it_load = st.number_input("IT Load (kW)", min_value=0.0, value=100.0, step=5.0,
                                   help="Konsumsi server, penyimpanan, dan jaringan")
        facility_load = st.number_input("Facility Load (kW)", min_value=0.0, value=50.0, step=5.0,
                                        help="Pendinginan, pencahayaan, UPS, PDU")
    
    with col2:
        target_pue = st.number_input("Target PUE", min_value=1.0, value=1.5, step=0.1,
                                     help="Power Usage Effectiveness target")
        rpue_monitoring_interval = st.number_input("rPUE Monitoring (menit)", min_value=1, value=5, step=1,
                                                    help="Interval monitoring real-time PUE")
    
    with col3:
        server_utilization = st.slider("Server Utilization Rate (%)", 0, 100, 70,
                                       help="Persentase CPU/GPU utilization untuk AI workloads")
        rack_count = st.number_input("Jumlah Rack", min_value=1, value=10, step=1)
    
    st.markdown('<div class="module-header">💧 Modul Manajemen Air</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        wue_target = st.number_input("WUE Target (L/kWh)", min_value=0.0, value=2.0, step=0.1,
                                     help="Water Usage Effectiveness target")
        water_consumption_cycle = st.slider("Water Loss per Cycle (%)", 0, 100, 30,
                                            help="Persentase air hilang karena evaporasi")
    
    with col2:
        water_ph = st.slider("Water pH Level", 5.0, 9.0, 7.0, step=0.1,
                            help="pH air untuk sistem cooling")
        water_mineral = st.selectbox("Water Mineral Level", ["Low", "Medium", "High"],
                                     help="Tingkat mineral untuk mencegah kerak")
    
    with col3:
        water_potable_ratio = st.slider("Potable Water Ratio (%)", 0, 100, 50,
                                        help="Rasio air potable vs reclaimed")
        water_reclaimed_ratio = 100 - water_potable_ratio
    
    st.markdown('<div class="module-header">🌍 Modul Jejak Karbon & Emisi</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        cue_target = st.number_input("CUE Target (kgCO2e/kWh)", min_value=0.0, value=0.5, step=0.05,
                                     help="Carbon Usage Effectiveness target")
        carbon_intensity = st.number_input("Grid Carbon Intensity (kgCO2e/kWh)", min_value=0.0, value=0.8, step=0.05,
                                          help="Intensitas karbon grid (PLTU/PLTS)")
    
    with col2:
        scope1_emissions = st.number_input("Scope 1 Emissions (tCO2e/tahun)", min_value=0.0, value=10.0, step=1.0,
                                           help="Emisi langsung dari generator")
        scope2_emissions = st.number_input("Scope 2 Emissions (tCO2e/tahun)", min_value=0.0, value=20.0, step=1.0,
                                           help="Emisi dari konsumsi listrik")
    
    with col3:
        scope3_emissions = st.number_input("Scope 3 Emissions (tCO2e/tahun)", min_value=0.0, value=15.0, step=1.0,
                                           help="Emisi dari rantai pasok")
        carbon_offset = st.slider("Carbon Offset (%)", 0, 100, 20,
                                  help="Pengurangan dari renewable/offset program")
    
    st.markdown('<div class="module-header">🤖 Modul AI Data Center (High-Density)</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        cooling_temp_inlet = st.number_input("Liquid Cooling Inlet Temp (°C)", min_value=10.0, value=20.0, step=1.0,
                                             help="Suhu inlet air pendingin")
        cooling_temp_outlet = st.number_input("Liquid Cooling Outlet Temp (°C)", min_value=15.0, value=30.0, step=1.0,
                                              help="Suhu outlet air pendingin")
    
    with col2:
        rack_density = st.number_input("Rack Density (kW/rack)", min_value=1.0, value=50.0, step=5.0,
                                       help="Density per rack (>30 kW untuk AI)")
        ai_workload_type = st.selectbox("AI Workload Type", ["Training (2x energy)", "Inference (1x energy)", "Mixed (1.5x)"],
                                        help="Tipe workload AI")
    
    with col3:
        ai_gpu_count = st.number_input("Jumlah GPU", min_value=0, value=100, step=10,
                                       help="Total GPU untuk AI training/inference")
        operating_hours = st.slider("Operating Hours per Day", 1, 24, 24,
                                    help="Jam operasional per hari")
    
    st.markdown('<div class="module-header">🔧 Parameter Tambahan</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        electricity_cost = st.number_input("Biaya Listrik (Rp/kWh)", min_value=0, value=1500, step=100,
                                          help="Tarif listrik per kWh")
        water_cost = st.number_input("Biaya Air (Rp/L)", min_value=0, value=10, step=5,
                                     help="Tarif air per liter")
    
    with col2:
        location = st.selectbox("Lokasi Data Center", 
                                ["Jakarta", "Surabaya", "Bandung", "Medan", "Bali", "Other"],
                                help="Lokasi untuk grid intensity regional")
        weather_condition = st.selectbox("Kondisi Cuaca Dominan",
                                         ["Tropical (Hot & Humid)", "Moderate", "Cool"],
                                         help="Kondisi cuaca untuk prediksi cooling")
    
    with col3:
        renewable_energy = st.slider("Renewable Energy Mix (%)", 0, 100, 20,
                                     help="Persentase renewable energy di grid")
        years_projection = st.slider("Proyeksi Multi-Tahun", 1, 10, 5,
                                     help="Tahun proyeksi untuk degradasi efisiensi")

# Perhitungan
total_facility_load = facility_load + it_load
actual_pue = calculate_pue(total_facility_load, it_load)

# Water calculations
annual_it_kwh = it_load * operating_hours * 365
cycles_per_year = 365 * (operating_hours / 24)
water_consumption_total = annual_it_kwh * wue_target * (1 + water_consumption_cycle / 100)
actual_wue = calculate_wue(water_consumption_total, annual_it_kwh)

# Water quality adjustment
water_quality_cost_multiplier = 1.0
if water_ph < 6.5 or water_ph > 8.5 or water_mineral == "High":
    water_quality_cost_multiplier = 1.1

# Carbon calculations
annual_carbon_emissions = carbon_intensity * annual_it_kwh
total_scope_emissions = scope1_emissions + scope2_emissions + scope3_emissions
carbon_offset_amount = total_scope_emissions * (carbon_offset / 100)
net_carbon_emissions = total_scope_emissions - carbon_offset_amount
actual_cue = net_carbon_emissions * 1000 / annual_it_kwh if annual_it_kwh > 0 else 0

# AI workload impact
ai_energy_multiplier = 2.0 if "Training" in ai_workload_type else (1.0 if "Inference" in ai_workload_type else 1.5)
ai_adjusted_it_load = it_load * ai_energy_multiplier * (server_utilization / 100)

# Rack density impact on cooling
cooling_temp_delta = cooling_temp_outlet - cooling_temp_inlet
if rack_density > 50:
    cooling_temp_delta += 5

# Sustainability score
sustainability_score = calculate_sustainability_score(actual_pue, actual_wue, actual_cue)

# Economic calculations
annual_energy_cost = annual_it_kwh * electricity_cost
annual_water_cost = water_consumption_total * water_cost * water_quality_cost_multiplier
potential_savings = (actual_pue - 1.2) * annual_it_kwh * electricity_cost if actual_pue > 1.2 else 0

# Optimization
optimization_result = optimize_cooling(it_load, rack_density, target_pue)

# Predictions
if len(st.session_state.historical_data['energy']) >= 2:
    energy_predictions = predict_energy_consumption(st.session_state.historical_data['energy'], 30)
else:
    energy_predictions = None

# Multi-year projection
efficiency_degradation = []
for year in range(years_projection):
    degradation_factor = 1 + (0.05 * year)
    projected_pue = actual_pue * degradation_factor
    efficiency_degradation.append({
        'year': year + 1,
        'pue': projected_pue,
        'wue': actual_wue * degradation_factor,
        'cue': actual_cue * degradation_factor,
        'sustainability': calculate_sustainability_score(projected_pue, actual_wue * degradation_factor, actual_cue * degradation_factor)
    })

# Comparisons
trees_equivalent = net_carbon_emissions / 0.02  # 1 pohon ~20kg CO2/tahun
google_dc_pue = 1.1
comparison_vs_google = ((actual_pue - google_dc_pue) / google_dc_pue) * 100

# Recommendations
recommendations = generate_recommendations(
    actual_pue, actual_wue, actual_cue, rack_density, 
    cooling_temp_outlet, carbon_intensity
)

# TAB 2: RESULTS
with tab2:
    st.markdown("### 📊 Metrik Utama")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("PUE (Power Usage Effectiveness)", f"{actual_pue:.2f}", 
                  delta=f"{actual_pue - target_pue:.2f}" if actual_pue > target_pue else f"+{target_pue - actual_pue:.2f}",
                  delta_color="inverse")
    
    with col2:
        st.metric("WUE (Water Usage Effectiveness)", f"{actual_wue:.2f} L/kWh",
                  delta=f"{actual_wue - wue_target:.2f}" if actual_wue > wue_target else f"+{wue_target - actual_wue:.2f}",
                  delta_color="inverse")
    
    with col3:
        st.metric("CUE (Carbon Usage Effectiveness)", f"{actual_cue:.2f} kgCO2e/kWh",
                  delta=f"{actual_cue - cue_target:.2f}" if actual_cue > cue_target else f"+{cue_target - actual_cue:.2f}",
                  delta_color="inverse")
    
    with col4:
        st.metric("Sustainability Score", f"{sustainability_score:.1f}/100",
                  delta=f"{sustainability_score - 70:.1f}" if sustainability_score >= 70 else f"{sustainability_score - 70:.1f}",
                  delta_color="normal")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💰 Ekonomi")
        st.metric("Konsumsi Energi Tahunan", f"{annual_it_kwh:,.0f} kWh")
        st.metric("Biaya Energi Tahunan", f"Rp {annual_energy_cost:,.0f}")
        st.metric("Biaya Air Tahunan", f"Rp {annual_water_cost:,.0f}")
        st.metric("Potensi Penghematan", f"Rp {potential_savings:,.0f}/tahun")
    
    with col2:
        st.markdown("### 🌍 Jejak Karbon")
        st.metric("Total Emisi (Scope 1+2+3)", f"{total_scope_emissions:.1f} tCO2e/tahun")
        st.metric("Net Emisi (setelah offset)", f"{net_carbon_emissions:.1f} tCO2e/tahun")
        st.metric("Setara Pohon yang Dibutuhkan", f"{trees_equivalent:,.0f} pohon/tahun")
        st.metric("Perbandingan vs Google DC", f"{comparison_vs_google:+.1f}%")
    
    st.markdown("---")
    
    # ESG Compliance
    st.markdown("### ✅ ESG Compliance Check")
    
    esg_criteria = [
        {"name": "PUE < 1.5 (Industry Standard)", "status": actual_pue < 1.5},
        {"name": "WUE < 2.5 L/kWh (Water Efficiency)", "status": actual_wue < 2.5},
        {"name": "Carbon Offset Program Active", "status": carbon_offset > 0},
        {"name": "Renewable Energy Mix > 15%", "status": renewable_energy > 15},
        {"name": "Water Reclamation > 30%", "status": water_reclaimed_ratio > 30},
    ]
    
    col1, col2, col3 = st.columns(3)
    
    for i, criteria in enumerate(esg_criteria):
        with [col1, col2, col3][i % 3]:
            if criteria['status']:
                st.markdown(f'<div class="alert-success">✓ {criteria["name"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="alert-warning">✗ {criteria["name"]}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Uncertainty & Confidence Interval
    st.markdown("### 📉 Uncertainty Analysis")
    
    uncertainty_margin = 0.10  # ±10%
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pue_min = actual_pue * (1 - uncertainty_margin)
        pue_max = actual_pue * (1 + uncertainty_margin)
        st.markdown(f"**PUE Range (±10%):**  \n`{pue_min:.2f} - {pue_max:.2f}`")
    
    with col2:
        wue_min = actual_wue * (1 - uncertainty_margin)
        wue_max = actual_wue * (1 + uncertainty_margin)
        st.markdown(f"**WUE Range (±10%):**  \n`{wue_min:.2f} - {wue_max:.2f} L/kWh`")
    
    with col3:
        cue_min = actual_cue * (1 - uncertainty_margin)
        cue_max = actual_cue * (1 + uncertainty_margin)
        st.markdown(f"**CUE Range (±10%):**  \n`{cue_min:.2f} - {cue_max:.2f} kgCO2e/kWh`")

# TAB 3: RECOMMENDATIONS
with tab3:
    st.markdown("### 💡 Rekomendasi Aksi (Prioritas)")
    
    if not recommendations:
        st.info("✓ Data center Anda sudah optimal! Tidak ada rekomendasi kritis saat ini.")
    else:
        for i, rec in enumerate(recommendations, 1):
            priority_color = {
                "HIGH": "#ff5722",
                "MEDIUM": "#ffc107",
                "LOW": "#4caf50"
            }
            
            st.markdown(f"""
            <div class="recommendation-card" style="border-left-color: {priority_color[rec['priority']]}">
                <h4 style="color: {priority_color[rec['priority']]}">
                    {i}. [{rec['priority']}] {rec['category']}
                </h4>
                <p><strong>Issue:</strong> {rec['issue']}</p>
                <p><strong>Action:</strong> {rec['action']}</p>
                <p><strong>Impact:</strong> {rec['impact']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 🎯 Optimasi Cooling (AI-Powered)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        **Status Optimasi:** `{optimization_result['status']}`  
        **Optimal Cooling Temp:** `{optimization_result['optimal_temp']:.1f}°C`  
        **Optimal Facility Load:** `{optimization_result['optimal_facility_load']:.1f} kW`
        """)
    
    with col2:
        current_vs_optimal = facility_load - optimization_result['optimal_facility_load']
        st.metric("Potensi Reduksi Facility Load", f"{current_vs_optimal:.1f} kW",
                  delta=f"-{(current_vs_optimal/facility_load*100):.1f}%")

# TAB 4: VISUALIZATION
with tab4:
    if not PLOTLY_AVAILABLE:
        st.error("⚠️ Plotly tidak tersedia. Install dengan: pip install plotly")
        st.info("Visualisasi tidak dapat ditampilkan tanpa Plotly.")
    else:
        st.markdown("### 📊 Breakdown Konsumsi")
        
        # Energy breakdown
        fig_energy = go.Figure(data=[
            go.Bar(name='IT Load', x=['Energy'], y=[it_load], marker_color='#00f5a0'),
            go.Bar(name='Facility Load', x=['Energy'], y=[facility_load], marker_color='#00d9f5')
        ])
        
        fig_energy.update_layout(
            barmode='stack',
            title="Energy Consumption Breakdown",
            yaxis_title="kW",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e0e6ed'),
            height=400
        )
        
        st.plotly_chart(fig_energy, use_container_width=True)
        
        # Scope emissions pie chart
        fig_emissions = go.Figure(data=[go.Pie(
            labels=['Scope 1 (Direct)', 'Scope 2 (Electricity)', 'Scope 3 (Supply Chain)'],
            values=[scope1_emissions, scope2_emissions, scope3_emissions],
            marker=dict(colors=['#ff5722', '#ffc107', '#4caf50']),
            hole=0.4
        )])
        
        fig_emissions.update_layout(
            title="Carbon Emissions Distribution (Scope 1+2+3)",
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e0e6ed'),
            height=400
        )
        
        st.plotly_chart(fig_emissions, use_container_width=True)
        
        # Multi-year projection
        st.markdown("### 📈 Proyeksi Multi-Tahun (Tanpa Auto-Tuning)")
        
        df_projection = pd.DataFrame(efficiency_degradation)
        
        fig_projection = make_subplots(
            rows=2, cols=2,
            subplot_titles=("PUE Degradation", "WUE Degradation", "CUE Degradation", "Sustainability Score"),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        fig_projection.add_trace(
            go.Scatter(x=df_projection['year'], y=df_projection['pue'], 
                       mode='lines+markers', name='PUE', line=dict(color='#00f5a0')),
            row=1, col=1
        )
        
        fig_projection.add_trace(
            go.Scatter(x=df_projection['year'], y=df_projection['wue'], 
                       mode='lines+markers', name='WUE', line=dict(color='#00d9f5')),
            row=1, col=2
        )
        
        fig_projection.add_trace(
            go.Scatter(x=df_projection['year'], y=df_projection['cue'], 
                       mode='lines+markers', name='CUE', line=dict(color='#ffc107')),
            row=2, col=1
        )
        
        fig_projection.add_trace(
            go.Scatter(x=df_projection['year'], y=df_projection['sustainability'], 
                       mode='lines+markers', name='Score', line=dict(color='#4caf50')),
            row=2, col=2
        )
        
        fig_projection.update_layout(
            height=600,
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e0e6ed')
        )
        
        st.plotly_chart(fig_projection, use_container_width=True)
        
        # 3D Thermal Model
        st.markdown("### 🌡️ Model Thermal 3D")
        fig_3d = create_3d_thermal_model(rack_count, rack_density)
        if fig_3d:
            st.plotly_chart(fig_3d, use_container_width=True)
        else:
            st.info("Model thermal 3D tidak dapat ditampilkan.")

# TAB 5: SCENARIO SIMULATION
with tab5:
    st.markdown("### 🔮 Simulasi What-If")
    
    st.markdown("Ubah variabel di bawah untuk melihat dampak real-time terhadap PUE, WUE, dan CUE:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        sim_it_load = st.slider("Simulasi IT Load (kW)", 50.0, 500.0, it_load, step=10.0, key='sim_it')
        sim_facility_load = st.slider("Simulasi Facility Load (kW)", 20.0, 300.0, facility_load, step=10.0, key='sim_fac')
        sim_rack_density = st.slider("Simulasi Rack Density (kW/rack)", 20.0, 150.0, rack_density, step=5.0, key='sim_rack')
    
    with col2:
        sim_water_consumption = st.slider("Simulasi Water Loss (%)", 10, 70, water_consumption_cycle, key='sim_water')
        sim_carbon_intensity = st.slider("Simulasi Grid Carbon Intensity", 0.2, 1.5, carbon_intensity, step=0.05, key='sim_carbon')
        sim_renewable = st.slider("Simulasi Renewable Mix (%)", 0, 100, renewable_energy, key='sim_renew')
    
    # Recalculate with simulation values
    sim_total_facility = sim_facility_load + sim_it_load
    sim_pue = calculate_pue(sim_total_facility, sim_it_load)
    
    sim_annual_kwh = sim_it_load * operating_hours * 365
    sim_water_total = sim_annual_kwh * wue_target * (1 + sim_water_consumption / 100)
    sim_wue = calculate_wue(sim_water_total, sim_annual_kwh)
    
    adjusted_carbon_intensity = sim_carbon_intensity * (1 - sim_renewable / 100)
    sim_annual_carbon = adjusted_carbon_intensity * sim_annual_kwh
    sim_cue = sim_annual_carbon / sim_annual_kwh if sim_annual_kwh > 0 else 0
    
    sim_sustainability = calculate_sustainability_score(sim_pue, sim_wue, sim_cue)
    
    st.markdown("---")
    st.markdown("### 📊 Hasil Simulasi vs Aktual")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        delta_pue = sim_pue - actual_pue
        st.metric("PUE Simulasi", f"{sim_pue:.2f}", 
                  delta=f"{delta_pue:+.2f}",
                  delta_color="inverse")
    
    with col2:
        delta_wue = sim_wue - actual_wue
        st.metric("WUE Simulasi", f"{sim_wue:.2f} L/kWh",
                  delta=f"{delta_wue:+.2f}",
                  delta_color="inverse")
    
    with col3:
        delta_cue = sim_cue - actual_cue
        st.metric("CUE Simulasi", f"{sim_cue:.2f} kgCO2e/kWh",
                  delta=f"{delta_cue:+.2f}",
                  delta_color="inverse")
    
    with col4:
        delta_score = sim_sustainability - sustainability_score
        st.metric("Sustainability Score", f"{sim_sustainability:.1f}/100",
                  delta=f"{delta_score:+.1f}")
    
    # Comparison chart
    if PLOTLY_AVAILABLE:
        fig_comparison = go.Figure(data=[
            go.Bar(name='Aktual', x=['PUE', 'WUE', 'CUE', 'Score/10'], 
                   y=[actual_pue, actual_wue, actual_cue, sustainability_score/10],
                   marker_color='#00f5a0'),
            go.Bar(name='Simulasi', x=['PUE', 'WUE', 'CUE', 'Score/10'], 
                   y=[sim_pue, sim_wue, sim_cue, sim_sustainability/10],
                   marker_color='#00d9f5')
        ])
        
        fig_comparison.update_layout(
            barmode='group',
            title="Perbandingan Aktual vs Simulasi",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e0e6ed'),
            height=400
        )
        
        st.plotly_chart(fig_comparison, use_container_width=True)
    else:
        st.info("Install Plotly untuk melihat chart perbandingan.")
    
    # Scenario insights
    st.markdown("### 💡 Insight Skenario")
    
    if delta_pue < -0.1:
        st.success(f"✓ Skenario ini meningkatkan efisiensi energi! PUE turun {abs(delta_pue):.2f} poin.")
    elif delta_pue > 0.1:
        st.warning(f"⚠ Skenario ini menurunkan efisiensi energi. PUE naik {delta_pue:.2f} poin.")
    
    if delta_score > 5:
        st.success(f"✓ Sustainability score meningkat {delta_score:.1f} poin!")
    elif delta_score < -5:
        st.warning(f"⚠ Sustainability score menurun {abs(delta_score):.1f} poin.")

# Export section
st.markdown("---")
st.markdown("## 📥 Export Hasil")

col1, col2, col3 = st.columns(3)

with col1:
    # CSV Export
    results_df = pd.DataFrame({
        'Metric': ['PUE', 'WUE (L/kWh)', 'CUE (kgCO2e/kWh)', 'Sustainability Score', 
                   'Annual Energy (kWh)', 'Annual Water (L)', 'Net Carbon (tCO2e)'],
        'Value': [actual_pue, actual_wue, actual_cue, sustainability_score,
                  annual_it_kwh, water_consumption_total, net_carbon_emissions]
    })
    
    csv = results_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📊 Download CSV",
        data=csv,
        file_name=f"dc_eco_report_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )

with col2:
    # Excel Export
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        results_df.to_excel(writer, sheet_name='Summary', index=False)
        pd.DataFrame(recommendations).to_excel(writer, sheet_name='Recommendations', index=False)
        pd.DataFrame(efficiency_degradation).to_excel(writer, sheet_name='Projections', index=False)
    
    st.download_button(
        label="📈 Download Excel",
        data=buffer.getvalue(),
        file_name=f"dc_eco_report_{datetime.now().strftime('%Y%m%d')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

with col3:
    # PDF Export (simplified)
    if st.button("📄 Generate PDF"):
        try:
            pdf_bytes = generate_pdf_report(
                {
                    'pue': actual_pue,
                    'wue': actual_wue,
                    'cue': actual_cue,
                    'sustainability_score': sustainability_score
                },
                recommendations
            )
            
            st.download_button(
                label="📄 Download PDF",
                data=pdf_bytes,
                file_name=f"dc_eco_report_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf"
            )
        except Exception as e:
            st.error(f"Error generating PDF: {str(e)}")

# Footer
st.markdown("""
<div class="footer">
    <p><strong>Created by Ary HH</strong></p>
    <p>📧 <a href="mailto:aryhharyanto@proton.me" style="color: #00f5a0;">aryhharyanto@proton.me</a></p>
    <p style="font-size: 0.9rem; color: #6b7280;">Untuk perhitungan eco data center AI</p>
    <p style="font-size: 0.8rem; margin-top: 20px;">© 2026 AI Data Center Eco Optimizer. Non-open-source tool.</p>
</div>
""", unsafe_allow_html=True)
