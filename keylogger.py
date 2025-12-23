print("Ethical Keylogger (Educational Purpose Only)")
print("Type something. Type 'exit' to stop.\n")

while True:
    user_input = input("Enter text: ")

    if user_input.lower() == "exit":
        print("Program stopped.")
        break

    with open("key_log.txt", "a") as file:
        file.write("User typed: " + user_input + "\n")
