import random
import operator

def calculate(num1, num2, operation):
    """Выполняет математическую операцию над двумя числами"""
    operations = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul
    }
    return operations[operation](num1, num2)

def play_calc_game():
    print("Welcome to the Brain Games!")
    name = input("May I have your name? ")
    print(f"Hello, {name}!")
    print("What is the result of the expression?")

    correct_answers_needed = 3
    correct_answers_count = 0
    operations = ['+', '-', '*']

    while correct_answers_count < correct_answers_needed:
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operation = random.choice(operations)
        
        question = f"{num1} {operation} {num2}"
        correct_answer = calculate(num1, num2, operation)
        
        print(f"Question: {question}")
        user_answer = input("Your answer: ").strip()

        try:
            user_answer = int(user_answer)
        except ValueError:
            print(f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'.")
            print(f"Let's try again, {name}!")
            return

        if user_answer == correct_answer:
            print("Correct!")
            correct_answers_count += 1
        else:
            print(f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'.")
            print(f"Let's try again, {name}!")
            return

    print(f"Congratulations, {name}!")

if __name__ == "__main__":
    play_calc_game()
