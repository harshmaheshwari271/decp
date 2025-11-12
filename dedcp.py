import requests

print("🤖 Welcome to the Random Facts Explorer!")
print("You can explore fun facts from different categories.")
print("-------------------------------------------------------------")

while True:
    print("\nChoose a category:")
    print("1. Random fact")
    print("2. Animal fact (dog)")
    print("3. Cat fact")
    print("4. Number fact")
    print("5. Year fact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        response = requests.get("https://uselessfacts.jsph.pl/random.json?language=en")
        fact = response.json()["text"]
        print(f"\n💡 Random Fact: {fact}")

    elif choice == "2":
        response = requests.get("https://dog-api.kinduff.com/api/facts")
        fact = response.json()["facts"][0]
        print(f"\n🐶 Dog Fact: {fact}")

    elif choice == "3":
        response = requests.get("https://catfact.ninja/fact")
        fact = response.json()["fact"]
        print(f"\n🐱 Cat Fact: {fact}")

    elif choice == "4":
        number = input("Enter a number: ")
        response = requests.get(f"http://numbersapi.com/{number}?json")
        fact = response.json()["text"]
        print(f"\n🔢 Number Fact: {fact}")

    elif choice == "5":
        year = input("Enter a year: ")
        response = requests.get(f"http://numbersapi.com/{year}/year?json")
        fact = response.json()["text"]
        print(f"\n📅 Year Fact: {fact}")

    elif choice == "6":
        print("Goodbye! 👋")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 6.")
