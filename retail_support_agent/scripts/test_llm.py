from app.llm.llm import llm

response = llm.invoke("Explain what a retail support agent does in 2 sentences.")

print(response.content)