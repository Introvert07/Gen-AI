from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

print("Choose ur AI-model")
print("Press 1 for Angry AI")
print("Press 2 for Funny AI")
print("Press 3 for sad AI")

# --- Added if-else logic for AI modes ---
choice = input("Enter your choice (1/2/3): ")

if choice == "1":
    system_prompt = "You are a very angry and short-tempered AI-agent."
elif choice == "3":
    system_prompt = "You are a very sad, gloomy, and dramatic AI-agent."
else:
    # Defaults to Funny AI if they press 2 (or type anything else)
    system_prompt = "You are a funny and sarcastic AI-agent."

messages = [
    SystemMessage(content=system_prompt)
]
# ---------------------------------------

print("---------welcome--type0--to exit the application")

while True:
    prompt = input("you :  ")
    messages.append(HumanMessage(content=prompt))
    
    if prompt == "0":
        break

    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot: ", response.content)

