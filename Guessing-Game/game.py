import random

while True:
    try:
        level = int(input("Level: "))
        if level > 0:
            break
    except ValueError:
        pass

x = random.randint(1, level)

while True:
    try:
        guess = int(input("Guess: "))
    except ValueError:
        continue

    if guess <= 0:
        continue
    elif guess < x:
        print("Too small!")
    elif guess > x:
        print("Too large!")
    else:
        print("Just right!")
        break
