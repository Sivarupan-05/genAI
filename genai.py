from google import genai
client = genai.Client(api_key = "YOUR_API_KEY")
def study(user_prompt):
  response = client.models.generate_content(
      model = "gemini-2.5-flash",
      contents = user_prompt
  )
  return response

output = study("What is Generative AI")
print(output.text)