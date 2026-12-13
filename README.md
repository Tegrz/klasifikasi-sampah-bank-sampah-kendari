# ♻️ Sistem Klasifikasi Sampah Daur Ulang

Prototipe pendukung pemilahan untuk Bank Sampah Kota Kendari: klasifikasi foto sampah dengan SVM/Random Forest, lalu rekomendasi dengan Forward Chaining dan Certainty Factor.

**Demo:** https://klasifikasi-sampah-bank-sampah-kendari-5jre3yjfzp574jndkakzxf.streamlit.app/

## Alur Sistem

Foto → fitur MobileNetV3-Large (pretrained ImageNet) → SVM → jenis sampah dan probabilitas → ditambah kondisi dari pengguna → 23 aturan IF–THEN (Forward Chaining + CF) → rekomendasi.

Kategori: Cardboard, Glass, Metal, Paper, Plastic.

## Hasil pada Data Uji (196 gambar)

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---:|---:|---:|---:|
| SVM + MobileNetV3 (model utama) | 74,49% | 73,05% | 62,38% | 66,15% |
| Random Forest + MobileNetV3 | 72,45% | 67,93% | 47,37% | 50,46% |
| SVM + HOG dan warna | 52,55% | 21,21% | 27,94% | 23,84% |
| Random Forest + HOG dan warna | 52,04% | 21,86% | 25,67% | 22,02% |

Validasi silang 5-fold SVM + MobileNetV3: accuracy 77,46%, macro F1 69,56%.

## Dataset

João Alves (2026), *Recyclable Waste Image Dataset*, Mendeley Data, V1. https://doi.org/10.17632/h5pxbsdz4m.1 (CC BY 4.0).

Setelah duplikat identik dibuang: 781 data latih dan 196 data uji (977 gambar).

## Struktur

- `app.py`: aplikasi Streamlit
- `sistem_pakar.py`: aturan, Forward Chaining, dan Certainty Factor
- `MODEL/`: `svm_cnn.pkl` dan `rf_cnn.pkl`
- `Training_Klasifikasi_Sampah_v2.ipynb`: eksperimen utama
- `Training_AI_Klasifikasi_Sampah.ipynb`: eksperimen awal (HOG)

## Menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Keterbatasan, Etika, dan Privasi

- Dataset bukan dari Kendari, sehingga performa pada sampah setempat belum teruji.
- Kelas tidak seimbang; kinerja Glass masih rendah (recall 0,40).
- Bobot CF adalah asumsi awal dan belum divalidasi pakar.
- Salah prediksi dimitigasi dengan peringatan saat model ragu dan koreksi manual.
- Aplikasi tidak menyimpan foto. Hindari mengunggah wajah atau data pribadi.

## SDGs

Terkait SDG 11 (Kota dan Permukiman Berkelanjutan) dan SDG 12 (Konsumsi dan Produksi Bertanggung Jawab). Dampak nyatanya belum diukur.

## Pernyataan Penggunaan AI

- **Alat:** AI generatif, termasuk Claude (Anthropic).
- **Bagian yang dibantu:** kode notebook dan aplikasi, aturan sistem pakar beserta bobot CF awal, dokumentasi, dan perbaikan kesalahan.
- **Cara memeriksa:** notebook dijalankan ulang oleh penulis di Google Colab, angka dicocokkan dengan keluaran kode, dan aplikasi diuji langsung.
