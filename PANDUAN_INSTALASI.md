# Panduan Instalasi dan Penggunaan AI Career Advisor

## I. Persyaratan Sistem

- Python 3.8 atau lebih tinggi
- Pip (Python package manager)
- Groq API Key (gratis)
- RAM minimal 4GB
- Storage minimal 500MB
- Browser modern (Chrome, Firefox, Safari, Edge)

## II. Langkah Instalasi

### A. Persiapan Awal

1. **Download/Clone Project**
   ```bash
   cd "C:\semester 6\ai-career-advisor"
   ```

2. **Buat Virtual Environment**
   ```bash
   python -m venv venv
   ```

3. **Activate Virtual Environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

### B. Install Dependencies

```bash
pip install -r requirements.txt
```

### C. Setup API Key

1. Kunjungi https://console.groq.com/
2. Login/Register (gratis)
3. Generate API key
4. Buka file `.env` di project folder
5. Masukkan API key:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

### D. Verifikasi Setup

Jalankan test script:
```bash
python test_setup.py
```

Expected output:
```
✓ Python 3.10
✓ .env file found
✓ fastapi
✓ langchain
✓ Database initialized
✓ Chat working!
```

## III. Menjalankan Aplikasi

### A. Start Server

```bash
python web.py
```

Tunggu sampai muncul:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### B. Akses Aplikasi

Buka browser dan pergi ke:
```
http://localhost:8000
```

## IV. Cara Menggunakan Aplikasi

### A. Fitur Chat

1. Scroll ke bagian "Chat dengan AI Assistant" (bagian atas)
2. Lihat welcome message dari AI
3. Ketik pesan di input field: "Tanyakan tentang karier..."
4. Tekan **Enter** atau klik tombol **Send** (panah ungu)
5. Tunggu respons AI (3-5 detik)

**Contoh pertanyaan yang bisa diajukan:**
- "Apa perbedaan antara Data Scientist dan Data Engineer?"
- "Skill apa yang penting untuk menjadi AI Engineer?"
- "Bagaimana cara memulai belajar Machine Learning?"
- "Apa itu tech stack?"

### B. Fitur Career Analysis

1. Scroll ke bagian "Analisis Karier Mendalam"
2. Isi form yang tersedia:
   - **Jurusan/Pendidikan**: Misal "Teknik Informatika"
   - **Target Karier**: Misal "Data Scientist"
   - **Skill yang Dimiliki**: Python, SQL, Git (pisahkan dengan koma)
   - **Minat dan Ketertarikan**: "Analisis data dan machine learning"
3. (Opsional) Upload file CV dalam format PDF
4. Klik tombol **"Analisis Karier"**
5. Tunggu proses analisis (5-10 detik)

**Output yang akan diterima:**
- **Career Recommendation**: 5+ pilihan karier dengan penjelasan
- **Skill Gap Analysis**: Skill apa yang masih kurang
- **Match Score**: Persentase kecocokan untuk setiap karier
- **Learning Roadmap**: Roadmap pembelajaran 6 bulan

### C. Melihat Riwayat Konsultasi

1. Klik tombol **"📚 Riwayat Konsultasi"** di header
2. Lihat daftar semua analisis yang pernah dilakukan
3. Klik salah satu item untuk melihat detail lengkapnya

## V. Troubleshooting

### Error: "sendMessage is not defined"
- **Solusi**: 
  - Refresh browser: `Ctrl+Shift+R` (Windows) atau `Cmd+Shift+R` (Mac)
  - Clear cache: `Ctrl+Shift+Delete`

### Error: "API Key Invalid"
- **Solusi**:
  - Generate API key baru di https://console.groq.com/
  - Update file `.env`
  - Restart server

### Chat tidak merespon
- **Solusi**:
  - Buka DevTools: `F12`
  - Lihat tab **Console**
  - Cek apakah ada error message
  - Restart server: Ctrl+C kemudian `python web.py`

### Database error
- **Solusi**:
  ```bash
  python reset_and_test.py
  ```

### Port 8000 sudah terpakai
- **Solusi**:
  ```bash
  python -m uvicorn web:app --port 8080
  # Kemudian buka: http://localhost:8080
  ```

## VI. File-File Penting

```
ai-career-advisor/
├── web.py                  # Main application
├── main.py                 # CLI version
├── requirements.txt        # Dependencies list
├── .env                    # API configuration (JANGAN COMMIT)
├── README.md               # Dokumentasi utama
├── test_setup.py           # Setup verification
├── reset_and_test.py       # Reset & test script
│
├── app/
│   ├── chatbot.py          # Chat functionality
│   ├── chains.py           # LLM configuration
│   ├── graph.py            # LangGraph workflow
│   ├── nodes.py            # Graph nodes
│   ├── state.py            # State management
│   ├── database.py         # Database operations
│   ├── chat_memory.py      # Chat history
│   ├── cv_parser.py        # PDF processing
│   ├── prompts.py          # LLM prompts
│   └── memory.py           # Memory management
│
├── templates/
│   ├── index.html          # Main page
│   ├── history.html        # History page
│   └── detail.html         # Detail page
│
├── static/
│   ├── script.js           # Frontend logic
│   └── style.css           # Styling
│
└── data/
    └── cv.pdf              # Sample CV (optional)
```

## VII. Informasi Teknis

### LLM Model
- **Provider**: Groq
- **Model**: llama-3.3-70b-versatile
- **Response Time**: 2-10 detik (tergantung API)
- **Max Tokens**: ~4000

### Database
- **Type**: SQLite3
- **File**: career_advisor.db
- **Tables**: consultations, (future: users, sessions)

### Chat History
- **Storage**: chat_history.json
- **Max Messages**: 50
- **Auto-cleared**: No (manual delete)

## VIII. Tips & Trik

### Mengoptimalkan Hasil Career Analysis

1. **Skill input**: Sebutkan skill dengan detail
   - ❌ "Bagus di programming"
   - ✅ "Python, JavaScript, SQL, Git, Docker"

2. **Interest input**: Jelaskan dengan konteks
   - ❌ "Tertarik AI"
   - ✅ "Tertarik dengan machine learning dan data analysis, terutama untuk business intelligence"

3. **Upload CV**: Berikan CV yang lengkap dan up-to-date
   - CV akan dianalisis otomatis
   - Skill dari CV akan diintegrasikan

### Tips Chat

1. **Be specific**: Pertanyaan spesifik = jawaban lebih relevan
2. **Use context**: Referensi hasil analysis sebelumnya
3. **Ask follow-up**: Bisa follow-up dari jawaban AI
4. **Clear history**: Jika chat terlalu panjang, clear history

## IX. Performa & Limitasi

### Kecepatan
| Operasi | Waktu |
|---------|-------|
| Chat response | 3-5 detik |
| Career analysis | 8-12 detik |
| Page load | 1-2 detik |
| Database query | <100ms |

### Kapasitas
- Max chat history: 50 messages
- Max consultation history: Unlimited (SQLite limit ~1-2GB)
- File upload max: 10MB

### Batasan AI
- Chat tidak bisa: Akses internet real-time, memberikan saran medis/legal
- Bahasa: Hanya Bahasa Indonesia
- Context window: ~4000 tokens (roughly 1000 words)

## X. Kontak & Support

Jika ada masalah:

1. **Check Documentation**: Baca README.md dan file ini
2. **Check Logs**: Lihat console output dari server
3. **Debug**: Buka DevTools (F12) dan cek console
4. **Reset**: Jalankan `python reset_and_test.py`

---

