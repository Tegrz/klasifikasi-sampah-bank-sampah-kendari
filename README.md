# ♻️ Sistem Klasifikasi Sampah Daur Ulang

**Bank Sampah Kota Kendari**

## Deskripsi Proyek

Proyek ini merupakan prototipe sistem klasifikasi gambar sampah daur ulang yang dikembangkan untuk membantu mengenali jenis sampah berdasarkan citra digital.

Sistem menggunakan dua algoritma Machine Learning, yaitu **Support Vector Machine (SVM)** dan **Random Forest**. Proyek ini juga dilengkapi prototipe sistem pakar menggunakan metode Forward Chaining dan Certainty Factor.

## Demo Aplikasi

Aplikasi dapat diakses melalui Streamlit Community Cloud:

**[Buka Aplikasi Klasifikasi Sampah]([https://klasifikasi-sampah-bank-sampah-kendari-jrenhf8yeejzhfb2urt7st.streamlit.app/](https://klasifikasi-sampah-bank-sampah-kendari-gxld5qmyyydcbytzppshef.streamlit.app/))**

## Kategori Sampah

Sistem mengklasifikasikan lima kategori sampah:

- Cardboard
- Glass
- Metal
- Paper
- Plastic

## Metode yang Digunakan

- **SVM:** Algoritma klasifikasi berbasis Support Vector Machine.
- **Random Forest:** Algoritma klasifikasi menggunakan kumpulan decision tree.
- **HOG:** Ekstraksi fitur bentuk dan tekstur gambar.
- **Color Histogram:** Ekstraksi fitur warna.
- **Forward Chaining:** Penarikan kesimpulan berdasarkan aturan.
- **Certainty Factor:** Perhitungan nilai keyakinan berdasarkan bobot masukan.

## Dataset

Dataset yang digunakan:

João Alves (2026), *Recyclable Waste Image Dataset*, Mendeley Data, Version 1.

- Sumber: https://data.mendeley.com/datasets/h5pxbsdz4m/1
- DOI: 10.17632/h5pxbsdz4m.1
- Lisensi: CC BY 4.0

Dataset terdiri dari lima kategori gambar sampah yang dibagi menjadi data latih dan data uji.

## Teknologi

- Python
- Google Colab
- OpenCV
- Scikit-learn
- Scikit-image
- Streamlit
- NumPy
- Pandas
- Joblib

## Struktur Proyek

```text
klasifikasi-sampah-bank-sampah-kendari/
├── Training_AI_Klasifikasi_Sampah.ipynb
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── MODEL/
│   └── .gitkeep
└── dokumentasi/
    ├── README.md
    ├── halaman_utama.png
    ├── upload_gambar.png
    ├── hasil_klasifikasi.png
    └── aplikasi_online.png
```

## Model Machine Learning

File model SVM dan Random Forest disimpan di Google Drive karena ukuran file terlalu besar untuk diunggah langsung ke repository GitHub.

Aplikasi akan mengunduh kedua model secara otomatis ketika dijalankan.

## Menjalankan Aplikasi

Instal library yang diperlukan:

```bash
pip install -r requirements.txt
```

Jalankan aplikasi:

```bash
streamlit run app.py
```

Model akan diunduh secara otomatis dari Google Drive ketika aplikasi dijalankan.

## Tujuan

Mengembangkan prototipe sistem klasifikasi sampah daur ulang berbasis citra digital sebagai pendukung pengenalan jenis sampah pada konteks Bank Sampah Kota Kendari.

## Pernyataan Penggunaan AI

AI generatif digunakan sebagai alat bantu dalam proses pembelajaran, penyusunan kode, penjelasan algoritma, dokumentasi, dan perbaikan kesalahan program. Pengembangan, pengujian, serta pemahaman sistem dilakukan oleh penulis.

---

**Proyek UAS Kecerdasan Buatan**  
**Bank Sampah Kota Kendari**
