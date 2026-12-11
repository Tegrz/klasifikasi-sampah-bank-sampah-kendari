# ♻️ Sistem Klasifikasi Sampah Daur Ulang

**Bank Sampah Kota Kendari**

## Deskripsi Proyek

Proyek ini merupakan sistem klasifikasi gambar sampah daur ulang yang dikembangkan untuk membantu mengenali jenis sampah berdasarkan citra gambar.

Sistem menggunakan dua algoritma Machine Learning, yaitu **Support Vector Machine (SVM)** dan **Random Forest**. Selain itu, proyek ini dilengkapi dengan prototipe sistem pakar menggunakan metode Forward Chaining dan Certainty Factor.

## Kategori Sampah

Sistem mengklasifikasikan lima kategori sampah:

- Cardboard
- Glass
- Metal
- Paper
- Plastic

## Metode yang Digunakan

- **SVM:** Algoritma klasifikasi berbasis Support Vector Machine.
- **Random Forest:** Algoritma klasifikasi berbasis kumpulan decision tree.
- **HOG:** Ekstraksi fitur bentuk dan tekstur gambar.
- **Color Histogram:** Ekstraksi fitur warna.
- **Forward Chaining:** Penarikan kesimpulan berdasarkan aturan.
- **Certainty Factor:** Perhitungan nilai keyakinan berdasarkan bobot masukan.

## Dataset

Dataset yang digunakan:

João Alves (2026), *Recyclable Waste Image Dataset*, Mendeley Data, Version 1.

Sumber: https://data.mendeley.com/datasets/h5pxbsdz4m/1

DOI: 10.17632/h5pxbsdz4m.1

Lisensi: CC BY 4.0.

Dataset terdiri dari lima kategori gambar sampah dan dibagi menjadi data latih serta data uji.

## Teknologi

- Python
- Google Colab
- OpenCV
- Scikit-learn
- Scikit-image
- Streamlit
- NumPy
- Pandas

## Struktur Proyek

```text
klasifikasi-sampah-bank-sampah-kendari/
├── Training_AI_Klasifikasi_Sampah_Rapi.ipynb
├── app.py
├── README.md
├── requirements.txt
├── MODEL/
│   ├── model_svm.pkl
│   └── model_random_forest.pkl
└── dokumentasi/
```

## Menjalankan Aplikasi

Instal library yang diperlukan:

```bash
pip install -r requirements.txt
```

Jalankan aplikasi:

```bash
streamlit run app.py
```

Pastikan file model tersedia pada folder `MODEL`.

## Tujuan

Mengembangkan prototipe sistem klasifikasi sampah daur ulang berbasis citra digital sebagai pendukung pengenalan jenis sampah pada konteks Bank Sampah Kota Kendari.

## Pernyataan Penggunaan AI

AI generatif digunakan sebagai alat bantu dalam proses pembelajaran, penyusunan kode, penjelasan algoritma, dokumentasi, dan perbaikan kesalahan program. Pengembangan, pengujian, serta pemahaman sistem dilakukan oleh penulis.

---

**Proyek UAS Kecerdasan Buatan**  
Bank Sampah Kota Kendari
