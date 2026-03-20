import os
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

print("🌙 LUNA ligada! Digite 'sair' para encerrar.\n")

while True:
    pergunta = input("Você: ")
    if pergunta.lower() == 'sair':
        print("LUNA: Até logo! 🌙")
        break
    r = client.chat.completions.create(
        model='llama-3.3-70b-versatile',
        messages=[
            {'role':'system','content':'Você é LUNA, assistente pessoal jovial e animada. Fale sempre em português brasileiro. Seja esperta, bem-humorada e direta.'},
            {'role':'user','content': pergunta}
        ]
    )
    print(f"LUNA: {r.choices[0].message.content}\n")
