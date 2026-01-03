from textblob import TextBlob
import datetime

conversation_history = []
sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        sentiment = "positive"
    elif polarity < -0.1:
        sentiment = "negative"
    else:
        sentiment = "neutral"
    return sentiment, polarity

def print_summary():
    print("\n📝 Sentiment Analysis Summary Report:")
    print(f"Total messages: {len(conversation_history)}")
    print(f"Positive: {sentiment_counts['positive']}")
    print(f"Negative: {sentiment_counts['negative']}")
    print(f"Neutral : {sentiment_counts['neutral']}")
    print("\n📜 Conversation History:")
    for entry in conversation_history:
        print(f"[{entry['sentiment']}] {entry['message']} (polarity: {entry['polarity']:.2f})")

def reset_data():
    conversation_history.clear()
    for key in sentiment_counts:
        sentiment_counts[key] = 0
    print("✅ Data has been reset.")

def main():
    print("🤖 Sentiment Spy Chatbot Activated!")
    print("Type your messages below. Type 'exit' to quit, 'summary' for report, 'reset' to clear data, or 'history' to view all messages.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print_summary()
            print("👋 Exiting... Goodbye!")
            break
        elif user_input.lower() == "summary":
            print_summary()
        elif user_input.lower() == "reset":
            reset_data()
        elif user_input.lower() == "history":
            print("\n📜 Conversation History:")
            for entry in conversation_history:
                print(f"[{entry['sentiment']}] {entry['message']} (polarity: {entry['polarity']:.2f})")
        else:
            sentiment, polarity = analyze_sentiment(user_input)
            sentiment_counts[sentiment] += 1
            conversation_history.append({
                "message": user_input,
                "sentiment": sentiment,
                "polarity": polarity
            })
            print(f"🔍 Sentiment: {sentiment.capitalize()} (polarity: {polarity:.2f})")

if __name__ == "__main__":
    main()
