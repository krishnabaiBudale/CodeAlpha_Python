# We use a function to wrap our chatbot logic
def start_chatbot():
    print("Chatbot: Hello! I am a simple bot. Type 'bye' to exit.")
    
    # We use a 'while True' loop so the chat keeps going until we stop it
    while True:
        # Get input from user and convert to lowercase (so 'Hello' and 'hello' work)
        user_input = input("You: ").lower()
        
        # Rule 1: If the user says hello
        if user_input == "hello":
            print("Chatbot: Hi!")
            
        # Rule 2: If the user asks how you are
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
            
        # Rule 3: If the user says bye, we end the chat
        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break  # This breaks the loop and stops the chatbot
            
        # Rule 4: If the user types something we don't understand
        else:
            print("Chatbot: Sorry, I don't understand that. Please try 'hello', 'how are you', or 'bye'.")

# Call the function to actually start the program
start_chatbot()