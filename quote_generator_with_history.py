import random
 
# List of quotes
quotes = [
    "Success is the sum of small efforts repeated daily.",
    "Believe in yourself and all that you are.",
    "The future depends on what you do today.",
    "Dream big and dare to fail.",
    "Every day is a second chance.",
    "Stay positive, work hard, make it happen.",
    "Your only limit is your mind."
]
 
history_file = "quote_history.txt"
 
def generate_quote():
    quote = random.choice(quotes)
 
    print("\n=== Quote of the Day ===")
    print(f'"{quote}"')
 
    # Save quote to history file
    with open(history_file, "a") as file:
        file.write(quote + "\n")
 
def view_history():
    print("\n=== Quote History ===")
 
    try:
        with open(history_file, "r") as file:
            history = file.readlines()
 
        if history:
            for i, quote in enumerate(history, start=1):
                print(f"{i}. {quote.strip()}")
        else:
            print("No quote history found.")
 
    except FileNotFoundError:
        print("No quote history file found.")
 
while True:
    print("\n===== Quote Generator =====")
    print("1. Generate New Quote")
    print("2. View Quote History")
    print("3. Exit")
 
    choice = input("Enter your choice: ")
 
    if choice == "1":
        generate_quote()
    elif choice == "2":
        view_history()
    elif choice == "3":
        print("Thank you for using Quote Generator!")
        break
    else:
        print("Invalid choice. Please try again.")
