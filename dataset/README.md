# Dataset Klasifikasi Sampah Daur Ulang

## 1. Sumber Dataset

Dataset yang digunakan dalam proyek ini berasal dari:

- **Nama Dataset:** Recyclable Waste Image Dataset
- **Penulis:** João Alves (2026)
- **Platform:** Mendeley Data
- **Versi:** Version 1
- **DOI:** 10.17632/h5pxbsdz4m.1
- **Lisensi:** CC BY 4.0

Link dataset:
https://data.mendeley.com/datasets/h5pxbsdz4m/1

## 2. Deskripsi Dataset

Dataset berisi gambar sampah yang dikelompokkan menjadi lima kategori, yaitu:

1. Cardboard
2. Glass
3. Metal
4. Paper
5. Plastic

Dataset digunakan sebagai data pelatihan dan pengujian untuk membangun model klasifikasi sampah daur ulang menggunakan algoritma Support Vector Machine (SVM) dan Random Forest.

## 3. Pembagian Dataset

Setelah proses pemeriksaan dan pembersihan duplikat, dataset memiliki jumlah sebagai berikut:

| Kategori | Data Latih | Data Uji |
|---|---:|---:|
| Cardboard | 345 | 87 |
| Glass | 39 | 10 |
| Metal | 76 | 17 |
| Paper | 78 | 20 |
| Plastic | 252 | 63 |
| **Total** | **790** | **197** |

Total keseluruhan: **987 gambar**.

## 4. Proses Pengolahan

Dataset melalui beberapa tahapan sebelum digunakan:

- Memisahkan gambar menjadi data latih dan data uji.
- Memeriksa gambar yang duplikat.
- Menghapus duplikat yang ditemukan pada data uji.
- Mengelompokkan gambar berdasarkan kategori sampah.
- Mengekstraksi fitur menggunakan Histogram of Oriented Gradients (HOG) dan Color Histogram.

## 5. Alasan Pemilihan Dataset

Dataset ini dipilih karena memiliki kategori sampah yang sesuai dengan ruang lingkup penelitian, yaitu klasifikasi sampah daur ulang. Dataset juga menyediakan gambar untuk lima jenis material sehingga dapat digunakan untuk melatih dan mengevaluasi model klasifikasi.

## 6. Catatan

Dataset asli tidak disimpan langsung di repository GitHub karena ukuran keseluruhan file gambar cukup besar.

Dataset dapat diperoleh melalui tautan Mendeley Data yang dicantumkan pada bagian sumber dataset.

Dataset ini merupakan data publik dan bukan data gambar yang dikumpulkan sendiri dari Bank Sampah Kota Kendari.
