# 🩺 AI Personal Health Assistant (Gemini 2.0 Flash + Streamlit)

Asisten kesehatan personal berbasis AI untuk pengguna di Indonesia.  
Memberikan penjelasan kesehatan umum, gaya hidup sehat, nutrisi, olahraga, tidur, dan manajemen stres.

> ⚠️ Catatan penting  
> Aplikasi ini hanya untuk edukasi dan informasi umum.  
> Tidak menggantikan konsultasi dengan dokter atau tenaga kesehatan profesional.  
> Tidak untuk keadaan gawat darurat.

---

## 🚀 Fitur

- Menggunakan model **gemini-2.0-flash**
- Chat berbasis riwayat percakapan (chat history)
- Profil kesehatan di sidebar  
  (usia, jenis kelamin, berat, tinggi, riwayat penyakit/obat)
- Konfigurasi lewat file `.env`
- Siap dijalankan secara lokal dengan Streamlit

---

## 📁 Struktur Project

```text
app.py              # Main Streamlit app
functions.py        # Helper untuk panggil Gemini
assets/             # Gambar dan aset statis
  manutd_logo.png   # Contoh logo (boleh diganti)
.env                # Menyimpan API key Gemini (tidak ikut Git)
requirements.txt    # Dependency Python
