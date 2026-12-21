
def classify_message(message):

    message = message.lower()

    if any(word in message for word in ["exam", "marks", "results"]):
        return "academic"

    elif any(word in message for word in ["certificate", "fees", "admission"]):
        return "administrative"

    elif any(word in message for word in ["password", "login", "wifi"]):
        return "technical"

    elif any(word in message for word in ["laboratory", "lab", "experiment"]):
        return "laboratory"

    else:
        return None


def generate_response(message):

    category = classify_message(message)

    if category == "academic":
        response = "Please contact the examination department."

    elif category == "administrative":
        response = "Please contact the college administrative office."

    elif category == "technical":
        response = "Please contact the technical support team."

    elif category == "laboratory":
        response = "Please contact the laboratory in-charge."

    else:
        return {
            "category": "academic",
            "intent": "unknown",
            "response": "Sorry, I cannot identify your problem.",
            "status": "invalid"
        }

    return {
        "category": category,
        "intent": "student_service_request",
        "response": response,
        "status": "success"
    }


if __name__ == "__main__":

    print("WELCOME TO STUDENT SERVICE DESK")

    name = input("Enter your name: ")

    message = input("Enter your message: ")

    result = generate_response(message)

    print("\nHello", name)
    print("\nCategory:", result["category"])
    print("Response:", result["response"])
    print("Status:", result["status"])
