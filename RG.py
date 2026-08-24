secret = 27
attempts = 0
won = False
while attempts < 5:
    guess = int(input("Enter your guess (1-50):"))
    attempts +=1

    if guess == secret:
        print("Well Done! You Guessed Correctly!")
        won = True 
        break
    difference = abs(secret - guess)

    if difference <=3:
        print("Hot!")
    elif difference <=7:
        print("Warm!")
    elif difference <= 15:
        print("Cold!")
    else:
        print("Ice Cold!")

    print("Remaining lives:",end ="")
    for i in range(5 - attempts):
        print("❤️ ",end="")
    print()

    if won ==False:
        print("You Lost!")
        print("The secret number was:", secret)


    
