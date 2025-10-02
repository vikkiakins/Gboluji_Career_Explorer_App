import google.generativeai as genai
import os

# Replace with your key
genai.configure(api_key="AIzaSyAhUFgYymg-6B6b__96uFev7JGPaz9XOkU")

# Use the latest models
model = genai.GenerativeModel("gemini-1.5-flash")

prompt = "Give 2 career tips for a 14-year-old student who likes debating."

response = model.generate_content(prompt)

print(response.text)
