# AI Career Advisor 🚀

AI Career Advisor adalah aplikasi berbasis Artificial Intelligence yang membantu pengguna menemukan jalur karier yang sesuai berdasarkan jurusan, skill, minat, target karier, dan CV (opsional).

Aplikasi ini memanfaatkan Large Language Model (LLM) melalui Groq API, LangChain, dan LangGraph untuk melakukan analisis karier secara otomatis dan menghasilkan rekomendasi yang personal.

---

## ✨ Fitur Utama

### 🎯 Career Recommendation

Memberikan rekomendasi beberapa pilihan karier terbaik berdasarkan:

* Jurusan
* Skill yang dimiliki
* Minat pengguna
* Target karier

---

### 📈 Skill Gap Analysis

Menganalisis:

* Skill yang sudah dimiliki
* Skill yang masih kurang
* Teknologi yang perlu dipelajari
* Prioritas pengembangan diri

---

### ⭐ Match Score

Menghitung tingkat kecocokan pengguna terhadap target karier yang dipilih.

Output meliputi:

* Persentase kecocokan
* Penjelasan skor
* Rekomendasi peningkatan

---

### 🗺️ Learning Roadmap

Menghasilkan roadmap pembelajaran selama 6 bulan untuk membantu pengguna mencapai target kariernya.

---

### 📄 CV Analysis (Opsional)

Pengguna dapat mengunggah file CV berformat PDF.

Sistem akan:

* Membaca isi CV
* Mengidentifikasi skill
* Menganalisis pengalaman
* Menghasilkan rekomendasi yang lebih akurat

Jika pengguna belum memiliki CV, fitur ini dapat dilewati.

---

### 💬 AI Career Chatbot

Chatbot berbasis AI yang memungkinkan pengguna berdiskusi mengenai:

* Karier
* Skill
* Dunia kerja
* Sertifikasi
* Teknologi
* Pengembangan diri

---

### 🗃️ Consultation History

Seluruh hasil konsultasi disimpan ke database SQLite sehingga dapat diakses kembali kapan saja.

---

## 🏗️ Teknologi yang Digunakan

### Backend

* Python
* FastAPI
* LangChain
* LangGraph
* Groq API

### Frontend

* HTML
* CSS
* JavaScript

### Database

* SQLite

### AI Model

* Llama 3.3 70B Versatile (Groq)

---

## 📂 Struktur Proyek

```text
ai-career-advisor/
│
├── app/
│   ├── chains.py
│   ├── graph.py
│   ├── nodes.py
│   ├── state.py
│   ├── chatbot.py
│   ├── chat_memory.py
│   ├── cv_parser.py
│   └── database.py
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   ├── index.html
│   ├── history.html
│   └── detail.html
│
├── uploads/
│
├── web.py
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

# 📸 Tampilan Aplikasi

## Halaman Utama

![halUtama](image-1.png)
![halUtama2](image-2.png)

## Hasil Analisis Karier



---

## Upload CV

![uploadCV](image-3.png)

---

## Chatbot AI Career Advisor

[Masukkan Screenshot Chatbot di sini]

![chatbot](image-6.png)

## Riwayat Konsultasi

[Masukkan Screenshot Riwayat Konsultasi di sini]

![riwayat](image-5.png)

# ⚙️ Instalasi

## 1. Clone Repository

```bash
git clone https://github.com/USERNAME/ai-career-advisor.git

cd ai-career-advisor
```

---

## 2. Buat Virtual Environment

Windows:

```bash
python -m venv venv
```

Aktifkan:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependency

```bash
pip install -r requirements.txt
```

---

## 4. Konfigurasi API Key

Buat file `.env`

```env
GROQ_API_KEY=YOUR_API_KEY
```

Dapatkan API Key dari:

https://console.groq.com

---

## 5. Jalankan Aplikasi

```bash
uvicorn web:app --reload
```

---

## 6. Buka Browser

```text
http://127.0.0.1:8000
```

---

# 🧠 Cara Kerja Sistem

1. Pengguna mengisi jurusan, skill, minat, dan target karier.
2. Pengguna dapat mengunggah CV (opsional).
3. Sistem membaca data pengguna.
4. LangGraph menjalankan workflow AI.
5. LLM melakukan analisis.
6. Sistem menghasilkan:

   * Career Recommendation
   * Skill Gap Analysis
   * Match Score
   * Learning Roadmap
7. Hasil disimpan ke database SQLite.
8. Riwayat konsultasi dapat dilihat kembali.

---

# 🔄 Workflow AI

```text
CV Analysis
      ↓
Interest Analysis
      ↓
Career Recommendation
      ↓
Skill Gap Analysis
      ↓
Match Score
      ↓
Learning Roadmap
```

---

# 🎯 Target Pengguna

Aplikasi ini dapat digunakan oleh:

* Mahasiswa
* Fresh Graduate
* Career Switcher
* Pencari Kerja
* Profesional yang ingin meningkatkan skill

Dari berbagai jurusan seperti:

* Informatika
* Sistem Informasi
* Hukum
* Kedokteran
* Akuntansi
* Manajemen
* Teknik Sipil
* Teknik Mesin
* Pendidikan
* Dan jurusan lainnya

---

# 🚀 Pengembangan Selanjutnya

Beberapa fitur yang direncanakan:

* Login dan Register User
* Dashboard Statistik
* Export PDF
* Multi User Support
* Memory Percakapan Permanen
* Integrasi Job Recommendation
* RAG (Retrieval Augmented Generation)
* Deployment Cloud

---

# 👨‍💻 Author

Nama: FAIZ FIRZATULLAH OKTAVIAN

Universitas: Universitas Islam Riau

Program Studi: Teknik Informatika

Tahun: 2026

