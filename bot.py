print("Bot: Hello i am a simple chatbot. type 'quit' to exit.")

while True:
    user_input = input("You: ").lower()
    if "quit" in user_input or "exit" in user_input:
        print("Bot: GoodBye!")
        break
    elif "Hello" in user_input or "hi" in user_input or "hey" in user_input:
        print("Bot: Hello there! how can i help you today?")


    elif "how are you" in user_input:
        print("Bot: i'm just code, but i'm running perfectly!")


    elif "weather" in user_input:
        print("Bot: i dont know the weather, i am simple!")


    elif "help" in user_input:
        print("Bot: you can ask me about my name, how i am, or just say hello.")


    else: 
        print("Bot: i dont understand that. try saying 'hello' or  'help'")