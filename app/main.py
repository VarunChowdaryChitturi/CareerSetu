from conversation.conversation_manager import ConversationManager

def run():
    manager = ConversationManager()
    print("CareerSetu — type 'exit' to quit")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        reply = manager.handle_message(user_input)
        print(f"Bot: {reply}")

if __name__ == "__main__":
    run()
    
#Takes what you type to the conv manager and gets a reply ,no logic here