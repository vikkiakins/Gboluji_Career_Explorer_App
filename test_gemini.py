import google.generativeai as genai

genai.configure(api_key="AIzaSyAhUFgYymg-6B6b__96uFev7JGPaz9XOkU")

print("Available models:")
for m in genai.list_models():
    print(m.name)

# Pick one model from the list that supports generateContent
model = genai.GenerativeModel("gemini-1.5-flash")
response = model.generate_content("Say hello to a secondary school student!")
print(response.text)
