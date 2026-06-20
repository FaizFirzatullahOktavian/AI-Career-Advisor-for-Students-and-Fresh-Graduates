# app/chatbot.py

from app.chains import llm
from app.chat_memory import get_history, add_message, clear_history


def chat_with_ai(user_message: str) -> str:
    """
    Fungsi utama untuk chat dengan AI menggunakan LangChain

    Args:
        user_message: Pesan dari pengguna

    Returns:
        Respons dari AI
    """
    try:
        # Validasi input
        if not user_message or not user_message.strip():
            return "Silakan masukkan pesan terlebih dahulu."

        # Ambil riwayat chat
        history = get_history()

        # Bangun messages untuk LLM
        messages = []

        # Tambahkan system prompt
        messages.append(
            (
                "system",
                """Anda adalah CareerAI Assistant, seorang ahli konsultasi karier yang profesional dan ramah.
Anda memiliki pengetahuan mendalam tentang:
- Perencanaan karier dan pengembangan profesional
- Analisis skill gap dan rekomendasi pelatihan
- Tren industri dan prospek pekerjaan
- Persiapan wawancara dan CV
- Pengembangan soft skill dan hard skill

Panduan respons:
1. Berikan jawaban yang informatif, akurat, dan praktis
2. Gunakan bahasa Indonesia yang sopan dan mudah dipahami
3. Berikan contoh konkret jika memungkinkan
4. Tawarkan saran yang actionable
5. Jika tidak tahu jawabannya, akui dengan jujur dan tawarkan bantuan lain
6. Tetap profesional namun ramah dan supportive

Ingat: Anda adalah asisten AI yang membantu orang merencanakan karier mereka."""
            )
        )

        # Tambahkan riwayat percakapan
        for msg in history:
            if msg["role"] == "human":
                messages.append(("human", msg["content"]))
            elif msg["role"] == "assistant":
                messages.append(("assistant", msg["content"]))

        # Tambahkan pesan user terbaru
        messages.append(("human", user_message))

        # Batasi jumlah pesan untuk menghindari token berlebihan (max 20 pesan terakhir)
        if len(messages) > 21:  # 1 system + 20 pesan
            messages = [messages[0]] + messages[-20:]

        # Panggil LLM
        print(f"[DEBUG] Sending {len(messages)} messages to LLM...")
        response = llm.invoke(messages)

        # Validasi response
        if not hasattr(response, 'content'):
            print(f"[ERROR] Response object tidak memiliki attribute 'content': {type(response)}")
            return "Maaf, terjadi kesalahan dalam memproses respons dari AI."

        ai_response = response.content.strip()

        if not ai_response:
            return "Maaf, AI tidak dapat menghasilkan respons. Silakan coba lagi."

        # Simpan ke riwayat
        add_message("human", user_message)
        add_message("assistant", ai_response)

        print(f"[DEBUG] Response generated successfully: {len(ai_response)} characters")
        return ai_response

    except Exception as e:
        error_msg = str(e)
        print(f"[ERROR] Error in chat_with_ai: {error_msg}")
        print(f"[ERROR] Full exception: {type(e).__name__}")

        # Return error message
        if "api_key" in error_msg.lower() or "authentication" in error_msg.lower():
            return "Maaf, ada masalah dengan konfigurasi API. Silakan hubungi administrator."
        elif "connection" in error_msg.lower() or "timeout" in error_msg.lower():
            return "Maaf, tidak dapat terhubung ke server AI. Silakan coba lagi nanti."
        else:
            return f"Maaf, terjadi kesalahan: {error_msg}"


def clear_chat_history() -> None:
    """Menghapus semua riwayat chat"""
    clear_history()


def get_chat_history() -> list:
    """Mendapatkan riwayat chat"""
    return get_history()


def chat_with_ai_simple(message: str) -> str:
    """
    Fungsi sederhana untuk chat tanpa riwayat (untuk testing)
    """
    try:
        messages = [
            (
                "system",
                "Anda adalah CareerAI Assistant yang membantu konsultasi karier."
            ),
            ("human", message)
        ]
        
        response = llm.invoke(messages)
        return response.content
        
    except Exception as e:
        return f"Error: {str(e)}"