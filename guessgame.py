from random import randint
def guess(guess_one, guess_two) :
    guess_computer = randint(guess_one, guess_two)
    tries = 0
    computer_guess =0
    while computer_guess<1:
        print(guess_computer)
        break

    while tries<6 :
        guy = str(input("enter your answer "))
        tries+=1
        if guy=="lower":
            guess_computer2= randint(guess_one, guess_computer+1)
            print(guess_computer2)
        if guy=="higher":
            guess_computer3= randint(guess_one, guess_computer-1)
            print(guess_computer3)
        if guy=="correct":
            print("thank you please give my present")
            break

print(guess(1, 30))