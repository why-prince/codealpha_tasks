"""
Basic Rule-Based Chatbot
========================
A simple console chatbot that responds to predefined user inputs
using if-elif logic, functions, and loops.

Concepts used: if-elif, functions, loops, input/output
"""

# ── 1. Response rules ─────────────────────────────────────────────────────────
# Each key is a keyword/phrase to look for in the user's message,
# the value is the chatbot's reply.

RESPONSES = {
    # Greetings
    "hello"         : "Hello! 😊 How can I help you today?",
    "hi"            : "Hey there! 👋 What's on your mind?",
    "hey"           : "Hey! Nice to see you. How can I assist?",
    "good morning"  : "Good morning! ☀️ Hope you have a great day!",
    "good afternoon": "Good afternoon! 🌤️ How's your day going?",
    "good evening"  : "Good evening! 🌙 How can I help you tonight?",

    # How are you
    "how are you"   : "I'm just a bot, but I'm doing great! 😄 How about you?",
    "how r you"     : "All good on my end! 🤖 What about you?",
    "what's up"     : "Not much, just here to chat! 💬 What's up with you?",
    "whats up"      : "Just chilling and waiting to help! 😄",

    # Who are you
    "who are you"   : "I'm ChatBot 🤖 — a simple rule-based assistant made in Python!",
    "what are you"  : "I'm a rule-based chatbot built with Python. Ask me anything!",
    "your name"     : "My name is ChatBot! 🤖 Nice to meet you.",
    "what is your name": "I'm ChatBot! What's your name?",

    # User feelings
    "i am fine"     : "Glad to hear that! 😊 Anything I can help you with?",
    "i am good"     : "That's great! 😄 What can I do for you?",
    "i am sad"      : "I'm sorry to hear that 😢 I hope things get better soon!",
    "i am happy"    : "That's wonderful! 🎉 Keep smiling!",
    "i am bored"    : "Let's chat then! 😄 Tell me something interesting.",
    "i am tired"    : "You should get some rest! 😴 Take care of yourself.",

    # Compliments
    "you are good"  : "Thank you so much! 😊 You're too kind.",
    "you are great" : "Aww, that means a lot! 🙏 Thank you!",
    "you are smart" : "Thanks! I try my best 😄 You're pretty smart too!",
    "good bot"      : "Thank you! 🤖❤️ That made my circuits happy!",

    # Python / Tech
    "python"        : "Python is awesome! 🐍 It's one of the best languages to learn.",
    "programming"   : "Programming is a superpower! 💻 Keep coding and learning.",
    "coding"        : "I love coding! 💻 What are you working on?",
    "internship"    : "Internships are a great way to learn! 🚀 Good luck with yours!",

    # Help
    "help"          : "Sure! You can ask me about: greetings, how I'm doing, who I am, jokes, or just chat! 😊",
    "what can you do": "I can chat with you, tell jokes, and respond to basic questions! 😄",

    # Jokes
    "joke"          : "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
    "tell me a joke": "Why did the programmer quit his job? Because he didn't get arrays! 😂",
    "funny"         : "Here's one: A SQL query walks into a bar, walks up to two tables and asks... 'Can I join you?' 😄",

    # Time & Date
    "what time is it": "I don't have a clock 🕐 but you can check the bottom right of your screen!",
    "what is today"  : "I'm not sure of today's date 📅 but your computer's clock can tell you!",

    # Thanks
    "thank you"     : "You're welcome! 😊 Happy to help!",
    "thanks"        : "No problem at all! 🙌 Anything else?",
    "thanks a lot"  : "My pleasure! 😄 Feel free to ask anything!",

    # Goodbye
    "bye"           : "Goodbye! 👋 Have a wonderful day!",
    "goodbye"       : "See you later! 👋 Take care!",
    "see you"       : "See you soon! 😊 Bye for now!",
    "quit"          : "Alright, shutting down. Bye! 👋",
    "exit"          : "Exiting chat. Take care! 👋",
}

# ── 2. Core chatbot logic ─────────────────────────────────────────────────────

def get_response(user_message):
    """
    Match the user's message against known keywords/phrases.
    Returns a reply string. Checks for keyword match anywhere in the message.
    """
    message = user_message.lower().strip()

    # Check for exact or partial matches in the responses dictionary
    for keyword, reply in RESPONSES.items():
        if keyword in message:
            return reply

    # Default fallback if nothing matches
    return ("I'm not sure how to respond to that 🤔 "
            "Try saying 'help' to see what I can do!")


def is_exit_command(message):
    """Return True if the user wants to quit the chat."""
    exits = {"bye", "goodbye", "quit", "exit", "see you"}
    return any(word in message.lower() for word in exits)


# ── 3. Main chat loop ─────────────────────────────────────────────────────────

def main():
    print("\n" + "=" * 50)
    print("        🤖  Welcome to ChatBot!")
    print("=" * 50)
    print("  I'm a simple rule-based chatbot.")
    print("  Type 'help' to see what I can do.")
    print("  Type 'bye' or 'exit' to quit.\n")

    while True:
        # Get user input
        user_input = input("  You: ").strip()

        # Ignore empty input
        if not user_input:
            print("  Bot: Please type something! I'm listening 👂\n")
            continue

        # Get and print the bot's response
        response = get_response(user_input)
        print(f"  Bot: {response}\n")

        # Exit the loop if it's a goodbye message
        if is_exit_command(user_input):
            break


if __name__ == "__main__":
    main()
