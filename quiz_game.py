import time


def quiz_game():
    score = 0

    with open("Quiz Game/quiz_game_questions.txt", "r") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) < 6:
                continue

            question = parts[0]
            options = parts[1:5]
            answer = parts[5]

            print(question)
            for i, option in enumerate(options, start=1):
                print(f"{i}. {option}")

            start_time = time.time()
            user_answer = input("You have 10 seconds! Enter option number: ")
            end_time = time.time()

            if end_time - start_time > 10:
                print("⏰ Time's up! No points awarded.\n")
            elif options[int(user_answer) - 1].lower() == answer.lower():
                print("✅ Correct!\n")
                score += 1
            else:
                print(f"❌ Wrong! The correct answer is {answer}\n")

            time.sleep(1)  # wait 1 seconds before showing the next question

    print(f"Game Over! 🎮 Your score is {score}")


print("Welcome to the Quiz Game!")
name = input("Enter your name: ")
while True:
    game_state = input(name + ", do you want to play the game? (y/n): ")
    if game_state.lower() != "y":
        print("Thank You For Playing")
        quit()
    quiz_game()
