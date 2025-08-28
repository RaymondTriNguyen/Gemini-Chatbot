import google.generativeai as genai
import os
# AIzaSyCDROiXDfnMuV5OS0ZjFa1aYr11Fb3Je0I
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")
def chat_gemini(prompt):
    response = model.generate_content(prompt)
    return response.text
if __name__ == "__main__":
    print(chat_gemini("Hello, how are you?"))
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        try:
            response=chat_gemini(user_input)
            print("Gemini: ", response)
        except Exception as e:
            print("Error: ", e)
