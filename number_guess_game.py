import random

secret_num = random.randint(1,100)
guessed = False
tries = 1

print("Welcome to Secret Number Guessing Game\n")
print("The Secret Number lies between 1 and 99")
print("You have 5 tries to guess the Secret Number\n")

for i in range(5):
    guess_num = int(input("Enter your guess: "))

    if guess_num < secret_num:
        print("Secret Number is Greater")
    elif guess_num > secret_num:
        print("Secret Number is Smaller")
    elif guess_num == secret_num:
        print("Congrats! You found the Secret Number. It was", secret_num)
        guessed = True
        break;

    tries+=1

if guessed==False:
    print("Out of Tries!")
    print("You Lost! Try again.")