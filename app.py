import joblib
import pandas as pd
import streamlit as st
import torch
import torchvision
from PIL import Image, ImageOps

from sistem_pakar import ATURAN, rekomendasi

st.set_page_config(page_title="Klasifikasi Sampah", page_icon="♻️", layout="centered")


@st.cache_resource
def muat_model():
    bobot = torchvision.models.MobileNet_V3_Large_Weights.IMAGENET1K_V2
    cnn = torchvision.models.mobilenet_v3_large(weights=bobot)
    cnn.classifier = torch.nn.Identity()
    return (cnn.eval(), bobot.transforms(),
            joblib.load("MODEL/svm_cnn.pkl"), joblib.load("MODEL/rf_cnn.pkl"))


cnn, praproses, svm, rf = muat_model()

st.title("♻️ Sistem Klasifikasi Sampah Daur Ulang")
st.write("Prototipe pendukung pemilahan untuk Bank Sampah Kota Kendari")
st.caption("Foto hanya diproses untuk prediksi dan tidak disimpan oleh aplikasi ini. "
           "Hindari memotret wajah, dokumen, atau data pribadi.")

berkas = st.file_uploader("Unggah foto sampah", type=["jpg", "jpeg", "png"])
if berkas is None:
    st.stop()

gambar = ImageOps.exif_transpose(Image.open(berkas)).convert("RGB")
st.image(gambar, use_container_width=True)
with torch.no_grad():
    fitur = cnn(praproses(gambar).unsqueeze(0)).numpy()

p_svm = svm.predict_proba(fitur)[0]
p_rf = rf.predict_proba(fitur)[0]
kategori = str(svm.classes_[p_svm.argmax()])
cf_model = float(p_svm.max())

st.subheader("1. Hasil klasifikasi (SVM)")
st.success(f"Jenis sampah: {kategori} (probabilitas {cf_model:.1%})")
if cf_model < 0.6:
    st.warning("Model ragu. Periksa jenis sampah secara manual.")
with st.expander("Probabilitas tiap kelas"):
    st.dataframe(pd.DataFrame({"Kelas": svm.classes_, "SVM": p_svm, "Random Forest": p_rf}),
                 hide_index=True)

pilihan = ["Sesuai hasil model"] + [str(k) for k in svm.classes_]
koreksi = st.selectbox("Koreksi jenis sampah bila model salah", pilihan)
if koreksi != pilihan[0]:
    kategori, cf_model = koreksi, 1.0

st.subheader("2. Kondisi sampah")
bersih = st.radio("Kebersihan", ["bersih", "kotor"], horizontal=True)
air = st.radio("Kadar air", ["kering", "basah"], horizontal=True)
tambahan = st.multiselect("Kondisi tambahan", ["berminyak", "pecah", "berkarat"])
yakin = st.slider("Seberapa yakin Anda dengan kondisi tersebut?", 0.2, 1.0, 0.8, 0.1)

hasil = rekomendasi(kategori, cf_model, {k: yakin for k in [bersih, air, *tambahan]})

st.subheader("3. Rekomendasi (Forward Chaining + CF)")
st.info(f"{hasil['saran']}\n\nCF: {hasil['cf']:.3f}")
with st.expander("Jejak penalaran"):
    for kode, premis, kesimpulan, cf, total in hasil["jejak"]:
        st.write(f"**{kode}**: IF {' AND '.join(premis)} THEN {kesimpulan} "
                 f"(CF {cf}, gabungan {total})")
with st.expander("Basis aturan"):
    st.dataframe(pd.DataFrame(
        [(k, " AND ".join(p), h, cf) for k, p, h, cf in ATURAN],
        columns=["Kode", "IF", "THEN", "CF"]), hide_index=True)
st.caption("Bobot CF adalah asumsi awal dan belum divalidasi pakar.")
