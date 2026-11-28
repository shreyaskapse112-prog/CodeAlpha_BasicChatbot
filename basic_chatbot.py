
print("================================")
print("       CODEALPHA CHATBOT")
print("================================")

print("Hello! Welcome to my chatbot.")
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower().strip()

    if user == "hello" or user == "hi":
        print("Bot: Hi! How can I help you?")

    elif user == "how are you":
        print("Bot: I'm fine, thank you!")

    elif user == "what is your name":
        print("Bot: I am CodeAlpha Chatbot.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand.")
        