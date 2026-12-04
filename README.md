# Proyek_Rice-Cammeo-Osmancik-_Kelompok3

# 🌾 Rice Classifier — Cammeo & Osmancik

Aplikasi web berbasis **Machine Learning** untuk memprediksi jenis beras **Cammeo** atau **Osmancik** berdasarkan karakteristik fisiknya.

## 🚀 Demo Aplikasi

**Link deploy:** https://rice-cammeo-osmancik.streamlit.app/

## 📌 Tentang Proyek

Proyek ini mengembangkan model klasifikasi untuk membedakan dua jenis beras, yaitu Cammeo dan Osmancik. Pengguna dapat memasukkan nilai karakteristik fisik beras melalui aplikasi, kemudian sistem menampilkan hasil prediksi beserta peluang setiap kelas (jika didukung model).

Aplikasi juga menyediakan fitur untuk menguji beberapa data sekaligus menggunakan file CSV.

## ✨ Fitur

- Prediksi jenis beras Cammeo atau Osmancik.
- Input tujuh karakteristik fisik beras.
- Menampilkan hasil prediksi model.
- Menampilkan peluang prediksi untuk setiap kelas.
- Prediksi beberapa baris data sekaligus melalui unggahan CSV.
- Membandingkan hasil prediksi aplikasi dengan hasil prediksi dari notebook apabila kolom pembanding tersedia.

## 🧪 Karakteristik yang Digunakan

Model menggunakan tujuh fitur berikut:

| No. | Fitur | Keterangan |
|---|---|---|
| 1 | `Area` | Luas beras |
| 2 | `Perimeter` | Keliling beras |
| 3 | `Major_Axis_Length` | Panjang sumbu utama |
| 4 | `Minor_Axis_Length` | Panjang sumbu minor |
| 5 | `Eccentricity` | Nilai eksentrisitas |
| 6 | `Convex_Area` | Luas area convex |
| 7 | `Extent` | Rasio area beras terhadap bounding box |

## 🤖 Model Machine Learning

Model terpilih pada artefak proyek adalah **Varian 2 — penyetelan k-NN**.

Berdasarkan metadata model yang disertakan:

| Metrik | Hasil |
|---|---:|
| Akurasi data uji | 90,94% |
| Macro F1-score | 0,907 |

Model dan metrik tersebut dimuat dari file artefak serta `metadata.json` yang ada di repositori.

## 🛠️ Teknologi

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Jupyter Notebook

## 📂 Struktur Proyek

```text
Proyek_Rice-Cammeo-Osmancik-_Kelompok3/
├── EDA_Kelompok_3.ipynb
├── P12A_Bersama_Praproses_dan_Pembagian.ipynb
├── P12B_Varian1_kNN_Dasar.ipynb
├── P12C_Varian2_Penyetelan_kNN.ipynb
├── P12D_Varian3_Naive_Bayes.ipynb
├── P13_Perbandingan_Tiga_Varian.ipynb
├── P14_Artefak_dan_Aplikasi.ipynb
├── app.py
├── model_terpilih.joblib
├── metadata.json
├── requirements.txt
├── lima_baris_uji.csv
└── Proyek_Akhir_Ml/
    ├── app.py
    ├── model_terpilih.joblib
    ├── metadata.json
    ├── requirements.txt
    └── lima_baris_uji.csv
```

Folder `Proyek_Akhir_Ml/` berisi aplikasi dengan tampilan antarmuka yang lebih lengkap. Untuk deployment versi tersebut, gunakan file utama **`Proyek_Akhir_Ml/app.py`** sebagai *Main file path* di Streamlit Community Cloud.


## ⚠️ Catatan Penggunaan

Hasil yang ditampilkan merupakan prediksi berdasarkan pola data yang digunakan untuk melatih model. Hasil tersebut bukan kepastian mutlak mengenai jenis beras sebenarnya. Peluang prediksi juga merupakan keluaran perhitungan model, bukan jaminan kebenaran.

## 👥 Tim Pengembang

**Kelompok 3**

- Shinta Agustina — 2488010020
- Khajizatu Sidqiyah — 2488010044
- Maya Trisnawati — 2488010050

---

Dibuat untuk proyek pembelajaran Machine Learning.
