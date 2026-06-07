def chat():
    print("Hello! I am a Basic Chatbot")
    print("Type 'bye' to exit.\n")
    while True:
        user = input("You: ")
        if user =="Hello" or user == "Hii":
            print("Bot: Hello! How are you")
        elif user == "How are you?":
            print("Bot: I am fine. Thank You!.")
        elif user == "What is your name?":
            print("Bot: My name is ChatBot")
        elif user == "Who create you?":
            print("Bot: I was created by my developer, using Python language.")
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot: Sorry, I don't Understand that")

chat()
