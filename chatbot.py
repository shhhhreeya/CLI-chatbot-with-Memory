# chatbot.py
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat():
    history = []  # This list IS the memory
    print("Chatbot ready. Type 'bye' to exit, 'clear' to reset memory.\n")

    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == "quit":
            break
        if user_input.lower() == "clear":
            history = []
            print("Memory cleared.\n")
            continue
        if not user_input:
            continue

        # Add user message to history
        history.append({"role": "user", "content": user_input})

        # Send full history every time — this is how memory works
        response = client.chat.completions.create(
            model="gpt-5.4-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."}
            ] + history
        )

        reply = response.choices[0].message.content
        
        # Add assistant reply to history too
        history.append({"role": "assistant", "content": reply})
        
        print(f"\nBot: {reply}\n")

if __name__ == "__main__":
    chat()