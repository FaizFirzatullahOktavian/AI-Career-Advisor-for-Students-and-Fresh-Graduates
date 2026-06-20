from langchain_core.prompts import ChatPromptTemplate
from app.chains import llm
def generate_roadmap(state):

    prompt = ChatPromptTemplate.from_template(
        """
        Berdasarkan:

        Karier:
        {careers}

        Skill Gap:
        {skill_gap}

        Buat roadmap belajar selama 6 bulan.

        Format:

        Bulan 1
        Target:
        Materi:

        Bulan 2
        Target:
        Materi:

        dan seterusnya sampai Bulan 6.
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "careers": state["careers"],
        "skill_gap": state["skill_gap"]
    })

    return {
        "roadmap": response.content
    }