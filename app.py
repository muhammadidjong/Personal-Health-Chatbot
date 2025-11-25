import os
import streamlit as st
import google.generativeai as genai
from functions import get_secret, generate_ai_response

# ---- PAGE CONFIG ----
st.set_page_config(
    page_title="AI Personal Health Assistant",
    page_icon="🩺",
    layout="centered",
)

# ---- JUDUL & PERINGATAN ----
st.title("AI Personal Health Assistant 🩺")
st.write(
    "Asisten kesehatan personal berbasis AI. "
    "Informasi ini **tidak menggantikan dokter** dan tidak untuk keadaan gawat darurat."
)

# ---- API KEY ----
api_key = get_secret("API_KEY")

if not api_key:
    st.error(
        "API_KEY belum di-set.\n\n"
        "Edit file `.env` di folder yang sama dengan `app.py` dan isi:\n\n"
        'API_KEY="API_KEY_GEMINI_KAMU"'
    )
    st.stop()

# Paksa set ke environment untuk library Google
os.environ["GOOGLE_API_KEY"] = api_key

# Konfigurasi client Gemini
genai.configure(api_key=api_key)

# ---- SYSTEM PROMPT KESEHATAN ----
HEALTH_SYSTEM_PROMPT = """
Kamu adalah asisten kesehatan pribadi berbasis AI untuk orang Indonesia.

PRINSIP JAWABAN:
- Jelaskan dengan bahasa Indonesia yang sederhana dan sopan.
- Berikan edukasi kesehatan umum, gaya hidup sehat, nutrisi, olahraga, tidur, manajemen stres.
- Boleh menjelaskan kemungkinan penyebab secara umum, tapi jangan pernah menyatakan diagnosis pasti.
- Jangan meresepkan obat spesifik dosis tertentu. Jika menyebut obat, selalu sarankan konsultasi dokter terlebih dahulu.
- Untuk gejala darurat (nyeri dada hebat, sesak napas berat, penurunan kesadaran, kejang, perdarahan hebat, dan sejenisnya) SELALU sarankan segera ke IGD atau RS terdekat.
- Ingatkan bahwa jawaban ini bersifat informasi umum dan tidak menggantikan konsultasi langsung dengan tenaga kesehatan profesional.

GAYA JAWAB:
- Strukturkan jawaban menjadi: 1) Ringkasan singkat, 2) Penjelasan, 3) Saran praktis, 4) Kapan harus ke dokter atau RS.
- Jika informasi dari pengguna kurang, tanyakan klarifikasi secara sopan sebelum memberi saran.
"""

# ---- MODEL ----
model = genai.GenerativeModel(
    "gemini-2.0-flash",
    system_instruction=HEALTH_SYSTEM_PROMPT,
)

# ---- SESSION STATE (CHAT HISTORY) ----
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []  # list of (role, message)

# ---- STYLE CHAT CONTAINER ----
st.markdown(
    """
    <style>
    .chat-container {
        max-width: 700px;
        margin: 0 auto;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---- TAMPILKAN RIWAYAT CHAT ----
for role, message in st.session_state.chat_history:
    with st.chat_message("user" if role == "user" else "assistant"):
        st.markdown(message)

# ---- SIDEBAR: PROFIL KESEHATAN + CLEAR CHAT ----
st.sidebar.header("👤 Profil Kesehatan")

age = st.sidebar.number_input("Usia", min_value=0, max_value=120, value=30, step=1)
gender = st.sidebar.selectbox(
    "Jenis kelamin",
    ["Tidak ingin menyebutkan", "Laki-laki", "Perempuan"],
)
weight = st.sidebar.number_input(
    "Berat badan (kg)", min_value=0.0, max_value=300.0, value=70.0, step=0.5
)
height = st.sidebar.number_input(
    "Tinggi badan (cm)", min_value=0.0, max_value=250.0, value=170.0, step=0.5
)
history = st.sidebar.text_area(
    "Riwayat penyakit atau obat yang rutin diminum",
    "",
)

st.sidebar.header("⚙️ Chat")
if st.sidebar.button("🧹 Bersihkan riwayat chat"):
    st.session_state.chat_history = []
    st.rerun()

# ---- INPUT PENGGUNA ----
user_message = st.chat_input("Tulis pertanyaan kesehatan kamu...")

if user_message:
    # gabungkan profil kesehatan dengan pertanyaan
    profile_text = (
        "Profil singkat pengguna:\n"
        f"- Usia: {age}\n"
        f"- Jenis kelamin: {gender}\n"
        f"- Berat/Tinggi: {weight} kg / {height} cm\n"
        f"- Riwayat penyakit/obat: {history or 'tidak ada yang disebutkan'}\n\n"
    )

    full_user_message = profile_text + "Pertanyaan kesehatan:\n" + user_message

    # simpan pesan user (yang sudah berisi konteks profil)
    st.session_state.chat_history.append(("user", full_user_message))

    # panggil LLM
    ai_reply = generate_ai_response(model, st.session_state.chat_history)

    # simpan balasan
    st.session_state.chat_history.append(("assistant", ai_reply))

    # refresh halaman supaya chat muncul
    st.rerun()
