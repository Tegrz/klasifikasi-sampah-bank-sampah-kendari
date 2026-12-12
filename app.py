
import os
import cv2
import joblib
import gdown
import numpy as np
import streamlit as st
from skimage.feature import hog

st.set_page_config(
    page_title="Klasifikasi Sampah",
    page_icon="♻️",
    layout="centered"
)

# ==========================================
# 1. DOWNLOAD DAN MEMUAT MODEL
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
# 2. EKSTRAKSI FITUR GAMBAR
# ==========================================

def ekstraksi_fitur_gambar(gambar_bytes):
    gambar_array = np.frombuffer(gambar_bytes, np.uint8)
    gambar = cv2.imdecode(gambar_array, cv2.IMREAD_COLOR)

    if gambar is None:
        raise ValueError("Gambar tidak dapat dibaca.")

    gambar = cv2.resize(gambar, (128, 128))
    abu = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

    fitur_hog = hog(
        abu,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        feature_vector=True
    )

    fitur_warna = []

    for channel in range(3):
        histogram = cv2.calcHist(
            [gambar], [channel], None, [32], [0, 256]
        )

        fitur_warna.extend(histogram.flatten())

    fitur = np.concatenate(
        [fitur_hog, fitur_warna]
    ).astype(np.float32)

    return fitur.reshape(1, -1)


# ==========================================
# 3. TAMPILAN APLIKASI
# ==========================================

st.title("♻️ Sistem Klasifikasi Sampah Daur Ulang")
st.write("Bank Sampah Kota Kendari")

st.info(
    "Aplikasi prototipe untuk mengklasifikasikan gambar "
    "menggunakan SVM dan Random Forest."
)

file_gambar = st.file_uploader(
    "Unggah foto sampah",
    type=["jpg", "jpeg", "png"]
)


# ==========================================
# 4. PROSES KLASIFIKASI
# ==========================================

if file_gambar is not None:

    st.image(
        file_gambar,
        caption="Foto sampah yang diunggah",
        use_container_width=True
    )

    try:
        fitur = ekstraksi_fitur_gambar(
            file_gambar.getvalue()
        )

        # Prediksi menggunakan kedua model
        hasil_svm = model_svm.predict(fitur)[0]
        hasil_rf = model_rf.predict(fitur)[0]

        # Mengambil probabilitas Random Forest
        probabilitas = model_rf.predict_proba(fitur)[0]
        keyakinan = np.max(probabilitas)

        # Ambang keyakinan awal
        batas_keyakinan = 0.60

        # Menampilkan hasil klasifikasi
        st.subheader("Hasil Klasifikasi")

        kolom1, kolom2 = st.columns(2)

        with kolom1:
            st.metric(
                "Prediksi SVM",
                str(hasil_svm)
            )

        with kolom2:
            st.metric(
                "Prediksi Random Forest",
                str(hasil_rf)
            )

        # Menampilkan detail probabilitas setiap kelas
        st.subheader("Detail Probabilitas Random Forest")

        for nama_kelas, nilai in zip(
            model_rf.classes_, probabilitas
        ):
            st.write(f"{nama_kelas}: {nilai:.2%}")

            st.progress(float(nilai))

        st.write(
            f"Keyakinan tertinggi: {keyakinan:.2%}"
        )

        # Memeriksa kesesuaian hasil kedua model
        if (
            hasil_svm == hasil_rf
            and keyakinan >= batas_keyakinan
        ):

            st.success(
                f"Jenis sampah teridentifikasi: {hasil_svm}"
            )

        else:

            st.warning(
                "Sampah tidak dapat diidentifikasi."
            )

            st.write(
                "Gambar tidak memenuhi kriteria identifikasi."
            )

    except Exception as error:
        st.error(
            f"Terjadi kesalahan saat memproses gambar: {error}"
        )
