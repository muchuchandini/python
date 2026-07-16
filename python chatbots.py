# Simple Chatbot Project

print("ChatBot: Hello! I am your chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("ChatBot: Hi! How are you?")
    
    elif user == "how are you":
        print("ChatBot: I am fine. Thanks for asking!")
    
    elif user == "what is your name":
        print("ChatBot: My name is Python ChatBot.")
    
    elif user == "bye":
        print("ChatBot: Goodbye! Have a nice day.")
        break
    
    else:
        print("ChatBot: Sorry, I don't understand that.")