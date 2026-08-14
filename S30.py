import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI

load_dotenv(override = True)

groq_key = os.getenv("Groq_Api_Key")
mistral_key = os.getenv("Mistral_Api_Key")

if not groq_key:
    print("Error: Groq_Api_Key is missing.")
if not mistral_key:
    print("Error: Mistral_Api_Key is missing.")

groq_model = None
mistral_model = None

if groq_key:
    groq_model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0, api_key = groq_key)
if mistral_key:
    mistral_model = ChatMistralAI(model = "mistral-small-latest", temperature = 0, api_key = mistral_key)

print("==== Multi-model Assistant ====")
print("Type 'quit' to exit.")

while True:
    choice = input("\nchoose model (groq/mistral): ").lower()

    if choice == "quit":
        print("Assistant stoped.")
        break
    if choice not in ["groq", "mistral"]:
        print("Please choose 'groq' or 'mistral'.")
        continue

    question = input("Enter your question: ")

    if question.lower() == "quit":
        print("Assistant stopped.")
        break

    try:
        if choice == "groq":
            if groq_model is None:
                print("Groq Api Key is missing.")
                continue

            response = groq_model.invoke(question)
        else:
            if mistral_model is None:
                print("Mistal Api Key is missing.")
                continue

            response = mistral_model.invoke(question)

        print("\n==== Response ====")
        print(response.content)

    except Exception as e:
        print("\nModel Error:", e)