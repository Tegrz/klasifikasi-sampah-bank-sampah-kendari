"""Sistem pakar: forward chaining + certainty factor (CF).
Bobot CF adalah ASUMSI AWAL penulis, belum divalidasi pakar."""

# (kode, premis yang semuanya harus terpenuhi, kesimpulan, CF aturan)
ATURAN = [
    ("R01", ["Paper"], "serat", 1.0),
    ("R02", ["Cardboard"], "serat", 1.0),
    ("R03", ["Glass"], "material_keras", 1.0),
    ("R04", ["Metal"], "material_keras", 1.0),
    ("R05", ["Plastic"], "plastik", 1.0),
    ("R06", ["serat", "basah"], "perlu_dikeringkan", 0.9),
    ("R07", ["serat", "berminyak"], "tidak_layak", 0.9),
    ("R08", ["serat", "bersih", "kering"], "layak", 0.9),
    ("R09", ["plastik", "bersih"], "layak", 0.85),
    ("R10", ["plastik", "kotor"], "perlu_dibersihkan", 0.9),
    ("R11", ["plastik", "berminyak"], "perlu_dibersihkan", 0.8),
    ("R12", ["plastik", "basah"], "perlu_dikeringkan", 0.7),
    ("R13", ["material_keras", "bersih"], "layak", 0.9),
    ("R14", ["material_keras", "kotor"], "perlu_dibersihkan", 0.8),
    ("R15", ["Glass", "pecah"], "penanganan_khusus", 0.95),
    ("R16", ["Metal", "berkarat"], "perlu_diperiksa", 0.7),
    ("R17", ["perlu_dibersihkan"], "tunda_setor", 0.9),
    ("R18", ["perlu_dikeringkan"], "tunda_setor", 0.9),
    ("R19", ["perlu_diperiksa"], "tunda_setor", 0.8),
    ("R20", ["layak"], "setor", 0.95),
    ("R21", ["tidak_layak"], "residu", 0.95),
    ("R22", ["penanganan_khusus"], "pisahkan", 0.95),
    ("R23", ["serat", "kotor"], "perlu_diperiksa", 0.8),
]

# Urutan prioritas: keputusan yang lebih hati-hati menang.
KEPUTUSAN = [
    ("pisahkan", "Pisahkan dan bungkus, serahkan sebagai sampah berbahaya/tajam."),
    ("residu", "Jangan disetor sebagai bahan daur ulang (residu)."),
    ("tunda_setor", "Tunda setor: bersihkan, keringkan, atau periksa dulu."),
    ("setor", "Layak disetor ke bank sampah."),
]


def gabung_cf(cf1, cf2):
    return cf1 + cf2 * (1 - cf1)


def forward_chaining(fakta):
    """fakta: {nama: CF 0..1}. Mengulang sampai tidak ada aturan baru."""
    fakta = {k: v for k, v in fakta.items() if v > 0}
    terpakai, jejak = set(), []
    while True:
        siap = [a for a in ATURAN
                if a[0] not in terpakai and all(p in fakta for p in a[1])]
        if not siap:
            return fakta, jejak
        # Aturan yang premisnya masih bisa diperkuat aturan lain ditunda.
        belum = {a[2] for a in ATURAN
                 if a[0] not in terpakai and all(p in fakta for p in a[1])}
        kandidat = [a for a in siap if not belum.intersection(a[1])] or siap
        kode, premis, hasil, cf_aturan = kandidat[0]
        cf = min(fakta[p] for p in premis) * cf_aturan
        fakta[hasil] = gabung_cf(fakta.get(hasil, 0), cf)
        terpakai.add(kode)
        jejak.append((kode, premis, hasil, round(cf, 4), round(fakta[hasil], 4)))


def rekomendasi(kategori, cf_model, kondisi):
    """kategori: kelas hasil model; cf_model: probabilitas model;
    kondisi: {nama_kondisi: CF keyakinan pengguna}."""
    fakta, jejak = forward_chaining({kategori: cf_model, **kondisi})
    hasil = {"keputusan": None, "saran": "Belum ada aturan yang cocok. Periksa manual.",
             "cf": 0.0, "jejak": jejak,
             "peringatan": "Model ragu, pastikan jenis sampah secara manual."
             if cf_model < 0.6 else ""}
    for nama, saran in KEPUTUSAN:
        if nama in fakta:
            hasil.update(keputusan=nama, saran=saran, cf=round(fakta[nama], 4))
            break
    return hasil