from app.graph import graph
from app.cv_parser import extract_text_from_pdf

from app.database import (
    init_db,
    save_consultation,
    get_history
)

from app.memory import (
    add_message,
    get_history as get_memory_history
)

# ==================================
# Inisialisasi Database
# ==================================

init_db()

# ==================================
# Membaca CV PDF
# ==================================

cv_text = extract_text_from_pdf(
    "data/cv.pdf"
)

# ==================================
# Simulasi Percakapan User
# ==================================

add_message(
    "user",
    "Saya mahasiswa Teknik Informatika dan ingin menjadi AI Engineer"
)

# ==================================
# Mengubah Memory Menjadi Teks
# ==================================

memory_text = "\n".join(
    [
        f"{msg['role']}: {msg['content']}"
        for msg in get_memory_history()
    ]
)

# ==================================
# Menjalankan LangGraph
# ==================================

result = graph.invoke({

    "major": "Teknik Informatika",

    "skills": """
    Python
    SQL
    Git
    HTML
    CSS
    JavaScript
    """,

    "interest": "Artificial Intelligence dan Data Science",

    "goal": "AI Engineer",

    "cv_text": cv_text,

    "memory": memory_text

})

# ==================================
# Simpan Hasil ke Database
# ==================================

save_consultation(
    major="Teknik Informatika",

    skills="""
    Python
    SQL
    Git
    HTML
    CSS
    JavaScript
    """,

    interest="Artificial Intelligence dan Data Science",

    goal="AI Engineer",

    careers=result["careers"],

    skill_gap=result["skill_gap"],

    roadmap=result["roadmap"]
)

# ==================================
# Simpan Jawaban AI ke Memory
# ==================================

add_message(
    "assistant",
    result["careers"]
)

# ==================================
# Tampilkan Hasil
# ==================================

print("\n" + "=" * 60)
print("CAREER RECOMMENDATION")
print("=" * 60)
print(result["careers"])

print("\n" + "=" * 60)
print("SKILL GAP ANALYSIS")
print("=" * 60)
print(result["skill_gap"])

print("\n" + "=" * 60)
print("MATCH SCORE")
print("=" * 60)
print(result["match_score"])

print("\n" + "=" * 60)
print("ROADMAP")
print("=" * 60)
print(result["roadmap"])

# ==================================
# MEMORY
# ==================================

print("\n" + "=" * 60)
print("MEMORY")
print("=" * 60)

for msg in get_memory_history():

    print(
        f"\n[{msg['role'].upper()}]"
    )

    print(
        msg["content"][:300]
    )

# ==================================
# HISTORY DATABASE
# ==================================

print("\n" + "=" * 60)
print("DATABASE HISTORY")
print("=" * 60)

history = get_history()

for row in history:

    print(
        f"\nID: {row[0]}"
    )

    print(
        f"Goal: {row[4]}"
    )

    print(
        f"Tanggal: {row[8]}"
    )