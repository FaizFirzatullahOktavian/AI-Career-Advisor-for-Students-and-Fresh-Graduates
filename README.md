# AI Career Advisor - Dokumentasi Proyek


## Daftar Isi

1. [Pendahuluan](#pendahuluan)
2. [Deskripsi Proyek](#deskripsi-proyek)
3. [Fitur Utama](#fitur-utama)
4. [Teknologi yang Digunakan](#teknologi-yang-digunakan)
5. [Instalasi dan Setup](#instalasi-dan-setup)
6. [Panduan Penggunaan](#panduan-penggunaan)
7. [Hasil dan Pengujian](#hasil-dan-pengujian)
8. [Kesimpulan](#kesimpulan)

---

## Pendahuluan

Aplikasi **AI Career Advisor** adalah sistem berbasis web yang mengintegrasikan teknologi Large Language Model (LLM) untuk memberikan rekomendasi karier yang dipersonalisasi kepada pengguna. Sistem ini dirancang untuk membantu mahasiswa dan pencari kerja dalam mengidentifikasi jalur karier yang paling sesuai dengan skill, minat, dan pengalaman mereka.

Dengan menggunakan teknologi terkini seperti LangGraph, Groq API, dan FastAPI, aplikasi ini mampu memberikan analisis mendalam tentang skill gap dan menyediakan roadmap pembelajaran yang terstruktur.

---

## Deskripsi Proyek

### Latar Belakang

Dalam era transformasi digital ini, pemilihan karier menjadi semakin kompleks dengan banyaknya pilihan dan tuntutan skill yang terus berkembang. Banyak mahasiswa dan pencari kerja mengalami kesulitan dalam:

- Mengidentifikasi karier yang sesuai dengan profil mereka
- Memahami skill gap antara skill yang dimiliki dan yang dibutuhkan
- Merencanakan roadmap pembelajaran yang efektif

### Tujuan Proyek

Tujuan utama dari proyek ini adalah:

1. Mengembangkan aplikasi web yang dapat memberikan rekomendasi karier berbasis AI
2. Mengimplementasikan fitur chat interaktif untuk konsultasi karier
3. Menyediakan analisis skill gap yang detail dan actionable
4. Membuat roadmap pembelajaran yang disesuaikan dengan goal karier pengguna
5. Mengintegrasikan teknologi LLM modern (Groq) untuk respons yang natural dan personal

### Scope Proyek

**Yang Diimplementasikan:**
- ✅ Web interface responsif dengan FastAPI
- ✅ Chat functionality dengan LLM integration
- ✅ Career analysis dengan LangGraph workflow
- ✅ Database untuk menyimpan history konsultasi
- ✅ File upload untuk CV analysis
- ✅ Skill gap analysis dan learning roadmap

**Yang Tidak Diimplementasikan:**
- ❌ Mobile app (hanya web)
- ❌ Multi-language support (hanya Bahasa Indonesia)
- ❌ Payment/subscription system
- ❌ Integration dengan job portal

---

## Fitur Utama

### 1. Chat dengan AI Assistant
- Real-time chat interface yang user-friendly
- AI Assistant yang memahami konteks karier
- Response time rata-rata 2-10 detik
- Menyimpan history chat untuk reference

### 2. Career Analysis
- Analisis berdasarkan input skill, minat, dan goal
- Output: rekomendasi 5+ karier terbaik
- Match score untuk setiap rekomendasi
- Detailed explanation untuk setiap karier

### 3. Skill Gap Analysis
- Identifikasi skill yang sudah dimiliki
- Deteksi skill yang masih kurang
- Rekomendasi teknologi/tool yang perlu dipelajari
- Prioritas belajar berdasarkan urgency

### 4. Learning Roadmap
- Roadmap 6 bulan yang terstruktur
- Per-bulan breakdown dari apa yang perlu dipelajari
- Resource recommendations
- Milestone tracking

### 5. CV Analysis
- Upload CV dalam format PDF
- Automatic parsing dan extraction
- Identifikasi strengths dan gaps dari CV
- Suggestions untuk improvement

### 6. Consultation History
- Menyimpan semua hasil konsultasi
- Dapat diakses kembali kapan saja
- Tracking progress over time

---

## Teknologi yang Digunakan

### Backend
| Teknologi | Versi | Fungsi |
|-----------|-------|--------|
| Python | 3.8+ | Programming language |
| FastAPI | 0.104.1 | Web framework |
| Uvicorn | 0.24.0 | ASGI server |
| LangChain | 0.1.9 | LLM orchestration |
| LangGraph | 0.0.20 | Workflow/Graph management |
| Groq API | - | LLM provider (llama-3.3-70b) |
| SQLite3 | - | Database |
| PyPDF2 | 3.0.1 | PDF processing |

### Frontend
| Teknologi | Fungsi |
|-----------|--------|
| HTML5 | Struktur |
| CSS3 | Styling |
| JavaScript (Vanilla) | Interactivity |
| Jinja2 | Template rendering |

---

## Instalasi dan Setup

### Prasyarat
- Python 3.8 atau lebih tinggi
- Pip (Python package manager)
- Groq API Key (gratis dari https://console.groq.com)
- Browser modern

### Langkah-Langkah Instalasi

**1. Install Dependencies**
```bash
pip install -r requirements.txt
```

**2. Setup Environment Variables**
Buat file `.env`:
```
GROQ_API_KEY=your_api_key_here
LANGCHAIN_TRACING_V2=false
LANGCHAIN_PROJECT=AI-Career-Advisor
```

**3. Test Setup**
```bash
python test_setup.py
```

**4. Run Server**
```bash
python web.py
```

**5. Akses Aplikasi**
Buka browser: `http://localhost:8000`

---

## Panduan Penggunaan

### Fitur Chat
1. Scroll ke bagian chat di atas
2. Ketik pertanyaan/pesan
3. Tekan Enter atau klik tombol send
4. Tunggu respons AI

**Contoh pertanyaan:**
- "Apa itu Data Science?"
- "Skill apa yang penting untuk menjadi AI Engineer?"

### Fitur Career Analysis
1. Scroll ke "Analisis Karier Mendalam"
2. Isi form:
   - Jurusan/Pendidikan
   - Target Karier
   - Skill yang Dimiliki
   - Minat dan Ketertarikan
3. (Opsional) Upload CV
4. Klik "Analisis Karier"
5. Tunggu hasil (5-10 detik)

### Melihat History
1. Klik "Riwayat Konsultasi"
2. Lihat semua hasil analisis sebelumnya

---

## Hasil dan Pengujian

### Hasil Pengujian

#### 1. Chat Functionality
| Aspek | Hasil | Status |
|-------|-------|--------|
| Message terkirim | ✅ Pesan muncul di chat | PASS |
| AI respond | ✅ AI memberikan respons | PASS |
| Response time | 3-5 detik | PASS |
| Format message | ✅ Terformat rapi | PASS |

#### 2. Career Analysis
| Aspek | Hasil | Status |
|-------|-------|--------|
| Form submission | ✅ Data terkirim | PASS |
| Database save | ✅ Data tersimpan | PASS |
| Career recommendation | ✅ 5+ karier | PASS |
| Skill gap analysis | ✅ Gap teridentifikasi | PASS |
| Learning roadmap | ✅ Roadmap 6 bulan | PASS |

#### 3. Performance
| Metrik | Target | Actual | Status |
|--------|--------|--------|--------|
| Chat response | <10s | 3-5s | ✅ |
| Analysis completion | <15s | 8-12s | ✅ |
| Page load | <3s | 1-2s | ✅ |

---

## Kesimpulan

### Pencapaian
1. ✅ Semua fitur utama berhasil diimplementasikan
2. ✅ AI integration dengan Groq API berjalan optimal
3. ✅ Chat interface user-friendly dan responsif
4. ✅ Career analysis memberikan hasil yang meaningful
5. ✅ Database berfungsi untuk menyimpan data

### Pembelajaran
- Integration dengan LLM API
- Graph-based workflow menggunakan LangGraph
- Web development dengan FastAPI
- Frontend-Backend communication dengan JSON
- PDF processing dan text extraction

### Saran Pengembangan
1. Mobile app development
2. Database upgrade (PostgreSQL)
3. User authentication system
4. Advanced analytics dashboard
5. Integration dengan job portal APIs
6. Multi-language support

---

**Status:** ✅ Production Ready  
**Versi:** 1.0.0  
**Tanggal:** Juni 2024
