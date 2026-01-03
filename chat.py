import random
from datetime import datetime
from colorama import init, Fore

init(autoreset=True)

weather_data = {
    "new york": "Sunny, 25°C",
    "london": "Cloudy, 15°C",
    "tokyo": "Rainy, 22°C"
}

news_headlines = [
    "AI beats humans at chess again!",
    "Python becomes the most loved language.",
    "Global markets show signs of recovery."
]

conversation_history = []

def get_weather(city):
    city = city.lower()
    return weather_data.get(city, f"Sorry, I don't have weather info for {city.title()}.")

def get_news():
    return random.choice(news_headlines)

def get_local_time(city):
    now = datetime.now()
    return f"The current system time is {now.strftime('%Y-%m-%d %H:%M:%S')}."

def save_conversation():
    with open("chat_history.txt", "w") as file:
        for line in conversation_history:
            file.write(line + "\n")

def process_input(user_input):
    lower_input = user_input.lower()
    conversation_history.append("You: " + user_input)

    if "weather" in lower_input:
        city = extract_city(lower_input)
        response = get_weather(city)
    elif "news" in lower_input:
        response = get_news()
    elif "time" in lower_input:
        city = extract_city(lower_input)
        response = get_local_time(city)
    elif "hello" in lower_input or "hi" in lower_input:
        response = "Hello! How can I assist you today?"
    elif "bye" in lower_input or "exit" in lower_input:
        response = "Goodbye! Have a great day!"
        conversation_history.append("Bot: " + response)
        print(Fore.CYAN + "Bot: " + response)
        save_conversation()
        exit()
    else:
        response = "I'm not sure how to respond to that."

    conversation_history.append("Bot: " + response)
    print(Fore.CYAN + "Bot: " + response)

def extract_city(text):
    cities = ["new york", "london", "tokyo"]
    for city in cities:
        if city in text:
            return city
    return "unknown"

def main():
    print(Fore.GREEN + "🤖 Welcome to the Enhanced Rule-Based Chatbot!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input(Fore.YELLOW + "You: ")
        process_input(user_input)

if __name__ == "__main__":
    main()
