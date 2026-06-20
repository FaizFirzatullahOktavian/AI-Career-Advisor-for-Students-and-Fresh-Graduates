from app.chains import llm

from langchain_core.prompts import ChatPromptTemplate
def analyze_skill(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Analisis skill berikut:

        {skills}

        Berikan:
        - Kelebihan
        - Kekurangan
        - Bidang yang cocok
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "skills": state["skills"]
    })

    return {
        "skill_analysis": response.content
    }

def analyze_interest(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Analisis minat berikut:

        {interest}

        Berikan:
        - Bidang kerja yang cocok
        - Karakteristik pekerjaan
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "interest": state["interest"]
    })

    return {
        "interest_analysis": response.content
    }

def recommend_career(state):

    prompt = ChatPromptTemplate.from_template(
    """
    Riwayat Konsultasi Sebelumnya:

    {memory}

    Jurusan:
    {major}

    Analisis Skill:
    {skill_analysis}

    Analisis Minat:
    {interest_analysis}

    Target Karier:
    {goal}

    Berikan:

    1. 5 Karier terbaik
    2. Persentase kecocokan
    3. Penjelasan
    """
    )

    chain = prompt | llm

    response = chain.invoke({
        "memory": state["memory"],
        "major": state["major"],
        "skill_analysis": state["skill_analysis"],
        "interest_analysis": state["interest_analysis"],
        "goal": state["goal"]
    })

    return {
        "careers": response.content
    }

def analyze_skill_gap(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Berdasarkan data berikut:

        Target Karier:
        {goal}

        Skill Saat Ini:
        {skills}

        Rekomendasi Karier:
        {careers}

        Analisis:

        1. Skill yang sudah dimiliki
        2. Skill yang masih kurang
        3. Teknologi yang perlu dipelajari
        4. Prioritas belajar

        Buat dalam bentuk poin-poin yang rapi.
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "goal": state["goal"],
        "skills": state["skills"],
        "careers": state["careers"]
    })

    return {
        "skill_gap": response.content
    }

def generate_roadmap(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Berdasarkan karier berikut:

        {careers}

        Buat roadmap belajar selama 6 bulan.

        Format:
        Bulan 1
        Bulan 2
        Bulan 3
        ...
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "careers": state["careers"]
    })

    return {
        "roadmap": response.content
    }

def analyze_cv(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Analisis CV berikut:

        {cv_text}

        Identifikasi:

        1. Pendidikan
        2. Skill teknis
        3. Pengalaman
        4. Sertifikasi
        5. Ringkasan profil kandidat
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "cv_text": state["cv_text"]
    })

    return {
        "skill_analysis": response.content
    }

def calculate_match_score(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Berdasarkan:

        Target Karier:
        {goal}

        CV:
        {cv_text}

        Skill Gap:
        {skill_gap}

        Berikan:

        - Persentase kecocokan
        - Alasan skor
        - Hal yang perlu ditingkatkan

        Format:

        Match Score: XX%

        Penjelasan:
        ...
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "goal": state["goal"],
        "cv_text": state["cv_text"],
        "skill_gap": state["skill_gap"]
    })

    return {
        "match_score": response.content
    }