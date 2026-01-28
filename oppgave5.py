def check_message(message):
    forbidden_words = ["forbudt1", "forbudt2", "forbudt3"]  # Add your forbidden words here
    message_lower = message.lower()  # Check without case sensitivity

    for word in forbidden_words:
        if word in message_lower:
            print("Melding stoppet")
            return

    print("Melding sendt")

# Example usage
if __name__ == "__main__":
    user_input = input("Skriv inn en setning: ")
    check_message(user_input)