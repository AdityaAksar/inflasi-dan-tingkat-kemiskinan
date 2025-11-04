# Dashboard Streamlit - Perbandingan Garis Kemiskinan & Inflasi
# Aplikasi Business Intelligence Interaktif

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Dashboard BI - GK vs Inflasi",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        color: #0078D4;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        font-size: 1.2em;
        color: #666;
        margin-bottom: 30px;
    }
    .kpi-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 1.1em;
    }
    .kpi-value {
        font-size: 2em;
        font-weight: bold;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD DATA
# ============================================================
@st.cache_data
def load_data():
    df = pd.read_csv('dashboard_data.csv')
    return df

# Load data
try:
    data = load_data()
    st.success("✅ Data loaded successfully!")
except Exception as e:
    st.error(f"❌ Error loading data: {e}")
    st.stop()

# ============================================================
# SIDEBAR FILTERS
# ============================================================
st.sidebar.markdown("### 🔧 FILTERS")
st.sidebar.markdown("---")

# Filter Tahun
years = sorted(data['Tahun'].unique())
selected_years = st.sidebar.multiselect(
    "📅 Pilih Tahun:",
    options=years,
    default=years
)

# Filter Provinsi
provinces = sorted(data['Provinsi'].unique())
selected_provinces = st.sidebar.multiselect(
    "🗺️ Pilih Provinsi:",
    options=provinces,
    default=provinces[:10]  # Default 10 provinsi pertama
)

# Filter Bulan
bulan_order = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni',
               'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
selected_bulan = st.sidebar.multiselect(
    "📆 Pilih Bulan:",
    options=bulan_order,
    default=bulan_order
)

# Apply filters
filtered_data = data[
    (data['Tahun'].isin(selected_years)) &
    (data['Provinsi'].isin(selected_provinces)) &
    (data['Bulan'].isin(selected_bulan))
]

# ============================================================
# MAIN DASHBOARD
# ============================================================
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("""
    <div class="main-title">📊 DASHBOARD PERBANDINGAN</div>
    <div class="subtitle">Garis Kemiskinan & Tingkat Inflasi Indonesia (2020-2024)</div>
    """, unsafe_allow_html=True)

with col2:
    st.write("")
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

st.markdown("---")

# ============================================================
# KPI SECTION
# ============================================================
st.markdown("### 📈 KEY PERFORMANCE INDICATORS")

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

with kpi_col1:
    avg_inflasi = filtered_data['Avg_Inflasi_Persen'].mean()
    st.metric(
        label="Rata-rata Inflasi",
        value=f"{avg_inflasi:.3f}%",
        delta=None
    )

with kpi_col2:
    avg_gk = filtered_data['GK_Rupiah'].mean()
    st.metric(
        label="Rata-rata GK",
        value=f"Rp {avg_gk:,.0f}",
        delta=None
    )

with kpi_col3:
    total_provinsi = filtered_data['Provinsi'].nunique()
    st.metric(
        label="Total Provinsi",
        value=f"{total_provinsi}",
        delta=None
    )

with kpi_col4:
    avg_index = filtered_data['GK_Inflasi_Index'].mean()
    st.metric(
        label="Rata-rata Index",
        value=f"{avg_index:,.0f}",
        delta=None
    )

st.markdown("---")

# ============================================================
# CHARTS SECTION - TAB 1: TREN
# ============================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Tren Bulanan", 
    "🎯 Korelasi", 
    "📊 Perbandingan Regional", 
    "📋 Data Table"
])

