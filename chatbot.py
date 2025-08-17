import random

responses = {
    "hi": ["Hello!", "Hi there!", "Hey!"],
    "how are you": ["I'm doing well, thank you!", "All good, how about you?", "I'm fine!"],
    "what is your name": ["I'm a chatbot!", "You can call me Chatbot.", "I don't have a real name, but I'm here to chat!"],
    "bye": ["Goodbye!", "See you later!", "Bye, take care!"]
}

def get_response(user_input):
    user_input = user_input.lower()
    if user_input in responses:
        return random.choice(responses[user_input])
    else:
        return "I'm not sure I understand. Can you rephrase?"

def chat():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot:", response)
        if user_input.lower() == "bye":
            break

chat()
