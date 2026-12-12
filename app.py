
import os
import cv2
import joblib
import gdown
import numpy as np
import streamlit as st
from skimage.feature import hog

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Klasifikasi Sampah",
    page_icon="♻️",
    layout="centered"
)

# ==========================================
# DOWNLOAD MODEL
# ==========================================

folder_model = "MODEL"
os.makedirs(folder_model, exist_ok=True)

model_files = {
    "model_svm.pkl": "1v194f8oHDj1NC1uGks4-xKDXop1MndkP",
    "model_random_forest.pkl": "1TcjOSxXghheFsuYoXTkTR00WBss9ArPU"
}

for nama_file, file_id in model_files.items():

    path_model = os.path.join(folder_model, nama_file)

    if not os.path.exists(path_model):

        with st.spinner(f"Mengunduh {nama_file}..."):

            hasil = gdown.download(
                f"https://drive.google.com/uc?id={file_id}",
                path_model,
                quiet=False
            )

            if hasil is None:
                st.error(f"Gagal mengunduh {nama_file}.")
                st.stop()

# ==========================================
# MEMUAT MODEL
# ==========================================

try:

    model_svm = joblib.load(
        os.path.join(folder_model, "model_svm.pkl")
    )

    model_rf = joblib.load(
        os.path.join(folder_model, "model_random_forest.pkl")
    )

except Exception as error:

    st.error(f"Gagal memuat model: {error}")
    st.stop()

# ==========================================
# EKSTRAKSI FITUR GAMBAR
# ==========================================

def ekstraksi_fitur_gambar(gambar_bytes):

    gambar_array = np.frombuffer(
        gambar_bytes,
        np.uint8
    )

    gambar = cv2.imdecode(
        gambar_array,
        cv2.IMREAD_COLOR
    )

    if gambar is None:
        raise ValueError("Gambar tidak dapat dibaca.")

    # Resize gambar
    gambar = cv2.resize(
        gambar,
        (128, 128)
    )

    # Konversi ke grayscale
    abu = cv2.cvtColor(
        gambar,
        cv2.COLOR_BGR2GRAY
    )

    # Ekstraksi fitur HOG
    fitur_hog = hog(
        abu,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        feature_vector=True
    )

    # Ekstraksi histogram warna
    fitur_warna = []

    for channel in range(3):

        histogram = cv2.calcHist(
            [gambar],
            [channel],
            None,
            [32],
            [0, 256]
        )

        fitur_warna.extend(
            histogram.flatten()
        )

    # Gabungkan seluruh fitur
    fitur = np.concatenate([
        fitur_hog,
        fitur_warna
    ]).astype(np.float32)

    return fitur.reshape(1, -1)

# ==========================================
# TAMPILAN APLIKASI
# ==========================================

st.title("♻️ Sistem Klasifikasi Sampah Daur Ulang")

st.write("Bank Sampah Kota Kendari")

st.info(
    "Aplikasi prototipe untuk mengklasifikasikan "
    "sampah daur ulang menggunakan algoritma "
    "Support Vector Machine dan Random Forest."
)

# ==========================================
# UPLOAD GAMBAR
# ==========================================

file_gambar = st.file_uploader(
    "Unggah foto sampah",
    type=["jpg", "jpeg", "png"]
)

# ==========================================
# PROSES KLASIFIKASI
# ==========================================

if file_gambar is not None:

    gambar_bytes = file_gambar.getvalue()

    st.image(
        gambar_bytes,
        caption="Foto yang diunggah",
        use_container_width=True
    )

    try:

        with st.spinner("Sedang menganalisis gambar..."):

            # Ekstraksi fitur
            fitur = ekstraksi_fitur_gambar(
                gambar_bytes
            )

            # Prediksi SVM
            hasil_svm = model_svm.predict(
                fitur
            )[0]

            # Prediksi Random Forest
            hasil_rf = model_rf.predict(
                fitur
            )[0]

            # Probabilitas Random Forest
            probabilitas = model_rf.predict_proba(
                fitur
            )[0]

            keyakinan = np.max(probabilitas)

            kelas_model = model_rf.classes_[
                np.argmax(probabilitas)
            ]

        # ==================================
        # HASIL KLASIFIKASI
        # ==================================

        st.subheader("Hasil Klasifikasi")

        st.success(
            f"Jenis sampah terprediksi: {kelas_model}"
        )

        st.write(
            f"Keyakinan Random Forest: "
            f"{keyakinan * 100:.2f}%"
        )

        # ==================================
        # DIAGNOSTIK MODEL
        # ==================================

        with st.expander("Lihat hasil analisis model"):

            st.write("Prediksi SVM:", hasil_svm)

            st.write("Prediksi Random Forest:", hasil_rf)

            st.write("Probabilitas setiap kelas:")

            for nama_kelas, nilai in zip(
                model_rf.classes_,
                probabilitas
            ):

                st.write(
                    f"{nama_kelas}: {nilai * 100:.2f}%"
                )

    except Exception as error:

        st.error(
            f"Terjadi kesalahan saat memproses gambar: {error}"
        )

# ==========================================
# INFORMASI APLIKASI
# ==========================================

st.divider()

st.caption(
    "Sistem Klasifikasi Sampah Daur Ulang "
    "| Bank Sampah Kota Kendari"
)
