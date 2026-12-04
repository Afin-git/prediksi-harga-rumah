<<<<<<< HEAD
# 🏠 Prediksi Harga Rumah (House Price Prediction)

Proyek Machine Learning untuk memprediksi harga jual rumah berdasarkan karakteristik properti menggunakan algoritma regresi.

## 📌 Gambaran Umum Proyek

Proyek ini bertujuan untuk membangun model Machine Learning yang dapat memprediksi harga jual rumah berdasarkan beberapa karakteristik rumah.

Dataset yang digunakan adalah **Ames Housing Dataset**, yang berisi informasi mengenai properti perumahan beserta harga jualnya.

Dalam proyek ini, dilakukan pelatihan dan perbandingan terhadap tiga algoritma regresi:

- Dummy Regressor
- Linear Regression
- Random Forest Regressor

Berdasarkan hasil evaluasi, Random Forest Regressor memperoleh performa terbaik dibandingkan model lainnya.

## 🎯 Tujuan Proyek

- Melakukan Exploratory Data Analysis (EDA).
- Melakukan pembersihan dan preprocessing data.
- Memilih fitur yang relevan untuk prediksi.
- Melatih beberapa model Machine Learning.
- Mengevaluasi dan membandingkan performa model.
- Mengembangkan aplikasi web menggunakan Streamlit.

## 📊 Dataset

**Nama Dataset:** Ames Housing Dataset

Dataset terdiri dari 1.460 baris dan 81 kolom.

### Fitur yang Digunakan

Dalam proyek ini digunakan 9 fitur sebagai variabel prediktor:

| Fitur                       | Keterangan                       |
| --------------------------- | -------------------------------- |
| `kualitas_keseluruhan`      | Kualitas keseluruhan rumah       |
| `luas_hunian_di_atas_tanah` | Luas hunian di atas tanah        |
| `luas_lahan`                | Luas lahan rumah                 |
| `kapasitas_mobil_garasi`    | Kapasitas mobil garasi           |
| `total_luas_basement`       | Total luas basement              |
| `kamar_mandi_penuh`         | Jumlah kamar mandi penuh         |
| `kamar_tidur_di_atas_tanah` | Jumlah kamar tidur di atas tanah |
| `tahun_dibangun`            | Tahun pembangunan rumah          |
| `lingkungan`                | Lingkungan tempat rumah berada   |

**Target Prediksi:** `harga_jual` (Harga Jual Rumah)

## ⚙️ Preprocessing Data

Tahapan preprocessing yang dilakukan meliputi:

- **Penanganan Missing Values:** Menggunakan SimpleImputer.
  - Median untuk fitur numerik.
  - Nilai yang paling sering muncul untuk fitur kategorikal.
- **Feature Scaling:** Menggunakan StandardScaler untuk fitur numerik.
- **Encoding:** Menggunakan OneHotEncoder untuk fitur lingkungan.
- **Pembagian Data:** Membagi dataset menjadi 80% data training dan 20% data testing.

## 🤖 Pemodelan Machine Learning

Tiga algoritma regresi yang digunakan dalam proyek ini:

1. **Dummy Regressor:** Digunakan sebagai model baseline atau pembanding awal.
2. **Linear Regression:** Digunakan untuk memodelkan hubungan linear antara fitur dan harga rumah.
3. **Random Forest Regressor:** Menggunakan metode ensemble untuk menghasilkan prediksi berdasarkan gabungan beberapa pohon keputusan.

## 📈 Evaluasi Model

Evaluasi model dilakukan menggunakan tiga metrik:

- **R² Score:** Mengukur kemampuan model dalam menjelaskan variasi harga rumah.
- **MAE (Mean Absolute Error):** Mengukur rata-rata kesalahan absolut prediksi.
- **RMSE (Root Mean Squared Error):** Mengukur akar dari rata-rata kesalahan kuadrat prediksi.

### Hasil Perbandingan Model

| Model             |    R² Score |           MAE |          RMSE |
| ----------------- | ----------: | ------------: | ------------: |
| Dummy Regressor   |    -0.00088 |     62.575,93 |     87.619,03 |
| Linear Regression |     0.83239 |     21.799,57 |     35.856,05 |
| **Random Forest** | **0.89568** | **17.939,31** | **28.287,55** |

Berdasarkan hasil evaluasi, Random Forest Regressor memperoleh hasil terbaik dengan R² Score tertinggi serta nilai MAE dan RMSE terendah.

Oleh karena itu, Random Forest dipilih sebagai model terbaik untuk digunakan dalam aplikasi prediksi harga rumah.

## 🛠️ Teknologi dan Library

Teknologi dan library yang digunakan dalam proyek ini:

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## 📁 Struktur Proyek

```text
house-price-prediction/
│
└── data/
    └── train.csv
    └── train_indonesia.csv
├── app.py
├── prediksi_harga_model.ipynb
├── random_forest.joblib
├── README.md
└── requirements.txt
```

Data pilih salah satu. satu bahasa indonesia dan satu bahasa inggris

_Struktur folder dapat disesuaikan dengan susunan file pada repository._

## 🚀 Instalasi dan Menjalankan Proyek

### 1. Clone Repository

```bash
git clone https://github.com/username/house-price-prediction.git
```

### 2. Masuk ke Folder Proyek

```bash
cd house-price-prediction
```

### 3. Instal Library

```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi

```bash
streamlit run app.py
```

## 🌐 Aplikasi Web

Aplikasi dikembangkan menggunakan Streamlit agar pengguna dapat memasukkan karakteristik rumah dan memperoleh estimasi harga jual berdasarkan model Machine Learning yang telah dilatih.

**Link aplikasi:** Akan ditambahkan setelah aplikasi selesai di-deploy.

## 📝 Catatan

- Dataset yang digunakan berasal dari Ames, Iowa, Amerika Serikat.
- Nilai harga dan satuan pengukuran mengikuti dataset asli.
- Hasil prediksi merupakan estimasi berdasarkan pola data yang digunakan untuk melatih model.

## 👨‍💻 Penulis

**Nama:** Muhammad Afin Faza

**Proyek:** Prediksi Harga Rumah menggunakan Machine Learning
=======
# prediksi-harga-rumah
>>>>>>> 5f26b9f56259170597dbd34373212cc64a87364e
