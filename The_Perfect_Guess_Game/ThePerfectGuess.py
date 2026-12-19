import random
guessNo = random.randint(1, 100)
counter = 0

while True:
    try:
        userNo = int(input("enter a number:"))
    except ValueError:
        print("Please enter a number only.")
        continue
    counter += 1
    if userNo == guessNo:
        print("THE PERFECT GUESS!!!,You Win.")
        break
    elif userNo > guessNo:
        print("Lower number please.")
    else:
        print("higher number please")

print(f"You guessed the number in {counter} attempts.")