import re 

# Tools
def add(a: int, b: int) -> int:
    return a + b

def multiply(a: int, b: int) -> int:
    return a * b

def subtract(a: int, b: int) -> int:
    return a - b

def divide(a: int, b: int) -> float:
    if b == 0:
        return "Error: Division by zero!"
    return a / b

# Agent
def math_agent(user_input: str) -> str:
    """
    A simple agent that decides whether to use math tools or just reply normally.
    """

    text = user_input.lower().strip()

    #for addition
    match_add = re.search(r"(\d+)\s*\+\s*(\d+)", text)
    if match_add:
        a, b = int(match_add.group(1)), int(match_add.group(2))
        return f"The answer is {add(a, b)} ✅"

    #for multiplication
    match_mul = re.search(r"(\d+)\s*\*\s*(\d+)", text)
    if match_mul:
        a, b = int(match_mul.group(1)), int(match_mul.group(2))
        return f"The answer is {multiply(a, b)} ✅"
    # for subtraction
    match_sub = re.search(r"(\d+)\s*-\s*(\d+)", text)
    if match_sub:
        a, b = int(match_sub.group(1)), int(match_sub.group(2))
        return f"The answer is {subtract(a, b)} ✅"

    # for division
    match_div = re.search(r"(\d+)\s*/\s*(\d+)", text)
    if match_div:
        a, b = int(match_div.group(1)), int(match_div.group(2))
        return f"The answer is {divide(a, b)} ✅"
    #
    return "Sorry, I can only solve + and * questions right now."

# Main function
def main():
    print("🤖 Math Agent Ready! Ask me something like 'What is 5 + 7?' or 'What is 3 * 4?'")
    print("Type 'exit' to quit.\n")

    while True:
        q = input("User: ")
        if q.lower() == "exit":
            print("Agent: Goodbye! 👋")
            break
        print(f"Agent: {math_agent(q)}\n")

if __name__ == "__main__":
    main()