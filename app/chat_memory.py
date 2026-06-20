# app/chat_memory.py

from typing import List, Dict
import json
import os

# File untuk menyimpan riwayat chat
CHAT_HISTORY_FILE = "chat_history.json"
MAX_HISTORY = 50  # Maksimal pesan yang disimpan


def load_history() -> List[Dict[str, str]]:
    """Memuat riwayat chat dari file"""
    if os.path.exists(CHAT_HISTORY_FILE):
        try:
            with open(CHAT_HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []


def save_history(history: List[Dict[str, str]]) -> None:
    """Menyimpan riwayat chat ke file"""
    with open(CHAT_HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def get_history() -> List[Dict[str, str]]:
    """Mendapatkan riwayat chat"""
    return load_history()


def add_message(role: str, content: str) -> None:
    """
    Menambahkan pesan ke riwayat
    
    Args:
        role: 'human' atau 'assistant'
        content: Isi pesan
    """
    history = load_history()
    
    # Tambahkan pesan baru
    history.append({
        "role": role,
        "content": content
    })
    
    # Batasi jumlah pesan
    if len(history) > MAX_HISTORY:
        history = history[-MAX_HISTORY:]
    
    save_history(history)


def clear_history() -> None:
    """Menghapus semua riwayat chat"""
    if os.path.exists(CHAT_HISTORY_FILE):
        os.remove(CHAT_HISTORY_FILE)


def get_last_n_messages(n: int = 10) -> List[Dict[str, str]]:
    """Mendapatkan N pesan terakhir"""
    history = load_history()
    return history[-n:] if history else []