import os
from openai import OpenAI
from dotenv import load_dotenv 

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY")
)

SYSTEM_PROMPT = open("system_prompt.txt", encoding="utf-8").read()
historico = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Agente iniciado. Digite 'sair' para encerrar.\n")

while True:
    # IMPORTANTE: Todas essas linhas abaixo precisam de 4 espaços (ou 1 Tab) no começo!
    entrada = input("Você: ").strip()
    
    if entrada.lower() == "sair":
        break
    
    historico.append({"role": "user", "content": entrada})
    
    resposta = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=historico
    )
    
    conteudo = response_text = resposta.choices[0].message.content
    historico.append({"role": "assistant", "content": conteudo})
    
    print(f"\nAgente: {conteudo}\n")