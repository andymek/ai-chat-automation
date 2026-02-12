def detect_language(message):
    if "Hola" in message:
        return "Spanish"
    elif "Ciao" in message:
        return "Italian"
    elif "Përshëndetje" in message:
        return "Albanian"
    else:
        return "English"


def get_reply(language):
    replies = {
        "English": "Thank you for your message. I will assist you shortly.",
        "Spanish": "Gracias por su mensaje. Le ayudaré en breve.",
        "Italian": "Grazie per il suo messaggio. La assisterò a breve.",
        "Albanian": "Faleminderit për mesazhin. Do t’ju ndihmoj së shpejti."
    }
    return replies.get(language, replies["English"])


def main():
    messages = [
        "Hello, I need help with my booking",
        "Hola, no puedo acceder a mi cuenta",
        "Ciao, vorrei cancellare la prenotazione",
        "Përshëndetje, kam një pyetje"
    ]

    for message in messages:
        language = detect_language(message)
        reply = get_reply(language)

        print("Message:", message)
        print("Detected language:", language)
        print("Suggested reply:", reply)
        print("-" * 40)


if __name__ == "__main__":
    main()
