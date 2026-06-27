from utils.llm import load_llm

llm = load_llm()

response = llm.invoke("Hello! Introduce yourself in one sentence.")

print(response.content)