import ollama

client = ollama.Client()

model = "llama3.2"
prompt = "tell me a joke"

response = client.generate(model=model, prompt=prompt)

print("Response from Ollama: ")
print(response.response)