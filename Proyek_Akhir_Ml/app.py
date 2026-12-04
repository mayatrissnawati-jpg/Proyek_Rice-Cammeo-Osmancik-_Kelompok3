"""Aplikasi prediksi jenis beras Cammeo atau Osmancik."""
import json
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Rice Classifier | Cammeo & Osmancik",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Tema biru pastel, gradien lembut, dan kartu dengan efek melayang.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root { --ink:#183653; --muted:#67819a; --blue:#5c91c9; --pale:#eaf4ff; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 8% 4%, rgba(190,220,250,.62), transparent 32%),
    radial-gradient(ellipse at 92% 12%, rgba(215,235,255,.78), transparent 30%),
    linear-gradient(135deg,#f7fbff 0%,#edf5ff 48%,#f8fbff 100%);
  color:var(--ink);
}
.block-container { max-width:1180px; padding-top:2.2rem; padding-bottom:3rem; }
#MainMenu, footer {visibility:hidden;}
header[data-testid="stHeader"] {background:transparent;}
.hero {
  position:relative; overflow:hidden; padding:2.2rem 2.4rem;
  border:1px solid rgba(255,255,255,.9); border-radius:28px;
  background:linear-gradient(115deg,rgba(255,255,255,.96),rgba(224,239,255,.92) 58%,rgba(210,231,252,.95));
  box-shadow:0 18px 45px rgba(63,112,163,.13), inset 0 1px 0 white;
  margin-bottom:1.5rem;
}
.hero:after {
 content:""; position:absolute; width:260px;height:260px;right:-55px;top:-120px;
 border-radius:50%; background:linear-gradient(135deg,rgba(255,255,255,.7),rgba(121,177,231,.22));
}
.eyebrow {color:#5484b3;text-transform:uppercase;letter-spacing:2px;font-size:.75rem;font-weight:800;}
.hero h1 {font-family:'Manrope',sans-serif;color:#173957;font-size:clamp(2rem,4vw,3rem);
 line-height:1.12;margin:.45rem 0 .65rem;font-weight:800;}
.hero p {color:#607d98;font-size:1.02rem;margin:0;max-width:680px;}
.pillrow {display:flex;gap:.55rem;flex-wrap:wrap;margin-top:1.2rem;}
.pill {background:rgba(255,255,255,.75);border:1px solid #d5e7f8;color:#47749e;
 padding:.42rem .78rem;border-radius:999px;font-size:.78rem;font-weight:700;}
.section-title {font-family:'Manrope',sans-serif;color:#1b3c5a;font-weight:800;font-size:1.25rem;margin:.5rem 0 .25rem;}
.section-sub {color:#7890a7;font-size:.9rem;margin-bottom:1rem;}
div[data-testid="stVerticalBlockBorderWrapper"] {
 border:1px solid rgba(255,255,255,.95)!important;border-radius:22px!important;
 background:rgba(255,255,255,.76)!important;
 box-shadow:0 12px 32px rgba(62,111,160,.10)!important;
}
div[data-testid="stMetric"] {
 background:linear-gradient(145deg,#fff,#edf6ff);padding:1rem 1.1rem;
 border:1px solid #deebf8;border-radius:18px;
 box-shadow:0 8px 20px rgba(65,116,165,.08);
}
div[data-testid="stMetricLabel"] {color:#7890a7!important;}
div[data-testid="stMetricValue"] {color:#244d72!important;font-weight:800;}
.stButton>button {
 border:0!important;border-radius:14px!important;padding:.72rem 1.5rem!important;
 background:linear-gradient(110deg,#6da6dc,#477fb9)!important;color:white!important;
 font-weight:800!important;box-shadow:0 9px 20px rgba(72,127,185,.25)!important;
 transition:all .2s ease!important;
}
.stButton>button:hover {transform:translateY(-2px);box-shadow:0 13px 25px rgba(72,127,185,.32)!important;}
.stTextInput input,.stNumberInput input,.stSelectbox div[data-baseweb="select"] {
 border-radius:12px!important;
}
div[data-testid="stExpander"] {background:rgba(255,255,255,.65);border:1px solid #dceafa;border-radius:16px;}
.stAlert {border-radius:15px;}
div[data-testid="stDataFrame"] {border:1px solid #dceafa;border-radius:14px;overflow:hidden;}
hr {border-color:#dceafa!important;}
footer:after {content:"Rice Classifier • Machine Learning Project";visibility:visible;display:block;text-align:center;color:#91a8bd;font-size:.78rem;padding:1rem;}
@media(max-width:700px){.hero{padding:1.5rem}.block-container{padding-left:1rem;padding-right:1rem;}}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def muat_artefak():
    model = joblib.load("model_terpilih.joblib")
    with open("metadata.json", encoding="utf-8") as f:
        meta = json.load(f)
    return model, meta

try:
    model, meta = muat_artefak()
except Exception as e:
    st.error("Model atau metadata belum bisa dimuat. Pastikan `model_terpilih.joblib` dan `metadata.json` berada satu folder dengan `app.py`.")
    st.exception(e)
    st.stop()

st.markdown(f"""
<div class="hero">
  <div class="eyebrow">🌾 Machine Learning • Rice Classification</div>
  <h1>Kenali Jenis Beras<br>Cammeo atau Osmancik</h1>
  <p>Masukkan karakteristik fisik beras, lalu biarkan model membantu memprediksi kelasnya. Tampilan sederhana, hasil mudah dibaca.</p>
  <div class="pillrow">
    <span class="pill">✨ Model: {meta['nama_model']}</span>
    <span class="pill">📅 {meta['tanggal_dibuat']}</span>
    <span class="pill">⚙️ scikit-learn {meta['versi_sklearn']}</span>
  </div>
</div>
""", unsafe_allow_html=True)

# Ringkasan performa dari metadata proyek
if "metrik_uji" in meta:
    m1, m2, m3 = st.columns(3)
    m1.metric("Akurasi data uji", f"{meta['metrik_uji'].get('accuracy', 0):.2%}")
    m2.metric("Macro F1", f"{meta['metrik_uji'].get('macro_f1', 0):.3f}")
    m3.metric("Jumlah fitur", len(meta["kolom_input"]))

with st.expander("ℹ️ Tentang aplikasi dan model"):
    st.write(
        "Model memperkirakan jenis beras dari tujuh karakteristik fisik: "
        "Area, Perimeter, Major Axis Length, Minor Axis Length, Eccentricity, "
        "Convex Area, dan Extent."
    )
    st.info("Hasil merupakan prediksi berdasarkan pola data pelatihan, bukan kepastian mutlak mengenai jenis beras.")

st.markdown('<div class="section-title">🧪 Coba prediksi jenis beras</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Isi nilai karakteristik beras di bawah ini. Nilai awal diatur ke titik tengah rentang data.</div>', unsafe_allow_html=True)

with st.container(border=True):
    isian = {}
    fitur = meta["fitur_numerik"]
    cols = st.columns(2)
    for i, kolom in enumerate(fitur):
        bawah, atas = meta["rentang_numerik"][kolom]
        bulat = float(bawah).is_integer() and float(atas).is_integer()
        with cols[i % 2]:
            if bulat:
                isian[kolom] = st.number_input(
                    kolom.replace("_", " "), min_value=int(bawah), max_value=int(atas),
                    value=int((bawah + atas) // 2), step=1, help=f"Rentang data: {bawah:.0f}–{atas:.0f}"
                )
            else:
                isian[kolom] = st.number_input(
                    kolom.replace("_", " "), min_value=float(bawah), max_value=float(atas),
                    value=float((bawah + atas) / 2), step=0.001, format="%.4f",
                    help=f"Rentang data: {bawah:.4f}–{atas:.4f}"
                )
    for kolom in meta["fitur_kategorik"]:
        isian[kolom] = st.selectbox(kolom, meta["nilai_kategorik"][kolom])
    baris = pd.DataFrame([isian])[meta["kolom_input"]]
    st.markdown("**Ringkasan nilai yang akan diprediksi**")
    st.dataframe(baris, use_container_width=True, hide_index=True)
    prediksi = st.button("✨ Prediksi jenis beras", type="primary", use_container_width=True)

if prediksi:
    hasil = model.predict(baris)[0]
    st.markdown('<div class="section-title">Hasil prediksi</div>', unsafe_allow_html=True)
    st.success(f"🌾 Model memprediksi jenis beras: **{hasil}**")
    if hasattr(model, "predict_proba"):
        peluang = model.predict_proba(baris)[0]
        tabel = pd.DataFrame({
            "Kelas": model.classes_.astype(str),
            "Peluang": peluang
        }).sort_values("Peluang", ascending=False)
        c1, c2 = st.columns([1, 1.3])
        with c1:
            for _, r in tabel.iterrows():
                st.metric(f"Kelas {r['Kelas']}", f"{r['Peluang']:.1%}")
        with c2:
            st.markdown("**Perbandingan peluang tiap kelas**")
            st.bar_chart(tabel.set_index("Kelas"))
        st.caption("Peluang dihitung oleh model dan bukan kepastian jenis beras sebenarnya.")

st.divider()
st.markdown('<div class="section-title">📂 Prediksi beberapa data sekaligus</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Unggah file CSV dari notebook untuk membandingkan hasil prediksi aplikasi dengan hasil Colab.</div>', unsafe_allow_html=True)
with st.container(border=True):
    berkas = st.file_uploader("Pilih berkas CSV", type="csv")
    if berkas is not None:
        try:
            data = pd.read_csv(berkas)
            kurang = [k for k in meta["kolom_input"] if k not in data.columns]
            if kurang:
                st.error(f"Kolom berikut tidak ada di berkas: {kurang}")
            else:
                siap = data[meta["kolom_input"]]
                data["y_prediksi_aplikasi"] = model.predict(siap)
                st.dataframe(data, use_container_width=True, hide_index=True)
                if "y_prediksi_colab" in data.columns:
                    cocok = (data["y_prediksi_colab"] == data["y_prediksi_aplikasi"]).all()
                    if cocok:
                        st.success("✅ Seluruh prediksi aplikasi sama dengan prediksi Colab.")
                    else:
                        st.error("Ada prediksi yang berbeda. Periksa urutan kolom dan versi model.")
        except Exception as e:
            st.error(f"CSV belum bisa dibaca: {e}")
