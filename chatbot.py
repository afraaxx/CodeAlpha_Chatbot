from datetime import datetime


def print_header():
    print("=" * 40)
    print("      🤖 BASIC PYTHON CHATBOT")
    print("=" * 40)


def get_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if user_input in ["hello", "hi", "hey"]:
        return "Hello! How can I assist you today?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    # India GK
    elif "capital of india" in user_input:
        return "The capital of India is New Delhi."

    elif "states" in user_input and "india" in user_input:
        return "India has 28 states and 8 union territories."

    elif "independence" in user_input:
        return "India got independence on 15th August 1947."

    elif "republic day" in user_input:
        return "Republic Day is celebrated on 26th January."

    elif "longest river" in user_input:
        return "The longest river in India is the Ganga."

    # Computer
    elif "father of the computer" in user_input:
        return "Charles Babbage is called the father of the computer."

    elif "what is python" in user_input:
        return (
            "Python is a high-level programming language known for its simplicity "
            "and wide range of applications."
        )

    # Science
    elif "sensory organs" in user_input:
        return (
            "Sensory organs help us sense our surroundings.\n"
            "They are: Eyes, Ears, Nose, Tongue, and Skin."
        )

    elif "photosynthesis" in user_input:
        return (
            "Photosynthesis is the process by which green plants make their own food "
            "using sunlight, carbon dioxide, and water."
        )

    elif "water formula" in user_input:
        return "The chemical formula of water is H₂O."

    # Maths (basic calculator)
    elif any(op in user_input for op in ["+", "-", "*", "/"]):
        try:
            result = eval(user_input)
            return f"The answer is {result}"
        except:
            return "Please enter a valid math expression (e.g., 8 + 4)."

    # About bot
    elif "your name" in user_input:
        return "I'm AlphaBot, a simple Python chatbot."

    elif "who created you" in user_input:
        return "I was created by Afraa Fakih as part of a Python internship project."

    elif "what can you do" in user_input:
        return (
            "I can help you with:\n"
            "- Indian general knowledge\n"
            "- Basic science questions\n"
            "- Simple math calculations\n"
            "- Time and date\n"
            "- General conversation\n"
            "- Type 'help' to see commands"
        )

    elif "time" in user_input:
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}"

    elif "date" in user_input:
        return f"Today's date is {datetime.now().strftime('%d-%m-%Y')}"

    elif user_input in ["thanks", "thank you"]:
        return "You're welcome! Happy to help 😊"

    elif user_input in ["bye", "exit"]:
        return "exit"

    elif user_input == "help":
        return (
            "You can ask me:\n"
            "- Capital of India\n"
            "- Independence day / Republic day\n"
            "- Father of the computer\n"
            "- Sensory organs\n"
            "- Photosynthesis\n"
            "- Math like 5 + 3 or 10 / 2\n"
            "- Time / Date\n"
            "- Type 'exit' to quit"
        )

    else:
        return "Sorry, I didn't understand that. Try typing 'help'."

def main():
    print_header()
    print("Hello! I'm AlphaBot.")
    print("Type 'help' to see what I can do.")
    print("Type 'exit' to end the chat.")
    print("-" * 40)

    while True:
        user_input = input("You: ")

        response = get_response(user_input)

        if response == "exit":
            print("Bot: Goodbye! Have a great day 👋")
            break

        print("Bot:", response)


if __name__ == "__main__":
    main()