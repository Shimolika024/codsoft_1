import re
from datetime import datetime
import random

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # Greeting patterns
    if re.search(r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b", user_input):
        greetings = [
            "Hello! How can I help you today?",
            "Hi there! What's on your mind?",
            "Hey! How are you doing today?"
        ]
        return random.choice(greetings)

    # Asking how chatbot is doing
    elif re.search(r"\b(how are you|how's it going)\b", user_input):
        return "I'm just a bunch of code, but I'm doing great! How about you?"

    # Asking for chatbot's name
    elif re.search(r"\b(your name|who are you)\b", user_input):
        return "I'm ChatBot, your friendly virtual assistant."

    # Time and date
    elif re.search(r"\btime\b", user_input):
        return "The current time is " + datetime.now().strftime("%H:%M:%S")

    elif re.search(r"\b(date|today)\b", user_input):
        return "Today's date is " + datetime.now().strftime("%Y-%m-%d")

    # Weather
    elif re.search(r"\b(weather|temperature)\b", user_input):
        return "I can't check live weather yet, but I hope it's sunny where you are!"

    # Hobbies
    elif re.search(r"\b(hobby|hobbies|what do you like)\b", user_input):
        return "I enjoy chatting with humans and helping them out — it’s my digital hobby!"

    # Jokes
    elif re.search(r"\b(joke|make me laugh|funny)\b", user_input):
        jokes = [
            "Why don’t skeletons fight each other? They don’t have the guts!",
            "I told my computer I needed a break… it froze.",
            "Why did the developer go broke? Because they used up all their cache!"
        ]
        return random.choice(jokes)

    # Favorite color
    elif re.search(r"\b(favorite color|colour)\b", user_input):
        return "I like blue — it reminds me of the screen I live on."

    # Goodbye
    elif re.search(r"\b(bye|exit|goodbye|see you)\b", user_input):
        farewells = [
            "Goodbye! Have a wonderful day!",
            "See you later!",
            "Bye! It was nice chatting with you."
        ]
        return random.choice(farewells)

    # Default fallback
    else:
        fallbacks = [
            "I'm not sure I understand. Could you rephrase that?",
            "Interesting… tell me more.",
            "Hmm, I don’t have an answer for that yet."
        ]
        return random.choice(fallbacks)

# Main loop
print("ChatBot: Hello! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("ChatBot:", response)
    if re.search(r"\b(bye|exit|goodbye)\b", user_input.lower()):
        break
