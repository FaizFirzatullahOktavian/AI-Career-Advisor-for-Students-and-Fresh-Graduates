# app/chains.py

import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Inisialisasi LLM
llm = ChatGroq(
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

# Optional: Buat chain sederhana jika diperlukan
# from langchain.chains import ConversationChain
# from langchain.memory import ConversationBufferMemory
# 
# memory = ConversationBufferMemory()
# conversation = ConversationChain(
#     llm=llm,
#     memory=memory
# )