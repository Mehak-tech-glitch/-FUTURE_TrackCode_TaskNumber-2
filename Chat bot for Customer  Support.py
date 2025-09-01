def chatbot_response(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "price" in user_input:
        return "Our pricing starts at $49/month. Do you want details?"
    elif "support" in user_input:
        return "You can reach support at support@example.com"
    elif "bye" in user_input:
        return "Goodbye! Have a great day 😊"
    else:
        return "Sorry, I didn’t understand. Could you rephrase?"

# Chat simulation
print("🤖 Chatbot is ready! Type 'exit' to quit.\n")
while True:
    query = input("You: ")
    if query.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye 👋")
        break
    print("Chatbot:", chatbot_response(query))
