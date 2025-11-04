# 📊 PANDUAN MENJALANKAN DASHBOARD STREAMLIT

## 🚀 Cara Setup & Menjalankan

### STEP 1: Install Python (jika belum ada)
- Download dari: https://www.python.org/downloads/
- Pastikan versi Python 3.8 atau lebih tinggi

### STEP 2: Clone/Download Files
Siapkan folder project dengan struktur:
```
project_folder/
├── dashboard_app.py          ← File aplikasi Streamlit
├── dashboard_data.csv        ← Data yang sudah diproses
├── requirements.txt          ← Dependencies
└── README.md                 ← File ini
```

### STEP 3: Install Dependencies
Buka terminal/command prompt di folder project, lalu jalankan:

```bash
# Buat virtual environment (optional tapi recommended)
python -m venv venv

# Aktivasi virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### STEP 4: Jalankan Dashboard
```bash
streamlit run dashboard_app.py
```

Dashboard akan otomatis terbuka di browser pada:
**http://localhost:8501**

---

## 📋 FITUR DASHBOARD

### 1. Sidebar Filters (Interaktif)
- **📅 Tahun**: Filter tahun 2020-2025
- **🗺️ Provinsi**: Filter 34 provinsi Indonesia
- **📆 Bulan**: Filter 12 bulan

### 2. KPI Cards (Key Performance Indicators)
- Rata-rata Inflasi (%)
- Rata-rata Garis Kemiskinan (Rp)
- Total Provinsi
- Rata-rata Index GK-Inflasi

### 3. 4 Tab Visualisasi

**TAB 1: 📈 Tren Bulanan**
- Dual-axis line chart
- X-Axis: Bulan
- Y1: Inflasi (%), Y2: Garis Kemiskinan (Rp)
- Menampilkan pola bulanan agregat nasional

**TAB 2: 🎯 Korelasi**
- Scatter plot: Inflasi vs Garis Kemiskinan
- Setiap titik = 1 Provinsi
- Menampilkan correlation coefficient

**TAB 3: 📊 Perbandingan Regional**
- Bar chart: Inflasi & GK per Region
- Region: Sumatera, Jawa, Kalimantan, Sulawesi, etc.

**TAB 4: 📋 Data Table**
- Tabel detail semua data
- Sortable & searchable
- Download button (CSV)

### 4. Custom Styling
- Responsive design (mobile-friendly)
- Color scheme profesional (Blue & Green)
- Dark mode support (built-in Streamlit)

---

## 🎮 CARA MENGGUNAKAN

### Filtering Data
1. Buka Sidebar (klik ☰ di kiri atas)
2. Pilih Tahun yang diinginkan
3. Pilih Provinsi (bisa multiple selection)
4. Pilih Bulan
5. Dashboard otomatis update sesuai filter

### Interaksi dengan Charts
- **Hover**: Lihat detail data dengan hover
- **Zoom**: Drag untuk zoom area tertentu
- **Pan**: Geser untuk pan view
- **Download**: Klik icon kamera untuk screenshot
- **Legend**: Klik legend untuk toggle series

### Export Data
- Ke Tab 4 (Data Table)
- Klik tombol "📥 Download Data as CSV"
- File akan di-download dengan timestamp

---

## 🔧 TROUBLESHOOTING

### Masalah: Error "ModuleNotFoundError: No module named 'streamlit'"
**Solusi:**
```bash
pip install streamlit
```

### Masalah: Error "FileNotFoundError: dashboard_data.csv"
**Solusi:**
- Pastikan file `dashboard_data.csv` ada di folder yang sama dengan `dashboard_app.py`
- File sudah disediakan dalam output

### Masalah: Dashboard Slow/Lambat
**Solusi:**
- Streamlit cache sudah digunakan (@st.cache_data)
- Coba restart aplikasi: Ctrl+C lalu jalankan lagi

### Masalah: Port 8501 sudah terpakai
**Solusi:**
```bash
streamlit run dashboard_app.py --server.port 8502
```
(Gunakan port lain misal 8502, 8503, dst)

---

## 📚 STRUKTUR CODE

```
dashboard_app.py
├── Page Configuration
├── Load Data (@st.cache_data)
├── Sidebar Filters
│   ├── Year Filter
│   ├── Province Filter
│   └── Month Filter
├── Main Dashboard
│   ├── Title & Header
│   ├── KPI Cards (4 metrics)
│   └── Tabs (4 visualizations)
│       ├── Tab 1: Dual Line Chart
│       ├── Tab 2: Scatter Plot
│       ├── Tab 3: Bar Chart
│       └── Tab 4: Data Table + Download
└── Footer
```

---

## 🎯 FEATURES ROADMAP (Future Enhancement)

- [ ] Add more chart types (Heatmap, Treemap)
- [ ] Export to PDF/Excel
- [ ] Real-time data update
- [ ] Advanced analytics (forecasting, anomaly detection)
- [ ] Multi-language support (ID/EN)
- [ ] Database integration (PostgreSQL)
- [ ] User authentication & role-based access
- [ ] Mobile app version

---

## 📞 SUPPORT

Jika ada pertanyaan atau error, cek:
1. Dokumentasi Streamlit: https://docs.streamlit.io
2. Dokumentasi Plotly: https://plotly.com/python
3. GitHub Issues (jika ada)

---

## 📄 LICENSE

Open Source - Bebas untuk dimodifikasi dan didistribusikan

---

**Happy Analyzing! 📊✨**

Last Updated: 2025-11-04
