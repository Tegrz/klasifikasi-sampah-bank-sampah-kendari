
import os
import cv2
import joblib
import gdown
import numpy as np
import streamlit as st
from skimage.feature import hog

# ==========================================
# 1. KONFIGURASI APLIKASI
# ==========================================

st.set_page_config(
    page_title="Klasifikasi Sampah",
    page_icon="♻️",
    layout="centered"
)

# ==========================================
# 2. DOWNLOAD DAN MEMUAT MODEL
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

            try:
                hasil = gdown.download(
                    f"https://drive.google.com/uc?id={file_id}",
                    path_model,
                    quiet=False
                )

                if hasil is None:
                    st.error(f"Gagal mengunduh {nama_file}.")
                    st.stop()

            except Exception as error:
                st.error(f"Gagal mengunduh model: {error}")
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
# 3. EKSTRAKSI FITUR GAMBAR
# ==========================================

def ekstraksi_fitur_gambar(gambar_bytes):

    gambar_array = np.frombuffer(gambar_bytes, np.uint8)

    gambar = cv2.imdecode(
        gambar_array,
        cv2.IMREAD_COLOR
    )

    if gambar is None:
        raise ValueError("Gambar tidak dapat dibaca.")

    gambar = cv2.resize(gambar, (128, 128))

    abu = cv2.cvtColor(
        gambar,
        cv2.COLOR_BGR2GRAY
    )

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
            [gambar],
            [channel],
            None,
            [32],
            [0, 256]
        )

        fitur_warna.extend(histogram.flatten())

    fitur = np.concatenate(
        [fitur_hog, fitur_warna]
    ).astype(np.float32)

    return fitur.reshape(1, -1)


# ==========================================
# 4. DETEKSI WAJAH
# ==========================================

def deteksi_wajah(gambar_bytes):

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

    abu = cv2.cvtColor(
        gambar,
        cv2.COLOR_BGR2GRAY
    )

    detektor = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    if detektor.empty():
        raise RuntimeError("Detektor wajah gagal dimuat.")

    wajah = detektor.detectMultiScale(
        abu,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(40, 40)
    )

    return len(wajah) > 0


# ==========================================
# 5. TAMPILAN APLIKASI
# ==========================================

st.title("♻️ Sistem Klasifikasi Sampah Daur Ulang")

st.write("Bank Sampah Kota Kendari")

st.info(
    "Aplikasi prototipe untuk mengklasifikasikan "
    "gambar sampah menggunakan SVM dan Random Forest."
)

file_gambar = st.file_uploader(
    "Unggah foto sampah",
    type=["jpg", "jpeg", "png"]
)


# ==========================================
# 6. PROSES KLASIFIKASI
# ==========================================

if file_gambar is not None:

    gambar_bytes = file_gambar.getvalue()

    st.image(
        gambar_bytes,
        caption="Foto yang diunggah",
        use_container_width=True
    )

    try:

        st.subheader("Hasil Klasifikasi")

        # Pemeriksaan gambar wajah
        if deteksi_wajah(gambar_bytes):

            st.warning(
                "Gambar tidak dapat diidentifikasi "
                "sebagai sampah daur ulang."
            )

        else:

            # Ekstraksi fitur
            fitur = ekstraksi_fitur_gambar(
                gambar_bytes
            )

            # Prediksi SVM
            hasil_svm = model_svm.predict(fitur)[0]

            # Prediksi Random Forest
            hasil_rf = model_rf.predict(fitur)[0]

            # Membandingkan hasil kedua model
            if hasil_svm == hasil_rf:

                st.success(
                    f"Jenis sampah teridentifikasi: {hasil_rf}"
                )

            else:

                st.warning(
                    "Gambar tidak dapat diidentifikasi "
                    "dengan yakin karena hasil kedua model berbeda."
                )

    except Exception as error:

        st.error(
            f"Terjadi kesalahan saat memproses gambar: {error}"
        )
