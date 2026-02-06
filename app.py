control=True
while control:
    card=int(input("Insert your Card: \n1. Card inserted \n2. card error"))
    if card==1:
        chance=3
        while chance>=0:
            pin=int(input("Enter Your Pin to proceed:"))
            if pin==1234:
                print("Welcome to the Atm")
                control=False
                break
            else:
                print(f"you have {chance} chances left! ")
                chance=chance-1
                continue
        else:
            print("Card has been captured!")
            break
              #break          
    else:
        print("Card Error")
        rerun=int(input("Do you want to insert card again? \n1. yes \n2. NO:"))
        if rerun==1:
            continue
        else:
            print("Thank you for visiting us!")
            break

# this is a simple ATM simulation program that allows users to insert their card and enter their pin to access the ATM. The use of nested Loops allow for multiplication at different stages of the partogram. The program also includes errror handling for incorrect card insertion and pin entry, as well as a limit options for pin entry attempts.      

