import ollama

resposta = ollama.generate(model="llama3.2:3b", prompt="Explique recursão em uma frase.")
print(resposta["response"])