import random
import time

# ---------------- LOGIN SYSTEM ----------------
def login():
    print("\n--- Login System ---")
    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "1234":
        print("Login successful!")
    else:
        print("Access denied")


# ---------------- CALCULATOR ----------------
def calculator():
    print("\n--- Calculator ---")
    a = float(input("First number: "))
    op = input("Operator (+ - * /): ")
    b = float(input("Second number: "))

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a / b if b != 0 else "Cannot divide by zero")
    else:
        print("Invalid operator")


# ---------------- GUESSING GAME ----------------
def guessing_game():
    print("\n--- Guessing Game ---")
    secret = random.randint(1, 10)

    while True:
        guess = int(input("Guess (1-10): "))
        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print("Correct!")
            break


# ---------------- ROCK PAPER SCISSORS ----------------
def rps():
    print("\n--- Rock Paper Scissors ---")
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)

    player = input("Choose rock, paper, or scissors: ").lower()

    print("Computer chose:", computer)

    if player == computer:
        print("Draw")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")


# ---------------- MATH QUIZ ----------------
def math_quiz():
    print("\n--- Math Quiz ---")
    score = 0

    for i in range(5):
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        answer = a + b

        guess = int(input(f"{a} + {b} = "))

        if guess == answer:
            print("Correct")
            score += 1
        else:
            print("Wrong")

    print("Score:", score, "/5")


# ---------------- COUNTDOWN TIMER ----------------
def countdown():
    print("\n--- Countdown Timer ---")
    t = int(input("Seconds: "))

    while t:
        print(t)
        time.sleep(1)
        t -= 1

    print("Time's up!")


# ---------------- TO DO LIST ----------------
todo = []

def todo_list():
    print("\n--- To Do List ---")
    print("1 Add")
    print("2 View")
    print("3 Remove")

    c = input("Choose: ")

    if c == "1":
        task = input("Task: ")
        todo.append(task)
        print("Added!")
    elif c == "2":
        for i, t in enumerate(todo, 1):
            print(i, t)
    elif c == "3":
        for i, t in enumerate(todo, 1):
            print(i, t)
        x = int(input("Remove #: "))
        todo.pop(x - 1)


# ---------------- DATA TYPES DEMO ----------------
def data_types():
    print("\n--- Lists, Tuples, Sets ---")

    my_list = [1, 2, 3, 3]
    my_tuple = (10, 20, 30)
    my_set = {1, 2, 3, 3}

    print("List:", my_list)
    print("Tuple:", my_tuple)
    print("Set (no duplicates):", my_set)


# ---------------- LOGICAL OPERATORS ----------------
def logical_ops():
    print("\n--- Logical Operators ---")
    age = int(input("Enter age: "))

    if age >= 18 and age <= 60:
        print("Working age")
    elif age < 18 or age > 60:
        print("Not working age")
    else:
        print("Unknown")


# ---------------- MAIN MENU ----------------
while True:
    print("\n===== MAIN MENU =====")
    print("1 Login System")
    print("2 Calculator")
    print("3 Guessing Game")
    print("4 Rock Paper Scissors")
    print("5 Math Quiz")
    print("6 Countdown Timer")
    print("7 To Do List")
    print("8 Data Types Demo")
    print("9 Logical Operators")
    print("10 Exit")

    choice = input("Select: ")

    if choice == "1":
        login()
    elif choice == "2":
        calculator()
    elif choice == "3":
        guessing_game()
    elif choice == "4":
        rps()
    elif choice == "5":
        math_quiz()
    elif choice == "6":
        countdown()
    elif choice == "7":
        todo_list()
    elif choice == "8":
        data_types()
    elif choice == "9":
        logical_ops()
    elif choice == "10":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")