with tab1:
    st.markdown("### Tren Perbandingan Inflasi & Garis Kemiskinan (Bulanan)")
    
    # Agregasi data bulanan nasional
    monthly_trend = filtered_data.groupby(['Bulan', 'Bulan_Num']).agg({
        'Avg_Inflasi_Persen': 'mean',
        'GK_Rupiah': 'mean'
    }).reset_index().sort_values('Bulan_Num')
    
    fig = go.Figure()
    
    # Line 1: Inflasi
    fig.add_trace(go.Scatter(
        x=monthly_trend['Bulan'],
        y=monthly_trend['Avg_Inflasi_Persen'],
        name='Inflasi (%)',
        mode='lines+markers',
        line=dict(color='#0078D4', width=3),
        marker=dict(size=8),
        yaxis='y1'
    ))
    
    # Line 2: GK (dengan secondary y-axis)
    fig.add_trace(go.Scatter(
        x=monthly_trend['Bulan'],
        y=monthly_trend['GK_Rupiah'],
        name='Garis Kemiskinan (Rp)',
        mode='lines+markers',
        line=dict(color='#107C10', width=3),
        marker=dict(size=8),
        yaxis='y2'
    ))
    
    fig.update_layout(
        title='Dual-Axis Line Chart: Tren Inflasi vs Garis Kemiskinan',
        xaxis=dict(title='Bulan'),
        yaxis=dict(title='Inflasi (%)', side='left', titlefont=dict(color='#0078D4')),
        yaxis2=dict(title='Garis Kemiskinan (Rp)', side='right', titlefont=dict(color='#107C10')),
        hovermode='x unified',
        height=500,
        template='plotly_white'
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.markdown("### Scatter Plot: Korelasi Inflasi & Garis Kemiskinan per Provinsi")
    
    scatter_data = filtered_data.groupby('Provinsi').agg({
        'Avg_Inflasi_Persen': 'mean',
        'GK_Rupiah': 'mean'
    }).reset_index()
    
    fig = px.scatter(
        scatter_data,
        x='Avg_Inflasi_Persen',
        y='GK_Rupiah',
        text='Provinsi',
        title='Scatter Plot: Korelasi antara Inflasi dan Garis Kemiskinan',
        labels={
            'Avg_Inflasi_Persen': 'Tingkat Inflasi (%)',
            'GK_Rupiah': 'Garis Kemiskinan (Rp)'
        },
        height=500,
        size_max=50
    )
    
    fig.update_traces(textposition='top center', marker=dict(size=10))
    fig.update_layout(template='plotly_white', hovermode='closest')
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Correlation coefficient
    corr = filtered_data['Avg_Inflasi_Persen'].corr(filtered_data['GK_Rupiah'])
    st.info(f"📊 **Correlation Coefficient: {corr:.4f}**")

with tab3:
    st.markdown("### Perbandingan Regional")
    
    regional_data = filtered_data.copy()
    
    # Tambah region info (bisa di-enhance dengan mapping eksternal)
    region_map = {
        'ACEH': 'Sumatera', 'SUMATERA UTARA': 'Sumatera', 'SUMATERA BARAT': 'Sumatera',
        'RIAU': 'Sumatera', 'JAMBI': 'Sumatera', 'SUMATERA SELATAN': 'Sumatera',
        'BENGKULU': 'Sumatera', 'LAMPUNG': 'Sumatera',
        'DKI JAKARTA': 'Jawa', 'JAWA BARAT': 'Jawa', 'JAWA TENGAH': 'Jawa',
        'DI YOGYAKARTA': 'Jawa', 'JAWA TIMUR': 'Jawa',
        'BANTEN': 'Jawa',
        'KALIMANTAN BARAT': 'Kalimantan', 'KALIMANTAN TENGAH': 'Kalimantan',
        'KALIMANTAN SELATAN': 'Kalimantan', 'KALIMANTAN TIMUR': 'Kalimantan',
        'SULAWESI UTARA': 'Sulawesi', 'SULAWESI TENGAH': 'Sulawesi',
        'SULAWESI SELATAN': 'Sulawesi', 'SULAWESI TENGGARA': 'Sulawesi',
    }
    
    regional_data['Region'] = regional_data['Provinsi'].map(region_map).fillna('Lainnya')
    
    regional_summary = regional_data.groupby('Region').agg({
        'Avg_Inflasi_Persen': 'mean',
        'GK_Rupiah': 'mean'
    }).reset_index()
    
    fig = px.bar(
        regional_summary,
        x='Region',
        y=['Avg_Inflasi_Persen', 'GK_Rupiah'],
        title='Perbandingan Inflasi & Garis Kemiskinan per Region',
        labels={'value': 'Nilai', 'Region': 'Region'},
        barmode='group',
        height=500
    )
    
    fig.update_layout(template='plotly_white', hovermode='x')
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.markdown("### 📋 Data Table - Detail")
    
    # Prepare display data
    display_data = filtered_data[['Provinsi', 'Tahun', 'Bulan', 'Avg_Inflasi_Persen', 'GK_Rupiah', 'GK_Inflasi_Index']].copy()
    display_data.columns = ['Provinsi', 'Tahun', 'Bulan', 'Inflasi (%)', 'GK (Rp)', 'Index']
    
    # Format numbers
    display_data['Inflasi (%)'] = display_data['Inflasi (%)'].apply(lambda x: f'{x:.3f}%')
    display_data['GK (Rp)'] = display_data['GK (Rp)'].apply(lambda x: f'Rp {x:,.0f}')
    display_data['Index'] = display_data['Index'].apply(lambda x: f'{x:,.0f}')
    
    st.dataframe(display_data, use_container_width=True, height=500)
    
    # Download button
    csv = display_data.to_csv(index=False)
    st.download_button(
        label="📥 Download Data as CSV",
        data=csv,
        file_name=f"dashboard_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )

st.markdown("---")

# ============================================================
# FOOTER
# ============================================================
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9em; margin-top: 30px;">
    <p>📊 Dashboard Business Intelligence - Perbandingan Garis Kemiskinan & Inflasi</p>
    <p>Data: Badan Pusat Statistik Indonesia (2020-2024)</p>
    <p>Built with Streamlit 🎈 | Last Updated: {}</p>
</div>
""".format(datetime.now().strftime('%Y-%m-%d %H:%M:%S')), unsafe_allow_html=True)
