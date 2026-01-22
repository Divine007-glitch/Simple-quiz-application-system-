def take_quiz():
    score = 0

    print("Question: What is 2 + 2?")
    answer = input("Your answer: ")
    if answer == "4":
        score += 1

    print("Question: What is the capital of Nigeria?")
    answer = input("Your answer: ")
    if answer.lower() == "abuja":
        score += 1

    print("Your total score:", score)

def main():
    while True:
        print("1. Take Quiz")
        print("2. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            take_quiz()
        elif choice == "2":
            break
        else:
            print("Invalid option")

main()
