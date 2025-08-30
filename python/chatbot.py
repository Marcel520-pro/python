import re
import random
from datetime import datetime

chat_history = []

def clean_chat_history():
    """Clears the chat history."""
    chat_history.clear()
    return "Chat history has been cleaned."

def greet(name=None):
    hour = datetime.now().hour
    if hour < 12:
        time_greeting = "Good morning"
    elif hour < 18:
        time_greeting = "Good afternoon"
    else:
        time_greeting = "Good evening"
    if name:
        return f"{time_greeting}, {name}! I'm ChatBot. How can I assist you today?"
    return f"{time_greeting}! I'm ChatBot. How can I assist you today?"

def get_random_joke():
    jokes = [
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why don't scientists trust atoms? Because they make up everything!",
        "What do you call fake spaghetti? An impasta!",
        "Why did the math book look so sad? Because it had too many problems!",
        "What do you call a bear with no teeth? A gummy bear!",
        "Why did the computer go to the doctor? Because it had a virus!",
        "Why did the chicken join a band? Because it had the drumsticks!",
        "Why can't you trust stairs? They're always up to something!",
        "Why did the bicycle fall over? Because it was two-tired!",
        "Why did the golfer bring two pairs of pants? In case he got a hole in one!"
    ]
    return random.choice(jokes)

def perform_math(user_input):
    numbers = re.findall(r'\d+(?:\.\d+)?', user_input)
    if "sqrt" in user_input or "square root" in user_input:
        if len(numbers) < 1:
            return "Please provide a number for the square root operation."
        num = float(numbers[0])
        if num < 0:
            return "Cannot take square root of a negative number."
        return f"The square root of {num} is {num ** 0.5:.2f}."
    if len(numbers) < 2:
        return "Please provide two numbers for the operation."
    num1, num2 = map(float, numbers[:2])
    if "add" in user_input or "+" in user_input:
        return f"The result is {num1 + num2}."
    elif "subtract" in user_input or "-" in user_input:
        return f"The result is {num1 - num2}."
    elif "multiply" in user_input or "*" in user_input:
        return f"The result is {num1 * num2}."
    elif "divide" in user_input or "/" in user_input:
        if num2 == 0:
            return "Cannot divide by zero."
        return f"The result is {num1 / num2:.2f}."
    elif "power" in user_input or "^" in user_input:
        return f"The result is {num1 ** num2}."
    elif "mod" in user_input or "%" in user_input:
        if num2 == 0:
            return "Cannot perform modulus by zero."
        return f"The result is {num1 % num2}."
    else:
        return "I can perform addition, subtraction, multiplication, division, power, modulus, and square root operations."

def get_weather_info(user_input=None):
    city = None
    if user_input:
        match = re.search(r'in ([a-zA-Z ]+)', user_input)
        if match:
            city = match.group(1).strip()
    weather_options = [
        "It's sunny with a high of 25°C.",
        "Cloudy skies today with a chance of rain.",
        "Clear night with a cool breeze.",
        "Light snow expected.",
        "Hot and humid today."
    ]
    weather = random.choice(weather_options)
    if city:
        return f"Weather in {city}: {weather}"
    return f"{weather}"

def get_response(user_input):
    user_input_lower = user_input.lower()
    if any(word in user_input_lower for word in ["hello", "hi", "hey"]):
        return greet()
    elif "how are you" in user_input_lower:
        return "I'm functioning perfectly! Thanks for asking. How about you?"
    elif "time" in user_input_lower:
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}"
    elif "date" in user_input_lower:
        return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}"
    elif "joke" in user_input_lower:
        return get_random_joke()
    elif "weather" in user_input_lower:
        return get_weather_info(user_input)
    elif any(op in user_input_lower for op in ["add", "subtract", "multiply", "divide", "+", "-", "*", "/", "power", "^", "mod", "%", "sqrt", "square root"]):
        return perform_math(user_input_lower)
    elif "help" in user_input_lower:
        return """I can help you with:\n- Time and date information\n- Weather updates (try 'weather in [city]')\n- Math calculations (add, subtract, multiply, divide, power, modulus, square root)\n- Tell jokes\n- Basic conversation\nType 'clean history' to clear chat history.\nJust ask me anything!"""
    elif any(word in user_input_lower for word in ["exit", "bye", "goodbye", "quit"]):
        return "Goodbye! It was nice chatting with you. Have a great day!"
    else:
        return "I'm not sure I understand. Try asking about time, weather, math, or tell me a joke!"

def main():
    print("Welcome to the Enhanced ChatBot!")
    name = input("What's your name? ")
    print(greet(name))
    print("Type 'help' to see what I can do, or 'exit' to quit.")
    
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue

            # Store user message
            chat_history.append({"role": "user", "message": user_input})

            if user_input.lower() == "clean history":
                result = clean_chat_history()
                print("ChatBot:", result)
                chat_history.append({"role": "bot", "message": result})
                continue

            response = get_response(user_input)
            print("ChatBot:", response)
            chat_history.append({"role": "bot", "message": response})

            if any(word in user_input.lower() for word in ["exit", "bye", "goodbye", "quit"]):
                break

        except KeyboardInterrupt:
            print("\nChatBot: Goodbye! Thanks for chatting!")
            break
        except Exception as e:
            print(f"ChatBot: Oops! Something went wrong: {e}")

if __name__ == "__main__":
    main()
