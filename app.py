import streamlit as st
import joblib
import pandas as pd

# Memuat model
model = joblib.load("data/random_forest.joblib")

# Konfigurasi halaman
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Judul aplikasi
st.title("🏠 House Price Prediction")
st.markdown("Aplikasi Machine Learning digunakan untuk memprediksi harga rumah 🏠")
st.divider()

# Form input
st.subheader("Masukkan Spesifikasi Rumah")

kualitas_options = {
    "Sangat buruk": 1,
    "Buruk": 2,
    "Kurang": 3,
    "Di bawah rata-rata": 4,
    "Rata-rata": 5,
    "Di atas rata-rata": 6,
    "Baik": 7,
    "Sangat baik": 8,
    "Sangat bagus": 9,
    "Luar biasa": 10
}

pilih_kualitas = st.selectbox(
    "Kualitas Keseluruhan Rumah",
    options=list(kualitas_options.keys())
)

kualitas = kualitas_options[pilih_kualitas]

luas_hunian = st.slider(
    "Luas Hunian di Atas Tanah",
    min_value=300,
    max_value=5000,
    value=1000
    
)

luas_lahan = st.slider(
    "Luas Lahan",
    min_value=1300,
    max_value=20000,
    value=5000
)

kapasitas_garasi = st.slider(
    "Kapasitas Mobil Garasi",
    min_value=0,
    max_value=5,
    value=2
)

luas_basement = st.slider(
    "Total Luas Basement",
    min_value=0,
    max_value=3000,
    value=500
)

kamar_mandi = st.slider(
    "Kamar Mandi Penuh",
    min_value=1,
    max_value=2,
    value=2
)

kamar_tidur = st.slider(
    "Kamar Tidur di Atas Tanah",
    min_value=0,
    max_value=8,
    value=3
)

tahun_dibangun = st.slider(
    "Tahun Dibangun",
    min_value=1870,
    max_value=2026,
    value=2000
)

lingkungan = st.selectbox(
    "Lingkungan",
    options=["NAmes"]
)

# Tombol prediksi
if st.button("Prediksi Harga Rumah", type="primary"):

    input_data = pd.DataFrame([{
        "kualitas_keseluruhan": kualitas,
        "luas_hunian_di_atas_tanah": luas_hunian,
        "luas_lahan": luas_lahan,
        "kapasitas_mobil_garasi": kapasitas_garasi,
        "total_luas_basement": luas_basement,
        "kamar_mandi_penuh": kamar_mandi,
        "kamar_tidur_di_atas_tanah": kamar_tidur,
        "tahun_dibangun": tahun_dibangun,
        "lingkungan": lingkungan
    }])

    prediksi = model.predict(input_data)

    st.success("Prediksi berhasil!")
    st.metric(
        "Estimasi Harga Rumah",
        f"${prediksi[0]:,.2f}"
    )
    st.balloons()
    
st.divider()
st.markdown('Dibuat Oleh: **Muhammad Afin Faza Risqulloh** ')