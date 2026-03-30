# A project of game called snake, water and gun

print("Select Your Choice (Snake, Water, Gun)")
UserV = input("Select And Enter: ")

import random
Comv = ["Snake", "Water", "Gun"]    
ran = random.choice(Comv)

if(UserV == ran):
    print(f"Your choice {UserV}\n ")
    print(f"Computer choice {ran}")
    print("Match Draw!!")



elif(UserV == "Snake"):
    if(ran == "Water"):
        print(f"Your choice {UserV}")
        print(f"Computer choice {ran}")
        print("User Wins!!")

    if(ran == "Gun"):
        print(f"Your choice {UserV}")
        print(f"Computer choice {ran}")
        print("Computer Wins!!")



elif(UserV == "Water"):
    if(ran == "Snake"):
        print(f"Your choice {UserV}")
        print(f"Computer choice {ran}")
        print("Compueter Wins!!")

    if(ran == "Gun"):
        print(f"Your choice {UserV}")
        print(f"Computer choice {ran}")
        print("User Wins!!")




elif(UserV == "Gun"):
    if(ran == "Snake"):
        print(f"Your choice {UserV}")
        print(f"Computer choice {ran}")
        print("User Wins!!")

    if(ran == "Water"):
        print(f"Your choice {UserV}")
        print(f"Computer choice {ran}")
        print("Computer Wins!!")

