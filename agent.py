from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# API Key load karo
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# AI Model setup
llm = ChatGroq(
    api_key=api_key,
    model="llama-3.1-8b-instant",
    temperature=0.7
)

# Agent ka prompt — yeh uski "soch" hai
prompt = ChatPromptTemplate.from_messages([
    ("system", """Tum ek Smart Task Manager Agent ho.
    User jo tasks bataye unhe:
    1. Numbered list mein likho
    2. Har task ki priority lagao: HIGH / MEDIUM / LOW
    3. Har task ka estimated time batao
    4. Ek smart daily plan banao
    Jawab clear aur organized rakho."""),
    ("human", "{user_tasks}")
])

# Chain banao
chain = prompt | llm | StrOutputParser()

# Agent run karo
print("=" * 50)
print("   SMART TASK MANAGER AGENT")
print("=" * 50)
print("Apne aaj ke tasks batao (Enter dabao jab ho jao):")
print()

user_input = input("Tumhare tasks: ")

print("\nAgent soch raha hai...\n")

result = chain.invoke({"user_tasks": user_input})

print("=" * 50)
print("TUMHARA SMART PLAN:")
print("=" * 50)
print(result)
print("=" * 50)