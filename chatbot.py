"""CodeAlpha Python Internship - Task 4: Basic Rule-Based Chatbot"""


def get_response(user_input):
    """Return a reply based on simple rules."""
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi!"
    elif text == "how are you":
        return "I'm fine, thanks!"
    elif text in ("what is your name", "who are you"):
        return "I'm a simple chatbot built with Python."
    elif text in ("help", "what can you do"):
        return "Try saying: hello, how are you, what is your name, or bye."
    elif text in ("thanks", "thank you"):
        return "You're welcome!"
    elif text in ("bye", "goodbye", "exit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can do."


def main():
    print("Chatbot: Hello! Type 'bye' to end the chat.")

    while True:
        user_input = input("You: ")
        reply = get_response(user_input)
        print("Chatbot:", reply)

        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    main()
