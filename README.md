# 🎓 EduGame SD - Aplikasi Belajar Interaktif Ceria! 🌟

Selamat datang di repositori **EduGame SD**! Aplikasi ini adalah platform edukasi interaktif berbasis **Streamlit** yang dirancang khusus untuk anak-anak Sekolah Dasar (SD). Dengan memanfaatkan kekuatan *Google Sheets* sebagai sumber data yang dinamis, guru/orang tua dapat menambahkan dan mengubah soal kapan saja secara *real-time*.

---

## ✨ Fitur Unggulan

- **📱 Tampilan Responsif (Mobile Friendly)**
  Desain dikonfigurasi penuh menggunakan Flexbox dan injeksi CSS sehingga dijamin rapi, tombol jawaban melebar penuh, dan navigasi tetap sebaris sempurna—bahkan di layar *handphone* sekecil 6 inch sekalipun!
- **🌐 100% Integrasi Google Sheets Tanpa API Key**
  Aplikasi menarik data soal langsung dari tautan publik CSV (baik format `Matematika` maupun `Bahasa Inggris` dengan *hint* dan *explanation* beraneka gaya didukung secara dinamis).
- **❤️ Sistem Nyawa (Lives System)**
  Permainan memberikan tantangan maksimal kepada anak dengan membekali mereka **10 Nyawa (❤️ 10)**. Semakin banyak jawaban salah, semakin berkurang nyawa mereka. Jika nyawa habis `(❤️ 0)`, tantangan dinyatakan *Game Over* dan layar nilai akhir otomatis muncul!
- **🎵 Tembakan Suara Otomatis (Web Audio API)**
  Fitur efek suara (Sound Effects) menggunakan `HTML5 Audio` via `Javascript` memastikan suara langsung *nge-play* dan terhenti mandiri saat anak memecahkan misteri soal (*cring* untuk Benar, dan *tett* untuk Salah) **tanpa bug audio menumpuk**.
- **🧭 Navigasi Modern Cepat (Fast Chevron)**
  Menu maju `▶` dan mundur `◀` didesain sangat minimalis tanpa menggunakan *padding*, tidak merusak pandangan soal utama, memudahkan lompatan antar soal secara asik!

---

## 🛠️ Teknologi Pembuatan (Tech Stack)

| Ikon | Teknologi | Fungsi |
|---|---|---|
| 🐍 | **Python 3** | Bahasa pemrograman inti (Backend & Logika Game) |
| 🎈 | **Streamlit** | Framework UI interaktif berbasis server (*Frontend*) |
| 🐼 | **Pandas** | Parsing matriks CSV data cepat *(Data Manipulation)* |
| 🎨 | **HTML & CSS** | Custom styling ekstensif (Warna, Navigasi, Responsivitas) |
| 🟨 | **Javascript** | Modul pemutar manipulasi Audio MP3 *(Scripting)* |

---

## ⚙️ Cara Instalasi & Menjalankan

Langkah-langkah untuk mencoba aplikasi di mesin Anda (*Localhost*):

1. **Buka Terminal / Command Prompt** dan arahkan ke dalam direktori aplikasi ini:
   ```bash
   cd c:\STR_SD
   ```
2. **Install Dependensi Utama** (Pastikan Python sudah terinstal di komputer Anda):
   ```bash
   pip install -r requirements.txt
   ```
3. **Jalankan EduGame SD**:
   ```bash
   streamlit run app.py
   ```
4. **Mainkan!** 🎉
   Browser akan terbuka otomatis di alamat `http://localhost:8501`.

---

## 📂 Struktur Direktori

```text
C:\STR_SD\
├── 📄 app.py                  # Skrip utama aplikasi antar-muka Streamlit
├── 📄 data_manager.py         # Skrip penarik dan pemroses koneksi Google Sheets
├── 📄 requirements.txt        # Daftar modul Python instalasi (streamlit, pandas)
├── 📄 README.md               # Dokumentasi (Anda sedang membaca file ini!)
└── 📁 asset/                  # Direktori media luring (offline)
    ├── 🎶 ok.mp3              # Efek suara "Jawaban Benar"
    ├── 🎶 fail.mp3            # Efek suara "Jawaban Salah"
    └── 🖼️ (Media Lainnya)      # (Placeholder Assets, Background)
```

---

## 📋 Panduan Penulisan Tabel di *Google Sheets*

Pastikan file Sheet yang dipakai disetel berbagi menjadi **"Anyone with the link can view"**.

### Mode 1: Logika Matematika
- **Kolom Standar**: `Pertanyaan`, `Pilihan A`, `Pilihan B`, `Pilihan C`, `Pilihan D`, `Kunci Jawaban`.

### Mode 2: Logika Bahasa Inggris
- **Kolom Standar Lengkap**: `soal`, `A`, `B`, `C`, `D`, `E`, `kunci`, `desc_kunci` *(Opsi Penjelasan/Explanation)*, `show_hint` *(Opsi Petunjuk)*.

Aplikasi akan memadukan semua nama kolom tersebut menuju **struktur standar internal secara dinamis** sehingga tidak peduli apapun modenya, game akan memuatnya dengan rapi!

---

> Diciptakan dengan 💖 untuk kemajuan edukasi Anak-Anak Indonesia! Belajar Jadi Petualangan! 🎈
