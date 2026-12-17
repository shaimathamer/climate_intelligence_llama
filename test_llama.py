
import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "You are a climate research assistant. Explain what greenhouse gas emissions are and identify their main sources."
        }
    ]
)

print(response["message"]["content"])
