# Simple Rule-Based Chatbot

# Key concepts: if-elif, functions, loops, input/output

def get_response(user_input):
    user_input = user_input.lower()
    if user_input == "hello":
        return "Hi there!"
    elif user_input == "how are you":
        return "I'm fine, thanks for asking!"
    elif user_input == "bye":
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that."
def chatbot():
    print("Welcome to Chatbot! (type 'bye' to exit)")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)
        
        if user_input.lower() == "bye":
            break
# Run chatbot

if __name__ == "__main__":
    chatbot()
